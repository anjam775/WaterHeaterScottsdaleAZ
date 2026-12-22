"""Build 4, Part A: four blog posts (Blog Post Criteria doc)."""

S_HANDOUT = ("City of Scottsdale – Water Heater Replacement Handout",
             "https://ww2.scottsdaleaz.gov/Assets/ScottsdaleAZ/Building/WaterHeaterhandout.pdf")
S_HARD = ("City of Scottsdale – Hard Water Fact Sheet",
          "https://ww2.scottsdaleaz.gov/Assets/ScottsdaleAZ/Water/Water+Quality/hard-water-fact-sheet.pdf")
S_PERMIT = ("City of Scottsdale – Home Improvement Permits", "https://scottsdaleaz.gov/planning-development/home-improvement")
S_ROC = ("Arizona Registrar of Contractors", "https://roc.az.gov/")
S_DOE_TANKLESS = ("U.S. Department of Energy – Tankless or Demand-Type Water Heaters",
                  "https://www.energy.gov/energysaver/tankless-or-demand-type-water-heaters")
S_DOE_STORAGE = ("U.S. Department of Energy – Storage Water Heaters", "https://www.energy.gov/energysaver/storage-water-heaters")
S_DOE_SIZE = ("U.S. Department of Energy – Sizing a New Water Heater", "https://www.energy.gov/energysaver/sizing-new-water-heater")
S_DOE_HP = ("U.S. Department of Energy – Heat Pump Water Heaters", "https://www.energy.gov/energysaver/heat-pump-water-heaters")
S_SRP = ("SRP – Heat Pump Water Heater Rebate", "https://srpnet.com/energy-savings-rebates/home/rebates/heat-pump-water-heater")
S_AOS_COST = ("A. O. Smith – Water Heater Replacement Cost", "https://www.hotwater.com/info-center/water-heater-replacement-cost.html")
S_SCOTTS_WATER = ("City of Scottsdale – Drinking Water", "https://scottsdaleaz.gov/water/water-quality/drinking-water")
S_TEMPE = ("City of Tempe – Water Quality Data", "https://tempe.gov/home/showpublisheddocument/3002/635323967996830000")

W_WH = ("Water heating", "https://en.wikipedia.org/wiki/Water_heating")
W_SCOTTS = ("Scottsdale, Arizona", "https://en.wikipedia.org/wiki/Scottsdale,_Arizona")
W_HARD = ("Hard water", "https://en.wikipedia.org/wiki/Hard_water")
W_TANKLESS = ("Tankless water heating", "https://en.wikipedia.org/wiki/Tankless_water_heating")
W_RELIEF = ("Relief valve", "https://en.wikipedia.org/wiki/Relief_valve")

CALL = "/contact/"

POSTS = []

