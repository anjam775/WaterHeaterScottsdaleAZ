"""Shared site data, layout and helpers for Scottsdale Heater Pros.

Run `python3 _src/build.py` from the repo root. Output goes to /public.
"""
import json
import html
import re

BRAND = "Scottsdale Heater Pros"
DOMAIN = "https://waterheaterrepairscottsdaleaz.us"
PHONE_DISPLAY = "(800) 555-0199"      # swap for the real number before launch
PHONE_TEL = "+18005550199"
CITY = "Scottsdale"
STATE = "AZ"
STATE_FULL = "Arizona"
COUNTY = "Maricopa County"
OWNER = "Anjam Javed"
LAST_REVIEWED = "December 21, 2026"
LAST_REVIEWED_ISO = "2026-12-21"

# Social profiles: platform home pages until the real profiles exist (owner decision 2026-12-21).
SOCIAL = [
    ("Facebook", "https://www.facebook.com/",
     '<path d="M14 8h3V4h-3c-2.8 0-4.5 1.8-4.5 4.6V11H7v4h2.5v9h4v-9h3l.5-4h-3.5V8.8c0-.5.3-.8.5-.8z"/>'),
    ("Instagram", "https://www.instagram.com/",
     '<path d="M12 7.3A4.7 4.7 0 1 0 12 16.7 4.7 4.7 0 0 0 12 7.3zm0 7.7a3 3 0 1 1 0-6 3 3 0 0 1 0 6zm4.9-7.9a1.1 1.1 0 1 1-2.2 0 1.1 1.1 0 0 1 2.2 0zM12 3.6c2.7 0 3 0 4.1.1 2.7.1 4 1.4 4.1 4.1.1 1.1.1 1.4.1 4.2s0 3.1-.1 4.2c-.1 2.7-1.4 4-4.1 4.1-1.1.1-1.4.1-4.1.1s-3.1 0-4.2-.1c-2.7-.1-4-1.4-4.1-4.1C3.6 15.1 3.6 14.8 3.6 12s0-3.1.1-4.2c.1-2.7 1.4-4 4.1-4.1 1.1-.1 1.4-.1 4.2-.1z"/>'),
    ("YouTube", "https://www.youtube.com/",
     '<path d="M21.6 7.2a2.5 2.5 0 0 0-1.8-1.8C18.3 5 12 5 12 5s-6.3 0-7.8.4A2.5 2.5 0 0 0 2.4 7.2 26 26 0 0 0 2 12a26 26 0 0 0 .4 4.8 2.5 2.5 0 0 0 1.8 1.8C5.7 19 12 19 12 19s6.3 0 7.8-.4a2.5 2.5 0 0 0 1.8-1.8A26 26 0 0 0 22 12a26 26 0 0 0-.4-4.8zM10 15V9l5.2 3L10 15z"/>'),
    ("X", "https://x.com/",
     '<path d="M17.8 3h3.1l-6.8 7.8L22 21h-6.2l-4.9-6.4L5.3 21H2.2l7.3-8.3L2 3h6.4l4.4 5.8L17.8 3zm-1.1 16.2h1.7L7.4 4.7H5.6l11.1 14.5z"/>'),
]

# slug, name, card line, short name for "X in Scottsdale"
SERVICES = [
    ("water-heater-replacement", "Water Heater Replacement & Installation",
     "Replace a failing tank, size the new heater and handle the Scottsdale permit."),
    ("tankless-water-heater-installation", "Tankless Water Heater Installation",
     "Switch from a tank to tankless, sized by flow, gas line and venting."),
    ("tankless-water-heater-repair", "Tankless Water Heater Repair",
     "Error codes, ignition failures, flow sensors and cold-water bursts."),
    ("water-heater-flush-descaling", "Water Heater Flush & Tankless Descaling",
     "Clear sediment and scale from Scottsdale's hard water; anode rod checks."),
    ("water-heater-leak-repair", "Water Heater Leak Repair",
     "Leaks from the tank, the relief valve, the drain valve or the fittings."),
    ("gas-water-heater-repair", "Gas Water Heater Repair",
     "Pilot that won't stay lit, thermocouple, gas control valve and venting."),
    ("electric-water-heater-repair", "Electric Water Heater Repair",
     "Heating elements, thermostats, tripped breakers and short hot water."),
    ("hot-water-recirculation-pump", "Hot Water Recirculation Pump Installation",
     "Get hot water at the tap faster in large and long-run homes."),
    ("heat-pump-water-heater", "Heat Pump Water Heater Installation",
     "Hybrid electric heaters for garages, and how utility rebates work."),
    ("expansion-tank-relief-valve", "Expansion Tank & Relief Valve Service",
     "Thermal expansion, T&P valve replacement and pressure regulators."),
]

