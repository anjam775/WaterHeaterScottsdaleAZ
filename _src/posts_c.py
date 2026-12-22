"""Build 4, Part C: four blog posts (Blog Post Criteria doc)."""
from posts_a import (S_HANDOUT, S_HARD, S_PERMIT, S_ROC, S_DOE_STORAGE, S_DOE_TANKLESS, S_DOE_SIZE,  # noqa: F401
                     S_DOE_HP, S_SRP, W_WH, W_SCOTTS, W_HARD, W_TANKLESS, W_RELIEF)

S_NYSERDA = ("NYSERDA – All About Heat Pump Water Heaters", "https://www.nyserda.ny.gov/Featured-Stories/All-About-Heat-Pump-Water-Heaters")
S_AOS_SIZE = ("A. O. Smith – What Size Water Heater Do I Need?", "https://www.hotwater.com/info-center/what-size-water-heater-do-I-need.html")
S_EPA_HW = ("U.S. EPA WaterSense – Labeled Homes: Hot Water", "https://epa.gov/watersense/watersense-labeled-homes-hot-water")
S_EPA_GUIDE = ("U.S. EPA WaterSense – Guide for Efficient Hot Water Delivery Systems",
               "https://www.epa.gov/sites/production/files/2017-02/documents/ws-specification-home-hw-distribution-guide-v1.1.pdf")
S_DOE_BA = ("U.S. Department of Energy – Building America: Zero Energy Ready Home hot water piping example",
            "https://www.energy.gov/eere/buildings/articles/building-america-technology-solutions-new-homes-zero-energy-ready-home-and")
S_DOE_PIPES = ("U.S. Department of Energy – Insulate Hot Water Pipes for Energy Savings", "https://www.energy.gov/node/612316")
S_NACHI = ("InterNACHI – Water Heater Expansion Tanks", "https://www.nachi.org/water-heater-expansion-tanks.htm")

POSTS = []

