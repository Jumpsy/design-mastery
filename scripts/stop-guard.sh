#!/usr/bin/env bash
# Optional Claude Code Stop hook: blocks stopping while a recently built page fails the delivery gate.
# Not installed by default. To enable, add to your Claude Code settings.json:
#   "hooks": {"Stop": [{"hooks": [{"type": "command", "command": "bash ~/.claude/skills/design-mastery/scripts/stop-guard.sh"}]}]}
# It only acts when a DESIGN_RECEIPT.md or DESIGN_CHECKLIST.md was touched in the last 6 hours under the
# current directory, so ordinary sessions are never blocked. Exit code 2 sends the message back to Claude.
cd "${CLAUDE_PROJECT_DIR:-$PWD}" 2>/dev/null || exit 0
GATE="$(cd "$(dirname "$0")" && pwd)/gate.py"
fail=0
for dir in $(find . -maxdepth 4 \( -name DESIGN_RECEIPT.md -o -name DESIGN_CHECKLIST.md \) -mmin -360 2>/dev/null | xargs -n1 dirname 2>/dev/null | sort -u | head -5); do
  [ -f "$dir/index.html" ] || continue
  out="$(python3 -I "$GATE" "$dir/index.html" 2>&1)"
  if [ $? -ne 0 ]; then
    echo "Delivery gate failed for $dir/index.html. Fix it before finishing:" >&2
    echo "$out" | grep -E "FAIL|GATE" | head -12 >&2
    fail=1
  fi
done
[ $fail -eq 1 ] && exit 2
exit 0
