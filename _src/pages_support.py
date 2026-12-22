"""Services hub, about, contact, trust and legal pages, thank-you and 404."""
from common import *  # noqa: F401,F403

SITE_HOST = "waterheaterrepairscottsdaleaz.us"


def simple(url, title, desc, h1, inner, trail, page_type="WebPage", extra_nodes=None, robots="index,follow"):
    nodes = [org_node(), website_node(), webpage_node(url, title, desc, page_type=page_type)]
    nodes += extra_nodes or []
    return dict(url=url, title=title, description=desc, trail=trail, robots=robots,
                h_body=f'<div class="wrap content narrow"><h1>{esc(h1)}</h1>{inner}</div>',
                schema_nodes=nodes)


# ---------------- Services hub ----------------
def services_hub():
    url = "/services/"
    title = "Water Heater Services Scottsdale AZ | Scottsdale Heater Pros"
    desc = ("Water heater services in Scottsdale, AZ: repair, replacement, tankless installation and repair, "
            "flushing, leaks, recirculation pumps and heat pump heaters.")
    cards = "".join(
        f'<a class="card" href="/services/{s}/"><h3>{esc(n)}</h3><p>{esc(d)}</p><span class="more">{esc(n)} in Scottsdale</span></a>'
        for s, n, d in SERVICES)
    inner = f"""<p class="lead">Each service below covers one kind of water heater problem or project in Scottsdale and the cities nearby. Calls and requests are connected with independent local water heater and plumbing providers.</p>
<p>Not sure which one fits? Start with the symptom. No hot water on a gas heater points to <a href="/services/gas-water-heater-repair/">gas water heater repair</a>. Water on the floor points to <a href="/services/water-heater-leak-repair/">water heater leak repair</a>. Popping and rumbling point to a <a href="/services/water-heater-flush-descaling/">flush</a>. For general troubleshooting, start with <a href="/">water heater repair in Scottsdale</a>.</p>
<h2>Water heater repair and installation services in Scottsdale, AZ</h2>
<p>Water heater companies around Scottsdale usually split the work into repairs, replacements and upgrades. These pages follow the same split. Repair pages explain the parts that fail and how a provider diagnoses them. Installation pages explain sizing, permits, venting, gas lines and rebates.</p>
<div class="cards">{cards}</div>
<h2>Tank, tankless or heat pump?</h2>
<p>Most Scottsdale homes have a 40 to 75 gallon gas or electric tank in the garage. Tankless heaters save space and do not run out of hot water, but they need regular descaling in Scottsdale's hard water. Heat pump water heaters use far less electricity and work well in warm garages. The <a href="/services/water-heater-replacement/">replacement page</a> compares all three.</p>
<h2>Before any work starts</h2>
<p>Ask the provider for an Arizona Registrar of Contractors (ROC) license number and check it on the ROC website. Get a written estimate that lists the heater model, the parts, the code items and the City of Scottsdale permit for a replacement.</p>
{cta_box("Not sure which service you need?", "Call and describe what is happening. Your call is connected with a local provider.")}"""
    items = [{"@type": "ListItem", "position": i + 1, "url": f"{DOMAIN}/services/{s}/", "name": n}
             for i, (s, n, _) in enumerate(SERVICES)]
    return simple(url, title, desc, "Water Heater Services in Scottsdale, AZ", inner,
                  [("Services", url)], page_type="CollectionPage",
                  extra_nodes=[{"@type": "ItemList", "@id": DOMAIN + url + "#list", "itemListElement": items}])


