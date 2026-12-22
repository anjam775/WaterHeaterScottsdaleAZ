"""Build 2, Part B: five service pages. Rendered by pages_services.render()."""
from common import PHONE_DISPLAY  # noqa: F401
from services_a import (SRC_HARD, SRC_HANDOUT, SRC_PERMIT, SRC_ROC, SRC_R4, SRC_SRP, SRC_DOE_STORAGE,  # noqa: F401
                        SRC_DOE_TANKLESS, SRC_DOE_SIZE, SRC_SWGAS, SRC_ESTAR)

SRC_DOE_HP = ("U.S. Department of Energy – Heat Pump Water Heaters", "https://www.energy.gov/energysaver/heat-pump-water-heaters")
SRC_DOE_HOTWATER = ("U.S. Department of Energy – Reduce Hot Water Use for Energy Savings",
                    "https://www.energy.gov/energysaver/reduce-hot-water-use-energy-savings")
SRC_EPA_WS = ("U.S. EPA WaterSense – Hot Water Distribution", "https://www.epa.gov/watersense")
SRC_CO = ("U.S. Consumer Product Safety Commission – Carbon Monoxide", "https://www.cpsc.gov/Safety-Education/Safety-Education-Centers/Carbon-Monoxide-Information-Center")

PAGES = []

