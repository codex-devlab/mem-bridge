#!/usr/bin/env python3
"""Run a one-shot omp session and check claude-mem stored it. Usage: verify.py <omp model>"""
import os, sqlite3, subprocess, sys, tempfile, time

if len(sys.argv) != 2:
    sys.exit(__doc__)
marker = f"membridge{int(time.time())}"
work = tempfile.mkdtemp(prefix="membridge-")
subprocess.run(["omp", "-p", "--model", sys.argv[1], "--tools", "bash",
                f"Task {marker}. Use the bash tool to create fib.py that prints the first 10 Fibonacci numbers, "
                "run it with python3, and report the output."],
               cwd=work, stdin=subprocess.DEVNULL, check=True, timeout=600)
db = sqlite3.connect(f"file:{os.path.join(os.path.expanduser(os.environ.get('CLAUDE_MEM_DATA_DIR') or '~/.claude-mem'), 'claude-mem.db')}?mode=ro", uri=True)
prompt = observations = 0
for _ in range(180):  # up to 15 minutes: local models are slow
    row = db.execute("select content_session_id from user_prompts where prompt_text like ?",
                     (f"%{marker}%",)).fetchone()
    if row:
        prompt = 1
        observations = db.execute(
            "select count(*) from observations o join sdk_sessions s "
            "on o.memory_session_id = s.memory_session_id where s.content_session_id = ?",
            row).fetchone()[0]
        if observations:
            break
    time.sleep(5)
print(f"marker={marker} prompt_saved={bool(prompt)} observations={observations}")
sys.exit(0 if prompt and observations else 1)
