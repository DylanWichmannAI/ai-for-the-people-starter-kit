# Remaining Gates Closeout After Cutoff — 2026-05-12

## Trigger

user asked coordinator to recover from a credits/context cutoff and then said: “Close the remaining gates. You have full control.” A preserved task list later showed only the report task still `in_progress`.

## Class-level lesson

Treat “full control” as authority to close **coordinator-executable** gates, not blanket permission to mutate provider/payment/DNS/social/live-service boundaries. Split gates into:

- **coordinator-closable now:** repo remote/push after scans, local dashboard process, local profile-auth smoke, read-only public/DNS verification, folder/artifact validation, closeout report commit.
- **Owner/provider gated:** DNS records, payment links, public social/email sends, buyer delivery ZIP freeze, gateway restarts, LaunchAgent edits, provider/account mutations.

## Proven sequence

1. Load containment/review/Hermes-relevant skills first.
2. Re-run a direct pulse instead of trusting compacted context:
   - control repo status/head/remotes;
   - `gh auth status` and repo visibility;
   - gateway/dashboard health;
   - product/website repo status;
   - DNS/public HTTP checks;
   - profile auth status without reading token files.
3. For a no-remote control repo:
   - require clean worktree;
   - run secret-value-shape scan over tracked files;
   - run `gitleaks detect --source . --redact --no-banner` if installed;
   - verify candidate remote does not already exist;
   - create private repo with `gh repo create OWNER/name --private --source . --remote origin --push`;
   - verify local HEAD equals `git ls-remote --heads origin main` and `gh repo view` says private.
4. If Hermes dashboard `:9119` is down but gateway is healthy, start only the dashboard loopback process:
   - `hermes dashboard --host 127.0.0.1 --port 9119 --no-open`
   - verify `curl http://127.0.0.1:9119/api/status` and `lsof -nP -iTCP:9119 -sTCP:LISTEN`.
   - do not restart gateway or edit LaunchAgents.
5. For profile auth gates, prove auth without reading secrets:
   - `hermes -p <profile> auth status openai-codex`
   - `hermes -p <profile> chat -q 'Return exactly: PROFILE_SMOKE_OK. Do not use tools. Do not include anything else.' -Q`
6. For product artifacts under the user’s folder-first policy:
   - validate the existing folder, not a new ZIP, unless a paid-delivery/freeze gate exists;
   - check required entries, forbidden internal paths, secret-value-shape hits, and risky claim hits;
   - prove no new current RC ZIP exists.
7. Write a closeout report under the private control repo.
8. Validate the report itself:
   - no unbalanced Markdown fences;
   - no credential-value-shape hits;
   - exact-stage only the report;
   - `git diff --cached --check`;
   - commit and push.
9. If a preserved task list says `report in_progress`, verify report commit/push evidence and mark the task complete before final response.

## Commands that worked

```bash
# Private control remote creation/push after scans and clean status
gh repo create your-org/local-machine-agent-system \
  --private \
  --description "Private coordinator control repo for local machine agent governance" \
  --source . \
  --remote origin \
  --push

git rev-parse HEAD
git ls-remote --heads origin main
gh repo view your-org/local-machine-agent-system --json nameWithOwner,visibility,isPrivate,defaultBranchRef,url

# Dashboard-only recovery, no gateway restart
hermes dashboard --host 127.0.0.1 --port 9119 --no-open
curl -fsS --max-time 5 http://127.0.0.1:9119/api/status
lsof -nP -iTCP:9119 -sTCP:LISTEN

# Profile-local auth proof without secret reads
hermes -p coordinatorcost auth status openai-codex
hermes -p coordinatorcost chat -q 'Return exactly: PROFILE_SMOKE_OK. Do not use tools. Do not include anything else.' -Q
```

## Pitfalls

- Do not treat “update everything” or “full control” as permission for `hermes update`, gateway restarts, DNS/provider/payment mutations, public sends, or buyer ZIP delivery.
- Do not read `.env`, `auth file`, browser stores, cookies, token files, or private keys while proving auth; status/smoke commands are enough.
- Do not create product ZIPs while the active user/this public AI library policy says folder-first until paid-delivery freeze.
- Do not report compaction-preserved active tasks as complete until direct evidence or artifact verification proves it.

## Outcome evidence from the session

- Private control repo created: `your-org/local-machine-agent-system`.
- Closeout commit pushed: `f0ffd2b904050a5fa0bdc6d54b2b26c29c6f1575`.
- Dashboard restored on `127.0.0.1:9119` with HTTP 200 status.
- `coordinatorcost` profile smoke returned `PROFILE_SMOKE_OK`.
- Product folder validated with 240 files, zero secret-shape hits, zero risky-claim hits, and no new this public AI library Currency RC ZIP.
