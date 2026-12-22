"""Service page renderer (criteria Part 4 blueprint). Page data lives in services_a.py / services_b.py."""
from common import *  # noqa: F401,F403

SVC = {s: (n, d) for s, n, d in SERVICES}


def render(p):
    url = f"/services/{p['slug']}/"
    name = SVC[p["slug"]][0]
    inc = "".join(f"<li>{x}</li>" for x in p["included"])
    th = "".join(f'<th scope="col">{esc(h)}</th>' for h in p["table"]["head"])
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in p["table"]["rows"])
    steps = "".join(f"<li><strong>{esc(a)}.</strong> {b}</li>" for a, b in p["process"])
    gaps = ""
    for i, (h, body) in enumerate(p["sections"]):
        gaps += f"<h2>{esc(h)}</h2>{body}"
        if i == 1 and p.get("cta2"):
            gaps += cta_box(*p["cta2"])
    cost = "".join(f"<li><strong>{esc(a)}:</strong> {b}</li>" for a, b in p["cost"])
    diy_ok = "".join(f"<li>{x}</li>" for x in p["diy"]["ok"])
    diy_pro = "".join(f"<li>{x}</li>" for x in p["diy"]["pro"])
    sources = "".join(f'<li><a href="{u}" rel="noopener">{esc(t)}</a></li>' for t, u in p["sources"])
    related = "".join(
        f'<a class="card" href="/services/{s}/"><h3>{esc(SVC[s][0])}</h3><p>{esc(SVC[s][1])}</p><span class="more">{esc(SVC[s][0])} in Scottsdale</span></a>'
        for s in p["related"])
    pills = "".join(f'<li><a href="/locations/{s}/">{esc(p["short"])} in {esc(n)}</a></li>' for s, n, _ in LOCATIONS)
    guides = "".join(
        f'<a class="card" href="/blog/{b}/"><h3>{esc(BLOG[b][0])}</h3><p>{esc(BLOG[b][1])}</p><span class="more">Read the guide</span></a>'
        for b in p["guides"])
    h = f"""
<section class="hero svc"><div class="wrap">
<h1>{esc(p['h1'])}</h1>
<p class="lead">{p['lead']}</p>
<p>{tel_link()} <a class="btn alt" href="/contact/">Send a request</a></p>
<ul class="chips">{''.join(f'<li>{esc(c)}</li>' for c in p['chips'])}</ul>
</div></section>
<div class="wrap content">
<p class="answer"><strong>Quick answer:</strong> {p['quick']}</p>
<h2>{esc(p['included_h'])}</h2>
<ul class="checks">{inc}</ul>
<h2>{esc(p['table_h'])}</h2>
<div class="tablewrap"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>
{cta_box(*p['cta1'])}
<h2>{esc(p['process_h'])}</h2>
<ol class="steps">{steps}</ol>
{gaps}
<h2>{esc(p['cost_h'])}</h2>
<p>{p['cost_intro']}</p>
<ul>{cost}</ul>
<p>Ask for a written estimate that lists the model or parts, the labor, any code items, the permit if one is needed, and what the warranty covers.</p>
<h2>{esc(p['diy_h'])}</h2>
<div class="two"><div><h3>Safe for most homeowners</h3><ul class="checks">{diy_ok}</ul></div>
<div><h3>Call a provider when</h3><ul class="checks">{diy_pro}</ul></div></div>
<h2>Arizona rules, permits and insurance</h2>
{p['legal']}
<p class="localnote"><strong>Local note:</strong> {p['local']}</p>
{cta_box(*p['cta3'])}
{faq_html(p['faqs'], name + ' questions')}
<section class="sources"><h2>Sources</h2><ul>{sources}</ul>
<p class="reviewed">Last reviewed {LAST_REVIEWED}. This page is general information, not professional plumbing, gas, electrical, legal or insurance advice. Read the <a href="/editorial-policy/">editorial policy</a>.</p></section>
<h2>Related water heater services</h2>
<div class="cards">{related}</div>
<h2>{esc(p['short'])} near you</h2>
<ul class="pills">{pills}</ul>
<h2>Helpful guides</h2>
<div class="cards">{guides}</div>
</div>"""
    service_node = {
        "@type": "Service", "@id": DOMAIN + url + "#service", "name": p["h1"], "serviceType": p["service_type"],
        "description": strip_tags(p["quick"]), "url": DOMAIN + url, "provider": {"@id": BIZ_ID},
        "areaServed": area_nodes(),
        "availableChannel": {"@type": "ServiceChannel", "servicePhone": {"@type": "ContactPoint", "telephone": PHONE_TEL,
                                                                          "contactType": "customer service"},
                             "serviceUrl": DOMAIN + "/contact/"},
    }
    about = [{"@id": BIZ_ID}, thing(*p["about_thing"])]
    mentions = [thing(*m) for m in p["mentions"]]
    nodes = [org_node(), website_node(),
             webpage_node(url, p["title"], p["desc"], about=about, mentions=mentions, citation=[u for _, u in p["sources"]]),
             service_node, faq_node(url, p["faqs"])]
    return dict(url=url, title=p["title"], description=p["desc"], h_body=h, schema_nodes=nodes,
                trail=[("Services", "/services/"), (name, url)])
