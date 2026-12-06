#!/usr/bin/env bash
# Claude Code PreToolUse hook: refuse `git commit` while on master.
# Exit code 2 blocks the tool call and shows stderr to the agent.
cmd=$(python3 -c 'import json,sys; print(json.load(sys.stdin).get("tool_input",{}).get("command",""))' 2>/dev/null)
case "$cmd" in
  *"git commit"*)
    if [ "$(git branch --show-current 2>/dev/null)" = "master" ]; then
      echo "Blocked: do not commit on master. Create a branch or worktree first (see AGENTS.md)." >&2
      exit 2
    fi
    ;;
esac
exit 0
