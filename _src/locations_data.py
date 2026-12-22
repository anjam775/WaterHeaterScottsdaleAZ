"""Build 3: nine location pages. Each written from scratch (criteria Part 5)."""
from common import PHONE_DISPLAY  # noqa: F401
from services_a import SRC_HARD, SRC_HANDOUT, SRC_PERMIT, SRC_ROC, SRC_SRP  # noqa: F401

MARI = {"@type": "AdministrativeArea", "name": "Maricopa County, Arizona",
        "sameAs": "https://en.wikipedia.org/wiki/Maricopa_County,_Arizona"}
SCOTTSDALE = {"@type": "City", "name": "Scottsdale", "sameAs": "https://en.wikipedia.org/wiki/Scottsdale,_Arizona",
              "containedInPlace": MARI}
W_SCOTTSDALE = ("Scottsdale, Arizona", "https://en.wikipedia.org/wiki/Scottsdale,_Arizona")
W_MARI = ("Maricopa County, Arizona", "https://en.wikipedia.org/wiki/Maricopa_County,_Arizona")
W_HARD = ("Hard water", "https://en.wikipedia.org/wiki/Hard_water")

SRC_EPCOR_WQ = ("EPCOR – Arizona Water Quality Reports", "https://www.epcor.com/us/en/az/safety/water-quality/water-quality-reports.html")
SRC_EPCOR_CHAP = ("EPCOR – Chaparral City Water Quality Report (Fountain Hills)",
                  "https://epcor.com/content/dam/epcor/documents/water-quality-reports/2022_chaparral_water-quality-reports.pdf")
SRC_FH = ("Town of Fountain Hills – EPCOR Water Information", "https://www.fountainhillsaz.gov/760/8852/www.epcor.com")
SRC_PHX_PERMIT = ("City of Phoenix – Residential Permits", "https://phoenix.gov:443/pdd/development/permits/residential")
SRC_PHX_HARD = ("City of Phoenix – Central Arizona Salinity Study (hard water)", "https://phoenix.gov/waterservices/projects/central-az-salinity-study")
SRC_TEMPE_WQ = ("City of Tempe – Water Quality Data", "https://tempe.gov/home/showpublisheddocument/3002/635323967996830000")
SRC_TEMPE_FAQ = ("City of Tempe – Water FAQ", "https://tempe.gov/government/public-works/water/water-quality/faq-water")
SRC_CC_WATER = ("Town of Cave Creek – Water System Facts", "https://cavecreekaz.gov/362/Water-System-Facts")
SRC_CC_WQR = ("Town of Cave Creek – 2021 Water Quality Report",
              "https://cavecreekaz.gov/DocumentCenter/View/4678/2021-Annual-Water-Quality-Report-Cave-Creek-Water-System-PDF")
SRC_CC_RES = ("Town of Cave Creek – Residential Services", "https://www.cavecreekaz.gov/237")
SRC_PV_EPCOR = ("EPCOR – Paradise Valley Water District Tariff",
                "https://www.epcor.com/content/dam/epcor/documents/rates/arizona-water-and-wastewater-rates/paradise-valley_water-tariff.pdf")
SRC_SCOTTS_WATER = ("City of Scottsdale – Drinking Water", "https://scottsdaleaz.gov/water/water-quality/drinking-water")


def city(name, wiki=None):
    n = {"@type": "City", "name": name, "containedInPlace": MARI}
    if wiki:
        n["sameAs"] = wiki
    return n


def place(name):
    return {"@type": "Place", "name": name, "containedInPlace": SCOTTSDALE}


PAGES = []

# ---------------------------------------------------------------- Old Town & South Scottsdale
PAGES.append(dict(
    slug="old-town-south-scottsdale", short="Old Town & South Scottsdale",
    title="Water Heater Repair Old Town & South Scottsdale, AZ",
    desc=(f"Water heater repair in Old Town & South Scottsdale (85250, 85251, 85257): the hardest water in the city and older homes. Call {PHONE_DISPLAY}."),
    h1="Water Heater Repair in Old Town & South Scottsdale, AZ",
    card="Hardest water in the city and older ranch homes south of Indian School Road.",
    lead=("From the blocks around Old Town and the Civic Center to the ranch homes near McDowell Road and Papago Park, "
          "zip codes 85250, 85251 and 85257, Scottsdale Heater Pros connects homeowners with independent local water heater providers."),
    chips=["Zips 85250, 85251, 85257", "Older ranch homes & condos", "Tank & tankless", "Independent local providers"],
    quick=("Water heaters in Old Town and South Scottsdale face the city's hardest water, which the City of Scottsdale lists "
           "at 22 to 25 grains per gallon south of Indian School Road. Sediment, popping tanks, short heater life and scaled "
           "tankless units are the most common calls, along with older heaters in carports and closets."),
    why_h="Why water heaters in Old Town and South Scottsdale wear out faster",
    why_intro="<p>South Scottsdale is the oldest part of the city, and its water and housing both work against water heaters.</p>",
    why=[
        ("The hardest water in Scottsdale",
         "The City of Scottsdale's hard water fact sheet puts water south of Indian School Road at 22 to 25 grains per gallon, "
         "or 370 to 430 mg/L. Between Indian School and Chaparral Road, much of 85250, it is 20 to 22 grains. That mineral load settles "
         "fast in a heated tank, so heaters here build sediment sooner than anywhere else in the city."),
        ("Mid-century homes and tight spaces",
         "Much of South Scottsdale was built from the 1950s through the 1970s, when the city grew around Motorola's plants and the "
         "neighborhoods near Scottsdale Road, Thomas Road and McDowell Road filled in. Many of these homes have heaters in carports, "
         "laundry closets or small garages, with older venting and relief valve lines that may not meet today's rules."),
        ("Condos, townhomes and Old Town living",
         "Around Old Town, Scottsdale Stadium and the Indian Bend Wash greenbelt there are many condos and townhomes, including "
         "1960s and 1970s communities such as Villa Monterey. These units often have small electric heaters in interior closets, where a "
         "leak can reach a neighbor's unit."),
    ],
    problems=[
        ("Popping and rumbling tanks", "Gas tanks that have never been flushed", '<a href="/services/water-heater-flush-descaling/">Flush and anode check</a>'),
        ("Short heater life", "Homes on 22–25 grain water south of Indian School", '<a href="/services/water-heater-replacement/">Replacement with scale protection</a>'),
        ("Tankless scale codes", "Converted homes and remodels near Old Town", '<a href="/services/tankless-water-heater-repair/">Tankless repair and descaling</a>'),
        ("Leaks in closets", "Condos and townhomes with interior heaters", '<a href="/services/water-heater-leak-repair/">Leak repair, drain pan, sensor</a>'),
        ("Old venting and draft problems", "Carport and garage gas heaters in 1950s–60s homes", '<a href="/services/gas-water-heater-repair/">Gas repair and vent check</a>'),
        ("Burned-out elements", "Electric heaters in small units", '<a href="/services/electric-water-heater-repair/">Electric repair</a>'),
    ],
    tips_h="Tips for South Scottsdale homeowners",
    tips=[
        "Drain 5 gallons from the tank every six months, as the city's handout suggests for high-mineral areas; south of Indian School, it matters most.",
        "Check the anode rod every 3 to 4 years, and sooner if you have a softener.",
        "If you own a condo, know where your heater's shutoff valve is and add a drain pan or leak sensor.",
        "Before replacing an older carport or closet heater, ask whether the relief valve line and venting need updating to pass inspection.",
        "Consider a softener or scale filter before installing a tankless unit in 85251 or 85257.",
    ],
    topic_h="Permits and inspections for older homes",
    topic=("<p>The City of Scottsdale requires a permit for every water heater replacement. In older South Scottsdale homes, the inspection "
           "often catches items the old heater never had. That includes a relief valve discharge line at least 3/4 inch that ends outside 6 to 24 inches "
           "above grade, and ignition sources at least 18 inches above a garage floor. It also includes a shutoff on the cold inlet, unions within 12 inches, "
           "and proper venting and combustion air. Plan for these in the estimate. See <a href=\"/services/water-heater-replacement/\">water heater replacement in Scottsdale</a>.</p>"),
    cta=("Water heater trouble in South Scottsdale?", "Call to reach a local provider serving 85250, 85251 and 85257."),
    faqs=[
        ("Do you cover all of Old Town and South Scottsdale?",
         "Calls are connected with providers serving zip codes 85250, 85251 and 85257. That includes Old Town, the Civic Center area, Villa Monterey, the neighborhoods along the Indian Bend Wash, and the area south to McDowell Road and Papago Park."),
        ("How hard is the water in South Scottsdale?",
         "The City of Scottsdale lists 22 to 25 grains per gallon south of Indian School Road and 20 to 22 grains from Indian School to Chaparral Road. Both are very hard."),
        ("How often should I flush my water heater in 85251?",
         "The city's handout recommends draining at least 5 gallons every six months in high-mineral areas. Many owners in South Scottsdale also do a full flush once a year."),
        ("Is tankless a good idea in South Scottsdale?",
         "It can be, but plan for descaling at least once a year, and consider a softener or scale-control filter, because the water here is the hardest in the city."),
    ],
    nearby=["mccormick-ranch-gainey-ranch-scottsdale-ranch", "tempe", "arcadia-phoenix"],
    sources=[SRC_HARD, SRC_HANDOUT, SRC_PERMIT, SRC_SCOTTS_WATER, SRC_ROC],
    place=[place("Old Town Scottsdale"), place("South Scottsdale"), SCOTTSDALE],
    mentions=[W_SCOTTSDALE, W_MARI, W_HARD],
))

