"""Build 2, Part A: five service pages. Rendered by pages_services.render()."""
from common import BRAND, PHONE_DISPLAY  # noqa: F401

SRC_HARD = ("City of Scottsdale – Hard Water Fact Sheet",
            "https://ww2.scottsdaleaz.gov/Assets/ScottsdaleAZ/Water/Water+Quality/hard-water-fact-sheet.pdf")
SRC_HANDOUT = ("City of Scottsdale – Water Heater Replacement Handout",
               "https://ww2.scottsdaleaz.gov/Assets/ScottsdaleAZ/Building/WaterHeaterhandout.pdf")
SRC_PERMIT = ("City of Scottsdale – Home Improvement Permits", "https://scottsdaleaz.gov/planning-development/home-improvement")
SRC_PERMIT2 = ("City of Scottsdale – Permit Services", "https://scottsdaleaz.gov/planning-development/permit-services")
SRC_ROC = ("Arizona Registrar of Contractors", "https://roc.az.gov/")
SRC_R4 = ("Arizona Administrative Code R4-9-103 – Residential Contractor Classifications",
          "https://www.law.cornell.edu/regulations/arizona/Ariz-Admin-Code-SS-R4-9-103")
SRC_SRP = ("SRP – Heat Pump Water Heater Rebate", "https://srpnet.com/energy-savings-rebates/home/rebates/heat-pump-water-heater")
SRC_DOE_TANKLESS = ("U.S. Department of Energy – Tankless or Demand-Type Water Heaters",
                    "https://www.energy.gov/energysaver/tankless-or-demand-type-water-heaters")
SRC_DOE_SIZE = ("U.S. Department of Energy – Sizing a New Water Heater",
                "https://www.energy.gov/energysaver/sizing-new-water-heater")
SRC_DOE_STORAGE = ("U.S. Department of Energy – Storage Water Heaters",
                   "https://www.energy.gov/energysaver/storage-water-heaters")
SRC_ESTAR = ("ENERGY STAR – Water Heaters", "https://www.energystar.gov/products/water_heaters")
SRC_SWGAS = ("Southwest Gas – Gas Safety", "https://swgas.com/safety")

PAGES = []