# slug, name, zips
LOCATIONS = [
    ("old-town-south-scottsdale", "Old Town & South Scottsdale", "85250, 85251, 85257"),
    ("mccormick-ranch-gainey-ranch-scottsdale-ranch", "McCormick Ranch, Gainey Ranch & Scottsdale Ranch", "85250, 85258, 85259"),
    ("kierland-grayhawk-dc-ranch", "Kierland, Grayhawk & DC Ranch", "85254, 85255, 85260"),
    ("north-scottsdale-troon-pinnacle-peak", "North Scottsdale: Troon, Pinnacle Peak & Desert Mountain", "85255, 85262, 85266"),
    ("paradise-valley", "Paradise Valley", "85253"),
    ("fountain-hills", "Fountain Hills", "85268"),
    ("arcadia-phoenix", "Arcadia, Phoenix", "85016, 85018"),
    ("tempe", "Tempe", "85281–85284"),
    ("cave-creek", "Cave Creek", "85331"),
]

DISCLOSURE = (
    f"Referral disclosure: {BRAND} is a referral service and does not perform water heater, plumbing "
    "or repair work. Calls and form requests may be connected to independent, participating local service "
    "providers, and calls may be recorded for quality and training. Providers are responsible for their own "
    f"licenses, insurance, pricing and work. {BRAND} may be compensated when calls or requests are connected."
)

ORG_ID = f"{DOMAIN}/#organization"
SITE_ID = f"{DOMAIN}/#website"
BIZ_ID = f"{DOMAIN}/#business"


def esc(s):
    return html.escape(s, quote=True)


ICON_PHONE = ('<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="currentColor">'
              '<path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20'
              'c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>')


def tel_link(label=None, cls="btn"):
    label = label or f"Call {PHONE_DISPLAY}"
    return f'<a class="{cls}" href="tel:{PHONE_TEL}">{ICON_PHONE}<span>{esc(label)}</span></a>'


# Logo: a tank water heater with a flame, on a deep navy tile with an orange base line.
LOGO_SVG = ('<svg aria-hidden="true" width="34" height="34" viewBox="0 0 64 64">'
            '<rect width="64" height="64" rx="14" fill="#12355b"/>'
            '<rect x="20" y="10" width="24" height="38" rx="9" fill="#eaf1f8"/>'
            '<path d="M26 10v-3M38 10v-3" stroke="#eaf1f8" stroke-width="3" stroke-linecap="round"/>'
            '<path d="M32 22c-4 5-6 8-6 11a6 6 0 0 0 12 0c0-3-2-6-6-11z" fill="#c2410c"/>'
            '<path d="M14 54h36" stroke="#f08a4b" stroke-width="5" stroke-linecap="round"/></svg>')