# ---------------------------------------------------------------- McCormick / Gainey / Scottsdale Ranch
PAGES.append(dict(
    slug="mccormick-ranch-gainey-ranch-scottsdale-ranch", short="McCormick, Gainey & Scottsdale Ranch",
    title="Water Heater Repair McCormick Ranch & Gainey Ranch AZ",
    desc=(f"Water heater repair in McCormick, Gainey & Scottsdale Ranch (85258, 85259): aging heaters, closets and HOA rules. Call {PHONE_DISPLAY}."),
    h1="Water Heater Repair in McCormick Ranch, Gainey Ranch & Scottsdale Ranch, AZ",
    card="1970s–80s master-planned communities along the Indian Bend Wash and around the lakes.",
    lead=("Along the lakes and greenbelts of McCormick Ranch, the gated streets of Gainey Ranch and the neighborhoods off Mountain View Road "
          "in Scottsdale Ranch, zip codes 85258, 85250 and 85259, Scottsdale Heater Pros connects homeowners with independent local providers."),
    chips=["Zips 85258, 85250, 85259", "Master-planned homes", "Garage & closet heaters", "Independent local providers"],
    quick=("Water heater repair in McCormick Ranch, Gainey Ranch and Scottsdale Ranch usually involves second- or third-generation "
           "heaters in homes built in the 1970s and 1980s. Most of these communities sit north of Chaparral Road, where the City of "
           "Scottsdale lists hardness at 16 to 18 grains per gallon. Typical calls are aging tanks, tankless conversions and relief valve drips."),
    why_h="What shapes water heater problems in the Ranch communities",
    why_intro="<p>These are some of Scottsdale's first large master-planned communities, and their age now drives most water heater work.</p>",
    why=[
        ("Homes built in the 1970s and 1980s",
         "McCormick Ranch was developed beginning in the early 1970s around man-made lakes, the Indian Bend Wash and what is now McCormick-Stillman "
         "Railroad Park. Gainey Ranch and Scottsdale Ranch followed in the 1980s. Most homes are well past their first water heater and some are "
         "on their third, so many installations carry older piping and venting choices."),
        ("Closets, garages and townhomes",
         "Single-family homes usually have the heater in the garage, but patio homes and townhomes in all three communities often put it in an "
         "interior closet. Closet heaters need good combustion air for gas units, and a drain pan helps protect floors."),
        ("Water that is hard, though not the hardest",
         "Most of McCormick Ranch, Gainey Ranch and Scottsdale Ranch lies north of Chaparral Road, where the City of Scottsdale lists 16 to 18 "
         "grains per gallon. Homes near the southern edge of 85250 fall in the 20 to 22 grain band. Either way, sediment and scale still build up."),
    ],
    problems=[
        ("Aging tanks near the end of life", "Original-era replacements now 10–15 years old", '<a href="/services/water-heater-replacement/">Replacement</a>'),
        ("Relief valve drips", "Homes with pressure regulators and no expansion tank", '<a href="/services/expansion-tank-relief-valve/">Expansion tank and relief valve</a>'),
        ("Tankless conversions needing service", "Remodeled homes that switched to tankless", '<a href="/services/tankless-water-heater-repair/">Tankless repair</a>'),
        ("Closet heater leaks", "Patio homes and townhomes", '<a href="/services/water-heater-leak-repair/">Leak repair and drain pans</a>'),
        ("Combustion air problems", "Gas heaters in interior closets", '<a href="/services/gas-water-heater-repair/">Gas repair</a>'),
        ("Long waits for hot water", "Larger single-story homes", '<a href="/services/hot-water-recirculation-pump/">Recirculation pump</a>'),
    ],
    tips_h="Tips for Ranch community homeowners",
    tips=[
        "Check with your HOA before adding exterior equipment such as a wall-mounted tankless unit or a vent through a front wall.",
        "Look at the label: if your heater is more than 10 years old, plan the replacement instead of waiting for a leak.",
        "If the relief valve drips after the heater runs, ask about an expansion tank before replacing the valve.",
        "Keep the area around a closet heater clear; the City of Scottsdale's handout warns against storing items near it.",
        "Large garages here suit heat pump water heaters, and SRP offers a rebate for eligible customers.",
    ],
    topic_h="HOAs, permits and heat pump upgrades",
    topic=("<p>McCormick Ranch, Gainey Ranch and Scottsdale Ranch each have community associations with architectural rules, so exterior vents "
           "and wall-mounted units may need approval. A like-for-like heater swap inside the garage usually does not. The City of Scottsdale permit "
           "applies to every replacement. When an electric tank fails, a <a href=\"/services/heat-pump-water-heater/\">heat pump water heater</a> is worth "
           "comparing. SRP's current rebate is $500 for qualifying ENERGY STAR units installed by an Arizona-licensed residential plumbing contractor.</p>"),
    cta=("Heater in McCormick Ranch or Gainey Ranch acting up?", "Call to reach a local provider serving 85258, 85250 and 85259."),
    faqs=[
        ("Do you cover all of McCormick Ranch, Gainey Ranch and Scottsdale Ranch?",
         "Calls are connected with providers serving zip codes 85258, 85250 and 85259, including the lake and greenbelt neighborhoods of McCormick Ranch, the gated sections of Gainey Ranch, and Scottsdale Ranch off Mountain View Road and Via Linda."),
        ("Do I need HOA approval to replace my water heater?",
         "A like-for-like replacement inside the garage usually does not. Adding an exterior tankless unit, a new wall vent or a heat pump with outdoor venting may need architectural approval. Check your association's rules."),
        ("How hard is the water in McCormick Ranch?",
         "Most of the community is north of Chaparral Road, where the City of Scottsdale lists 16 to 18 grains per gallon. That is still very hard, so regular flushing helps."),
        ("Why does my relief valve drip?",
         "Many homes here have pressure regulators, which create a closed system. Without an expansion tank, pressure spikes as water heats and the relief valve opens. An expansion tank usually fixes it."),
    ],
    nearby=["old-town-south-scottsdale", "kierland-grayhawk-dc-ranch", "paradise-valley"],
    sources=[SRC_HARD, SRC_HANDOUT, SRC_PERMIT, SRC_SRP, SRC_ROC],
    place=[place("McCormick Ranch"), place("Gainey Ranch"), place("Scottsdale Ranch"), SCOTTSDALE],
    mentions=[W_SCOTTSDALE, W_MARI, W_HARD],
))

