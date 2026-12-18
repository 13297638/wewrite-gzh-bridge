#!/usr/bin/env bash
# Install wewrite-gzh-bridge into the WorkBuddy user skills directory.
# Usage: ./scripts/install.sh [target_dir]
set -euo pipefail

SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DEST="${1:-$HOME/.workbuddy/skills/wewrite-gzh-bridge}"

if [ -e "$DEST" ] && [ "$DEST" != "$SRC" ]; then
  echo "Target already exists: $DEST"
  echo "Remove it first if you want a fresh install." >&2
  exit 1
fi

mkdir -p "$(dirname "$DEST")"
cp -R "$SRC" "$DEST"
echo "Installed wewrite-gzh-bridge to: $DEST"
echo "Files copied:"
find "$DEST" -maxdepth 2 -type f | sed "s|$DEST/|  |"
