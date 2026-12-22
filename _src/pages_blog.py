"""Blog posts, blog hub, glossary and glossary auto-links (Blog Post Criteria doc, Parts 4–11)."""
import io
import re

from common import *  # noqa: F401,F403
from glossary_data import TERMS

AUTHOR = f"{BRAND} Editorial"
PUBLISHED = "December 21, 2026"
PUBLISHED_ISO = "2026-12-21"
CATEGORIES = ["Repairs & Problems", "Buying & Replacement", "Maintenance & Hard Water", "Efficiency & Rebates"]


def slugify(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")


# ---------------- glossary auto-links ----------------
def autolink(html_in, limit=4, skip_slugs=()):
    """Link the first mention of up to `limit` glossary terms, inside <p> text only, never inside <a>."""
    used = 0
    done = set()
    order = sorted(TERMS, key=lambda t: -len(t[0]))

    def link_text(text):
        nonlocal used
        for term, _, _ in order:
            if used >= limit:
                break
            slug = slugify(term)
            if slug in done or slug in skip_slugs:
                continue
            esc_term = term.replace("&", "&amp;")
            pat = re.compile(r"(?<![\w/#-])(" + re.escape(esc_term) + r")(?![\w-])", re.I)
            m = pat.search(text)
            if m:
                text = text[:m.start()] + f'<a href="/glossary/#{slug}">{m.group(1)}</a>' + text[m.end():]
                done.add(slug)
                used += 1
        return text

    def para(m):
        inner = m.group(2)
        parts = re.split(r"(<a\b.*?</a>|<[^>]+>)", inner, flags=re.S)
        out = []
        for part in parts:
            if part.startswith("<"):
                out.append(part)
            else:
                out.append(link_text(part))
        return m.group(1) + "".join(out) + m.group(3)

    return re.sub(r"(<p(?:\s[^>]*)?>)(.*?)(</p>)", para, html_in, flags=re.S)


# ---------------- featured images ----------------
def _font(sz, bold=True):
    from PIL import ImageFont
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    try:
        return ImageFont.truetype(p, sz)
    except OSError:
        return ImageFont.load_default()


def featured_image(title, category):
    from PIL import Image, ImageDraw
    W, H = 1200, 630
    im = Image.new("RGB", (W, H), (11, 36, 64))
    d = ImageDraw.Draw(im)
    d.rectangle([0, H - 18, W, H], fill=(194, 65, 12))
    # simple tank motif at right
    d.rounded_rectangle([930, 150, 1090, 470], radius=50, outline=(234, 241, 248), width=8)
    d.rectangle([944, 390, 1076, 440], fill=(201, 183, 156))
    d.polygon([(1010, 480), (990, 520), (1030, 520)], fill=(240, 138, 75))
    d.text((80, 70), category.upper(), font=_font(28), fill=(246, 168, 120))
    words, lines, cur = title.split(), [], ""
    f = _font(58)
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) > 800:
            lines.append(cur)
            cur = w
        else:
            cur = t
    lines.append(cur)
    y = 130
    for ln in lines[:5]:
        d.text((80, y), ln, font=f, fill=(255, 255, 255))
        y += 72
    d.text((80, H - 90), f"{BRAND} · Scottsdale, AZ", font=_font(30, False), fill=(213, 222, 234))
    jpg, webp = io.BytesIO(), io.BytesIO()
    im.save(jpg, "JPEG", quality=82, optimize=True, progressive=True)
    im.save(webp, "WEBP", quality=80)
    return jpg.getvalue(), webp.getvalue()


# ---------------- post renderer ----------------
def words_in(html_text):
    t = re.sub(r"<[^>]+>", " ", html_text)
    return len(re.findall(r"[\w'’-]+", t))


