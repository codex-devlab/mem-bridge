---
name: connect-agent
description: Use when the user asks to connect another coding agent (such as omp) to claude-mem so its sessions are remembered.
---

1. Tell the user this restarts the claude-mem worker, which briefly pauses recording in other sessions.
2. Run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/install.py <agent>`. Supported agents are the file names in `${CLAUDE_PLUGIN_ROOT}/schemas/`.
3. Verify with `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/verify.py <model>` (omp only). Report the output as is.

Recorded content is summarised by claude-mem's configured provider, which may be a cloud model even when the agent uses a local one.

To disconnect, run the install script with `--uninstall` after the agent name.