# ---------------------------------------------------------------- 1. Replacement & installation
PAGES.append(dict(
    slug="water-heater-replacement",
    short="Water heater replacement",
    title="Water Heater Replacement in Scottsdale, AZ | Heater Pros",
    desc=(f"Water heater replacement and installation in Scottsdale, AZ: tank, tankless and heat pump options, "
          f"sizing, permits and code items. Call {PHONE_DISPLAY}."),
    h1="Water Heater Replacement & Installation in Scottsdale, AZ",
    lead=("When a tank is leaking from the body or worn out, the right replacement depends on your household, "
          "your fuel and where the heater sits. One call connects you with an independent local provider."),
    chips=["Tank, tankless & heat pump", "Gas, propane & electric", "Garage, closet & attic installs", "Independent local providers"],
    quick=("Water heater replacement in Scottsdale means removing the old heater, installing a correctly sized new one "
           "and bringing the venting, gas or electric connection and relief valve line up to code. The City of "
           "Scottsdale requires a permit for water heater replacement, and its handout puts the average tank life at "
           "about 12 years."),
    included_h="What a water heater replacement usually includes",
    included=[
        "Checking the old heater's size, fuel, venting and location, and confirming replacement is the right call",
        "Sizing the new heater by tank capacity and first-hour rating, or by flow rate for tankless",
        "Draining, disconnecting and hauling away the old tank",
        "Setting the new heater, with a drain pan where one is needed",
        "New water connections, a shutoff valve on the cold inlet and unions within 12 inches of the heater",
        "A new temperature and pressure (T&amp;P) relief valve and a code-compliant discharge line",
        "Gas connector and venting checks on gas units, or the correct breaker and wiring on electric units",
        "An expansion tank where the water system is closed or pressure is high",
        "Pulling the City of Scottsdale permit and leaving the inspection card near the heater",
        "Filling, testing for leaks, lighting or powering up, and setting the temperature",
    ],
    table_h="Signs it is time to replace rather than repair",
    table={"head": ["What you notice", "What it usually means", "Repair or replace?"],
           "rows": [
               ["Water leaking from the tank body or the bottom seam", "The steel tank has corroded through", "Replace; a tank body cannot be patched"],
               ["Rusty hot water only", "The anode rod is used up and the tank lining is failing", "Often replace if the heater is older"],
               ["Heater is 10 to 12 years old or more", "Near or past the average life the city cites", "Replace soon if problems start"],
               ["Loud rumbling that a flush does not fix", "Hardened sediment and scale on the tank bottom", "Usually replace"],
               ["Hot water runs out faster every year", "Sediment filling the tank, or a heater too small for the home", "Flush first; replace or upsize if it persists"],
               ["Repeated repairs on the same heater", "Several parts wearing out at once", "Compare repair cost with a new heater"],
               ["Pilot, element or valve failure on a newer heater", "One failed part", '<a href="/services/gas-water-heater-repair/">Repair</a> is usually fine'],
           ]},
    cta1=("Water coming from the bottom of the tank?", "Call to reach a local provider who can confirm whether it needs replacing."),
    process_h="How a water heater replacement works",
    process=[
        ("Inspection and sizing", "The provider checks the label, the age, the fuel, the venting, the space and your household's hot water use, then recommends a size and type."),
        ("Written estimate", "You get the model, the parts, the code items, the permit and the warranty in writing before work starts."),
        ("Permit", "The provider or the homeowner pulls the City of Scottsdale water heater permit."),
        ("Removal", "Water and fuel are shut off, the old tank is drained and removed, and the space is cleaned."),
        ("Installation", "The new heater, connections, relief valve line, gas connector or wiring, and any expansion tank are installed."),
        ("Start-up and test", "The heater is filled, checked for leaks and gas leaks, started and set to a safe temperature."),
        ("Inspection", "The installation is ready for the city inspection, with the inspection card kept near the heater."),
    ],
    sections=[
        ("Tank, tankless or heat pump: choosing the replacement",
         """<p>Most Scottsdale homes have a gas or electric storage tank in the garage, and a like-for-like swap is usually the simplest and least costly choice. It is not the only one.</p>
<div class="tablewrap"><table><thead><tr><th scope="col">Type</th><th scope="col">Strengths</th><th scope="col">Trade-offs in Scottsdale</th></tr></thead><tbody>
<tr><td>Gas storage tank</td><td>Lowest upfront cost; fast recovery; works in a power outage with a standing pilot</td><td>Needs venting and combustion air; sediment builds fast in hard water</td></tr>
<tr><td>Electric storage tank</td><td>No venting or gas line; simple install</td><td>Slower recovery; higher operating cost; elements scale up in hard water</td></tr>
<tr><td><a href="/services/tankless-water-heater-installation/">Tankless (gas or electric)</a></td><td>Endless hot water; saves floor space; long service life</td><td>Higher cost; may need a larger gas line and new venting; needs regular descaling</td></tr>
<tr><td><a href="/services/heat-pump-water-heater/">Heat pump (hybrid electric)</a></td><td>Uses far less electricity; works well in warm garages; SRP rebate</td><td>Taller and heavier; needs airflow around it and a condensate drain</td></tr>
</tbody></table></div>"""),
        ("Sizing: capacity, first-hour rating and flow rate",
         """<p>A heater that is too small runs out of hot water, and one that is too large wastes energy keeping water hot. For storage tanks, the U.S. Department of Energy recommends sizing by the <strong>first-hour rating (FHR)</strong>, the number of gallons of hot water the heater can deliver in an hour starting with a full tank. That matters more than the tank's gallons alone. Add up the hot water your household uses in its busiest hour, such as showers, a dishwasher and laundry, and choose a heater with an FHR close to that number.</p>
<p>For tankless heaters, sizing is by <strong>flow rate</strong> in gallons per minute (GPM) at the needed temperature rise, the difference between incoming water and the target temperature. Compare efficiency with the <strong>Uniform Energy Factor (UEF)</strong> printed on the label. A higher UEF uses less energy for the same hot water. See the guide on <a href="/blog/what-size-water-heater/">what size water heater you need</a>.</p>"""),
        ("Scottsdale code items a replacement should include",
         """<p>The City of Scottsdale's water heater handout lists the items its inspectors look for on a replacement. A provider's estimate should account for each one:</p>
<ul class="checks">
<li><strong>Relief valve and discharge line:</strong> a new T&amp;P valve, with a discharge line at least 3/4 inch that ends outside the building 6 to 24 inches above grade, points down and drains without traps.</li>
<li><strong>Garage elevation:</strong> pilots, burners, heating elements and switches at least 18 inches above the garage floor.</li>
<li><strong>Location limits:</strong> gas water heaters are not allowed in bedrooms or bathrooms, or in spaces reached only through them, unless they are direct-vent units.</li>
<li><strong>Gas connections:</strong> an approved gas valve and flexible connector, correct venting with a vent collar, and enough combustion air.</li>
<li><strong>Shutoff and unions:</strong> a shutoff valve on the cold-water inlet and unions within 12 inches of the heater.</li>
<li><strong>Fuel match:</strong> natural gas and propane heaters are not interchangeable.</li>
</ul>
<p>Many installations also add an <a href="/services/expansion-tank-relief-valve/">expansion tank</a> to control thermal expansion, and a drain pan where a leak could damage finished floors or ceilings.</p>"""),
        ("Hard water and your new heater",
         """<p>Scottsdale's water runs from about 16 to 25 grains per gallon depending on the area, according to the city. That hardness is the main reason tanks fill with sediment and wear out. To get the full life from a new heater, plan for a <a href="/services/water-heater-flush-descaling/">flush every six months</a> and an anode rod check every 3 to 4 years, as the city's handout suggests. A softener or scale-control system protects the heater too. With softened water, the city notes the anode should be checked more often.</p>"""),
    ],
    cta2=("Not sure which type to choose?", "Call to talk through tank, tankless and heat pump options with a local provider."),
    cost_h="What affects water heater replacement cost",
    cost_intro="Replacement cost depends on the heater and on what the installation needs. These factors usually move the price:",
    cost=[
        ("Type and fuel", "gas, propane or electric tank, tankless or heat pump."),
        ("Size", "tank gallons and first-hour rating, or tankless flow rate."),
        ("Brand and warranty length", "longer tank warranties usually cost more."),
        ("Location", "a garage install is simpler than an attic, an interior closet or a tight space."),
        ("Code updates", "relief valve line, venting, gas connector, expansion tank and drain pan."),
        ("Conversions", "switching to tankless or heat pump can add gas line, venting, electrical or condensate work."),
        ("Permit and haul-away", "the City of Scottsdale permit and disposal of the old tank."),
    ],
    diy_h="DIY or call a provider?",
    diy={"ok": ["Reading the label for the model, size and manufacture date", "Checking whether the leak is from the tank or a fitting",
                "Closing the cold-water shutoff and turning off the gas or breaker in a leak", "Gathering your hot water needs for sizing"],
         "pro": ["The tank itself is leaking", "The replacement involves gas lines, venting or new wiring", "You are switching to tankless or heat pump",
                 "A permit is needed, which is true of every Scottsdale replacement", "You smell gas or see scorch marks near the burner"]},
    legal="""<p>The City of Scottsdale lists water heater replacement, gas or electric, under its minimum plumbing permit. The homeowner or a licensed contractor can obtain it, and the city says work done without a required permit is fined at double the permit fee. Read <a href="/blog/scottsdale-water-heater-permit/">the Scottsdale water heater permit guide</a>.</p>
<p>Arizona plumbing contractors are licensed by the Arizona Registrar of Contractors (ROC). Residential plumbing falls under the R-37 and R-37R classes, and dual CR-37 covers residential and commercial work. Check the contractor's ROC number on the ROC website before signing.</p>
<p>Homeowners insurance usually treats the heater itself as a maintenance item, while sudden water damage from a burst tank may be covered depending on the policy. Take photos and call your insurer early if water reached floors or walls.</p>""",
    local=("Replacements are common in older parts of town, such as <a href=\"/locations/old-town-south-scottsdale/\">Old Town and South Scottsdale</a>, "
           "where the water is hardest and many heaters sit in carports and garages. Larger homes in <a href=\"/locations/kierland-grayhawk-dc-ranch/\">Kierland, Grayhawk and DC Ranch</a> "
           "often have 50 to 75 gallon tanks or two heaters. In <a href=\"/locations/paradise-valley/\">Paradise Valley</a>, many owners compare tankless and heat pump options when a tank fails."),
    cta3=("Ready to replace your water heater?", "Call to be connected with a local provider for sizing and a written estimate."),
    faqs=[
        ("How long does a water heater replacement take?",
         "A like-for-like tank swap in an easy-to-reach garage often takes a few hours. Moving the heater, changing fuel or switching to tankless or heat pump takes longer because of gas, venting, electrical or condensate work."),
        ("Do I need a permit to replace a water heater in Scottsdale?",
         "Yes. The City of Scottsdale requires a permit for water heater replacement, gas or electric. The homeowner or a licensed contractor can pull it, and the inspection card should stay near the heater."),
        ("Should I replace a gas water heater with the same size?",
         "Not always. Size by your household's busiest hour of hot water use and the heater's first-hour rating. A home that added bathrooms or people may need a larger heater, and a smaller household may need less."),
        ("Can I switch from gas to electric or to a heat pump?",
         'Yes, but the change may need a new 240-volt circuit and, for a heat pump, enough airflow and a condensate drain. SRP electric customers can apply for SRP\'s heat pump water heater rebate. See <a href="/services/heat-pump-water-heater/">heat pump water heater installation</a>.'),
        ("Does a new water heater need an expansion tank?",
         'Many do. When a home has a check valve or pressure regulator, heated water has nowhere to expand, so pressure rises. An expansion tank absorbs that extra volume and protects the relief valve and fixtures. See <a href="/services/expansion-tank-relief-valve/">expansion tanks and relief valves</a>.'),
        ("What happens to the old water heater?",
         "It is drained, disconnected and hauled away by the installer, usually for metal recycling. Confirm that haul-away is listed on the written estimate."),
        ("How long will a new water heater last in Scottsdale?",
         "The city's handout cites about 12 years for an average tank and says good maintenance can extend that. Flushing every six months and checking the anode rod every 3 to 4 years help a lot in Scottsdale's hard water."),
    ],
    sources=[SRC_HANDOUT, SRC_PERMIT, SRC_PERMIT2, SRC_HARD, SRC_DOE_SIZE, SRC_DOE_STORAGE, SRC_ROC, SRC_R4, SRC_SRP],
    related=["tankless-water-heater-installation", "heat-pump-water-heater", "expansion-tank-relief-valve"],
    guides=["water-heater-replacement-cost-factors", "scottsdale-water-heater-permit", "what-size-water-heater"],
    service_type="Water heater replacement and installation",
    about_thing=("Water heating", "https://en.wikipedia.org/wiki/Water_heating"),
    mentions=[("Scottsdale, Arizona", "https://en.wikipedia.org/wiki/Scottsdale,_Arizona"),
              ("Storage water heater", "https://en.wikipedia.org/wiki/Storage_water_heater"),
              ("Relief valve", "https://en.wikipedia.org/wiki/Relief_valve")],
))