# ---------------- About ----------------
def about():
    url = "/about/"
    title = "About Scottsdale Heater Pros | Water Heater Referrals"
    desc = ("About Scottsdale Heater Pros, a referral service that connects Scottsdale, AZ homeowners with "
            "independent local water heater and plumbing providers.")
    inner = f"""<p class="lead">{BRAND} helps people in Scottsdale and the Northeast Valley reach local water heater help with one call or one short request.</p>
<h2>What {BRAND} is</h2>
<p>{BRAND} is a referral service run by {OWNER}. It does not employ plumbers or water heater technicians and does not perform any work itself. When you call or send a request, it may be connected to an independent, participating local provider who serves your area. That provider is responsible for its own license, insurance, pricing and work.</p>
<h2>Why this site exists</h2>
<p>When a water heater fails, most search results are directories or companies that cover the whole Phoenix area. This site focuses on one problem, water heaters, in one place: Scottsdale and the communities around it. It explains how Scottsdale's hard water affects heaters, what the city's permit rules say, what fails and what the repair and replacement choices are. That way you can talk with a provider with more confidence.</p>
<h2>How the content is written</h2>
<p>Pages are researched from primary sources such as the City of Scottsdale, the Arizona Registrar of Contractors, Arizona statutes and utility programs, and each service page lists its sources. Prices are never invented, and the site does not publish reviews or ratings it cannot verify. Read the <a href="/editorial-policy/">editorial policy</a> for details.</p>
<h2>Areas covered</h2>
<p>Scottsdale, including Old Town, McCormick Ranch, Gainey Ranch, Scottsdale Ranch, Kierland, Grayhawk, DC Ranch, Troon and Pinnacle Peak, plus Paradise Valley, Fountain Hills, Arcadia in Phoenix, Tempe and Cave Creek. See <a href="/locations/">areas served</a>.</p>
<h2>How to reach {BRAND}</h2>
<p>Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or use the <a href="/contact/">contact form</a>. Read the <a href="/disclaimer/">disclaimer</a> to see how referrals work.</p>"""
    node = {"@type": "AboutPage", "@id": DOMAIN + url + "#webpage", "url": DOMAIN + url, "name": title,
            "description": desc, "isPartOf": {"@id": SITE_ID}, "about": {"@id": ORG_ID}, "inLanguage": "en-US"}
    d = simple(url, title, desc, f"About {BRAND}", inner, [("About", url)])
    d["schema_nodes"] = [org_node(), website_node(), node]
    return d


# ---------------- Contact ----------------
def contact():
    url = "/contact/"
    title = "Contact Scottsdale Heater Pros | Water Heater Help"
    desc = (f"Contact Scottsdale Heater Pros. Call {PHONE_DISPLAY} or send a request to be connected with "
            "an independent local water heater provider in Scottsdale, AZ.")
    options = "".join(f'<option value="{esc(n)}">{esc(n)}</option>' for _, n, _ in SERVICES)
    inner = f"""<p class="lead">Call for the quickest connection, or send a short request and a local provider can follow up.</p>
<p class="bigtel"><a href="tel:{PHONE_TEL}">{ICON_PHONE} {PHONE_DISPLAY}</a></p>

<h2>Send a request</h2>
<form class="lead-form" id="lead-form" action="/api/lead" method="post" novalidate>
<div class="frow"><label for="f-name">Name</label><input id="f-name" name="name" type="text" autocomplete="name" required maxlength="80"></div>
<div class="frow"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required inputmode="tel" maxlength="20"></div>
<div class="frow"><label for="f-zip">ZIP code</label><input id="f-zip" name="zip" type="text" inputmode="numeric" pattern="[0-9]{{5}}" required maxlength="5"></div>
<div class="frow"><label for="f-service">What do you need?</label><select id="f-service" name="service" required>
<option value="">Choose one</option>{options}<option value="Not sure">Not sure</option></select></div>
<div class="frow"><label for="f-msg">What is happening? <span class="opt">(optional)</span></label><textarea id="f-msg" name="message" rows="4" maxlength="1500"></textarea></div>
<div class="hp" aria-hidden="true"><label for="f-company">Company</label><input id="f-company" name="company" type="text" tabindex="-1" autocomplete="off"></div>
<div class="frow check"><input id="f-consent" name="consent" type="checkbox" value="yes" required>
<label for="f-consent">I agree that {BRAND} and a participating local provider may call or text me at the number above about this request. Consent is not a condition of any purchase. Message and data rates may apply.</label></div>
<button class="btn" type="submit">Send request</button>
<p class="fstatus" id="f-status" role="status" aria-live="polite"></p>
</form>
<p class="small">Requests are shared with an independent local provider, as described in the <a href="/privacy-policy/">privacy policy</a>.</p>

<h2>What to have ready</h2>
<ul class="checks">
<li>Your address or nearest cross streets in Scottsdale or the nearby city</li>
<li>Gas, propane or electric, and tank or tankless</li>
<li>The brand and the age from the label, if you can see it</li>
<li>What is happening: no hot water, a leak, a noise, a smell, a dripping relief valve or an error code</li>
<li>Where the heater is: garage, closet, attic or utility room</li>
</ul>
<h2>If water is spreading or you smell gas</h2>
<p>For a leak, close the cold-water shutoff valve above the heater and turn off the gas valve or the breaker if it is safe to do so. If you smell gas, leave the house first, then call Southwest Gas or 911 from outside.</p>
<h2>About referrals</h2>
<p>{BRAND} is a referral service. Calls and requests may be connected to independent, participating local providers, and calls may be recorded for quality and training. See the <a href="/disclaimer/">disclaimer</a> and <a href="/privacy-policy/">privacy policy</a>.</p>"""
    node = {"@type": "ContactPage", "@id": DOMAIN + url + "#webpage", "url": DOMAIN + url, "name": title,
            "description": desc, "isPartOf": {"@id": SITE_ID}, "about": {"@id": ORG_ID}, "inLanguage": "en-US"}
    d = simple(url, title, desc, f"Contact {BRAND}", inner, [("Contact", url)])
    d["schema_nodes"] = [org_node(), website_node(), node]
    return d