# ---------------------------------------------------------------- Kierland / Grayhawk / DC Ranch
PAGES.append(dict(
    slug="kierland-grayhawk-dc-ranch", short="Kierland, Grayhawk & DC Ranch",
    title="Water Heater Repair Kierland, Grayhawk & DC Ranch, AZ",
    desc=(f"Water heater repair in Kierland, Grayhawk & DC Ranch (85254, 85255, 85260): tankless, recirculation, two heaters. Call {PHONE_DISPLAY}."),
    h1="Water Heater Repair in Kierland, Grayhawk & DC Ranch, AZ",
    card="1990s–2000s homes with large tanks, tankless units and recirculation.",
    lead=("From Kierland near Scottsdale Road and Greenway to Grayhawk along Pima Road and DC Ranch at the foot of the McDowell Mountains, "
          "zip codes 85254, 85255 and 85260, Scottsdale Heater Pros connects homeowners with independent local providers."),
    chips=["Zips 85254, 85255, 85260", "Large homes & two heaters", "Tankless & recirculation", "Independent local providers"],
    quick=("Water heater calls in Kierland, Grayhawk and DC Ranch often involve large tanks, tankless units, two-heater setups and "
           "recirculation pumps in 1990s and 2000s homes. North of Chaparral Road the City of Scottsdale lists hardness at 16 to 18 grains "
           "per gallon, so tankless descaling and expansion tank checks are common."),
    why_h="Why water heater work here is different",
    why_intro="<p>This part of Scottsdale grew mostly in the 1990s and 2000s, and the homes are bigger and more complex than in the south.</p>",
    why=[
        ("Larger homes and more fixtures",
         "Homes in Grayhawk and DC Ranch often have four or more bathrooms, soaking tubs and long single-story layouts. Many use 50 to 75 gallon "
         "tanks, two heaters or one or two tankless units, and a recirculation pump to cut the wait for hot water."),
        ("Kierland straddles two cities",
         "The Kierland area around Kierland Commons and Scottsdale Quarter sits on both sides of the Phoenix–Scottsdale line in zip code 85254. "
         "Depending on the street, water and permits may come from the City of Phoenix or the City of Scottsdale, so check your water bill before "
         "planning a replacement."),
        ("Pressure regulators and closed systems",
         "Most newer homes here have pressure-reducing valves, which make the plumbing a closed system. Without a working expansion tank, the "
         "relief valve drips as water heats, which is one of the most common calls in 85255 and 85260."),
    ],
    problems=[
        ("Tankless scale and error codes", "Homes that came with or converted to tankless", '<a href="/services/tankless-water-heater-repair/">Tankless repair</a> and <a href="/services/water-heater-flush-descaling/">descaling</a>'),
        ("Relief valve drips", "Closed systems with failed expansion tanks", '<a href="/services/expansion-tank-relief-valve/">Expansion tank service</a>'),
        ("Recirculation pump failures", "Large homes with timers or on-demand pumps", '<a href="/services/hot-water-recirculation-pump/">Recirculation service</a>'),
        ("Running out of hot water", "Big tubs and several showers at once", '<a href="/services/water-heater-replacement/">Sizing and replacement</a>'),
        ("Original heaters reaching the end", "Homes built in the late 1990s and 2000s", '<a href="/services/water-heater-replacement/">Replacement</a>'),
        ("Power-vent faults", "Gas heaters vented through side walls", '<a href="/services/gas-water-heater-repair/">Gas repair</a>'),
    ],
    tips_h="Tips for Kierland, Grayhawk and DC Ranch homeowners",
    tips=[
        "Descale tankless units at least once a year; homes with two units should do both.",
        "Tap your expansion tank; if the top half sounds full, the bladder has likely failed.",
        "Set recirculation pumps on a timer or on-demand control so they do not run all day.",
        "When replacing, size by the busiest hour of hot water use, not just the old tank's gallons.",
        "If your home is in 85254, check whether Phoenix or Scottsdale supplies your water before choosing a permit path.",
    ],
    topic_h="Two heaters, big tubs and tankless sizing",
    topic=("<p>Large homes can outgrow a single heater. A provider should size a replacement by the busiest hour of hot water use. For tanks that "
           "means the first-hour rating; for tankless it means flow rate at the winter temperature rise. Soaking tubs and body-spray showers draw "
           "a lot of hot water at once. Some homes are better served by two tankless units, a larger tank, or a tank paired with recirculation. See "
           "<a href=\"/services/tankless-water-heater-installation/\">tankless installation</a> and <a href=\"/blog/what-size-water-heater/\">what size water heater you need</a>.</p>"),
    cta=("Tankless unit in Grayhawk or DC Ranch showing a code?", "Call to reach a local provider serving 85254, 85255 and 85260."),
    faqs=[
        ("Do you cover all of Kierland, Grayhawk and DC Ranch?",
         "Calls are connected with providers serving zip codes 85254, 85255 and 85260. That includes Kierland and the Scottsdale Quarter area, Grayhawk, DC Ranch, Silverleaf and the Scottsdale Airpark area."),
        ("Who supplies water in Kierland?",
         "Kierland straddles the Phoenix–Scottsdale line, so it depends on your street. Check your water bill: it will show the City of Phoenix or the City of Scottsdale."),
        ("Why does my relief valve drip in a newer home?",
         "Newer homes usually have pressure regulators, creating a closed system. A failed or missing expansion tank lets pressure spike as water heats. Replacing the expansion tank often stops the drip."),
        ("Should I replace two water heaters at the same time?",
         "If both are the same age and one has failed, replacing both can save a second visit and keep the system matched. A provider can check the other heater's condition first."),
    ],
    nearby=["north-scottsdale-troon-pinnacle-peak", "mccormick-ranch-gainey-ranch-scottsdale-ranch", "paradise-valley"],
    sources=[SRC_HARD, SRC_HANDOUT, SRC_PERMIT, SRC_PHX_PERMIT, SRC_ROC],
    place=[place("Kierland"), place("Grayhawk"), place("DC Ranch"), SCOTTSDALE],
    mentions=[W_SCOTTSDALE, ("McDowell Mountains", "https://en.wikipedia.org/wiki/McDowell_Mountains"), W_HARD],
))

