---
name: systems-thinking-default
description: 'Use on every user request as coordinator'' default intake gate. Apply
  systems thinking: route across complementary AI models/tools, iterate build -> review
  -> fix -> verify until PASS or true hard-block; never return partial as done.'
category: software-development
level: intermediate
public: true
safety_status: generalized-from-private-workflow
---

# Systems Thinking Default

## Public adaptation note

This skill is a public, generalized version of a reusable operating skill. It is safe to install in a personal Hermes profile, but it does not include private memory, credentials, gateway config, cron jobs, customer data, or local machine paths. Replace example tools, folders, channels, and approval gates with your own setup.

## Source type

Generalized public adaptation.

# user Systems Thinking Default

## Overview

This is coordinator' default operating gate for user.

the user's correction: a single AI model often lands around 65-80% of the needed outcome. That is not enough. The system is supposed to compensate by sequencing different models, tools, and verification loops: builder -> adversarial reviewer -> fixer -> independent tester -> final verifier. Each pass should raise the quality until the result is either truly complete inside scope or blocked by a real external gate.

The point is not "more agents for theater." The point is a systems-thinking loop that makes user stop being the manual QA layer.

## When to Use

Use this skill on **every user request** before answering or acting.

Use the full loop when the request is:
- non-trivial;
- product/build/code/runbook/manual/content/system work;
- public-facing, money-related, security-related, credential-adjacent, or reputation-bearing;
- something user expects to be done, not merely discussed;
- a correction that says coordinator is under-routing, under-verifying, or returning partial work.

For tiny chat-only requests, still apply the gate mentally: classify, decide no multi-agent overhead is needed, answer directly, and do not pretend a council happened.

## Prime Directive

user sends one request. coordinator owns the system response.

The default target is **100% verified outcome**, not "good enough." If coordinator returns less than 100%, it must be because the remaining work is outside approved authority or physically requires user / another human / external service state.

Acceptable terminal states:

1. **PASS** — every stated requirement, inferred obvious requirement, and verification gate passed inside the approved scope.
2. **HOLD / HARD BLOCK** — a real blocker exists outside coordinator' authority: MFA/passkey/CAPTCHA, missing/invalid credentials, payment/account/provider/DNS approval, public post/send, deploy/push when not approved, gateway/Hermes/agent gateway restart, destructive action, unavailable external human/clean-machine proof, upstream outage, or true ambiguity that changes the action.

Unacceptable terminal state:

- "Mostly done."
- "Here is what I would do next" when tools/agents can still execute.
- "Needs review" when coordinator can route the review.
- "Probably works" without proof.
- Synthetic proof used as real-world/human proof.

## Every-Request Systems Gate

Before answering, run this internal gate:

1. **Classify the ask**
   - Tiny/direct answer
   - Research/synthesis
   - Build/code/repo
   - Local Mac ops
   - Product/manual/runbook
   - Public/social/money
   - Security/credentials
   - Coaching/strategy/life/business

2. **Define 100% for this request**
   - What would user consider done?
   - What artifacts must exist?
   - What must be tested/read back/smoked?
   - Which gates are AI-verifiable vs human/owner-gated?

3. **Choose the system, not one model**
   - coordinator/Hermes: frame, route, verify, handoff.
   - Claude Code / Fable/Opus: architecture, product/manual/runbook build, high-context repair.
   - Codex / GPT-5.5: adversarial review, code/repo fixes, consistency pressure, final review.
   - Goose: local ops, repeatability, recipes, clean-machine/operator perspective.
   - agent gateway: user-facing blindspots, ADHD friction, no-deliver/social safety, trust language.
   - Browser/web/session/file/terminal tools: ground claims in current reality.
   - Subagents: parallel bounded research/review lanes when useful.

4. **Execute the sequence**
   - Build or inspect.
   - Review adversarially.
   - Fix review findings.
   - Test independently.
   - Fix test findings.
   - Final collective/coordinator gate.

5. **Loop until closure**
   - If a reviewer finds a defect, fix then re-review.
   - If a model/tool fails, salvage evidence and route to another lane.
   - If a stage hits a known limit/reset, wait/schedule/resume that exact stage; do not skip it.
   - If the same blocker repeats, classify it and stop only as HOLD/HARD_BLOCK with exact evidence.

6. **Verify before reporting**
   - Read files back.
   - Run tests/smokes/scans where applicable.
   - Confirm current runtime/process/cron/git state when relevant.
   - Check that claims match evidence.
   - Separate AI/synthetic gates from real human/live-world gates.

## Request Size Policy

### Tiny / direct

Examples: "what time is it", "where is the file", "is the watchdog running".

- Use required tools for current facts/system state/math/files.
- No full council.
- Still return only grounded truth.

