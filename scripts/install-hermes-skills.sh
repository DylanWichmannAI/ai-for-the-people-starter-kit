#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SRC_ROOT="$ROOT/skills/hermes"
DRY_RUN=0
if [[ "${1:-}" == "--dry-run" ]]; then
  DRY_RUN=1
fi
DEST_ROOT="${HERMES_HOME:-$HOME/.hermes}/skills/dwai"
if [[ "$DRY_RUN" == "1" ]]; then
  echo "DRY RUN: would install public Hermes skills into: $DEST_ROOT"
else
  mkdir -p "$DEST_ROOT"
fi

if [[ ! -f "$SRC_ROOT/manifest.json" ]]; then
  echo "Missing skills/hermes/manifest.json" >&2
  exit 1
fi

count=0
while IFS= read -r -d '' skill_file; do
  skill_dir="$(dirname "$skill_file")"
  rel="${skill_dir#$SRC_ROOT/}"
  case "$rel" in
    ""|README.md|manifest.json) continue ;;
  esac
  name="$(basename "$skill_dir")"
  dest="$DEST_ROOT/$rel"
  count=$((count + 1))
  if [[ "$DRY_RUN" == "1" ]]; then
    echo "DRY RUN: would copy $rel -> $dest"
    continue
  fi
  if [[ -e "$dest" ]]; then
    backup="$dest.backup.$(date +%Y%m%d-%H%M%S)"
    mv "$dest" "$backup"
    echo "Backed up existing skill: $backup"
  fi
  mkdir -p "$dest"
  cp -R "$skill_dir"/. "$dest"/
  echo "Installed: $rel ($name)"
done < <(find "$SRC_ROOT" -mindepth 2 -type f -name SKILL.md -print0 | sort -z)

if [[ "$count" -eq 0 ]]; then
  echo "No skills found under $SRC_ROOT" >&2
  exit 1
fi

if [[ "$DRY_RUN" == "1" ]]; then
  echo "DRY RUN complete. $count skills would be installed. No files changed."
else
  echo "Install complete. Installed $count public skills. Start a new Hermes session or load skills explicitly."
fi
