# this public AI library Public Website Production Deploy Closeout — 2026-06-14

Session-specific reference for the this public AI library public-site lane. Use only as historical launch-state context; re-verify live production before acting.

## Verified state at closeout

- Production URL: `https://your-domain.example`
- AI for the People route: `https://your-domain.example/aiforthepeople`
- Public starter kit linked from site: `https://github.com/your-org/ai-for-the-people-starter-kit`
- Website source repo: `your-org/your-org-v2`
- Website source visibility at closeout: `PRIVATE`
- Deployed commit captured in closeout: `e5afce10f8ab281713b23d0a5677dcb9f80f0b91`
- GitHub deployment id captured in closeout: `5051882565`

## Gates that passed at closeout

- Production custom domain routes rendered intended release content.
- Key routes passed: `/`, `/aiforthepeople`, `/studio`, `/privacy`, `/terms`.
- Legacy redirects passed.
- Resource downloads/PDFs passed.
- Mobile/tablet/desktop browser smoke passed.
- Browser console had no errors during smoke.
- `www` redirected to apex.
- Public starter-kit repo passed unauthenticated access probe.
- Secrets/deploy-source scans passed.
- `origin/main` matched local deployed SHA.
- Working tree was clean.
- Local preview server was stopped and port `3055` was free.

## Still separate owner gates

These were not part of the approved website deploy and should remain separate explicit approvals:

- Social announcement.
- Payment/checkout/paid conversion flow.
- DNS/provider/account changes.
- Making the private website source repo public.

## Reuse lesson

For future this public AI library site work, do not collapse these layers:

- **Website live:** custom domain and routes serve intended content.
- **Source private:** repo can remain private even when website is public.
- **Starter kit public:** public cloneable resources can live in a separate sanitized repo.
- **Sales/payment:** paid conversion flow is a separate owner gate.
- **Social:** announcing the release is a separate owner gate.