def thank_you():
    url = "/thank-you/"
    title = "Request Received | Scottsdale Heater Pros"
    desc = "Your water heater request was received and is being shared with an independent local provider."
    inner = f"""<p class="lead">Thank you. Your request was received.</p>
<p>It is being shared with an independent local water heater provider serving your area, who may call or text you at the number you gave. For a quicker connection, call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>.</p>
<ul><li><a href="/">Water heater repair in Scottsdale (home)</a></li><li><a href="/services/">All water heater services</a></li><li><a href="/blog/">Water heater guides</a></li></ul>"""
    return simple(url, title, desc, "Request received", inner, None, robots="noindex,follow")


# ---------------- Disclaimer ----------------
def disclaimer():
    url = "/disclaimer/"
    title = "Disclaimer | Scottsdale Heater Pros"
    desc = ("How Scottsdale Heater Pros works as a referral service, how calls and requests are connected and "
            "recorded, and what the site's information is and is not.")
    inner = f"""<p class="doc">Document: Referral and website disclaimer for {BRAND}, {SITE_HOST}, operated by {OWNER}. Last updated {LAST_REVIEWED}.</p>
<h2>Referral service</h2>
<p>{BRAND} is a referral service and does not perform water heater, plumbing, gas, electrical or any other construction work. {BRAND} does not employ technicians, plumbers or contractors.</p>
<h2>How calls and requests are connected</h2>
<p>Calls placed through this website, and requests sent through its contact form, may be connected to independent, participating local service providers. {BRAND} does not guarantee that a provider will be available for every request, location or time, and does not guarantee any outcome.</p>
<h2>Call recording</h2>
<p>Calls may be recorded for quality and training. Arizona law (A.R.S. § 13-3005) allows a call to be recorded with the consent of one party to the call. Callers are still told when a call may be recorded. If you do not want to be recorded, you may end the call and use the contact form instead.</p>
<h2>Providers are independent</h2>
<p>Each provider is solely responsible for its own licenses, insurance, permits, pricing, estimates, warranties, scheduling and work. {BRAND} does not supervise or control providers' work. Before hiring anyone, check the contractor's license on the Arizona Registrar of Contractors website (roc.az.gov) and get a written estimate.</p>
<h2>Compensation</h2>
<p>{BRAND} may be compensated when calls or requests are connected to providers. This does not add a separate charge to the caller from {BRAND}.</p>
<h2>Information on this website</h2>
<p>Content on this website is general information about water heaters, plumbing and related rules. It is not professional plumbing, gas, electrical, legal, insurance or financial advice. Every home is different, and laws, codes and utility programs change, so check current requirements with the City of Scottsdale, your utility or a qualified professional.</p>
<h2>Safety</h2>
<p>Water heaters involve gas, electricity, high temperatures and pressure. If you smell gas, leave the building and call your gas utility or 911 from outside. Do not attempt repairs you are not qualified to make.</p>
<h2>No endorsements</h2>
<p>Mention of an agency, standard, brand, product or method does not imply endorsement. Links to third-party websites are provided for convenience, and {BRAND} is not responsible for their content.</p>
<h2>Questions</h2>
<p>Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or use the <a href="/contact/">contact form</a>.</p>"""
    return simple(url, title, desc, "Disclaimer", inner, [("Disclaimer", url)])