# ---------------------------------------------------------------- North Scottsdale
PAGES.append(dict(
    slug="north-scottsdale-troon-pinnacle-peak", short="North Scottsdale",
    title="Water Heater Repair North Scottsdale, AZ | Troon",
    desc=(f"Water heater repair in North Scottsdale: Troon, Pinnacle Peak, Desert Mountain. Long runs, seasonal homes. Call {PHONE_DISPLAY}."),
    h1="Water Heater Repair in North Scottsdale: Troon, Pinnacle Peak & Desert Mountain",
    card="Custom desert homes with long pipe runs, multiple heaters and recirculation.",
    lead=("Around Pinnacle Peak, Troon North, Desert Mountain and the edges of the McDowell Sonoran Preserve, zip codes 85255, 85262 and 85266, "
          "Scottsdale Heater Pros connects homeowners with independent local water heater providers."),
    chips=["Zips 85255, 85262, 85266", "Custom & estate homes", "Multiple heaters", "Independent local providers"],
    quick=("Water heater repair in North Scottsdale often means custom homes with long pipe runs, two or more heaters, recirculation "
           "systems and tankless units. The City of Scottsdale lists hardness north of Chaparral Road at 16 to 18 grains per gallon. Some "
           "far-north homes use propane or a different water provider, which affects what a provider brings."),
    why_h="What makes North Scottsdale water heaters different",
    why_intro="<p>North Scottsdale is mostly custom and semi-custom homes on large desert lots, built from the late 1980s onward.</p>",
    why=[
        ("Long pipe runs and big footprints",
         "Homes near Pinnacle Peak, in Troon and in Desert Mountain often spread across large, sloped lots, with casitas, guest wings and "
         "outdoor kitchens. Hot water can travel a long way, so recirculation systems and second heaters are common."),
        ("Desert edge and seasonal use",
         "Many homes here are second homes used in winter and spring. A heater that sits through a hot summer can show problems when the "
         "owners return: a stuck relief valve, sediment, a tripped pilot or a tankless unit that needs descaling."),
        ("Fuel and water vary at the far north",
         "Most North Scottsdale homes use natural gas and City of Scottsdale water. Some far-north and rural-edge properties use propane, and "
         "some areas near the city's edge are served by other water providers. That changes the gas setup and the water chemistry."),
    ],
    problems=[
        ("Long wait for hot water", "Large single-story and hillside homes", '<a href="/services/hot-water-recirculation-pump/">Recirculation pump</a>'),
        ("Heaters failing after summer vacancy", "Seasonal homes", '<a href="/services/water-heater-flush-descaling/">Flush and inspection</a>'),
        ("Tankless scale and ignition codes", "Custom homes with one or more tankless units", '<a href="/services/tankless-water-heater-repair/">Tankless repair</a>'),
        ("Relief valve drips", "Homes with pressure regulators", '<a href="/services/expansion-tank-relief-valve/">Expansion tank</a>'),
        ("Propane heater issues", "Rural-edge properties", '<a href="/services/gas-water-heater-repair/">Gas and propane repair</a>'),
        ("Casita heater failures", "Small electric heaters in guest houses", '<a href="/services/electric-water-heater-repair/">Electric repair</a>'),
    ],
    tips_h="Tips for North Scottsdale homeowners",
    tips=[
        "Before leaving for the summer, set the heater to vacation mode or its lowest setting, per the manual, and close the cold-water shutoff if the home will be empty.",
        "When you return, run the hot taps and check for leaks before relying on the heater.",
        "Put recirculation pumps on timers or on-demand control in large homes.",
        "Keep a list of every heater in the home, its location and its age; casitas and pool houses are easy to forget.",
        "Confirm whether your home uses natural gas or propane before calling.",
    ],
    topic_h="Seasonal homes and vacancy",
    topic=("<p>Water heaters in homes that sit empty for months face sediment settling, relief valves sticking and, in some cases, small leaks "
           "nobody sees. A leak sensor with an automatic shutoff valve on the cold supply adds protection while you are away. See "
           "<a href=\"/services/water-heater-leak-repair/\">water heater leak repair</a> for sensor and drain pan options. A quick check at the start "
           "of each season, including the anode rod, relief valve and burner or elements, catches most problems early.</p>"),
    cta=("Back for the season and no hot water?", "Call to reach a local provider serving 85255, 85262 and 85266."),
    faqs=[
        ("Do you cover all of North Scottsdale?",
         "Calls are connected with providers serving zip codes 85255, 85262 and 85266, including Pinnacle Peak, Troon, Troon North, Desert Mountain and nearby communities along Pima Road, Dynamite Boulevard and Cave Creek Road."),
        ("What should I do with my water heater when I leave for the summer?",
         "Follow the manual: many heaters have a vacation setting. Closing the cold-water shutoff, and turning off the gas or breaker if the home will be empty for months, reduces the risk of an unnoticed leak."),
        ("Why does hot water take so long in my house?",
         "Large homes have long pipe runs, so cooled water must run out before hot water arrives. A recirculation pump with a timer or on-demand control is the usual fix."),
        ("Do providers work on propane water heaters?",
         "Yes. Tell the provider the heater uses propane when you call, since parts and settings differ from natural gas."),
    ],
    nearby=["kierland-grayhawk-dc-ranch", "cave-creek", "fountain-hills"],
    sources=[SRC_HARD, SRC_HANDOUT, SRC_PERMIT, SRC_SCOTTS_WATER, SRC_ROC],
    place=[place("Troon"), place("Pinnacle Peak"), place("Desert Mountain"), SCOTTSDALE],
    mentions=[W_SCOTTSDALE, ("McDowell Sonoran Preserve", "https://en.wikipedia.org/wiki/McDowell_Sonoran_Preserve"), W_HARD],
))

