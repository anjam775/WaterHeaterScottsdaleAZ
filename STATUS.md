# Scottsdale Heater Pros: Status

**Last updated:** 2026-12-24
**Full log:** see RECORD-REGISTER.md

## At a glance

| | Step | State |
|---|---|---|
| Previous | Step 10b: Build 4, Part B — permit, pilot light, rotten-egg smell, popping noise | Done |
| Current | Step 10c: Build 4, Part C — sizing, heat pump & SRP rebate, recirculation wait, expansion tanks | Done, audit 0 issues |
| Fix | Step 10d: phone menu now scrolls, so Locations, Blog and Contact can be reached on phones | Done 2026-12-24 |
| Next | Step 11: launch prep — final audit, phone swap, Resend setup, Cloudflare Pages deploy | Ready to start |
| Coming | Step 12: Search Console, Bing Webmaster Tools, analytics | After deploy |

## Build progress

| Build | Pages | State |
|---|---|---|
| Build 1 | Home, services hub, about, contact (form), thank-you, disclaimer, editorial policy, privacy, terms, accessibility, 404, robots.txt, sitemap.xml, _headers, _redirects, icons, social image, `/api/lead` function | **Done** (2026-12-21) |
| Build 2 | Part A (5 pages): replacement, tankless installation, tankless repair, flush & descaling, leak repair | **Done** (2026-12-21) |
| Build 2 | Part B (5 pages): gas, electric, recirculation, heat pump, expansion tank & relief valve | **Done** (2026-12-21) |
| Build 3 | Locations hub + 9 location pages | **Done** (2026-12-21) |
| Build 4 | Part A: blog hub, glossary, 4 posts | **Done** (2026-12-21) |
| Build 4 | Part B: 4 posts | **Done** (2026-12-21) |
| Build 4 | Part C: 4 posts | **Done** (2026-12-21) |
| Launch | Final audit, phone swap, Resend setup, Cloudflare Pages deploy, GSC/Bing/analytics | Next |

## Working rules
- Update RECORD-REGISTER.md and STATUS.md after every step or build.
- Push all files to github.com/anjam775/WaterHeaterScottsdaleAZ (`main`) after every build or update.
- Follow the two Claude criteria docs; LeadSmart referral wording on every page.

## How to build and deploy
- Build: `python3 _src/build.py` writes the site to `/public`. Audit: `python3 _src/audit.py`.
- Cloudflare Pages: connect the repo, leave the build command empty, set the build output directory to `public`. The `functions/` folder at the repo root deploys the `/api/lead` form handler.
- Cloudflare variables for the form: RESEND_API_KEY (secret), LEAD_TO_EMAIL, LEAD_FROM_EMAIL (sender on a Resend-verified domain).
- All planned pages are built (43 indexable + 404); no expected 404s remain. Ready to deploy once the open items below are settled.

## Open items (owner)
- Real phone number (placeholder (800) 555-0199).
- Confirm the domain is purchased; verify it in Resend and set the three variables.
- Confirm the LeadSmart call flow announces recording, and that LeadSmart buys Fountain Hills (85268) calls.
- Real social profile links and a business email when ready.
