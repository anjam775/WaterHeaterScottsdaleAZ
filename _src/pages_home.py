from common import *  # noqa: F401,F403

URL = "/"
TITLE = "Water Heater Repair Scottsdale, AZ | Scottsdale Heater Pros"
DESC = ("Water heater repair in Scottsdale, AZ for tank, tankless, gas and electric heaters. "
        f"Call {PHONE_DISPLAY} to reach a local water heater provider.")

HERO_ART = """<svg class="hero-art" viewBox="0 0 420 340" width="420" height="340" role="img" aria-labelledby="ha-t">
<title id="ha-t">Cut-away of a tank water heater showing the burner, the dip tube, the anode rod and sediment from hard water</title>
<rect x="0" y="300" width="420" height="40" fill="#e6ebf1"/>
<rect x="120" y="40" width="180" height="250" rx="40" fill="#ffffff" stroke="#12355b" stroke-width="5"/>
<rect x="134" y="62" width="152" height="196" rx="28" fill="#dcebf7"/>
<path d="M134 214 h152 v16 a28 28 0 0 1 -28 28 h-96 a28 28 0 0 1 -28 -28z" fill="#c9b79c"/>
<circle cx="160" cy="236" r="4" fill="#a8916f"/><circle cx="196" cy="242" r="5" fill="#a8916f"/><circle cx="238" cy="238" r="4" fill="#a8916f"/><circle cx="262" cy="244" r="3" fill="#a8916f"/>
<path d="M176 24 v150" stroke="#4a5563" stroke-width="6" stroke-linecap="round"/>
<path d="M244 24 v110" stroke="#9aa5b1" stroke-width="10" stroke-linecap="round"/>
<path d="M150 24 h52 M222 24 h48" stroke="#12355b" stroke-width="8" stroke-linecap="round"/>
<path d="M210 268 c-10 10 -14 16 -14 22 a14 14 0 0 0 28 0 c0 -6 -4 -12 -14 -22z" fill="#c2410c"/>
<rect x="290" y="120" width="34" height="20" rx="4" fill="#12355b"/>
<path d="M324 130 h40 v120" stroke="#12355b" stroke-width="6" fill="none" stroke-linecap="round"/>
<text x="56" y="110" font-size="13" font-family="system-ui,sans-serif" fill="#18212b">Dip tube</text>
<path d="M112 106 h60" stroke="#4a5563" stroke-width="1.5"/>
<text x="318" y="70" font-size="13" font-family="system-ui,sans-serif" fill="#18212b">Anode rod</text>
<path d="M316 66 h-66" stroke="#4a5563" stroke-width="1.5"/>
<text x="20" y="232" font-size="13" font-family="system-ui,sans-serif" fill="#18212b">Hard-water</text><text x="20" y="248" font-size="13" font-family="system-ui,sans-serif" fill="#18212b">sediment</text>
<path d="M90 236 h60" stroke="#4a5563" stroke-width="1.5"/>
<text x="330" y="114" font-size="13" font-family="system-ui,sans-serif" fill="#18212b">T&amp;P valve</text>
</svg>"""

FAQS = [
    ("Should I repair or replace my water heater?",
     "Repair usually makes sense when the tank itself is sound and one part has failed, such as a heating element, "
     "a thermocouple or a relief valve. Replacement is the better choice when the tank is leaking from the body, when "
     "it is past the 10 to 12 year range, or when repairs keep coming back. A provider can check the age from the "
     'serial number on the label. See <a href="/services/water-heater-replacement/">water heater replacement in Scottsdale</a>.'),
    ("How long does a water heater last in Scottsdale?",
     "The City of Scottsdale's water heater handout puts the average tank life at about 12 years, and says regular "
     "maintenance can stretch that further. Hard water shortens it when sediment is never flushed and the anode rod "
     "is never replaced."),
    ("Why does my water heater make popping or rumbling noises?",
     "Popping, rumbling and crackling usually come from a layer of mineral sediment on the bottom of the tank. Water "
     "trapped under the sediment boils in small bursts as the burner or lower element heats it. In Scottsdale, where "
     'water is very hard, this is one of the most common complaints. A <a href="/services/water-heater-flush-descaling/">'
     "flush</a> often helps if the tank is not too far gone."),
    ("Do I need a permit to replace a water heater in Scottsdale?",
     "Yes. The City of Scottsdale lists water heater replacement, gas or electric, under its minimum plumbing permit. "
     "The homeowner or a licensed contractor can pull it, and the inspection card should stay near the heater. The "
     "city says work done without a required permit is fined at double the permit fee."),
    ("Is a tankless water heater worth it with hard water?",
     "Tankless heaters save space and do not run out of hot water, but hard water builds scale in the heat "
     "exchanger. In Scottsdale, plan on regular descaling and often a scale-control filter or softener. See "
     '<a href="/services/tankless-water-heater-installation/">tankless water heater installation</a>.'),
    ("What temperature should my water heater be set to?",
     "The City of Scottsdale suggests setting the water heater to 120 to 125 degrees Fahrenheit, and its handout "
     "says bath and shower water should stay at or below 125 degrees to prevent scalding. Follow the manufacturer's "
     "instructions for your model."),
    ("How do I check a plumber's license in Arizona?",
     "Arizona plumbing contractors are licensed by the Arizona Registrar of Contractors (ROC). Residential plumbing "
     "falls under the R-37 and R-37R classes, and CR-37 covers both commercial and residential work. Ask for the ROC "
     "number and look it up on the ROC website before work begins."),
    ("Which areas around Scottsdale are covered?",
     "Calls are connected with providers serving Scottsdale zip codes 85250 through 85262 and 85266, including "
     "Old Town, McCormick Ranch, Gainey Ranch, Kierland, Grayhawk, DC Ranch and North Scottsdale. Paradise Valley, "
     'Fountain Hills, Arcadia, Tempe and Cave Creek are covered too. See <a href="/locations/">all areas served</a>.'),
]