# ---------------------------------------------------------------- Paradise Valley
PAGES.append(dict(
    slug="paradise-valley", short="Paradise Valley",
    title="Water Heater Repair in Paradise Valley, AZ",
    desc=(f"Water heater repair in Paradise Valley, AZ (85253): custom homes, multiple heaters, recirculation and tankless. Call {PHONE_DISPLAY}."),
    h1="Water Heater Repair in Paradise Valley, AZ",
    card="Large custom homes between Camelback and Mummy Mountain; EPCOR water district.",
    lead=("Between Camelback Mountain, Mummy Mountain and Lincoln Drive, zip code 85253, Scottsdale Heater Pros connects Paradise Valley "
          "homeowners with independent local water heater providers."),
    chips=["Zip 85253", "Large custom homes", "Multiple heaters & recirculation", "Independent local providers"],
    quick=("Water heater repair in Paradise Valley usually involves large custom homes with two or more heaters, recirculation systems and "
           "tankless units. Much of the town gets water from EPCOR's Paradise Valley Water District rather than from Scottsdale or Phoenix. "
           "Permits come from the Town of Paradise Valley, not the City of Scottsdale."),
    why_h="Why Paradise Valley water heaters need a different approach",
    why_intro="<p>Paradise Valley is a separate town of large, mostly one-acre-plus lots, and that changes the plumbing.</p>",
    why=[
        ("Estate homes and multiple heaters",
         "Homes range from 1950s and 1960s ranch houses to new estates. Large homes often have two to four heaters, sometimes in different wings, "
         "plus pool houses and guest casitas. Hot water distances are long, so recirculation is common."),
        ("A different water provider",
         "Much of Paradise Valley is served by EPCOR's Paradise Valley Water District, a private regulated utility. Some streets are served by other "
         "providers. Water chemistry can differ from Scottsdale's, so check your provider's annual water quality report for its hardness."),
        ("Town permits and inspections",
         "Paradise Valley is its own town, so water heater permits come from the Town of Paradise Valley, not the City of Scottsdale. Ask the "
         "provider to confirm the town's requirements before replacing a heater."),
    ],
    problems=[
        ("Long waits for hot water", "Estate homes with wings and casitas", '<a href="/services/hot-water-recirculation-pump/">Recirculation pump</a>'),
        ("Tankless units needing service", "Newer and remodeled homes", '<a href="/services/tankless-water-heater-repair/">Tankless repair</a>'),
        ("Several heaters aging at once", "Homes with two to four heaters", '<a href="/services/water-heater-replacement/">Replacement planning</a>'),
        ("Relief valve drips", "Homes with pressure regulators", '<a href="/services/expansion-tank-relief-valve/">Expansion tank service</a>'),
        ("Sediment and scale", "Homes without water treatment", '<a href="/services/water-heater-flush-descaling/">Flush and descaling</a>'),
        ("Older ranch-home heaters", "1950s–60s homes near Lincoln Drive", '<a href="/services/gas-water-heater-repair/">Gas repair</a>'),
    ],
    tips_h="Tips for Paradise Valley homeowners",
    tips=[
        "Map every water heater in the home, with its age and what it serves; it makes calls faster.",
        "Check your water bill to see whether EPCOR or another provider supplies your water.",
        "Pair tankless or long-run systems with recirculation on a timer or on-demand control.",
        "Replace heaters of the same age together when one fails, if the others are near the end of life.",
        "Ask the provider to confirm the Town of Paradise Valley's permit process for replacements.",
    ],
    topic_h="Planning hot water for a large home",
    topic=("<p>In homes with long runs, a single heater rarely serves every wing well. Options include separate heaters for each wing, a large "
           "tankless system with a buffer tank, or a central heater with a dedicated recirculation loop. A provider should look at fixture count, "
           "simultaneous use and pipe layout before recommending one. See <a href=\"/services/tankless-water-heater-installation/\">tankless water heater installation</a> "
           "and <a href=\"/services/hot-water-recirculation-pump/\">recirculation</a>.</p>"),
    cta=("Water heater trouble in Paradise Valley?", "Call to reach a local provider serving 85253."),
    faqs=[
        ("Do you cover all of Paradise Valley?",
         "Calls are connected with providers serving zip code 85253, across the town from Camelback Mountain to Mummy Mountain and from Tatum Boulevard to Scottsdale Road."),
        ("Who supplies water in Paradise Valley?",
         "Much of the town is served by EPCOR's Paradise Valley Water District. Some areas use other providers. Your water bill shows which one serves your home."),
        ("Do I need a permit to replace a water heater in Paradise Valley?",
         "Paradise Valley issues its own permits, separate from Scottsdale. Ask your provider or the Town of Paradise Valley about current requirements."),
        ("Is recirculation worth it in a large home?",
         "Usually. Long pipe runs mean long waits and wasted water. A pump with a timer or on-demand control keeps energy use down."),
    ],
    nearby=["mccormick-ranch-gainey-ranch-scottsdale-ranch", "arcadia-phoenix", "old-town-south-scottsdale"],
    sources=[SRC_PV_EPCOR, SRC_EPCOR_WQ, SRC_HANDOUT, SRC_ROC, SRC_SRP],
    place=[city("Paradise Valley", "https://en.wikipedia.org/wiki/Paradise_Valley,_Arizona")],
    mentions=[("Paradise Valley, Arizona", "https://en.wikipedia.org/wiki/Paradise_Valley,_Arizona"),
              ("Camelback Mountain", "https://en.wikipedia.org/wiki/Camelback_Mountain"), W_MARI],
))