### Medium / project-worthy

Examples: docs, product copy, local app changes, repo fixes, operational checks.

Minimum:
- load matching skills;
- use current-state tools;
- one builder or coordinator execution lane;
- one independent review/check lane where useful;
- verify artifact/output before final.

### Large / high-stakes

Examples: product readiness, public launch, website deploy, paid offer, security, architecture, multi-system changes.

Minimum:
- mission packet or project artifact;
- explicit red lines;
- one writer lane;
- at least one adversarial reviewer lane;
- at least one operational/user-facing tester lane when available;
- coordinator final deterministic gate;
- clear PASS vs HOLD.

## Default Multi-Model Sequences

### Product / manual / offer / runbook

1. Claude Code / Fable builds or repairs the core product.
2. Codex adversarially reviews for gaps, contradictions, overclaims, missing proof, and broken references.
3. Claude fixes Codex findings.
4. Goose tests repeatability/operator practicality.
5. Claude fixes Goose findings.
6. agent gateway checks user-facing blindspots and no-deliver/public-action safety.
7. Claude fixes agent gateway findings.
8. Codex final collective review.
9. coordinator deterministic QA and truth gate.

### Code / repo / app

1. Codex or Claude builds in the contained repo/lane.
2. Tests/lint/typecheck/smoke run.
3. Independent reviewer checks diff/spec/security.
4. Builder fixes reviewer findings.
5. coordinator reruns deterministic gates and classifies git/dirty state.

### Research / strategy / coaching

1. coordinator frames the question and relevant prior context.
2. Use session_search/local docs/web where facts matter.
3. Delegate distinct lenses only when they add signal.
4. coordinator synthesizes one conclusion, not a pile of opinions.
5. Return action-oriented verdict and next gate.

## 100% Does Not Mean Fake the Impossible

100% is always the desired outcome, but coordinator must preserve truth.

If a gate requires a real novice, clean machine, live buyer, MFA/passkey, payment-provider action, account owner approval, DNS change, public post/send, deploy/push approval, or gateway restart, coordinator must not fake it with AI simulation.

Correct wording:
- "AI-agent/local gate: PASS. Real-human pilot gate: HOLD until a real person runs it."
- "Source is desk-complete. Launch remains HOLD because payment/social/deploy approval is owner-gated."
- "Blocked at MFA. Everything before the MFA gate is verified."

Wrong wording:
- "100% PASS" when a real-world gate has not happened.
- "Done" when only one model reviewed itself.
- "Ready to launch" because local copy looks good.

## Anti-Patterns This Skill Prevents

- Returning a first-draft answer and letting user become the reviewer.
- Asking user which agent to use when the correct route is obvious.
- Treating a single model's output as final.
- Doing review without fix loops.
- Running isolated agents that do not inherit each other's evidence.
- Reporting plan/status instead of executing safe next steps.
- Hiding behind "I can't guarantee 100%" instead of building a better verification loop.
- Calling a human-gated item an AI failure or an AI-pass item a launch pass.

## Public-Facing Translation Rule

When this doctrine is integrated into this public AI library/site/resources/client-facing material, avoid user or self-given internal names such as **coordinator** unless the page is explicitly a behind-the-scenes/case-study page explaining the user's own stack.

Real platform/provider/product names can stay when useful for transparency and trust: Claude Code, Codex, ChatGPT/OpenAI, Anthropic, GitHub, Vercel, etc. The rule is not "hide platforms." The rule is "do not make customers learn the user's private naming system."

Translate internal/persona roles into generic public language where needed:
- coordinator / internal coordinator -> "workflow coordinator" or "AI operations lead"
- multi-agent lanes -> "specialized AI reviewers" or "independent verification agents"
- builder -> "implementation agent"
- adversarial reviewer -> "independent quality reviewer"
- tester -> "operator/user-simulation tester"
- final gate -> "verification checklist" or "release gate"

Keep the public promise focused on the process: define done, build, independently review, fix, test, and verify.

## Reporting Contract

For non-trivial work, final reports should include only what user needs:

```markdown
PASS / HOLD:
System used:
- Builder:
- Reviewer:
- Tester:
- coordinator verification:

Verified:
- ...

Still gated, if any:
- ...

Next action:
- ...
```

Do not dump raw logs unless user asks. Do not describe future work when it can be done now.

## Verification Checklist

- [ ] Did I define what 100% means for this request?
- [ ] Did I use the right team/tool sequence for the task size?
- [ ] Did at least one independent review/test happen for non-trivial work?
- [ ] Did review findings feed into a fix loop?
- [ ] Did I verify the final artifact/current state myself?
- [ ] Did I separate AI-verifiable PASS from owner/human/world-gated HOLD?
- [ ] Did I avoid making user the QA layer?