SOURCES = [
    ("City of Scottsdale – Hard Water Fact Sheet (hardness by area)",
     "https://ww2.scottsdaleaz.gov/Assets/ScottsdaleAZ/Water/Water+Quality/hard-water-fact-sheet.pdf"),
    ("City of Scottsdale – Water Heater Replacement Handout",
     "https://ww2.scottsdaleaz.gov/Assets/ScottsdaleAZ/Building/WaterHeaterhandout.pdf"),
    ("City of Scottsdale – Home Improvement Permits (minimum plumbing permit)",
     "https://scottsdaleaz.gov/planning-development/home-improvement"),
    ("Arizona Administrative Code R4-9-103 – Residential Contractor License Classifications",
     "https://www.law.cornell.edu/regulations/arizona/Ariz-Admin-Code-SS-R4-9-103"),
    ("Arizona Registrar of Contractors", "https://roc.az.gov/"),
    ("SRP – Heat Pump Water Heater Rebate", "https://srpnet.com/energy-savings-rebates/home/rebates/heat-pump-water-heater"),
    ("U.S. Census Bureau – QuickFacts, Scottsdale city, Arizona",
     "https://www.census.gov/quickfacts/fact/table/scottsdalecityarizona/PST045224"),
]


def body():
    svc_cards = "".join(
        f'<a class="card" href="/services/{s}/"><h3>{esc(n)}</h3><p>{esc(d)}</p><span class="more">{esc(n)} in Scottsdale</span></a>'
        for s, n, d in SERVICES)
    loc_cards = "".join(
        f'<li><a href="/locations/{s}/">Water heater repair in {esc(n)}</a> <span class="zip">{esc(z)}</span></li>'
        for s, n, z in LOCATIONS)
    sources = "".join(f'<li><a href="{u}" rel="noopener">{esc(t)}</a></li>' for t, u in SOURCES)

    return f"""
<section class="hero"><div class="wrap grid">
<div>
<h1>Water Heater Repair in Scottsdale, AZ</h1>
<p class="lead">No hot water, a leaking tank or a tankless unit flashing an error code? One call connects you with an independent local water heater provider serving Scottsdale and the Northeast Valley.</p>
<p>{tel_link()} <a class="btn alt" href="/contact/">Send a request</a></p>
<ul class="chips"><li>Scottsdale &amp; Northeast Valley</li><li>Tank, tankless, gas &amp; electric</li><li>Repair, replacement &amp; maintenance</li><li>Independent local providers</li></ul>
</div>
<div>{HERO_ART}</div>
</div></section>

<div class="wrap content">
<p class="answer"><strong>Water heater repair in Scottsdale, AZ</strong> covers tank and tankless heaters, gas and electric models, leaks, noisy tanks and heaters that stop making hot water. {BRAND} is a referral service. Your call or request is connected with an independent local provider, who diagnoses the heater and explains whether a repair or a replacement makes more sense.</p>

<h2>Water heater services in Scottsdale</h2>
<p>Each service covers one kind of problem or project. Pick the one that matches, or call and describe it.</p>
<div class="cards">{svc_cards}</div>

<h2>One call for water heater repair in Scottsdale, AZ</h2>
<p>{BRAND} does not send its own crews. It is a referral service that connects Scottsdale homeowners with independent water heater and plumbing providers who work in the area. Here is how a request usually works:</p>
<ol class="steps">
<li><strong>You call or send a request.</strong> Describe what you see: no hot water, a leak, a pilot that keeps going out or a tankless error code.</li>
<li><strong>Your request is connected to a local provider.</strong> The provider serving your part of Scottsdale or the Northeast Valley takes it from there.</li>
<li><strong>The provider diagnoses the heater.</strong> That means checking the label and age, the gas or electric supply, the relief valve and the sediment.</li>
<li><strong>You get the findings and options in writing.</strong> Ask for a written estimate that compares repair with replacement before any work starts.</li>
</ol>
{cta_box("No hot water this morning?", "Call to reach a local water heater provider for your Scottsdale home.")}

<h2>Common water heater problems and what they usually mean</h2>
<p>Most calls start with a symptom. This table links each one to its likely causes and the page that explains it.</p>
<div class="tablewrap"><table>
<thead><tr><th scope="col">What you notice</th><th scope="col">Likely causes</th><th scope="col">Where to start</th></tr></thead>
<tbody>
<tr><td>No hot water at all</td><td>Pilot or igniter out, failed thermocouple or flame sensor, tripped breaker, burned-out element</td><td><a href="/services/gas-water-heater-repair/">Gas repair</a> or <a href="/services/electric-water-heater-repair/">electric repair</a></td></tr>
<tr><td>Hot water runs out fast</td><td>Sediment filling the tank, failed lower element, broken dip tube, undersized heater</td><td><a href="/services/water-heater-flush-descaling/">Flush and descaling</a></td></tr>
<tr><td>Popping or rumbling</td><td>Hard-water sediment on the tank bottom</td><td><a href="/services/water-heater-flush-descaling/">Flush and descaling</a></td></tr>
<tr><td>Water around the base</td><td>Corroded tank, loose fittings, drain valve leak, relief valve discharge</td><td><a href="/services/water-heater-leak-repair/">Leak repair</a></td></tr>
<tr><td>Relief valve dripping</td><td>High water pressure or thermal expansion, or a worn valve</td><td><a href="/services/expansion-tank-relief-valve/">Expansion tank and relief valve</a></td></tr>
<tr><td>Rotten-egg smell from hot water</td><td>Bacteria reacting with a magnesium anode rod</td><td><a href="/services/water-heater-flush-descaling/">Anode rod service</a></td></tr>
<tr><td>Rusty or cloudy hot water</td><td>Anode rod used up and the tank starting to corrode, or sediment stirred up</td><td><a href="/services/water-heater-replacement/">Replacement check</a></td></tr>
<tr><td>Tankless error code or cold-water bursts</td><td>Scale on the heat exchanger, dirty inlet filter, flow sensor or ignition fault</td><td><a href="/services/tankless-water-heater-repair/">Tankless repair</a></td></tr>
<tr><td>Long wait for hot water at far taps</td><td>Long pipe runs in a large home</td><td><a href="/services/hot-water-recirculation-pump/">Recirculation pump</a></td></tr>
</tbody></table></div>

<h2>Why Scottsdale is hard on water heaters</h2>
<p>Scottsdale has about 241,000 residents (2020 Census), with homes ranging from 1950s ranches near Old Town to large custom homes in the north. Three local conditions shape most water heater problems.</p>
<h3>Some of the hardest water in the Valley</h3>
<p>The City of Scottsdale publishes water hardness by area. Water south of Indian School Road measures about 22 to 25 grains per gallon (370 to 430 mg/L). Between Indian School Road and Chaparral Road it is about 20 to 22 grains per gallon, and north of Chaparral Road about 16 to 18. All of those levels are well into the "very hard" range. Calcium and magnesium settle out of heated water as sediment in tanks and as scale inside tankless heat exchangers.</p>
<div class="tablewrap"><table>
<thead><tr><th scope="col">Area (City of Scottsdale boundary)</th><th scope="col">Hardness (grains per gallon)</th><th scope="col">Hardness (mg/L)</th></tr></thead>
<tbody>
<tr><td>South of Indian School Road</td><td>22–25</td><td>370–430</td></tr>
<tr><td>Indian School Road to Chaparral Road</td><td>20–22</td><td>340–370</td></tr>
<tr><td>North of Chaparral Road</td><td>16–18</td><td>275–300</td></tr>
</tbody></table></div>
<p>The city's water heater handout recommends draining at least 5 gallons from the drain valve every six months in high-mineral areas, and replacing the anode rod every 3 to 4 years, sooner if the water is softened. See <a href="/services/water-heater-flush-descaling/">water heater flush and tankless descaling</a>.</p>
<h3>Garage installs and desert heat</h3>
<p>Many Scottsdale heaters sit in garages that get very hot in summer. Gas units in garages need the pilot, burner and controls at least 18 inches above the floor, according to the city's handout. Heat pump water heaters can work well in a warm garage, which is why they are worth a look when a tank is replaced. See <a href="/services/heat-pump-water-heater/">heat pump water heater installation</a>.</p>
<h3>Large homes and long pipe runs</h3>
<p>Homes in DC Ranch, Grayhawk, Troon and Paradise Valley often have long distances between the heater and the far bathrooms, sometimes with two heaters. That means a long wait for hot water and a lot of water down the drain. A <a href="/services/hot-water-recirculation-pump/">hot water recirculation pump</a> is the usual fix.</p>
{cta_box("Tank making popping noises?", "Call to be connected with a provider who can flush and check your Scottsdale water heater.")}

<h2>Warning signs your water heater needs attention</h2>
<ul class="checks">
<li>No hot water, or hot water that runs out much faster than it used to</li>
<li>Popping, rumbling or crackling sounds when the heater runs</li>
<li>Water pooling around the base or dripping from the relief valve line</li>
<li>A rotten-egg smell from the hot water only</li>
<li>A gas pilot that will not stay lit, or a breaker that keeps tripping on an electric heater</li>
<li>A tankless heater that shows an error code or sends bursts of cold water</li>
<li>Rusty hot water, rusty fittings, or a heater 10 or more years old</li>
</ul>
<p>If you smell gas, leave the house and call Southwest Gas or 911 from outside. If water is spreading, close the cold-water shutoff valve above the heater and turn off the gas or the breaker before you call.</p>


<h2>What affects the cost of water heater repair and replacement</h2>
<p>A fair price depends on what the provider finds. Repairs that swap one part usually cost far less than a new heater, and a tank leaking from its body cannot be patched. See <a href="/services/water-heater-replacement/">replacement and installation</a> to compare tank, tankless and heat pump options. These factors usually move the cost:</p>
<ul>
<li><strong>Type of heater:</strong> tank, tankless or heat pump, and gas, propane or electric.</li>
<li><strong>Size and capacity:</strong> tank gallons, or the flow rate (GPM) a tankless unit must deliver.</li>
<li><strong>Location:</strong> a garage install is simpler than an attic, a closet or a tight utility room.</li>
<li><strong>Code updates:</strong> venting, the relief valve discharge line, an expansion tank, gas connectors and seismic or drip-pan items if required.</li>
<li><strong>Gas line or electrical work:</strong> converting to tankless often needs a larger gas line or new venting.</li>
<li><strong>Permit and haul-away:</strong> Scottsdale requires a permit for replacement, and the old tank must be removed.</li>
</ul>
<p>Ask for a written estimate that lists the heater model, the parts, the code items, the permit and what the warranty covers.</p>

<h2>Licensing, permits and rebates in Arizona</h2>
<p>Plumbing contractors in Arizona are licensed by the Arizona Registrar of Contractors (ROC). Residential plumbing work falls under the R-37 and R-37R classes, and the dual CR-37 class covers both residential and commercial work. Ask for the ROC license number and check it on the ROC website. The lookup is free.</p>
<p>The City of Scottsdale requires a permit for water heater replacement, gas or electric, and the inspection card should stay near the new heater. SRP electric customers who install an ENERGY STAR heat pump water heater can apply for SRP's rebate within six months of installation. Check SRP's site for the current amount and rules.</p>

<h2>Areas served around Scottsdale</h2>
<p>Calls are connected with providers across Scottsdale and the cities and neighborhoods around it.</p>
<ul class="areas">{loc_cards}</ul>

{faq_html(FAQS, "Water heater repair questions")}

<section class="sources"><h2>Sources</h2><ul>{sources}</ul>
<p class="reviewed">Last reviewed {LAST_REVIEWED}. This page is general information, not professional plumbing, gas, legal or insurance advice. Read the <a href="/editorial-policy/">editorial policy</a>.</p></section>
</div>
"""


def schema():
    about = [{"@id": BIZ_ID}, thing("Water heating", "https://en.wikipedia.org/wiki/Water_heating")]
    mentions = [thing("Scottsdale, Arizona", "https://en.wikipedia.org/wiki/Scottsdale,_Arizona"),
                thing("Maricopa County, Arizona", "https://en.wikipedia.org/wiki/Maricopa_County,_Arizona"),
                thing("Hard water", "https://en.wikipedia.org/wiki/Hard_water"),
                thing("Tankless water heating", "https://en.wikipedia.org/wiki/Tankless_water_heating")]
    return [org_node(), website_node(), business_node(),
            webpage_node(URL, TITLE, DESC, about=about, mentions=mentions, citation=[u for _, u in SOURCES]),
            faq_node(URL, FAQS)]
