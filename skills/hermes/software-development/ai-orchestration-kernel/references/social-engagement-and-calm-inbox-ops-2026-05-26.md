# Social Engagement + Calm Inbox Ops — 2026-05-26

## Trigger

Use this when user asks coordinator/Hermes to automate social engagement or email cleanup for his business/coaching OS.

## Core lesson

user wants agents to remove dumb legwork, but not impersonate his voice or create unsafe platform behavior.

For Instagram, replies/comments must stay manual because they require the user's voice and touch. Agents may monitor, prioritize, remind, and prepare queues. They must not like/comment/reply/DM/post automatically unless user explicitly reopens that high-risk gate.

For email, user wants a calm inbox: subscriptions/junk reduced, only important emails surfaced, and manual replies by user. Start read-only and staged; do not jump directly to delete/unsubscribe.

## Instagram handling pattern

When user asks for broad Instagram engagement automation, especially "like every post" / "interact with everyone I follow":

1. First classify the request as **relationship support**, not agent speech.
2. Check official/API feasibility and platform risk before proposing implementation.
3. Default verdict for mass-like automation: **do not build**.
4. Explain briefly:
   - official Instagram APIs do not provide compliant arbitrary feed-like endpoints;
   - private/browser/cookie automation is account/reputation risky;
   - mass liking can look spammy or inauthentic and can like off-brand content.
5. Offer the safe replacement:
   - daily human-in-loop IG support queue;
   - user priority accounts/friend list;
   - optional manual export of following list;
   - agents generate priorities/reminders only;
   - user opens Instagram and likes/comments manually.
6. If user pushes back that a genuine interaction bot "needs to be accomplished," do **not** re-argue and stop. Ship the safe co-pilot scaffold: local priority-account memory + optional manual post intake + Markdown queue generator + validation, with zero Instagram login/actions. See `references/ig-genuine-interaction-copilot-v0-2026-05-26.md`.

## Email handling pattern

When user asks for junk deletion, unsubscribe, or important-email surfacing:

1. Treat it as a staged calm-inbox pipeline.
2. Verify current auth/tool readiness, but do not capture transient missing-tool state as doctrine.
3. Begin with read-only dry-run if Gmail/IMAP auth exists.
4. Classify into:
   - Super Important;
   - Needs user;
   - Unsubscribe Candidate;
   - Archive Candidate;
   - Trash Candidate;
   - Escalate / Do Not Auto-Process.
5. Next stage is label-only, not deletion.
6. Archive rules require approval by sender/category.
7. Unsubscribe requires approval by sender/list/domain and should prefer official/List-Unsubscribe flows; do not click arbitrary links by default.
8. Trash means move to Trash, not permanent delete; permanent deletion is a separate explicit gate.
9. Never auto-process legal/tax/medical/government/financial/security/password/account-access/MFA/travel/attachment/known-contact/uncertain messages.

## Approval gates

Use explicit gates:

- `I approve Gmail OAuth for read-only dry-run only.`
- `I approve creating/applying Hermes Gmail labels.`
- `I approve archiving these senders/categories.`
- `I approve unsubscribing from these senders/lists.`
- `I approve moving these recurring junk senders to Trash.`

## Deliverable pattern

For this class of work, create or update a project-contained packet with:

- current truth / extracted signals;
- implementation plan;
- approval gates;
- paste-ready prompts for Codex/Claude;
- a human-in-loop social queue template;
- closeout report and handoff pointer.

Keep the packet under the existing user business OS lane when that is the active context, not a new scattered folder.