CRITICAL_CSS = """
:root{--ink:#18212b;--muted:#4a5563;--navy:#12355b;--navy-d:#0b2440;--orange:#c2410c;--orange-d:#9a3412;
--bg:#ffffff;--soft:#f2f6fa;--warm:#fff6ef;--line:#d8e0e8;--max:1120px}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;font:17px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;color:var(--ink);background:var(--bg)}
a{color:var(--navy)}a:hover{color:var(--orange-d)}
.wrap{max-width:var(--max);margin:0 auto;padding:0 20px}
.skip{position:absolute;left:-999px}.skip:focus{left:12px;top:12px;z-index:99;background:#fff;padding:8px 12px}
header.site{border-bottom:1px solid var(--line);background:#fff;position:sticky;top:0;z-index:50}
.hbar{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:66px}
.logo{display:flex;align-items:center;gap:10px;font-weight:800;font-size:1.12rem;color:var(--ink);text-decoration:none}
nav.main ul{list-style:none;margin:0;padding:0;display:flex;gap:4px;align-items:center}
nav.main a{display:block;padding:10px 12px;text-decoration:none;color:var(--ink);font-weight:600;border-radius:8px}
nav.main a:hover,nav.main a:focus{background:var(--soft);color:var(--navy-d)}
.btn{display:inline-flex;align-items:center;gap:8px;background:var(--orange);color:#fff;text-decoration:none;font-weight:700;
padding:12px 20px;border-radius:10px;border:0;line-height:1.2;cursor:pointer;font-size:1rem}
.btn:hover,.btn:focus{background:var(--orange-d);color:#fff}
.btn.alt{background:#fff;color:var(--navy-d);border:2px solid var(--navy)}
.hero{background:linear-gradient(160deg,var(--warm),#fff 45%,var(--soft));padding:48px 0 40px}
.hero .grid{display:grid;grid-template-columns:1.25fr .75fr;gap:32px;align-items:center}
h1{font-size:clamp(1.9rem,4vw,2.7rem);line-height:1.15;margin:0 0 14px;color:var(--navy-d)}
h2{font-size:clamp(1.45rem,2.6vw,1.85rem);line-height:1.25;margin:44px 0 14px;color:var(--navy-d)}
h3{font-size:1.2rem;margin:26px 0 8px}
.lead{font-size:1.15rem;color:var(--muted);margin:0 0 20px}
.chips{display:flex;flex-wrap:wrap;gap:8px;list-style:none;padding:0;margin:20px 0 0}
.chips li{background:#fff;border:1px solid var(--line);border-radius:999px;padding:6px 12px;font-size:.92rem;font-weight:600;color:var(--navy-d)}
.menu-toggle{display:none}
@media (max-width:960px){
 nav.main{display:none}nav.main.open{display:block;position:absolute;left:0;right:0;top:66px;background:#fff;border-bottom:1px solid var(--line);padding:8px 20px 90px;max-height:calc(100vh - 66px);max-height:calc(100dvh - 66px);overflow-y:auto;overscroll-behavior:contain}
 nav.main.open ul{flex-direction:column;align-items:stretch}
 .menu-toggle{display:inline-flex;background:#fff;border:2px solid var(--navy);color:var(--navy-d);border-radius:8px;padding:8px 12px;font-weight:700}
 .hcall{display:none}.hero .grid{grid-template-columns:1fr}.hero-art{display:none}
 body{padding-bottom:64px}
}
"""


def breadcrumb_html(trail):
    if not trail:
        return ""
    items = ['<a href="/">Home</a>']
    for name, url in trail[:-1]:
        items.append(f'<a href="{url}">{esc(name)}</a>')
    items.append(f'<span aria-current="page">{esc(trail[-1][0])}</span>')
    return '<nav class="crumbs wrap" aria-label="Breadcrumb">' + ' <span aria-hidden="true">/</span> '.join(items) + '</nav>'


