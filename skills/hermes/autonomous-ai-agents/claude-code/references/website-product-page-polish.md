# Website Product-Page Polish via Claude Code

Class-level pattern for the user's product-site and landing-page redesign work, especially `your-domain.example` and similar sales pages that must look designed rather than AI-generated.

## Trigger
Use when user asks Claude Code / coordinator to make a website, landing page, product page, or offer page look better, more premium, less generic, less “AI-built,” or closer to top creator / Framer / 21st.dev / UI/UX Pro Max quality.

Strong trigger phrases:
- “make the website look good”
- “not look super AI built”
- “use UI UX Pro Max”
- “21st.dev” / “21st dev” / “Magic MCP”
- “Framer” / “Framer Motion” / “Motion”
- “how the best creators build websites in Claude Code”

## Key correction from user
Do **not** reduce this class of task to generic Stripe/Linear/Vercel inspiration. user expects the modern Claude Code website-builder stack:

1. UI/UX Pro Max as the design-system / taste engine.
2. 21st.dev Magic MCP as component generator/source **if already connected**.
3. Framer/Motion principles for premium interactions.
4. Screenshot/browser visual iteration until it stops looking like AI slop.
5. Human, truth-safe copy that does not add hype or fake proof.

If coordinator gives only a “clean SaaS landing page” prompt, that under-shoots the request.

## Core workflow
1. Keep coordinator in reviewer/prompt-crafter mode unless user explicitly asks coordinator to edit the website repo.
2. Create a dedicated handoff folder outside the target repo, e.g. `/path/to/your/workspace
3. Put the actual website repo path in the handoff, and tell Claude Code to open there:
   - `/path/to/your/workspace
4. Split prompts into phases:
   - `01-...PLAN...md`: read-only explore/diagnose/plan; no edits.
   - `02-...EXECUTE...md`: approved local edits only.
   - optional `03-...REVIEW...md`: QA/fix pass after first implementation.
5. Include an acceptance-check file with commands and visual QA criteria.
6. Have Claude Code explicitly report stack availability without exposing private values.
7. Have user/coordinator review the plan before Claude Code executes.
8. After Claude Code edits, route back to coordinator for source/visual/copy/security review before push/deploy.

## Skill readiness gate — must happen before edits
Before accepting a Claude Code visual-polish plan or letting Claude edit website files, make Claude verify the exact skills/tools it will rely on. If a required Claude-side skill is missing but exists in Hermes, install/copy it first and then revise the plan.

For the user's pro-creator website polish lanes, the readiness check should include:
- `ui-ux-pro-max`: should be enabled as `ui-ux-pro-max@ui-ux-pro-max-skill` when available; use it as the primary taste/design-system source.
- `frontend-design`: should exist under `/path/to/your/workspace use it as the secondary production-UI skill.
- `humanizer`: if missing under `/path/to/your/workspace copy/install from `/path/to/your/workspace to `/path/to/your/workspace then use it only for restrained copy cleanup within approved copy bounds.
- `popular-web-designs`: if missing under `/path/to/your/workspace copy/install from `/path/to/your/workspace to `/path/to/your/workspace preserving `templates/` such as `framer.md`, `linear.app.md`, `vercel.md`, `stripe.md`, and `apple.md`.
- `21st.dev Magic MCP`: use only if already connected; do not configure MCP or ask user for private values inside a website-polish lane.

If Claude reports “humanizer not visible” or “popular-web-designs not visible,” do not downgrade to a purely manual pass without first trying the Hermes-to-Claude skill copy above. After the skill check/install, require a revised plan with a short `Skill readiness` section before execution.

Also check for scope contradictions in the plan before approval. Example: if the plan says `index.html` is untouched but later lists an `index.html` edit, force a revision. Default sales-page polish scope is `agent-blueprint.html`, `agent-blueprint-story.html`, `style.css`, and `script.js` only if needed; index/nav changes require explicit approval as a separate scope item.

## Stack usage order

### 1. UI/UX Pro Max
Use as the primary taste/design-system source. Claude should lock a design direction before touching CSS:
- brand mood;
- typography;
- palette;
- spacing/radius/shadow system;
- CTA style;
- section rhythm;
- product visual motif;
- anti-patterns to avoid.

If UI/UX Pro Max is installed as a Claude plugin/skill, tell Claude to consult it. If script paths are available, Claude may use read-only design-system generation, but do not require path-specific commands unless verified in the session.

### 2. 21st.dev Magic MCP
Use only if already connected in Claude Code.

Good uses:
- hero patterns;
- navs;
- product/pricing cards;
- timelines;
- feature sections;
- CTA/delivery blocks.

Safety:
- Do not ask user for private keys in chat.
- Do not print or log private values.
- Do not edit MCP configuration inside a website-polish task.
- If Magic is unavailable, continue with UI/UX Pro Max + hand-coded static HTML/CSS.
- If Magic returns React/Tailwind but the production repo is static, translate the pattern into semantic HTML/CSS unless user explicitly approves a framework migration.

### 3. Framer / Motion
For static repos, treat Framer/Motion as an interaction-design reference, not a package to install.

Allowed in static HTML/CSS work:
- subtle CSS hover states;
- transform + opacity reveals;
- 120–220ms microinteractions;
- `prefers-reduced-motion` support;
- no scroll-jacking.

Do not install `framer-motion`, add React/Next/Tailwind/shadcn, or create a new build pipeline in a static production repo without separate approval.

### 4. Design references
Use reference libraries as taste constraints, not copy sources:
- Framer: dark cinematic craft, product-forward hero, tight type, restrained blue accent.
- Linear: dark precision, semi-transparent borders, disciplined hierarchy.
- Vercel: developer-grade cards, typography, whitespace.
- Stripe: trust and checkout clarity.
- Apple: cinematic spacing and restraint.

## Existing richer-stack repo caution
If `/path/to/your/workspace exists, it may be useful as a read-only visual/component reference because it has a Next/Framer/Motion stack. But do not deploy/copy it as-is. Check copy safety first; old V2 sites may contain risky claims such as “fully autonomous,” “automate 80%,” or “zero downtime.” Treat V2 migration as a separate approved lane.

