"""Build 4, Part B: four blog posts (Blog Post Criteria doc)."""
from posts_a import (S_HANDOUT, S_HARD, S_PERMIT, S_ROC, S_DOE_STORAGE, S_SCOTTS_WATER,  # noqa: F401
                     W_WH, W_SCOTTS, W_HARD, W_RELIEF)

S_PERMIT2 = ("City of Scottsdale – Permit Services", "https://scottsdaleaz.gov/planning-development/permit-services")
S_ROC_CLASS = ("Arizona Registrar of Contractors – License Classifications (handyman exemption)", "https://roc.az.gov/license-classifications-page")
S_ARS_1121 = ("Arizona Revised Statutes § 32-1121 – Contractor license exemptions", "https://www.azleg.gov/ars/32/01121.htm")
S_PHX = ("City of Phoenix – Residential Permits", "https://phoenix.gov:443/pdd/development/permits/residential")
S_SWGAS = ("Southwest Gas – Safety", "https://swgas.com/safety")
S_MDH = ("Minnesota Department of Health – Hydrogen Sulfide in Well Water",
         "https://www.health.state.mn.us/communities/environment/water/wells/waterquality/hydrosulfide.html")

POSTS = []

# ===================================================================== 5. Permit
POSTS.append(dict(
    slug="scottsdale-water-heater-permit",
    category="Buying & Replacement",
    title="Do You Need a Permit to Replace a Water Heater?",
    desc="Do you need a permit to replace a water heater in Scottsdale? Yes. Who can pull it, what the inspector checks, fines and how nearby towns differ.",
    h1="Do You Need a Permit to Replace a Water Heater in Scottsdale?",
    crumb="Water Heater Permit",
    card="What the City of Scottsdale requires, who can pull the permit and what the inspector checks.",
    alt="Do you need a permit to replace a water heater guide graphic",
    short_answer=("Yes, you need a permit to replace a water heater in Scottsdale. The City of Scottsdale lists water heater "
                  "replacement, gas or electric, under its minimum plumbing permit. The homeowner or a licensed contractor can "
                  "pull it, and the city says work done without a required permit is fined at double the permit fee."),
    opening=("A water heater swap can look like a simple appliance change, but the city treats it as plumbing and, for gas "
             "heaters, gas work. That is why a permit and inspection are required. Scottsdale Heater Pros can connect you with a local "
             f'provider for <a href="/services/water-heater-replacement/">water heater replacement in Scottsdale</a> who handles the permit. '
             "This guide explains what the permit covers, what the inspector looks for and how the rules differ in nearby cities."),
    scope="This is general information, not legal advice. Permit rules change; confirm current requirements with your city or town.",
    sections=[
        ("Do you need a permit to replace a water heater?",
         """<p>In Scottsdale, yes. The City of Scottsdale's home improvement page lists water heater replacement, gas or electric, as work covered by its minimum plumbing permit, along with replacing plumbing fixtures in the same location and replacing water lines for a single-family home. Its permit services page says work done without a required permit is fined an amount equal to double the permit fee.</p>
<p>Most cities and towns in Arizona require some kind of permit or inspection for water heater replacement, but the details differ. See the comparison below.</p>"""),
        ("Why a water heater needs a permit",
         """<p>A water heater combines water pressure, high temperature and, often, gas and exhaust. A mistake can lead to a scald, a flooded garage, a gas leak or carbon monoxide entering the home. The permit and inspection exist to check the safety items that are easy to get wrong:</p>
<ul class="checks">
<li><strong>The temperature and pressure (T&amp;P) relief valve</strong> and its discharge line</li>
<li><strong>Venting and combustion air</strong> on gas heaters</li>
<li><strong>Gas connections</strong>, including the shutoff, connector and leak test</li>
<li><strong>Ignition height</strong> in garages, so fumes on the floor cannot reach a flame or switch</li>
<li><strong>Location rules</strong>, such as where gas heaters may go</li>
</ul>"""),
        ("Who can pull a water heater permit in Scottsdale?",
         """<p>The City of Scottsdale's water heater handout says the homeowner or a licensed contractor may obtain the permit. Permit requests go through the city's online planning and permitting portal, Scottsdale SPUR, according to its permit services page.</p>
<p>If you hire someone, the permit matters for licensing too. The Arizona Registrar of Contractors says a license is generally required when labor and materials exceed $1,000 or when a permit is required, whatever the price. Because Scottsdale requires a permit for water heater replacement, the person you hire should hold an ROC license, such as a residential plumbing class (R-37 or R-37R) or the dual CR-37. Check the license number on the ROC website.</p>"""),
        ("What does the inspector check?",
         """<p>The City of Scottsdale's water heater replacement handout lists the items it expects. These are the main ones:</p>
<div class="tablewrap"><table><thead><tr><th scope="col">Item</th><th scope="col">What the city's handout calls for</th></tr></thead><tbody>
<tr><td>T&amp;P relief valve</td><td>Replace it with a new valve when the heater is replaced</td></tr>
<tr><td>Relief valve discharge line</td><td>At least 3/4 inch, ends outside 6 to 24 inches above grade, points down, drains without traps</td></tr>
<tr><td>Garage installs</td><td>Pilots, burners, heating elements and switches at least 18 inches above the floor</td></tr>
<tr><td>Gas venting</td><td>Proper venting with a vent collar, and enough combustion air</td></tr>
<tr><td>Gas connection</td><td>An approved gas valve and flexible connector</td></tr>
<tr><td>Location</td><td>No gas heaters in bedrooms or bathrooms, or spaces reached only through them, unless direct vent</td></tr>
<tr><td>Shutoff and unions</td><td>A shutoff valve on the cold inlet and unions within 12 inches of the heater</td></tr>
<tr><td>Fuel</td><td>Natural gas and propane heaters are not interchangeable</td></tr>
<tr><td>Inspection card</td><td>Kept visible near the heater</td></tr>
</tbody></table></div>"""),
        ("What happens if you replace a water heater without a permit?",
         """<p>The most direct cost in Scottsdale is the fine: double the permit fee, according to the city. There are other risks too. An uninspected installation may hide a blocked T&amp;P valve line, poor combustion air or a backdrafting vent until something fails. A missing permit can also come up when you sell the home, or when an insurer looks into a claim after a leak or fire. Getting the permit costs far less than fixing any of those.</p>"""),
        ("Do you need a permit for an emergency replacement?",
         """<p>An emergency does not remove the permit requirement. If your heater fails and you need hot water quickly, the provider can usually install the heater and pull the permit right away so the inspection follows. Ask the provider to confirm that the permit is included in the written estimate.</p>"""),
        ("How permit rules differ around Scottsdale",
         """<p>If you live near the city line, check which jurisdiction you are in. Your water or tax bill usually tells you.</p>
<div class="tablewrap"><table><thead><tr><th scope="col">Area</th><th scope="col">Who issues the permit</th><th scope="col">Note</th></tr></thead><tbody>
<tr><td>Scottsdale</td><td>City of Scottsdale</td><td>Minimum plumbing permit for gas or electric replacement</td></tr>
<tr><td>Phoenix (including Arcadia and parts of Kierland)</td><td>City of Phoenix</td><td>Phoenix says a DIY electric water heater replacement needs a permit, and none is needed if a licensed contractor does it</td></tr>
<tr><td>Paradise Valley</td><td>Town of Paradise Valley</td><td>Check with the town</td></tr>
<tr><td>Fountain Hills</td><td>Town of Fountain Hills</td><td>Check with the town</td></tr>
<tr><td>Tempe</td><td>City of Tempe</td><td>Check with the city</td></tr>
<tr><td>Cave Creek</td><td>Town of Cave Creek</td><td>Check with the town</td></tr>
</tbody></table></div>"""),
        ("Permits for tankless and heat pump conversions",
         """<p>Switching to a <a href="/services/tankless-water-heater-installation/">tankless</a> or <a href="/services/heat-pump-water-heater/">heat pump</a> heater is still a water heater replacement, but it often adds gas piping, venting or electrical work that may need its own review. Ask the provider which permits apply to the whole job, not just the heater. Compare the options in <a href="/blog/tankless-vs-tank-water-heater/">tankless vs tank water heaters</a> and the <a href="/blog/heat-pump-water-heater-srp-rebate/">heat pump water heater and SRP rebate guide</a>.</p>"""),
        ("How to make the permit and inspection go smoothly",
         """<ol class="steps">
<li><strong>Hire a licensed contractor</strong> and check the ROC number.</li>
<li><strong>Ask that the permit be on the estimate,</strong> including who pulls it.</li>
<li><strong>Clear the area</strong> around the heater so the inspector can see the connections.</li>
<li><strong>Keep the inspection card</strong> near the heater, as the city's handout says.</li>
<li><strong>Keep the paperwork</strong> with your home records for resale and insurance.</li>
</ol>"""),
    ],
    cta1=("Need a water heater replaced with the permit handled?", "Call to be connected with a local provider."),
    local=('Older homes in <a href="/locations/old-town-south-scottsdale/">Old Town and South Scottsdale</a> often need relief valve line and venting updates to pass. '
           'Homes in <a href="/locations/arcadia-phoenix/">Arcadia</a> follow Phoenix rules, and <a href="/locations/paradise-valley/">Paradise Valley</a> and '
           '<a href="/locations/fountain-hills/">Fountain Hills</a> issue their own permits.'),
    related_reading=('Budgeting for the job? Read <a href="/blog/water-heater-replacement-cost-factors/">what affects water heater replacement cost</a>. '
                     'Replacing because of a leak? See <a href="/blog/why-is-my-water-heater-leaking/">why water heaters leak</a>.'),
    call_when="""<ul class="checks">
<li>Your water heater needs replacing and you want the permit handled</li>
<li>You are switching to tankless or heat pump</li>
<li>The relief valve line, venting or gas connection may not meet current rules</li>
<li>You are not sure which city or town issues your permit</li>
</ul>""",
    final_cta="Need a permitted water heater replacement in Scottsdale?",
    faq_h="Water heater permit questions",
    faqs=[
        ("Can a homeowner pull a water heater permit in Scottsdale?",
         "Yes. The City of Scottsdale's water heater handout says the homeowner or a licensed contractor may obtain the permit."),
        ("Does a handyman need a license to replace a water heater in Arizona?",
         "Generally yes, when a permit is required. The Arizona Registrar of Contractors says a license is required if labor and materials exceed $1,000 or a permit is required."),
        ("Do I need a permit to replace an electric water heater?",
         "In Scottsdale, yes; the city's minimum plumbing permit covers gas or electric replacement. Phoenix says a DIY electric replacement needs a permit but one done by a licensed contractor does not."),
        ("What is the fine for no permit in Scottsdale?",
         "The City of Scottsdale says work done without a required permit is fined an amount equal to double the permit fee."),
        ("Is a permit needed to replace a water heater in the same spot?",
         "Yes in Scottsdale. The city's online water heater permit is for replacement in the same location; moving the heater may need more review."),
    ],
    sources=[S_PERMIT, S_PERMIT2, S_HANDOUT, S_ROC_CLASS, S_ARS_1121, S_PHX],
    related_cards=["water-heater-replacement-cost-factors", "tankless-vs-tank-water-heater"],
    about=W_WH, mentions=[W_SCOTTS, W_RELIEF],
    money="/services/water-heater-replacement/",
    keyword="do you need a permit to replace a water heater (480/1)",
))

