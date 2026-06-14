---
name: team-review
description: Use when user asks for a team/council/all-hands review of results, plans,
  closeouts, launches, or options. Every member receives the full result set and reviews
  the whole thing from their own perspective; do not split the packet into isolated
  fragments.
category: software-development
level: intermediate
public: true
safety_status: generalized-from-private-workflow
---

# Team Review

## Public adaptation note

This skill is a public, generalized version of a reusable operating skill. It is safe to install in a personal Hermes profile, but it does not include private memory, credentials, gateway config, cron jobs, customer data, or local machine paths. Replace example tools, folders, channels, and approval gates with your own setup.

## Source type

Generalized public adaptation.

# Team Review

## Overview

Team Review is the user's full-context council pattern.

The point is **not** to divide the work into fragments. The point is to give the same complete packet to multiple team members, let each member review the whole thing through their own lens, then bring the perspectives together into one synthesis.

Use this when user says things like:

- "send it to the team"
- "all hands"
- "come together and discuss"
- "everyone should look at the full result"
- "no splitting it"
- "review the results from each member's perspective"
- "team review"

## Core Rule

**Every reviewer gets the full packet.**

Do not assign one member only security, another only UX, another only code, etc. They may each emphasize their natural strengths, but each member must review:

1. The full result set.
2. The stated goal.
3. The evidence and verification logs.
4. The red lines / blocked actions.
5. The remaining caveats.
6. The actual decision user needs.

## Default Team Perspectives

Use real team resources when available and safe. If a teammate/tool is unavailable, mark it honestly instead of pretending.

- **coordinator / Hermes — chair + verifier**
  - Frames the packet, red lines, and decision.
  - Verifies evidence handles after workers report.
  - Produces final synthesis.

- **Claude / Opus-style strategy reviewer**
  - Reviews the full packet for strategic fit, coherence, client-readiness, and overclaiming.
  - Asks: "Is this the right thing, honestly ready, and aligned with the user's direction?"

- **Codex-style repo / implementation reviewer**
  - Reviews the full packet for build/test/source/diff/deploy-package risk.
  - Asks: "Do the technical receipts actually prove what the report claims?"

- **Goose-style local ops reviewer**
  - Reviews the full packet for Mac-local process hygiene, operator steps, install flow, and repeatability.
  - Asks: "Could user or a first client run this without hidden local-state traps?"

- **agent gateway / blindspot reviewer**
  - Reviews the full packet for language, user-facing trust, ADHD friction, drift, and blind spots.
  - Asks: "What are we missing because the team is too close to the work?"

Not every review needs every member. For medium work, use at least two independent reviewers plus coordinator. For high-stakes/product/public/money/security work, use the full council or explicitly record why a member was not used.

## Workflow

### 1. Build the Full Packet

Collect a compact packet before dispatching reviewers:

- Goal / original request.
- Final reported result.
- Evidence files or URLs.
- Current runtime state if relevant.
- Git state if relevant.
- Red lines / actions not taken.
- Open caveats and owner gates.

Do not dump raw logs into chat. Put long evidence in files and summarize with paths.

### 2. Dispatch Full-Packet Reviews

For each member, provide the **same packet**, then add the member's perspective prompt.

Template:

```text
You are reviewing the SAME full packet as every other team member. Do not assume another reviewer is covering a section for you. Review the entire packet from your perspective.

FULL PACKET:
[goal, result, evidence, status, caveats, red lines]

YOUR PERSPECTIVE:
[Claude strategy / Codex repo / Goose ops / agent gateway blindspot]

Return:
- Verdict: PASS / HOLD / PASS WITH CAVEATS
- Strongest evidence for the verdict
- Top risks or contradictions
- What you would ask coordinator to verify before telling user
- One-sentence recommendation
```

### 3. Real-World Prompt / Blueprint Testing

If the reviewed artifact includes prompts, blueprints, manuals, runbooks, templates, workflows, or user-facing setup instructions, reviewers must **run scenario tests**, not only read the prose.

Minimum standard:

- Every participating reviewer receives the same full packet and must run the relevant scenarios end-to-end from their own lens.
- Use realistic filled-in inputs, including one normal happy-path case and one red-line/risky case.
- For prompts: paste/fill the prompt and judge the actual output shape, refusal behavior, owner gates, and missing context.
- For blueprints/manuals: walk the steps as the target user would, checking prerequisites, expected outputs, failure paths, and whether a novice could tell PASS vs HOLD.
- If an actual external/user/clean-machine run is not possible, label the result **synthetic scenario test** and keep any human/clean-machine/public-readiness claim on HOLD.
- Do not count a reviewer as complete until it returns scenario results, verdicts, blockers, and a recommendation.

