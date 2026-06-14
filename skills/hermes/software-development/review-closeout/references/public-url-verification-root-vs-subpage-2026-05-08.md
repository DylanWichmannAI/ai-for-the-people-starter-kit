# Public URL Verification: Root vs Subpage Failure Pattern — 2026-05-08

## What happened

During this public AI library first-sale website polish, the scoped change intentionally modified only:

- `agent-blueprint.html`
- `agent-blueprint-story.html`
- `style.css`
- `script.js`

`index.html` / the root homepage stayed untouched by design. After exact-stage commit and push, coordinator verified that the two sales-page URLs contained the new `theme-ink` markers, then reported too broadly that the polish was "live on your-domain.example". user opened the root domain (`https://your-domain.example/`) and saw the old homepage, correctly calling this a protocol failure.

## Root cause

The production closeout mixed three concepts:

1. **Domain**: `your-domain.example`
2. **Root/homepage URL**: `https://your-domain.example/` / `index.html`
3. **Scoped subpage URLs**: `agent-blueprint.html`, `agent-blueprint-story.html`

The verification was technically true for scoped subpages, but the final language implied the whole site/root had changed.

## Required future protocol

Before any public-launch closeout, verify and report exact URLs by role:

```bash
urls=(
  'https://your-domain.example/'
  'https://your-domain.example/index.html'
  'https://your-domain.example/agent-blueprint.html'
  'https://your-domain.example/agent-blueprint-story.html'
  'https://www.your-domain.example/'
  'https://www.your-domain.example/agent-blueprint.html'
  'https://www.your-domain.example/agent-blueprint-story.html'
)
for url in "${urls[@]}"; do
  tmp=$(mktemp)
  code=$(curl -L -sS -H 'Cache-Control: no-cache' -H 'Pragma: no-cache' -o "$tmp" -w '%{http_code}' "$url")
  python3 - "$tmp" "$url" "$code" <<'PY'
from pathlib import Path
import sys, re
html = Path(sys.argv[1]).read_text(errors='replace')
url = sys.argv[2]
code = sys.argv[3]
title = re.search(r'<title>(.*?)</title>', html, re.S)
print(code, url)
print('  title:', title.group(1).strip() if title else 'NO_TITLE')
print('  theme-ink:', 'theme-ink' in html)
print('  blueprint-card:', 'blueprint-price-card' in html)
PY
  rm -f "$tmp"
done
```

## Closeout language rule

Use exact wording:

- Good: "Live on `https://your-domain.example/agent-blueprint.html` and `/agent-blueprint-story.html`; root homepage remains unchanged."
- Bad: "Live on your-domain.example" when root/homepage did not change.

If the user is likely to open the root domain, explicitly give the exact subpage links with cache-busting query strings, e.g.:

- `https://your-domain.example/agent-blueprint.html?v=<commit>`
- `https://your-domain.example/agent-blueprint-story.html?v=<commit>`

## Related pitfalls

- Vercel can serve fresh subpages while root is intentionally unchanged; this is not a deploy failure.
- Scoped visual polish may be correctly live but invisible from the homepage unless homepage CTAs/nav are updated.
- A separate `index.html` connector change needs its own approval if the original scope lock kept the homepage untouched.
