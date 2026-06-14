#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
printf 'AI for the People Starter Kit verification\n'
printf 'Root: %s\n\n' "$ROOT"

printf '1. Forbidden files...\n'
python3 - <<'PY'
from pathlib import Path
bad=[]
for p in Path('.').rglob('*'):
    if '.git' in p.parts or not p.is_file():
        continue
    if p.name in {'.env','auth.json'} or p.name.startswith('.env.') or p.suffix == '.zip' or p.name.endswith('.tar.gz'):
        bad.append(str(p))
if bad:
    print('FORBIDDEN_FILES_FAIL')
    for item in bad: print('ERROR:', item)
    raise SystemExit(1)
print('FORBIDDEN_FILES_PASS')
PY
printf '\n'

printf '2. Secret-shaped values...\n'
python3 - <<'PY'
from pathlib import Path
import re, sys
skip_suffixes={'.pdf','.png','.jpg','.jpeg','.webp','.ico'}
patterns={
 'openai_or_generic_sk': re.compile(r'(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{20,}'),
 'github_token': re.compile(r'gh[pousr]_[A-Za-z0-9_]{20,}'),
 'google_api_key': re.compile(r'AIza[0-9A-Za-z\-_]{20,}'),
 'aws_access_key': re.compile(r'AKIA[0-9A-Z]{16}'),
 'private_key': re.compile(r'-----BEGIN (?:RSA |OPENSSH |EC |DSA )?PRIVATE KEY-----'),
}
errors=[]
for path in Path('.').rglob('*'):
    if '.git' in path.parts or not path.is_file() or path.suffix.lower() in skip_suffixes:
        continue
    text=path.read_text(errors='ignore')
    for label, pat in patterns.items():
        if pat.search(text): errors.append(f'{label}: {path}')
if errors:
    print('SECRET_SCAN_FAIL')
    for e in errors: print('ERROR:', e)
    sys.exit(1)
print('SECRET_SCAN_PASS')
PY
printf '\n'

printf '3. Public-copy hygiene...\n'
python3 - <<'PY'
from pathlib import Path
import re, sys
# Keep this generic and public-safe. The official public GitHub org/repo URL is allowed.
base_patterns = [
    re.compile(r'\bDylan\b'),
    re.compile(r'\bAtlas\b', re.I),
    re.compile(r'\bOpenClaw\b', re.I),
    re.compile(r'\bPaperclip\b', re.I),
    re.compile(r'\bNemoClaw\b', re.I),
    re.compile(r'\bMac Mini\b|mac-mini', re.I),
    re.compile(r'\bCape Town\b|Cape St Francis', re.I),
    re.compile(r'\bFluid Medical\b|fluid-medical', re.I),
    re.compile(r'\bCarl\b|\bKarl\b', re.I),
    re.compile(r'\bFritz\b', re.I),
    re.compile(r'\bDad\b|\bDAD\b|(^|[-_/])dad($|[-_/])', re.I),
    re.compile(r'holiday-house', re.I),
    re.compile(r'brain health', re.I),
    re.compile(r'medical care', re.I),
    re.compile(r'file://'),
    re.compile(r'auth\.json'),
    re.compile(r'/Users/'),
    re.compile(r'/home/[^\s]+/\.hermes/hermes-agent'),
]
extra = [term for term in (Path('.public-copy-extra-blocklist').read_text().splitlines() if Path('.public-copy-extra-blocklist').exists() else []) if term.strip() and not term.strip().startswith('#')]
base_patterns.extend(re.compile(re.escape(term.strip()), re.I) for term in extra)
errors=[]
scanner_files = {'scripts/verify.sh'}
for path in Path('.').rglob('*'):
    rel = str(path)
    if rel in scanner_files:
        continue
    if '.git' in path.parts or not path.is_file() or path.suffix.lower() in {'.pdf','.png','.jpg','.jpeg','.webp','.ico'}:
        continue
    text=path.read_text(errors='ignore')
    haystack=f'{rel}\n{text}'
    for pat in base_patterns:
        if pat.search(haystack):
            errors.append(rel)
            break
if errors:
    print('PUBLIC_COPY_HYGIENE_FAIL')
    for e in errors: print('ERROR:', e)
    sys.exit(1)
print('PUBLIC_COPY_HYGIENE_PASS')
PY
printf '\n'

printf '4. Hermes skill frontmatter + manifest...\n'
python3 scripts/check-skill-frontmatter.py
printf '\n'

printf '5. Install dry-run...\n'
dryrun_output="$(scripts/install-hermes-skills.sh --dry-run)"
if [[ "$dryrun_output" != *"DRY RUN"* ]]; then
  echo 'Install dry-run did not identify itself' >&2
  exit 1
fi
if [[ "$dryrun_output" != *"118 skills would be installed"* ]]; then
  echo 'Install dry-run did not report 118 skills' >&2
  echo "$dryrun_output" >&2
  exit 1
fi
printf 'INSTALL_DRY_RUN_PASS\n\n'

printf '6. Required docs/templates/skills...\n'
python3 - <<'PY'
from pathlib import Path
required=[
 'README.md','ARCHITECTURE.md','AGENTS.md','docs/00-start-here.md','docs/learning-path.md',
 'templates/context-card.md','templates/owner-gates.md','templates/weekly-self-update.md',
 'templates/tasks.md','templates/verify.md','templates/changelog.md',
 'tracks/00-day-one/01-first-20-minutes.md','tracks/03-agent-systems/02-optional-hermes.md','tracks/05-capstone/01-portfolio-system.md',
 'skills/hermes/README.md','skills/hermes/manifest.json',
 'skills/hermes/foundation/day-one-ai-operator/SKILL.md',
 'skills/hermes/foundation/builder-review-loop/SKILL.md',
 'skills/hermes/foundation/entrepreneur-operator/SKILL.md',
 'skills/hermes/software-development/systems-thinking-default/SKILL.md',
 'skills/hermes/software-development/team-review/SKILL.md',
 'skills/hermes/software-development/requesting-code-review/SKILL.md',
 'skills/hermes/software-development/ai-agent-routing/SKILL.md',
 'skills/hermes/software-development/public-reconstruction-router/SKILL.md',
]
missing=[p for p in required if not Path(p).exists() or Path(p).stat().st_size == 0]
if missing:
    print('REQUIRED_FILES_FAIL')
    for m in missing: print('ERROR:', m)
    raise SystemExit(1)
print('REQUIRED_FILES_PASS')
PY
printf '\n'

printf '7. New-project smoke...\n'
tmp_base="$(mktemp -d /tmp/dwai-new-project-smoke.XXXXXX)"
trap 'rm -rf "$tmp_base"' EXIT
created="$(scripts/new-project.sh smoke-project "$tmp_base")"
[[ -d "$created" ]]
[[ -f "$created/TASKS.md" && -f "$created/VERIFY.md" && -f "$created/CHANGELOG.md" ]]
if scripts/new-project.sh smoke-project "$tmp_base" >/dev/null 2>&1; then
  echo 'Overwrite refusal failed' >&2
  exit 1
fi
if scripts/new-project.sh ../escaped "$tmp_base" >/dev/null 2>&1; then
  echo 'Invalid slug refusal failed' >&2
  exit 1
fi
printf 'NEW_PROJECT_SMOKE_PASS\n\n'

printf 'VERIFY_PASS\n'