def render_post(p, all_posts):
    url = f"/blog/{p['slug']}/"
    secs = ""
    for i, (h, body) in enumerate(p["sections"]):
        secs += f"<h2>{esc(h)}</h2>{body}"
        if i == 0:
            secs += cta_box(*p["cta1"])
    faqs = p["faqs"]
    sources = "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{esc(t)}</a></li>' for t, u in p["sources"])
    rel = "".join(
        f'<a class="card" href="/blog/{s}/"><h3>{esc(all_posts[s]["h1"])}</h3><p>{esc(all_posts[s]["card"])}</p><span class="more">Read the guide</span></a>'
        for s in p["related_cards"] if s in all_posts)
    body = f"""
<p class="answer"><strong>Short answer:</strong> {p['short_answer']}</p>
<p>{p['opening']}</p>
<p class="small">{p.get('scope', 'This is general information, not professional plumbing, gas, electrical, legal or insurance advice. Every home and heater is different.')}</p>
{secs}
<p class="localnote"><strong>Local note:</strong> {p['local']}</p>
<p><strong>Related reading:</strong> {p['related_reading']}</p>
<h2>When should you call a water heater professional?</h2>
{p['call_when']}
<p class="finalcta"><strong>{esc(p['final_cta'])}</strong> Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> to reach a local water heater provider.</p>
"""
    body = autolink(body)
    wc = words_in(body) + sum(words_in(q + " " + a) for q, a in faqs)
    minutes = max(4, round(wc / 230))
    jpg = f"/blog/img/{p['slug']}.jpg"
    webp = f"/blog/img/{p['slug']}.webp"
    h = f"""
<article class="wrap content post">
<header class="posthead">
<p class="cat">{esc(p['category'])}</p>
<h1>{esc(p['h1'])}</h1>
<p class="byline">By {esc(AUTHOR)} · Published {PUBLISHED} · Updated {LAST_REVIEWED} · {minutes} min read</p>
</header>
<picture><source srcset="{webp}" type="image/webp"><img class="feat" src="{jpg}" width="1200" height="630" alt="{esc(p['alt'])}" fetchpriority="high"></picture>
{body}
{faq_html(faqs, p['faq_h'])}
<section class="sources"><h2>Sources</h2><ul>{sources}</ul></section>
<aside class="authorbox"><p><strong>About this article.</strong> Written by {esc(AUTHOR)} and checked against the sources listed above. Last updated {LAST_REVIEWED}. General information, not legal, insurance or professional advice. Read the <a href="/editorial-policy/">editorial policy</a> and the <a href="/disclaimer/">disclaimer</a>.</p></aside>
<h2>Related guides</h2>
<div class="cards">{rel}</div>
</article>"""
    post_node = {
        "@type": "BlogPosting", "@id": DOMAIN + url + "#post", "headline": p["h1"], "description": p["desc"],
        "image": {"@type": "ImageObject", "url": DOMAIN + jpg, "width": 1200, "height": 630},
        "datePublished": PUBLISHED_ISO, "dateModified": LAST_REVIEWED_ISO,
        "author": {"@type": "Organization", "name": AUTHOR, "url": DOMAIN + "/about/"},
        "publisher": {"@id": ORG_ID}, "inLanguage": "en-US", "wordCount": wc,
        "mainEntityOfPage": {"@id": DOMAIN + url + "#webpage"}, "url": DOMAIN + url,
        "citation": [u for _, u in p["sources"]], "articleSection": p["category"],
    }
    about = [thing(*p["about"])]
    mentions = [thing(*m) for m in p["mentions"]]
    nodes = [org_node(), website_node(), webpage_node(url, p["title"], p["desc"], about=about, mentions=mentions),
             post_node, faq_node(url, faqs)]
    d = dict(url=url, title=p["title"], description=p["desc"], h_body=h, schema_nodes=nodes,
             trail=[("Blog", "/blog/"), (p["crumb"], url)], og_type="article", og_image=jpg, published=PUBLISHED_ISO)
    d["_wc"] = wc
    d["_img"] = featured_image(p["h1"], p["category"])
    return d


