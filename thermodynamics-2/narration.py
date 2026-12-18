"""Narration source: continuous spoken prose, cut into visual beats.

Each beat is ``(spoken text, visual hold weight)``. A beat's window is the
time its words take at ``PACE`` words per second plus ``weight × HOLD_SCALE``
seconds of visual hold: a piston moving, a prediction, a countdown.
Beat start times and scene lengths are *derived* from these windows, so
``config.SCENE_DURATIONS`` always matches the script. Scenes hold on a beat
with ``common.beat(scene, t, i)``.

Every number spoken here is checked against the model by
``python -m utils.enthalpy_data``.

Spelling for the cloned voice: numbers are written out in words, symbols as
they are read aloud ("delta H equals delta U plus p delta V", "C p minus C v equals R").
"""

from __future__ import annotations

import re

PACE = 2.65      # words per second used to size each beat's window
TRANSITION = 0.55   # closing fade of every scene, seconds
HOLD_SCALE = 0.64
MIN_HOLD = 0.6
_WORD = re.compile(r"[A-Za-z0-9']+")


def words(line: str) -> int:
    return len(_WORD.findall(line))


TITLES: dict[str, str] = {}
SCRIPT: dict[str, list[tuple[float, str]]] = {}
HOLDS: dict[str, list[float]] = {}
DURATIONS: dict[str, float] = {}


def _scene(key: str, title: str, beats: list[tuple[str, float]]) -> None:
    TITLES[key] = title
    t = 0.0
    out: list[tuple[float, str]] = []
    holds = []
    for text, weight in beats:
        hold = max(MIN_HOLD, round(weight * HOLD_SCALE, 2))
        holds.append(hold)
        out.append((round(t, 1), text))
        t = round(t, 1) + words(text) / PACE + hold
    SCRIPT[key] = out
    HOLDS[key] = holds
    DURATIONS[key] = round(t + TRANSITION, 1)




# ---------------------------------------------------------------------------
# Chapter 1 — Measuring a reaction you cannot isolate
# ---------------------------------------------------------------------------

_scene("01", "A reaction you can't run cleanly", [
    ("Here's a puzzle chemists really faced. Burn carbon in a little oxygen, and try to make carbon monoxide.", 3.0),
    ("But the flame won't cooperate. Some carbon goes all the way to carbon dioxide. That can give a mixture.", 3.4),
    ("So the thermometer registers the total heat from both reactions together in this particular setup. How do you measure the heat of a reaction you can't run cleanly?", 3.6),
    ("Here's the surprise. Measure two other reactions, subtract one from the other, and the answer appears. No mixture needed.", 3.0),
    ("To see why, picture every substance living on a floor of a huge energy building. A reaction is a trip between floors.", 3.6),
    ("Some trips go down and release energy. Some go up and need it. But the drop between two floors is the same, whichever staircase you take.", 3.8),
    ("We'll solve it with enthalpy, calorimetry, and Hess's law. Welcome to Data Alchemist. Thermodynamics, part two.", 3.6),
])

# ---------------------------------------------------------------------------
# Chapter 2 — A reaction needs room
# ---------------------------------------------------------------------------

_scene("02", "A reaction needs room", [
    ("In part one, we kept score with one rule: delta U equals q plus w. Heat and work are the two ways energy crosses the boundary.", 2.4),
    ("Now run a reaction inside a cylinder, under a free piston. The air above presses down with a steady pressure.", 2.8),
    ("Predict. If the products are more gas than the reactants, what will the piston do?", 4.0),
    ("It rises. The new gas makes room for itself by pushing the air back. That push is work, paid for with the reaction's own energy.", 3.8),
    ("So the heat we collect is not the whole change in internal energy. Some energy left as work: minus p delta V.", 2.8),
    ("At constant pressure, the first law rearranges: the heat equals delta U plus p delta V.", 3.2),
])

