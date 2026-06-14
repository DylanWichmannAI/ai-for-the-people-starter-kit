# Web / Social Preview Check for Public Site Team Reviews

Use this reference when a team review covers a live website, landing page, public guide, lead magnet, or social-share destination.

## Why this exists

A site can pass build, links, routes, mobile layout, and copy review while still looking unfinished when shared in Instagram bio tools, WhatsApp, iMessage, X, LinkedIn, Facebook, Slack, or Discord.

The common failure is a technically valid OpenGraph/Twitter image that is actually a placeholder, too dark, unreadable, cropped badly, or generic.

## Minimum checks

1. Fetch the live page HTML and inspect:
   - `title`
   - `description`
   - `og:title`
   - `og:description`
   - `og:image`
   - `twitter:card`
   - `twitter:title`
   - `twitter:description`
   - `twitter:image`
2. Fetch the image URL directly and confirm:
   - HTTP 200
   - correct content type
   - social-friendly dimensions, usually 1200x630 or close
   - not a placeholder
   - readable at small preview size
   - brand/title/value proposition visible without relying on tiny text
3. Visually inspect the image with vision/browser tools.
4. If route-specific pages have their own share intent, check whether subpages set route-specific OG fields or intentionally inherit the site default.
5. Split the verdict:
   - **Live browsing readiness** can PASS even if social preview fails.
   - **Polished social/link-preview launch** should HOLD if the preview image/title/description look unfinished.

## Verdict language

Good:
- `Live served site: PASS`
- `Soft public sharing: PASS WITH CAVEATS`
- `Polished social/link-preview launch: HOLD until OG image is replaced`

Bad:
- `Launch PASS` while the OG image is a placeholder.
- Treating HTTP 200 on `og:image` as enough proof.
- Forgetting social preview because browser rendering is clean.

## Practical note

A placeholder `og-image.jpg` that returns `200` and has correct dimensions is still a launch caveat if it visually reads as blank, generic, or unfinished.
