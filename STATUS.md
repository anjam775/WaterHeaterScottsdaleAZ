# Scottsdale Heater Pros: Status

**Last updated:** 2026-12-21
**Full log:** see RECORD-REGISTER.md

## At a glance

| | Step | State |
|---|---|---|
| Previous | Step 7: Build 1 — home, services hub, contact (form), legal pages, technical files | Done |
| Current | Step 8a: Build 2, Part A — replacement, tankless installation, tankless repair, flush & descaling, leak repair | Done, audit 0 issues |
| Next | Step 8b: Build 2, Part B — gas repair, electric repair, recirculation pump, heat pump, expansion tank & relief valve | Ready to start |
| Coming | Step 9: Build 3 — locations hub + 9 location pages | After Build 2 |

## Build progress

| Build | Pages | State |
|---|---|---|
| Build 1 | Home, services hub, about, contact (form), thank-you, disclaimer, editorial policy, privacy, terms, accessibility, 404, robots.txt, sitemap.xml, _headers, _redirects, icons, social image, `/api/lead` function | **Done** (2026-12-21) |
| Build 2 | Part A (5 pages): replacement, tankless installation, tankless repair, flush & descaling, leak repair | **Done** (2026-12-21) |
| Build 2 | Part B (5 pages): gas, electric, recirculation, heat pump, expansion tank & relief valve | Next |
| Build 3 | Locations hub + 9 location pages | Not started |
| Build 4 | Glossary, blog hub, 12 blog posts | Not started |
| Launch | Final audit (0 broken links), phone swap, Resend setup, Cloudflare Pages deploy, GSC/Bing/analytics | Not started |

## Working rules
- Update RECORD-REGISTER.md and STATUS.md after every step or build.
- Push all files to github.com/anjam775/WaterHeaterScottsdaleAZ (`main`) after every build or update.
- Follow the two Claude criteria docs; LeadSmart referral wording on every page.

## How to build and deploy
- Build: `python3 _src/build.py` writes the site to `/public`. Audit: `python3 _src/audit.py`.
- Cloudflare Pages: connect the repo, leave the build command empty, set the build output directory to `public`. The `functions/` folder at the repo root deploys the `/api/lead` form handler.
- Cloudflare variables for the form: RESEND_API_KEY (secret), LEAD_TO_EMAIL, LEAD_FROM_EMAIL (sender on a Resend-verified domain).
- Do not deploy publicly before Build 3: service and location links 404 until then.

## Open items (owner)
- Real phone number (placeholder (800) 555-0199).
- Confirm the domain is purchased; verify it in Resend and set the three variables.
- Confirm the LeadSmart call flow announces recording, and that LeadSmart buys Fountain Hills (85268) calls.
- Real social profile links and a business email when ready.