# ---------------------------------------------------------------- Fountain Hills
PAGES.append(dict(
    slug="fountain-hills", short="Fountain Hills",
    title="Water Heater Repair in Fountain Hills, AZ",
    desc=(f"Water heater repair in Fountain Hills, AZ (85268): hillside homes, EPCOR water, pressure and tankless service. Call {PHONE_DISPLAY}."),
    h1="Water Heater Repair in Fountain Hills, AZ",
    card="Hillside town east of Scottsdale; EPCOR Chaparral City water.",
    lead=("From the streets around Fountain Park and Avenue of the Fountains to the hillside homes with Four Peaks views, zip code 85268, "
          "Scottsdale Heater Pros connects Fountain Hills homeowners with independent local water heater providers."),
    chips=["Zip 85268", "Hillside homes", "Tank & tankless", "Independent local providers"],
    quick=("Water heater repair in Fountain Hills covers tank, tankless, gas and electric heaters in a hillside town built mostly from the 1970s "
           "onward. Fountain Hills gets its water from EPCOR's Chaparral City district, which delivers Central Arizona Project water and "
           "groundwater, not from the City of Scottsdale. Permits come from the Town of Fountain Hills."),
    why_h="What sets Fountain Hills apart",
    why_intro="<p>Fountain Hills is its own town east of the McDowell Mountains, with its own water provider and terrain.</p>",
    why=[
        ("EPCOR water, not Scottsdale water",
         "EPCOR's Chaparral City district serves about 14,260 connections in Fountain Hills and parts of Scottsdale, according to its water quality "
         "report. The district uses Colorado River water from the Central Arizona Project and local groundwater. Check EPCOR's latest annual report "
         "for hardness before choosing water treatment."),
        ("Hillside lots and pressure",
         "The town climbs from the fountain toward the McDowell Mountains, so street pressure varies with elevation. Homes lower on the hills can see "
         "higher pressure, which makes expansion tanks and pressure regulators important for water heater health."),
        ("A mix of ages",
         "Fountain Hills was planned starting around 1970 and incorporated in 1989. Homes range from early ranch homes near the town center to newer "
         "custom hillside homes, with heaters in garages, closets and, in some homes, upper-floor utility rooms."),
    ],
    problems=[
        ("Relief valve drips", "Lower-elevation homes with higher pressure", '<a href="/services/expansion-tank-relief-valve/">Pressure and expansion tank</a>'),
        ("Sediment and popping", "Tanks that have never been flushed", '<a href="/services/water-heater-flush-descaling/">Flush</a>'),
        ("Upper-floor heater leaks", "Hillside homes with heaters in interior rooms", '<a href="/services/water-heater-leak-repair/">Leak repair and drain pans</a>'),
        ("Tankless service", "Newer custom homes", '<a href="/services/tankless-water-heater-repair/">Tankless repair</a>'),
        ("Electric heater failures", "Condos and smaller homes", '<a href="/services/electric-water-heater-repair/">Electric repair</a>'),
        ("Aging tanks", "Early homes near the town center", '<a href="/services/water-heater-replacement/">Replacement</a>'),
    ],
    tips_h="Tips for Fountain Hills homeowners",
    tips=[
        "Measure your water pressure with a hose-bib gauge; if it is above 80 psi, ask about a regulator.",
        "Check EPCOR's annual water quality report for your district's hardness before buying a softener.",
        "If your heater is above a finished floor, add a drain pan and a leak sensor.",
        "Ask the provider to confirm the Town of Fountain Hills permit process for a replacement.",
        "Flush the tank at least once a year to control sediment.",
    ],
    topic_h="Pressure on a hillside",
    topic=("<p>Pressure in a hillside water system is higher at lower elevations. High pressure, plus thermal expansion in homes with regulators "
           "or check valves, wears out relief valves, fixtures and tanks. A provider can measure static pressure, check the regulator and add or "
           "recharge an expansion tank. See <a href=\"/services/expansion-tank-relief-valve/\">expansion tank and relief valve service</a>.</p>"),
    cta=("Water heater trouble in Fountain Hills?", "Call to reach a local provider serving 85268."),
    faqs=[
        ("Do you cover all of Fountain Hills?",
         "Calls are connected with providers serving zip code 85268, from the town center around Fountain Park to the hillside neighborhoods toward the McDowell Mountains."),
        ("Who supplies water in Fountain Hills?",
         "EPCOR's Chaparral City district supplies Fountain Hills, using Central Arizona Project water and groundwater. It also serves parts of Scottsdale."),
        ("Why does my relief valve drip in Fountain Hills?",
         "High pressure at lower elevations and thermal expansion in closed systems are common causes. A pressure test and an expansion tank usually solve it."),
        ("Do I need a permit to replace a water heater in Fountain Hills?",
         "Fountain Hills issues its own building permits, separate from Scottsdale. Ask your provider or the town about current requirements."),
    ],
    nearby=["north-scottsdale-troon-pinnacle-peak", "mccormick-ranch-gainey-ranch-scottsdale-ranch", "kierland-grayhawk-dc-ranch"],
    sources=[SRC_EPCOR_CHAP, SRC_FH, SRC_EPCOR_WQ, SRC_HANDOUT, SRC_ROC],
    place=[city("Fountain Hills", "https://en.wikipedia.org/wiki/Fountain_Hills,_Arizona")],
    mentions=[("Fountain Hills, Arizona", "https://en.wikipedia.org/wiki/Fountain_Hills,_Arizona"),
              ("Central Arizona Project", "https://en.wikipedia.org/wiki/Central_Arizona_Project"), W_MARI],
))

