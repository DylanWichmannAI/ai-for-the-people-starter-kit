# System Archaeology Method

## Worked Example: the user's Feb–May 2026 Stack Evolution

This reference documents the archaeological reconstruction performed on 2026-05-27 to recover the full history of the user's AI operating system from scattered artifacts across multiple collapse/recovery cycles. It serves as a reproducible recipe for similar archaeological work.

---

## Trigger and Scope

**Trigger:** user asked coordinator to "go back to what we were doing prior" after a context switch. The handoff file showed an incomplete archaeological document (`user.md`) in progress.

**Scope:** Reconstruct the complete history of the user's 29-agent system, all business ideas, system architecture evolution, and lessons for the future system.

---

## Evidence Sources Used

| Source | What It Provided | Path/Tool |
|--------|------------------|-----------|
| Handoff file | Current session state, active workstreams, next actions | `~/.agent gateway/handoff/cowork_current.md` |
| Session search | Prior session context, recovery work | `session_search(query="cowork handoff", sort="newest")` |
| Context compaction note | Revealed 77 messages of prior work had been removed | Inline compaction banner |
| Memory | High-level stack evolution facts | Injected `MEMORY.md` |
| Desktop project folders | Business OS work, coaching materials | `/path/to/your/workspace |
| Recovery documents | Post-collapse build plans, truth boards, security worklogs | Referenced in handoff and memory |
| Git history | PR merges, branch states, commit messages | Referenced in memory (79652c8) |
| Skill library | Historical skills, archived references | `skills_list` and `skill_view` |

**Not used (and why):**
- Raw Claude Code transcripts — too voluminous; handoff and memory already distilled key decisions
- Full `~/assistant-config-dir/history.jsonl` — not needed for narrative reconstruction
- Live runtime inspection — this was historical, not current-state verification

---

## Chronological Phases Identified

| Phase | Period | Key Characteristic |
|-------|--------|-------------------|
| **The Build** | Feb–Mar 2026 | 29 agents, 10 squads, 192 skills, aggressive automation |
| **The Audit** | Mar 2026 | 11-session deep audit, security review, 4 agents archived |
| **The Collapse** | Apr 7, 2026 | Migration failure, 29→2 agents, security exposure |
| **The Recovery** | Apr 2026 | GitHub hygiene, security lockdown, history extraction |
| **The Stabilization** | Late Apr–Early May | agent gateway mainline adopted, local machine lockdown, daily crons |
| **The Pivot** | Mid-May 2026 | Scarred Society attempted/abandoned, coaching emerges |
| **The Overhaul** | May 27, 2026 | user requests complete system rethink, 30-year game |

---

## Key Pattern Discovered: Architecturally Impressive, Operationally Empty

The most important finding was not technical but structural:

> Every agent was **theoretically useful but practically unnecessary** at the user's stage.

| Agent Class | What Existed | What Was Missing |
|-------------|--------------|------------------|
| Sales (dwai) | Pitching AI consulting | Actual customers |
| Support (cs) | Ticket-handling bot | Support tickets |
| CRM (apex-crm) | Pipeline stages | Conversions |
| Security (sentinel) | 1,265 findings audited | Active threats to monitor |
| QA (gauge) | Test infrastructure | Production releases |
| Announcers (9) | Discord reporting | Listeners who checked Discord |

This pattern — building infrastructure for a scale that doesn't exist yet — is the recurring failure mode. It caused the collapse and must be explicitly prevented in future designs.

---

## Business Idea Graveyard (with causes)

| Idea | Why It Died | Lesson |
|------|-------------|--------|
| this public AI library Consulting | Pipeline stalled, no conversions | Don't sell what you haven't mastered |
| AI Agent Starter Blueprint | Never launched, pain not processed | Productizing personal struggle requires distance |
| Scarred Society | Scope creep, not the user's lane | Mental health community = liability without credentials |
| Escaping Dopamine | Automated but unmonetized | Content without business model is a hobby |
| Faceless Pages | Parked, never built | Ideas without execution are zero-cost distractions |
| Storyboard Generator | Software idea only | Concept ≠ product |

---

## Output: The Evolution Archive

The final deliverable was a single comprehensive Markdown document:

**Path:** `/path/to/your/workspace

**Sections:**
1. The Original 29-Agent System (full roster, squads, infrastructure)
2. The Collapse (April 7, what happened, consequences)
3. Business Ideas and Projects (every attempt, status, outcome)
4. System Architecture Evolution (7 phases)
5. What Each Agent Was Actually Meant to Do (core thesis + honest assessment)
6. Current State (what runs, what's abandoned)
7. The Thread That Runs Through Everything (user keeps showing up)
8. Implications for the New System (8 design constraints)

**Length:** ~22KB, 8 major sections

---

## Techniques That Worked

1. **Start with the handoff file** — it's the most recent coherent state snapshot
2. **Use session search to find context** — `session_search` with `sort=newest` recovers recent adjacent work
3. **Trust memory for high-level facts, verify with files** — memory had the 29→2 agent collapse fact; I used it as a hypothesis and built evidence around it
4. **Organize by phase, then by category within phase** — chronological narrative + categorical inventory
5. **Be brutally honest about failure** — "architecturally impressive and operationally empty" is the key insight
6. **End with implications, not just history** — every section must inform future design
7. **Do NOT delegate until understanding is complete** — user corrected: "you need to overturn each grain of sand one by one." Deep investigation first, action second. Subagents come only after the archaeological layer is solid.

## Techniques That Didn't Apply Here

- Live runtime inspection (this was historical reconstruction)
- Git history deep-dives (memory and handoff had the key commits)
- Raw transcript extraction (too noisy; handoff was already distilled)
- Cross-machine comparison (all artifacts were on local machine)

---

## When to Reuse This Method

This archaeological method should be reused when:
- the user's stack undergoes another major collapse or pivot
- A new agent/system is being designed and needs to learn from past failures
- user asks "what have I built before?" or "what happened to X?"
- coordinator needs to reconstruct context after a long gap or machine transfer
- A business idea from the past resurfaces and its history needs verification

## When NOT to Use This Method

- For simple "what's the current status?" questions — use live runtime checks
- For forward-only planning with no historical dependency — use `coordinator-orchestration-kernel`
- For single-session recovery — use standard knowledge recovery (section 4 of parent skill)