# ---------------------------------------------------------------- 6. Gas repair
PAGES.append(dict(
    slug="gas-water-heater-repair",
    short="Gas water heater repair",
    title="Gas Water Heater Repair in Scottsdale, AZ",
    desc=(f"Gas water heater repair in Scottsdale, AZ: pilot won't stay lit, thermocouple, gas control valve, "
          f"burner and venting problems. Call {PHONE_DISPLAY}."),
    h1="Gas Water Heater Repair in Scottsdale, AZ",
    lead=("No hot water from a gas heater usually traces to the pilot, the thermocouple, the gas valve or the venting. "
          "One call connects you with an independent local provider who works on natural gas and propane heaters."),
    chips=["Natural gas & propane", "Pilot & ignition problems", "Venting & draft checks", "Independent local providers"],
    quick=("Gas water heater repair in Scottsdale most often means fixing a pilot that will not stay lit, a failed "
           "thermocouple or flame sensor, a faulty gas control valve or a venting problem. Newer gas heaters also have a "
           "flame arrestor and a thermal cutoff that can shut the burner down when the air intake is clogged. If you smell gas, "
           "leave the house and call Southwest Gas or 911 from outside."),
    included_h="What gas water heater repair usually covers",
    included=[
        "Checking gas supply, the shutoff valve and the gas pressure at the heater",
        "Testing and replacing the thermocouple or thermopile",
        "Cleaning or replacing the pilot assembly, igniter or electronic ignition parts",
        "Testing the gas control valve and its thermostat",
        "Cleaning the burner and the combustion chamber",
        "Checking the flame arrestor screen and thermal cutoff on newer (FVIR) heaters",
        "Checking the draft hood, vent connector and flue for backdrafting",
        "Testing the power vent fan and pressure switch on power-vent models",
        "Confirming the heater matches the fuel: natural gas or propane",
        "Checking the relief valve and the temperature setting after the repair",
    ],
    table_h="Gas water heater problems and likely causes",
    table={"head": ["Symptom", "Likely causes", "Typical fix"],
           "rows": [
               ["Pilot will not light", "No gas, air in the line, clogged pilot tube, failed igniter", "Restore gas, clean or replace the pilot assembly"],
               ["Pilot lights but goes out", "Weak or failed thermocouple, drafts, dirty pilot", "Replace the thermocouple, clean the pilot"],
               ["Pilot stays lit, burner will not fire", "Faulty gas control valve or thermostat, sediment-buried sensor", "Test and replace the gas valve"],
               ["Burner shuts off and will not relight", "Clogged flame arrestor, tripped thermal cutoff, poor combustion air", "Clean the air intake, diagnose the cutoff"],
               ["Yellow, lazy or noisy flame", "Dirty burner, poor combustion air, wrong gas pressure", "Clean the burner, check air and pressure"],
               ["Soot, scorch marks or exhaust smell", "Backdrafting or a blocked vent", "Shut the heater off; vent and draft repair"],
               ["Power-vent heater shows a code", "Fan, pressure switch or vent blockage", "Clear the vent, test the fan and switch"],
               ["Not enough hot water", "Sediment, broken dip tube, thermostat set low", '<a href="/services/water-heater-flush-descaling/">Flush</a> and check parts'],
           ]},
    cta1=("Pilot keeps going out?", "Call to reach a local provider who can test the thermocouple and gas valve."),
    process_h="How gas water heater repair works",
    process=[
        ("Safety check", "The provider checks for gas odor, scorching and signs of backdrafting before relighting anything."),
        ("Gas supply", "The shutoff valve, the gas supply and the pressure at the heater are checked."),
        ("Pilot and ignition", "The pilot flame, thermocouple or thermopile and the igniter are tested."),
        ("Gas valve", "The control valve and thermostat are tested and replaced if they fail."),
        ("Combustion and venting", "The burner is cleaned, the flame is checked and the draft at the vent is tested."),
        ("Run test", "The heater is run through a full heat cycle and the temperature is set."),
    ],
    sections=[
        ("Thermocouples, thermopiles and why pilots go out",
         """<p>On a standing-pilot gas heater, the <strong>thermocouple</strong> is a small metal probe that sits in the pilot flame. When it is hot, it produces a tiny voltage that holds the gas valve open. If it is weak, dirty or bent out of the flame, the valve closes and the pilot goes out. Some heaters use a <strong>thermopile</strong>, a stack of thermocouples that powers the valve. Both are common, affordable repairs.</p>
<p>Other causes of a pilot that will not stay lit are a dirty pilot orifice, drafts in a garage, a clogged flame arrestor or a failing gas control valve. See the guide on <a href="/blog/pilot-light-keeps-going-out/">why a pilot keeps going out</a>.</p>"""),
        ("Flame arrestors and thermal cutoffs on newer heaters",
         """<p>Most gas water heaters made in the past two decades are built to resist igniting flammable vapors, often labeled <strong>FVIR</strong>. They draw combustion air through a <strong>flame arrestor screen</strong> at the base and have a <strong>thermal cutoff</strong> that shuts the burner down if it overheats. In dusty Scottsdale garages, lint, dust and pet hair can clog the air intake and starve the burner. The heater may then trip the cutoff and refuse to relight. Cleaning the intake and finding why the cutoff tripped is a repair, not a reset to repeat. The <a href="/blog/pilot-light-keeps-going-out/">pilot light guide</a> covers this too.</p>"""),
        ("Venting, backdrafting and carbon monoxide",
         """<p>A gas water heater sends exhaust up a vent through a <strong>draft hood</strong>. If the vent is blocked, disconnected or too long, exhaust can spill back into the garage or house. This is called <strong>backdrafting</strong>, and the exhaust contains carbon monoxide. Signs include soot or scorch marks near the top of the heater, a melted plastic part near the draft hood, or an exhaust smell. The City of Scottsdale's handout requires proper venting and a vent collar on gas heaters, plus enough combustion air.</p>
<p>If you see those signs, turn the heater's control to off and call. A working carbon monoxide alarm near sleeping areas is good protection in any home with gas appliances.</p>"""),
        ("Natural gas, propane and power-vent models",
         """<p>Most Scottsdale homes with gas use natural gas from Southwest Gas, but some homes on the edge of town and in <a href="/locations/cave-creek/">Cave Creek</a> use propane. The City of Scottsdale's handout warns that natural gas and propane water heaters are not interchangeable; conversion needs the manufacturer's kit and a qualified installer. <strong>Power-vent</strong> heaters use an electric fan to push exhaust out through plastic pipe. When they fail, the fan, the pressure switch or a blocked vent is usually the cause, and the unit needs power to run.</p>"""),
    ],
    cta2=("Smell exhaust near your water heater?", "Turn the heater off, then call to reach a provider who can check the venting."),
    cost_h="What affects gas water heater repair cost",
    cost_intro="Most gas repairs replace one part. These factors usually move the price:",
    cost=[
        ("The part", "a thermocouple or pilot assembly is minor; a gas control valve costs more."),
        ("Heater type", "standing pilot, electronic ignition and power-vent models use different parts."),
        ("Venting work", "repairing or replacing a vent connector or flue."),
        ("Age of the heater", "on an older tank, a costly valve may tip the choice toward replacement."),
        ("Access", "attic and closet heaters take longer than garage heaters."),
    ],
    diy_h="DIY or call a provider?",
    diy={"ok": ["Relighting the pilot by following the instructions on the heater's label", "Checking that the gas shutoff valve is open",
                "Vacuuming dust and lint from around the air intake at the base", "Checking that the vent connector is attached at the top"],
         "pro": ["You smell gas: leave first and call Southwest Gas or 911", "The pilot will not stay lit after relighting",
                 "The gas control valve or burner needs work", "There are soot or scorch marks, or an exhaust smell", "Converting between natural gas and propane"]},
    legal="""<p>Gas appliance repair and gas piping fall within Arizona ROC plumbing licenses, including the residential R-37 and R-37R classes and the R-37R gas piping specialty, or dual CR-37. Check the license on the ROC website. Replacing a gas heater requires a City of Scottsdale permit, and the city's handout covers venting, combustion air, gas valves and connectors.</p>
<p>If you suspect a gas leak, Southwest Gas tells customers to leave the area and call 911 and Southwest Gas from a safe place, whether or not they are customers.</p>""",
    local=("Older gas heaters in carports and garages are common in <a href=\"/locations/old-town-south-scottsdale/\">Old Town and South Scottsdale</a> "
           "and in <a href=\"/locations/arcadia-phoenix/\">Arcadia</a>, where draft and venting problems show up most. "
           "Homes in <a href=\"/locations/mccormick-ranch-gainey-ranch-scottsdale-ranch/\">McCormick Ranch and Gainey Ranch</a> often have heaters in "
           "interior closets that need good combustion air. <a href=\"/locations/cave-creek/\">Cave Creek</a> has more propane homes."),
    cta3=("Gas water heater not heating?", "Call to be connected with a local provider who repairs gas water heaters."),
    faqs=[
        ("Why does my water heater pilot light keep going out?",
         "The most common cause is a weak or failed thermocouple. Others are a dirty pilot, drafts, a clogged flame arrestor at the base, or a failing gas control valve. If it goes out again after relighting, have it checked."),
        ("Can I relight my gas water heater pilot myself?",
         "Yes, if you follow the lighting instructions on the heater's label exactly and there is no gas smell. If you smell gas, do not relight it: leave the house and call Southwest Gas or 911 from outside."),
        ("How do I know if my gas valve is bad?",
         "If the pilot stays lit but the main burner never fires, or the temperature control does not respond, the gas control valve or its thermostat may have failed. A provider can test it before replacing it."),
        ("Is it safe to use a water heater with soot on top?",
         "No. Soot or scorch marks near the draft hood point to backdrafting or poor combustion, which can release carbon monoxide. Turn the heater off and have the venting checked."),
        ("Why does my newer gas water heater shut off and not relight?",
         "Heaters with flame arrestors and thermal cutoffs shut down when the burner overheats, often because dust or lint clogged the air intake. The cause needs fixing; repeatedly resetting it is not a fix."),
        ("Is it worth repairing an old gas water heater?",
         "A thermocouple or pilot repair is usually worth it. A gas valve on a heater past 10 to 12 years old, or any leak from the tank, often points to replacement."),
    ],
    sources=[SRC_HANDOUT, SRC_SWGAS, SRC_DOE_STORAGE, SRC_PERMIT, SRC_ROC, SRC_R4],
    related=["water-heater-replacement", "water-heater-flush-descaling", "electric-water-heater-repair"],
    guides=["pilot-light-keeps-going-out", "water-heater-popping-noise", "hot-water-smells-like-rotten-eggs"],
    service_type="Gas water heater repair",
    about_thing=("Water heating", "https://en.wikipedia.org/wiki/Water_heating"),
    mentions=[("Scottsdale, Arizona", "https://en.wikipedia.org/wiki/Scottsdale,_Arizona"),
              ("Thermocouple", "https://en.wikipedia.org/wiki/Thermocouple"),
              ("Carbon monoxide poisoning", "https://en.wikipedia.org/wiki/Carbon_monoxide_poisoning")],
))

