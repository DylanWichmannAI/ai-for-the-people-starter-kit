# Agent Instructions for AI for the People Starter Kit

This repo is public-facing. Treat every file as if a beginner may copy it and run it.

## Rules

- Do not ask users to paste secrets, tokens, private keys, cookies, browser profile data, customer records, or sensitive documents.
- Do not create auto-deploy, auto-post, auto-email, payment, trading, or account-changing workflows.
- Keep all risky actions owner-gated: money, accounts, public posts, deletes, deploys, customer/private data, code changes, regulated claims.
- Keep the first path beginner-safe and manual-first.
- Hermes is optional and advanced. Do not make it a hidden dependency for day-one users.
- Public copy must not rely on private stack names or internal personas.
- Prefer templates and checklists over clever automation.
- Every lesson should produce a visible artifact.

## Verification before claiming PASS

Run:

```bash
scripts/verify.sh
```

Then inspect:

- skill frontmatter;
- no secret-shaped values;
- no `.env` or auth files;
- no ZIP archives;
- scripts are executable where needed;
- install script dry-run works without modifying Hermes.