# ===================================================================== 6. Pilot light
POSTS.append(dict(
    slug="pilot-light-keeps-going-out",
    category="Repairs & Problems",
    title="Water Heater Pilot Light Keeps Going Out: Causes",
    desc="Water heater pilot light keeps going out? Thermocouple, dirty pilot, drafts, flame arrestor and gas supply causes, how to relight safely and when to call.",
    h1="Why Does My Water Heater Pilot Light Keep Going Out?",
    crumb="Pilot Light Keeps Going Out",
    card="The thermocouple, drafts, clogged air intakes and gas problems that put a pilot out, and what fixes them.",
    alt="Water heater pilot light keeps going out guide graphic",
    short_answer=("If your water heater pilot light keeps going out, the most common cause is a worn or misaligned thermocouple, the "
                  "small probe that holds the gas valve open. Other causes are a dirty pilot tube, drafts, a clogged flame arrestor on "
                  "newer heaters, low gas supply and venting problems. If you smell gas, do not relight it; leave and call Southwest Gas or 911."),
    opening=("A pilot that goes out means no hot water, and relighting it over and over is not a fix. The good news is that the cause "
             "is usually a small, affordable part. Scottsdale Heater Pros can connect you with a local provider for "
             f'<a href="/services/gas-water-heater-repair/">gas water heater repair in Scottsdale</a>. This guide explains why pilots go out, '
             "how to relight one safely and when it is time to call."),
    sections=[
        ("Why does a water heater pilot light keep going out?",
         """<p>A pilot goes out when the flame is too weak, gets blown out, or the safety system shuts the gas off. These are the usual causes:</p>
<div class="tablewrap"><table><thead><tr><th scope="col">Cause</th><th scope="col">What happens</th><th scope="col">Typical fix</th></tr></thead><tbody>
<tr><td>Worn or bent thermocouple</td><td>It stops making enough voltage to hold the gas valve open</td><td>Replace or reposition it</td></tr>
<tr><td>Dirty pilot tube or orifice</td><td>The flame is small or yellow and does not heat the thermocouple</td><td>Clean or replace the pilot assembly</td></tr>
<tr><td>Drafts</td><td>Air from an open garage door or fan blows the flame out</td><td>Block the draft; check the burner cover</td></tr>
<tr><td>Clogged flame arrestor</td><td>Dust and lint starve the burner of air on newer heaters</td><td>Clean the intake; find why the cutoff tripped</td></tr>
<tr><td>Tripped thermal cutoff</td><td>The safety device shuts the gas down after overheating</td><td>Diagnose the cause before resetting</td></tr>
<tr><td>Gas supply problem</td><td>Low pressure, an empty propane tank or a partly closed valve</td><td>Restore supply; check pressure</td></tr>
<tr><td>Failing gas control valve</td><td>The valve does not hold open even with a good thermocouple</td><td>Replace the valve</td></tr>
<tr><td>Venting or backdraft</td><td>Exhaust spills back and smothers the flame</td><td>Turn off and have the vent checked</td></tr>
</tbody></table></div>"""),
        ("What does a thermocouple do?",
         """<p>A <strong>thermocouple</strong> is a thin metal probe that sits in the pilot flame. When heated, it produces a tiny electrical voltage that tells the gas control valve it is safe to keep gas flowing. If the flame goes out, the thermocouple cools and the valve shuts the gas off. That is a safety feature. If the thermocouple is worn, dirty or bent out of the flame, it cools even while the pilot is lit, so the valve shuts and the pilot goes out. Some heaters use a <strong>thermopile</strong>, a stack of thermocouples, instead.</p>"""),
        ("Flame arrestors and thermal cutoffs on newer gas heaters",
         """<p>Most gas water heaters made in the last two decades are built to resist igniting flammable vapors (FVIR). They pull combustion air through a <strong>flame arrestor screen</strong> near the base and include a <strong>thermal cutoff</strong> that shuts the burner down if it overheats. In a dusty garage, lint and dirt can clog the intake. The burner then runs hot and the cutoff trips, so the pilot will not stay lit. Gently vacuuming around the base can help, but a tripped cutoff means something caused overheating, and that needs a diagnosis.</p>"""),
        ("How to relight a water heater pilot light safely",
         """<p>Always follow the lighting instructions printed on your heater's label; they differ by model. In general:</p>
<ol class="steps">
<li><strong>Check for gas smell first.</strong> If you smell gas, stop, leave the house and call Southwest Gas or 911 from outside.</li>
<li><strong>Turn the control to "off"</strong> and wait the time the label gives, often several minutes, for gas to clear.</li>
<li><strong>Set the control to "pilot"</strong> and hold it down as the label directs.</li>
<li><strong>Light the pilot</strong> with the built-in igniter button, or as the label describes.</li>
<li><strong>Keep holding</strong> for the time the label gives, usually about a minute, then release and check that the pilot stays lit.</li>
<li><strong>Turn the control to "on"</strong> and set the temperature.</li>
</ol>
<p>If the pilot goes out when you release the knob, the thermocouple or gas valve is the likely cause. Do not keep trying; have it checked.</p>"""),
        ("Where is the pilot light on a water heater?",
         """<p>On a standing-pilot gas heater, the pilot is behind a small access panel near the bottom, under the gas control valve. Many newer heaters have a sealed combustion chamber with a sight glass, so you look through a small window instead of opening the chamber. Electronic-ignition and power-vent heaters may have no standing pilot at all; they light on demand and show a status light or code instead.</p>"""),
        ("Is it safe if the pilot keeps going out?",
         """<p>A pilot going out is usually a safety system doing its job, not a danger in itself: the gas valve shuts off when the flame is lost. The danger signs are different. A gas smell, soot or scorch marks near the top of the heater, a melted part near the draft hood, or an exhaust smell can point to a gas leak or backdrafting. Southwest Gas says to leave the area and call 911 and Southwest Gas if you suspect a leak. A working carbon monoxide alarm is good protection in any home with gas appliances.</p>"""),
        ("Can drafts and Scottsdale garages cause pilot problems?",
         """<p>Yes. Many Scottsdale heaters sit in garages, where an open door, a fan, a monsoon gust or a nearby air handler can disturb the flame. Dust from desert yards and garage storage also clogs flame arrestors. The City of Scottsdale's water heater handout asks owners to keep the area around the heater clear of stored items, and requires pilots and burners in garages to be at least 18 inches above the floor. Keeping the base clean and the area clear helps the burner breathe.</p>"""),
        ("How to keep a pilot light from going out",
         """<ul class="checks">
<li><strong>Keep the base clean:</strong> vacuum dust and lint from around the air intake.</li>
<li><strong>Keep the area clear:</strong> no boxes, rags or chemicals near the heater.</li>
<li><strong>Block drafts:</strong> keep fans and open doors from blowing on the burner area.</li>
<li><strong>Check propane levels</strong> if your home uses propane.</li>
<li><strong>Flush sediment:</strong> it helps the burner and controls work normally; see <a href="/blog/scottsdale-hard-water-water-heaters/">Scottsdale hard water and water heaters</a>.</li>
<li><strong>Schedule a check</strong> if the pilot has gone out more than once.</li>
</ul>"""),
    ],
    cta1=("Pilot won't stay lit?", "Call to be connected with a provider who repairs gas pilots and controls."),
    local=('Garage heaters in <a href="/locations/old-town-south-scottsdale/">South Scottsdale</a> and <a href="/locations/arcadia-phoenix/">Arcadia</a> often have older venting and draft problems. '
           'Closet heaters in <a href="/locations/mccormick-ranch-gainey-ranch-scottsdale-ranch/">McCormick Ranch and Gainey Ranch</a> need good combustion air, and '
           '<a href="/locations/cave-creek/">Cave Creek</a> has more propane heaters.'),
    related_reading=('If the heater also rumbles, read <a href="/blog/water-heater-popping-noise/">what popping and rumbling mean</a>. '
                     'If the heater is old and failing in several ways, see <a href="/blog/water-heater-replacement-cost-factors/">what affects replacement cost</a> '
                     'and <a href="/blog/tankless-vs-tank-water-heater/">tankless vs tank options</a>.'),
    call_when="""<ul class="checks">
<li>The pilot goes out again after relighting</li>
<li>The pilot lights but the burner will not fire</li>
<li>There are soot or scorch marks, or an exhaust smell</li>
<li>You smell gas: leave first and call Southwest Gas or 911</li>
<li>A newer heater will not relight after the burner shut down</li>
</ul>""",
    final_cta="Water heater pilot light keeps going out in Scottsdale?",
    faq_h="Pilot light questions",
    faqs=[
        ("How do I know if my thermocouple is bad?",
         "If the pilot lights while you hold the control down but goes out when you release it, the thermocouple is the likely cause. A provider can test it with a meter and check its position in the flame."),
        ("Can I relight a pilot light without an igniter?",
         "Some older heaters are lit with a long lighter through an access port, as the label describes. If your igniter is broken, have it replaced rather than improvising."),
        ("Why does my pilot go out when it is windy?",
         "Drafts from open garage doors, fans or gusts can blow out a small pilot flame. Blocking the draft and making sure the burner cover is in place usually helps."),
        ("Is a pilot light going out dangerous?",
         "Usually not, because the gas valve shuts off when the flame goes out. A gas smell, soot or an exhaust smell are danger signs that need a professional."),
        ("Should I replace a water heater if the pilot keeps going out?",
         "Not usually. A thermocouple or pilot assembly is a small repair. Replacement makes sense if the gas valve fails on an older heater or the tank is leaking."),
    ],
    sources=[S_HANDOUT, S_SWGAS, S_ROC, S_DOE_STORAGE],
    related_cards=["water-heater-popping-noise", "water-heater-replacement-cost-factors"],
    about=("Pilot light", "https://en.wikipedia.org/wiki/Pilot_light"),
    mentions=[("Thermocouple", "https://en.wikipedia.org/wiki/Thermocouple"), W_WH],
    money="/services/gas-water-heater-repair/",
    keyword="water heater pilot light keeps going out (1,300/25)",
))