# ===================================================================== 1. Why is my water heater leaking?
POSTS.append(dict(
    slug="why-is-my-water-heater-leaking",
    category="Repairs & Problems",
    title="Why Is My Water Heater Leaking? Causes & Fixes",
    desc="Why is my water heater leaking? Top, bottom, relief valve and drain valve leaks explained, what to do first, and when a leak means replacement.",
    h1="Why Is My Water Heater Leaking? Causes, First Steps and Fixes",
    crumb="Water Heater Leaking",
    card="Where the water comes from, what each leak means and what to do in the first ten minutes.",
    alt="Why is my water heater leaking guide graphic",
    short_answer=("Why is my water heater leaking? Most leaks come from one of five places: loose pipe connections on top, the temperature "
                  "and pressure (T&amp;P) relief valve, the drain valve, condensation, or a tank that has corroded through. Fittings and valves "
                  "can usually be repaired. A leak from the tank body cannot, and the heater needs replacing."),
    opening=("Finding water around your water heater is stressful, but the source usually tells you how serious it is. Start by "
             "stopping the water, then look for where the drip begins. If the tank itself is leaking, or you are not sure, "
             f'Scottsdale Heater Pros can connect you with a local provider for <a href="/services/water-heater-leak-repair/">water heater leak repair in Scottsdale</a>. '
             "This guide walks through each kind of leak, what it means and what usually fixes it."),
    sections=[
        ("What to do first when your water heater is leaking",
         """<p>Stop the water and the heat before you investigate. These steps take a few minutes and prevent most damage.</p>
<ol class="steps">
<li><strong>Close the cold-water shutoff.</strong> It is the valve on the cold pipe above the heater. Turn it clockwise until it stops. If it is stuck, close the home's main water valve.</li>
<li><strong>Turn off the heat.</strong> Set a gas heater's control to "off," or switch off the electric heater's breaker. Do not touch electrical parts that are wet.</li>
<li><strong>Protect the area.</strong> Move stored items, soak up water and take photos if water reached floors, walls or cabinets.</li>
<li><strong>Find the starting point.</strong> Dry the outside of the heater and the floor, then watch where new water appears.</li>
<li><strong>Drain the tank if the body is leaking.</strong> Attach a hose to the drain valve and run it outside, with a hot tap open to let air in. Only do this if you are comfortable and the water is no longer scalding.</li>
</ol>
<p>If you smell gas at any point, leave the house and call Southwest Gas or 911 from outside.</p>"""),
        ("Where is the leak coming from?",
         """<p>The location of the water is the best clue. Use this table to narrow it down.</p>
<div class="tablewrap"><table><thead><tr><th scope="col">Where the water is</th><th scope="col">Likely cause</th><th scope="col">Usually</th></tr></thead><tbody>
<tr><td>Top of the heater, at the pipes</td><td>Loose or corroded connectors or dielectric nipples</td><td>Repairable</td></tr>
<tr><td>From the relief valve or its discharge pipe</td><td>High pressure, thermal expansion, overheating or a worn valve</td><td>Repairable once the cause is fixed</td></tr>
<tr><td>Drain valve near the bottom</td><td>Worn washer or a cracked plastic valve</td><td>Repairable</td></tr>
<tr><td>Under the tank, from the body or seams</td><td>Steel tank corroded through</td><td>Replace the heater</td></tr>
<tr><td>Inside the burner area of a gas heater</td><td>Tank leak above the burner, or heavy condensation</td><td>Inspect; often replace</td></tr>
<tr><td>A puddle only after a new or cold-filled tank heats up</td><td>Condensation on a cold tank</td><td>Usually stops on its own</td></tr>
</tbody></table></div>"""),
        ("Why is my water heater leaking from the top?",
         """<p>Leaks from the top are usually at the connections, not the tank. The hot and cold pipes join the heater through short fittings called nipples, often with a dielectric union to separate different metals. Over time, these fittings corrode, and flexible connectors can crack. A loose fitting may only need tightening. A corroded one should be replaced.</p>
<p>On a gas heater, water dripping from the top can also run down inside the jacket and show up at the bottom, which makes it look like a tank leak. Check the top first.</p>"""),
        ("Why is my water heater leaking from the bottom?",
         """<p>A leak at the bottom has three common sources: the drain valve, water running down from the top or the relief valve, or the tank itself. The drain valve is easy to check. Wipe it dry, then look for a drip at the spout or around its threads. Plastic drain valves often crack and can be replaced with a brass ball valve, which the City of Scottsdale's water heater handout says drains sediment more easily.</p>
<p>If the drain valve is dry and nothing runs down from above, the tank is likely leaking. Water pooling from under the jacket, or rust stains on the base, point to a failed tank.</p>"""),
        ("Is the relief valve leaking, or doing its job?",
         """<p>The <strong>T&amp;P relief valve</strong> opens when tank temperature or pressure gets too high. A steady drip from its discharge pipe often means high water pressure or thermal expansion rather than a broken valve. Heated water expands, and in a home with a pressure regulator or check valve that extra volume has nowhere to go. The pressure rises until the valve opens.</p>
<ul class="checks">
<li><strong>Drips after the heater runs:</strong> thermal expansion is likely. An <a href="/services/expansion-tank-relief-valve/">expansion tank</a> usually fixes it.</li>
<li><strong>Drips all the time:</strong> the valve may be worn, or street pressure may be high.</li>
<li><strong>Gushes hot water:</strong> the tank may be overheating. Turn off the heater and call.</li>
</ul>
<p>Never cap or plug a relief valve or its pipe. The City of Scottsdale's handout says its discharge line must be at least 3/4 inch, end outside 6 to 24 inches above grade, point down and drain without traps. Read more in the guide to <a href="/blog/expansion-tank-relief-valve-guide/">expansion tanks and relief valves</a>.</p>"""),
        ("Is a leaking water heater dangerous?",
         """<p>A leaking water heater can be dangerous, but usually because of water damage rather than explosion. A slow leak can soak drywall and flooring and lead to mold. A burst tank can release 40 to 75 gallons at once. With a gas heater, water reaching the burner can damage the controls. With an electric heater, water near wiring is a shock hazard.</p>
<p>The rarer, more serious danger is a relief valve that cannot open because it is blocked, capped or failed. That is why a leak from the relief valve should be checked, not stopped.</p>"""),
        ("What causes a water heater tank to fail?",
         """<p>Tanks fail from the inside. A steel tank is lined with glass, and an <strong>anode rod</strong> corrodes in place of the steel at small gaps in that lining. Once the anode is used up, the steel starts to rust. Sediment on the bottom makes it worse by causing hot spots. The City of Scottsdale's handout puts the average tank life at about 12 years and recommends replacing the anode every 3 to 4 years, sooner with softened water.</p>
<p>Hard water speeds this up. The city lists hardness from 16 to 25 grains per gallon depending on the area, the highest south of Indian School Road. See <a href="/blog/scottsdale-hard-water-water-heaters/">how Scottsdale's hard water affects your water heater</a>.</p>"""),
        ("Can a leaking water heater be repaired?",
         """<p>It depends on where the leak is. Fittings, connectors, drain valves and relief valves can all be replaced, often in one visit. A leak from the tank body or a seam cannot be repaired; patching or sealing a tank is not a safe fix. When the tank fails, compare a like-for-like tank with tankless and heat pump options; see <a href="/blog/tankless-vs-tank-water-heater/">tankless vs tank water heaters</a> and <a href="/blog/water-heater-replacement-cost-factors/">what affects replacement cost</a>.</p>"""),
        ("Is it a leak or condensation?",
         """<p>Sometimes the water is not a leak at all. A tank filled with cold water can sweat on the outside until it warms up, and a gas heater burning on a cold tank can drip condensation onto the burner, which may hiss. Condensation usually stops once the tank reaches temperature, often within a few hours of a new install or a big draw of hot water.</p>
<p>Real leaks keep going. If the floor is still wet after the tank has been hot for a day, or water returns after you dry everything, look again at the fittings, valves and tank.</p>"""),
        ("Water inside the burner chamber of a gas heater",
         """<p>Water dripping onto the burner of a gas heater, or rust and scale below the burner, is a warning sign. It can come from heavy condensation, a leaking flue tube or a tank leaking from above. Water on the burner can put out the pilot, damage the gas control and cause poor combustion. Turn the heater off and have it inspected. If the tank itself is leaking into the burner area, the heater needs replacing.</p>"""),
        ("How to fix a leaking water heater",
         """<p>The fix depends on the source. These are the usual repairs, from simplest to most serious:</p>
<ul class="checks">
<li><strong>Loose fitting:</strong> tighten it with the water off, then check again under pressure.</li>
<li><strong>Corroded nipple or connector:</strong> replace the fitting or flexible connector.</li>
<li><strong>Drain valve drip:</strong> close it firmly or cap it; replace a cracked or worn valve, often with a brass ball valve.</li>
<li><strong>Relief valve drip:</strong> measure water pressure first, add or recharge an expansion tank, then replace the valve if it still leaks.</li>
<li><strong>Tank body leak:</strong> replace the water heater.</li>
</ul>
<p>Work on gas lines, venting or wiring should be left to a qualified provider.</p>"""),
        ("Who should you call for a leaking water heater?",
         """<p>Call a plumber or water heater provider for the heater itself. In Arizona, plumbing contractors are licensed by the Registrar of Contractors, and you can check a license number on the ROC website. If water has soaked drywall, carpet or cabinets, a water damage restoration company may also be needed to dry the area and prevent mold. Your insurer may want photos and the provider's written findings, so keep them.</p>"""),
        ("How to prevent water heater leaks",
         """<ul class="checks">
<li><strong>Flush the tank:</strong> the City of Scottsdale suggests draining at least 5 gallons every six months in high-mineral areas.</li>
<li><strong>Check the anode rod:</strong> every 3 to 4 years, or sooner with a softener.</li>
<li><strong>Test the relief valve:</strong> lift its lever briefly once a year, following the manual, and make sure the pipe is clear.</li>
<li><strong>Control pressure:</strong> add an expansion tank in a closed system and check that house pressure is not above 80 psi.</li>
<li><strong>Catch leaks early:</strong> a drain pan and a water sensor with an automatic shutoff valve limit damage.</li>
<li><strong>Plan replacement by age:</strong> past 10 to 12 years, replacing on your schedule beats replacing after a flood.</li>
</ul>"""),
    ],
    cta1=("Water spreading from your water heater?", "Close the cold-water shutoff, then call to reach a local provider."),
    local=('Leaks do the most damage where heaters sit in closets and attics, common in older homes in <a href="/locations/old-town-south-scottsdale/">Old Town and South Scottsdale</a> '
           'and in <a href="/locations/arcadia-phoenix/">Arcadia</a>. Relief valve drips from thermal expansion are common in newer homes with pressure regulators in '
           '<a href="/locations/kierland-grayhawk-dc-ranch/">Kierland, Grayhawk and DC Ranch</a> and on the hillsides of <a href="/locations/fountain-hills/">Fountain Hills</a>.'),
    related_reading=('If your relief valve is the source, read <a href="/blog/expansion-tank-relief-valve-guide/">what expansion tanks and relief valves do</a>. '
                     'If the tank is done, compare <a href="/blog/tankless-vs-tank-water-heater/">tankless and tank replacements</a>.'),
    call_when="""<ul class="checks">
<li>Water is coming from the tank body or the bottom seam</li>
<li>The relief valve keeps dripping or releases hot water</li>
<li>Fittings are corroded or the shutoff valve will not close</li>
<li>Water has reached drywall, flooring or a ceiling</li>
<li>The leak is inside the burner area of a gas heater, or near wiring on an electric heater</li>
</ul>""",
    final_cta="Water heater leaking in Scottsdale?",
    faq_h="Water heater leak questions",
    faqs=[
        ("What should I do if my water heater is leaking from the bottom?",
         "Close the cold-water shutoff above the heater and turn off the gas or breaker. Then check the drain valve and look for water running down from the top. If neither is the source, the tank has likely failed and needs replacing."),
        ("Who should I call for a leaking water heater?",
         "Call a plumber or water heater provider for the heater itself. If water has soaked floors or walls, you may also need a water damage restoration company. In Arizona, check the contractor's license with the Registrar of Contractors."),
        ("How long can a water heater leak before it bursts?",
         "There is no reliable timeline. A slow drip from a corroded tank can turn into a larger failure without warning, so treat any tank leak as a sign to replace soon."),
        ("Does homeowners insurance cover a leaking water heater?",
         "Policies vary. Many cover sudden water damage but not the heater itself, and gradual leaks may be excluded. Read your policy and call your agent early."),
        ("Can I use hot water while my water heater is leaking?",
         "It is better to turn the heater off and close the cold supply until the leak is found. Running a leaking heater can make damage worse and is unsafe near wiring or burners."),
    ],
    sources=[S_HANDOUT, S_HARD, S_PERMIT, S_ROC, S_DOE_STORAGE],
    related_cards=["expansion-tank-relief-valve-guide", "water-heater-replacement-cost-factors"],
    about=W_WH, mentions=[W_RELIEF, W_SCOTTS],
    money="/services/water-heater-leak-repair/",
    keyword="why is my water heater leaking (1,600/29)",
))