# ===================================================================== 9. What size water heater
POSTS.append(dict(
    slug="what-size-water-heater",
    category="Buying & Replacement",
    title="What Size Water Heater Do I Need? Sizing Guide",
    desc="What size water heater do I need? How to size a tank by first-hour rating and a tankless unit by flow rate, with peak-hour examples for Scottsdale homes.",
    h1="What Size Water Heater Do I Need? Tank and Tankless Sizing",
    crumb="Water Heater Sizing",
    card="How to size a tank by first-hour rating and a tankless unit by flow rate, with worked examples.",
    alt="What size water heater do I need guide graphic",
    short_answer=("What size water heater do you need? For a tank, match its first-hour rating to your household's busiest hour of hot "
                  "water use, as the U.S. Department of Energy recommends. For a tankless unit, add up the flow of the fixtures you run "
                  "at the same time in gallons per minute and check that the unit can deliver it at your temperature rise."),
    opening=("Picking the right size matters more than picking the biggest. Too small and you run out of hot water; too large and you "
             "pay more to buy it and keep it hot. Scottsdale Heater Pros can connect you with a local provider for "
             f'<a href="/services/water-heater-replacement/">water heater replacement and sizing in Scottsdale</a>. '
             "This guide shows how sizing works for tank and tankless heaters, with simple examples."),
    sections=[
        ("What size water heater do I need? How sizing works",
         """<p>Tanks and tankless heaters are sized differently:</p>
<div class="tablewrap"><table><thead><tr><th scope="col">Type</th><th scope="col">Sized by</th><th scope="col">Where to find it</th></tr></thead><tbody>
<tr><td>Storage tank (gas, electric or heat pump)</td><td>First-hour rating (FHR): gallons of hot water delivered in one hour, starting full</td><td>The EnergyGuide label, top left, as "Capacity (first hour rating)"</td></tr>
<tr><td>Tankless (on-demand)</td><td>Flow rate in gallons per minute (GPM) at a given temperature rise</td><td>The manufacturer's flow chart</td></tr>
</tbody></table></div>
<p>The U.S. Department of Energy says the first-hour rating depends on tank capacity, the heat source and the size of the burner or element, and that it is the right number for sizing tanks, including heat pump models.</p>"""),
        ("How to size a tank water heater",
         """<p>The Department of Energy's method is to estimate your <strong>peak-hour demand</strong>, the most hot water your home uses in its busiest hour, and choose a tank with a first-hour rating close to that number.</p>
<ol class="steps">
<li><strong>Pick your busiest hour.</strong> For many homes it is weekday mornings.</li>
<li><strong>List what runs in that hour:</strong> showers, a dishwasher, laundry, a bath.</li>
<li><strong>Add up the gallons.</strong> NYSERDA, New York's energy agency, uses about 20 gallons per shower, 7 to 13 gallons for a clothes washer and 4 to 7 gallons for a dishwasher.</li>
<li><strong>Match the first-hour rating.</strong> Choose a model whose FHR is at or slightly above your total.</li>
</ol>
<p>The Department of Energy's own worksheet example totals 66 gallons, so that household would need a first-hour rating of 66 gallons or more.</p>"""),
        ("Worked example: a four-person Scottsdale household",
         """<div class="tablewrap"><table><thead><tr><th scope="col">Use in the busiest hour</th><th scope="col">Approximate hot water</th></tr></thead><tbody>
<tr><td>3 showers</td><td>about 60 gallons (about 20 each)</td></tr>
<tr><td>1 dishwasher load</td><td>about 6 gallons</td></tr>
<tr><td>Hand washing and shaving</td><td>about 4 gallons</td></tr>
<tr><td><strong>Total peak-hour demand</strong></td><td><strong>about 70 gallons</strong></td></tr>
</tbody></table></div>
<p>This household would look for a tank with a first-hour rating of about 70 gallons or more. That is often a 50-gallon gas tank with a strong burner, or a larger electric or heat pump tank, because electric models recover more slowly. Gallons on the tank alone do not tell you the answer; the first-hour rating does.</p>"""),
        ("What size tankless water heater do I need?",
         """<p>Size a tankless heater by the flow you need at once and the temperature rise.</p>
<ol class="steps">
<li><strong>List fixtures used at the same time</strong> in your busiest moment, such as two showers and a kitchen faucet.</li>
<li><strong>Add their flow rates.</strong> Check the rating stamped on showerheads and faucets; many showerheads are rated at 2.5 gallons per minute or less.</li>
<li><strong>Find your temperature rise:</strong> the target temperature, often about 120 °F, minus the coldest incoming water temperature of the year.</li>
<li><strong>Read the unit's flow chart</strong> and choose one that delivers your total GPM at that rise.</li>
</ol>
<p>The Department of Energy says tankless heaters typically deliver 2 to 5 gallons per minute, with gas units producing more than electric. A home that needs more can use a larger unit or two units connected in parallel. See <a href="/blog/tankless-vs-tank-water-heater/">tankless vs tank water heaters</a>.</p>"""),
        ("Why Scottsdale's climate helps tankless sizing",
         """<p>The bigger the temperature rise, the less flow a tankless unit can deliver. In much of the country, winter groundwater is very cold. In the Phoenix area, incoming water stays relatively warm, so the rise is smaller and the same unit can deliver more flow. Size for the coolest winter mornings anyway, since that is when demand and the rise are both highest. Ask the provider what incoming temperature they are using in the calculation.</p>"""),
        ("Is my water heater the right size?",
         """<ul class="checks">
<li><strong>Signs it is too small:</strong> hot water runs out during back-to-back showers, or you schedule laundry around showers.</li>
<li><strong>Signs it is too large:</strong> you rarely use half the tank, and the heater sits hot most of the day.</li>
<li><strong>Signs it is the heater, not the size:</strong> hot water used to last and now does not. That often means sediment, a failed lower element or a broken dip tube; see <a href="/blog/water-heater-popping-noise/">what popping and rumbling mean</a>.</li>
</ul>"""),
        ("What happens if a water heater is oversized?",
         """<p>An oversized tank costs more to buy and more to run. The Department of Energy warns that an oversized unit carries a higher purchase price and higher energy costs because of standby heat loss, the heat a tank loses while it sits. Bigger tanks are also heavier and may not fit the space or the city's clearance and elevation rules in a garage.</p>"""),
        ("Fuel, space and electrical limits",
         """<p>Size is not the only constraint. A gas tank needs proper venting and combustion air; a heat pump water heater needs about 1,000 cubic feet of air around it and a condensate drain, according to NYSERDA and the Department of Energy; an electric tank or heat pump needs a circuit matched to its rating label. In a Scottsdale garage, the city's handout requires ignition sources and elements at least 18 inches above the floor, which can affect which tank height fits. Read the <a href="/blog/heat-pump-water-heater-srp-rebate/">heat pump water heater guide</a> before upsizing an electric tank.</p>"""),
        ("Recovery rate: why a gas 50 can beat an electric 50",
         """<p>Two tanks with the same gallons can deliver very different amounts of hot water. The difference is <strong>recovery rate</strong>, how many gallons the heater can bring up to temperature in an hour. A gas burner usually heats water faster than electric elements, so a 50-gallon gas tank often has a higher first-hour rating than a 50-gallon electric tank. The City of Scottsdale's water heater handout makes the same point, noting that a gas heater brings a tank to temperature about twice as fast as an electric one. That is why the first-hour rating, which includes recovery, is the better number to compare.</p>"""),
        ("What size electric tankless water heater do I need?",
         """<p>Electric tankless units are sized the same way as gas ones, by flow and temperature rise, but they deliver less flow for the same rise, as the Department of Energy notes. Whole-house electric units also need large electrical capacity, often more than one big dedicated circuit, so check your panel before choosing one. For many homes, a small electric tankless unit works best at a single sink or a distant bathroom, while a gas tankless unit or a tank serves the rest of the house.</p>"""),
        ("Will it fit? Physical size and clearance",
         """<p>Bigger tanks are taller and wider, and heat pump water heaters are usually taller still. Before upsizing, check:</p>
<ul class="checks">
<li><strong>Height:</strong> the tank plus any stand needed to meet the 18-inch garage rule.</li>
<li><strong>Width and door clearance:</strong> closets and utility rooms often limit tank diameter.</li>
<li><strong>Service space:</strong> room to reach the drain valve, anode rod and relief valve.</li>
<li><strong>Venting:</strong> a larger gas tank may need a larger vent connector.</li>
<li><strong>Air space:</strong> about 1,000 cubic feet for a heat pump water heater.</li>
</ul>"""),
        ("Sizing for large homes with two heaters",
         """<p>In large or spread-out homes, one heater may not serve every wing well, however big it is. Options include two smaller tanks in different parts of the house, a tank plus a point-of-use heater at a far bathroom, or two tankless units connected in parallel. Splitting the load can also shorten the wait for hot water at far taps; see <a href="/blog/hot-water-recirculation-wait-time/">how long it takes to get hot water</a>.</p>"""),
        ("Sizing a heat pump water heater",
         """<p>Heat pump water heaters are sized by first-hour rating like any tank, but they recover more slowly in heat pump-only mode. NYSERDA warns that an undersized hybrid unit uses its resistance elements more often, which cuts the savings. Many households choose a size up from their old electric tank, or use a hybrid mode during busy hours. SRP's rebate requires a qualifying ENERGY STAR model with a UEF of 2.8 or better.</p>"""),
        ("Rule-of-thumb tank sizes by household",
         """<p>Manufacturer A. O. Smith publishes a quick guide by household size: up to 2 people, 30 to 40 gallons; 3 people, 40 to 50 gallons; 4 people, 50 to 75 gallons; and 5 people, 75 to 100 gallons. Treat this as a starting point only. Two people who take long showers and run a large tub may need more than a family of four that showers at different times. The first-hour rating method gives a better answer.</p>"""),
    ],
    cta1=("Not sure what size you need?", "Call to be connected with a provider who can size a new water heater."),
    local=('Larger homes in <a href="/locations/kierland-grayhawk-dc-ranch/">Kierland, Grayhawk and DC Ranch</a>, <a href="/locations/north-scottsdale-troon-pinnacle-peak/">North Scottsdale</a> and '
           '<a href="/locations/paradise-valley/">Paradise Valley</a> often need two heaters or a large tankless system. Remodeled homes in '
           '<a href="/locations/arcadia-phoenix/">Arcadia</a> that added bathrooms may have outgrown the original heater.'),
    related_reading=('Comparing types? Read <a href="/blog/tankless-vs-tank-water-heater/">tankless vs tank</a> and '
                     '<a href="/blog/water-heater-replacement-cost-factors/">what affects replacement cost</a>. '
                     'Long waits at far taps are a different problem; see <a href="/blog/hot-water-recirculation-wait-time/">how recirculation helps</a>.'),
    call_when="""<ul class="checks">
<li>You keep running out of hot water</li>
<li>You added bathrooms, a large tub or more people to the household</li>
<li>You are switching to tankless or heat pump and need flow or space checked</li>
<li>Your old heater is failing and you want the size checked before replacing it</li>
</ul>""",
    final_cta="Choosing the right size water heater in Scottsdale?",
    faq_h="Water heater sizing questions",
    faqs=[
        ("Is a 50-gallon water heater big enough for a family of four?",
         "Often, but it depends on the first-hour rating and your peak-hour use. A 50-gallon gas tank with a strong burner can deliver more in an hour than a 50-gallon electric tank."),
        ("What is a first-hour rating?",
         "It is the number of gallons of hot water a tank can deliver in one hour, starting full. The U.S. Department of Energy recommends using it to size tanks, and it is printed on the EnergyGuide label."),
        ("How many GPM do I need from a tankless water heater?",
         "Add the flow rates of the fixtures you use at the same time. Two showers and a faucet might need 5 to 6 gallons per minute, depending on the fixtures."),
        ("Can I replace a 40-gallon tank with a 50-gallon tank?",
         "Usually, if the space, venting and gas or electrical supply allow it. Check clearance and the 18-inch garage elevation rule in Scottsdale."),
        ("Does a bigger water heater cost more to run?",
         "Yes, generally. The Department of Energy notes that oversized tanks lose more heat while sitting, which raises energy costs."),
    ],
    sources=[S_DOE_SIZE, S_DOE_TANKLESS, S_DOE_STORAGE, S_NYSERDA, S_AOS_SIZE, S_HANDOUT],
    related_cards=["tankless-vs-tank-water-heater", "water-heater-replacement-cost-factors"],
    about=W_WH, mentions=[("Storage water heater", "https://en.wikipedia.org/wiki/Storage_water_heater"), W_TANKLESS],
    money="/services/water-heater-replacement/",
    keyword="what size water heater do i need (1,600/26)",
))