# ===================================================================== 7. Rotten eggs
POSTS.append(dict(
    slug="hot-water-smells-like-rotten-eggs",
    category="Maintenance & Hard Water",
    title="Why Does My Hot Water Smell Like Rotten Eggs?",
    desc="Hot water smells like rotten eggs? It is usually the water heater's magnesium anode reacting with bacteria. How to confirm it and fix it safely.",
    h1="Why Does My Hot Water Smell Like Rotten Eggs?",
    crumb="Rotten-Egg Smell",
    card="Why only the hot water smells, what the anode rod has to do with it and how the smell is fixed.",
    alt="Hot water smells like rotten eggs guide graphic",
    short_answer=("If your hot water smells like rotten eggs but the cold water does not, the cause is almost always inside the water "
                  "heater. Bacteria in the warm tank and the heater's magnesium anode rod can produce hydrogen sulfide gas. The usual "
                  "fix is to flush and disinfect the tank and swap the magnesium anode for an aluminum or powered anode."),
    opening=("A sulfur smell from the shower is unpleasant, but it is a common problem with a known fix. The first step is finding "
             "out whether the smell is in the hot water only. Scottsdale Heater Pros can connect you with a local provider for "
             f'<a href="/services/water-heater-flush-descaling/">water heater flushing and anode rod service in Scottsdale</a>. '
             "This guide explains why the smell happens and how it is fixed."),
    scope=("This is general information, not medical or professional advice. If you have health concerns about your water, "
           "contact your water provider or a health professional."),
    sections=[
        ("Why does my hot water smell like rotten eggs?",
         """<p>The rotten-egg smell is hydrogen sulfide gas. In a water heater, it usually forms when two things meet: sulfate in the water and bacteria that live in the warm tank. The Minnesota Department of Health explains that the water heater's anode rod, usually made of magnesium, supplies electrons that help turn sulfate into hydrogen sulfide. The department says the bacteria themselves are not harmful.</p>
<p>The City of Scottsdale's water heater handout says the same thing from the plumbing side: magnesium anodes can cause a rotten-egg odor, and an aluminum anode can help.</p>"""),
        ("Is it the water heater or the water supply?",
         """<p>A quick test tells you where to look. The Minnesota Department of Health suggests running both the hot and cold taps after the water has sat unused for a few hours, then smelling each.</p>
<div class="tablewrap"><table><thead><tr><th scope="col">What you notice</th><th scope="col">Likely source</th><th scope="col">What to do</th></tr></thead><tbody>
<tr><td>Only the hot water smells</td><td>The water heater</td><td>Flush, disinfect and change the anode</td></tr>
<tr><td>Hot and cold both smell, at every tap</td><td>The water supply or a well</td><td>Call your water provider; well owners should test the well</td></tr>
<tr><td>Only one sink smells</td><td>The drain, not the water</td><td>Clean the drain and trap</td></tr>
<tr><td>Smell started after installing a softener</td><td>Softened water speeding up the anode reaction</td><td>Change the anode; service the softener</td></tr>
<tr><td>Smell after the home sat empty</td><td>Bacteria growing in still, warm water</td><td>Flush the tank; consider a powered anode</td></tr>
</tbody></table></div>"""),
        ("What role does the anode rod play?",
         """<p>The <strong>anode rod</strong> protects the steel tank by corroding in its place. Most heaters ship with a magnesium anode because it protects well. But magnesium is also the most reactive with sulfate, so in some water it feeds the rotten-egg reaction. The Minnesota Department of Health notes that removing the anode entirely may sharply shorten the heater's life. Swapping it is the better fix.</p>
<ul class="checks">
<li><strong>Aluminum or aluminum-zinc anode:</strong> protects the tank and is less likely to cause odor, as the city's handout notes.</li>
<li><strong>Powered anode:</strong> uses a small electric current, does not wear away and is a common fix for persistent odor.</li>
</ul>
<p>Check the heater's warranty before changing the anode type; some manufacturers specify which anodes they allow.</p>"""),
        ("Does softened water make the smell worse?",
         """<p>It can. The City of Scottsdale's handout says anodes wear faster with softened water, and softeners can make the anode reaction more active. If the smell started after a softener was installed, an aluminum or powered anode usually solves it. Keep the softener serviced too; the Minnesota Department of Health lists water softeners among the places where the smell can start. Read more in <a href="/blog/scottsdale-hard-water-water-heaters/">Scottsdale hard water and water heaters</a>.</p>"""),
        ("How to get rid of the rotten-egg smell in hot water",
         """<p>The Minnesota Department of Health lists several fixes for a heater that causes the smell. These are the common steps, best done by a provider unless you are experienced with water heaters:</p>
<ol class="steps">
<li><strong>Flush the tank.</strong> Draining sediment removes some of what the bacteria live in.</li>
<li><strong>Replace the magnesium anode</strong> with an aluminum, aluminum-zinc or powered anode.</li>
<li><strong>Disinfect the tank.</strong> The department describes disinfecting and flushing with a chlorine bleach solution, and notes the smell can return within weeks if not all bacteria are killed.</li>
<li><strong>Heat treatment, with caution.</strong> The department mentions raising the heater to 160 °F for several hours and then flushing, but warns this can be dangerous and that the relief valve should be checked first and the temperature lowered afterward.</li>
<li><strong>Return to a safe setting.</strong> The City of Scottsdale suggests 120 to 125 °F for normal use.</li>
</ol>"""),
        ("Is rotten-egg smelling water dangerous?",
         """<p>In a water heater, the smell is usually a nuisance rather than a hazard. The Minnesota Department of Health says the sulfur bacteria are not harmful and focuses its health warnings on hydrogen sulfide gas building up in enclosed spaces such as well pits, not on household hot water. If the smell is strong in both hot and cold water, or you have health concerns, contact your water provider.</p>
<p>A rotten-egg smell in the air, not the water, is different. Natural gas is given a sulfur-like odor so leaks can be noticed. Southwest Gas says to leave the area and call 911 and Southwest Gas if you smell it.</p>"""),
        ("Rotten-egg smell in Scottsdale homes",
         """<p>Scottsdale's city water is treated and tested, so a smell in the hot water only almost always points to the heater, not the supply. The problem shows up most in homes with softeners, heaters that sit unused in seasonal homes, and tanks that have never been flushed. Homes on private wells, such as some in Cave Creek, are a separate case: well water can carry hydrogen sulfide in both hot and cold water and should be tested.</p>"""),
        ("How to prevent the smell from coming back",
         """<ul class="checks">
<li><strong>Use the right anode:</strong> aluminum, aluminum-zinc or powered, if magnesium caused the smell.</li>
<li><strong>Flush regularly:</strong> the city suggests draining 5 gallons every six months in high-mineral areas.</li>
<li><strong>Run the heater in seasonal homes:</strong> flush and run hot water when you return after months away.</li>
<li><strong>Service the softener:</strong> keep it cleaned and maintained.</li>
<li><strong>Check the anode every 3 to 4 years,</strong> as the city's handout suggests.</li>
</ul>"""),
    ],
    cta1=("Hot water smell like sulfur?", "Call to reach a local provider who can flush the tank and change the anode rod."),
    local=('The smell is common in seasonal homes in <a href="/locations/north-scottsdale-troon-pinnacle-peak/">North Scottsdale</a> that sit empty in summer, '
           'and in softened homes across <a href="/locations/kierland-grayhawk-dc-ranch/">Kierland, Grayhawk and DC Ranch</a>. '
           'Homes on private wells in <a href="/locations/cave-creek/">Cave Creek</a> should test the well if both hot and cold water smell.'),
    related_reading=('Anode rods also protect against leaks; see <a href="/blog/why-is-my-water-heater-leaking/">why water heaters leak</a>. '
                     'For noise from the same tank, read <a href="/blog/water-heater-popping-noise/">what popping and rumbling mean</a>.'),
    call_when="""<ul class="checks">
<li>The smell returns after flushing</li>
<li>The anode rod is seized or there is little clearance above the tank</li>
<li>You want a powered anode installed</li>
<li>Both hot and cold water smell (call your water provider too)</li>
<li>You smell gas in the air: leave first and call Southwest Gas or 911</li>
</ul>""",
    final_cta="Hot water smells like rotten eggs in Scottsdale?",
    faq_h="Rotten-egg smell questions",
    faqs=[
        ("Why does only my hot water smell like rotten eggs?",
         "When only the hot water smells, the cause is inside the water heater: bacteria in the warm tank reacting with the magnesium anode rod to make hydrogen sulfide."),
        ("Can I remove the anode rod to stop the smell?",
         "The Minnesota Department of Health warns that removing the anode can significantly shorten the heater's life. Replacing it with an aluminum or powered anode is the better fix."),
        ("Will bleach get rid of the smell in my water heater?",
         "Disinfecting the tank with a chlorine solution and flushing can help, but the Minnesota Department of Health notes the smell may return if not all bacteria are killed. Changing the anode makes the fix last."),
        ("Is it safe to shower in water that smells like rotten eggs?",
         "In a water heater the smell is usually a nuisance, and the bacteria are not considered harmful. Contact your water provider if both hot and cold water smell or you have concerns."),
        ("What is a powered anode rod?",
         "A powered anode uses a small electric current to protect the tank instead of a metal rod that wears away. It is a common fix for persistent rotten-egg odor."),
    ],
    sources=[S_MDH, S_HANDOUT, S_HARD, S_SWGAS, S_SCOTTS_WATER],
    related_cards=["scottsdale-hard-water-water-heaters", "why-is-my-water-heater-leaking"],
    about=("Hydrogen sulfide", "https://en.wikipedia.org/wiki/Hydrogen_sulfide"),
    mentions=[("Galvanic anode", "https://en.wikipedia.org/wiki/Galvanic_anode"), W_WH],
    money="/services/water-heater-flush-descaling/",
    keyword="hot water smells like rotten eggs (1,300/14); why does my hot water smell like rotten eggs (720/15)",
))

