# Scottsdale Heater Pros: Record Register

A running log of every step on this project. Each entry records what was done, the data behind it, the files it changed and the result. New entries are added at the bottom after every step or build, and the file is pushed to the repo each time.

**Project:** Scottsdale Heater Pros (waterheaterrepairscottsdaleaz.us)
**Repo:** github.com/anjam775/WaterHeaterScottsdaleAZ (branch `main`)
**Niche:** Water heater repair, replacement and tankless, Scottsdale, AZ
**Call routing:** LeadSmart network (referral framing)
**Rules:** "Local Service Site SEO Criteria & AI Prompt" and "Blog Post Criteria & SEO Writing Prompt"

## Step overview

| # | Step | State | Date |
|---|---|---|---|
| 1 | Niche and city selection | Done | 2026-12-21 |
| 2 | Site setup decisions (routing, brand, domain, repo, scope) | Done | 2026-12-21 |
| 3 | GitHub repo created and attached | Done | 2026-12-21 |
| 4 | Research and site plan (PLAN.md) | Done, waiting for owner approval | 2026-12-21 |
| 5 | Record register and STATUS.md set up | Done | 2026-12-21 |
| 6 | Owner answers the plan's open decisions and approves PLAN.md | Done | 2026-12-21 |
| 7 | Build 1: home, services hub, about, contact (form), legal pages, technical files | Done | 2026-12-21 |
| 8 | Build 2: 10 service pages (in parts, benchmarked page by page) | **Next** | – |
| 9 | Build 3: locations hub + 9 location pages | Coming | – |
| 10 | Build 4: glossary, blog hub, blog posts | Coming | – |
| 11 | Final audit (0 issues), phone swap, Cloudflare Pages deployment | Coming | – |
| 12 | Google Search Console, Bing Webmaster Tools, analytics | Coming | – |

## Log

### Step 1: Niche and city selection (2026-12-21) — Done
- **Goal:** find an approved plumbing nano niche in a high-paying city for a new site.
- **Data:** plumbing offer coverage ("Main Plumbing - Nationwide - Variable Rate"), top 2,000 ZIPs by payout. The highest payouts were Scottsdale 85251 and 85258 ($121.66) and Orange County, CA (about $118). Brea, CA is already used by Brea Leak Pros.
- **Semrush (US):** Scottsdale water heater cluster of about 1,000+ searches a month, all KD 14 or lower ("water heater repair scottsdale" 320, KD 10). Runners-up checked: Irvine slab leak (about 170/mo, overlaps Brea), Scottsdale drain cleaning (480/mo, lower-value calls), emergency plumber Scottsdale (320/mo, too broad).
- **Decision:** water heater repair and replacement in Scottsdale, AZ (approved nano niche: Plumbing → Water Heaters).