# ===================================================================== 10. Heat pump + SRP
POSTS.append(dict(
    slug="heat-pump-water-heater-srp-rebate",
    category="Efficiency & Rebates",
    title="Are Heat Pump Water Heaters Worth It in Arizona?",
    desc="Are heat pump water heaters worth it? How they work in Valley garages, pros and disadvantages, 240 vs 120 volt, and the SRP $500 rebate rules.",
    h1="Are Heat Pump Water Heaters Worth It in Scottsdale? Garages, Pros, Cons and the SRP Rebate",
    crumb="Heat Pump Water Heaters",
    card="How heat pump water heaters work in hot garages, their trade-offs and how SRP's rebate works.",
    alt="Are heat pump water heaters worth it guide graphic",
    short_answer=("Heat pump water heaters are often worth it in Scottsdale when an electric tank needs replacing. The U.S. Department "
                  "of Energy says they can be two to three times more efficient than standard electric heaters, and SRP offers a $500 rebate "
                  "for qualifying units. The trade-offs are higher upfront cost, space and airflow needs, and a condensate drain."),
    opening=("If your electric water heater is near the end of its life, a heat pump model is the upgrade most worth comparing. "
             "Warm Valley garages suit them well, with a few cautions. Scottsdale Heater Pros can connect you with a local provider for "
             f'<a href="/services/heat-pump-water-heater/">heat pump water heater installation in Scottsdale</a>. '
             "This guide explains how they work, what to watch for and how SRP's rebate works."),
    sections=[
        ("What is a heat pump water heater?",
         """<p>A heat pump water heater, sometimes called a hybrid water heater, is an electric tank that heats water by moving heat from the surrounding air instead of making heat with elements alone. A fan pulls air over an <strong>evaporator coil</strong>, a refrigerant absorbs the heat, and a <strong>compressor</strong> pushes that heat into the tank. Backup electric elements take over when demand is high or conditions are outside the heat pump's range. The Department of Energy describes it as working like a refrigerator in reverse.</p>"""),
        ("Are heat pump water heaters worth it?",
         """<p>For many all-electric homes, yes. The Department of Energy says they can be two to three times more efficient than conventional electric resistance heaters, and NYSERDA, New York's energy agency, puts the typical savings at about $200 to $550 a year when replacing a standard electric unit. They cost more upfront than a standard tank, so the payback depends on your hot water use and electricity rates. SRP's rebate shortens that payback for eligible customers.</p>
<p>They make the most sense when you are already replacing an electric tank, you have a garage or large utility space, and you plan to stay in the home for years.</p>"""),
        ("Do heat pump water heaters work in hot Arizona garages?",
         """<p>They can, with one caution. The Department of Energy says heat pump water heaters need locations that stay between 40 and 90 °F year-round and at least 1,000 cubic feet of air around them. Most Scottsdale garages easily meet the air-space rule, but summer garage temperatures often go above 90 °F. Check the operating range of the model you are considering; many switch to their electric elements when the air is too hot or too cold, which keeps hot water flowing at lower efficiency.</p>
<p>A real benefit in the Valley: the unit blows out cooler, drier air while it runs. In a hot garage, many owners welcome that.</p>"""),
        ("What are the disadvantages of a heat pump water heater?",
         """<ul class="checks">
<li><strong>Higher upfront cost</strong> than a standard electric tank.</li>
<li><strong>Space and airflow:</strong> about 1,000 cubic feet of air, so small closets may need a louvered door or ducting.</li>
<li><strong>Condensate:</strong> it removes moisture from the air and needs a drain line or a condensate pump.</li>
<li><strong>Noise:</strong> the fan and compressor make some noise, so placement away from bedrooms helps.</li>
<li><strong>Slower recovery</strong> in heat pump-only mode; hybrid modes use the elements to catch up.</li>
<li><strong>Air filter cleaning:</strong> NYSERDA notes filters need routine cleaning.</li>
<li><strong>Sizing matters:</strong> NYSERDA warns that an undersized unit uses its resistance elements more often, cutting savings.</li>
</ul>"""),
        ("Do heat pump water heaters need 240 volts?",
         """<p>Most traditional models use a 240-volt circuit, often the same supply an electric tank already has. NYSERDA notes that newer 120-volt models can plug into a standard outlet and may avoid electrical upgrades, which helps when replacing a gas heater. Confirm the voltage and circuit requirements on the model's label and with the installer before buying.</p>"""),
        ("How the SRP heat pump water heater rebate works",
         """<p>SRP's residential heat pump water heater rebate is currently $500. SRP lists these requirements:</p>
<div class="tablewrap"><table><thead><tr><th scope="col">Requirement</th><th scope="col">What SRP lists</th></tr></thead><tbody>
<tr><td>Customer</td><td>Permanent SRP residential electric customer; home with SRP electric service for more than one year</td></tr>
<tr><td>Home type</td><td>Single-family detached or attached, mobile home, apartment or condo; not new construction</td></tr>
<tr><td>Equipment</td><td>ENERGY STAR heat pump water heater with a UEF of 2.8 or better, replacing your current water heater</td></tr>
<tr><td>Installer</td><td>A contractor licensed in Arizona to install residential plumbing</td></tr>
<tr><td>Timing</td><td>Submit within six months of installation; installation by April 30, 2027 for the current program</td></tr>
<tr><td>Frequency</td><td>Once every 10 years</td></tr>
<tr><td>Inspection</td><td>SRP or its agent may inspect the unit</td></tr>
</tbody></table></div>
<p>Rebate programs change, so check SRP's page before buying. APS customers should check APS's own programs.</p>"""),
        ("Heat pump vs tank vs tankless",
         """<p>A heat pump water heater is usually the most efficient choice for an all-electric home. Gas homes compare it with a standard or high-efficiency gas tank or a gas tankless unit. Switching from gas to a heat pump can mean adding a circuit and capping the gas line, unless a 120-volt model fits. See <a href="/blog/tankless-vs-tank-water-heater/">tankless vs tank water heaters</a> and <a href="/blog/what-size-water-heater/">what size water heater you need</a>.</p>"""),
        ("Installation and maintenance tips",
         """<ol class="steps">
<li><strong>Check the space:</strong> air volume, clearance for the filter and service, and a drain for condensate.</li>
<li><strong>Get the permit:</strong> the City of Scottsdale requires a permit for water heater replacement.</li>
<li><strong>Keep rebate paperwork:</strong> SRP asks for the paid, itemized invoice and the model details.</li>
<li><strong>Clean the air filter</strong> as the manual directs.</li>
<li><strong>Flush the tank:</strong> Scottsdale's hard water still leaves sediment; see <a href="/blog/scottsdale-hard-water-water-heaters/">hard water and water heaters</a>.</li>
</ol>"""),
    ],
    cta1=("Thinking about a heat pump water heater?", "Call to reach a local provider who can check your space and rebate eligibility."),
    local=('Large garages in <a href="/locations/mccormick-ranch-gainey-ranch-scottsdale-ranch/">McCormick Ranch and Scottsdale Ranch</a> and '
           '<a href="/locations/kierland-grayhawk-dc-ranch/">Kierland, Grayhawk and DC Ranch</a> suit heat pump water heaters well. '
           'Owners in <a href="/locations/tempe/">Tempe</a> and <a href="/locations/fountain-hills/">Fountain Hills</a> should confirm whether SRP or APS supplies their electricity before counting on a rebate.'),
    related_reading=('Before you choose, read <a href="/blog/what-size-water-heater/">what size water heater you need</a> and '
                     '<a href="/blog/water-heater-replacement-cost-factors/">what affects replacement cost</a>.'),
    call_when="""<ul class="checks">
<li>Your electric tank is leaking or past 10 to 12 years</li>
<li>You want to switch from gas to a heat pump</li>
<li>You need a condensate drain or a new circuit</li>
<li>You want help with SRP rebate paperwork</li>
</ul>""",
    final_cta="Considering a heat pump water heater in Scottsdale?",
    faq_h="Heat pump water heater questions",
    faqs=[
        ("How much is the SRP heat pump water heater rebate?",
         "SRP currently lists $500 for a qualifying ENERGY STAR heat pump water heater with a UEF of 2.8 or better, installed by an Arizona-licensed residential plumbing contractor. Check SRP's site for current terms."),
        ("How long do heat pump water heaters last?",
         "NYSERDA cites a lifespan of about 15 years. Maintenance, including filter cleaning and flushing in hard water, helps."),
        ("Are heat pump water heaters noisy?",
         "They make some fan and compressor noise, similar to a dehumidifier. Garage installations usually avoid problems."),
        ("Can a heat pump water heater go in a closet?",
         "Only if it gets enough air. The Department of Energy calls for about 1,000 cubic feet of air space, so closets often need a louvered door or ducting."),
        ("Do heat pump water heaters cool the garage?",
         "Yes, they release cooler, drier air as they pull heat from the space. In a hot Scottsdale garage that is usually a benefit."),
    ],
    sources=[S_DOE_HP, S_SRP, S_NYSERDA, S_PERMIT, S_ROC],
    related_cards=["what-size-water-heater", "tankless-vs-tank-water-heater"],
    about=("Heat pump water heater", "https://en.wikipedia.org/wiki/Heat_pump_water_heater"),
    mentions=[("Salt River Project", "https://en.wikipedia.org/wiki/Salt_River_Project"), ("Energy Star", "https://en.wikipedia.org/wiki/Energy_Star")],
    money="/services/heat-pump-water-heater/",
    keyword="are heat pump water heaters worth it (320/19); heat pump water heater rebate (880/36)",
))