def hub(posts):
    url = "/blog/"
    title = "Water Heater Guides for Scottsdale Homes | Blog"
    desc = ("Water heater guides for Scottsdale homeowners: leaks, tankless vs tank, hard water, replacement costs, "
            "rebates and maintenance.")
    groups = ""
    for cat in CATEGORIES:
        items = [p for p in posts if p["category"] == cat]
        if not items:
            continue
        cards = "".join(
            f'<a class="card" href="/blog/{p["slug"]}/"><img src="/blog/img/{p["slug"]}.webp" width="1200" height="630" alt="{esc(p["alt"])}" loading="lazy">'
            f'<h3>{esc(p["h1"])}</h3><p>{esc(p["card"])}</p><span class="more">Read the guide</span></a>' for p in items)
        groups += f'<h2>{esc(cat)}</h2><div class="cards">{cards}</div>'
    inner = f"""<p class="lead">Plain-language guides to water heater problems, choices and costs for Scottsdale and the Northeast Valley, written by {esc(AUTHOR)} and checked against primary sources.</p>
<p>Looking for help now? Start with <a href="/">water heater repair in Scottsdale</a>, or look up a term in the <a href="/glossary/">water heater glossary</a>.</p>
{groups}"""
    nodes = [org_node(), website_node(), webpage_node(url, title, desc, page_type="CollectionPage"),
             {"@type": "Blog", "@id": DOMAIN + url + "#blog", "name": f"{BRAND} Blog", "url": DOMAIN + url,
              "publisher": {"@id": ORG_ID},
              "blogPost": [{"@id": f"{DOMAIN}/blog/{p['slug']}/#post"} for p in posts]}]
    return dict(url=url, title=title, description=desc, trail=[("Blog", url)], schema_nodes=nodes,
                h_body=f'<div class="wrap content"><h1>Water Heater Guides</h1>{inner}</div>')


def glossary():
    url = "/glossary/"
    title = "Water Heater Glossary | Scottsdale Heater Pros"
    desc = ("Plain-English water heater glossary: anode rod, T&P valve, first-hour rating, UEF, thermal expansion, "
            "descaling, hard water and 50+ more terms.")
    terms = sorted(TERMS, key=lambda t: t[0].lower())
    letters = sorted({t[0][0].upper() for t in terms})
    jump = " ".join(f'<a href="#letter-{L}">{L}</a>' for L in letters)
    body, cur = "", None
    for term, definition, link in terms:
        L = term[0].upper()
        if L != cur:
            if cur:
                body += "</dl>"
            body += f'<h2 id="letter-{L}">{L}</h2><dl class="gloss">'
            cur = L
        more = f' <a href="{link[0]}">{esc(link[1])}</a>.' if link else ""
        body += f'<dt id="{slugify(term)}">{esc(term)}</dt><dd>{definition}{more}</dd>'
    body += "</dl>"
    inner = f"""<p class="lead">Short, plain-English definitions of the water heater terms used across this site. Each term links to the page that explains it best.</p>
<p>Return to <a href="/">water heater repair in Scottsdale</a> or browse the <a href="/blog/">water heater guides</a>.</p>
<nav class="az" aria-label="Glossary letters">{jump}</nav>
{body}"""
    dts = [{"@type": "DefinedTerm", "@id": f"{DOMAIN}{url}#{slugify(t)}", "name": t, "description": strip_tags(dfn),
            "inDefinedTermSet": {"@id": DOMAIN + url + "#set"}} for t, dfn, _ in terms]
    nodes = [org_node(), website_node(), webpage_node(url, title, desc),
             {"@type": "DefinedTermSet", "@id": DOMAIN + url + "#set", "name": "Water heater glossary", "hasDefinedTerm": dts}]
    return dict(url=url, title=title, description=desc, trail=[("Glossary", url)], schema_nodes=nodes,
                h_body=f'<div class="wrap content narrow"><h1>Water Heater Glossary</h1>{inner}</div>')
