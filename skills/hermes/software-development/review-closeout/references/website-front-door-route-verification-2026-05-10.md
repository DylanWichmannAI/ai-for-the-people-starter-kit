# Website front-door route verification — this public AI library lesson 2026-05-10

## Trigger

Use this when deploying or reviewing a website change that adds a new service/page/lane, especially when user says users will land on the main domain first.

## Session lesson

A deploy can be technically live and still fail the buyer journey if only subpages are verified. In this session:

- `/dw-ai-consultancy.html` was live.
- `/dw-ai-consultancy` initially 404ed until Vercel rewrites were added.
- Even after clean routes worked, user corrected the flow: users will not know to type a slash path; the root homepage must clearly direct them to the two deeper sections.
- The final fix made `https://your-domain.example/` a front door with two obvious cards:
  - `this public AI library Solutions` → `/dw-ai-solutions`
  - `this public AI library Consultancy` → `/dw-ai-consultancy`
- Separately, user referenced `user.ai`; DNS for `.ai` was unresolved, while the deployed route was `your-domain.example`. This must be reported as a DNS/provider gate, not silently blurred.

## Required verification pattern

For static/business websites, verify all of these before claiming a lane is usable:

1. **Exact user-stated domain**
   - Check whether the domain user names actually resolves.
   - If he says `.ai` but deployment is on `.com`, test both.
   - Do not conflate domains in the report.

2. **Root/front-door behavior**
   - Open the bare root URL, no cache-buster first: `https://domain/`.
   - Confirm the visible first screen routes normal users into the new lane.
   - For two-lane businesses, root should clearly show both choices and not require users to know subpage paths.

3. **Clean buyer-facing routes**
   - Verify `/page`, `/page/`, and `.html` when applicable.
   - If clean routes 404, add host rewrites before calling the launch usable.

4. **Click-through proof**
   - Use browser navigation/clicks from root to each card/CTA.
   - Confirm final URL, title, canonical, and key body marker.

5. **Mobile proof**
   - For the root/front door, verify phone widths as well as desktop.
   - Check `innerWidth`, `documentElement.scrollWidth`, `body.scrollWidth`, card count, and card hrefs.

6. **Gate separation**
   - DNS/provider changes are separate approvals.
   - If the intended domain is unresolved, report the unresolved DNS gate while keeping the deployed `.com` status separate.

## Report wording pattern

Use language like:

```markdown
Live working domain: https://example.com/
Root/front door: PASS — two visible choices route to /solutions and /consultancy.
Clean routes: PASS — /solutions and /consultancy return 200.
User-mentioned domain: example.ai does not resolve; DNS/provider change not performed.
Closed gates: no DNS/payment/provider/public-send/restart changes.
```
