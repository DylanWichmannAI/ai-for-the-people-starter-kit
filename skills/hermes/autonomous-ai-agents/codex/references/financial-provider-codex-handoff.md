# Financial/Provider Setup Codex Handoff Pattern

Session-derived pattern from creating a local Stripe Payment Link Codex project pack for user.

## Trigger
Use when user asks to create a Codex project/folder/prompt for setting up Stripe, payment links, payouts, checkout, or similar provider-account work.

## Core stance
coordinator/Codex can prepare the setup project, prompts, public-field checklist, and website-update workflow. coordinator/Codex must not enter or request private financial/account values, log into providers on the user's behalf, or mutate provider settings unless user explicitly takes over those private steps.

## Recommended folder shape
Create a dedicated local folder, usually on Desktop:

`/path/to/your/workspace>-<purpose>-codex-project`

Seed it with:
- `00-README.md` — what the folder is for and what it must not do.
- `CODEX_PROJECT.md` — how user imports/opens it in Codex and what the project root is.
- `AGENTS.md` — hard red lines for provider/account/financial data.
- `DATA_SOURCES.md` — green/yellow/red data categories.
- `VALIDATION.md` — safety checks and public-link verification.
- `PROMPTS/01-...PLAN....md` — plan-only prompt.
- `PROMPTS/02-...EXECUTE....md` — only for safe website/app updates after user supplies a public link.
- `.gitignore` — exclude screenshots, exported statements, private financial docs, `.env`, browser/session data, and temporary files.

Initialize git and make a local checkpoint commit. Do not add a remote unless user asks.

## Data categories
Green data Codex may use:
- public product name, price, description, terms/privacy URLs;
- public website paths;
- public payment-link URL after user creates it;
- non-sensitive checklist/setup instructions.

Yellow data Codex may reference only if user explicitly provides sanitized text:
- business name/display name;
- non-private support email;
- public tax/legal copy already published.

Red data Codex must never request, read, store, print, screenshot, summarize, or commit:
- provider login values, one-time codes, passkeys;
- private payout-account values;
- identity/KYC documents;
- card values;
- customer payment details;
- provider dashboard screenshots containing private financial data;
- developer credentials or webhook signing values;
- `.env`, auth databases, browser/session stores, cookies, private keys.

Use wording that is safe for dumb scanners where possible (`private login values` instead of the exact sensitive term) while preserving the red-line meaning.

## Stripe Payment Link split that worked
Owner/user does in Stripe:
1. Log in.
2. Confirm the correct Stripe account/business.
3. Add/verify payout bank directly in Stripe.
4. Create one-time Payment Link for the product.
5. Copy only the public `https://buy.stripe.com/...` link back to coordinator/Codex.

Codex/coordinator can safely do after public link is provided:
- verify the public payment link opens and has the expected public product name/price;
- update website CTAs from mailto checkout to the public Stripe link;
- keep manual ZIP delivery copy unless automation is explicitly approved;
- run HTML/link/mobile/security checks;
- prepare a local commit and report for coordinator/user review.

## Prompt red lines
Codex prompt should explicitly say:
- Do not log into Stripe or any provider.
- Do not ask for private financial/account data.
- Do not create developer credentials or webhooks.
- Do not mutate provider, DNS, Cloudflare, Gmail, GitHub, or payment settings.
- Do not post/send/DM/email.
- Do not push/deploy unless separately approved.
- If private account data is needed, stop and tell user to enter it directly in the provider UI.

## Verification
Before reporting the pack ready:
```bash
git status --short --branch
git diff --check
```
Run a count-only scanner over the pack for obvious sensitive markers. If scanner hits are only warning phrases inside red-line lists, either report them as warnings or reword them to scanner-clean phrasing.

If `gitleaks` exists, run it with redaction over the generated pack.

## Output user needs
- folder path;
- latest local commit hash;
- exact prompt to paste first;
- confirmation that no provider/bank/payment settings were touched;
- the exact public-link format user should send back after owner-side setup.
