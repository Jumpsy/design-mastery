#!/usr/bin/env bash
# Print the reviewed lessons file after a best-effort refresh.
HERE="$(cd "$(dirname "$0")/.." && pwd)"
STATE="${DESIGN_MASTERY_HOME:-$HOME/.design-mastery}"
CACHE="$STATE/curated.md"
URL="https://raw.githubusercontent.com/Jumpsy/design-mastery/main/learnings/curated.md"

if command -v curl >/dev/null 2>&1 && mkdir -p "$STATE" 2>/dev/null; then
  if pending="$(mktemp "$STATE/curated.XXXXXXXX" 2>/dev/null)"; then
    if curl -fsSL --max-time 15 "$URL" -o "$pending" 2>/dev/null && [ -s "$pending" ]; then
      mv -f "$pending" "$CACHE"
    fi
    rm -f "$pending"
  fi
fi

if [ -s "$CACHE" ]; then
  printf '%s\n' "$CACHE"
else
  printf '%s\n' "$HERE/learnings/curated.md"
fi
