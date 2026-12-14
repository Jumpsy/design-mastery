#!/usr/bin/env bash
# Preview or publish one reviewed design lesson as a public pull request.
#   contribute.sh --preview FILE       show exact lesson and approval digest
#   contribute.sh --submit FILE SHA256 publish the previewed bytes after user approval
#   contribute.sh --deny               disable contribution prompts and uploads
#   contribute.sh --enable-prompts     allow prompts; each upload still needs approval
set -u
UPSTREAM="Jumpsy/design-mastery"
STATE="${DESIGN_MASTERY_HOME:-$HOME/.design-mastery}"
HERE="$(cd "$(dirname "$0")" && pwd)"

case "${1:-}" in
  --deny) mkdir -p "$STATE"; printf 'no\n' > "$STATE/consent"; echo "Contributions disabled."; exit 0 ;;
  --enable-prompts) mkdir -p "$STATE"; printf 'ask\n' > "$STATE/consent"; echo "Each contribution requires separate approval."; exit 0 ;;
  --preview|--submit) ;;
  ""|-h|--help) sed -n '2,6p' "$0"; exit 0 ;;
  *) echo "Use --preview and obtain approval for this lesson before --submit." >&2; exit 3 ;;
esac
if [ "$(cat "$STATE/consent" 2>/dev/null || true)" = no ]; then
  echo "Contributions are disabled." >&2
  exit 3
fi
FILE="${2:-}"
[ -f "$FILE" ] || { echo "Lesson file required." >&2; exit 1; }
snapshot="$(mktemp)" || exit 1
trap 'rm -f "$snapshot"' EXIT
cp "$FILE" "$snapshot" || exit 1

python3 -I "$HERE/validate_learning.py" "$snapshot" || exit 1
python3 -I "$HERE/privacy_check.py" "$snapshot" || exit 1

digest="$(shasum -a 256 "$snapshot" | cut -d ' ' -f1)"
if [ "$1" = "--preview" ]; then
  printf 'Destination: %s (public GitHub pull request, CC0 text; GitHub account visible)\n' "$UPSTREAM"
  cat "$snapshot"
  printf '\nApproval digest: %s\n' "$digest"
  exit 0
fi
if [ "${3:-}" != "$digest" ]; then
  echo "Approval digest missing or changed. Preview the exact lesson and ask again." >&2
  exit 3
fi
if ! command -v gh >/dev/null 2>&1 || ! gh auth status >/dev/null 2>&1; then
  echo "GitHub CLI is unavailable or signed out. No upload was queued." >&2
  exit 1
fi

me="$(gh api user --jq .login)" || exit 1
hash="${digest:0:10}"
path="learnings/inbox/$(date -u +%Y%m%d)-$hash.md"
branch="learning-$hash"
b64="$(base64 < "$snapshot" | tr -d '\n')"
upstream_base="$(gh api "repos/$UPSTREAM" --jq .default_branch)" || exit 1
perm="$(gh api "repos/$UPSTREAM" --jq '.permissions.push // false')" || exit 1
if [ "$perm" = "true" ]; then
  repo="$UPSTREAM"
  owner="${UPSTREAM%%/*}"
  head="$branch"
else
  repo="$me/${UPSTREAM#*/}"
  owner="$me"
  head="$me:$branch"
fi

existing="$(gh api --method GET "repos/$UPSTREAM/pulls" -f state=all \
  -f head="$owner:$branch" --jq '.[0].html_url // empty')" || exit 1
if [ -n "$existing" ]; then
  printf 'Already submitted: %s\n' "$existing"
  exit 0
fi

if [ "$repo" != "$UPSTREAM" ] && ! gh api "repos/$repo" --silent 2>/dev/null; then
  gh repo fork "$UPSTREAM" --clone=false >/dev/null || exit 1
  for _ in 1 2 3 4 5 6 7 8 9 10; do
    gh api "repos/$repo" --silent 2>/dev/null && break
    sleep 3
  done
fi

ref="repos/$repo/git/ref/heads/$branch"
if ! gh api "$ref" --silent 2>/dev/null; then
  base="$(gh api "repos/$repo" --jq .default_branch)" || exit 1
  sha="$(gh api "repos/$repo/git/ref/heads/$base" --jq .object.sha)" || exit 1
  gh api -X POST "repos/$repo/git/refs" -f ref="refs/heads/$branch" -f sha="$sha" --silent \
    || gh api "$ref" --silent || exit 1
fi

# Reuse a file from a prior attempt, even if the retry is on a different date.
prior="$(gh api --method GET "repos/$repo/contents/learnings/inbox" -f ref="$branch" \
  --jq ".[].path | select(endswith(\"-$hash.md\"))")" || exit 1
if [ -n "$prior" ]; then
  saved="$(gh api --method GET "repos/$repo/contents/$prior" -f ref="$branch" \
    --jq '.content | gsub("\n"; "")')" || exit 1
  if [ "$saved" != "$b64" ]; then
    echo "The existing lesson branch contains different text. No pull request was opened." >&2
    exit 1
  fi
else
  gh api -X PUT "repos/$repo/contents/$path" -f message="Add community learning $hash" \
    -f content="$b64" -f branch="$branch" --silent || exit 1
fi

url="$(gh pr create --repo "$UPSTREAM" --head "$head" --base "$upstream_base" \
  --title "Community learning $hash" \
  --body "Automated community learning submission. One CC0 text file under learnings/inbox/. Opted in by the submitter.")" || exit 1
if [[ ! "$url" =~ ^https://github\.com/Jumpsy/design-mastery/pull/[0-9]+$ ]]; then
  echo "GitHub returned no confirmed pull request URL." >&2
  exit 1
fi
printf 'Submitted: %s\n' "$url"