# ---------------------------------------------------------------- 7. Electric repair
PAGES.append(dict(
    slug="electric-water-heater-repair",
    short="Electric water heater repair",
    title="Electric Water Heater Repair in Scottsdale, AZ",
    desc=(f"Electric water heater repair in Scottsdale, AZ: heating elements, thermostats, the reset button, "
          f"tripped breakers and short hot water. Call {PHONE_DISPLAY}."),
    h1="Electric Water Heater Repair in Scottsdale, AZ",
    lead=("Most electric water heater problems come down to a heating element, a thermostat, the high-limit reset or "
          "the circuit. One call connects you with an independent local provider."),
    chips=["Elements & thermostats", "Reset & breaker problems", "Scale on elements", "Independent local providers"],
    quick=("Electric water heater repair in Scottsdale usually means replacing a burned-out heating element or a failed "
           "thermostat, or finding why the high-limit reset or the breaker keeps tripping. Scottsdale's hard water coats "
           "elements with scale, which makes them run hot and fail sooner. Always turn off the breaker before opening the "
           "access panels."),
    included_h="What electric water heater repair usually covers",
    included=[
        "Checking the breaker, the disconnect and the voltage at the heater",
        "Testing the upper and lower heating elements for continuity and shorts",
        "Testing the upper and lower thermostats",
        "Finding why the high-limit (ECO) reset button tripped",
        "Draining the tank to replace a screw-in element",
        "Checking elements for scale and the tank for sediment",
        "Inspecting wiring and terminals for heat damage",
        "Checking the dip tube when water goes lukewarm quickly",
        "Setting the thermostats to a safe temperature",
    ],
    table_h="Electric water heater problems and likely causes",
    table={"head": ["Symptom", "Likely causes", "Typical fix"],
           "rows": [
               ["No hot water", "Tripped breaker, tripped high-limit reset, failed upper element or upper thermostat", "Find the cause, replace the failed part"],
               ["Lukewarm water, runs out fast", "Failed lower element or lower thermostat, broken dip tube", "Replace the element, thermostat or dip tube"],
               ["Water too hot", "Thermostat stuck closed or set high", "Replace the thermostat, reset the temperature"],
               ["Reset button keeps tripping", "Stuck thermostat, shorted element, loose wiring", "Test and replace; do not keep resetting"],
               ["Breaker trips", "Shorted element, damaged wiring, wrong breaker size", "Electrical diagnosis"],
               ["Hissing or crackling", "Scale on the elements in hard water", '<a href="/services/water-heater-flush-descaling/">Flush</a> and replace scaled elements'],
               ["Slow recovery", "Scaled or weak element, sediment on the bottom", "Replace the element, flush the tank"],
           ]},
    cta1=("Electric water heater gone cold?", "Call to reach a local provider who can test the elements and thermostats."),
    process_h="How electric water heater repair works",
    process=[
        ("Power off and verify", "The breaker is turned off and the provider confirms there is no voltage at the heater."),
        ("Test the elements", "Each element is checked with a meter for continuity and for a short to the tank."),
        ("Test the thermostats", "The upper and lower thermostats and the high-limit switch are tested."),
        ("Replace parts", "A failed element is replaced after the tank is drained below it; thermostats are replaced on the tank surface."),
        ("Refill before power", "The tank is refilled with a hot tap open so the new element is fully under water before power returns."),
        ("Test and set", "Power is restored, the heating cycle is confirmed and the thermostats are set."),
    ],
    sections=[
        ("How an electric water heater heats water",
         """<p>Most residential electric tank heaters have two <strong>heating elements</strong>, upper and lower, each controlled by its own <strong>thermostat</strong>. They usually run on a 240-volt circuit and take turns rather than running together. The upper element heats the top of the tank first, then the lower element takes over. That is why a failed upper element often means no hot water, while a failed lower element means a small amount of hot water that runs out quickly.</p>
<p>Above the upper thermostat is a <strong>high-limit switch</strong>, often called the ECO or reset button. It cuts power if the water overheats. If it trips more than once, something is wrong: a stuck thermostat or a shorted element is common.</p>"""),
        ("Hard water and heating elements",
         """<p>Scottsdale's water measures from about 16 to 25 grains per gallon, according to the city. Hard water leaves scale on the elements, which then run hotter to pass heat to the water. This often causes a hissing or crackling sound and earlier element failure. Sediment on the tank bottom can bury the lower element. Regular <a href="/services/water-heater-flush-descaling/">flushing</a>, as the City of Scottsdale's handout recommends, and low-watt-density elements help in hard water.</p>
<p>A <strong>dry-fire</strong> is the most common replacement mistake: turning power on before the tank is full burns out a new element in seconds. Always refill with a hot tap open until water flows steadily.</p>"""),
        ("When to consider a heat pump instead",
         """<p>When an old electric tank needs a major repair or keeps failing, it may be time to replace it. A <a href="/services/heat-pump-water-heater/">heat pump water heater</a> uses the same 240-volt supply on many models and, according to the U.S. Department of Energy, can be two to three times more efficient than a conventional electric resistance heater. SRP electric customers may qualify for SRP's heat pump water heater rebate.</p>"""),
    ],
    cta2=("Reset button keeps tripping?", "Call to be connected with a provider who can find the cause."),
    cost_h="What affects electric water heater repair cost",
    cost_intro="Element and thermostat repairs are usually modest. These factors move the price:",
    cost=[
        ("The part", "an element, a thermostat, a high-limit switch or wiring repair."),
        ("Draining", "replacing a lower element means draining most of the tank."),
        ("Scale and sediment", "a badly scaled tank may need flushing or make replacement the better choice."),
        ("Electrical work", "breaker, disconnect or wiring problems beyond the heater."),
        ("Age", "a heater past 10 to 12 years with several failing parts may be worth replacing."),
    ],
    diy_h="DIY or call a provider?",
    diy={"ok": ["Checking whether the breaker tripped and resetting it once", "Pressing the high-limit reset once, with the breaker off first, per the label",
                "Checking the thermostat setting", "Flushing a few gallons from the drain valve"],
         "pro": ["The breaker or reset trips again", "Testing elements and thermostats with a meter", "Any burned or melted wiring",
                 "Replacing an element if you are not comfortable draining the tank and working near 240 volts", "The tank is leaking"]},
    legal="""<p>Water heater repairs on the heater itself fall within Arizona ROC plumbing licenses (R-37, R-37R or CR-37). New circuits or panel work need a contractor licensed for electrical work. Check licenses on the ROC website. Replacing an electric water heater requires a City of Scottsdale permit; the city's handout notes that heating elements and switches in a garage must be at least 18 inches above the floor.</p>
<p>The SRP heat pump water heater rebate requires installation by a contractor licensed in Arizona for residential plumbing.</p>""",
    local=("Electric tank heaters are common in condos and townhomes near <a href=\"/locations/old-town-south-scottsdale/\">Old Town</a> and in "
           "<a href=\"/locations/tempe/\">Tempe</a>, often in interior closets. Many homes in <a href=\"/locations/fountain-hills/\">Fountain Hills</a> and "
           "<a href=\"/locations/north-scottsdale-troon-pinnacle-peak/\">North Scottsdale</a> also have electric units in garages, where a heat pump upgrade can make sense."),
    cta3=("Need your electric water heater repaired?", "Call to reach a local provider who works on electric tanks."),
    faqs=[
        ("Why is my electric water heater not heating?",
         "Common causes are a tripped breaker, a tripped high-limit reset, a failed upper element or a failed upper thermostat. If resetting the breaker or the reset button does not fix it, or it trips again, have the heater tested."),
        ("Why does my hot water run out so fast?",
         "On an electric heater, a failed lower element or lower thermostat is the usual cause. A broken dip tube, heavy sediment or a heater too small for the household are other causes."),
        ("Where is the reset button on an electric water heater?",
         "It is usually behind the upper access panel, above the upper thermostat. Turn the breaker off before removing the panel. If it trips repeatedly, a thermostat or element has likely failed."),
        ("How long do water heater elements last in hard water?",
         "Scale shortens element life. In Scottsdale's hard water, flushing the tank and using low-watt-density elements can help elements last longer."),
        ("Should I repair or replace my electric water heater?",
         "Repair a newer heater with one failed part. Consider replacement, possibly with a heat pump, if the heater is past 10 to 12 years, has several failing parts or the tank leaks."),
    ],
    sources=[SRC_HANDOUT, SRC_HARD, SRC_DOE_STORAGE, SRC_DOE_HP, SRC_SRP, SRC_PERMIT, SRC_ROC, SRC_R4],
    related=["heat-pump-water-heater", "water-heater-flush-descaling", "water-heater-replacement"],
    guides=["scottsdale-hard-water-water-heaters", "heat-pump-water-heater-srp-rebate", "what-size-water-heater"],
    service_type="Electric water heater repair",
    about_thing=("Water heating", "https://en.wikipedia.org/wiki/Water_heating"),
    mentions=[("Scottsdale, Arizona", "https://en.wikipedia.org/wiki/Scottsdale,_Arizona"),
              ("Heating element", "https://en.wikipedia.org/wiki/Heating_element"),
              ("Thermostat", "https://en.wikipedia.org/wiki/Thermostat")],
))

