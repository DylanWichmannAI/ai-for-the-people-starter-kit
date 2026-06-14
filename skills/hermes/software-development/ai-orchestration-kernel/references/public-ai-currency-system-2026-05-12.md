# this public AI library Currency System — session learning (2026-05-12)

## Trigger

Use this pattern when user asks coordinator/Hermes to keep user Wichmann AI, the local machine control plane, the website, product docs, and AI/platform awareness current every day.

Typical phrases:
- "update everything"
- "make the system maintain itself"
- "keep the website and documents current"
- "daily AI updates"
- "create agents/team dynamics for AI/platform updates"
- "use all resources / take as long as needed"

## Correct interpretation

Do **not** treat broad urgency as approval for live mutation.

Interpret it as permission to assemble a governed currency system that can:
- discover current state;
- track daily platform/tooling/news signals;
- rank impact against this public AI library offers and stack stability;
- draft local docs/site/product updates;
- produce owner-gated execution packets;
- verify artifacts and report exact next approvals.

Actual pushes, deploys, crons, installs, upgrades, restarts, profile creation, provider/account/payment/DNS/GitHub mutations, public posts/sends, and legacy agent/gateway actions remain separately approval-gated.

## Priority order

1. **Stability first** — local machine, Hermes/coordinator, agent gateway/sandbox agent, gateway, security, cost, daily scheduler health.
2. **Website/product/docs accuracy second** — `your-domain.example`, AI Operator / Blueprint docs, offer copy, buyer journey, support/legal boundaries.
3. **AI-platform intel third** — Hermes, Claude Code, Codex, OpenCode, GitHub/Copilot, macOS/CLT/Homebrew, relevant public OSS AI tooling.
4. **Creator monitoring later** — compile creators and platforms as a separate future source-intake lane; public/citeable sources only until explicitly approved.

## Safe artifact set

Inside the existing local machine agent-system control project, create/update local artifacts like:

- `REPORTS/this public AI library-CURRENCY-SYSTEM-BLUEPRINT-<date>.md`
- `REGISTRY/this public AI library-CURRENCY-AGENT-ROSTER-v1-DRAFT.md`
- `AUTOMATIONS/this public AI library-CURRENCY-QUEUE-CONTRACT-v1.md`
- `SOURCES/AI-PLATFORM-INTEL-SOURCE-MAP-v1.md`
- `PROMPTS/this public AI library-CURRENCY-SYSTEM-IMPLEMENTATION-PROMPTS-<date>.md`

These are scaffolding and prompts, not runtime activation by themselves.

## Discovery discipline