# ===================================================================== 8. Popping noise
POSTS.append(dict(
    slug="water-heater-popping-noise",
    category="Maintenance & Hard Water",
    title="Water Heater Making Popping Noise? What It Means",
    desc="Water heater making popping noise? Sediment from hard water is the usual cause. What popping, rumbling, hissing and banging mean and how to fix them.",
    h1="Water Heater Making Popping Noises? What Each Sound Means",
    crumb="Popping Noise",
    card="Popping, rumbling, hissing, ticking and banging: what each noise means and what fixes it.",
    alt="Water heater making popping noise guide graphic",
    short_answer=("A water heater making popping noises almost always has sediment on the bottom of the tank. Water trapped under the "
                  "mineral layer boils in small bursts when the burner or lower element heats it. In Scottsdale's hard water this is very "
                  "common. Flushing the tank often helps, but loud, constant rumbling in an older heater can mean it is near the end of its life."),
    opening=("A heater that pops, rumbles or crackles is usually telling you about minerals inside the tank. It is rarely an emergency, "
             "but it is a sign to act before efficiency drops and the tank wears out. Scottsdale Heater Pros can connect you with a local "
             f'provider for <a href="/services/water-heater-flush-descaling/">water heater flushing in Scottsdale</a>. This guide explains '
             "each noise, what causes it and what fixes it."),
    sections=[
        ("Why is my water heater making popping noises?",
         """<p>Popping is the sound of sediment. When water is heated, some of its calcium and magnesium settles to the bottom of the tank. Over time this layer traps small pockets of water against the hot bottom. When the burner fires, or the lower element heats, those pockets flash to steam and burst through the sediment with a pop or crackle. The thicker the layer, the louder and more frequent the noise.</p>
<p>The City of Scottsdale lists its water at 16 to 25 grains per gallon depending on the area, so sediment builds quickly here. See <a href="/blog/scottsdale-hard-water-water-heaters/">how Scottsdale's hard water affects your water heater</a>.</p>"""),
        ("Is it normal for a water heater to make noise?",
         """<p>Some noise is normal. A gas burner makes a soft whoosh when it lights, metal ticks as it heats and cools, and water moving through pipes can hum. Loud popping, rumbling or banging is not normal; it points to sediment, scale or pressure problems that are worth fixing.</p>"""),
        ("What water heater noises mean",
         """<div class="tablewrap"><table><thead><tr><th scope="col">Noise</th><th scope="col">Usual cause</th><th scope="col">What helps</th></tr></thead><tbody>
<tr><td>Popping or crackling</td><td>Water trapped under sediment boiling in bursts</td><td>Flush the tank</td></tr>
<tr><td>Rumbling</td><td>A thick sediment layer; heavy boiling at the bottom</td><td>Flush; replacement if it persists in an older tank</td></tr>
<tr><td>Hissing or sizzling (electric)</td><td>Scale on the heating elements</td><td>Flush; replace scaled elements</td></tr>
<tr><td>Hissing (gas)</td><td>Condensation dripping on the burner, or a leak</td><td>Check for leaks; condensation often stops as the tank warms</td></tr>
<tr><td>Ticking or tapping</td><td>Pipes expanding and contracting, or heat-trap nipples</td><td>Usually harmless</td></tr>
<tr><td>Banging when taps close</td><td>Water hammer from high pressure</td><td>Lower pressure; add an expansion tank or arrestors</td></tr>
<tr><td>Screeching or whistling</td><td>A partly closed valve or a restricted relief valve</td><td>Open the valve fully; have the relief valve checked</td></tr>
<tr><td>Humming (electric)</td><td>A loose element vibrating</td><td>Have the element checked</td></tr>
</tbody></table></div>"""),
        ("Is a popping water heater dangerous?",
         """<p>Popping by itself is not usually dangerous, and it does not mean the heater is about to explode. The real risks are slower: sediment makes the burner run longer, overheats the bottom of the tank and shortens its life. The safety device that matters is the <strong>T&amp;P relief valve</strong>, which opens if temperature or pressure gets too high. If popping comes with a dripping or gushing relief valve, very hot water, or water leaking from the tank, turn the heater off and call.</p>"""),
        ("Can sediment damage a water heater?",
         """<p>Yes. On a gas heater, sediment insulates the bottom of the tank, so heat takes longer to reach the water and the steel runs hotter. That stress can lead to leaks. On an electric heater, sediment can bury the lower element and cause it to burn out. Sediment also takes up tank space, so hot water runs out sooner, and it can clog the drain valve. The City of Scottsdale's water heater handout puts the average tank life at about 12 years and says regular maintenance can extend it.</p>"""),
        ("How to fix a water heater making popping noises",
         """<ol class="steps">
<li><strong>Turn off the heat.</strong> Set a gas control to "pilot" or "off," or switch off the breaker on an electric heater.</li>
<li><strong>Close the cold-water supply</strong> and open a hot tap somewhere in the house to let air in.</li>
<li><strong>Drain and flush.</strong> Connect a hose to the drain valve, run it outside, and drain. Open the cold supply in short bursts to stir and push out sediment until the water runs clear.</li>
<li><strong>Check the anode rod.</strong> Replace it if it is worn to its core wire; the city suggests every 3 to 4 years.</li>
<li><strong>Refill completely</strong> with a hot tap open before restoring gas or power. An electric heater turned on before it is full can burn out an element.</li>
<li><strong>Set a sensible temperature.</strong> The City of Scottsdale suggests 120 to 125 °F.</li>
</ol>
<p>If the tank has never been flushed in years, sediment may be hardened and the drain valve may clog. A provider can use stronger flushing methods or advise replacement.</p>"""),
        ("Will flushing stop the popping?",
         """<p>Often, if the sediment is still loose. In a tank that has gone years without a flush, sediment can harden into scale that does not drain out, and the noise may continue. At that point the heater has usually lost efficiency and is closer to the end of its life. Weigh the age of the heater and the cost of repairs against <a href="/blog/water-heater-replacement-cost-factors/">replacement cost</a>.</p>"""),
        ("Gas vs electric: are the noises different?",
         """<p>Yes. Gas heaters heat from a burner under the tank, so sediment on the bottom causes popping and rumbling most. Electric heaters heat with elements inside the tank, so scale on the elements causes hissing or sizzling, and sediment can bury the lower element. Tankless heaters do not collect sediment the same way, but scale in the heat exchanger can cause ticking, reduced flow and error codes. See <a href="/blog/tankless-vs-tank-water-heater/">tankless vs tank water heaters</a>.</p>"""),
        ("Why is my new water heater making noise?",
         """<p>A new heater should be fairly quiet, so noise soon after an install usually has a specific cause. A ticking or tapping sound often comes from pipes expanding as they heat, or from heat-trap fittings at the top of the tank. A hissing sound on a gas heater in the first hours can be condensation dripping onto the burner while the cold tank warms up. Popping in a new tank is less common, but it can happen if sediment from old pipes was flushed into it. If noise persists after a day or two, ask the installer to check the connections and flush the tank.</p>"""),
        ("Popping and noise in tankless water heaters",
         """<p>Tankless heaters do not hold a tank of water, so they rarely pop like a tank. Instead, scale inside the heat exchanger can cause ticking, a hiss as water flashes to steam in hot spots, or fans and pumps that sound strained. Those sounds often come with an error code or weaker hot water flow. The fix is <a href="/services/water-heater-flush-descaling/">descaling through the isolation valves</a>, and in Scottsdale's water, plan on at least once a year.</p>"""),
        ("What a provider checks on a noise call",
         """<ol class="steps">
<li><strong>Identify the noise and when it happens:</strong> during heating, when taps close, or all the time.</li>
<li><strong>Check the age and condition</strong> of the heater from the label and look for rust or leaks.</li>
<li><strong>Test the relief valve</strong> and measure water pressure if there is banging or dripping.</li>
<li><strong>Flush the tank</strong> and see how much sediment comes out.</li>
<li><strong>Inspect the anode rod</strong> and, on electric heaters, the elements for scale.</li>
<li><strong>Recommend next steps:</strong> regular flushing, an expansion tank, water treatment or replacement.</li>
</ol>"""),
        ("Do water softeners stop water heater noise?",
         """<p>A water softener removes much of the calcium and magnesium that form sediment and scale, so it slows the cause of popping and hissing. It does not remove sediment that is already in the tank; you still need to flush it out. Softened water also wears the anode rod faster, as the City of Scottsdale's handout notes, so check the anode more often after adding a softener.</p>"""),
        ("How to prevent water heater noise",
         """<ul class="checks">
<li><strong>Flush on schedule:</strong> the city's handout recommends draining at least 5 gallons every six months in high-mineral areas.</li>
<li><strong>Upgrade the drain valve:</strong> a brass ball valve drains sediment more easily, the handout notes.</li>
<li><strong>Check the anode rod</strong> every 3 to 4 years.</li>
<li><strong>Keep the temperature moderate:</strong> hotter water speeds up scaling.</li>
<li><strong>Consider water treatment:</strong> a softener or scale filter slows sediment.</li>
<li><strong>Control pressure:</strong> an expansion tank and a working regulator reduce banging and relief valve stress; see <a href="/blog/expansion-tank-relief-valve-guide/">expansion tanks and relief valves</a>.</li>
</ul>"""),
        ("Repair or replace a noisy water heater?",
         """<p>If the heater is fairly new and the noise fades after a flush, keep it and flush on schedule. If it is past 10 to 12 years, still rumbles after flushing, runs out of hot water quickly or shows rust or leaks, replacement is usually the better value. That is also a good time to decide whether a tank, tankless or heat pump water heater fits your home best.</p>"""),
    ],
    cta1=("Water heater popping or rumbling?", "Call to be connected with a local provider for a flush and inspection."),
    local=('Popping is most common south of Indian School Road in <a href="/locations/old-town-south-scottsdale/">Old Town and South Scottsdale</a>, where the city lists 22 to 25 grains per gallon. '
           '<a href="/locations/tempe/">Tempe</a> and <a href="/locations/arcadia-phoenix/">Arcadia</a> also have hard water, and older tanks in '
           '<a href="/locations/mccormick-ranch-gainey-ranch-scottsdale-ranch/">McCormick Ranch</a> often have years of sediment.'),
    related_reading=('If the heater also smells, read <a href="/blog/hot-water-smells-like-rotten-eggs/">why hot water smells like rotten eggs</a>. '
                     'If the pilot keeps going out too, see <a href="/blog/pilot-light-keeps-going-out/">why a pilot light goes out</a>.'),
    call_when="""<ul class="checks">
<li>Rumbling continues after a flush</li>
<li>The drain valve is clogged or leaking</li>
<li>The relief valve drips or releases hot water</li>
<li>Water is leaking from the tank</li>
<li>Pipes bang loudly when taps close</li>
</ul>""",
    final_cta="Water heater making popping noises in Scottsdale?",
    faq_h="Water heater noise questions",
    faqs=[
        ("Why does my water heater pop when heating?",
         "Water trapped under sediment on the tank bottom boils in small bursts when the burner or lower element heats it. Flushing the tank usually reduces it."),
        ("Can a popping water heater explode?",
         "Popping is caused by sediment, not by explosive pressure. The T&P relief valve protects the tank from high pressure. If that valve is dripping or blocked, have it checked."),
        ("How often should I flush my water heater to stop popping?",
         "The City of Scottsdale's handout recommends draining at least 5 gallons every six months in high-mineral areas, and many owners do a full flush once a year."),
        ("Why is my electric water heater hissing?",
         "Hissing or sizzling on an electric heater usually means scale on the heating elements. Flushing helps, and badly scaled elements may need replacing."),
        ("How long can I ignore a popping water heater?",
         "It is rarely urgent, but sediment keeps building and shortens the heater's life. Flush it soon, and have it checked if the noise is loud or comes with leaks."),
    ],
    sources=[S_HARD, S_HANDOUT, S_DOE_STORAGE, S_ROC],
    related_cards=["scottsdale-hard-water-water-heaters", "hot-water-smells-like-rotten-eggs"],
    about=W_HARD, mentions=[W_WH, W_SCOTTS],
    money="/services/water-heater-flush-descaling/",
    keyword="water heater making popping noise (720/10); why is my water heater making noise (880/24)",
))