_scene("03", "Meet enthalpy", [
    ("Chemists meet that combination so often that they gave it a name: enthalpy, written capital H.", 2.6),
    ("H equals U plus p V. At constant pressure, its change is delta U plus p delta V, exactly the heat we measured. So q p equals delta H.", 3.6),
    ("That's true when the reaction starts and ends at the outside pressure, and the only work is this push against the air.", 2.6),
    ("Enthalpy is a state function, because U, p and V all are. Like height in our building, only the floors matter.", 3.0),
    ("One warning. Enthalpy is not a substance, and it isn't heat stored inside matter. It's a bookkeeping quantity that makes constant pressure easy.", 3.0),
    ("And constant pressure is everywhere. An open beaker, a cooking pot, your own body: almost every reaction you meet runs under the open air.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 3 — Why enthalpy and internal energy can differ
# ---------------------------------------------------------------------------

_scene("04", "Delta H or delta U?", [
    ("Let's make the difference concrete. A reaction at constant pressure gives out one hundred kilojoules as heat. So delta H is minus one hundred kilojoules.", 2.6),
    ("While it runs, its gas expands, and does another five kilojoules of work on the air.", 2.8),
    ("Predict. How much internal energy did the system lose?", 4.0),
    ("One hundred left as heat, and five left as work. Delta U is minus one hundred and five kilojoules.", 3.4),
    ("Same reaction, two accounts. Delta U counts everything that left. Delta H counts only the heat, because the push against the air is built into it.", 3.0),
    ("Where could five kilojoules of work come from? A reaction that makes two extra moles of gas, at room temperature, pushes with about two R T: roughly five kilojoules.", 3.4),
    ("So for ideal gases, delta H equals delta U plus delta n g R T, where delta n g is gas moles of products minus reactants. Solids and liquids barely change volume, so for them the push is tiny.", 3.2),
])

# ---------------------------------------------------------------------------
# Chapter 4 — Reading chemical energy with a thermometer
# ---------------------------------------------------------------------------

_scene("05", "A thermometer reads chemistry", [
    ("We can't hold a ruler against a molecule and read its energy. But we can let a reaction warm something we can watch.", 2.4),
    ("That's calorimetry. The reacting chemicals are the system. Around them is the calorimeter: a vessel, water, a stirrer, and a thermometer.", 3.2),
    ("If the reaction releases energy, the calorimeter warms. If it absorbs energy, the calorimeter cools.", 3.4),
    ("With no leaks to the room, whatever the reaction loses, the calorimeter gains. q reaction equals minus q calorimeter.", 2.8),
    ("To turn degrees into energy, we need the calorimeter's heat capacity: the energy that warms it by one kelvin. Say it's eight kilojoules per kelvin.", 2.6),
    ("A reaction raises the temperature by one point five kelvin. Predict the energy.", 4.0),
    ("Eight times one point five: the calorimeter gained twelve kilojoules. So the reaction gave out twelve kilojoules as heat. A temperature rise has become an energy measurement.", 3.4),
])

_scene("06", "Same energy, different warming", [
    ("For a single material we write q equals m c delta T: the mass, the specific heat capacity, and the temperature change.", 2.4),
    ("Give the same four point one eight kilojoules to one kilogram of water, and to one kilogram of iron. Which warms more?", 4.0),
    ("The water warms by just one kelvin. The iron, by about nine.", 3.6),
    ("Iron's specific heat is about nine times smaller, so the same energy drives its temperature much further. That's why an iron pan heats in a minute, while the water in it takes far longer.", 3.0),
    ("Water's large heat capacity is why calorimeters are filled with it. It soaks up energy with a small, steady change that's easy to read.", 2.4),
    ("But one question remains. Did the reaction run at constant volume, or at constant pressure?", 2.4),
])

# ---------------------------------------------------------------------------
# Chapter 5 — Two calorimeters, two different measurements
# ---------------------------------------------------------------------------

_scene("07", "Two calorimeters, two answers", [
    ("This is a bomb calorimeter. The bomb is a thick steel vessel, sealed tight, sitting in water.", 2.6),
    ("Its volume can't change. No piston, no expansion, so no pressure volume work. The energy can only leave as heat: q v equals delta U.", 3.4),
    ("Food energy values trace back to bombs like this. Burn a dried sample in pure oxygen, and watch the water warm.", 3.0),
    ("Now a coffee cup calorimeter: two nested foam cups, a reaction in solution, open to the air. The pressure stays at about one atmosphere, so q p equals delta H.", 3.2),
    ("Burn one mole of carbon monoxide. In the rigid bomb, about two hundred and eighty-two kilojoules come out as heat. At constant pressure, two hundred and eighty-three.", 3.6),
    ("Energy isn't lost. This gas shrinks, so at constant pressure the air pushes in, and about one kilojoule more comes out as heat.", 3.0),
    ("So the heat of a reaction always needs its conditions. Constant volume points to delta U. Constant pressure points to delta H.", 2.8),
])

# ---------------------------------------------------------------------------
# Chapter 6 — Heating without a temperature rise
# ---------------------------------------------------------------------------

_scene("08", "Heat without a temperature rise", [
    ("Now warm some ice, slowly and steadily, starting below freezing. Watch the thermometer.", 2.6),
    ("It climbs to zero degrees, and then it stops. Energy keeps pouring in, yet the temperature stands still. Where is the energy going?", 4.2),
    ("Into breaking up the solid. The molecules loosen from their fixed places and start to slide past each other. The energy changes their arrangement, not their speed.", 3.4),
    ("At constant pressure, the energy to melt one mole is the enthalpy of fusion: about six kilojoules for water.", 2.6),
    ("Keep heating. The liquid warms to one hundred degrees, and stalls again, for much longer.", 3.8),
    ("Boiling pulls the molecules completely apart. The enthalpy of vaporisation is about forty-one kilojoules per mole, nearly seven times the melting step.", 3.2),
    ("That's why a burn from steam is worse than one from boiling water. Steam carries that extra energy, and gives it up on your skin.", 2.6),
])

_scene("09", "The state matters", [
    ("This gives us a warning about chemical equations. Liquid water and water vapour sit on different floors.", 2.6),
    ("Make water from hydrogen and oxygen. Producing liquid water releases forty-four kilojoules per mole more than producing vapour.", 3.4),
    ("Same formula, H two O. Different state, different enthalpy. So equations must always show their states.", 2.8),
    ("One more case: heating a gas without changing its phase. In a rigid box, every joule raises its internal energy.", 2.4),
    ("Under a free piston, the gas also expands and pushes the air back. Predict. Which needs more heat for the same one kelvin rise?", 4.0),
    ("The piston. For an ideal gas the extra is exactly R: about eight point three joules for every mole and every kelvin. C p minus C v equals R.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 7 — Hess's law: the energy staircase
# ---------------------------------------------------------------------------

_scene("10", "Hess's law: the energy staircase", [
    ("Now we can measure reaction enthalpies. But what about a reaction we can't measure directly? Back to the energy building.", 2.4),
    ("Start on the ground floor, and finish on the third. Take the lift straight up.", 3.0),
    ("Or climb to the fifth floor, then walk down two. Predict. Which trip changed your height more?", 4.0),
    ("Neither. Both end three floors up. Height depends only on where you start and where you finish.", 3.0),
    ("Enthalpy works the same way. It's a state function, so delta H depends only on the starting and final states, never on the route.", 2.6),
    ("That's Hess's law. If a reaction can be written as a sum of other reactions, its enthalpy change is the sum of theirs.", 3.4),
])

_scene("11", "The carbon monoxide puzzle, solved", [
    ("Back to our puzzle: graphite and oxygen making carbon monoxide.", 2.2),
    ("First journey: graphite burns completely to carbon dioxide. That releases three hundred and ninety-three point five kilojoules per mole.", 3.4),
    ("Second journey: carbon monoxide burns to carbon dioxide, releasing two hundred and eighty-three kilojoules per mole.", 3.4),
    ("Both journeys end on the same floor, carbon dioxide. So the long drop must equal the trip down to carbon monoxide, plus the trip from carbon monoxide to carbon dioxide.", 3.6),
    ("Predict the missing step.", 4.4),
    ("Take the second drop away from the first: three hundred and ninety-three point five, less two hundred and eighty-three, leaves one hundred and ten point five. The missing step is minus one hundred and ten point five kilojoules per mole.", 3.6),
    ("We found the energy of a reaction we never ran cleanly. The reaction doesn't have to follow our imagined route. The route is an accounting tool. The shared endpoints make it work.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 8 — A common reference for every substance
# ---------------------------------------------------------------------------

_scene("12", "Sea level for chemistry", [
    ("A map is far more useful once everyone agrees where zero is. For mountains, that's sea level.", 2.6),
    ("For chemistry, it's the elements in their reference states. Their standard enthalpy of formation is zero, by choice. For carbon, that's graphite.", 3.0),
    ("Diamond is also pure carbon, but it sits about two kilojoules higher. And zero is only a reference. Graphite still has plenty of internal energy.", 3.2),
    ("The standard enthalpy of formation is the enthalpy change to make one mole of a substance from its elements, everything in its standard state. Tables usually list it at two hundred and ninety-eight point one five kelvin.", 2.8),
    ("Now any reaction is just final floor minus starting floor: delta H equals the products' formation enthalpies minus the reactants', each times its coefficient.", 3.0),
    ("Burn methane, the gas in a kitchen stove. The products sit far below the reactants: delta H is about minus eight hundred and ninety kilojoules per mole.", 3.6),
    ("Reverse a reaction, and delta H flips its sign. Double it, and delta H doubles. The map follows both the direction and the amount of change.", 3.2),
])

# ---------------------------------------------------------------------------
# Chapter 9 — Breaking bonds does not release energy
# ---------------------------------------------------------------------------

_scene("13", "Breaking bonds costs energy", [
    ("People often say fuels store energy in their bonds. That phrase hides a trap.", 2.2),
    ("Watch two hydrogen atoms in a bond. They sit at the bottom of an energy valley. Predict. Does pulling them apart release energy, or cost it?", 4.2),
    ("It costs energy. We must lift the pair out of the valley: four hundred and thirty-six kilojoules per mole for hydrogen. Breaking a bond always needs energy.", 3.4),
    ("Forming a bond is the reverse. The atoms fall into the valley, and energy flows out to the surroundings.", 2.6),
    ("So why does a fuel release energy? A reaction breaks old bonds and forms new ones. Take hydrogen plus chlorine, making hydrogen chloride.", 2.4),
    ("Breaking one H H bond and one Cl Cl bond costs six hundred and seventy-nine kilojoules. Forming two H Cl bonds releases eight hundred and sixty-four.", 3.4),
    ("More comes out than went in. Delta H is about minus one hundred and eighty-five kilojoules: bonds broken minus bonds formed.", 3.2),
    ("Tables often give average bond enthalpies, so this is an estimate. The energy comes out when the new bonds form, not when the old ones break.", 2.8),
])

# ---------------------------------------------------------------------------
# Chapter 10 — Why ordinary salt has an extraordinary energy story
# ---------------------------------------------------------------------------

_scene("14", "Salt's extraordinary energy story", [
    ("Sodium metal and chlorine gas make ordinary salt, and release four hundred and eleven kilojoules per mole. Let's rebuild that from steps.", 2.6),
    ("Turn solid sodium into separate gas atoms: that costs about one hundred and eight. Split chlorine molecules into atoms: about one hundred and twenty-one more.", 3.2),
    ("Pull an electron off each sodium atom: a big bill, four hundred and ninety-six. We're now far above where we started.", 3.2),
    ("Chlorine atoms take those electrons, and give back about three hundred and forty-nine.", 2.6),
    ("Still uphill. Now let the gaseous ions rush together. Opposite charges attract, and they snap into a crystal.", 4.2),
    ("How much does that release? The cycle tells us. To land four hundred and eleven below the start, the lattice must release seven hundred and eighty-eight kilojoules.", 3.6),
    ("This is a Born Haber cycle: Hess's law for an ionic solid. Salt needn't form this way. The steps are just a route we can measure, between the same endpoints.", 2.8),
    ("Mind the sign. Lattice formation, ions into a crystal, is minus seven hundred and eighty-eight. Lattice dissociation, crystal into ions, is plus seven hundred and eighty-eight. Opposite directions, opposite signs.", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 11 — The map is powerful, but incomplete
# ---------------------------------------------------------------------------

_scene("15", "Your turn", [
    ("Your turn. Carbon monoxide burns with delta H of minus two hundred and eighty-three kilojoules per mole.", 2.4),
    ("Find delta H when two moles of carbon dioxide split back into two moles of carbon monoxide and one mole of oxygen. Pause, and try it.", 6.4),
    ("Reverse the reaction: the sign flips to plus two hundred and eighty-three. Double it: plus five hundred and sixty-six kilojoules.", 3.4),
    ("Uphill on the map, so splitting carbon dioxide needs a steady supply of energy.", 2.6),
])

_scene("16", "Powerful, but incomplete", [
    ("Let's look back over the map we've drawn.", 1.0),
    ("A calorimeter turns a temperature change into heat. The conditions tell us whether that heat is delta U or delta H.", 3.2),
    ("Hess's law adds known steps to find unknown ones. Formation enthalpies give everyone the same sea level. Bonds and Born Haber cycles connect it all to atoms.", 3.2),
    ("Through it all, one idea. The route can change. The enthalpy difference between fixed endpoints cannot.", 3.0),
    ("But resist one tempting conclusion: that releasing energy means a change must happen. Ice melting in a warm room absorbs energy, yet it happens on its own.", 3.4),
    ("And diamond sits slightly above graphite, yet a diamond ring won't crumble into pencil lead. The energy map alone can't tell us direction, or speed.", 3.4),
    ("Something is missing: how many ways the molecules can arrange themselves. That's entropy. Join it to enthalpy, and we get Gibbs energy, which predicts the direction of change. That's next time.", 3.2),
    ("Thanks for watching Data Alchemist. Subscribe, and keep following the energy.", 3.6),
])
