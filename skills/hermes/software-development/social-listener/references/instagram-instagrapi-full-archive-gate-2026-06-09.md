# Instagram Instagrapi full-archive gate — 2026-06-09

## Context

user asked coordinator to try Instagrapi after public Instagram pagination only captured the first public web profile page for `@user`.

## Safe probe pattern

Use Instagrapi only as a read-only probe first:

```bash
/opt/homebrew/bin/python3 - <<'PY'
from instagrapi import Client
import json
cl = Client()
res = {"mode": "read_only_instagram_probe", "steps": []}
try:
    u = cl.user_info_by_username("user")
    res["steps"].append({
        "step": "user_info_by_username",
        "ok": True,
        "pk": str(getattr(u, "pk", None)),
        "username": getattr(u, "username", None),
        "media_count": getattr(u, "media_count", None),
        "follower_count": getattr(u, "follower_count", None),
    })
    try:
        medias = cl.user_medias(str(u.pk), amount=24)
        res["steps"].append({"step": "user_medias_24", "ok": True, "count": len(medias)})
    except Exception as e:
        res["steps"].append({
            "step": "user_medias_24",
            "ok": False,
            "type": type(e).__name__,
            "message": str(e)[:300],
        })
except Exception as e:
    res["steps"].append({
        "step": "user_info_by_username",
        "ok": False,
        "type": type(e).__name__,
        "message": str(e)[:300],
    })
print(json.dumps(res, indent=2, ensure_ascii=False))
PY
```

## Observed behavior

- `user_info_by_username("user")` succeeded and confirmed account metadata including user id and public media count.
- `user_medias(...)` hit `PleaseWaitFewMinutes`, meaning Instagrapi fell through to Instagram private/mobile API and the route was throttled.
- Direct `user_medias_paginated_gql(...)` / `public_graphql_request(...)` with the built-in timeline query hash returned `ClientGraphqlError` / `400 Bad Request` / `invalid request`.

## Durable lesson

Do not treat “Instagrapi installed” as equivalent to “full archive unlocked.” For this class of Instagram public archive work:

1. Probe account metadata first.
2. Probe timeline pagination with a small amount, e.g. 12 or 24.
3. If private/mobile API throttles or public GraphQL rejects the query, stop and record the gate.
4. Do **not** escalate to login, cookies, session reuse, challenge handling, DMs, comments, actions, or paid actors without explicit user approval.
5. Present the remaining routes as gates: manual Instagram data export, approved login/session route, Apify/spend, or official Meta/Instagram API.

## Report wording

Good closeout wording:

> Instagrapi confirmed the public profile and count, but did not unlock full unauthenticated timeline pagination. Full archive remains behind an explicit route gate: manual export, approved login/session, Apify spend, or official API.

Avoid hardening this as “Instagrapi does not work.” The reusable claim is narrower: unauthenticated Instagrapi profile lookup may work while full media pagination may still be gated, so verify with a small read-only probe and stop before credential escalation.