# ===================================================================== 11. Recirculation / wait time
POSTS.append(dict(
    slug="hot-water-recirculation-wait-time",
    category="Efficiency & Rebates",
    title="How Long Does It Take to Get Hot Water? Fixes",
    desc="How long does it take to get hot water at the tap? Why far bathrooms wait, how much water is wasted and how recirculation pumps and other fixes help.",
    h1="How Long Does It Take to Get Hot Water? Why You Wait and How to Fix It",
    crumb="Hot Water Wait Time",
    card="Why far taps take so long to get hot, how much water is wasted and what fixes it.",
    alt="How long does it take to get hot water guide graphic",
    short_answer=("How long it takes to get hot water depends mostly on the distance between the water heater and the tap. A long run "
                  "can mean a wait of a minute or more. A Department of Energy example found a 90-foot run wasted about 1.8 gallons and "
                  "49 seconds. Recirculation pumps, better piping, pipe insulation and point-of-use heaters all shorten the wait."),
    opening=("Waiting for the shower to warm up wastes time and water, and in big Scottsdale homes the wait can be long. Scottsdale "
             "Heater Pros can connect you with a local provider for "
             f'<a href="/services/hot-water-recirculation-pump/">hot water recirculation pump installation in Scottsdale</a>. '
             "This guide explains why the wait happens, how much water it wastes and the options for fixing it."),
    sections=[
        ("Why does it take so long to get hot water?",
         """<p>Hot water cools in the pipes between uses. When you open a tap, all the cooled water sitting between the heater and that tap has to run out before hot water arrives. The longer the pipe and the wider it is, the more water it holds and the longer you wait. Low-flow fixtures make the wait feel longer, because they push that water out more slowly.</p>
<div class="tablewrap"><table><thead><tr><th scope="col">Cause</th><th scope="col">What happens</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td>Long pipe run</td><td>More cooled water to clear</td><td>Recirculation, point-of-use heater, relocated heater</td></tr>
<tr><td>Wide pipes</td><td>More water stored per foot</td><td>Right-size pipes in remodels</td></tr>
<tr><td>Uninsulated pipes</td><td>Water cools faster between uses</td><td>Insulate accessible pipes</td></tr>
<tr><td>Low-flow fixture</td><td>Water moves slowly through the pipe</td><td>Recirculation</td></tr>
<tr><td>Tankless start-up</td><td>A few seconds for the burner to fire</td><td>Recirculation or a small buffer tank</td></tr>
<tr><td>Heater problems</td><td>Water never gets fully hot</td><td><a href="/services/gas-water-heater-repair/">Repair</a> or flush</td></tr>
</tbody></table></div>"""),
        ("How long should it take to get hot water?",
         """<p>There is no fixed standard for existing homes, but the EPA's WaterSense program gives a useful benchmark. For efficient new homes, it recommends storing no more than about half a gallon of water in the pipe between the hot water source and any fixture. Its guide also says that no more than 0.6 gallons should come out of a fixture before hot water arrives. At a typical shower flow, that is a short wait. If you are running a gallon or more down the drain first, your system has room to improve.</p>"""),
        ("How much water is wasted waiting for hot water?",
         """<p>More than most people think. The EPA's WaterSense guide says studies show the average home wastes more than 3,650 gallons of water a year waiting for hot water to arrive. A Department of Energy Building America example found that the farthest fixture in one home, 90 feet of pipe from the heater, wasted about 1.8 gallons and 49 seconds on each first draw. Better piping in the same home cut that to about 0.66 gallons and 18 seconds.</p>
<p>That wasted water was also heated and lost, so the wait costs energy too.</p>"""),
        ("How does a hot water recirculation pump work?",
         """<p>A recirculation pump moves water through the hot pipes so that hot water is close to the tap when you need it. There are two common setups:</p>
<ul class="checks">
<li><strong>Dedicated return line:</strong> a separate pipe brings cooled water from the far end of the hot line back to the heater. A pump at the heater keeps the loop warm.</li>
<li><strong>Crossover valve:</strong> in homes without a return line, a valve under the farthest sink lets cooled hot water flow back through the cold pipe. The cold tap at that sink may run lukewarm briefly.</li>
</ul>
<p>Many tankless heaters also offer built-in recirculation when a return line or crossover is present.</p>"""),
        ("Timer, temperature or on-demand: which control is best?",
         """<p>How the pump is controlled matters for energy use. A pump that runs nonstop keeps pipes hot but loses heat all day. The EPA's WaterSense program says recirculation in its labeled homes must be <strong>demand-initiated</strong>, started by a button, motion sensor or similar signal, not only by a timer or temperature sensor. Demand control runs the pump only when someone is about to use hot water.</p>
<ul class="checks">
<li><strong>On-demand button or sensor:</strong> lowest energy use; press and wait briefly.</li>
<li><strong>Timer:</strong> runs during set hours; simple but can waste energy outside routines.</li>
<li><strong>Aquastat:</strong> stops the pump when the loop is hot; often paired with a timer.</li>
</ul>"""),
        ("Is a hot water recirculation pump worth it?",
         """<p>It is often worth it in large or spread-out homes where waits are long and water is wasted on every draw. It saves time and water, and with on-demand control the energy cost stays modest. In a compact home with short pipe runs, pipe insulation or a point-of-use heater at one distant fixture may be enough.</p>"""),
        ("Other ways to get hot water faster",
         """<ol class="steps">
<li><strong>Insulate hot water pipes.</strong> The Department of Energy says insulated pipes can deliver water 2 to 4 °F hotter than uninsulated pipes, which helps water stay warm between uses.</li>
<li><strong>Add a point-of-use heater</strong> at one far bathroom or sink.</li>
<li><strong>Move or add a heater</strong> closer to a distant wing during a remodel.</li>
<li><strong>Check the heater itself.</strong> Sediment, a failed element or a broken dip tube can make water lukewarm; see <a href="/blog/water-heater-popping-noise/">what water heater noises mean</a>.</li>
</ol>"""),
        ("Why Scottsdale homes wait longer",
         """<p>Many Scottsdale homes are single-story and spread out, with the water heater in the garage at one end and the main bathroom at the other. Custom homes in North Scottsdale, Paradise Valley and DC Ranch can have casitas, guest wings and pool baths far from the heater. Those long runs are exactly where recirculation, a second heater or point-of-use units pay off. In Scottsdale's hard water, pumps and tankless units also need periodic maintenance; see <a href="/blog/scottsdale-hard-water-water-heaters/">hard water and water heaters</a>.</p>"""),
    ],
    cta1=("Waiting too long for hot water?", "Call to reach a local provider who installs recirculation systems."),
    local=('Long waits are most common in large homes in <a href="/locations/north-scottsdale-troon-pinnacle-peak/">North Scottsdale</a>, '
           '<a href="/locations/paradise-valley/">Paradise Valley</a> and <a href="/locations/kierland-grayhawk-dc-ranch/">Kierland, Grayhawk and DC Ranch</a>, '
           'and on spread-out lots in <a href="/locations/cave-creek/">Cave Creek</a>.'),
    related_reading=('Planning a tankless upgrade? Read <a href="/blog/tankless-vs-tank-water-heater/">tankless vs tank</a> and '
                     '<a href="/blog/what-size-water-heater/">what size water heater you need</a>.'),
    call_when="""<ul class="checks">
<li>Hot water takes more than a minute to reach a bathroom</li>
<li>You want a recirculation pump or crossover valve installed</li>
<li>Your existing pump runs constantly or has stopped working</li>
<li>Water never gets fully hot, even after a long wait</li>
</ul>""",
    final_cta="Waiting for hot water in Scottsdale?",
    faq_h="Hot water wait time questions",
    faqs=[
        ("How does a hot water recirculating pump work?",
         "It moves cooled water from the hot pipes back to the heater, through a return line or the cold line, so hot water is close to the tap when you open it."),
        ("Does a recirculation pump waste energy?",
         "It can if it runs all the time. On-demand control, which the EPA's WaterSense program requires in its labeled homes, runs the pump only when hot water is about to be used."),
        ("Will a tankless water heater give me hot water faster?",
         "No. A tankless heater heats water as it flows, but the water still has to travel the same pipe. Recirculation shortens the wait."),
        ("Can I install a recirculation pump myself?",
         "Under-sink crossover kits are designed to be simpler, but they still involve plumbing and electrical connections. A licensed plumber can confirm the right setup."),
        ("Does insulating pipes help hot water arrive faster?",
         "It helps water stay warmer between uses and can deliver it 2 to 4 °F hotter, according to the Department of Energy, but it does not remove the water already sitting in the pipe."),
    ],
    sources=[S_EPA_GUIDE, S_EPA_HW, S_DOE_BA, S_DOE_PIPES, S_DOE_TANKLESS],
    related_cards=["tankless-vs-tank-water-heater", "what-size-water-heater"],
    about=("Hot water", "https://en.wikipedia.org/wiki/Hot_water"),
    mentions=[("Circulator pump", "https://en.wikipedia.org/wiki/Circulator_pump"), ("Water conservation", "https://en.wikipedia.org/wiki/Water_conservation")],
    money="/services/hot-water-recirculation-pump/",
    keyword="how long does it take to get hot water (140/11)",
))

