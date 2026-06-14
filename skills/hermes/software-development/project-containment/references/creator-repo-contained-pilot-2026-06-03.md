# Creator / hype repo contained-pilot pattern — 2026-06-03

## Trigger
user sends a GitHub repo from a famous creator or trusted cultural source and says variants of: “we are implementing this, don’t tell me otherwise.”

## Durable lesson
Do not waste the first response debating the premise or dampening the momentum. Respect the conviction, then protect the system by routing the idea through containment and verification.

## Pattern
1. Mirror the user’s intent: “Yes — we can implement this, contained.”
2. Separate enthusiasm from trust: creator credibility can justify exploration, not production trust.
3. Intake the repo in a contained path; avoid live-system mutation, public exposure, provider changes, gateway restarts, crons, or pushes until gates pass.
4. Run an evidence-first repo fit check: stars/provenance are context, but local smoke/security/runtime checks decide the gate.
5. If the tool needs an API key/provider, configure only the narrow local endpoint needed for the pilot and avoid printing secrets.
6. Prefer loopback-only pilots for admin/agent consoles until auth, privilege surface, and threat model are understood.
7. Produce a short operator verdict: fit, role in user stack, risks, blocker, next safe gate.
8. If generation/API calls fail due to provider quota/billing, classify it as provider/account state, not app failure.

## Output posture
Use “GO, but contained” when the repo is promising but not production-cleared. Name the exact boundary: local workbench, sandbox, research UI, repo reviewer, etc. Explicitly state what remains closed: public exposure, gateway integration, crons, pushes, restarts, payment/provider mutation.