# ---------------------------------------------------------------- 2. Tankless installation
PAGES.append(dict(
    slug="tankless-water-heater-installation",
    short="Tankless water heater installation",
    title="Tankless Water Heater Installation Scottsdale, AZ",
    desc=(f"Tankless water heater installation in Scottsdale, AZ: sizing by flow rate, gas line and venting, "
          f"hard-water protection and permits. Call {PHONE_DISPLAY}."),
    h1="Tankless Water Heater Installation in Scottsdale, AZ",
    lead=("A tankless heater can supply hot water without running out and frees up garage space, but it has to be "
          "sized, piped, vented and protected from Scottsdale's hard water. One call connects you with an independent local provider."),
    chips=["Gas & electric tankless", "Tank-to-tankless conversions", "Indoor & outdoor units", "Independent local providers"],
    quick=("Tankless water heater installation in Scottsdale means sizing the unit by flow rate and temperature rise, "
           "confirming the gas line or electrical service can carry the load, installing the right venting, and adding "
           "isolation valves so the heat exchanger can be descaled. With water at 16 to 25 grains per gallon in "
           "Scottsdale, scale protection is part of the job."),
    included_h="What a tankless installation usually includes",
    included=[
        "Sizing by peak flow rate (GPM) and the temperature rise your home needs",
        "Checking gas line size and meter capacity, or electrical service and breaker space for electric units",
        "Choosing an indoor or outdoor unit and the mounting location",
        "Venting: PVC for condensing units, or the manufacturer's stainless vent for non-condensing units",
        "A condensate drain, with a neutralizer where required, for condensing units",
        "Isolation valve kit with service ports for flushing and descaling",
        "Inlet water filter and, often, a scale-control filter or softener connection",
        "A new pressure relief valve and discharge line",
        "Removing and hauling away the old tank and capping any unused vent",
        "The City of Scottsdale permit, start-up, gas leak check and temperature setting",
    ],
    table_h="Is tankless the right fit for your home?",
    table={"head": ["Your situation", "Why it matters", "What it points to"],
           "rows": [
               ["Hot water runs out during back-to-back showers", "Tankless heats water as it flows instead of storing it", "Good fit when sized correctly"],
               ["Garage or closet space is tight", "A wall-mounted unit frees floor space", "Good fit"],
               ["Several showers run at once in a large home", "Flow demand may exceed one unit", "Larger unit, two units, or a tank"],
               ["Small gas line from an older tank", "Tankless burners use far more gas per hour than most tanks", "Gas line upgrade may be needed"],
               ["Long wait for hot water at far taps", "Tankless does not shorten the pipe run", 'Add a <a href="/services/hot-water-recirculation-pump/">recirculation option</a>'],
               ["No plan for water treatment", "Scale builds in the heat exchanger in hard water", "Plan descaling or scale control"],
           ]},
    cta1=("Thinking about going tankless?", "Call to reach a local provider who can size a unit for your Scottsdale home."),
    process_h="How a tankless installation works",
    process=[
        ("Load and flow check", "The provider counts fixtures and showers that run at the same time and estimates peak flow in gallons per minute."),
        ("Gas or electric check", "The gas line size, length and meter are checked against the unit's BTU input, or the electrical panel against the unit's amperage."),
        ("Location and venting plan", "The unit is placed on an outside wall or in the garage, with a vent route that meets the manufacturer's limits."),
        ("Written estimate and permit", "You get the model, the gas, venting and electrical work, the scale protection and the permit in writing."),
        ("Removal and mounting", "The old tank is drained and removed, and the new unit is mounted with isolation valves."),
        ("Piping, gas and venting", "Water, gas and vent connections are made, plus the condensate line on condensing units."),
        ("Start-up", "The unit is purged, tested for gas leaks and set to the right temperature."),
    ],
    sections=[
        ("Sizing a tankless heater: flow rate and temperature rise",
         """<p>Tankless units are rated by how many <strong>gallons per minute (GPM)</strong> they can heat at a given <strong>temperature rise</strong>, the difference between the incoming water and the temperature you want at the tap. The U.S. Department of Energy notes that a tankless heater's output depends on both, and that running several fixtures at once can exceed what one unit can supply.</p>
<p>To size a unit, add the flow of the fixtures you use at the same time, such as two showers and a kitchen faucet. Then check that number against the unit's GPM chart at your temperature rise. Scottsdale's incoming water is warm much of the year, which helps, but sizing should cover winter mornings when incoming water is coolest. Gas units are rated in <strong>BTU per hour</strong>; whole-house models are often near 199,000 BTU input, which is why the gas line matters.</p>"""),
        ("Gas lines, venting and electrical service",
         """<p>A typical tank heater uses a fraction of the gas a whole-house tankless unit needs at full fire. An older 1/2-inch line sized for a tank may not deliver enough gas over a long run. The provider should size the line from the meter using the unit's input rating and the pipe length, and may need to confirm meter capacity with Southwest Gas.</p>
<p><strong>Condensing</strong> tankless units recover heat from the exhaust and vent through PVC or polypropylene, but they produce acidic condensate that needs a drain and often a neutralizer. <strong>Non-condensing</strong> units need the manufacturer's stainless steel or special vent. The old tank's metal vent cannot simply be reused. Outdoor models skip indoor venting and are common in the Valley's mild climate.</p>
<p>Electric whole-house tankless units draw a lot of current, often needing more than one large dedicated circuit. Check panel capacity before choosing one.</p>"""),
        ("Protecting a tankless heater from Scottsdale's hard water",
         """<p>Hard water is the main enemy of tankless heaters. When water is heated quickly in a small heat exchanger, calcium and magnesium leave scale on the inside walls, cutting efficiency and triggering scale or overheat error codes. The City of Scottsdale measures hardness at 22 to 25 grains per gallon south of Indian School Road, 20 to 22 between Indian School and Chaparral Road, and 16 to 18 north of Chaparral.</p>
<ul class="checks">
<li><strong>Isolation valves:</strong> a valve kit with service ports lets a provider circulate descaling solution through the unit.</li>
<li><strong>Scheduled descaling:</strong> plan on a <a href="/services/water-heater-flush-descaling/">tankless descaling</a> at least once a year in Scottsdale; check the manufacturer's schedule.</li>
<li><strong>Scale control:</strong> a softener or a scale-reducing filter upstream slows buildup; some manufacturers set water-quality limits for warranty coverage.</li>
<li><strong>Inlet filter:</strong> the small screen at the cold inlet should be cleaned during service.</li>
</ul>"""),
        ("Recirculation and the cold-water sandwich",
         """<p>Tankless units do not make far taps get hot faster. In large homes, some models include a built-in recirculation pump, or a separate pump or crossover valve can be added. Another quirk is the <strong>cold-water sandwich</strong>: a short burst of cooler water when a tap is turned off and on quickly, while the burner relights. Recirculation and units with a small internal buffer tank reduce it. See <a href="/services/hot-water-recirculation-pump/">hot water recirculation pump installation</a>.</p>"""),
    ],
    cta2=("Need help sizing a tankless unit?", "Call to be connected with a local provider who can check your gas line and flow needs."),
    cost_h="What affects tankless installation cost",
    cost_intro="Tankless installations vary more than tank swaps because of the gas, venting and electrical work. These factors move the price most:",
    cost=[
        ("Unit size and type", "flow rate, condensing or non-condensing, indoor or outdoor, built-in recirculation."),
        ("Gas line upgrade", "a larger line from the meter, or a meter upgrade through the utility."),
        ("Venting", "new PVC or stainless vent, roof or wall penetration, and capping the old vent."),
        ("Electrical", "a power outlet for gas units, or large dedicated circuits for electric units."),
        ("Water treatment", "softener, scale-control filter and isolation valves."),
        ("Location change", "moving from the old tank spot to an outside wall."),
        ("Permit and removal", "the City of Scottsdale permit and haul-away of the old tank."),
    ],
    diy_h="DIY or call a provider?",
    diy={"ok": ["Counting fixtures that run at the same time", "Finding your gas meter and noting the line size at the old heater",
                "Checking panel space for an electric unit", "Asking your HOA about exterior wall-mounted units"],
         "pro": ["Gas line sizing or any gas piping", "Venting through a wall or roof", "New electrical circuits",
                 "Permit, start-up and gas leak testing", "Choosing scale protection that keeps the warranty valid"]},
    legal="""<p>A tank-to-tankless conversion is a water heater replacement under the City of Scottsdale's permit rules, and gas piping or electrical changes may need their own review. Ask the provider which permits apply.</p>
<p>Gas piping work falls within Arizona ROC plumbing licenses (residential R-37 and R-37R, including the R-37R gas piping specialty, or dual CR-37). Check the license on the ROC website. Tankless manufacturer warranties often depend on professional installation and on water quality and maintenance. Read the warranty terms before you buy.</p>""",
    local=("Tankless conversions are popular in newer, larger homes in <a href=\"/locations/kierland-grayhawk-dc-ranch/\">Kierland, Grayhawk and DC Ranch</a> "
           "and in <a href=\"/locations/north-scottsdale-troon-pinnacle-peak/\">North Scottsdale</a>, where water is a little softer, at 16 to 18 grains per gallon. "
           "In <a href=\"/locations/old-town-south-scottsdale/\">South Scottsdale</a>, where hardness reaches 22 to 25 grains, scale control matters even more. "
           "Owners in <a href=\"/locations/paradise-valley/\">Paradise Valley</a> often pair tankless with recirculation."),
    cta3=("Ready to go tankless?", "Call to reach a local provider for sizing, gas line checks and a written estimate."),
    faqs=[
        ("Is a tankless water heater worth it in Scottsdale?",
         "It can be when your household runs out of hot water, wants more garage space, or plans to stay in the home long enough to benefit from the longer life and lower standby energy use. The trade-offs are higher upfront cost, possible gas line and venting work, and regular descaling in hard water."),
        ("How often does a tankless heater need descaling in Scottsdale?",
         'Plan on at least once a year in Scottsdale\'s hard water, and check the manufacturer\'s schedule. Homes with very hard water south of Indian School Road may need it more often unless a softener or scale filter is installed. See <a href="/services/water-heater-flush-descaling/">tankless descaling</a>.'),
        ("Will I need a bigger gas line?",
         "Often, yes, when converting from a tank. Whole-house tankless units can draw close to 200,000 BTU per hour at full fire, and a 1/2-inch line sized for a tank may not carry that over a long run. A provider sizes the line from the meter."),
        ("Can a tankless heater go outside?",
         "Many models are made for outdoor mounting, which avoids indoor venting. Outdoor units are common in the Phoenix area. HOA rules may limit where equipment can be mounted, so check before choosing a spot."),
        ("Does tankless give unlimited hot water?",
         "It supplies hot water continuously as long as demand stays within the unit's flow rate. If several showers and appliances run at once, the flow can exceed what one unit heats, and the water cools. Correct sizing prevents that."),
        ("Do I need a permit for a tankless conversion?",
         "Yes. The City of Scottsdale requires a permit for water heater replacement, and a conversion counts. Gas line or electrical changes may need added review."),
    ],
    sources=[SRC_DOE_TANKLESS, SRC_DOE_SIZE, SRC_HARD, SRC_HANDOUT, SRC_PERMIT, SRC_ROC, SRC_R4, SRC_SWGAS],
    related=["tankless-water-heater-repair", "water-heater-flush-descaling", "hot-water-recirculation-pump"],
    guides=["tankless-vs-tank-water-heater", "scottsdale-hard-water-water-heaters", "what-size-water-heater"],
    service_type="Tankless water heater installation",
    about_thing=("Tankless water heating", "https://en.wikipedia.org/wiki/Tankless_water_heating"),
    mentions=[("Scottsdale, Arizona", "https://en.wikipedia.org/wiki/Scottsdale,_Arizona"),
              ("Hard water", "https://en.wikipedia.org/wiki/Hard_water"),
              ("Condensing boiler", "https://en.wikipedia.org/wiki/Condensing_boiler")],
))