### 4. Beginner Public-Launch Simulation When Audience Is Non-Technical

If the reviewed artifact is a public beginner offer, free guide, Instagram share, landing page, or pilot funnel, run a beginner-simulation pass before final verdict.

Use `references/beginner-public-launch-simulation.md` for the detailed pattern.

For public websites/landing pages that may be shared through Instagram, WhatsApp, iMessage, X, LinkedIn, Facebook, Slack, or Discord, also run the social/link-preview gate in `references/web-social-preview-check.md`. A site can pass live browsing while polished social launch remains HOLD because the OG/Twitter preview image is placeholder-quality.

Minimum check:

- Would a non-dev beginner know the first safe action in the first 2 minutes?
- Could the copy make them think they need terminal/install/secrets/Codex/Hermes/agent gateway/operator setup before starting?
- Is the advanced path clearly marked later, pilot-only, or assisted?
- Does the final verdict split local/patched readiness from live/public/social/paid readiness?

If the beginner path is confusing, patch the copy or artifact first, then re-run the council. Do not call it Instagram-ready while the live/public page lacks the safety markers.

### 5. Come Together

coordinator synthesizes all reviews into one council result:

- Where reviewers agree.
- Where reviewers disagree.
- Which disagreement changes the decision.
- What coordinator independently verified after the reviews.
- Final verdict and next action.

Never average away a blocker. One credible P0/P1 blocker means HOLD until resolved or explicitly owner-gated.

### 5.5 Convert Failed Product Review Into Build/Test Loop

If user challenges a product review because it only judged readiness instead of making the product pass, do **not** defend the review or return another static synthesis. Switch from review mode to an autonomous build/test loop.

Use this pattern for free/paid products, public resources, manuals, setup guides, prompt packs, or offer ladders:

1. **Lock public action first.** Write a launch/social HOLD artifact in the project folder: no posting, sending, paid push, deploy, payment/provider/account mutation, or “better than free” claim until gates pass.
2. **Assign builders by strength.** Reviewers are no longer only critics. For product/architecture/manual/runbook work, user corrected the default route: **Claude Code / Fable 5 builds first**, then Codex reviews adversarially, then Claude fixes.
   - Claude Code / Fable 5 patches the free/paid product architecture, manuals, prompt packs, runbooks, templates, safety gates, and pilot/evidence harnesses.
   - Codex/GPT-5.5 reviews adversarially for implementation gaps, repo/source consistency, red-line failures, proof gaps, and weak tests.
   - Claude Code / Fable 5 applies scoped fixes after Codex, Goose, and agent gateway findings.
   - Goose/ops lane tests repeatability, local setup, clean/partial-machine scenarios, and novice handrails.
   - agent gateway/blindspot lane checks user-facing language, ADHD friction, trust, and hidden advanced dependencies.
   - coordinator chairs, verifies, blocks red lines, and runs deterministic QA.
3. **Chain evidence.** Each later agent receives the prior outputs or their synthesis. The final council is not independent fragments; it is a handoff chain where fixes and critiques accumulate. Do not count isolated PASSes as a collective pass.
4. **Let agents fix safe local blockers.** Within contained project/product files, allow local patching of manuals, prompts, runbooks, templates, tests, and scorecards. Keep public/deploy/payment/provider/social/restart/credential/destructive actions gated.
5. **Use scheduled chunks for long runs.** If the loop may take hours or hit tool/context limits, schedule a silent watchdog/runner that resumes from a state file and prints only on final PASS or hard-block. Do not spam user with mid-loop progress.
6. **Do not fake real-world proof.** AI scenario tests can pass AI-agent gates. If the gate requires an actual human, external novice, or clean machine, label that separately and keep the human/clean-machine public launch gate HOLD until real evidence exists.

### 6. Final Output to user

Use this shape:

