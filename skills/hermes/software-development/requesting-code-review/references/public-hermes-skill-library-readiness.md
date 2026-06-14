# Public Hermes Skill Library Readiness

Use this reference when reviewing a public starter kit, website resource hub, or GitHub repo that promises optional Hermes skills / reusable agent workflows.

## Trigger

Load this when the user says the public repo/site should include their Hermes skills, agent workflows, systems-thinking doctrine, team review process, or months of built reusable skills.

## Core rule

A clean starter repo with a few demo skills is not enough if the public promise is “the real skill library.” Verify coverage against the local skill source of truth and report the gap honestly.

## Required review steps

1. **Inventory public skills**
   - Count tracked `SKILL.md` files in the public/starter repo.
   - Record names and install layout.
   - Check whether installer/validator supports the intended layout: flat `skills/hermes/*/SKILL.md` vs categorized recursive `skills/hermes/<category>/<skill>/SKILL.md`.

2. **Inventory local skills**
   - Count public optional Hermes skills separately from archived skills.
   - Do not rely only on name search tools that may skip hidden/archive dirs; use a recursive `SKILL.md` inventory from the actual skills root.
   - Report active count, archive count, and public coverage percentage.

3. **Classify, do not bulk-copy**
   - **Direct public candidates:** generic tool/workflow skills with no personal stack references, credentials, private paths, or session logs.
   - **Transform candidates:** valuable doctrine with private/user-specific language; rewrite as generic public versions.
   - **Private/distill only:** raw agent-stack operating doctrine, personal routing, credential/account workflows, historical archives, production recovery notes, and private client/business lanes.

4. **Sanitize transformed skills**
   - Replace user-specific names with `the user`, `you`, `project owner`, or `local operator`.
   - Replace private agent names with generic roles like `coordinator`, `reviewer`, `builder`, `verifier`, or `overseer agent`.
   - Remove private paths, `.env`/auth-file details, local usernames, provider/account IDs, customer/client names, and session-specific logs.
   - Convert token/API placeholders to neutral forms like `<API_KEY>` or `<TOKEN>`.
   - Normalize frontmatter: `name`, `description`, `version`, `author`, `license`.

5. **Add public navigation**
   - Require a manifest with category, title, description, level, safety status, install path, and source/transform status.
   - Public website should make optional skills discoverable as a major resource, not buried in repo files.

6. **Verify clean-user install**
   - Clone the public repo unauthenticated into a temp dir.
   - Run the repo verification script.
   - Install skills into a temp `HERMES_HOME`, not the real profile.
   - Assert installed skill count equals source skill count and each installed skill has valid `SKILL.md`.

## Blockers

- Public repo contains only demo skills while local active skill library is much larger and promised as the public value.
- No manifest/classification showing included vs transformed vs excluded skills.
- Installer/validator only supports flat layout but the intended library is categorized.
- Raw user/coordinator/agent gateway/private-stack references or private paths remain in public skill text.
- Public site links to skills without a beginner-safe install path and “what to use first” guidance.

## Reporting shape

Report:

- public skill count;
- local active skill count;
- local archived skill count;
- coverage percentage;
- direct/transform/private classification;
- exact P0 fixes before calling the library complete.

Use HOLD if the public repo is clean but does not yet contain the promised skill library.
