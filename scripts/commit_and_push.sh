#!/usr/bin/env bash
# Commits whatever changed and pushes, retrying if another workflow pushed first.
# Usage: scripts/commit_and_push.sh "commit message"
set -euo pipefail

MSG="${1:-chore: daily update}"

git add -A
if git diff --cached --quiet; then
  echo "Nothing to commit."
  exit 0
fi

git commit -m "$MSG"

for attempt in 1 2 3 4 5; do
  if git push origin HEAD; then
    echo "Pushed on attempt $attempt."
    exit 0
  fi
  echo "Push rejected (attempt $attempt). Rebasing on latest and retrying..."
  sleep $(( attempt * 5 + RANDOM % 10 ))
  git pull --rebase -X theirs origin "$(git rev-parse --abbrev-ref HEAD)" || {
    git rebase --abort || true
    git pull --no-rebase -X ours origin "$(git rev-parse --abbrev-ref HEAD)"
  }
done

echo "Push failed after 5 attempts." >&2
exit 1