# ---------------- Editorial policy ----------------
def editorial():
    url = "/editorial-policy/"
    title = "Editorial Policy | Scottsdale Heater Pros"
    desc = ("How Scottsdale Heater Pros researches, writes, fact-checks and updates its water heater guides "
            "for Scottsdale, AZ, and how to report an error.")
    inner = f"""<p class="doc">Document: Editorial policy for {BRAND} content, published by {OWNER}. Last updated {LAST_REVIEWED}.</p>
<h2>Who writes the content</h2>
<p>Content on this site is written and edited for {BRAND}, under the direction of {OWNER}, to help Scottsdale-area homeowners understand water heaters and the choices they face. It is written in plain language for homeowners, renters, landlords and small business owners.</p>
<h2>How content is researched</h2>
<ul>
<li>Primary sources first: the City of Scottsdale (water quality, building and permit pages), the Arizona Registrar of Contractors, Arizona statutes and rules, utility rebate programs and manufacturer instructions.</li>
<li>Local facts such as zip codes, neighborhoods, housing ages and water hardness are checked against public records and government data before they are published.</li>
<li>Keyword and search data come from Semrush and are used only to decide which questions to answer.</li>
</ul>
<h2>Fact-checking</h2>
<p>Statistics, legal references and technical claims are checked against their sources, and service pages list those sources. When a claim cannot be verified, it is removed.</p>
<h2>What this site does not do</h2>
<ul>
<li>No invented prices, response times, ratings, reviews, testimonials, awards or credentials.</li>
<li>No claims that {BRAND} performs work, holds contractor licenses or employs technicians. It is a referral service.</li>
<li>No legal, insurance or safety advice beyond pointing readers to the right agency, utility or professional.</li>
</ul>
<h2>Review cycle</h2>
<p>Pages are reviewed at least once a year and whenever a cited law, code, rebate or source changes. Each service page shows a "Last reviewed" date.</p>
<h2>Referral disclosure</h2>
<p>{BRAND} may be compensated when calls or requests are connected to independent local providers. This does not change which facts are reported. See the <a href="/disclaimer/">disclaimer</a>.</p>
<h2>Reporting an error</h2>
<p>If you find a mistake or an outdated fact, call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or use the <a href="/contact/">contact form</a> and say you are reporting a website correction. Confirmed errors are fixed and the page's review date is updated.</p>"""
    return simple(url, title, desc, "Editorial Policy", inner, [("Editorial policy", url)])