# ---------------------------------------------------------------- 8. Recirculation pump
PAGES.append(dict(
    slug="hot-water-recirculation-pump",
    short="Hot water recirculation",
    title="Hot Water Recirculation Pump in Scottsdale, AZ",
    desc=(f"Hot water recirculation pump installation in Scottsdale, AZ: dedicated return lines, crossover valves, "
          f"timers and on-demand pumps. Call {PHONE_DISPLAY}."),
    h1="Hot Water Recirculation Pump Installation in Scottsdale, AZ",
    lead=("Waiting a minute or more for hot water at the far bathroom wastes water and time. A recirculation system brings "
          "hot water to the tap faster. One call connects you with an independent local provider."),
    chips=["Dedicated return lines", "Under-sink crossover valves", "Timers & on-demand controls", "Independent local providers"],
    quick=("A hot water recirculation pump in Scottsdale moves hot water through the pipes so it reaches far fixtures "
           "faster. Homes with a dedicated return line use a pump at the water heater; homes without one often use a pump "
           "and an under-sink crossover valve that returns water through the cold line. Timers, temperature sensors or "
           "on-demand buttons keep the pump from running all day."),
    included_h="What a recirculation installation usually includes",
    included=[
        "Measuring the wait for hot water at the farthest fixtures",
        "Checking for an existing dedicated hot water return line",
        "Choosing a system: dedicated-line pump, crossover-valve pump or on-demand pump",
        "Installing the pump with isolation valves and a check valve",
        "Installing a crossover (bypass) valve under the farthest sink when there is no return line",
        "Adding a timer, an aquastat (temperature control) or on-demand buttons or sensors",
        "Providing an outlet for the pump where needed",
        "Setting up the built-in recirculation mode on compatible tankless heaters",
        "Insulating accessible hot water and return piping",
        "Testing the wait time and the cold-water side after installation",
    ],
    table_h="Recirculation options compared",
    table={"head": ["System", "How it works", "Best for"],
           "rows": [
               ["Dedicated return line + pump", "A separate pipe brings cooled hot water back to the heater", "Homes built with a return line; the most even results"],
               ["Pump + crossover valve", "A valve under the far sink sends cooled water back through the cold line", "Existing homes without a return line"],
               ["On-demand pump", "A button, motion sensor or app runs the pump only when needed", "Saving energy; occasional use"],
               ["Tankless with built-in recirculation", "The heater's own pump circulates on a schedule or on demand", "Tankless homes with a return line or crossover"],
               ["Point-of-use heater", "A small heater at the far fixture supplies the first hot water", "One distant fixture"],
           ]},
    cta1=("Waiting too long for hot water?", "Call to reach a local provider who can recommend a recirculation option."),
    process_h="How a recirculation installation works",
    process=[
        ("Measure the wait", "The provider times how long hot water takes at the far fixtures and traces the pipe route."),
        ("Pick the system", "A dedicated-line pump, a crossover-valve pump or an on-demand system is chosen for the home."),
        ("Install the pump", "The pump, isolation valves and check valve are installed at or near the water heater."),
        ("Install the valve or controls", "A crossover valve goes under the far sink, and a timer, sensor or buttons are set up."),
        ("Power and settings", "The pump is powered and the timer or aquastat is set to your routine."),
        ("Test", "Hot water wait times and cold-water temperature at the crossover fixture are checked."),
    ],
    sections=[
        ("Why Scottsdale homes wait so long for hot water",
         """<p>Hot water cools in the pipes between uses. The farther a bathroom is from the water heater, the more cool water has to run out before hot water arrives. Many homes in Scottsdale are single-story and spread out, with the heater in the garage at one end and the main bathroom at the other. Large homes in DC Ranch, Grayhawk, Troon and Paradise Valley can have runs long enough for a wait of a minute or more. Tankless heaters do not shorten that wait, since the water still has to travel the same pipe. The guide to <a href="/blog/hot-water-recirculation-wait-time/">how long it takes to get hot water</a> has the numbers.</p>"""),
        ("Timers, aquastats and on-demand controls",
         """<p>A pump that runs nonstop keeps the pipes hot but wastes energy, because hot pipes lose heat all the time. Controls fix that:</p>
<ul class="checks">
<li><strong>Timer:</strong> runs the pump during morning and evening routines only.</li>
<li><strong>Aquastat:</strong> turns the pump off once the water in the loop reaches a set temperature.</li>
<li><strong>On-demand:</strong> a push button, motion sensor or app runs the pump only when someone is about to use hot water.</li>
<li><strong>Insulation:</strong> pipe insulation on accessible hot and return lines slows heat loss.</li>
</ul>
<p>The U.S. Department of Energy lists insulating hot water pipes among simple ways to cut water heating costs.</p>"""),
        ("Crossover valves and the cold-water side",
         """<p>With a crossover-valve system, cooled water in the hot line returns to the heater through the cold line. The cold tap at that fixture may run lukewarm at first. A good installation sets the valve to close at the right temperature and uses controls so the pump runs only when needed. Single-handle valves and some fixtures can also allow unwanted crossover. A provider checks for that when the system is set up. See <a href="/services/tankless-water-heater-repair/">tankless repair</a> if a tankless heater acts up after adding recirculation.</p>"""),
    ],
    cta2=("Want hot water at the far bathroom faster?", "Call to be connected with a provider who installs recirculation systems."),
    cost_h="What affects recirculation pump cost",
    cost_intro="Costs depend mostly on whether the home already has a return line. These factors move the price:",
    cost=[
        ("System type", "a crossover-valve kit is simpler than adding a dedicated return line."),
        ("Pump and controls", "basic timers cost less than app-based or sensor-based on-demand systems."),
        ("Electrical", "an outlet near the heater or under the sink."),
        ("Tankless compatibility", "built-in recirculation setup or an external pump approved by the manufacturer."),
        ("Pipe access", "adding a return line through walls or an attic is the largest cost."),
    ],
    diy_h="DIY or call a provider?",
    diy={"ok": ["Timing the wait for hot water at each fixture", "Checking whether your heater has a return line connection",
                "Adjusting the timer on an existing pump", "Insulating exposed hot water pipes in the garage"],
         "pro": ["Installing a pump at the water heater", "Adding a dedicated return line", "Setting up recirculation on a tankless heater",
                 "The cold tap runs warm long after the pump stops", "Adding a new outlet"]},
    legal="""<p>Adding a recirculation pump and piping is plumbing work under Arizona ROC plumbing licenses (R-37, R-37R or CR-37). Check the license on the ROC website. Ask the provider whether the City of Scottsdale requires a permit for the specific work, such as new piping or a new circuit.</p>
<p>Tankless manufacturers may require a specific pump or setting to keep the warranty valid. Check before adding an external pump.</p>""",
    local=("Recirculation is most common in large homes in <a href=\"/locations/kierland-grayhawk-dc-ranch/\">Kierland, Grayhawk and DC Ranch</a>, "
           "<a href=\"/locations/north-scottsdale-troon-pinnacle-peak/\">North Scottsdale</a> and <a href=\"/locations/paradise-valley/\">Paradise Valley</a>, "
           "where pipe runs are long. Spread-out ranch homes in <a href=\"/locations/cave-creek/\">Cave Creek</a> often benefit too."),
    cta3=("Ready to stop waiting for hot water?", "Call to reach a local provider for a recirculation estimate."),
    faqs=[
        ("Is a hot water recirculation pump worth it?",
         "It is often worth it in large or spread-out homes where the wait is long. It saves water and time. With a timer, aquastat or on-demand control, the energy cost stays modest."),
        ("Do I need a dedicated return line?",
         "No. Homes without one can use a pump with an under-sink crossover valve that returns water through the cold line. A dedicated line gives the most even results if the home already has one."),
        ("Will a recirculation pump make my cold water warm?",
         "With a crossover-valve system, the cold tap at that fixture can run lukewarm briefly. Correct valve settings and controls keep it short."),
        ("Can I add recirculation to a tankless water heater?",
         "Yes. Many tankless models have built-in recirculation, and others work with an approved external pump. Check the manufacturer's instructions to protect the warranty."),
        ("Should the pump run all the time?",
         "Usually not. Running nonstop wastes energy. A timer, an aquastat or on-demand control runs it only when hot water is likely to be used."),
    ],
    sources=[SRC_DOE_HOTWATER, SRC_DOE_TANKLESS, SRC_EPA_WS, SRC_PERMIT, SRC_ROC, SRC_R4],
    related=["tankless-water-heater-installation", "water-heater-replacement", "tankless-water-heater-repair"],
    guides=["hot-water-recirculation-wait-time", "tankless-vs-tank-water-heater", "what-size-water-heater"],
    service_type="Hot water recirculation pump installation",
    about_thing=("Hot water", "https://en.wikipedia.org/wiki/Hot_water"),
    mentions=[("Scottsdale, Arizona", "https://en.wikipedia.org/wiki/Scottsdale,_Arizona"),
              ("Circulator pump", "https://en.wikipedia.org/wiki/Circulator_pump"),
              ("Water conservation", "https://en.wikipedia.org/wiki/Water_conservation")],
))