# ---------------------------------------------------------------- 3. Tankless repair
PAGES.append(dict(
    slug="tankless-water-heater-repair",
    short="Tankless water heater repair",
    title="Tankless Water Heater Repair in Scottsdale, AZ",
    desc=(f"Tankless water heater repair in Scottsdale, AZ: error codes, ignition failure, scale, flow sensors "
          f"and cold-water bursts. Call {PHONE_DISPLAY}."),
    h1="Tankless Water Heater Repair in Scottsdale, AZ",
    lead=("An error code, a unit that will not fire, or water that goes hot and cold usually has a specific cause. "
          "One call connects you with an independent local provider who works on tankless units."),
    chips=["Gas & electric tankless", "Error codes & no ignition", "Scale & overheating", "Independent local providers"],
    quick=("Tankless water heater repair in Scottsdale usually starts with the error code on the display and a check for scale. "
           "In water that measures 16 to 25 grains per gallon, scale in the heat exchanger is a leading cause of overheating "
           "codes, weak flow and fluctuating temperature. Ignition, flame sensor, flow sensor, venting and gas supply faults are "
           "the other common causes."),
    included_h="What tankless repair usually covers",
    included=[
        "Reading and logging the error code history from the controller",
        "Checking gas supply pressure, the gas valve and the meter's capacity",
        "Testing the igniter, flame rod (flame sensor) and burner",
        "Checking the flow sensor and the minimum flow needed to fire the unit",
        "Cleaning the cold-water inlet filter screen",
        "Inspecting the heat exchanger for scale and descaling if needed",
        "Checking venting, the air intake and the condensate trap on condensing units",
        "Testing the fan, the control board and wiring connections",
        "Checking mixing valves or crossovers that can send cold water into hot lines",
    ],
    table_h="Common tankless problems and likely causes",
    table={"head": ["Symptom", "Likely causes", "Typical fix"],
           "rows": [
               ["Unit will not fire, ignition error", "No gas or low gas pressure, failed igniter, dirty flame rod, venting blockage", "Restore gas, clean or replace parts, clear vent"],
               ["Scale or overheating code (for example Rinnai \"LC\")", "Scale on the heat exchanger", '<a href="/services/water-heater-flush-descaling/">Descale</a> and add scale protection'],
               ["Hot, then cold, then hot", "Flow below the unit's minimum, cold-water sandwich, mixing valve crossover", "Clean filters, adjust flow, fix crossover"],
               ["Weak hot water flow", "Clogged inlet filter, scaled heat exchanger, undersized unit", "Clean filter, descale, review sizing"],
               ["Water never gets hot enough", "Demand above the unit's flow rate, scale, gas supply too small", "Reduce demand, descale, upsize gas line"],
               ["Unit shuts off mid-shower", "Flame failure, overheating, vent or condensate blockage", "Clean flame rod, descale, clear vent or condensate trap"],
               ["Water leaking from the unit", "Failed heat exchanger, fitting or relief valve", '<a href="/services/water-heater-leak-repair/">Leak repair</a> or replacement'],
               ["Display dark", "No power, tripped breaker or GFCI, failed control board", "Restore power, test board"],
           ]},
    cta1=("Tankless unit showing an error code?", "Call to reach a local provider who can read the code and test the unit."),
    process_h="How tankless repair works",
    process=[
        ("Error code and history", "The provider reads the current code and the stored history, which narrows the fault quickly."),
        ("Gas and power check", "Gas pressure is measured at the unit, and power, fuses and breakers are checked."),
        ("Combustion check", "The igniter, flame rod, burner, fan and venting are inspected and tested."),
        ("Water side check", "The inlet filter is cleaned, flow is measured, and the heat exchanger is checked for scale."),
        ("Repair or descale", "Failed parts are replaced, or the unit is descaled through its isolation valves."),
        ("Test run", "The unit is run at low and high flow to confirm stable temperature and no codes."),
    ],
    sections=[
        ("Error codes: what they tell you",
         """<p>Every tankless brand uses its own codes, so the first step is the code number and the model's manual. Rinnai, Navien, Noritz, Rheem and Takagi units all store a history of recent codes. Codes usually point to one of a few systems: ignition and flame, gas supply, venting and air, water flow, overheating, or scale. Some brands show a dedicated scale or maintenance code, such as Rinnai's "LC," when the heat exchanger needs descaling.</p>
<p>Resetting a code by turning the unit off and on can clear it briefly, but a code that comes back means the cause is still there. Write down the code before calling, and note what was running when it appeared.</p>"""),
        ("Why hard water causes most Scottsdale tankless calls",
         """<p>A tankless heat exchanger heats water quickly in narrow passages. Hard water leaves calcium carbonate scale there, which insulates the metal, raises its temperature and restricts flow. The unit then shows overheating codes, delivers less hot water or cycles on and off. The City of Scottsdale measures hardness from 16 to 25 grains per gallon depending on the area, so scale is a common cause.</p>
<p>Descaling usually restores performance if the exchanger has not been damaged. Without a softener or scale-control filter, plan on descaling at least once a year. See <a href="/services/water-heater-flush-descaling/">water heater flush and tankless descaling</a>.</p>"""),
        ("Minimum flow and the cold-water sandwich",
         """<p>A tankless unit fires only when water flows above a minimum rate, often about half a gallon per minute, depending on the model. A low-flow showerhead, a nearly closed faucet or a clogged aerator can drop below it, so the burner shuts off and the water turns cold. A <strong>cold-water sandwich</strong> is different: a short slug of cooler water after a tap is turned off and back on, while the burner relights. A recirculation setup or a unit with a small buffer tank reduces it.</p>
<p>A <strong>crossover</strong> is when cold water leaks into the hot line through a faulty single-handle mixing valve or recirculation valve. It can make the unit see too little flow. A provider can find it by closing valves one at a time.</p>"""),
        ("Repair or replace a tankless unit?",
         """<p>Most tankless parts can be replaced: igniters, flame rods, flow sensors, fans, gas valves and control boards. A leaking or cracked heat exchanger is the expensive part, and on an older unit it often makes replacement the better value. Check the manufacturer's heat exchanger warranty first, since it is usually longer than the parts warranty. See <a href="/services/tankless-water-heater-installation/">tankless water heater installation</a> if replacement makes sense.</p>"""),
    ],
    cta2=("Hot water keeps going cold?", "Call to be connected with a provider who can test flow, scale and ignition."),
    cost_h="What affects tankless repair cost",
    cost_intro="The cost depends on the fault, the part and the brand. These factors usually move it:",
    cost=[
        ("The failed part", "a flame rod or inlet filter is minor; a control board, fan or gas valve costs more; a heat exchanger costs most."),
        ("Brand and model", "parts availability and price vary by manufacturer."),
        ("Descaling", "whether the unit needs a full descale through its service valves."),
        ("Venting or gas work", "clearing or correcting venting, or fixing low gas supply."),
        ("Warranty coverage", "some parts or heat exchangers may still be covered by the manufacturer."),
    ],
    diy_h="DIY or call a provider?",
    diy={"ok": ["Writing down the error code and the model number", "Checking that the gas valve is open and the breaker or outlet has power",
                "Cleaning faucet aerators and showerheads", "Resetting the unit once, per the manual"],
         "pro": ["The same code returns after a reset", "Any gas valve, burner or venting problem", "Descaling if the unit has no isolation valves",
                 "Opening the unit's cover to reach the control board or sensors", "You smell gas or exhaust"]},
    legal="""<p>Tankless repairs that involve gas piping, venting or replacement fall under Arizona ROC plumbing licenses (R-37, R-37R or CR-37). Check the license on the ROC website. Replacing a tankless unit with a new one is a water heater replacement under City of Scottsdale permit rules.</p>
<p>Tankless warranties often require professional service and proof of maintenance, and may exclude scale damage when water exceeds the manufacturer's hardness limits. Keep descaling receipts.</p>""",
    local=("Tankless units are common in newer homes in <a href=\"/locations/kierland-grayhawk-dc-ranch/\">Kierland, Grayhawk and DC Ranch</a> and "
           "<a href=\"/locations/north-scottsdale-troon-pinnacle-peak/\">North Scottsdale</a>. In <a href=\"/locations/mccormick-ranch-gainey-ranch-scottsdale-ranch/\">McCormick Ranch and Gainey Ranch</a>, "
           "many owners converted from tanks and the units are now old enough to need regular descaling. Nearby <a href=\"/locations/fountain-hills/\">Fountain Hills</a> has its own water provider and hardness."),
    cta3=("Need your tankless heater checked?", "Call to reach a local provider who services tankless units in Scottsdale."),
    faqs=[
        ("Why does my tankless water heater keep showing an error code?",
         "A code that returns after a reset points to a real fault, such as low gas pressure, a dirty flame rod, a vent blockage, low flow or scale in the heat exchanger. Note the code and model number, and check the manual for what it means."),
        ("Why does my tankless water go hot and cold?",
         "Common causes are flow below the unit's minimum, a cold-water sandwich after quick on-and-off use, a mixing valve crossover or scale. Cleaning aerators and the inlet filter, descaling and fixing crossovers usually solve it."),
        ("Can I descale a tankless water heater myself?",
         "If the unit has isolation valves with service ports, many homeowners can, using a small pump, hoses and descaling solution or white vinegar, following the manual. Without those valves, or if you are not comfortable with gas and electrical shutoffs, have a provider do it."),
        ("How long do tankless water heaters last?",
         "Tankless units often last longer than tanks, but scale shortens their life. Regular descaling and water treatment matter more in Scottsdale than in soft-water areas."),
        ("Is it worth repairing an old tankless unit?",
         "Usually yes for parts like igniters, sensors and fans. A failed heat exchanger on an older unit is often the point where replacement makes more sense, unless the heat exchanger warranty still applies."),
        ("What should I do if I smell gas near my tankless heater?",
         "Leave the house, avoid switches and flames, and call Southwest Gas or 911 from outside. Do not try to restart the unit."),
    ],
    sources=[SRC_DOE_TANKLESS, SRC_HARD, SRC_HANDOUT, SRC_ROC, SRC_R4, SRC_SWGAS],
    related=["tankless-water-heater-installation", "water-heater-flush-descaling", "gas-water-heater-repair"],
    guides=["scottsdale-hard-water-water-heaters", "tankless-vs-tank-water-heater", "hot-water-recirculation-wait-time"],
    service_type="Tankless water heater repair",
    about_thing=("Tankless water heating", "https://en.wikipedia.org/wiki/Tankless_water_heating"),
    mentions=[("Scottsdale, Arizona", "https://en.wikipedia.org/wiki/Scottsdale,_Arizona"),
              ("Hard water", "https://en.wikipedia.org/wiki/Hard_water"),
              ("Heat exchanger", "https://en.wikipedia.org/wiki/Heat_exchanger")],
))