# ===================================================================== 2. Tankless vs tank
POSTS.append(dict(
    slug="tankless-vs-tank-water-heater",
    category="Buying & Replacement",
    title="Tankless vs Tank Water Heater: Scottsdale Guide",
    desc="Tankless vs tank water heater: cost, efficiency, hot water supply, lifespan, installation and hard-water care compared for Scottsdale homes.",
    h1="Tankless vs Tank Water Heater: Which Is Right for Your Scottsdale Home?",
    crumb="Tankless vs Tank",
    card="Cost, efficiency, hot water supply, lifespan and hard-water care, side by side.",
    alt="Tankless vs tank water heater comparison graphic",
    short_answer=("Tankless vs tank water heater comes down to how you use hot water. A tank is cheaper to buy and install and works well "
                  "for most homes. A tankless heater does not run out of hot water and can be 24% to 34% more efficient for homes using "
                  "41 gallons a day or less, according to the U.S. Department of Energy. In Scottsdale, tankless also needs regular descaling."),
    opening=("Replacing a water heater is the moment to decide whether to stay with a tank or switch to tankless. Both work, and the "
             "better choice depends on your household, your gas line and how long you plan to stay. Scottsdale Heater Pros can connect "
             f'you with a local provider for <a href="/services/tankless-water-heater-installation/">tankless water heater installation in Scottsdale</a> '
             'or a <a href="/services/water-heater-replacement/">standard tank replacement</a>. This guide compares the two honestly.'),
    sections=[
        ("Tankless vs tank water heater at a glance",
         """<div class="tablewrap"><table><thead><tr><th scope="col">Factor</th><th scope="col">Tank (storage)</th><th scope="col">Tankless (on-demand)</th></tr></thead><tbody>
<tr><td>How it heats</td><td>Keeps 40 to 75 gallons hot in an insulated tank</td><td>Heats water as it flows through a heat exchanger</td></tr>
<tr><td>Hot water supply</td><td>Limited by tank size and recovery</td><td>Continuous, within the unit's flow rate</td></tr>
<tr><td>Flow</td><td>Several fixtures at once until the tank runs low</td><td>Typically 2 to 5 gallons per minute, per DOE</td></tr>
<tr><td>Energy use</td><td>Loses heat while sitting (standby heat loss)</td><td>No standby loss; DOE cites 24–34% savings at 41 gallons a day or less</td></tr>
<tr><td>Upfront cost</td><td>Lower</td><td>Higher, more so if gas line or venting work is needed</td></tr>
<tr><td>Space</td><td>Floor space in a garage or closet</td><td>Wall-mounted, indoor or outdoor</td></tr>
<tr><td>Maintenance in hard water</td><td>Flush sediment, check the anode rod</td><td>Descale the heat exchanger, clean the inlet filter</td></tr>
<tr><td>Typical life</td><td>About 12 years on average, per the City of Scottsdale</td><td>Often longer with regular descaling</td></tr>
</tbody></table></div>"""),
        ("How does a tankless water heater work?",
         """<p>A tankless water heater fires only when you open a hot tap. A <strong>flow sensor</strong> detects water moving, the burner or electric elements switch on, and water is heated as it passes through the <strong>heat exchanger</strong>. When you close the tap, it shuts off. Because there is no tank to keep hot, there is no standby heat loss.</p>
<p>The trade-off is flow. The U.S. Department of Energy says tankless heaters typically supply 2 to 5 gallons per minute, with gas units producing more than electric ones. Run two showers and a dishwasher at once, and a single small unit may not keep up.</p>"""),
        ("How does a tank water heater work?",
         """<p>A storage tank heats and holds water at a set temperature, usually 40 to 75 gallons in a home. A <strong>dip tube</strong> brings cold water to the bottom, the burner or elements heat it, and hot water leaves from the top. The Department of Energy notes that storage tanks lose heat to the surrounding air even when no tap is open, called <strong>standby heat loss</strong>. Better-insulated tanks lose less.</p>
<p>Tanks are simple, familiar to installers and usually a direct swap for the old heater, with no new gas line or venting needed.</p>"""),
        ("Which is more energy efficient?",
         """<p>Tankless is usually more efficient, but the gap depends on how much hot water you use. The Department of Energy says tankless heaters can be 24% to 34% more energy efficient for homes using 41 gallons or less of hot water a day. For heavy users, around 86 gallons a day, the gain drops to 8% to 14%. Efficiency is printed on the label as the <strong>Uniform Energy Factor (UEF)</strong>.</p>
<p>For all-electric homes, a third option often beats both: a <a href="/services/heat-pump-water-heater/">heat pump water heater</a>, which the Department of Energy says can be two to three times more efficient than a standard electric tank. See <a href="/blog/heat-pump-water-heater-srp-rebate/">whether heat pump water heaters are worth it</a>.</p>"""),
        ("Will a tankless heater run out of hot water?",
         """<p>No, a correctly sized tankless heater supplies hot water continuously, but only up to its flow rate. If demand exceeds that rate, the water cools. Sizing is by gallons per minute at your <strong>temperature rise</strong>, the gap between incoming water and the temperature you want. Large homes sometimes use two units. See <a href="/blog/what-size-water-heater/">what size water heater you need</a>.</p>"""),
        ("How long does a tankless water heater last?",
         """<p>Tankless heaters often last longer than tanks because there is no tank to corrode, and parts such as igniters, sensors and fans can be replaced. The City of Scottsdale's handout puts the average tank at about 12 years. A tankless unit's life depends heavily on scale control in hard water. A heat exchanger choked with scale can fail early.</p>"""),
        ("Tankless vs tank in Scottsdale's hard water",
         """<p>Hard water is the biggest local factor. The City of Scottsdale lists hardness at 22 to 25 grains per gallon south of Indian School Road, 20 to 22 between Indian School and Chaparral Road, and 16 to 18 north of Chaparral. In a tank, those minerals settle as sediment. In a tankless unit, they form scale inside the heat exchanger, which can trigger error codes and cut flow.</p>
<ul class="checks">
<li><strong>Tank owners:</strong> drain at least 5 gallons every six months, as the city suggests, and check the anode rod every 3 to 4 years.</li>
<li><strong>Tankless owners:</strong> plan on descaling at least once a year through the isolation valves, and consider a softener or scale-control filter.</li>
</ul>
<p>Read the full guide to <a href="/blog/scottsdale-hard-water-water-heaters/">Scottsdale hard water and water heaters</a>.</p>"""),
        ("How much does a tankless water heater cost compared with a tank?",
         """<p>Tankless heaters cost more to buy and usually more to install. Manufacturer A. O. Smith, which sells both, lists typical unit prices of $300 to $2,000 for tank models and $1,000 to $3,000 for tankless models. Installation adds to that, and a tank-to-tankless conversion often needs gas line, venting and electrical work that a tank swap does not.</p>
<p>The savings come later, through lower standby losses and often a longer life. Whether those savings outweigh the higher upfront cost depends on your hot water use, energy prices and how long you stay in the home. See <a href="/blog/water-heater-replacement-cost-factors/">what affects water heater replacement cost</a>.</p>"""),
        ("Gas or electric tankless?",
         """<p>Most whole-house tankless installations in the Valley are gas, because gas units deliver higher flow rates, as the Department of Energy notes. Electric tankless units need no venting or gas line, but whole-house models draw a lot of current and may need large new circuits and panel capacity. Small electric units work well at a single sink or a distant bathroom.</p>
<div class="tablewrap"><table><thead><tr><th scope="col"></th><th scope="col">Gas tankless</th><th scope="col">Electric tankless</th></tr></thead><tbody>
<tr><td>Flow</td><td>Higher; suits whole-house use</td><td>Lower; best for smaller homes or one fixture</td></tr>
<tr><td>Installation needs</td><td>Gas line sized for the BTU input, venting</td><td>Large dedicated circuits, panel capacity</td></tr>
<tr><td>Maintenance</td><td>Descaling, inlet filter, vent and condensate checks</td><td>Descaling, inlet filter</td></tr>
</tbody></table></div>"""),
        ("Common myths about tankless and tank water heaters",
         """<ul class="checks">
<li><strong>"Tankless means instant hot water."</strong> It heats instantly, but water still travels the pipe; see <a href="/blog/hot-water-recirculation-wait-time/">why hot water takes time to arrive</a>.</li>
<li><strong>"Tankless pays for itself right away."</strong> Payback depends on use and energy prices and can take years.</li>
<li><strong>"Tanks are outdated."</strong> Modern tanks are reliable, simple to service and the lowest-cost choice for many homes.</li>
<li><strong>"Switching is a simple swap."</strong> Conversions often need gas line, venting and condensate work.</li>
</ul>"""),
        ("Which should you choose?",
         """<p>Use these questions to decide:</p>
<ol class="steps">
<li><strong>Do you run out of hot water?</strong> If yes, tankless or a larger tank both solve it; tankless saves space.</li>
<li><strong>Is your gas line close to the meter and large enough?</strong> If not, a conversion costs more.</li>
<li><strong>How long will you stay?</strong> Longer stays favor tankless savings and life span.</li>
<li><strong>Will you descale every year?</strong> In Scottsdale's hard water, tankless needs it.</li>
<li><strong>Are you all-electric?</strong> Compare a heat pump water heater, which may qualify for SRP's rebate.</li>
</ol>"""),
        ("What does switching from tank to tankless involve?",
         """<p>Switching is not always a simple swap. A whole-house gas tankless unit can draw close to 200,000 BTU per hour, far more than a typical tank, so the gas line from the meter may need upsizing. The old metal vent usually cannot be reused; condensing units vent through PVC and need a condensate drain, while non-condensing units need special stainless vent. An outdoor model avoids indoor venting. The conversion also needs a City of Scottsdale water heater permit.</p>"""),
    ],
    cta1=("Trying to decide between tank and tankless?", "Call to talk through both with a local provider."),
    local=('Tankless is popular in larger homes in <a href="/locations/kierland-grayhawk-dc-ranch/">Kierland, Grayhawk and DC Ranch</a> and in '
           '<a href="/locations/paradise-valley/">Paradise Valley</a>, often paired with recirculation. In <a href="/locations/old-town-south-scottsdale/">South Scottsdale</a>, '
           'where water is hardest, scale control matters most. Older homes in <a href="/locations/arcadia-phoenix/">Arcadia</a> often need a gas line upgrade first.'),
    related_reading=('Before you buy, see <a href="/blog/water-heater-replacement-cost-factors/">what affects water heater replacement cost</a> and '
                     '<a href="/blog/scottsdale-hard-water-water-heaters/">how hard water affects tank and tankless heaters</a>. '
                     'If your old tank is leaking now, start with <a href="/blog/why-is-my-water-heater-leaking/">why water heaters leak</a>.'),
    call_when="""<ul class="checks">
<li>Your tank is leaking or past 10 to 12 years old</li>
<li>Your household keeps running out of hot water</li>
<li>You want to switch to tankless and need the gas line and venting checked</li>
<li>Your tankless unit shows scale or ignition error codes</li>
<li>You are considering a heat pump water heater and the SRP rebate</li>
</ul>""",
    final_cta="Choosing a new water heater in Scottsdale?",
    faq_h="Tankless vs tank questions",
    faqs=[
        ("Is a tankless water heater worth it?",
         "It can be if you run out of hot water, want garage space back, or plan to stay long enough to benefit from lower energy use and a longer life. A tank is usually the lower-cost choice upfront."),
        ("Do tankless water heaters give instant hot water?",
         "No. They heat water instantly, but the water still has to travel through the pipes. A recirculation system shortens the wait."),
        ("Can a tankless water heater run a whole house?",
         "Yes, if it is sized for the flow of the fixtures used at the same time. Large homes may need a larger unit or two units."),
        ("Is tankless better with hard water?",
         "Neither type likes hard water. Tanks collect sediment, and tankless units collect scale in the heat exchanger. Tankless needs regular descaling, so plan for it or add water treatment."),
        ("Which lasts longer, tank or tankless?",
         "Tankless units often last longer because there is no tank to rust and parts can be replaced, provided scale is controlled. Tanks average about 12 years, according to the City of Scottsdale."),
    ],
    sources=[S_DOE_TANKLESS, S_DOE_STORAGE, S_DOE_HP, ("A. O. Smith – Tankless vs Tank Water Heaters", "https://www.hotwater.com/info-center/tankless-vs-tank-water-heaters.html"), S_HARD, S_HANDOUT],
    related_cards=["scottsdale-hard-water-water-heaters", "water-heater-replacement-cost-factors"],
    about=W_TANKLESS, mentions=[("Storage water heater", "https://en.wikipedia.org/wiki/Storage_water_heater"), W_HARD, W_SCOTTS],
    money="/services/tankless-water-heater-installation/",
    keyword="tankless vs tank water heater (3,600/10)",
))