def breadcrumb_schema(trail, url):
    if not trail:
        return None
    els = [{"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + "/"}]
    for i, (name, u) in enumerate(trail, start=2):
        els.append({"@type": "ListItem", "position": i, "name": name, "item": DOMAIN + u})
    return {"@type": "BreadcrumbList", "@id": DOMAIN + url + "#breadcrumb", "itemListElement": els}


def header_html():
    svc = "".join(f'<li><a href="/services/{s}/">{esc(n)}</a></li>' for s, n, _ in SERVICES)
    loc = "".join(f'<li><a href="/locations/{s}/">{esc(n)}</a></li>' for s, n, _ in LOCATIONS)
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="wrap hbar">
<a class="logo" href="/" aria-label="{BRAND} home">{LOGO_SVG}<span>{BRAND}</span></a>
<button class="menu-toggle" aria-expanded="false" aria-controls="mainnav">Menu</button>
<nav class="main" id="mainnav" aria-label="Main"><ul>
<li class="dd"><a href="/services/">Services</a><ul class="sub">{svc}</ul></li>
<li class="dd"><a href="/locations/">Locations</a><ul class="sub">{loc}</ul></li>
<li><a href="/blog/">Blog</a></li>
<li><a href="/about/">About</a></li>
<li><a href="/contact/">Contact</a></li>
</ul></nav>
<div class="hcall">{tel_link(PHONE_DISPLAY)}</div>
</div></header>"""


def social_html():
    return '<ul class="social">' + "".join(
        f'<li><a href="{u}" rel="noopener" aria-label="{BRAND} on {n}">'
        f'<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="currentColor">{p}</svg></a></li>'
        for n, u, p in SOCIAL) + "</ul>"


def footer_html():
    svc = "".join(f'<li><a href="/services/{s}/">{esc(n)}</a></li>' for s, n, _ in SERVICES)
    loc = "".join(f'<li><a href="/locations/{s}/">{esc(n)}</a></li>' for s, n, _ in LOCATIONS)
    return f"""<section class="callband"><div class="wrap">
<h2>Water heater trouble in Scottsdale?</h2>
<p>Call to be connected with an independent local water heater provider serving Scottsdale and the Northeast Valley.</p>
{tel_link()} <a class="btn alt" href="/contact/">Send a request</a>
</div></section>
<footer class="site"><div class="wrap fgrid">
<div><a class="logo light" href="/">{LOGO_SVG}<span>{BRAND}</span></a>
<p>A referral service connecting Scottsdale, AZ homeowners with independent local water heater and plumbing providers.</p>
<p><a class="ftel" href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></p>
{social_html()}</div>
<div><h3>Services</h3><ul>{svc}</ul></div>
<div><h3>Areas</h3><ul>{loc}</ul></div>
<div><h3>Company</h3><ul>
<li><a href="/about/">About</a></li><li><a href="/contact/">Contact</a></li><li><a href="/blog/">Blog</a></li>
<li><a href="/glossary/">Glossary</a></li><li><a href="/disclaimer/">Disclaimer</a></li>
<li><a href="/editorial-policy/">Editorial policy</a></li><li><a href="/privacy-policy/">Privacy policy</a></li>
<li><a href="/terms/">Terms</a></li><li><a href="/accessibility/">Accessibility</a></li></ul></div>
</div>
<div class="wrap disclosure"><p>{esc(DISCLOSURE)} <a href="/disclaimer/">Read the full disclaimer</a>.</p>
<p>&copy; 2026 {BRAND}. Serving Scottsdale, {COUNTY}, {STATE_FULL}.</p></div>
</footer>
<div class="mcall">{tel_link(f"Call {PHONE_DISPLAY}", "btn block")}</div>"""


def page(*, url, title, description, h_body, schema_nodes, trail=None, robots="index,follow",
         og_type="website", og_image=None, published=None, **_ignored):
    """Return a complete HTML document."""
    canonical = DOMAIN + url
    graph = [n for n in schema_nodes if n]
    bc = breadcrumb_schema(trail, url) if trail else None
    if bc:
        graph.append(bc)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
    assert len(title) <= 60, (url, len(title), title)
    assert len(description) <= 155, (url, len(description), description)
    return f"""<!doctype html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{DOMAIN}{og_image or '/assets/og-image.png'}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">{f'<meta property="article:published_time" content="{published}">' if published else ''}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(description)}">
<meta name="twitter:image" content="{DOMAIN}{og_image or '/assets/og-image.png'}">
<meta name="theme-color" content="#12355b">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<style>{" ".join(CRITICAL_CSS.split())}</style>
<link rel="stylesheet" href="/assets/site.css" media="print" onload="this.media='all'">
<noscript><link rel="stylesheet" href="/assets/site.css"></noscript>
<script type="application/ld+json">{ld}</script>
</head>
<body>
{header_html()}
{breadcrumb_html(trail)}
<main id="main">
{h_body}
</main>
{footer_html()}
<script src="/assets/site.js" defer></script>
</body>
</html>
"""


# ---------- schema helpers ----------

def org_node():
    return {
        "@type": "Organization", "@id": ORG_ID, "name": BRAND, "url": DOMAIN + "/",
        "logo": {"@type": "ImageObject", "url": DOMAIN + "/icon-512.png", "width": 512, "height": 512},
        "telephone": PHONE_TEL,
        "founder": {"@type": "Person", "name": OWNER},
        "publishingPrinciples": DOMAIN + "/editorial-policy/",
        "description": f"{BRAND} is a referral service that connects homeowners in Scottsdale, AZ with "
                       "independent local water heater and plumbing providers.",
    }


def website_node():
    return {"@type": "WebSite", "@id": SITE_ID, "url": DOMAIN + "/", "name": BRAND,
            "publisher": {"@id": ORG_ID}, "inLanguage": "en-US"}


MARICOPA = {"@type": "AdministrativeArea", "name": "Maricopa County, Arizona",
            "sameAs": "https://en.wikipedia.org/wiki/Maricopa_County,_Arizona"}


def area_nodes():
    return [
        {"@type": "City", "name": "Scottsdale", "sameAs": "https://en.wikipedia.org/wiki/Scottsdale,_Arizona",
         "containedInPlace": MARICOPA},
        {"@type": "City", "name": "Paradise Valley", "containedInPlace": {"@type": "AdministrativeArea", "name": "Maricopa County, Arizona"}},
        {"@type": "City", "name": "Fountain Hills", "containedInPlace": {"@type": "AdministrativeArea", "name": "Maricopa County, Arizona"}},
        {"@type": "City", "name": "Tempe", "containedInPlace": {"@type": "AdministrativeArea", "name": "Maricopa County, Arizona"}},
        {"@type": "City", "name": "Cave Creek", "containedInPlace": {"@type": "AdministrativeArea", "name": "Maricopa County, Arizona"}},
        {"@type": "Place", "name": "Arcadia, Phoenix", "containedInPlace": {"@type": "City", "name": "Phoenix"}},
    ]


def business_node():
    return {
        "@type": "Plumber", "@id": BIZ_ID, "name": BRAND, "url": DOMAIN + "/",
        "telephone": PHONE_TEL, "image": DOMAIN + "/assets/og-image.png",
        "parentOrganization": {"@id": ORG_ID},
        "description": f"{BRAND} is a referral service. Calls and requests are connected to independent local "
                       "water heater and plumbing providers serving Scottsdale and the Northeast Valley, AZ.",
        "areaServed": area_nodes(),
        "hasOfferCatalog": {
            "@type": "OfferCatalog", "name": "Water heater services in Scottsdale, AZ",
            "itemListElement": [
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": n,
                                                   "url": f"{DOMAIN}/services/{s}/"}}
                for s, n, _ in SERVICES
            ],
        },
    }


def webpage_node(url, name, description, about=None, mentions=None, citation=None, page_type="WebPage"):
    node = {"@type": page_type, "@id": DOMAIN + url + "#webpage", "url": DOMAIN + url, "name": name,
            "description": description, "isPartOf": {"@id": SITE_ID}, "inLanguage": "en-US",
            "dateModified": LAST_REVIEWED_ISO}
    if about:
        node["about"] = about
    if mentions:
        node["mentions"] = mentions
    if citation:
        node["citation"] = citation
    return node


def thing(name, wiki):
    return {"@type": "Thing", "name": name, "sameAs": wiki}


def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s)


def faq_node(url, faqs):
    return {"@type": "FAQPage", "@id": DOMAIN + url + "#faq",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in faqs]}


def faq_html(faqs, heading):
    items = "".join(f"<details><summary>{esc(q)}</summary><div>{a}</div></details>" for q, a in faqs)
    return f'<section class="faq"><h2>{esc(heading)}</h2>{items}</section>'


def cta_box(text, sub=""):
    sub_html = f"<p>{sub}</p>" if sub else ""
    return f'<aside class="cta"><p class="cta-h">{text}</p>{sub_html}{tel_link()}</aside>'


def clean(node):
    """Drop keys whose value is None (keeps JSON-LD tidy)."""
    return {k: v for k, v in node.items() if v is not None}


# Planned blog posts (Build 4). Cards link here before the posts exist; they 404 until Build 4.
BLOG = {
    "scottsdale-hard-water-water-heaters": ("How Scottsdale's hard water affects your water heater", "Hardness by area and what it does to tanks and tankless units."),
    "tankless-vs-tank-water-heater": ("Tankless vs tank water heaters for Scottsdale homes", "Cost, space, hot water supply and hard-water care compared."),
    "water-heater-replacement-cost-factors": ("What affects water heater replacement cost", "The parts, code items and choices that move the price."),
    "scottsdale-water-heater-permit": ("Do you need a permit to replace a water heater in Scottsdale?", "What the city requires and what the inspector checks."),
    "why-is-my-water-heater-leaking": ("Why is my water heater leaking?", "Top, bottom, relief valve and drain valve leaks explained."),
    "pilot-light-keeps-going-out": ("Water heater pilot light keeps going out: causes", "Thermocouples, drafts, venting and gas supply."),
    "hot-water-smells-like-rotten-eggs": ("Why does my hot water smell like rotten eggs?", "Anode rods, bacteria and how the smell is fixed."),
    "water-heater-popping-noise": ("Popping and rumbling: what water heater noises mean", "Sediment, scale and when noise means trouble."),
    "what-size-water-heater": ("What size water heater do I need?", "Gallons, first-hour rating and tankless flow rate."),
    "heat-pump-water-heater-srp-rebate": ("Heat pump water heaters in Valley garages and the SRP rebate", "How they work in hot garages and how the rebate works."),
    "hot-water-recirculation-wait-time": ("How long it takes to get hot water, and how recirculation helps", "Why far taps run cold and the fixes."),
    "expansion-tank-relief-valve-guide": ("Expansion tanks and relief valves: what they do", "Thermal expansion, pressure and safety valves."),
}
