#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DRY_RUN=0
if [[ "${1:-}" == "--dry-run" ]]; then
  DRY_RUN=1
fi
DEST_ROOT="${HERMES_HOME:-$HOME/.hermes}/skills/dwai"
if [[ "$DRY_RUN" == "1" ]]; then
  echo "DRY RUN: would install public DWAI Hermes skills into: $DEST_ROOT"
else
  mkdir -p "$DEST_ROOT"
fi
for skill_dir in "$ROOT"/skills/hermes/*; do
  [[ -d "$skill_dir" ]] || continue
  [[ -f "$skill_dir/SKILL.md" ]] || continue
  name="$(basename "$skill_dir")"
  dest="$DEST_ROOT/$name"
  if [[ "$DRY_RUN" == "1" ]]; then
    echo "DRY RUN: would copy $skill_dir -> $dest"
    continue
  fi
  if [[ -e "$dest" ]]; then
    backup="$dest.backup.$(date +%Y%m%d-%H%M%S)"
    mv "$dest" "$backup"
    echo "Backed up existing skill: $backup"
  fi
  mkdir -p "$dest"
  cp -R "$skill_dir"/. "$dest"/
  echo "Installed: $name"
done
if [[ "$DRY_RUN" == "1" ]]; then
  echo "DRY RUN complete. No files changed."
else
  echo "Install complete. Start a new Hermes session or load skills explicitly."
fi
