#!/usr/bin/env bash
set -euo pipefail
if [[ $# -lt 1 ]]; then
  echo "Usage: scripts/new-project.sh <project-slug> [target-dir]" >&2
  exit 1
fi
SLUG="$1"
if [[ ! "$SLUG" =~ ^[a-z0-9][a-z0-9-]*$ ]]; then
  echo "Invalid project slug. Use lowercase letters, numbers, and hyphens only; start with a letter or number." >&2
  exit 1
fi
TARGET_BASE="${2:-$HOME/ai-for-the-people-workspace}"
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TARGET="$TARGET_BASE/$SLUG"
if [[ -e "$TARGET" ]]; then
  echo "Refusing to overwrite existing project: $TARGET" >&2
  exit 1
fi
mkdir -p "$TARGET"
cp "$ROOT/templates/context-card.md" "$TARGET/CONTEXT-CARD.md"
cp "$ROOT/templates/owner-gates.md" "$TARGET/OWNER-GATES.md"
cp "$ROOT/templates/project-spec.md" "$TARGET/SPEC.md"
cp "$ROOT/templates/tasks.md" "$TARGET/TASKS.md"
cp "$ROOT/templates/verify.md" "$TARGET/VERIFY.md"
cp "$ROOT/templates/changelog.md" "$TARGET/CHANGELOG.md"
cp "$ROOT/templates/weekly-self-update.md" "$TARGET/WEEKLY-SELF-UPDATE.md"
cat > "$TARGET/README.md" <<EOF
# $SLUG

Created from AI for the People Starter Kit.

## First step

Fill in CONTEXT-CARD.md and SPEC.md. Then define PASS / HOLD / FIX for the first artifact.

## Verify

Use VERIFY.md before trusting any output.
EOF
echo "$TARGET"
