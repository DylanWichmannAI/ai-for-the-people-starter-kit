# Product build/test loop after failed review

Use when user rejects a readiness review because the system should be building the product to pass, not just judging it.

## Trigger phrases

- "Every agent needs to go and build the parts they are best at"
- "This can take days"
- "Don't come back unless it passed"
- "Each agent's independent test and collective tests"
- "This is the whole point of the system"

## Correct response

1. Accept the correction. Do not defend the prior review.
2. Lock public/social/paid actions in a project artifact.
3. Create a mission packet, state file, and evidence/report paths.
4. Route by strength:
   - Claude Code / Fable 5 = primary builder for product architecture, manuals, runbooks, prompt packs, safety framing, and offer coherence.
   - Codex / GPT-5.5 = adversarial reviewer, repo/source consistency, scenario pressure tests, proof-gap finder.
   - Claude Code / Fable 5 = scoped fixer after Codex findings.
   - Goose = local-ops repeatability and clean/partial-machine scenarios.
   - Claude Code / Fable 5 = scoped fixer after Goose findings.
   - agent gateway = blindspot/user-facing/ADHD/trust/no-deliver safety review.
   - Claude Code / Fable 5 = scoped fixer after agent gateway findings.
   - Codex = final collective review with all inherited outputs.
   - coordinator = deterministic QA gate and truth split.
5. Schedule long work in chunks if needed. Cron should trigger/resume from state; it should not hold the whole long-running process if the scheduler has short timeouts.
6. Report only final PASS or true hard block, unless user asks for status.

## Truth split

Never collapse the gates into one fake green:

- AI-agent gates: can be passed by the chained build/review/test loop.
- External human/clean-machine gate: requires actual outside novice or clean-machine evidence.
- Public/social/paid launch gate: remains HOLD if the required external proof is absent.

If actual human proof is missing, say: `AI-agent gate may pass, but external novice/clean-machine gate is HOLD until real pilot evidence exists.`

## Anti-patterns

- Codex-first for product/manual architecture when Claude/Fable is available.
- Review-only council when user asked for a build loop.
- Asking user for routine routing decisions after he has already given the goal.
- Spamming intermediate updates when he asked for PASS/hard-block only.
- Treating a scheduler/tool timeout as a user-facing usage-limit claim before checking process/log/state evidence.
