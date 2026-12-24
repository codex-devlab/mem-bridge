#!/usr/bin/env python3
"""Connect or disconnect an agent in claude-mem's transcript watcher.

Usage: install.py <agent> [--uninstall]
"""
import glob, json, os, shutil, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.expanduser(os.environ.get("CLAUDE_MEM_DATA_DIR") or "~/.claude-mem")
CONFIG = os.path.join(DATA, "transcript-watch.json")
STATE = os.path.join(DATA, "transcript-watch-state.json")


def load(path, default):
    if not os.path.exists(path):
        return default
    with open(path) as f:
        return json.load(f)


def save(path, data):
    with open(path + ".tmp", "w") as f:
        json.dump(data, f, indent=2)
    os.replace(path + ".tmp", path)


def worker_script():
    found = glob.glob(os.path.expanduser(
        "~/.claude/plugins/cache/thedotmack/claude-mem/*/scripts/worker-service.cjs"))
    if not found:
        sys.exit("claude-mem plugin not found")
    version = lambda p: [int(x) if x.isdigit() else 0 for x in p.split(os.sep)[-3].split(".")]
    return max(found, key=version)


def configure(agent, uninstall, stamp):
    for path in (CONFIG, STATE):
        if os.path.exists(path):
            shutil.copy2(path, f"{path}.bak-{stamp}")
    config = load(CONFIG, {"version": 1, "schemas": {}, "watches": [], "stateFile": STATE})
    name = agent["watch"]["name"]
    config["watches"] = [w for w in config.get("watches", []) if w.get("name") != name]
    if uninstall:
        config.get("schemas", {}).pop(name, None)
        save(CONFIG, config)
        return
    config.setdefault("schemas", {})[name] = agent["schema"]
    config["watches"].append(agent["watch"])
    # Mark existing sessions as already read so old history is not imported.
    state = load(STATE, {"offsets": {}})
    pattern = os.path.expanduser(agent["watch"]["path"])
    for path in glob.glob(pattern, recursive=True):
        state.setdefault("offsets", {})[path] = os.path.getsize(path)
    save(CONFIG, config)
    save(STATE, state)


def main():
    args = [a for a in sys.argv[1:] if a != "--uninstall"]
    uninstall = "--uninstall" in sys.argv
    if len(args) != 1:
        sys.exit(__doc__)
    agent = load(os.path.join(ROOT, "schemas", args[0] + ".json"), None)
    if agent is None:
        sys.exit("no schema for " + args[0])
    script, bun = worker_script(), shutil.which("bun") or os.path.expanduser("~/.bun/bin/bun")
    stamp = time.strftime("%Y%m%d-%H%M%S")

    # Stop first: the worker rewrites the state file while running.
    subprocess.run([bun, script, "stop"], check=True)
    try:
        configure(agent, uninstall, stamp)
    finally:
        subprocess.run([bun, script, "start"], check=True)
    verb = "disconnected" if uninstall else "connected"
    print(f"{verb}: {agent['watch']['name']} (backup suffix .bak-{stamp})")


if __name__ == "__main__":
    main()