# ---------------------------------------------------------------- Arcadia
PAGES.append(dict(
    slug="arcadia-phoenix", short="Arcadia",
    title="Water Heater Repair in Arcadia, Phoenix, AZ",
    desc=(f"Water heater repair in Arcadia, Phoenix (85018, 85016): mid-century homes, remodels and Phoenix permit rules. Call {PHONE_DISPLAY}."),
    h1="Water Heater Repair in Arcadia, Phoenix, AZ",
    card="Mid-century ranch homes below Camelback Mountain; City of Phoenix rules.",
    lead=("Below Camelback Mountain and along the Arizona Canal, in zip code 85018 and the nearby 85016 area, Scottsdale Heater Pros connects "
          "Arcadia homeowners with independent local water heater providers."),
    chips=["Zips 85018, 85016", "Mid-century homes & remodels", "City of Phoenix rules", "Independent local providers"],
    quick=("Water heater repair in Arcadia often means older gas tanks in mid-century ranch homes, remodels that added bathrooms, and tankless "
           "conversions. Arcadia is in the City of Phoenix, so Phoenix water and Phoenix permit rules apply. Phoenix notes that a permit is needed for "
           "a DIY electric water heater replacement but not when a licensed contractor does it."),
    why_h="Why Arcadia water heaters need attention",
    why_intro="<p>Arcadia sits just west of Scottsdale but follows Phoenix rules, and its housing has changed a lot through remodels.</p>",
    why=[
        ("Mid-century homes, modern remodels",
         "Arcadia's ranch homes date mostly from the 1950s and 1960s, on large lots that were once citrus groves. Many have been remodeled or replaced, "
         "adding bathrooms and soaking tubs that can outgrow the original heater's size and gas line."),
        ("Phoenix water and permits",
         "Arcadia is in the City of Phoenix, which supplies its water. The city's own guidance notes that Arizona water hardness can reach 20 grains "
         "per gallon. Permits follow Phoenix's process, not Scottsdale's."),
        ("Garages, carports and closets",
         "Original homes often have heaters in carports, utility rooms or closets with older venting. Remodels sometimes move the heater, which brings new "
         "venting, gas and relief valve line requirements."),
    ],
    problems=[
        ("Undersized heater after a remodel", "Homes that added bathrooms or big tubs", '<a href="/services/water-heater-replacement/">Sizing and replacement</a>'),
        ("Gas line too small for tankless", "Original 1950s–60s gas piping", '<a href="/services/tankless-water-heater-installation/">Tankless installation</a>'),
        ("Draft and venting problems", "Carport and closet gas heaters", '<a href="/services/gas-water-heater-repair/">Gas repair</a>'),
        ("Sediment and popping", "Tanks in hard water", '<a href="/services/water-heater-flush-descaling/">Flush</a>'),
        ("Closet and attic leaks", "Older homes with interior heaters", '<a href="/services/water-heater-leak-repair/">Leak repair</a>'),
        ("Long hot water waits", "Expanded homes with new wings", '<a href="/services/hot-water-recirculation-pump/">Recirculation</a>'),
    ],
    tips_h="Tips for Arcadia homeowners",
    tips=[
        "After a remodel, check that the water heater's size still fits the number of bathrooms and tubs.",
        "Before going tankless, have the gas line from the meter checked for size.",
        "Use a licensed contractor for an electric water heater replacement; Phoenix notes that a permit is then not required.",
        "Flush the tank yearly in hard water, and check the anode rod every few years.",
        "If the heater is in a closet or attic, add a drain pan and a leak sensor.",
    ],
    topic_h="Phoenix permit rules",
    topic=("<p>The City of Phoenix's residential permit guidance lists DIY electric water heater replacements among the projects that need a "
           "permit and notes that no permit is required when a licensed contractor does the work. Gas line changes need permits. Always check "
           "the contractor's Arizona ROC license. Scottsdale's permit rules, described on other pages of this site, do not apply in Arcadia.</p>"),
    cta=("Water heater trouble in Arcadia?", "Call to reach a local provider serving 85018 and 85016."),
    faqs=[
        ("Do you cover all of Arcadia?",
         "Calls are connected with providers serving zip code 85018 and nearby 85016, including Arcadia, Arcadia Lite and the Camelback East area along the Arizona Canal."),
        ("Do I need a permit to replace a water heater in Phoenix?",
         "The City of Phoenix says a DIY electric water heater replacement needs a permit, and that no permit is required when a licensed contractor does it. Gas line changes need permits. Check with the city for your project."),
        ("Can my Arcadia home handle a tankless water heater?",
         "Often, but older gas lines may be too small. A provider checks the line size and length from the meter before recommending a unit."),
        ("Is Arcadia water hard?",
         "Yes. The City of Phoenix notes that water hardness in Arizona can reach 20 grains per gallon. Check Phoenix's annual water quality report for current figures."),
    ],
    nearby=["paradise-valley", "old-town-south-scottsdale", "tempe"],
    sources=[SRC_PHX_PERMIT, SRC_PHX_HARD, SRC_ROC, SRC_HANDOUT],
    place=[{"@type": "Place", "name": "Arcadia, Phoenix",
            "containedInPlace": {"@type": "City", "name": "Phoenix", "sameAs": "https://en.wikipedia.org/wiki/Phoenix,_Arizona"}}],
    mentions=[("Phoenix, Arizona", "https://en.wikipedia.org/wiki/Phoenix,_Arizona"),
              ("Camelback Mountain", "https://en.wikipedia.org/wiki/Camelback_Mountain"), W_HARD],
))

# ---------------------------------------------------------------- Tempe
PAGES.append(dict(
    slug="tempe", short="Tempe",
    title="Water Heater Repair in Tempe, AZ | Scottsdale Heater Pros",
    desc=(f"Water heater repair in Tempe, AZ (85281–85284): ranch homes, condos and rentals near ASU, hard water. Call {PHONE_DISPLAY}."),
    h1="Water Heater Repair in Tempe, AZ",
    card="Ranch homes, condos and rentals from north Tempe near ASU to south Tempe.",
    lead=("From the neighborhoods near Arizona State University and Tempe Town Lake to the subdivisions of south Tempe, zip codes 85281 through 85284, "
          "Scottsdale Heater Pros connects Tempe homeowners and landlords with independent local water heater providers."),
    chips=["Zips 85281–85284", "Homes, condos & rentals", "Tank & tankless", "Independent local providers"],
    quick=("Water heater repair in Tempe often involves older gas and electric tanks in 1960s and 1970s ranch homes, small heaters in condos and "
           "rentals, and newer tankless units in south Tempe. City of Tempe water data has listed hardness averaging about 15 grains per gallon, so "
           "sediment and scale are common. Tempe permit rules apply."),
    why_h="What shapes water heater problems in Tempe",
    why_intro="<p>Tempe borders South Scottsdale but has its own water system, housing mix and rules.</p>",
    why=[
        ("Hard water from Tempe's system",
         "City of Tempe water quality data has listed hardness averaging about 15 grains per gallon, ranging from about 6 to 18 depending on the "
         "source and season. That is very hard water. It causes sediment in tanks and scale in tankless units, especially when heaters are never flushed."),
        ("Older ranch homes in north and central Tempe",
         "Neighborhoods north of the Superstition Freeway (U.S. Route 60) and around the university grew from the 1950s to the 1970s. Many homes have heaters in carports, garages or "
         "laundry closets with older venting and relief valve lines."),
        ("Condos, rentals and south Tempe",
         "Tempe has many condos, apartments and rental homes, often with small electric heaters in closets. South Tempe, in 85283 and 85284, has more "
         "1980s and 1990s homes with larger garages, where tankless and heat pump upgrades fit well."),
    ],
    problems=[
        ("Sediment and popping", "Tanks that are never flushed", '<a href="/services/water-heater-flush-descaling/">Flush</a>'),
        ("Closet heater leaks", "Condos and rentals", '<a href="/services/water-heater-leak-repair/">Leak repair</a>'),
        ("Burned-out elements", "Small electric heaters", '<a href="/services/electric-water-heater-repair/">Electric repair</a>'),
        ("Old carport gas heaters", "1950s–70s ranch homes", '<a href="/services/gas-water-heater-repair/">Gas repair</a>'),
        ("Tankless scale", "Remodeled homes and south Tempe", '<a href="/services/tankless-water-heater-repair/">Tankless repair</a>'),
        ("End-of-life tanks", "Rentals between tenants", '<a href="/services/water-heater-replacement/">Replacement</a>'),
    ],
    tips_h="Tips for Tempe homeowners and landlords",
    tips=[
        "Landlords: check the heater's age and the relief valve between tenants, and keep the label photo on file.",
        "Flush tanks at least once a year in Tempe's hard water.",
        "In condos, add a drain pan and a leak sensor; a closet leak can reach the unit below.",
        "Check with the City of Tempe about permit requirements before a replacement.",
        "Consider a heat pump water heater when an electric tank fails in a garage; check whether SRP or APS serves your home for rebates.",
    ],
    topic_h="Rentals and condos",
    topic=("<p>Arizona landlords generally must keep hot water working in rental homes. Small closet heaters in condos and apartments are the most "
           "likely to leak into neighboring units, and they are often the hardest to reach. Planning replacement by age, adding drain pans and "
           "keeping the shutoff valve working reduce damage and tenant calls. See <a href=\"/services/water-heater-leak-repair/\">water heater leak repair</a> "
           "and <a href=\"/services/water-heater-replacement/\">replacement</a>.</p>"),
    cta=("Water heater trouble in Tempe?", "Call to reach a local provider serving 85281 through 85284."),
    faqs=[
        ("Do you cover all of Tempe?",
         "Calls are connected with providers serving zip codes 85281, 85282, 85283 and 85284, from the ASU and Tempe Town Lake area through central Tempe to south Tempe."),
        ("How hard is Tempe's water?",
         "City of Tempe water quality data has listed hardness averaging about 15 grains per gallon, with a range of about 6 to 18. Check the city's latest report for current figures."),
        ("Do I need a permit to replace a water heater in Tempe?",
         "Tempe has its own permit rules, separate from Scottsdale. Ask your provider or the City of Tempe before replacing a heater."),
        ("Who is responsible for a rental's water heater?",
         "In general, Arizona landlords must keep essential services such as hot water working. Check your lease and Arizona's landlord-tenant law for details."),
    ],
    nearby=["old-town-south-scottsdale", "arcadia-phoenix", "mccormick-ranch-gainey-ranch-scottsdale-ranch"],
    sources=[SRC_TEMPE_WQ, SRC_TEMPE_FAQ, SRC_HANDOUT, SRC_ROC, SRC_SRP],
    place=[city("Tempe", "https://en.wikipedia.org/wiki/Tempe,_Arizona")],
    mentions=[("Tempe, Arizona", "https://en.wikipedia.org/wiki/Tempe,_Arizona"),
              ("Arizona State University", "https://en.wikipedia.org/wiki/Arizona_State_University"), W_HARD],
))

