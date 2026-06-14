#!/usr/bin/env python3
from __future__ import annotations
import hashlib
import json
import re
import sys
from pathlib import Path
try:
    import yaml
except Exception:
    yaml = None

ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOT = ROOT / 'skills' / 'hermes'
MANIFEST_PATH = SKILL_ROOT / 'manifest.json'
errors: list[str] = []
seen_names: set[str] = set()

skill_files = sorted(SKILL_ROOT.rglob('SKILL.md'))
if not skill_files:
    errors.append('skills/hermes: no SKILL.md files found')

for path in skill_files:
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
        if name in seen_names:
            errors.append(f'{rel}: duplicate skill name {name!r}')
        seen_names.add(name)
        desc = str(data.get('description', ''))
        if len(desc) > 1024:
            errors.append(f'{rel}: description too long')
    elif 'name:' not in frontmatter or 'description:' not in frontmatter:
        errors.append(f'{rel}: missing name/description markers and PyYAML unavailable')

if not MANIFEST_PATH.exists():
    errors.append('skills/hermes/manifest.json: missing')
else:
    try:
        manifest = json.loads(MANIFEST_PATH.read_text(encoding='utf-8'))
    except Exception as exc:
        errors.append(f'skills/hermes/manifest.json: invalid JSON: {exc}')
        manifest = []
    if not isinstance(manifest, list):
        errors.append('skills/hermes/manifest.json: expected list')
        manifest = []
    manifest_files = {item.get('skill_file') for item in manifest if isinstance(item, dict)}
    actual_files = {str(path.relative_to(SKILL_ROOT)) for path in skill_files}
    missing_from_manifest = sorted(actual_files - manifest_files)
    missing_on_disk = sorted(str(item) for item in manifest_files - actual_files if item)
    if missing_from_manifest:
        errors.append('manifest missing skill files: ' + ', '.join(missing_from_manifest[:10]))
    if missing_on_disk:
        errors.append('manifest points to missing skill files: ' + ', '.join(missing_on_disk[:10]))
    if len(manifest) != len(skill_files):
        errors.append(f'manifest count {len(manifest)} != SKILL.md count {len(skill_files)}')
    for item in manifest:
        if not isinstance(item, dict):
            continue
        for support in item.get('support_files') or []:
            if not isinstance(support, dict):
                errors.append(f"{item.get('name', '<unknown>')}: support_files entry is not an object")
                continue
            rel_support = support.get('path')
            if not rel_support:
                errors.append(f"{item.get('name', '<unknown>')}: support_files entry missing path")
                continue
            support_path = SKILL_ROOT / str(rel_support)
            if not support_path.exists():
                errors.append(f"{item.get('name', '<unknown>')}: support file missing: {rel_support}")
                continue
            data = support_path.read_bytes()
            actual_size = len(data)
            actual_sha = hashlib.sha256(data).hexdigest()
            if support.get('size') != actual_size:
                errors.append(f"{item.get('name', '<unknown>')}: support file size mismatch: {rel_support}")
            if support.get('sha256') != actual_sha:
                errors.append(f"{item.get('name', '<unknown>')}: support file sha256 mismatch: {rel_support}")

if errors:
    print('SKILL_FRONTMATTER_FAIL')
    for error in errors:
        print('ERROR:', error)
    sys.exit(1)
print(f'SKILL_FRONTMATTER_PASS {len(skill_files)} skills')
