# Public Repo Publication Closeout

Use this reference when user explicitly approves publishing a local starter kit, template, or resource repo to public GitHub.

## Trigger

- user approves a specific local project/repo to become public on GitHub.
- The task is publication, not a PR workflow.
- The output should be a non-dev, paste-ready PASS/HOLD closeout.

## Core rule

Public GitHub publication is a launch surface, but it is not the same as a full public product launch. Split verdicts:

- `PUBLIC GITHUB: PASS/HOLD`
- `LOCAL/SOURCE: PASS/HOLD`
- `GENERAL PUBLIC LAUNCH: HOLD` unless website linking/deploy/announcement gates were explicitly included and verified
- `PAID CONVERSION: HOLD` unless offer/payment/legal/privacy gates were explicitly included and verified

## Pre-push gates

1. Confirm user approved the exact repo/visibility lane.
2. Confirm local git status and branch.
3. Run project-local verification/tests if present.
4. Run a secret/exposure scan appropriate to the repo before first public push.
5. Confirm `.gitignore` excludes generated artifacts, local env, build output, logs, and private notes.
6. Confirm the remote target owner/name and whether it already exists.

## Publication flow

Preferred `gh` path:

```bash
git status --short --branch
git rev-parse HEAD

# Create or connect the exact approved public repo.
gh repo create OWNER/REPO --public --source . --remote origin --push
# If remote already exists or origin is already set, use gh repo edit / git remote set-url carefully.

git push -u origin main
```

If the repo already exists, explicitly verify whether it is private/public before changing visibility. Visibility changes require the same approval discipline as repo creation.

## Verification gates after push

Run all of these before reporting PASS:

```bash
LOCAL_SHA=$(git rev-parse HEAD)
REMOTE_SHA=$(git ls-remote origin refs/heads/main | awk '{print $1}')
printf 'local=%s\nremote=%s\n' "$LOCAL_SHA" "$REMOTE_SHA"

gh repo view OWNER/REPO --json nameWithOwner,visibility,defaultBranchRef,url \
  --jq '{nameWithOwner, visibility, defaultBranch: .defaultBranchRef.name, url}'

gh run list --repo OWNER/REPO --branch main --limit 5
```

Also probe the public URL as an unauthenticated viewer where possible:

```bash
python3 - <<'PY'
import urllib.request
url='https://github.com/OWNER/REPO'
req=urllib.request.Request(url, headers={'User-Agent':'PublicationCheck/1.0'})
with urllib.request.urlopen(req, timeout=20) as r:
    print(r.status, r.geturl())
PY
```

If GitHub Actions exists, wait for the relevant run and record the run URL/conclusion. A green local push without Actions status is not a complete closeout when Actions exists.

## Closeout report shape

Keep the user's final short and operational:

- Public repo URL
- Visibility
- Branch
- short SHA and full SHA
- Verification bullets: remote SHA parity, Actions status, public URL probe, repo visibility, local git status
- Closeout artifact path if one was written
- Explicit `Not done` list for adjacent launch surfaces not included
- Split verdict block

Example final verdict:

```text
PUBLIC GITHUB: PASS
LOCAL/SOURCE: PASS
GENERAL PUBLIC LAUNCH: HOLD until website/linking/announcement gate
PAID CONVERSION: HOLD until offer/payment/legal/privacy review
```

## Pitfalls

- Do not call a public repo push a full launch unless website, social, and offer gates were part of scope and verified.
- Do not silently convert private repos to public. the user's default is private unless explicit public approval exists.
- Do not report only a repo URL. Include commit parity and visibility evidence.
- Do not use ZIPs as a substitute for a proper GitHub repo closeout.