# ===================================================================== 12. Expansion tanks
POSTS.append(dict(
    slug="expansion-tank-relief-valve-guide",
    category="Repairs & Problems",
    title="What Does an Expansion Tank Do on a Water Heater?",
    desc="What does an expansion tank do on a water heater? Thermal expansion, closed systems, relief valve drips, sizing, precharge and signs of a failed tank.",
    h1="What Does an Expansion Tank Do on a Water Heater? Plus Why Relief Valves Drip",
    crumb="Expansion Tanks & Relief Valves",
    card="Thermal expansion, closed systems, dripping relief valves and how expansion tanks fix them.",
    alt="What does an expansion tank do on a water heater guide graphic",
    short_answer=("An expansion tank on a water heater absorbs the extra volume water gains when it heats. In a closed system, with a "
                  "pressure regulator or check valve, that volume has nowhere to go, so pressure rises and the relief valve may drip. "
                  "The tank's air cushion takes up the extra water and keeps pressure steady."),
    opening=("A dripping relief valve or banging pipes often traces to thermal expansion, not a broken heater. Scottsdale Heater Pros "
             "can connect you with a local provider for "
             f'<a href="/services/expansion-tank-relief-valve/">expansion tank and relief valve service in Scottsdale</a>. '
             "This guide explains what an expansion tank does, when you need one and what the relief valve is telling you."),
    sections=[
        ("What does an expansion tank do on a water heater?",
         """<p>Water expands as it heats. InterNACHI, the home inspectors' association, describes the expansion tank as a device designed to accommodate those changes in volume in a home's hot water system. Inside is a rubber bladder or diaphragm with air on one side. As heated water expands, it pushes into the tank and compresses the air. When the water cools, the air pushes it back. That cushion keeps house pressure from spiking every time the heater runs.</p>"""),
        ("What is a closed system, and why does it matter?",
         """<p>In older homes, expanding water could push back into the city main. Most homes now have a pressure-reducing valve (PRV), a check valve or a backflow preventer where the water enters, which blocks that path. That makes the plumbing a <strong>closed system</strong>. InterNACHI warns that expanding water in a closed system can create dangerously high pressure. The expansion tank gives that water a place to go.</p>"""),
        ("Is an expansion tank required for a water heater?",
         """<p>Many homes need one, and many installers add one with every new heater in a closed system. Whether it is required depends on the local code and your plumbing. If your home has a pressure regulator, a check valve or a backflow device, an expansion tank is usually needed. Ask the provider to check your system when the heater is replaced; the City of Scottsdale's permit inspection covers the relief valve and its discharge line.</p>"""),
        ("Why is my water heater relief valve dripping?",
         """<p>The temperature and pressure (T&amp;P) relief valve opens when tank pressure or temperature is too high. InterNACHI notes it is designed to open above 150 psi or 210 °F. A drip usually has one of four causes:</p>
<div class="tablewrap"><table><thead><tr><th scope="col">Pattern</th><th scope="col">Likely cause</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td>Drips after the heater runs</td><td>Thermal expansion in a closed system</td><td>Add or recharge an expansion tank</td></tr>
<tr><td>Drips all the time</td><td>High street pressure or a worn valve</td><td>Check or replace the pressure regulator; replace the valve</td></tr>
<tr><td>Releases very hot water</td><td>Tank overheating; thermostat or control failure</td><td>Turn the heater off; call for repair</td></tr>
<tr><td>Drips after being tested</td><td>Debris keeping the valve from sealing</td><td>Test again; replace if it keeps leaking</td></tr>
</tbody></table></div>
<p>Never cap or plug a relief valve or its discharge pipe. InterNACHI stresses that an expansion tank is not a substitute for the relief valve.</p>"""),
        ("How do I know if my expansion tank is bad?",
         """<ul class="checks">
<li><strong>Tap test:</strong> the top of the tank should sound hollow. If it sounds full of water, the bladder has likely failed.</li>
<li><strong>Air valve test:</strong> press the tire-style (Schrader) valve briefly. Water instead of air means a failed bladder.</li>
<li><strong>Relief valve drips again</strong> after the heater runs.</li>
<li><strong>Rust or leaks</strong> on the tank or its connection; InterNACHI says inspectors check location, support, corrosion and leakage.</li>
</ul>"""),
        ("How an expansion tank is sized and set up",
         """<p>Residential expansion tanks are small; InterNACHI says they usually hold about two gallons, with size based on the water heater and system. Two settings matter:</p>
<ol class="steps">
<li><strong>Precharge:</strong> the air side is set to match the home's water pressure before installation, using the Schrader valve.</li>
<li><strong>Location and support:</strong> the tank goes on the cold supply near the heater. InterNACHI says it should sit high enough for water to drain back down, and a tank hung sideways needs extra support so it does not strain the pipe.</li>
</ol>"""),
        ("Water pressure: the other half of the problem",
         """<p>High water pressure strains the relief valve, fixtures, appliance hoses and the heater. Model plumbing codes generally call for a pressure regulator when street pressure is above 80 psi, and many homes are set lower. A simple gauge on a hose bib tells you your pressure. If it is high or creeps up overnight, the regulator may have failed. Water hammer, a bang when a valve closes quickly, is another sign of high pressure; see <a href="/blog/water-heater-popping-noise/">what water heater noises mean</a>.</p>"""),
        ("Testing the relief valve",
         """<p>The City of Scottsdale's water heater handout says to test the relief valve periodically by lifting its lever. InterNACHI suggests homeowners exercise the lever regularly. Lift it briefly, let some water flow out the discharge pipe, then let it snap closed. If it will not seal, or nothing comes out, have it replaced. The city's handout also says to replace the valve when the heater is replaced, and sets out the discharge line rules: at least 3/4 inch, ending outside 6 to 24 inches above grade, pointing down and draining without traps.</p>"""),
    ],
    cta1=("Relief valve dripping?", "Call to be connected with a provider who checks pressure and expansion tanks."),
    local=('Closed systems with pressure regulators are common in <a href="/locations/kierland-grayhawk-dc-ranch/">Kierland, Grayhawk and DC Ranch</a> and '
           '<a href="/locations/north-scottsdale-troon-pinnacle-peak/">North Scottsdale</a>. Hillside homes in <a href="/locations/fountain-hills/">Fountain Hills</a> '
           'can see higher pressure at lower elevations, and many <a href="/locations/mccormick-ranch-gainey-ranch-scottsdale-ranch/">McCormick Ranch</a> homes have aging expansion tanks.'),
    related_reading=('If the relief valve is only part of the problem, read <a href="/blog/why-is-my-water-heater-leaking/">why water heaters leak</a> and '
                     '<a href="/blog/scottsdale-water-heater-permit/">what the Scottsdale permit inspection checks</a>.'),
    call_when="""<ul class="checks">
<li>The relief valve keeps dripping or releases hot water</li>
<li>Your expansion tank sounds full or leaks water from its air valve</li>
<li>House pressure is above 80 psi or keeps rising</li>
<li>Pipes bang when taps close</li>
<li>The discharge line does not meet the city's rules</li>
</ul>""",
    final_cta="Relief valve or expansion tank trouble in Scottsdale?",
    faq_h="Expansion tank questions",
    faqs=[
        ("Do water heaters need expansion tanks?",
         "Water heaters in closed systems, with a pressure regulator, check valve or backflow preventer, usually need one to control thermal expansion. Ask your provider to check your system."),
        ("How long do expansion tanks last?",
         "They wear out when the bladder fails or the air charge is lost. Check yours when you service the heater, and replace it if it sounds full or leaks water from the air valve."),
        ("Where should an expansion tank be installed?",
         "On the cold-water supply near the heater. InterNACHI notes it should be supported, especially if it hangs sideways, so it does not stress the pipe."),
        ("Can I cap a dripping relief valve?",
         "No. The relief valve protects against dangerous pressure and temperature. Fix the cause instead."),
        ("What pressure should an expansion tank be set to?",
         "Its air precharge is set to match your home's water pressure before it is installed. A gauge on a hose bib shows that pressure."),
    ],
    sources=[S_NACHI, S_HANDOUT, S_PERMIT, S_DOE_STORAGE, S_ROC],
    related_cards=["why-is-my-water-heater-leaking", "scottsdale-water-heater-permit"],
    about=("Expansion tank", "https://en.wikipedia.org/wiki/Expansion_tank"),
    mentions=[W_RELIEF, ("Thermal expansion", "https://en.wikipedia.org/wiki/Thermal_expansion")],
    money="/services/expansion-tank-relief-valve/",
    keyword="what does an expansion tank do on a water heater (480/34); water heater pressure relief valve dripping (1,000/22)",
))