## Prompt content to include
A good Claude Code plan prompt includes:
- exact target repo path;
- exact files to read;
- handoff docs to read;
- read-only reference repo paths if relevant;
- stack availability summary requirement;
- lane choice: static polish now vs separate V2 migration later;
- design-system proposal;
- section-by-section change plan;
- red lines;
- verification plan;
- stop-before-editing instruction.

A good execute prompt includes:
- exact files allowed to edit;
- exact files read-only;
- no package/build-system changes unless approved;
- no provider/payment/social/deploy changes;
- visual priorities;
- copy boundaries;
- acceptance checks;
- final answer format.

## Common visual fixes for “AI-built” pages
- Make the product tangible with HTML/CSS product mockups: document stack, checklist preview, 7-day tracker, source-of-truth folder, ZIP/package preview.
- Strengthen hero hierarchy and first-screen conversion clarity.
- Turn plain equal cards into a real method/timeline.
- Add a clear manual checkout/delivery flow.
- Add trust/support/legal cues near purchase CTA without fake proof.
- Reduce repeated-card sameness with semantic accents, step numbers, checklist styling, varied layouts, and clear section identities.
- Tighten typography scale, line length, spacing rhythm, focus states, and mobile layout.
- Use motion only after hierarchy works.

## Red lines
Do not let Claude Code:
- add fake testimonials, fake logos, fake metrics, fake screenshots, or unsupported claims;
- change price/refund/no-outcome/manual-delivery stance;
- add analytics, tracking, external scripts, checkout automation, or provider changes;
- push/deploy without user approval;
- mutate Stripe, DNS, Cloudflare, Gmail, GitHub settings, or any provider account;
- handle posting, DMs, or email sends unless user explicitly reopens that gate;
- install frameworks/packages in a static repo as a side effect of visual polish;
- copy risky old claims from a richer V2/reference repo.

## Acceptance checks
From the target website repo:
```bash
git status --short --branch
git diff --check
node --check script.js
python3 - <<'PY'
from html.parser import HTMLParser
from pathlib import Path
for name in ['index.html','agent-blueprint.html','agent-blueprint-story.html','terms.html','privacy.html']:
    HTMLParser().feed(Path(name).read_text())
print('html_parse_ok')
PY
```

Then visually inspect desktop and mobile widths 390/375/320 for:
- no horizontal overflow;
- usable hero CTAs;
- product visual readable on mobile;
- timeline readable on mobile;
- checkout/delivery flow readable;
- footer privacy/terms/contact visible;
- no console errors;
- motion respects `prefers-reduced-motion` if motion exists.

If `gitleaks` exists, run a redacted scan before handoff.

## Output user needs
- folder path for the handoff pack;
- exact prompt file to paste first;
- exact `pbcopy < ...` command;
- what design stack the pack now uses;
- confirmation that no website edits/push/deploy/provider/post/email/DM actions occurred yet.