# ---------------------------------------------------------------- 4. Flush & descaling
PAGES.append(dict(
    slug="water-heater-flush-descaling",
    short="Water heater flush",
    title="Water Heater Flush & Descaling in Scottsdale, AZ",
    desc=(f"Water heater flushing and tankless descaling in Scottsdale, AZ. Clear hard-water sediment and scale, "
          f"check the anode rod. Call {PHONE_DISPLAY}."),
    h1="Water Heater Flush & Tankless Descaling in Scottsdale, AZ",
    lead=("Scottsdale's hard water leaves sediment in tanks and scale in tankless units. Regular flushing, descaling "
          "and anode rod checks keep heaters quieter, more efficient and longer-lived. One call connects you with an independent local provider."),
    chips=["Tank flushing", "Tankless descaling", "Anode rod checks", "Independent local providers"],
    quick=("A water heater flush in Scottsdale drains the sediment that hard water leaves on the bottom of a tank. "
           "The City of Scottsdale's handout recommends draining at least 5 gallons every six months in high-mineral "
           "areas, and replacing the anode rod every 3 to 4 years. Tankless units need descaling: circulating a "
           "descaling solution through the heat exchanger, usually at least once a year in Scottsdale."),
    included_h="What water heater maintenance usually includes",
    included=[
        "Turning off the gas or power and the cold-water supply",
        "Draining and flushing the tank until the water runs clear",
        "Replacing a plastic drain valve with a brass ball valve where it helps drainage",
        "Checking and, if needed, replacing the anode rod",
        "Testing the temperature and pressure (T&amp;P) relief valve",
        "Checking the dip tube, the burner or elements, and the venting",
        "For tankless units: closing the isolation valves and circulating descaler through the heat exchanger",
        "Cleaning the tankless inlet filter and checking the condensate trap",
        "Checking water pressure and the expansion tank",
        "Setting the temperature to about 120 to 125 degrees Fahrenheit",
    ],
    table_h="Signs your water heater needs a flush or descaling",
    table={"head": ["What you notice", "What it means", "What helps"],
           "rows": [
               ["Popping, rumbling or crackling", "Water trapped under sediment boils in bursts", "Tank flush"],
               ["Hot water runs out faster", "Sediment takes up tank volume or buries the lower element", "Tank flush, element check"],
               ["Gritty or sandy bits at faucets", "Sediment or a broken dip tube", "Flush and dip tube check"],
               ["Rotten-egg smell from hot water", "Bacteria reacting with a magnesium anode", "Flush and an aluminum or powered anode"],
               ["Tankless scale or overheating code", "Scale on the heat exchanger", "Tankless descaling"],
               ["Tankless hot water flow drops", "Scale or a clogged inlet filter", "Descale and clean the filter"],
               ["Higher gas or electric bills", "Sediment and scale insulate the heating surface", "Flush or descale"],
           ]},
    cta1=("Tank making popping noises?", "Call to reach a local provider who can flush the tank and check the anode rod."),
    process_h="How a tank flush and a tankless descale work",
    process=[
        ("Shut down safely", "The gas is set to pilot or off, or the breaker is turned off, and the cold-water supply is closed."),
        ("Drain the tank", "A hose is connected to the drain valve and run outside, and the tank is drained with a hot tap open to let air in."),
        ("Flush", "The cold supply is opened in short bursts to stir and push out sediment until the water runs clear."),
        ("Check the anode", "The anode rod is pulled and checked; one worn to the core wire is replaced."),
        ("Refill and restart", "The tank is refilled with a hot tap open to bleed air, then the gas or power is turned back on."),
        ("Tankless descale", "With power off, isolation valves are closed and a pump circulates descaler through the heat exchanger, usually for about an hour, then the unit is rinsed."),
        ("Final checks", "The relief valve, connections and temperature setting are checked."),
    ],
    sections=[
        ("Why Scottsdale water heaters need more maintenance",
         """<p>The City of Scottsdale publishes hardness by area: about 22 to 25 grains per gallon south of Indian School Road, 20 to 22 from Indian School to Chaparral Road, and 16 to 18 north of Chaparral. Hardness is calcium and magnesium dissolved in the water. When water is heated, part of that mineral load settles out as sediment in a tank or forms scale in a tankless heat exchanger.</p>
<p>Sediment insulates the bottom of a gas tank, so the burner runs longer and the steel overheats. In an electric tank it can bury the lower element. The city's handout recommends draining at least 5 gallons every six months in high-mineral areas, and notes that regular maintenance can help a heater last well past the average.</p>"""),
        ("The anode rod: the part that protects the tank",
         """<p>A steel tank is lined with glass, but small gaps in the lining would rust without the <strong>anode rod</strong>, a metal rod that corrodes in place of the tank. Once it is used up, the tank starts to corrode. The City of Scottsdale's handout suggests replacing the anode every 3 to 4 years, and sooner if the water is softened, since softened water wears anodes faster.</p>
<ul class="checks">
<li><strong>Magnesium anodes</strong> are common on new heaters but can react with bacteria to cause a rotten-egg smell.</li>
<li><strong>Aluminum or aluminum-zinc anodes</strong> are often used to reduce that smell, as the city's handout notes.</li>
<li><strong>Powered anodes</strong> use a small electrical current, do not wear away, and are another fix for odor.</li>
</ul>
<p>More on odor in <a href="/blog/hot-water-smells-like-rotten-eggs/">why hot water smells like rotten eggs</a>.</p>"""),
        ("Tankless descaling in hard water",
         """<p>Tankless heaters do not collect sediment the way tanks do, but scale builds inside their heat exchangers. Descaling uses the <strong>isolation valves</strong> on the hot and cold lines: the valves are closed, hoses are connected to the service ports, and a small pump circulates a descaling solution or food-grade white vinegar through the unit. The unit is then rinsed with clean water and returned to service. The inlet filter screen is cleaned at the same time.</p>
<p>In Scottsdale, plan on descaling at least once a year without water treatment, and follow the manufacturer's schedule. Units that show scale codes, weak flow or fluctuating temperature are overdue. See <a href="/services/tankless-water-heater-repair/">tankless water heater repair</a> for codes that do not clear after descaling.</p>"""),
        ("Softeners, scale filters and water heater life",
         """<p>Water treatment slows the problem at its source. A <strong>water softener</strong> swaps hardness minerals for sodium or potassium and greatly reduces sediment and scale, though it wears anode rods faster. <strong>Scale-control filters</strong> and salt-free conditioners do not remove minerals but change how they form scale, and many tankless owners use them. Water conditioning equipment has its own Arizona ROC license class, separate from plumbing.</p>
<p>Even with treatment, an annual check of the anode, relief valve and burner or elements is good practice.</p>"""),
    ],
    cta2=("Tankless unit due for descaling?", "Call to be connected with a provider who descales tankless heaters in Scottsdale."),
    cost_h="What affects maintenance cost",
    cost_intro="Maintenance is far less than a repair or a new heater. These factors move the price:",
    cost=[
        ("Tank or tankless", "a tank flush and a tankless descale use different equipment and time."),
        ("How much sediment", "a tank that has not been flushed in years takes longer and may clog the drain valve."),
        ("Parts", "a new anode rod, a brass drain valve or tankless isolation valves add parts cost."),
        ("Access", "attic and tight closet heaters take longer than garage heaters."),
        ("Combined service", "pairing a flush with a relief valve test or expansion tank check can save a second visit."),
    ],
    diy_h="DIY or call a provider?",
    diy={"ok": ["Draining a few gallons from a tank's drain valve into a bucket every six months, as the city suggests",
                "Testing the relief valve by lifting its lever briefly, per the manual", "Cleaning faucet aerators and showerheads with vinegar",
                "Descaling a tankless unit that has isolation valves, following the manual"],
         "pro": ["The tank has never been flushed and is 8 or more years old", "The drain valve is plastic, stuck or leaking",
                 "The anode rod is seized or there is no room above the tank to remove it", "A tankless unit has no isolation valves", "Rumbling continues after a flush"]},
    legal="""<p>Routine flushing and descaling do not need a City of Scottsdale permit. Replacing the water heater does. Work that involves gas, venting or adding valves should be done by a contractor holding an Arizona ROC plumbing license (R-37, R-37R or CR-37). Installing a softener or conditioning system falls under the ROC's water conditioning equipment class.</p>
<p>Many manufacturers recommend regular flushing in their manuals, and some tankless warranties require descaling records. Keep receipts.</p>""",
    local=("Water is hardest in <a href=\"/locations/old-town-south-scottsdale/\">Old Town and South Scottsdale</a>, at 22 to 25 grains per gallon, so tanks there need flushing most. "
           "<a href=\"/locations/mccormick-ranch-gainey-ranch-scottsdale-ranch/\">McCormick Ranch and Gainey Ranch</a> fall in the middle band. "
           "Nearby <a href=\"/locations/tempe/\">Tempe</a> and <a href=\"/locations/arcadia-phoenix/\">Arcadia</a> also have hard water from their city systems."),
    cta3=("Time for a flush?", "Call to reach a local provider for a tank flush, tankless descale or anode rod check."),
    faqs=[
        ("How often should I flush my water heater in Scottsdale?",
         "The City of Scottsdale's water heater handout recommends draining at least 5 gallons from the drain valve every six months in high-mineral areas. A full flush once a year is a common practice in hard water."),
        ("How often should a tankless water heater be descaled?",
         "At least once a year in Scottsdale without a softener or scale filter, and follow the manufacturer's schedule. Units in the hardest-water areas may need it more often."),
        ("Can flushing fix a noisy water heater?",
         "Often, if the sediment is still loose. Heavy, hardened scale on an older tank may not flush out, and the noise may continue. At that point, replacement is often the better value."),
        ("Why does my hot water smell like rotten eggs?",
         "Usually bacteria reacting with a magnesium anode rod. A flush plus an aluminum or powered anode, as the city's handout mentions, usually fixes it. Call your water provider if cold water smells too."),
        ("When should the anode rod be replaced?",
         "The City of Scottsdale suggests every 3 to 4 years, or sooner with softened water. A rod worn down to its steel core wire should be replaced."),
        ("What temperature should my water heater be set to?",
         "The City of Scottsdale suggests 120 to 125 degrees Fahrenheit. Its handout says bath and shower water should stay at or below 125 degrees to prevent scalding."),
    ],
    sources=[SRC_HARD, SRC_HANDOUT, SRC_DOE_STORAGE, SRC_DOE_TANKLESS, SRC_ROC, SRC_R4],
    related=["tankless-water-heater-repair", "water-heater-leak-repair", "water-heater-replacement"],
    guides=["scottsdale-hard-water-water-heaters", "water-heater-popping-noise", "hot-water-smells-like-rotten-eggs"],
    service_type="Water heater flushing and tankless descaling",
    about_thing=("Hard water", "https://en.wikipedia.org/wiki/Hard_water"),
    mentions=[("Scottsdale, Arizona", "https://en.wikipedia.org/wiki/Scottsdale,_Arizona"),
              ("Galvanic anode", "https://en.wikipedia.org/wiki/Galvanic_anode"),
              ("Water softening", "https://en.wikipedia.org/wiki/Water_softening")],
))