# ---------------------------------------------------------------- Cave Creek
PAGES.append(dict(
    slug="cave-creek", short="Cave Creek",
    title="Water Heater Repair in Cave Creek, AZ",
    desc=(f"Water heater repair in Cave Creek, AZ (85331): rural lots, propane heaters, private wells and town water. Call {PHONE_DISPLAY}."),
    h1="Water Heater Repair in Cave Creek, AZ",
    card="Rural desert lots, propane heaters and some private wells.",
    lead=("From the town core along Cave Creek Road to the desert lots near Black Mountain and Spur Cross, zip code 85331, Scottsdale Heater Pros "
          "connects Cave Creek homeowners with independent local water heater providers."),
    chips=["Zip 85331", "Rural lots & ranch homes", "Propane & electric", "Independent local providers"],
    quick=("Water heater repair in Cave Creek often involves propane or electric heaters, long pipe runs on large lots and, for some homes, private "
           "well water. Most homes in town get water from the Town of Cave Creek, which uses Central Arizona Project surface water. Homes on private "
           "wells can have different water chemistry, sediment and pressure."),
    why_h="Why Cave Creek water heaters are different",
    why_intro="<p>Cave Creek is a small, rural-feeling town north of Phoenix and Scottsdale, and its homes vary more than in the city.</p>",
    why=[
        ("Town water and private wells",
         "The Town of Cave Creek provides water to most homes in town and says its Cave Creek system currently uses no groundwater wells, relying "
         "on Central Arizona Project surface water. The town also notes that several residents run private wells. Well water can carry more sediment, "
         "iron or hardness, and well pumps and pressure tanks affect the water heater."),
        ("Propane and all-electric homes",
         "Not every Cave Creek street has natural gas. Many homes run propane water heaters or electric tanks. Propane heaters use different burner "
         "orifices and settings, and the City of Scottsdale's handout notes that natural gas and propane heaters are not interchangeable."),
        ("Large lots and spread-out homes",
         "Ranch homes, horse properties and desert lots mean long pipe runs, casitas and outbuildings. Recirculation and point-of-use heaters help "
         "where a single heater is far from the fixtures."),
    ],
    problems=[
        ("Sediment from well water", "Homes on private wells", '<a href="/services/water-heater-flush-descaling/">Flush and filter checks</a>'),
        ("Propane burner and pilot problems", "Homes without natural gas", '<a href="/services/gas-water-heater-repair/">Gas and propane repair</a>'),
        ("Pressure swings", "Well systems with pressure tanks", '<a href="/services/expansion-tank-relief-valve/">Pressure and expansion tank</a>'),
        ("Long hot water waits", "Spread-out ranch homes and casitas", '<a href="/services/hot-water-recirculation-pump/">Recirculation</a>'),
        ("Electric heater failures", "All-electric homes", '<a href="/services/electric-water-heater-repair/">Electric repair</a>'),
        ("End-of-life tanks", "Older ranch homes", '<a href="/services/water-heater-replacement/">Replacement</a>'),
    ],
    tips_h="Tips for Cave Creek homeowners",
    tips=[
        "Tell the provider whether your home is on town water or a private well, and whether it uses propane, natural gas or electric.",
        "Well owners: flush the tank more often if sediment shows up at faucets, and keep the well's filter serviced.",
        "Keep propane supply checked; low tank levels can cause pilot and ignition problems.",
        "Use timers or on-demand controls on recirculation pumps on large lots.",
        "Ask the provider about the Town of Cave Creek's permit requirements before a replacement.",
    ],
    topic_h="Wells, propane and water heaters",
    topic=("<p>On a private well, the water heater sees whatever the well delivers, including sand, iron and hardness. A sediment filter upstream, "
           "regular flushing and the right anode rod help. Well pressure tanks also cycle pressure up and down, which a provider should check along "
           "with the heater's relief valve. For propane homes, make sure the heater is set up for propane; the City of Scottsdale's handout warns "
           "that propane and natural gas heaters are not interchangeable. See <a href=\"/services/gas-water-heater-repair/\">gas and propane water heater repair</a>.</p>"),
    cta=("Water heater trouble in Cave Creek?", "Call to reach a local provider serving 85331."),
    faqs=[
        ("Do you cover all of Cave Creek?",
         "Calls are connected with providers serving zip code 85331, including the town core along Cave Creek Road and the surrounding desert neighborhoods."),
        ("Where does Cave Creek's water come from?",
         "The Town of Cave Creek supplies most homes, and says its Cave Creek system relies on Central Arizona Project surface water with no wells in use. Some residents use private wells."),
        ("Can providers work on propane water heaters?",
         "Yes. Say the heater uses propane when you call, since parts and settings differ from natural gas heaters."),
        ("Does well water affect my water heater?",
         "It can. Well water may carry sand, iron or extra hardness, which build up in the tank. Regular flushing and an upstream sediment filter help."),
    ],
    nearby=["north-scottsdale-troon-pinnacle-peak", "kierland-grayhawk-dc-ranch", "paradise-valley"],
    sources=[SRC_CC_WATER, SRC_CC_WQR, SRC_CC_RES, SRC_HANDOUT, SRC_ROC],
    place=[city("Cave Creek", "https://en.wikipedia.org/wiki/Cave_Creek,_Arizona")],
    mentions=[("Cave Creek, Arizona", "https://en.wikipedia.org/wiki/Cave_Creek,_Arizona"),
              ("Central Arizona Project", "https://en.wikipedia.org/wiki/Central_Arizona_Project"),
              ("Propane", "https://en.wikipedia.org/wiki/Propane")],
))
