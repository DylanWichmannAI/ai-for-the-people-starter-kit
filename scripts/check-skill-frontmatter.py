#!/usr/bin/env python3
from __future__ import annotations
import re
import sys
from pathlib import Path
try:
    import yaml
except Exception:
    yaml = None
ROOT = Path(__file__).resolve().parents[1]
errors = []
for path in sorted((ROOT / 'skills' / 'hermes').glob('*/SKILL.md')):
    text = path.read_text(encoding='utf-8')
    rel = path.relative_to(ROOT)
    if not text.startswith('---\n'):
        errors.append(f'{rel}: frontmatter must start at byte 0')
        continue
    match = re.search(r'\n---\s*\n', text[4:])
    if not match:
        errors.append(f'{rel}: missing closing frontmatter fence')
        continue
    end = match.start() + 4
    frontmatter = text[4:end]
    body = text[end + len('\n---\n'):].strip()
    if not body:
        errors.append(f'{rel}: empty body')
    if yaml:
        data = yaml.safe_load(frontmatter)
        if not isinstance(data, dict):
            errors.append(f'{rel}: frontmatter is not a mapping')
            continue
        for key in ['name', 'description']:
            if not data.get(key):
                errors.append(f'{rel}: missing {key}')
        name = str(data.get('name', ''))
        if len(name) > 64 or not re.fullmatch(r'[a-z0-9][a-z0-9-]*', name):
            errors.append(f'{rel}: invalid name {name!r}')
        desc = str(data.get('description', ''))
        if len(desc) > 1024:
            errors.append(f'{rel}: description too long')
    elif 'name:' not in frontmatter or 'description:' not in frontmatter:
        errors.append(f'{rel}: missing name/description markers and PyYAML unavailable')
if errors:
    print('SKILL_FRONTMATTER_FAIL')
    for error in errors:
        print('ERROR:', error)
    sys.exit(1)
print('SKILL_FRONTMATTER_PASS')