# ---------------- Privacy ----------------
def privacy():
    url = "/privacy-policy/"
    title = "Privacy Policy | Scottsdale Heater Pros"
    desc = ("How Scottsdale Heater Pros collects, uses, shares and protects information from website visitors, "
            "callers and contact form requests in Arizona.")
    inner = f"""<p class="doc">Document: Privacy policy for {SITE_HOST}, operated by {OWNER} as {BRAND}. Effective {LAST_REVIEWED}.</p>
<h2>Information collected</h2>
<ul>
<li><strong>Calls:</strong> the phone number you call from, the time and length of the call, and what you say about your home and the problem. Calls may be recorded for quality and training.</li>
<li><strong>Contact form:</strong> your name, phone number, ZIP code, the service you choose, anything you write in the message box, and the time of the request.</li>
<li><strong>Website use:</strong> basic technical data such as browser type, pages viewed and approximate region, collected in aggregate to understand how the site is used. The site does not use advertising cookies.</li>
</ul>
<p>The site does not ask you to create an account and does not ask for payment information.</p>
<h2>How information is used</h2>
<ul>
<li>To connect your call or request with an independent local service provider who can help.</li>
<li>To contact you about your request by phone or text, if you agreed to that on the form.</li>
<li>To check call quality, for training and to resolve complaints.</li>
<li>To keep the website working, secure and useful, including blocking spam submissions.</li>
</ul>
<h2>Sharing</h2>
<p>Call and request details are shared with the independent provider or referral partner your request is connected to. They are also shared with the vendors that process calls and deliver form requests by email for {BRAND}. Information may also be disclosed if the law requires it. {BRAND} does not sell personal information for money, though referrals may be compensated as described in the <a href="/disclaimer/">disclaimer</a>.</p>
<h2>Calls, texts and consent</h2>
<p>Under Arizona law (A.R.S. § 13-3005), a call may be recorded with the consent of one party, and callers are told when a call may be recorded. If you agree on the contact form to be called or texted about your request, you can stop texts by replying STOP and ask not to be called by saying so on any call. Arizona's telephone solicitation rules (A.R.S. § 44-1271 and following) and federal rules also apply.</p>
<h2>Your choices</h2>
<p>Arizona does not have a general consumer privacy law like California's. Even so, you may ask {BRAND} what personal information it holds about you, ask for it to be corrected or deleted, and ask that it not be shared for further referrals. Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or use the <a href="/contact/">contact form</a> to make a request. You will not be treated differently for making one.</p>
<h2>Security and breach notice</h2>
<p>Reasonable safeguards are used to protect information. If a security breach involving personal information occurs, affected Arizona residents will be notified as required by A.R.S. §§ 18-551 and 18-552, within 45 days of determining that a breach occurred. If more than 1,000 people must be notified, the Arizona Attorney General and the three largest consumer reporting agencies are notified too.</p>
<h2>Retention</h2>
<p>Call records, recordings and form requests are kept only as long as needed for the purposes above or as the law requires, then deleted.</p>
<h2>Children</h2>
<p>This site is meant for adults and does not knowingly collect information from children under 16.</p>
<h2>Changes</h2>
<p>This policy may be updated. The effective date above shows the latest version.</p>
<h2>Contact</h2>
<p>Questions about privacy: call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or use the <a href="/contact/">contact form</a>.</p>"""
    return simple(url, title, desc, "Privacy Policy", inner, [("Privacy policy", url)])