# ===================================================================== 3. Scottsdale hard water
POSTS.append(dict(
    slug="scottsdale-hard-water-water-heaters",
    category="Maintenance & Hard Water",
    title="Hard Water and Water Heaters in Scottsdale, AZ",
    desc="How Scottsdale's hard water affects tank and tankless water heaters, hardness by area, how long heaters last with hard water and how to protect them.",
    h1="How Scottsdale's Hard Water Affects Your Water Heater",
    crumb="Hard Water & Water Heaters",
    card="Hardness by area, what minerals do to tanks and tankless units, and how to protect them.",
    alt="Scottsdale hard water and water heaters guide graphic",
    short_answer=("Scottsdale's hard water shortens water heater life by leaving sediment in tanks and scale in tankless heat exchangers. "
                  "The City of Scottsdale lists hardness from 16 to 25 grains per gallon depending on the area. Flushing tanks, "
                  "descaling tankless units, checking the anode rod and adding water treatment all help a heater last longer."),
    opening=("If your water heater pops, rumbles or runs out of hot water sooner than it used to, Scottsdale's water is a likely "
             "reason. The minerals that spot your glasses also collect inside heaters. Scottsdale Heater Pros can connect you with a "
             f'local provider for <a href="/services/water-heater-flush-descaling/">water heater flushing and tankless descaling in Scottsdale</a>. '
             "This guide explains what hard water does and how to protect your heater."),
    sections=[
        ("How hard is Scottsdale's water?",
         """<p>Scottsdale's water is very hard, and it varies by area. The City of Scottsdale's hard water fact sheet lists these ranges:</p>
<div class="tablewrap"><table><thead><tr><th scope="col">Area</th><th scope="col">Grains per gallon</th><th scope="col">mg/L</th></tr></thead><tbody>
<tr><td>South of Indian School Road</td><td>22–25</td><td>370–430</td></tr>
<tr><td>Indian School Road to Chaparral Road</td><td>20–22</td><td>340–370</td></tr>
<tr><td>North of Chaparral Road</td><td>16–18</td><td>275–300</td></tr>
</tbody></table></div>
<p>The city explains that hardness comes from calcium and magnesium the water collects from surface sources and the aquifer, and that it varies by source and treatment. One grain per gallon is about 17.1 mg/L. Neighboring cities differ: City of Tempe data has listed an average of about 15 grains per gallon, and Fountain Hills and much of Paradise Valley get water from EPCOR, not Scottsdale.</p>"""),
        ("What hard water does to a tank water heater",
         """<p>When water is heated, some of its minerals settle out. In a tank, they collect on the bottom as <strong>sediment</strong>. That causes several problems:</p>
<ul class="checks">
<li><strong>Popping and rumbling:</strong> water trapped under the sediment boils in small bursts when the burner fires.</li>
<li><strong>Less hot water:</strong> sediment takes up tank space and can bury the lower element in an electric heater.</li>
<li><strong>Higher energy use:</strong> sediment insulates the heating surface, so the burner or element runs longer.</li>
<li><strong>Hot spots and early failure:</strong> overheated steel at the bottom wears out faster.</li>
<li><strong>Clogged drain valves:</strong> sediment can block the valve you need to flush the tank.</li>
</ul>"""),
        ("What hard water does to a tankless water heater",
         """<p>Tankless heaters do not hold water, so sediment is less of an issue, but <strong>scale</strong> is a bigger one. Water is heated quickly in narrow passages of the heat exchanger, and calcium carbonate bonds to the hot metal. Scale insulates the exchanger, raises its temperature and restricts flow. The unit may then show a scale or overheating code, deliver weaker flow or swing between hot and cold.</p>
<p>Descaling usually restores performance if the exchanger is not damaged. See <a href="/services/tankless-water-heater-repair/">tankless water heater repair</a> for codes that persist after descaling.</p>"""),
        ("How long does a water heater last with hard water?",
         """<p>Hard water shortens a heater's life, but maintenance makes a big difference. The City of Scottsdale's water heater handout puts the average tank at about 12 years and says regular maintenance can extend that two or three times. In practice, a tank in very hard water that is never flushed and never gets a new anode rod often fails well before average. One that is flushed and has its anode replaced on schedule can last much longer.</p>"""),
        ("How to protect a water heater from hard water",
         """<ol class="steps">
<li><strong>Flush the tank.</strong> The city's handout recommends draining at least 5 gallons from the drain valve every six months in high-mineral areas. A full flush once a year is common in hard water.</li>
<li><strong>Replace the drain valve.</strong> The handout suggests a brass ball valve, which drains sediment more easily than a plastic valve.</li>
<li><strong>Check the anode rod.</strong> Replace it every 3 to 4 years, the handout says, and sooner if your water is softened. A sulfur smell is another anode clue; see <a href="/blog/hot-water-smells-like-rotten-eggs/">why hot water smells like rotten eggs</a>.</li>
<li><strong>Descale tankless units.</strong> Plan on at least once a year, through the isolation valves, and clean the inlet filter.</li>
<li><strong>Set a sensible temperature.</strong> The city suggests 120 to 125 °F. Hotter water speeds up scale.</li>
<li><strong>Consider water treatment.</strong> A softener or a scale-control filter slows the problem at the source.</li>
</ol>"""),
        ("Should you install a water softener?",
         """<p>A water softener removes hardness minerals and greatly reduces sediment and scale, which helps tanks, tankless units and fixtures. The trade-offs: softened water wears anode rods faster, as the city's handout notes, and softeners use salt and need regeneration. Salt-free conditioners and scale filters do not remove minerals but change how scale forms. Many tankless owners use them. In Arizona, water conditioning equipment has its own Registrar of Contractors license class.</p>
<p>The City of Scottsdale says it does not treat for hardness because doing so is not cost effective, especially since much residential water is used outdoors. That leaves the choice to each homeowner.</p>"""),
        ("Signs hard water is hurting your water heater",
         """<ul class="checks">
<li>Popping, rumbling or crackling when the heater runs</li>
<li>Hot water that runs out faster than it used to</li>
<li>White or tan grit at faucet aerators</li>
<li>A tankless unit showing a scale or overheating code, or weak hot water flow</li>
<li>Hissing from an electric heater's elements</li>
<li>A drain valve that clogs when you try to flush</li>
</ul>
<p>Noise has its own guide: <a href="/blog/water-heater-popping-noise/">what popping and rumbling mean</a>.</p>"""),
    ],
    cta1=("Hearing pops from the tank?", "Call to be connected with a provider who flushes tanks and descales tankless units."),
    local=('Water is hardest south of Indian School Road in <a href="/locations/old-town-south-scottsdale/">Old Town and South Scottsdale</a>. '
           '<a href="/locations/mccormick-ranch-gainey-ranch-scottsdale-ranch/">McCormick Ranch and Gainey Ranch</a> and '
           '<a href="/locations/north-scottsdale-troon-pinnacle-peak/">North Scottsdale</a> sit mostly in the 16 to 18 grain band. '
           '<a href="/locations/tempe/">Tempe</a> has its own city system with hard water too.'),
    related_reading=('Choosing a new heater? Compare <a href="/blog/tankless-vs-tank-water-heater/">tankless vs tank water heaters</a>. '
                     'Seeing water around the base? Read <a href="/blog/why-is-my-water-heater-leaking/">why water heaters leak</a>.'),
    call_when="""<ul class="checks">
<li>The tank has never been flushed and is 8 or more years old</li>
<li>The drain valve is clogged, plastic or leaking</li>
<li>The anode will not budge, or the ceiling is too low to pull it out</li>
<li>A tankless unit shows scale codes and has no isolation valves</li>
<li>Rumbling continues after a flush</li>
</ul>""",
    final_cta="Hard water wearing out your water heater in Scottsdale?",
    faq_h="Hard water and water heater questions",
    faqs=[
        ("Does Scottsdale treat its water for hardness?",
         "No. The City of Scottsdale says hardness is not a primary water quality standard and that treating for it is not cost effective, especially since much residential water is used outdoors."),
        ("Is hard water safe to drink?",
         "The City of Scottsdale notes that hardness is not a primary drinking water standard. Its main effects are on appliances, fixtures and spotting."),
        ("How often should I flush my water heater in Scottsdale?",
         "The city's handout recommends draining at least 5 gallons every six months in high-mineral areas. Many owners also do a full flush once a year."),
        ("Does a water softener damage a water heater?",
         "No, but softened water wears out the anode rod faster, so it needs checking more often. The heater otherwise benefits from less sediment and scale."),
        ("Can I descale a tankless water heater myself?",
         "If it has isolation valves with service ports and you follow the manual, many homeowners can, using a small pump and descaler or white vinegar. Otherwise, have a provider do it."),
    ],
    sources=[S_HARD, S_SCOTTS_WATER, S_HANDOUT, S_TEMPE, S_ROC, S_DOE_TANKLESS],
    related_cards=["tankless-vs-tank-water-heater", "why-is-my-water-heater-leaking"],
    about=W_HARD, mentions=[W_SCOTTS, ("Water softening", "https://en.wikipedia.org/wiki/Water_softening"), W_WH],
    money="/services/water-heater-flush-descaling/",
    keyword="tankless water heater hard water (140/11); how long does a water heater last with hard water (210/7)",
))