# ---------------------------------------------------------------- 9. Heat pump water heater
PAGES.append(dict(
    slug="heat-pump-water-heater",
    short="Heat pump water heater installation",
    title="Heat Pump Water Heater Installation Scottsdale, AZ",
    desc=(f"Heat pump water heater installation in Scottsdale, AZ: how hybrid heaters work in Valley garages, "
          f"condensate and the SRP $500 rebate. Call {PHONE_DISPLAY}."),
    h1="Heat Pump Water Heater Installation in Scottsdale, AZ",
    lead=("A heat pump water heater moves heat from the surrounding air into the tank and uses far less electricity than "
          "a standard electric tank. One call connects you with an independent local provider."),
    chips=["Hybrid electric heaters", "Garage installs", "SRP rebate guidance", "Independent local providers"],
    quick=("A heat pump water heater, also called a hybrid electric water heater, pulls heat from the air around it to heat "
           "the water. The U.S. Department of Energy says it can be two to three times more efficient than a conventional "
           "electric heater. SRP offers a $500 rebate for an ENERGY STAR heat pump water heater with a UEF of 2.8 or better, "
           "installed by an Arizona-licensed residential plumbing contractor."),
    included_h="What a heat pump water heater installation usually includes",
    included=[
        "Checking the space: air volume, clearance, airflow and temperature range",
        "Sizing by first-hour rating and household hot water use",
        "Checking the electrical circuit (many models use 240 volts) and panel capacity",
        "Removing and hauling away the old tank",
        "Setting the new heater with a drain pan where needed",
        "Running a condensate drain to an approved location",
        "Water connections, a shutoff valve, a new relief valve and discharge line",
        "An expansion tank where needed",
        "Setting the operating mode: heat pump only, hybrid or electric",
        "The City of Scottsdale permit and the paperwork needed for the SRP rebate",
    ],
    table_h="Is a heat pump water heater a good fit?",
    table={"head": ["Your situation", "Why it matters", "What it points to"],
           "rows": [
               ["Electric tank due for replacement", "Same fuel, often the same 240-volt circuit", "Strong fit"],
               ["Heater in a large garage", "Plenty of air to draw heat from", "Strong fit"],
               ["Heater in a small closet", "Not enough air volume for efficient operation", "Louvered door, ducting or another location"],
               ["SRP electric customer, home with SRP service over a year", "Eligible for SRP's rebate if other rules are met", "Check SRP's current rules"],
               ["Gas heater today", "Switching needs a 240-volt circuit and capping the gas line", "Possible; compare costs"],
               ["Garage gets very hot in summer", "Outside the DOE's 40–90 °F guidance", "Check the model's operating range; hybrid mode helps"],
           ]},
    cta1=("Thinking about a heat pump water heater?", "Call to reach a local provider who can check your garage and electrical."),
    process_h="How a heat pump water heater installation works",
    process=[
        ("Site check", "The provider checks the space, airflow, clearance, the electrical circuit and a place to drain condensate."),
        ("Sizing and estimate", "You get the model, its UEF and first-hour rating, the electrical and condensate work and the permit in writing."),
        ("Permit", "The City of Scottsdale water heater permit is pulled."),
        ("Removal and setting", "The old tank is removed, and the new heater is set with a drain pan if needed."),
        ("Connections", "Water, relief valve line, condensate drain and electrical connections are made."),
        ("Start-up", "The tank is filled before power, the mode is set and operation is checked."),
        ("Rebate paperwork", "The installer completes its part of the SRP application with the model and UEF."),
    ],
    sections=[
        ("How a heat pump water heater works",
         """<p>A heat pump water heater works like a refrigerator in reverse. A fan pulls air across an <strong>evaporator coil</strong>, a refrigerant absorbs heat from that air, and a <strong>compressor</strong> moves the heat into the tank. Because it moves heat instead of making it, the U.S. Department of Energy says it can be two to three times more efficient than a conventional electric resistance heater. Most models also have backup electric elements and modes: heat pump only, hybrid, high demand and electric only.</p>
<p>Efficiency is shown as the <strong>Uniform Energy Factor (UEF)</strong>. SRP's rebate requires a UEF of 2.8 or better. See <a href="/blog/heat-pump-water-heater-srp-rebate/">whether a heat pump water heater is worth it</a>.</p>"""),
        ("Garages, heat and air space in the Valley",
         """<p>The Department of Energy says heat pump water heaters need at least 1,000 cubic feet of air space around them and a location that stays between 40 and 90 °F year-round. Most two-car garages easily meet the air-space rule. The temperature rule is the one to think about in Scottsdale: garages often run hotter than 90 °F in summer. Check the chosen model's rated operating range; many models switch to their electric elements when air is outside that range, which still gives hot water but at lower efficiency.</p>
<p>A side benefit: the unit blows cool, dry air into the space while it runs. In a hot Scottsdale garage, many owners see that as a plus. Units also make some fan and compressor noise, so placement away from bedrooms helps.</p>"""),
        ("Condensate, closets and conversions",
         """<p>Pulling heat from the air also pulls moisture, so heat pump water heaters produce <strong>condensate</strong> that needs a drain line to a floor drain, a sink or outdoors, or a condensate pump. In a closet, the unit needs enough airflow, often through a louvered door or ducting. Check the manufacturer's minimum room size.</p>
<p>Switching from a gas heater means adding a 240-volt circuit if one is not there and capping the gas line. Some newer 120-volt models plug into a standard outlet, which can simplify a gas-to-electric switch. See <a href="/services/water-heater-replacement/">water heater replacement</a> to compare all the options.</p>"""),
        ("The SRP heat pump water heater rebate",
         """<p>SRP lists these requirements for its residential heat pump water heater rebate, currently $500:</p>
<ul class="checks">
<li>You are a permanent SRP residential electric customer, and the home has had SRP electric service for more than a year.</li>
<li>The unit is ENERGY STAR labeled with a UEF of 2.8 or better and replaces your current water heater.</li>
<li>A contractor licensed in Arizona for residential plumbing installs it.</li>
<li>New construction does not qualify; the rebate is available once every 10 years per customer.</li>
<li>The application is submitted within six months of installation, and SRP may inspect the unit.</li>
</ul>
<p>SRP's page lists an installation deadline of April 30, 2027 for the current program. Check SRP's site for the latest amount and terms before buying. APS customers should check APS programs separately.</p>"""),
    ],
    cta2=("Want help with the SRP rebate?", "Call to be connected with a provider who installs heat pump water heaters."),
    cost_h="What affects heat pump water heater cost",
    cost_intro="Heat pump water heaters cost more upfront than standard tanks but use much less electricity. These factors move the price:",
    cost=[
        ("Model and size", "tank size, first-hour rating, UEF and voltage (240-volt or 120-volt)."),
        ("Electrical work", "a new 240-volt circuit or panel capacity when switching from gas."),
        ("Condensate", "a drain line or a condensate pump."),
        ("Location", "closet installs may need ducting or a louvered door."),
        ("Rebates", "SRP's rebate lowers the net cost for eligible customers."),
        ("Permit and disposal", "the city permit, plus removing and recycling the old heater."),
    ],
    diy_h="DIY or call a provider?",
    diy={"ok": ["Measuring the space and checking for a nearby drain", "Checking your SRP or APS account and rebate eligibility",
                "Comparing UEF and first-hour ratings on ENERGY STAR", "Cleaning the unit's air filter, per the manual, after installation"],
         "pro": ["Installation, which SRP's rebate requires a licensed contractor to do", "New 240-volt circuits", "Gas-to-electric conversion and capping the gas line",
                 "Condensate drain routing", "Permit and inspection"]},
    legal="""<p>Replacing a water heater with a heat pump model requires a City of Scottsdale water heater permit. SRP's rebate requires installation by a contractor licensed in Arizona to install residential plumbing (ROC R-37, R-37R or CR-37). Electrical changes may need a licensed electrical contractor. Check licenses on the ROC website.</p>
<p>Keep the paid, itemized invoice with the installation date and address; SRP's application asks for it.</p>""",
    local=("Large garages in <a href=\"/locations/mccormick-ranch-gainey-ranch-scottsdale-ranch/\">McCormick Ranch and Scottsdale Ranch</a> and "
           "<a href=\"/locations/kierland-grayhawk-dc-ranch/\">Kierland, Grayhawk and DC Ranch</a> suit heat pump water heaters well. "
           "Check which utility serves your home: much of the area is SRP territory, while parts of the Valley are served by APS. "
           "Homes in <a href=\"/locations/fountain-hills/\">Fountain Hills</a> and <a href=\"/locations/tempe/\">Tempe</a> should confirm their electric provider before counting on a rebate."),
    cta3=("Ready for a heat pump water heater?", "Call to reach a local provider for sizing, electrical checks and rebate paperwork."),
    faqs=[
        ("Do heat pump water heaters work in hot Arizona garages?",
         "They can. The Department of Energy's guidance is a space between 40 and 90 °F with at least 1,000 cubic feet of air. Scottsdale garages often exceed 90 °F in summer, so check the model's operating range; many switch to electric elements when it is too hot or cold."),
        ("How much is the SRP heat pump water heater rebate?",
         "SRP lists $500 for an ENERGY STAR heat pump water heater with a UEF of 2.8 or better, installed by an Arizona-licensed residential plumbing contractor and submitted within six months. Check SRP's site for current terms."),
        ("Are heat pump water heaters noisy?",
         "They make some fan and compressor noise, similar to a small air conditioner or a dehumidifier. Garage installs usually avoid problems."),
        ("Can I replace a gas water heater with a heat pump?",
         "Yes, but you may need a new 240-volt circuit and the gas line capped. Some 120-volt models plug into a standard outlet, which can make the switch easier."),
        ("Does a heat pump water heater need a drain?",
         "Yes. It produces condensate that must drain to a floor drain, sink, outdoors or a condensate pump."),
        ("How long do heat pump water heaters last?",
         "Lifespans are similar to or longer than standard tanks with good maintenance. Flushing for Scottsdale's hard water and cleaning the air filter help."),
    ],
    sources=[SRC_DOE_HP, SRC_SRP, SRC_ESTAR, SRC_DOE_SIZE, SRC_HANDOUT, SRC_PERMIT, SRC_ROC, SRC_R4],
    related=["water-heater-replacement", "electric-water-heater-repair", "expansion-tank-relief-valve"],
    guides=["heat-pump-water-heater-srp-rebate", "what-size-water-heater", "water-heater-replacement-cost-factors"],
    service_type="Heat pump water heater installation",
    about_thing=("Heat pump water heater", "https://en.wikipedia.org/wiki/Heat_pump_water_heater"),
    mentions=[("Scottsdale, Arizona", "https://en.wikipedia.org/wiki/Scottsdale,_Arizona"),
              ("Salt River Project", "https://en.wikipedia.org/wiki/Salt_River_Project"),
              ("Energy Star", "https://en.wikipedia.org/wiki/Energy_Star")],
))