```markdown
## Team Review — [topic]

**Final verdict:** PASS / HOLD / PASS WITH CAVEATS

**How it was reviewed:**
- coordinator: [chair/verifier]
- Claude-style: [verdict]
- Codex-style: [verdict]
- Goose-style: [verdict]
- agent gateway-style: [verdict]

**Council synthesis:**
- Agreement:
- Tension/disagreement:
- coordinator verification:
- Decision:

**Still gated:**
- [commit/push/deploy/payment/provider/DNS/etc.]
```

## Red Lines

Team Review does not itself approve dangerous actions.

Still require explicit user/owner approval for:

- Commit/push/merge/tag/release.
- Public deploy or DNS changes.
- Payment/provider/account changes.
- Credential handling or secret movement.
- Social/email/public messages.
- Hermes/agent gateway/gateway/service restarts.
- Destructive filesystem actions.

## Common Pitfalls

1. **Splitting the packet.**
   - Wrong: "Codex only looks at code, Goose only looks at ops."
   - Right: everyone sees all results; each emphasizes a lens.

2. **Fake council.**
   - Wrong: claiming Claude/Codex/Goose/agent gateway reviewed when they did not.
   - Right: label actual tools used, simulated perspectives, skipped members, and why.

3. **Consensus theater.**
   - Wrong: forcing a PASS because most reviewers passed.
   - Right: keep HOLD if one credible blocker remains.

4. **Raw log overload.**
   - Wrong: sending every log line to every worker and user.
   - Right: send a compact packet with evidence paths; read raw logs only when needed.

5. **Letting review become more building.**
   - Wrong: reviewers start broad edits or new architecture.
   - Right: reviewers are read-only unless coordinator explicitly assigns a fix lane.

6. **Confusing local readiness with public release.**
   - Wrong: local PASS means deploy is approved.
   - Right: local PASS can still leave commit/push/deploy/payment/DNS gated.

7. **Counting non-verdicts as participation.**
   - Wrong: accepting a reviewer output that only plans, asks for "go", emits tool-call JSON, times out, or hits an action limit.
   - Right: rerun with a direct no-tools verdict prompt, continue the same session with explicit "go" when needed, or mark that member unavailable. A member has not participated until it returns an actual verdict and risks.

8. **Letting full-packet review timeouts kill the council.**
   - Wrong: after Codex/Claude/Goose/agent gateway stalls on the full packet, either pretending it participated or stopping without synthesis.
   - Right: keep the full packet as evidence, then create a compact direct digest from already-verified facts and ask for a no-tools verdict. Use `references/direct-digest-rerun-pattern.md` for the exact retry pattern and layered launch-readiness wording.

9. **Stopping at HOLD when user asked for the system to build.**
   - Wrong: producing a better readiness report while the product still cannot pass real-world gates.
   - Right: lock public/social action, switch reviewers into builder/tester lanes, chain outputs between agents, patch safe local artifacts, and run scheduled chunks until final PASS or hard-block. For the Claude-first correction, see `references/product-build-test-loop-after-failed-review.md`; older/general pattern: `references/product-build-test-loop.md`.

10. **Blanket “ready” language on layered launch gates.**
   - Wrong: saying “100% ready” when only local/deploy/private-push gates passed.
   - Right: split verdicts by layer: local controlled use, deploy-source readiness, private repo push readiness, and public repo visibility. One blocker can HOLD only the public layer without invalidating deploy/local passes.

11. **Letting advanced operator language scare beginners.**
   - Wrong: a public beginner page mentions terminal installs, secrets, Codex, Hermes, agent gateway, or an operator stack before the user has a tiny no-install win.
   - Right: hero/first section says the beginner first step is no-install and human-approved; deeper operator setup is clearly later, pilot-only, or assisted. See `references/beginner-public-launch-simulation.md`.

12. **Forgetting social/link-preview readiness.**
   - Wrong: calling a public website fully launch-ready because routes, build, mobile, and browser visuals pass.
   - Right: inspect OpenGraph/Twitter metadata and visually verify the preview image. A valid `og:image` returning 200 can still be a placeholder; split `live browsing PASS` from `polished social/link-preview HOLD`. See `references/web-social-preview-check.md`.

## Verification Checklist

- [ ] Full packet assembled.
- [ ] Every reviewer received the whole packet.
- [ ] Reviewer participation is honest: actual / simulated / skipped.
- [ ] Each reviewer returned a verdict and risks.
- [ ] coordinator verified material claims after reviewer reports.
- [ ] Final synthesis names agreement and disagreement.
- [ ] Dangerous/public actions remain gated unless explicitly approved.