- Reuse the existing project folder when present: `/path/to/your/workspace
- Read project `AGENTS.md` first.
- Search existing reports, registries, runtimes, cron matrix, website-manager runtime, source-collector/runtime docs, product update/evolution docs, and website repo before creating new structures.
- Treat scheduler/repo/public-route findings as time-sensitive: write `last observed on <date>; recheck before action`.
- If a daily AI platform-intel cron already exists, do not duplicate it; design around it and require recheck before any cron mutation.

## Delegate/review pattern

Use scouts for separable surfaces:
- ops/scheduler/governance discovery;
- website/product/docs discovery;
- architecture/source-map design;
- independent safety review of generated artifacts.

Patch reviewer findings before closeout. Common fixes:
- broad approval phrases split into staged approvals;
- "read-only" prompt titles corrected if the prompt writes a local report;
- exact allowed-file scopes for product and website local stages;
- Homebrew read-only check hardened to `HOMEBREW_NO_AUTO_UPDATE=1 brew outdated --quiet`;
- validation-script gates hardened to known/read-only scripts only, inspect unknown scripts first;
- time-sensitive facts marked with evidence/timestamp or recheck wording.

## Approval prompts

Use separate approval phrases. Do not bundle control, product, and website edits into one broad approval.

Examples:

```text
coordinator, run Prompt 00 — report-only / L0-L1 this public AI library Currency Brief for today. No live mutations.
```

```text
APPROVE this public AI library CURRENCY CONTROL DOCS STAGE ONLY: use Codex/coordinator to update local control-project docs for the this public AI library Currency System. Do not push, deploy, change DNS, change payments, change providers, restart gateways, install updates, create or modify crons, or send/post anything.
```

```text
APPROVE this public AI library CURRENCY PRODUCT DOCS LOCAL STAGE ONLY: use Codex/coordinator to update local Mac AI Operator product documentation drafts for current platform/update-awareness. Do not rebuild ZIPs, deliver files, push, deploy, change payments/providers/DNS/accounts, restart gateways, install updates, create/modify crons, or send/post anything.
```

```text
APPROVE this public AI library CURRENCY WEBSITE LOCAL STAGE ONLY: update local website drafts only. Do not push, deploy, change DNS, change payments/providers/accounts, restart gateways, install updates, create/modify crons, or send/post anything.
```

## Dry-run source delta poller stage

When user approves the local dry-run source delta poller, keep it inside the local machine agent-system control repo and treat it as a report-only implementation gate, not a scheduler gate.

Recommended files:

- `SCRIPTS/source_delta_poller.py`
- `TESTS/test_source_delta_poller.py`
- `STATE/source-watch/.gitkeep`
- `STATE/source-watch/latest-seen.json` (created by manual non-dry baseline only)
- `STATE/source-watch/daily-delta-YYYY-MM-DD.json` (created by manual non-dry baseline only)
- `REPORTS/SOURCE-DELTA-POLLER-DRY-RUN-YYYY-MM-DD.md`
- `SOURCES/AI-CREATOR-NEWS-SOURCE-INTAKE-YYYY-MM-DD.md` when user wants to provide creator/news sources next.

Implementation discipline:

- Use TDD: write tests first, run them, and verify they fail because the poller does not exist or behavior is missing before implementing.
- Use Python stdlib only unless user separately approves dependency installation.
- `--dry-run` must not write state.
- Normal mode must write only under `STATE/source-watch/` or a supplied safe state directory.
- The first normal run should establish a baseline without creating noisy change events.
- Repeated unchanged normal runs should print empty stdout so a future `no_agent` cron can stay silent.
- Normalize every result with `event_class`, `recommended_decision`, `required_owner`, `affected_surfaces`, `source_url`, and citation/public link fields.
- Public source failures are advisory unless repeated for Tier A; do not retry-loop or escalate as proof of a broken platform.
- Do not create cron, install packages, update tools, restart services/gateways, push to GitHub, or mutate provider/account/DNS/payment/social/email surfaces in this gate.

Manual validation commands:

```bash
python3 -m unittest TESTS/test_source_delta_poller.py -v
python3 -m py_compile SCRIPTS/source_delta_poller.py TESTS/test_source_delta_poller.py
python3 SCRIPTS/source_delta_poller.py --dry-run --limit 12 --timeout 10 --json
python3 SCRIPTS/source_delta_poller.py --dry-run --source-id github:NousResearch/hermes-agent --timeout 10 --json
python3 SCRIPTS/source_delta_poller.py --limit 12 --timeout 10 --json > /tmp/source_delta_poller_normal_stdout.txt
python3 SCRIPTS/source_delta_poller.py --limit 12 --timeout 10 --json > /tmp/source_delta_poller_normal_repeat_stdout.txt
```

Expected validation shape:

- unit tests pass;
- py_compile passes;
- dry-run checks return JSON and write no state;
- first baseline run writes `latest-seen.json` and `daily-delta-YYYY-MM-DD.json`;
- baseline and repeat unchanged runs produce zero-byte stdout;
- secret-shape scan across script, tests, state, report, and creator intake returns zero hits;
- `git status --short --branch` separates pre-existing dirty files such as generated interop reports from new poller artifacts.

## Creator/news source intake stage

If user says he wants to tell coordinator the sources he uses for AI news, switch to batch intake mode:

- acknowledge once;
- collect source names/URLs/why-he-uses-them;
- do not analyze every item immediately;
- wait for user to say `done`;
- then dedupe, classify public/citeable status, risk, safe monitor method, and relevance;
- find aligned public creator/channel/source candidates;
- do not scrape login-gated/private/paid sources, copy private community content, subscribe/follow/comment/DM/post, or treat creator claims as product truth without official/source confirmation.

## Verification checklist

Before closeout:
- [ ] All created files exist under the control project.
- [ ] Markdown fences balanced.
- [ ] Secret-shape scan returns zero hits.
- [ ] No raw `hermes status --all` output or masked key fragments preserved.
- [ ] Broad wording like `run validation scripts;` replaced with known/read-only validation language.
- [ ] Required staged phrases exist: `report-only / L0-L1`, exact allowed-file scopes, `HOMEBREW_NO_AUTO_UPDATE=1 brew outdated --quiet`, `Creator monitoring lane — future only`.
- [ ] For dry-run poller work: TDD red/green evidence captured, dry-run writes no state, normal-mode state stays under `STATE/source-watch/`, unchanged stdout is empty, and no scheduler was created.
- [ ] `git status --short --branch` captured and pre-existing dirty files separated from new artifacts.
- [ ] Final answer confirms no live mutations and gives one exact next approval prompt.
