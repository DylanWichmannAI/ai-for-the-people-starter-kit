---
name: clone-governance
description: Govern what gets cloned to the user's local machine. Enforces the rule
  that repos are not cloned unless they pass evaluation or are explicitly requested.
  Prevents disk bloat, drift, and "I'll look at it later" accumulation.
category: github
level: intermediate
public: true
safety_status: generalized-from-private-workflow
---

# Clone Governance

## Public adaptation note

This skill is a public, generalized version of a reusable operating skill. It is safe to install in a personal Hermes profile, but it does not include private memory, credentials, gateway config, cron jobs, customer data, or local machine paths. Replace example tools, folders, channels, and approval gates with your own setup.

## Source type

Generalized public adaptation.

# Clone Governance

## First Principle

Disk space on the user's local machine is finite. Every clone is a commitment. The default state is **NOT CLONED** — a repo must earn its place.

## Governance Rules

### Rule 1: No speculative clones
Do not clone a repo "just in case." Clone only when:
- user explicitly asks for it
- `repo-evaluation` skill returns ADOPT
- It's a dependency of an ADOPT repo

### Rule 2: One canonical clone location
All clones go to `~/github-repo-intake/` unless:
- It's a user repo (goes to `~/repos/`)
- It's being integrated into a running system (may also live in `~/.agent gateway/` or `~/assistant-config-dir/skills/`)

### Rule 3: Shallow by default
```bash
git clone --depth 1 <repo-url>
```

Use blobless for large repos:
```bash
GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 --filter=blob:none --sparse <repo-url>
```

Use `--single-branch` for monorepos:
```bash
git clone --depth 1 --single-branch --branch main <repo-url>
```

### Rule 4: Archive or delete, never accumulate
If a repo is:
- REJECTED by evaluation → move to `~/github-repo-intake/ARCHIVED-EVALUATIONS/`
- HOLD for >90 days with no trigger → re-evaluate; if still no path, archive
- ADOPT but never integrated for >60 days → downgrade to HOLD or archive

### Rule 5: Track everything
Every clone, archive, or deletion updates:
- `~/github-repo-intake/user.md`
- `du -sh ~/github-repo-intake/` for disk impact

## Clone Decision Tree

```
user sends repo?
├─── Yes → Already in inventory?
│         ├─── Yes → Update status, stop
│         └─── No → Run repo-evaluation
│                   ├─── ADOPT → Clone → Integrate
│                   ├─── HOLD → Clone → Re-evaluate in 90d
│                   └─── REJECT → Do not clone → Document
└─── No (Hermes initiative)
          → Is this for a user project?
            ├─── Yes → Run repo-evaluation → proceed
            └─── No → Do not clone
```

## Quarterly Clone Audit

Run every 90 days:

```bash
cd ~/github-repo-intake
for d in */; do
  echo "=== $d ==="
  git -C "$d" log --oneline -1
  du -sh "$d"
done
```

For each repo:
1. Is it integrated and running?
2. Is it still relevant to the user's 2026 direction?
3. Has it been HOLD for >90 days?
4. Does it duplicate something else?

Action:
- Keep and maintain → update inventory
- Archive → `mv repo ARCHIVED-EVALUATIONS/`
- Delete → `rm -rf repo` (only if archived and user approves)

## Disk Budget

Target: keep `~/github-repo-intake/` under 5GB.

Current disk check:
```bash
du -sh ~/github-repo-intake/
du -sh ~/github-repo-intake/*/
```

If approaching 5GB:
1. List largest repos
2. Identify archives that can be deleted
3. Propose deletions to user

## Verification Checklist

- [ ] Clone has a reason (explicit request or ADOPT verdict)
- [ ] Clone uses shallow/blobless/sparse as appropriate
- [ ] Inventory updated within same session
- [ ] Disk impact checked
- [ ] No speculative "maybe later" clones
