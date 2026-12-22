"""Location pages and the locations hub (criteria Part 5 blueprint). Data in locations_data.py."""
from common import *  # noqa: F401,F403

LOC = {s: (n, z) for s, n, z in LOCATIONS}


def render(p):
    url = f"/locations/{p['slug']}/"
    name, zips = LOC[p["slug"]]
    th = "".join(f'<th scope="col">{esc(h)}</th>' for h in ["Problem", "Where it shows up", "What helps"])
    tr = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in p["problems"])
    tips = "".join(f"<li>{t}</li>" for t in p["tips"])
    why = "".join(f"<h3>{esc(h)}</h3><p>{b}</p>" for h, b in p["why"])
    svc_cards = "".join(
        f'<a class="card" href="/services/{s}/"><h3>{esc(n)}</h3><p>{esc(d)}</p><span class="more">{esc(n)} in {esc(p["short"])}</span></a>'
        for s, n, d in SERVICES)
    near = "".join(f'<li><a href="/locations/{s}/">Water heater repair in {esc(LOC[s][0])}</a></li>' for s in p["nearby"])
    sources = "".join(f'<li><a href="{u}" rel="noopener">{esc(t)}</a></li>' for t, u in p["sources"])
    h = f"""
<section class="hero svc"><div class="wrap">
<h1>{esc(p['h1'])}</h1>
<p class="lead">{p['lead']}</p>
<p>{tel_link()} <a class="btn alt" href="/contact/">Send a request</a></p>
<ul class="chips">{''.join(f'<li>{esc(c)}</li>' for c in p['chips'])}</ul>
</div></section>
<div class="wrap content">
<p class="answer"><strong>Quick answer:</strong> {p['quick']}</p>
<h2>{esc(p['why_h'])}</h2>
{p['why_intro']}
{why}
<h2>Common water heater problems in {esc(p['short'])}</h2>
<div class="tablewrap"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>
<h2>{esc(p['tips_h'])}</h2>
<ul class="checks">{tips}</ul>
<h2>{esc(p['topic_h'])}</h2>
{p['topic']}
{cta_box(*p['cta'])}
{faq_html(p['faqs'], 'Water heater questions in ' + p['short'])}
<h2>Water heater repair services in {esc(p['short'])}</h2>
<div class="cards">{svc_cards}</div>
<h2>Nearby areas covered</h2>
<ul class="pills"><li><a href="/">Water heater repair in Scottsdale</a></li>{near}<li><a href="/locations/">All areas served</a></li></ul>
<section class="sources"><h2>Sources</h2><ul>{sources}</ul>
<p class="reviewed">Last reviewed {LAST_REVIEWED}. Check local rules. See the <a href="/editorial-policy/">editorial policy</a>.</p></section>
</div>"""
    place = p["place"]
    service_node = {
        "@type": "Service", "@id": DOMAIN + url + "#service", "name": p["h1"],
        "serviceType": "Water heater repair, replacement and installation",
        "description": strip_tags(p["quick"]), "url": DOMAIN + url, "provider": {"@id": BIZ_ID},
        "areaServed": place,
        "availableChannel": {"@type": "ServiceChannel", "servicePhone": {"@type": "ContactPoint", "telephone": PHONE_TEL,
                                                                          "contactType": "customer service"},
                             "serviceUrl": DOMAIN + "/contact/"},
    }
    about = [{"@id": BIZ_ID}, thing("Water heating", "https://en.wikipedia.org/wiki/Water_heating")]
    mentions = [thing(*m) for m in p["mentions"]]
    nodes = [org_node(), website_node(),
             webpage_node(url, p["title"], p["desc"], about=about, mentions=mentions, citation=[u for _, u in p["sources"]]),
             service_node, faq_node(url, p["faqs"])]
    return dict(url=url, title=p["title"], description=p["desc"], h_body=h, schema_nodes=nodes,
                trail=[("Locations", "/locations/"), (name, url)])


def hub(pages):
    url = "/locations/"
    title = "Areas Served | Water Heater Repair Near Scottsdale, AZ"
    desc = ("Water heater repair areas near Scottsdale, AZ: Old Town, McCormick Ranch, Kierland, North Scottsdale, "
            "Paradise Valley, Fountain Hills, Tempe and more.")
    blurbs = {p["slug"]: p["card"] for p in pages}
    cards = "".join(
        f'<a class="card" href="/locations/{s}/"><h3>{esc(n)}</h3><p>{esc(blurbs.get(s, ""))}</p><span class="more">Zip {esc(z)}</span></a>'
        for s, n, z in LOCATIONS)
    inner = f"""<p class="lead">Calls and requests are connected with independent water heater providers across Scottsdale and the Northeast Valley. Each area page covers local water, housing and permit details.</p>
<p>Water hardness, housing age and even the water provider change from one part of the Valley to the next. That is why each area has its own page. Start with <a href="/">water heater repair in Scottsdale</a> for general help, or pick your area below.</p>
<h2>Water heater repair near Scottsdale: areas served</h2>
<div class="cards">{cards}</div>
<h2>How the areas differ</h2>
<div class="tablewrap"><table><thead><tr><th scope="col">Area</th><th scope="col">Water provider</th><th scope="col">What to know</th></tr></thead><tbody>
<tr><td>Scottsdale (Old Town to North Scottsdale)</td><td>City of Scottsdale</td><td>Hardness runs from 22–25 grains per gallon south of Indian School Road to 16–18 north of Chaparral Road</td></tr>
<tr><td>Paradise Valley</td><td>Mostly EPCOR (Paradise Valley district); some streets other providers</td><td>Large custom homes, often two heaters and recirculation</td></tr>
<tr><td>Fountain Hills</td><td>EPCOR (Chaparral City district)</td><td>Hillside homes; EPCOR also serves parts of Scottsdale</td></tr>
<tr><td>Arcadia, Phoenix</td><td>City of Phoenix</td><td>Phoenix permit rules apply instead of Scottsdale's</td></tr>
<tr><td>Tempe</td><td>City of Tempe</td><td>Older ranch homes, condos near ASU; Tempe permit rules apply</td></tr>
<tr><td>Cave Creek</td><td>Town of Cave Creek; some private wells</td><td>Rural lots, propane and well water in some homes</td></tr>
</tbody></table></div>
{cta_box("Not sure if your area is covered?", "Call with your cross streets or zip code and your call is connected with a local provider.")}"""
    items = [{"@type": "ListItem", "position": i + 1, "url": f"{DOMAIN}/locations/{s}/", "name": n}
             for i, (s, n, _) in enumerate(LOCATIONS)]
    nodes = [org_node(), website_node(), webpage_node(url, title, desc, page_type="CollectionPage"),
             {"@type": "ItemList", "@id": DOMAIN + url + "#list", "itemListElement": items}]
    return dict(url=url, title=title, description=desc, trail=[("Locations", url)],
                h_body=f'<div class="wrap content"><h1>Water Heater Repair Areas Near Scottsdale, AZ</h1>{inner}</div>',
                schema_nodes=nodes)
