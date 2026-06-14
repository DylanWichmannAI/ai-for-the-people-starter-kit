# this public AI library static clean-route 404 lesson — 2026-05-10

## Trigger

After deploying a static `.html` website page, user reported Vercel `404: NOT_FOUND` for the human-facing route.

## What happened

- `https://your-domain.example/dw-ai-consultancy.html` returned `200` and contained the new this public AI library Consultancy content.
- `https://your-domain.example/dw-ai-consultancy` and `/dw-ai-consultancy/` returned `404`.
- The deploy closeout had verified the file URL and page markers, but not the clean route a real user would type or click from a shared link.

## Fix pattern

For Vercel static sites with root `.html` files, add `rewrites` in `vercel.json`:

```json
{
  "rewrites": [
    {
      "source": "/dw-ai-consultancy",
      "destination": "/dw-ai-consultancy.html"
    },
    {
      "source": "/dw-ai-consultancy/",
      "destination": "/dw-ai-consultancy.html"
    },
    {
      "source": "/consultancy",
      "destination": "/dw-ai-consultancy.html"
    },
    {
      "source": "/consultancy/",
      "destination": "/dw-ai-consultancy.html"
    }
  ]
}
```

Keep existing `redirects` intact. Validate JSON and exact staged file list before commit.

## Verification commands

```bash
python3 -m json.tool vercel.json >/tmp/vercel-json-ok
git diff --check
```

After deploy, verify every likely route, not just `.html`:

```bash
for url in \
  'https://your-domain.example/dw-ai-consultancy.html' \
  'https://your-domain.example/dw-ai-consultancy' \
  'https://your-domain.example/dw-ai-consultancy/' \
  'https://your-domain.example/consultancy' \
  'https://your-domain.example/consultancy/'; do
  echo "--- $url"
  curl -LsS --max-time 30 -o /tmp/body.txt -D /tmp/headers.txt \
    -w 'HTTP=%{http_code} EFFECTIVE=%{url_effective} BYTES=%{size_download}\n' "$url"
  python3 - <<'PY'
from pathlib import Path
body = Path('/tmp/body.txt').read_text(errors='replace')
print('HAS_TITLE=', 'this public AI library Consultancy' in body)
print('HAS_HERO=', 'Know where AI belongs in the business' in body)
print('HAS_ORG=', 'Organization Blueprint rollout' in body or 'organization-wide Blueprint rollout' in body)
PY
done
```

## Pitfall

Do not tell user “it is live” solely because the `.html` route works. If the natural clean URL returns 404, the user experience is broken.