# ---------------- Terms ----------------
def terms():
    url = "/terms/"
    title = "Terms of Use | Scottsdale Heater Pros"
    desc = ("Terms of use for the Scottsdale Heater Pros website and referral service, including limits of "
            "liability and governing Arizona law.")
    inner = f"""<p class="doc">Document: Terms of use for {SITE_HOST} and the {BRAND} referral service, operated by {OWNER}. Effective {LAST_REVIEWED}.</p>
<h2>Acceptance</h2>
<p>By using this website, sending a request or calling the number on it, you agree to these terms. If you do not agree, please do not use the site or the service.</p>
<h2>The service</h2>
<p>{BRAND} is a free-to-use referral service that may connect callers and form users with independent, participating local service providers. {BRAND} is not a party to any agreement between you and a provider and does not perform, supervise or guarantee any work.</p>
<h2>Your choices</h2>
<p>You are free to accept or decline any provider, estimate or recommendation. Check the provider's Arizona Registrar of Contractors license (roc.az.gov), insurance and written estimate before agreeing to work.</p>
<h2>Information you send</h2>
<p>You agree to give accurate information in calls and requests, and to use only a phone number you are allowed to use. Do not send requests for someone else without their permission.</p>
<h2>Website content</h2>
<p>Content is general information and may not fit your situation. It is not professional, legal, insurance or safety advice. Content may change without notice.</p>
<h2>Acceptable use</h2>
<p>Do not misuse the site: no attempts to disrupt it, scrape it at scale, send automated or false requests, or use it for unlawful purposes. Do not place calls that are fraudulent or harassing.</p>
<h2>Intellectual property</h2>
<p>Site text, graphics and design belong to {BRAND} unless noted. You may share links and short quotes with attribution.</p>
<h2>Disclaimer of warranties</h2>
<p>The site and the referral service are provided "as is" without warranties of any kind, to the extent the law allows.</p>
<h2>Limitation of liability</h2>
<p>To the fullest extent allowed by Arizona law, {BRAND} and {OWNER} are not liable for the acts, omissions, pricing or work of any provider, or for indirect or consequential damages arising from use of the site or the service.</p>
<h2>Governing law</h2>
<p>These terms are governed by the laws of the State of Arizona. Disputes will be handled in the courts of Maricopa County, Arizona, unless the law requires otherwise.</p>
<h2>Changes</h2>
<p>These terms may be updated. The effective date shows the latest version.</p>
<h2>Contact</h2>
<p>Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or use the <a href="/contact/">contact form</a>.</p>"""
    return simple(url, title, desc, "Terms of Use", inner, [("Terms", url)])


# ---------------- Accessibility ----------------
def accessibility():
    url = "/accessibility/"
    title = "Accessibility Statement | Scottsdale Heater Pros"
    desc = ("Scottsdale Heater Pros aims to meet WCAG 2.1 AA. Read what has been done to make the site "
            "accessible and how to report a barrier.")
    inner = f"""<p class="doc">Document: Accessibility statement for {SITE_HOST}, maintained by {OWNER}. Last updated {LAST_REVIEWED}.</p>
<h2>Commitment</h2>
<p>{BRAND} wants everyone, including people who use screen readers, keyboards, magnification or voice control, to be able to use this website. The target is the Web Content Accessibility Guidelines (WCAG) 2.1, Level AA.</p>
<h2>What has been done</h2>
<ul>
<li>Text and buttons meet a color contrast ratio of at least 4.5:1.</li>
<li>Pages use headings in order, landmarks and a skip-to-content link.</li>
<li>Every illustration has a text alternative or is marked as decorative.</li>
<li>All features, including the contact form, work with a keyboard and show a visible focus outline.</li>
<li>Every form field has a visible label, and form messages are announced to screen readers.</li>
<li>Pages reflow on small screens without horizontal scrolling.</li>
<li>Phone numbers are tap-to-call links.</li>
</ul>
<h2>Known limits</h2>
<p>Linked third-party websites, such as government and utility sources, are outside {BRAND}'s control and may not meet the same standard.</p>
<h2>Report a barrier</h2>
<p>If something on the site is hard to use, call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or use the <a href="/contact/">contact form</a> and describe the page and the problem. Reported barriers are reviewed and fixed where possible, and the information you need can be given by phone in the meantime.</p>"""
    return simple(url, title, desc, "Accessibility Statement", inner, [("Accessibility", url)])


def not_found():
    url = "/404.html"
    title = "Page Not Found | Scottsdale Heater Pros"
    desc = "The page you were looking for could not be found. Find water heater services and areas served in Scottsdale, AZ."
    inner = f"""<p class="lead">That page could not be found. It may have moved.</p>
<ul><li><a href="/">Water heater repair in Scottsdale, AZ (home)</a></li><li><a href="/services/">All water heater services</a></li>
<li><a href="/locations/">Areas served</a></li><li><a href="/contact/">Contact</a></li></ul>
<p>Or call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>.</p>"""
    return simple(url, title, desc, "Page not found", inner, None, robots="noindex,follow")


ALL = [services_hub, about, contact, thank_you, disclaimer, editorial, privacy, terms, accessibility, not_found]
