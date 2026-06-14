# Tool-cap cron chain for public-launch readiness

Session pattern: this public AI library free-plus-paid public-launch readiness after a live Telegram turn repeatedly hit tool-call limits before final verification could complete.

## When to use

Use this pattern when a launch/readiness lane requires many final checks and the live session is likely to hit tool caps again:

- deterministic rebuild/type/lint/secret/route/browser checks;
- buyer/download or first-use simulation;
- independent security/privacy + buyer-success + technical reviews;
- repair/reverify loop;
- final client-install/readiness closeout.

## Preferred structure

Create bounded one-shot cron jobs instead of one broad recurring job:

1. **Deterministic evidence job**
   - Build/type/diff/gitleaks.
   - Local route/redirect/link checks.
   - Browser/CDP layout at relevant widths.
   - Served-output privacy/safety scan.
   - Buyer/download or inline first-use simulation.
   - May make source-safe local fixes only for clear P0/P1 blockers, then rerun checks.

2. **Independent review job**
   - Read-only.
   - Use delegate subagents for privacy/security, buyer-success/docs, technical/routes/layout, and claim/safety.
   - Attempt Claude Code Fable 5, Codex, and Goose read-only reviewers when configured, but skip safely if auth/interactive state blocks them.

3. **Repair + full reverify job**
   - Exactly one writer.
   - Patch only confirmed P0/P1 source/docs blockers.
   - Rerun full gates after the final edit.
   - Run final read-only reviewers.

4. **Final closeout job**
   - Directly reverify volatile gates.
   - Only say `YES — 100% LOCAL READY for client installs / first-client use` if every final gate passes.
   - Keep public deploy/payment/provider/DNS/social/email/gateway-restart gates closed unless user explicitly approves them.

## Scheduling nuance

Hermes `context_from` is evidence injection, not dependency orchestration:

- It injects the most recent completed output from upstream jobs if present.
- It does **not** wait for the upstream job to finish.
- It does **not** auto-trigger the next job when the previous job finishes.

For most user launch sprints, use tighter buffered one-shot schedules and instruct downstream jobs to HOLD if upstream evidence is missing. If true finish-triggering is required, use a single controller/no-agent wrapper script that sequentially launches phases and waits between them, but accept the tradeoff: less clean per-phase reporting and more hang/inspection complexity.

## Restarting a partially completed numbered chain

When usage limits or tool caps interrupt a chain after some original rounds already ran, do **not** restart numbering from `R1` as if nothing happened. Preserve the user's mental model and the original phase numbers:

1. Inspect prior outputs first and identify what each old round actually completed vs missed.
2. Name restart jobs by the original phase they are resuming, e.g. `restart R2 — finish old R1 leftovers + independent review`, `restart R3 — repair/reverify`, `restart R4 — final closeout`.
3. If a restart job combines leftover work from two earlier phases, say that explicitly in the job name or first status report; do not let user think old Round 1 was blindly rerun.
4. After manually triggering a one-shot job with `cron run`, verify it completed by checking `cron list` and the output file; one-shot jobs may disappear from the active list before the next status check.
5. In user status, answer in chain coordinates: `old R1 status`, `restart job just run`, `current phase now`, `where R4/final closeout is`, and next scheduled time.

## User-facing report standard

Give user concrete timing:

- when the first cron starts;
- expected runtime per phase;
- best check-back windows;
- final expected verdict window.

Do not describe the cron chain as “100% ready” until the final closeout job has returned the exact verified verdict. Before then, say verification is in progress and public deploy remains HOLD.
