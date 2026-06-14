---
name: desktop-project-containment
description: Manage the user's Desktop project folder lifecycle. Create ACTIVE/ARCHIVE/INBOX
  structure. Contain new projects in dated folders. Archive dead projects quarterly.
  Prevent desktop chaos and decision fatigue.
category: software-development
level: intermediate
public: true
safety_status: generalized-from-private-workflow
---

# Desktop Project Containment

## Public adaptation note

This skill is a public, generalized version of a reusable operating skill. It is safe to install in a personal Hermes profile, but it does not include private memory, credentials, gateway config, cron jobs, customer data, or local machine paths. Replace example tools, folders, channels, and approval gates with your own setup.

## Source type

Generalized public adaptation.

# user Desktop Containment

## When to use

- user starts a new project or idea
- Quarterly archive sweep
- Desktop has >10 visible folders
- user says "where did I put that?"
- System overhaul or cleanup phases

## Target structure

```
Desktop/
  ACTIVE/
    user/
    website/
    content/
  ARCHIVE/
    2026-Q1/
    2026-Q2/
  INBOX/
    (temporary staging, max 7 days)
```

## Rules

- Every new project gets a dated folder: `YYYY-MM-DD-[slug]`
- Active projects live in ACTIVE/ or root (if current priority)
- Dead projects move to ARCHIVE/YYYY-Q[N]/ within 30 days of last activity
- INBOX/ items must be promoted or archived within 7 days
- No project lives on Desktop root >90 days without review
- Archive, don't delete. user approves permanent deletion.

## New project intake

1. Create dated folder: `YYYY-MM-DD-[slug]/`
2. Add `README.md` with:
   - Goal (one sentence)
   - Stop condition (when is this done?)
   - Owner agent (Builder/Research/Content/etc.)
   - Review date (30 days from start)
3. Add to active project list
4. Set calendar reminder for review date

## Archive process

1. Verify no active work in past 14 days
2. Confirm README.md marks it as complete or abandoned
3. Move to `ARCHIVE/YYYY-Q[N]/`
4. Update active project index
5. Remove from handoff active lanes

## Red lines

- No deleting without backup
- No moving without verification
- No archive without README confirming dead status
- No restructuring without user approval
- No automated moves — coordinator proposes, user confirms

## Current cleanup

Known dead / archive candidates:
- Scarred Society artifacts
- legacy agent remnants
- Duplicate experimental projects
- Abandoned website builds
- Old recovery / rebuild folders
- Pre-May-2026 experimental packs

## Active projects (do not archive)

- `2026-05-24-user/`
- `FAMILY-PILOT-local-machine-PILOT-TRANSFER-20260513/` (if active)
- Any project user touched in the last 14 days