# ---------------------------------------------------------------- 5. Leak repair
PAGES.append(dict(
    slug="water-heater-leak-repair",
    short="Water heater leak repair",
    title="Water Heater Leak Repair in Scottsdale, AZ",
    desc=(f"Water heater leaking in Scottsdale, AZ? Leaks from the tank, relief valve, drain valve or fittings, "
          f"what to do first and the fix. Call {PHONE_DISPLAY}."),
    h1="Water Heater Leak Repair in Scottsdale, AZ",
    lead=("Water around a water heater can come from a loose fitting, a relief valve doing its job or a tank that has "
          "failed. The source decides the fix. One call connects you with an independent local provider."),
    chips=["Tank & tankless leaks", "Relief & drain valves", "Fittings & connectors", "Independent local providers"],
    quick=("Water heater leak repair in Scottsdale starts with finding where the water comes from. Leaks at fittings, "
           "the drain valve or the relief valve can usually be repaired. A leak from the tank body means the steel "
           "has corroded through, and the heater needs replacing. First, close the cold-water shutoff above the heater "
           "and turn off the gas or the breaker."),
    included_h="What water heater leak repair usually covers",
    included=[
        "Finding the exact source: top fittings, relief valve, drain valve, tank body or tankless unit",
        "Tightening or replacing supply connectors and dielectric nipples",
        "Replacing a leaking drain valve, often with a brass ball valve",
        "Testing and replacing a dripping temperature and pressure (T&amp;P) relief valve",
        "Measuring water pressure and checking for thermal expansion",
        "Installing or recharging an expansion tank, or replacing a failed pressure regulator",
        "Checking for condensation that looks like a leak on a new or cold-filled heater",
        "Installing a drain pan or a leak sensor with an automatic shutoff valve",
        "Confirming replacement when the tank body is leaking",
    ],
    table_h="Where the leak is and what it usually means",
    table={"head": ["Where the water is", "Likely cause", "Repair or replace?"],
           "rows": [
               ["Top of the heater, at the pipes", "Loose or corroded connectors or nipples", "Repair"],
               ["Relief valve discharge line", "High pressure, thermal expansion, overheating or a worn valve", '<a href="/services/expansion-tank-relief-valve/">Find the cause</a>, then repair'],
               ["Drain valve at the bottom", "Worn washer or a cracked plastic valve", "Repair"],
               ["Under the tank, from the body", "Tank corroded through", '<a href="/services/water-heater-replacement/">Replace</a>'],
               ["Drips inside the burner area", "Tank leak or heavy condensation", "Inspect; often replace"],
               ["Tankless unit or its valves", "Fitting, relief valve or a failed heat exchanger", '<a href="/services/tankless-water-heater-repair/">Tankless repair</a>'],
               ["Puddle only after the heater first fills", "Condensation on a cold tank", "Usually goes away as the tank warms"],
           ]},
    cta1=("Water on the floor by your heater?", "Call to reach a local provider after you close the cold-water shutoff."),
    process_h="What to do, and how a provider handles the leak",
    process=[
        ("Stop the water", "Close the cold-water shutoff valve above the heater. If you cannot find it, close the main water valve to the house."),
        ("Shut off the fuel", "Turn a gas heater's control to off, or switch off the electric heater's breaker."),
        ("Protect the area", "Move stored items, soak up water and take photos for insurance if water reached floors or walls."),
        ("Find the source", "The provider dries the area and traces the water to a fitting, valve or the tank."),
        ("Check pressure", "Water pressure and thermal expansion are measured if the relief valve was discharging."),
        ("Repair or replace", "Fittings and valves are replaced; a leaking tank body is quoted for replacement."),
    ],
    sections=[
        ("Relief valve leaks: the valve may be telling you something",
         """<p>The <strong>temperature and pressure (T&amp;P) relief valve</strong> is a safety device that opens if tank pressure or temperature gets too high. If it drips, the cause may be the valve wearing out, but it is often high water pressure or <strong>thermal expansion</strong>. When water heats it expands, and in a home with a check valve or a pressure regulator, that extra volume has nowhere to go. Pressure climbs until the relief valve opens.</p>
<p>Never cap or plug a relief valve line. The fix is to measure the pressure and add or recharge an <a href="/services/expansion-tank-relief-valve/">expansion tank</a>, replace a failed regulator, and then replace the valve if needed. The City of Scottsdale's handout requires the discharge line to be at least 3/4 inch, end outside the building 6 to 24 inches above grade, point down and drain without traps.</p>"""),
        ("Why tank bodies fail in Scottsdale",
         """<p>A water heater tank fails from the inside out. Once the anode rod is used up, the steel corrodes at gaps in the glass lining. Hard water speeds this along: sediment on the bottom causes hot spots that stress the steel. With water at 16 to 25 grains per gallon across Scottsdale, tanks that were never flushed and never had the anode changed often fail sooner than the roughly 12-year average the city's handout cites. A leak from the tank body cannot be repaired.</p>
<p>Regular <a href="/services/water-heater-flush-descaling/">flushing and anode checks</a> help the next heater last longer.</p>"""),
        ("Preventing water damage from the next leak",
         """<ul class="checks">
<li><strong>Drain pan:</strong> a pan under the heater, piped to a drain where possible, catches slow leaks, especially in closets and attics.</li>
<li><strong>Leak sensor and auto shutoff:</strong> a sensor on the floor can close a motorized valve on the cold supply when it detects water.</li>
<li><strong>Shutoff valve that works:</strong> make sure the cold-water shutoff above the heater turns freely; old gate valves often stick.</li>
<li><strong>Expansion tank and pressure check:</strong> keeps the relief valve from discharging and reduces stress on the tank.</li>
<li><strong>Age awareness:</strong> plan replacement once a tank is past 10 to 12 years instead of waiting for it to fail.</li>
</ul>"""),
    ],
    cta2=("Relief valve dripping?", "Call to be connected with a provider who can check pressure and thermal expansion."),
    cost_h="What affects leak repair cost",
    cost_intro="Most leak repairs are small, but a tank body leak means a new heater. These factors move the price:",
    cost=[
        ("Leak source", "a connector or drain valve is minor; a pressure regulator or expansion tank is more; a tank body leak means replacement."),
        ("Pressure problems", "adding an expansion tank or replacing a regulator to stop relief valve discharge."),
        ("Access", "attic and closet heaters take more time and may have more water damage."),
        ("Prevention add-ons", "drain pan, leak sensor or automatic shutoff valve."),
        ("Water damage", "drying, flooring or drywall repair is a separate cost from the plumbing repair."),
    ],
    diy_h="DIY or call a provider?",
    diy={"ok": ["Closing the cold-water shutoff and turning off the gas or breaker", "Drying the area and finding where the water starts",
                "Snugging a slightly loose drain valve cap", "Placing a bucket under a dripping relief valve line while you call"],
         "pro": ["The tank body or bottom is leaking", "The relief valve keeps discharging", "Fittings are corroded or the shutoff valve is stuck",
                 "Water reached drywall, flooring or ceilings", "The leak is from a gas heater's burner area"]},
    legal="""<p>Repairing fittings and valves does not usually need a City of Scottsdale permit, but replacing a leaking heater does. Work should be done by a contractor with an Arizona ROC plumbing license (R-37, R-37R or CR-37). Check the license on the ROC website.</p>
<p>Homeowners insurance often treats the heater itself as wear and tear, while sudden water damage from a leak may be covered depending on the policy. Report the damage promptly, take photos and keep the provider's written findings.</p>""",
    local=("Heaters in attics and interior closets, found in some older homes in <a href=\"/locations/old-town-south-scottsdale/\">South Scottsdale</a> "
           "and <a href=\"/locations/arcadia-phoenix/\">Arcadia</a>, can do the most damage when they leak, so drain pans and leak sensors pay off there. "
           "Homes with pressure regulators in <a href=\"/locations/north-scottsdale-troon-pinnacle-peak/\">North Scottsdale</a> and "
           "<a href=\"/locations/cave-creek/\">Cave Creek</a> often see relief valve drips from thermal expansion."),
    cta3=("Need a water heater leak repaired?", "Call to reach a local provider who can find the source and explain the options."),
    faqs=[
        ("Is a leaking water heater an emergency?",
         "A steady leak from the tank or a burst connector is urgent because water can spread fast. Close the cold-water shutoff, turn off the gas or breaker and call. A slow drip from the relief valve line is less urgent but should be checked soon."),
        ("Can a leaking water heater tank be repaired?",
         "No, a leak from the tank body means the steel has corroded through, and the heater must be replaced. Leaks from fittings, the drain valve or the relief valve can be repaired."),
        ("Why is my water heater relief valve dripping?",
         "Common causes are high water pressure, thermal expansion in a closed system, an overheated tank or a worn valve. A provider measures pressure and may add an expansion tank before replacing the valve. Never cap the line."),
        ("Why is there water under my new water heater?",
         "A new tank filled with cold water can sweat until it warms up. If water keeps appearing after a day, check the fittings, the drain valve and the relief valve line."),
        ("Is it safe to use hot water if the heater is leaking?",
         "Turn off the heater and the cold supply until the leak is found. Running a gas heater with water dripping into the burner area can damage controls, and an electric heater with a leak can be a shock hazard."),
        ("Does homeowners insurance cover a leaking water heater?",
         "Policies vary. Many cover sudden water damage but not the heater itself, and gradual leaks may be excluded. Read your policy and call your insurer early."),
    ],
    sources=[SRC_HANDOUT, SRC_HARD, SRC_PERMIT, SRC_DOE_STORAGE, SRC_ROC, SRC_R4],
    related=["expansion-tank-relief-valve", "water-heater-replacement", "water-heater-flush-descaling"],
    guides=["why-is-my-water-heater-leaking", "expansion-tank-relief-valve-guide", "water-heater-replacement-cost-factors"],
    service_type="Water heater leak repair",
    about_thing=("Water heating", "https://en.wikipedia.org/wiki/Water_heating"),
    mentions=[("Scottsdale, Arizona", "https://en.wikipedia.org/wiki/Scottsdale,_Arizona"),
              ("Relief valve", "https://en.wikipedia.org/wiki/Relief_valve"),
              ("Thermal expansion", "https://en.wikipedia.org/wiki/Thermal_expansion")],
))