# ===================================================================== 4. Replacement cost factors
POSTS.append(dict(
    slug="water-heater-replacement-cost-factors",
    category="Buying & Replacement",
    title="How Much Does It Cost to Replace a Water Heater?",
    desc="How much does it cost to replace a water heater? The type, size, venting, code items, permit and labor factors that set the price in Scottsdale.",
    h1="How Much Does It Cost to Replace a Water Heater? What Sets the Price",
    crumb="Replacement Cost",
    card="The type, size, code items, permit and labor factors that move the price, and how to compare quotes.",
    alt="How much does it cost to replace a water heater guide graphic",
    short_answer=("How much does it cost to replace a water heater? It depends mostly on the type, size and fuel, plus how much the "
                  "installation needs: venting, gas or electrical work, code updates and the permit. Manufacturer A. O. Smith puts total "
                  "replacement at $600 to $4,500 across sizes and types. A like-for-like tank swap sits at the low end, and a tankless or heat pump conversion higher."),
    opening=("A water heater rarely fails at a convenient time, and quotes can vary a lot. Knowing what drives the price helps you "
             "compare them fairly. Scottsdale Heater Pros does not set prices; it connects you with a local provider for "
             f'<a href="/services/water-heater-replacement/">water heater replacement in Scottsdale</a>, who can give you a written estimate. '
             "This guide explains each factor so you know what to look for in that estimate."),
    scope=("This is general information, not a quote. Prices vary by home, product and provider, and this site does not publish prices it cannot verify. "
           "Always get a written estimate."),
    sections=[
        ("What affects the cost to replace a water heater?",
         """<p>Seven factors explain most of the difference between two quotes.</p>
<div class="tablewrap"><table><thead><tr><th scope="col">Factor</th><th scope="col">Lower cost</th><th scope="col">Higher cost</th></tr></thead><tbody>
<tr><td>Type</td><td>Gas or electric tank</td><td>Tankless or heat pump</td></tr>
<tr><td>Size</td><td>40 gallon tank</td><td>75 gallon tank or a large tankless unit</td></tr>
<tr><td>Fuel change</td><td>Same fuel as before</td><td>Gas to electric or electric to gas</td></tr>
<tr><td>Venting</td><td>Existing vent reused</td><td>New vent, power vent or condensing vent</td></tr>
<tr><td>Location</td><td>Open garage</td><td>Attic, interior closet or tight space</td></tr>
<tr><td>Code items</td><td>Already up to date</td><td>New relief valve line, expansion tank, drain pan, gas connector</td></tr>
<tr><td>Warranty</td><td>Standard tank warranty</td><td>Longer tank or labor warranty</td></tr>
</tbody></table></div>"""),
        ("How much does a water heater replacement cost by type?",
         """<p>The heater type is the biggest single factor. A like-for-like swap of a gas or electric tank in the same spot is usually the least expensive replacement because the venting, gas or electrical supply and piping are already in place.</p>
<ul class="checks">
<li><strong>Gas tank:</strong> often the lowest installed cost when replacing a gas tank in the same place.</li>
<li><strong>Electric tank:</strong> simple to install, with no venting, but higher running costs.</li>
<li><strong>Tankless:</strong> costs more for the unit and often for the installation, especially if the gas line must be upsized and new venting added.</li>
<li><strong>Heat pump:</strong> costs more upfront but uses far less electricity; SRP offers a rebate for eligible customers.</li>
</ul>
<p>Manufacturer A. O. Smith, which publishes its own cost guide, estimates total replacement for all sizes at $600 to $4,500. Use that only as a broad range; your provider's written estimate is what counts. Compare types in detail in <a href="/blog/tankless-vs-tank-water-heater/">tankless vs tank water heaters</a>.</p>"""),
        ("Does the size of the water heater change the cost?",
         """<p>Yes. Larger tanks cost more, and very large tanks may be heavier to move and harder to fit. But bigger is not always better. The U.S. Department of Energy recommends sizing a tank by its <strong>first-hour rating</strong>, the gallons of hot water it can deliver in an hour starting full, matched to your household's busiest hour. An oversized tank costs more to buy and loses more heat while it sits. Read <a href="/blog/what-size-water-heater/">what size water heater you need</a>.</p>"""),
        ("What installation work can add to the cost?",
         """<p>The installation can matter as much as the heater. These items often appear on a Scottsdale estimate:</p>
<ul class="checks">
<li><strong>Relief valve and discharge line:</strong> the City of Scottsdale's handout calls for a new T&amp;P valve and a discharge line at least 3/4 inch that ends outside 6 to 24 inches above grade.</li>
<li><strong>Garage elevation:</strong> gas ignition sources and electric elements at least 18 inches above a garage floor, which may need a stand.</li>
<li><strong>Gas connector and venting:</strong> an approved gas valve and connector, and venting with a collar and enough combustion air.</li>
<li><strong>Shutoff valve and unions:</strong> a shutoff on the cold inlet and unions within 12 inches of the heater.</li>
<li><strong>Expansion tank:</strong> needed in many homes with a pressure regulator or check valve; read <a href="/blog/expansion-tank-relief-valve-guide/">what an expansion tank does</a>.</li>
<li><strong>Drain pan:</strong> recommended where a leak could damage finished floors or ceilings.</li>
<li><strong>Haul-away:</strong> removing and disposing of the old tank.</li>
</ul>"""),
        ("Do you need a permit to replace a water heater in Scottsdale?",
         """<p>Yes. The City of Scottsdale lists water heater replacement, gas or electric, under its minimum plumbing permit, and the inspection card should be kept near the heater. The city says work done without a required permit is fined at double the permit fee, so a permit is part of the real cost. Other cities differ: Phoenix, for example, says a DIY electric water heater replacement needs a permit but one done by a licensed contractor does not. Read more in <a href="/blog/scottsdale-water-heater-permit/">the Scottsdale water heater permit guide</a>.</p>"""),
        ("How venting type changes the cost",
         """<p>Gas water heaters vent in different ways, and changing the type changes the cost:</p>
<div class="tablewrap"><table><thead><tr><th scope="col">Vent type</th><th scope="col">How it works</th><th scope="col">Cost effect</th></tr></thead><tbody>
<tr><td>Atmospheric</td><td>Hot exhaust rises through a metal vent and draft hood</td><td>Lowest when the existing vent is reused</td></tr>
<tr><td>Power vent</td><td>A fan pushes exhaust through plastic pipe, often out a side wall</td><td>Higher; needs power and new vent pipe</td></tr>
<tr><td>Direct vent</td><td>Sealed combustion draws outside air and vents outside</td><td>Higher; useful where indoor air is limited</td></tr>
<tr><td>Condensing (tankless or tank)</td><td>Recovers exhaust heat; vents through PVC and makes condensate</td><td>Higher; needs a condensate drain</td></tr>
</tbody></table></div>
<p>The City of Scottsdale's handout notes that only direct-vent gas heaters may go in any room; other gas heaters are not allowed in bedrooms or bathrooms or spaces reached only through them.</p>"""),
        ("Fuel conversion and relocation costs",
         """<p>Changing fuel or moving the heater adds work. Going from gas to electric may need a new 240-volt circuit and capping the gas line. Going from electric to gas may need a new gas line and venting. The city's handout also warns that natural gas and propane heaters are not interchangeable. Moving a heater, for example out of a closet into the garage, adds new water lines, a new relief valve route and possibly new venting. If a remodel is already opening walls, that can be the cheapest time to relocate a heater.</p>"""),
        ("Tankless and heat pump replacement costs",
         """<p>Replacing an old tankless unit with a new one is usually simpler than a first-time conversion, because the gas line, venting and isolation valves may already be in place. A first-time tank-to-tankless conversion is where costs climb: the gas line may need upsizing from the meter, and the old metal vent cannot simply be reused. Heat pump water heaters need floor space, airflow, a condensate drain and often a 240-volt circuit, though some newer 120-volt models plug into a standard outlet. Check SRP's rebate rules before buying.</p>"""),
        ("Should you repair or replace?",
         """<p>Repair usually wins when the tank is sound and one part failed: a thermocouple (the usual reason a <a href="/blog/pilot-light-keeps-going-out/">pilot light keeps going out</a>), element, thermostat, relief valve or drain valve. Replacement wins when the tank body leaks, the heater is past about 12 years, or repairs keep coming. A tank leak cannot be repaired; see <a href="/blog/why-is-my-water-heater-leaking/">why water heaters leak</a>. If a costly part such as a gas control valve fails on an older heater, compare that repair with replacement.</p>"""),
        ("Upfront price vs operating cost",
         """<p>The cheapest heater to buy is not always the cheapest to own. The U.S. Department of Energy warns that the lowest-priced storage water heater may be the most expensive to operate and maintain over its lifetime, and that an oversized unit raises both the purchase price and standby energy costs. Compare the <strong>Uniform Energy Factor (UEF)</strong> on each model's label; a higher UEF means lower running costs for the same hot water.</p>
<p>Heat pump water heaters show this most clearly. They cost more upfront, but the Department of Energy says they can be two to three times more efficient than conventional electric heaters.</p>"""),
        ("What does a water heater warranty cover?",
         """<p>Warranties affect both price and value. A manufacturer's warranty usually covers the tank against leaks and certain parts for a set number of years, and longer-warranty models usually cost more. Labor is often covered separately, by the installer, for a shorter time. Read the terms: many warranties require professional installation, proper maintenance and, for tankless units, water quality within limits. Keep receipts for flushing and descaling.</p>"""),
        ("Does homeowners insurance pay for a new water heater?",
         """<p>Usually not for the heater itself. Most policies treat a worn-out water heater as maintenance. Sudden water damage from a burst tank may be covered, depending on the policy, while gradual leaks are often excluded. Take photos, keep the provider's written findings and call your agent before major repairs. Home warranty plans, if you have one, have their own rules and limits.</p>"""),
        ("The cost of waiting too long",
         """<p>A tank that fails without warning can release its full contents, often 40 to 75 gallons, onto the floor. Water reaching drywall, flooring or cabinets adds drying and repair costs on top of the new heater. That is why many owners replace a heater on their own schedule once it passes 10 to 12 years or starts showing rust, rumbling or relief valve problems.</p>"""),
        ("How to lower the cost of a new water heater",
         """<ul class="checks">
<li><strong>Replace before it fails:</strong> planned replacement avoids water damage and rushed decisions.</li>
<li><strong>Keep the same type and spot:</strong> like-for-like swaps need the least extra work.</li>
<li><strong>Size correctly:</strong> do not pay for capacity you will not use.</li>
<li><strong>Check rebates:</strong> SRP's heat pump water heater rebate is currently $500 for eligible customers and models; see the <a href="/blog/heat-pump-water-heater-srp-rebate/">heat pump water heater guide</a>.</li>
<li><strong>Compare written estimates:</strong> make sure each includes the permit, code items, haul-away and warranty.</li>
<li><strong>Maintain the new heater:</strong> flushing and anode checks protect your investment in Scottsdale's hard water.</li>
</ul>"""),
        ("How to compare water heater replacement quotes",
         """<p>Two quotes can look different simply because they include different work. Ask each provider to list:</p>
<ol class="steps">
<li><strong>The exact model,</strong> with its size, fuel, first-hour rating or flow rate, and UEF.</li>
<li><strong>The parts and code items,</strong> such as relief valve line, expansion tank, gas connector, drain pan and stand.</li>
<li><strong>The permit,</strong> who pulls it and whether its fee is included.</li>
<li><strong>Removal and disposal</strong> of the old heater.</li>
<li><strong>The warranty,</strong> both the manufacturer's tank or parts warranty and the installer's labor warranty.</li>
<li><strong>The license number,</strong> so you can check it with the Arizona Registrar of Contractors.</li>
</ol>"""),
    ],
    cta1=("Need a written estimate for a new water heater?", "Call to be connected with a local provider."),
    local=('Older homes in <a href="/locations/old-town-south-scottsdale/">South Scottsdale</a> and <a href="/locations/arcadia-phoenix/">Arcadia</a> often need code updates '
           'such as new relief valve lines. Large homes in <a href="/locations/paradise-valley/">Paradise Valley</a> and '
           '<a href="/locations/kierland-grayhawk-dc-ranch/">Kierland, Grayhawk and DC Ranch</a> may have two heaters or tankless systems, which changes the scope.'),
    related_reading=('Weighing types? Read <a href="/blog/tankless-vs-tank-water-heater/">tankless vs tank</a>. '
                     'Worried about hard water shortening the new heater\'s life? See <a href="/blog/scottsdale-hard-water-water-heaters/">Scottsdale hard water and water heaters</a>.'),
    call_when="""<ul class="checks">
<li>The tank is leaking from the body</li>
<li>The heater is past 10 to 12 years and showing problems</li>
<li>You want to switch to tankless or heat pump</li>
<li>The replacement needs gas, venting or electrical work</li>
<li>You need the City of Scottsdale permit handled</li>
</ul>""",
    final_cta="Replacing a water heater in Scottsdale?",
    faq_h="Water heater replacement cost questions",
    faqs=[
        ("What is the average cost to replace a water heater?",
         "There is no single average that fits every home. Manufacturer A. O. Smith estimates $600 to $4,500 across sizes and types. Get a written estimate for your heater and installation."),
        ("Why do water heater quotes vary so much?",
         "Quotes often include different work: code updates, expansion tanks, permits, haul-away and warranty length. Ask each provider to list everything included."),
        ("Is it cheaper to repair or replace a water heater?",
         "Repairing one failed part is usually cheaper. A leaking tank cannot be repaired, and an older heater with costly failures is often better replaced."),
        ("Does a new water heater need a permit in Scottsdale?",
         "Yes. The City of Scottsdale requires a permit for water heater replacement, gas or electric."),
        ("Are there rebates for new water heaters in Scottsdale?",
         "SRP offers a rebate, currently $500, for eligible customers who install a qualifying ENERGY STAR heat pump water heater. Check SRP's site for current terms."),
    ],
    sources=[S_AOS_COST, S_HANDOUT, S_PERMIT, S_DOE_SIZE, S_DOE_STORAGE, S_SRP, S_ROC],
    related_cards=["tankless-vs-tank-water-heater", "why-is-my-water-heater-leaking"],
    about=W_WH, mentions=[W_SCOTTS, ("Storage water heater", "https://en.wikipedia.org/wiki/Storage_water_heater")],
    money="/services/water-heater-replacement/",
    keyword="how much does it cost to replace a water heater (1,900/18)",
))
