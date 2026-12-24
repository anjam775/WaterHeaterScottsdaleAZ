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
| 8a | Build 2, Part A: 5 service pages | Done | 2026-12-21 |
| 8b | Build 2, Part B: 5 service pages | Done | 2026-12-21 |
| 9 | Build 3: locations hub + 9 location pages | Done | 2026-12-21 |
| 10a | Build 4, Part A: blog hub, glossary, 4 posts | Done | 2026-12-21 |
| 10b | Build 4, Part B: 4 posts | Done | 2026-12-21 |
| 10c | Build 4, Part C: 4 posts | Done | 2026-12-21 |
| 11 | Final audit (0 issues), phone swap, Cloudflare Pages deployment | **Next** | – |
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

### Step 8a: Build 2, Part A — 5 service pages (2026-12-21) — Done
- **Pages:** /services/water-heater-replacement/, /services/tankless-water-heater-installation/, /services/tankless-water-heater-repair/, /services/water-heater-flush-descaling/, /services/water-heater-leak-repair/.
- **Template:** new `_src/pages_services.py` renderer following criteria Part 4 (H1, lead + call, quick answer, what's included, table, process, competitor-gap sections, cost factors, DIY vs pro, Arizona rules, local note, FAQ, sources + last reviewed, related services, "near you" pills to all 9 areas, helpful guides). Page data in `_src/services_a.py`. Planned blog slugs added to `common.py` (BLOG) so guide cards link to Build 4 posts.
- **Benchmark (Semrush top 10 + fetched pages):** "water heater replacement scottsdale" and "water heater installation scottsdale" top 10 = Water Heaters 4 Less, Yelp, AZ Family Plumbing (550–650 words), Water Heater Pete (~1,000), waterheatersonly, Thumbtack, Mr. Rooter (900–1,000), BBB, Facebook, Scottsdale Plumbing (~180). "tankless water heater installation scottsdale" top 10 includes Exclusively Tankless (~1,000) and Tankless Pros AZ (1,300–1,500). Semrush had **no data** for "tankless water heater repair scottsdale", "water heater maintenance scottsdale" and "water heater leaking scottsdale", so those pages were benchmarked against the main Scottsdale water heater results (criteria rule). Also checked Howard Air installation page (600–700).
- **Gaps covered:** first-hour rating and UEF sizing (DOE), GPM and temperature rise, gas line sizing and BTU input, condensing vs non-condensing venting, condensate and neutralizers, isolation valves, Scottsdale hardness by area, the city handout's code items (T&P discharge line, 18-inch garage rule, location limits, unions, shutoff), anode rod types, thermal expansion and pressure regulators, error codes (incl. Rinnai LC), minimum flow, cold-water sandwich, crossovers, drain pans and leak sensors, ROC license classes (R-37, R-37R gas piping, CR-37, water conditioning class), insurance notes.
- **Term coverage:** replacement 22/22, tankless installation 21/21, tankless repair 18/18, flush & descaling 18/18, leak repair 17/17.
- **Length (content before sources/auto sections):** replacement 1,972; tankless installation 1,797; flush & descaling 1,663; tankless repair 1,588; leak repair 1,518. Override of the 1,000–1,500 rule: every page is longer than the strongest competitor (about 1,500), in line with the criteria doc's 1,269–1,873 precedent.
- **Schema:** WebPage (about, mentions, citation) + Service (serviceType, provider, areaServed, availableChannel) + BreadcrumbList + FAQPage on each page.
- **Self-audit:** 0 issues; browser test at 360/768/1280 px: no horizontal scroll, no console errors.
- **Semrush units:** 400 for Part A (about 46,030 left).
- **Expected 404s:** Part B service pages, locations, blog posts and glossary until later builds.

### Step 8b: Build 2, Part B — 5 service pages (2026-12-21) — Done
- **Pages:** /services/gas-water-heater-repair/, /services/electric-water-heater-repair/, /services/hot-water-recirculation-pump/, /services/heat-pump-water-heater/, /services/expansion-tank-relief-valve/. Page data in `_src/services_b.py`.
- **Benchmark:** Semrush had **no data** for the top 10 of "gas water heater repair scottsdale", "electric water heater repair scottsdale", "hot water recirculation pump scottsdale", "heat pump water heater scottsdale" and "water heater expansion tank scottsdale". Per the criteria rule, the pages were benchmarked against the main Scottsdale water heater results (strongest competitor about 1,500 words) and built from primary sources.
- **New primary sources:** U.S. DOE heat pump water heater page (2–3x more efficient than electric resistance; 40–90 °F space; 1,000 cubic feet of air); SRP rebate page ($500; ENERGY STAR, UEF ≥ 2.8; SRP service over a year; Arizona-licensed residential plumbing contractor; submit within 6 months; once every 10 years; no new construction; install by April 30, 2027); Southwest Gas safety page; DOE hot water use page.
- **Gaps covered:** thermocouple vs thermopile, FVIR flame arrestor and thermal cutoff, backdrafting and carbon monoxide, power-vent fan and pressure switch, natural gas vs propane (city handout), element/thermostat sequence, high-limit (ECO) reset, dry-fire, low-watt-density elements, dedicated return vs crossover valve, timers/aquastats/on-demand, heat pump operating range in hot garages, condensate, 120-volt models, thermal expansion and closed systems, expansion tank bladder and precharge, T&P rating (~150 psi / 210 °F), 80 psi regulator threshold, water hammer.
- **Term coverage:** gas 18/18, electric 17/17, recirculation 16/16, heat pump 19/19, expansion tank 16/16.
- **Length (content before sources/auto sections):** gas 1,628; heat pump 1,596; expansion tank 1,351; electric 1,337; recirculation 1,303. All within or near the 1,000–1,500 rule and above the strongest competitor where the topic needs it.
- **Site-wide fix:** removed two repeated 14+ word passages (a template estimate sentence and one service card line) to meet the "no duplicate paragraphs" rule.
- **Self-audit:** 0 issues; browser test at 360/768/1280 px: no horizontal scroll, no console errors.
- **Semrush units:** 0 billed for Part B (all five returned no data); about 46,030 left.
- **Expected 404s:** locations hub and 9 location pages, blog posts and glossary until Builds 3–4.

### Step 9: Build 3 — locations hub + 9 location pages (2026-12-21) — Done
- **Pages:** /locations/ (hub with an area comparison table) and /locations/old-town-south-scottsdale/, /mccormick-ranch-gainey-ranch-scottsdale-ranch/, /kierland-grayhawk-dc-ranch/, /north-scottsdale-troon-pinnacle-peak/, /paradise-valley/, /fountain-hills/, /arcadia-phoenix/, /tempe/, /cave-creek/.
- **Template:** new `_src/pages_locations.py` (criteria Part 5: H1, lead with real places + zips, quick answer, "why different" section, local problems table linking services, local tips, topic section, CTA, 4 FAQs incl. "Do you cover all of…", all 10 service cards with keyword H2, nearby areas, sources). Page data in `_src/locations_data.py`, each page written from scratch.
- **Local facts verified (primary sources):** City of Scottsdale hardness bands by area; EPCOR Paradise Valley Water District; EPCOR Chaparral City district (about 14,260 connections in Fountain Hills and parts of Scottsdale; CAP water + groundwater); City of Tempe water data (hardness average 15 gpg, range 6.4–18.1); Town of Cave Creek water (CAP surface water, no town wells in use, some private wells); City of Phoenix permit rule (DIY electric water heater replacement needs a permit; none with a licensed contractor) and Phoenix hard-water note (up to 20 gpg in Arizona).
- **Angles per page:** South Scottsdale = hardest water, 1950s–70s homes, condos; Ranch communities = 1970s–80s, closets, HOAs, expansion tanks; Kierland/Grayhawk/DC Ranch = large homes, tankless, recirculation, Phoenix/Scottsdale line; North Scottsdale = custom homes, seasonal vacancy, propane; Paradise Valley = estates, EPCOR, town permits; Fountain Hills = EPCOR, hillside pressure; Arcadia = remodels, Phoenix rules; Tempe = rentals, condos, Tempe water; Cave Creek = wells, propane, large lots.
- **Uniqueness (5-word shingles, page content before the auto service cards):** 88–94% unique on every page (rule: 60%+).
- **Length:** 957–1,173 words per page as counted by the audit (rule 800–1,200); 635–833 words of page-specific content before the auto service cards.
- **In-text inbound links:** 3–6 per location page (rule: 3+).
- **Schema:** WebPage + Service (areaServed City/Place inside Maricopa County or Phoenix) + BreadcrumbList + FAQPage; hub CollectionPage + ItemList.
- **Site-wide fix:** shortened the "Last reviewed" notes and one cost line so no 14+ word passage repeats across pages.
- **Self-audit:** 0 issues; browser test at 360/768/1280 px: no horizontal scroll, no console errors.
- **Semrush units:** 0 (location volumes from the plan research); about 46,030 left.
- **Expected 404s:** /blog/, 12 planned blog posts and /glossary/ until Build 4. The site can now be deployed if needed; only blog and glossary links would 404.

### Step 10a: Build 4, Part A — blog hub, glossary, 4 posts (2026-12-21) — Done
- **Rules:** "Blog Post Criteria & SEO Writing Prompt" doc (Parts 1–12) read and applied.
- **System:** new `_src/pages_blog.py` (post renderer per Part 5, blog hub grouped by category, glossary with A–Z jump links and DefinedTermSet schema, glossary auto-linker: first mention of up to 4 terms per page, paragraphs only, never inside links or headings; 1200×630 featured image per post as JPG + WebP). Glossary data in `_src/glossary_data.py` (61 terms, each linking to its best page). Posts in `_src/posts_a.py`. Auto-links now also run on service and location pages: 93 glossary links site-wide.
- **SERP briefs (Semrush US):**

| Post | Keyword (vol/KD) | Top 10 | Strongest competitor (est.) | Our count | Money page |
|---|---|---|---|---|---|
| /blog/why-is-my-water-heater-leaking/ | why is my water heater leaking (1,600/29) | Dalmatian Plumbing, 5× Reddit, All Aloha, Triple Play, BestOwnerDirect, Quora, HomeServe | Dalmatian ~1,900–2,100 | 2,186 | Leak repair |
| /blog/tankless-vs-tank-water-heater/ | tankless vs tank water heater (3,600/10) | Reddit, A. O. Smith, Marrs, Facebook, Action Plumbing, YouTube, 4ABC, Trouble Free, Koala | A. O. Smith ~1,800 | 1,910 | Tankless installation |
| /blog/scottsdale-hard-water-water-heaters/ | tankless water heater hard water (140/11) + how long does a water heater last with hard water (210/7) | Reddit, Facebook, Chronomite, Watters Plumbing, PM Magazine, forums | Watters ~700 | 1,389 | Flush & descaling |
| /blog/water-heater-replacement-cost-factors/ | how much does it cost to replace a water heater (1,900/18) | Home Depot, Reddit, Facebook, Paul Bunyan, A. O. Smith, Homewyse, Networx | A. O. Smith ~2,300–2,700 | 2,181 | Replacement |

  Cost post sits just under the criteria's 2,300-word cap; A. O. Smith's length comes largely from its product-line sections, which a referral site does not need.
- **Question H2s used (Semrush phrase_questions):** is a leaking water heater dangerous (880), what to do when water heater leaks (590), what to do if water heater is leaking from bottom (480), how to fix a leaking water heater (320), who to call for leaking water heater (320), why is my water heater leaking from the bottom (210); how does a tankless water heater work (3,600), how much is a tankless water heater (3,600), how long does a tankless water heater last (720); how long does a water heater last with hard water (210); how much should it cost to replace a water heater (720) and variants.
- **Checks per post:** keyword in title, meta, H1, first 100 words, an H2 and slug (all pass); money-page link in the first 150 words; 3–5 in-text guide links; 4 location links in the Local note; 4 glossary links; 5–7 sources; author box; 2 related cards; FAQ 5 (FAQPage schema); BlogPosting schema (headline, image, dates, author Organization, wordCount, citation); og:type article + article:published_time; images 47–53 KB JPG, 24–26 KB WebP; HTML 31–37 KB; FK grade 5.5–6.3.
- **Sources:** City of Scottsdale (handout, hard water fact sheet, drinking water page, permits), City of Tempe water data, SRP rebate page, DOE pages, A. O. Smith (one figure per post, credited by name). Note: energy.gov pages refused direct fetching; their figures (24–34% at ≤41 gal/day, 8–14% at ~86 gal/day, 2–5 GPM, standby loss, lowest-priced tank may cost most to run) were confirmed from energy.gov search results.
- **Duplicate check:** fixed two repeated lines; remaining repeats are the fixed byline, scope line, author box and card summaries (allowed boilerplate per criteria Part 9).
- **Self-audit:** 0 issues; browser test at 360/768/1280 px: no horizontal scroll, no console errors.
- **Semrush units:** about 2,800 for Part A (400 SERP + 2,400 questions). Balance now about 37,760; it dropped by about 5,500 between Part A of Build 2 and this step, which may be use elsewhere on the account.
- **Expected 404s:** 8 planned posts (Parts B and C).

### Step 10b: Build 4, Part B — 4 posts (2026-12-21) — Done
- **Posts:** `_src/posts_b.py`.

| Post | Keyword (vol/KD) | Top 10 | Strongest competitor (est.) | Our count | Money page |
|---|---|---|---|---|---|
| /blog/scottsdale-water-heater-permit/ | do you need a permit to replace a water heater (480/1) | Reddit, Phil Barnett Plumbing, Facebook, Texas Quality Plumbing, Building Code Forum, Indiana Permits, Griffith, Watters, JustAnswer, a city code library | Phil Barnett ~1,100 | 1,511 | Replacement |
| /blog/pilot-light-keeps-going-out/ | water heater pilot light keeps going out (1,300/25) | Quora, YouTube ×3, Reddit, Aqua Temp, JustAnswer, Facebook ×3 | Aqua Temp ~600 | 1,566 | Gas repair |
| /blog/hot-water-smells-like-rotten-eggs/ | hot water smells like rotten eggs (1,300/14) | Reddit, Koala Cooling, Minnesota Dept. of Health, TLC Plumbing, Culligan, YouTube, Stack Exchange, Nick's Plumbing, US Water Heater Pro, Quora | Minnesota Dept. of Health ~1,500 | 1,546 | Flush & anode |
| /blog/water-heater-popping-noise/ | water heater making popping noise (720/10) | Summers, Reddit, ABC, Pippin Brothers, Cool Today, JustAnswer, Quora, Michael & Son, Whitney, ER Services | Summers ~4,000–4,500 | 1,958 | Flush & descaling |

  The popping-noise post stays under the criteria's 2,300-word cap; Summers' page is roughly twice that cap, so the post covers the same H2 topics (noise types, causes, danger, fixes, prevention, repair vs replace, gas vs electric, new heaters, tankless) more tightly.
- **New primary sources opened:** Minnesota Department of Health hydrogen sulfide page (anode, sulfate-reducing bacteria, fixes incl. chlorination and the 160 °F caution); Arizona ROC license classifications page (license needed if labor and materials exceed $1,000 or a permit is required); A.R.S. § 32-1121; City of Phoenix residential permits; Southwest Gas safety.
- **Checks:** keyword in title, meta, H1, first 100 words, an H2 and slug (all pass); money-page link in the first 150 words; 3–5 in-text guide links; 3–4 location links; 3–4 glossary links per post; 4–6 sources; FAQs 5; BlogPosting + FAQPage schema; featured images JPG + WebP.
- **Fixes:** glossary auto-linker now matches terms written with HTML entities (for example T&amp;P); renamed one H2, one CTA and one closing line to avoid repeats; renamed a source title that tripped the "licensed" wording rule. Glossary links site-wide: 105.
- **Self-audit:** 0 issues; browser test at 360/768/1280 px: no horizontal scroll, no console errors.
- **Semrush units:** 400 (SERPs) + 3,000 (questions) = about 3,400; about 34,960 left.
- **Expected 404s:** 4 Part C posts (sizing, heat pump & SRP rebate, recirculation wait, expansion tanks).

### Step 10c: Build 4, Part C — 4 posts (2026-12-21) — Done
- **Posts:** `_src/posts_c.py`; wired into `_src/build.py`.

| Post | Keyword (vol/KD) | Strongest competitor (est.) | Our count | Money page |
|---|---|---|---|---|
| /blog/what-size-water-heater/ | what size water heater do i need (1,600/26) | A.O. Smith ~2,700 | 2,027 | Replacement / tankless installation |
| /blog/heat-pump-water-heater-srp-rebate/ | are heat pump water heaters worth it (320/19); heat pump water heater rebate (880/36) | NYSERDA ~950 | 1,392 | Heat pump |
| /blog/hot-water-recirculation-wait-time/ | how long does it take to get hot water (140/11) | Bradford White ~700–800 | 1,456 | Recirculation pump |
| /blog/expansion-tank-relief-valve-guide/ | what does an expansion tank do on a water heater (480/34); relief valve dripping (1,000/22) | InterNACHI ~650–700 | 1,355 | Expansion tank & relief valve |

  The sizing post stays under the 2,300-word cap; added sections on recovery rate, electric tankless sizing, physical fit, two-heater homes and heat pump sizing to cover the A.O. Smith topics.
- **New primary sources:** NYSERDA heat pump water heater page, A.O. Smith sizing guide, EPA/ENERGY STAR water heater pages, DOE Building America and DOE hot water pipe pages, InterNACHI expansion tank article. Some energy.gov pages refused direct fetch; figures confirmed via search results.
- **Internal links:** added in-text links to the new posts from older posts and service pages (tankless vs tank, cost, hard water, popping, permit; replacement, flush, recirculation, expansion tank, heat pump and gas service pages). Every service, location and blog page now has 3+ in-text inbound links.
- **Checks:** keyword in title, meta, H1, first 100 words and an H2 (all pass); 3–5 guide links, 4 location links, 3–4 glossary links per post; no repeated 14+ word paragraphs except allowed card summaries.
- **Self-audit:** 0 issues, 0 broken internal links; browser test at 360/768/1280 px: no issues.
- **Semrush units:** about 31,610 left.
- **Site now:** 43 indexable pages + 404; all 12 planned posts live. No expected 404s remain.

### Step 10d: Phone menu fix (2026-12-24) — Done
- **Problem:** the open phone menu was longer than the screen and could not scroll, so every link below the services list, Contact included, was out of reach.
- **Fix:** the menu now scrolls inside the screen (`nav.main.open` in `_src/common.py`), with space at the end so the call bar does not cover the last link. All pages rebuilt; no page content changed.
- **Checks:** last menu link reached and clicked at 360, 390, 768 px and in landscape; audit 0 issues.

## Open items (owner)
1. Real phone number (placeholder (800) 555-0199 until then; swap PHONE_DISPLAY and PHONE_TEL in `_src/common.py`).
2. Confirm the domain waterheaterrepairscottsdaleaz.us is purchased.
3. Resend: verify the domain in Resend and set RESEND_API_KEY, LEAD_TO_EMAIL and LEAD_FROM_EMAIL in Cloudflare Pages.
4. Confirm the LeadSmart call flow announces call recording (the legal pages say callers are told).
5. Confirm LeadSmart buys calls in Fountain Hills (85268).
6. Real social profile links when they exist; business email when ready.