### Step 2: Site setup decisions (2026-12-21) — Done
- **Call routing:** LeadSmart (referral framing, no 24/7, no years in business).
- **Brand / domain:** Scottsdale Heater Pros / waterheaterrepairscottsdaleaz.us (purchase not verified).
- **Repo:** anjam775/WaterHeaterScottsdaleAZ.
- **Phase 1 scope:** website + legal pages, following the two Claude criteria docs.
- **Tools:** Semrush through the MCP connector (owner's choice for this project); GitHub through the direct connection only (no Composio).

### Step 3: GitHub repo (2026-12-21) — Done
- Owner created github.com/anjam775/WaterHeaterScottsdaleAZ; it is attached to this session with push access.
- First push created branch `main`.

### Step 4: Research and site plan (2026-12-21) — Done, waiting for approval
- **Research:** Semrush keyword sets (money, location, sub-service, questions), top-10 results for three main keywords, competitor pages benchmarked (Mr. Rooter about 900–1,000 words; AZ Family Plumbing about 550–650; Scottsdale Plumbing about 180; Exclusively Tankless about 1,000).
- **Local facts gathered:** City of Scottsdale hardness by area (22–25 gpg south of Indian School Rd, 20–22 gpg to Chaparral Rd, 16–18 gpg north of Chaparral); city water heater replacement handout (permit required, T&P discharge rules, 18-inch garage rule, anode every 3–4 years, drain 5 gallons every six months); Arizona ROC plumbing classes (R-37, R-37R, CR-37); Arizona breach law (A.R.S. §§ 18-551/552, 45 days); SRP heat pump water heater rebate rules; Scottsdale population (241,361 in 2020).
- **Plan:** 1 home page, 10 service pages, 7 location pages, 2 hubs, blog hub with 12 posts, glossary, 7 trust and legal pages.
- **Semrush units:** about 1,250 for the plan (about 1,830 including Step 1); about 46,130 left.
- **Files:** PLAN.md, STATUS.md.
- **Commit:** "Add site plan and status for Scottsdale Heater Pros" (pushed to `main`).

### Step 5: Record register and STATUS.md (2026-12-21) — Done
- Added this RECORD-REGISTER.md (full step log) and rewrote STATUS.md (previous / current / next at a glance).
- Rule from the owner: update both files after every step or build, and push all files to the repo each time.
- **Files:** RECORD-REGISTER.md, STATUS.md.

### Step 6: Owner decisions and plan approval (2026-12-21) — Done
1. Sitemap: owner left it to Claude; kept as planned (10 services), locations raised to 9.
2. Fountain Hills (85268) and Tempe (85281–85284) added as location pages. Note: Fountain Hills has no payout row in the coverage data, so confirm LeadSmart buys calls there.
3. Social icons: added with platform home-page links (Facebook, Instagram, YouTube, X) until real profiles exist. No sameAs in schema until then.
4. Contact form + calls: form added, sent through Resend by a Cloudflare Pages Function.
5. Owner name on legal pages: Anjam Javed.
6. Business email: none yet.
- **Files:** PLAN.md (decisions), RECORD-REGISTER.md, STATUS.md.

### Step 7: Build 1 (2026-12-21) — Done
- **Build system:** copied and adapted from Brea Leak Pros (`_src/common.py`, `pages_home.py`, `pages_support.py`, `assets.py`, `build.py`, `audit.py`). New navy + orange palette, water-heater logo, favicon, app icons and 1200x630 social image.
- **Pages (11):** home, services hub, about, contact (with form), thank-you (noindex), disclaimer, editorial policy, privacy policy, terms, accessibility, 404 (noindex).
- **Home page:** H1 "Water Heater Repair in Scottsdale, AZ"; answer-first intro; 10 service cards; how referrals work; symptom → cause → service table; Scottsdale hard water by area (city fact sheet); garage and long-pipe-run notes; warning signs; cost factors (no prices); Arizona ROC licensing, Scottsdale permit and SRP rebate; 9 areas; 8 FAQs; 7 linked sources. About 1,800 words of content (2,182 counting service cards, area list and sources).
- **Contact form:** name, phone, ZIP, service, message, consent checkbox (call/text consent), honeypot. Posts to `/api/lead` (`functions/api/lead.js`), which emails the request through Resend and sends the visitor to /thank-you/. Needs Cloudflare variables RESEND_API_KEY, LEAD_TO_EMAIL and LEAD_FROM_EMAIL.
- **Legal pages:** owner Anjam Javed; Arizona law: A.R.S. § 13-3005 (one-party call-recording consent), A.R.S. §§ 18-551/552 (45-day breach notice; AG and credit bureaus over 1,000 people), A.R.S. § 44-1271 et seq. (telephone solicitation); Maricopa County courts; no comprehensive Arizona privacy law noted.
- **Schema:** Organization (founder, publishingPrinciples), WebSite, Plumber (referral description, areaServed, hasOfferCatalog with all 10 services, no address/geo/hours), WebPage (about/mentions/citation), FAQPage, BreadcrumbList, CollectionPage + ItemList, AboutPage, ContactPage.
- **Technical:** robots.txt, sitemap.xml (built indexable pages only), _headers (cache, security headers, CSP, noindex on *.pages.dev), _redirects, web manifest.
- **Self-audit:** `python3 _src/audit.py` → 0 issues (banned wording, first-person, "licensed" rule, one H1, heading order, JSON-LD, unique titles ≤60 and metas ≤155). Browser test at 360/768/1280 px: no horizontal scroll, no console errors; form validation message works.
- **Expected 404s until later builds:** links to the 10 service pages, the locations hub and 9 location pages, the blog and the glossary. Do not deploy publicly before Build 3.

## Open items (owner)
1. Real phone number (placeholder (800) 555-0199 until then; swap PHONE_DISPLAY and PHONE_TEL in `_src/common.py`).
2. Confirm the domain waterheaterrepairscottsdaleaz.us is purchased.
3. Resend: verify the domain in Resend and set RESEND_API_KEY, LEAD_TO_EMAIL and LEAD_FROM_EMAIL in Cloudflare Pages.
4. Confirm the LeadSmart call flow announces call recording (the legal pages say callers are told).
5. Confirm LeadSmart buys calls in Fountain Hills (85268).
6. Real social profile links when they exist; business email when ready.