# ---------------------------------------------------------------- 10. Expansion tank & relief valve
PAGES.append(dict(
    slug="expansion-tank-relief-valve",
    short="Expansion tank service",
    title="Water Heater Expansion Tank in Scottsdale, AZ",
    desc=(f"Water heater expansion tank and relief valve service in Scottsdale, AZ: thermal expansion, T&P valves "
          f"and pressure regulators. Call {PHONE_DISPLAY}."),
    h1="Expansion Tank & Relief Valve Service in Scottsdale, AZ",
    lead=("A dripping relief valve, banging pipes or high water pressure often trace to thermal expansion. An expansion "
          "tank, a working relief valve and the right pressure protect your heater. One call connects you with an independent local provider."),
    chips=["Expansion tanks", "T&P relief valves", "Pressure regulators", "Independent local providers"],
    quick=("An expansion tank gives heated water somewhere to go. When water heats it expands, and in a home with a pressure "
           "regulator or check valve that extra volume raises pressure until the temperature and pressure (T&amp;P) relief valve "
           "drips. Installing or recharging an expansion tank, testing the relief valve and checking the pressure regulator "
           "usually stop the problem."),
    included_h="What expansion tank and relief valve service usually includes",
    included=[
        "Measuring static water pressure with a gauge, and watching pressure during a heating cycle",
        "Checking for a pressure regulator (PRV) or check valve that closes the system",
        "Installing a correctly sized thermal expansion tank",
        "Setting the expansion tank's air precharge to match the home's water pressure",
        "Checking an existing tank for a failed bladder",
        "Testing and replacing the T&amp;P relief valve",
        "Checking the relief valve discharge line against the city's rules",
        "Replacing a failed pressure regulator",
        "Supporting the expansion tank so it does not stress the piping",
    ],
    table_h="Pressure problems and likely causes",
    table={"head": ["What you notice", "Likely cause", "What helps"],
           "rows": [
               ["Relief valve drips after the heater runs", "Thermal expansion in a closed system", "Install or recharge an expansion tank"],
               ["Relief valve drips all the time", "Worn valve, or high street pressure", "Replace the valve; check or replace the regulator"],
               ["Banging pipes when taps close", "Water hammer from high pressure", "Lower pressure; add arrestors"],
               ["Toilet fill valves and faucets fail often", "High water pressure", "Check or replace the regulator"],
               ["Expansion tank full of water when tapped", "Failed bladder or lost air charge", "Replace the expansion tank"],
               ["Pressure creeps up overnight", "Failed regulator or thermal expansion", "Pressure test; regulator or tank"],
           ]},
    cta1=("Relief valve dripping?", "Call to reach a local provider who can test pressure and thermal expansion."),
    process_h="How pressure and expansion service works",
    process=[
        ("Measure pressure", "A gauge on a hose bib shows static pressure; some providers leave a gauge to record the highest pressure."),
        ("Find the closed system", "The provider checks for a pressure regulator, a check valve or a meter backflow device."),
        ("Size the tank", "The expansion tank is sized from the water heater's capacity and the home's pressure."),
        ("Install and precharge", "The tank's air charge is set to match house pressure before it is installed on the cold line."),
        ("Relief valve", "The T&amp;P valve is tested and replaced if it leaks or is old."),
        ("Recheck", "Pressure is checked again through a heating cycle."),
    ],
    sections=[
        ("Thermal expansion explained",
         """<p>Water expands as it heats. A 50-gallon tank heated from cold can gain a noticeable amount of volume. In an open system, that extra water pushes back into the city main. Most homes today have a <strong>pressure-reducing valve (PRV)</strong>, a check valve or a backflow device that blocks that path, making the system <strong>closed</strong>. The extra volume then has nowhere to go, and pressure spikes each time the heater runs.</p>
<p>A <strong>thermal expansion tank</strong> is a small tank on the cold supply with an air cushion behind a rubber bladder. As pressure rises, water pushes into the tank and compresses the air, keeping house pressure steady. Read more in <a href="/blog/expansion-tank-relief-valve-guide/">what an expansion tank does on a water heater</a>.</p>"""),
        ("The T&amp;P relief valve: the safety device to protect",
         """<p>The <strong>temperature and pressure relief valve</strong> on top or on the side of the heater opens if the tank gets too hot or the pressure gets too high. Residential T&amp;P valves are commonly rated to open at about 150 psi or 210 °F. A valve that drips is either doing its job because of high pressure, or it is worn.</p>
<p>The City of Scottsdale's handout says to replace the relief valve with a new one when the heater is replaced, and to test it periodically by lifting the lever. Its discharge line must be at least 3/4 inch, end outside the building 6 to 24 inches above grade, point down and drain without traps. Never cap or plug a relief valve or its line.</p>"""),
        ("Water pressure and pressure regulators",
         """<p>High pressure wears out faucets, toilet fill valves, appliance hoses and water heaters. Model plumbing codes generally call for a pressure regulator when street pressure exceeds 80 psi. Many plumbers aim for about 50 to 70 psi in the house. A <strong>pressure regulator</strong> near where the main line enters the home lowers street pressure. Regulators wear out, and a failed one can let pressure creep up. A gauge on a hose bib tells you a lot. See <a href="/services/water-heater-leak-repair/">water heater leak repair</a> if the relief valve has already caused water damage.</p>"""),
    ],
    cta2=("Pipes banging or pressure too high?", "Call to be connected with a provider who can test and fix water pressure."),
    cost_h="What affects expansion tank and relief valve cost",
    cost_intro="These are among the smaller water heater jobs. These factors move the price:",
    cost=[
        ("Expansion tank size", "sized to the water heater and house pressure."),
        ("Relief valve", "replacing the valve and, if needed, the discharge line."),
        ("Pressure regulator", "replacing a failed regulator adds parts and labor."),
        ("Access and piping", "space near the heater and how the tank is supported."),
        ("Combined service", "pairing with a flush or a new heater can save a separate visit."),
    ],
    diy_h="DIY or call a provider?",
    diy={"ok": ["Checking pressure with an inexpensive gauge on a hose bib", "Tapping the expansion tank: it should sound hollow at the top",
                "Testing the relief valve lever briefly, per the heater's manual", "Placing a bucket under a dripping discharge line while you call"],
         "pro": ["Pressure is above 80 psi or the relief valve keeps dripping", "Installing or replacing an expansion tank",
                 "Replacing the T&amp;P valve or the pressure regulator", "The discharge line does not meet the city's rules", "Water has damaged nearby surfaces"]},
    legal="""<p>Relief valve, expansion tank and pressure regulator work is plumbing work under Arizona ROC plumbing licenses (R-37, R-37R or CR-37). Check the license on the ROC website. When a water heater is replaced, the City of Scottsdale's permit inspection covers the relief valve and its discharge line.</p>
<p>Water damage from a discharging relief valve may or may not be covered by homeowners insurance depending on the policy. Fixing the pressure problem prevents repeat damage.</p>""",
    local=("Homes with pressure regulators are common across <a href=\"/locations/north-scottsdale-troon-pinnacle-peak/\">North Scottsdale</a> and "
           "<a href=\"/locations/kierland-grayhawk-dc-ranch/\">Kierland, Grayhawk and DC Ranch</a>, so expansion tanks are standard there. "
           "Hillside homes in <a href=\"/locations/fountain-hills/\">Fountain Hills</a> and <a href=\"/locations/paradise-valley/\">Paradise Valley</a> "
           "can see higher street pressure at lower elevations."),
    cta3=("Need an expansion tank or relief valve checked?", "Call to reach a local provider who can test your water pressure."),
    faqs=[
        ("Do I need an expansion tank on my water heater?",
         "If your home has a pressure regulator, check valve or backflow device, it is a closed system, and an expansion tank is usually needed to control thermal expansion. Many installers add one with every new heater."),
        ("Why is my water heater relief valve dripping?",
         "Common causes are thermal expansion in a closed system, high street pressure, an overheated tank or a worn valve. Measure pressure first; replacing the valve alone may not stop it."),
        ("How do I know if my expansion tank is bad?",
         "Tap it: the top half should sound hollow. If it sounds full, or water comes out of the air valve, the bladder has likely failed and the tank needs replacing."),
        ("What water pressure is too high?",
         "Model plumbing codes generally call for a pressure regulator above 80 psi. Many homes are set between about 50 and 70 psi."),
        ("Can I cap a dripping relief valve?",
         "No. The relief valve protects against a tank explosion. Find and fix the cause of the dripping instead."),
    ],
    sources=[SRC_HANDOUT, SRC_DOE_STORAGE, SRC_PERMIT, SRC_ROC, SRC_R4],
    related=["water-heater-leak-repair", "water-heater-replacement", "water-heater-flush-descaling"],
    guides=["expansion-tank-relief-valve-guide", "why-is-my-water-heater-leaking", "scottsdale-water-heater-permit"],
    service_type="Water heater expansion tank and relief valve service",
    about_thing=("Expansion tank", "https://en.wikipedia.org/wiki/Expansion_tank"),
    mentions=[("Scottsdale, Arizona", "https://en.wikipedia.org/wiki/Scottsdale,_Arizona"),
              ("Relief valve", "https://en.wikipedia.org/wiki/Relief_valve"),
              ("Thermal expansion", "https://en.wikipedia.org/wiki/Thermal_expansion")],
))
