"""Narration source: continuous spoken prose, cut into visual beats.

Each beat is ``(spoken text, visual hold weight)``. A beat's window is the
time its words take at ``PACE`` words per second plus ``weight × HOLD_SCALE``
seconds of visual hold: a meter settling, a prediction, a countdown.
Beat start times and scene lengths are *derived* from these windows, so
``config.SCENE_DURATIONS`` always matches the script. Scenes hold on a beat
with ``common.beat(scene, t, i)``.

Every number spoken here is checked against the model by
``python -m utils.electrolysis_data``.

Spelling for the cloned voice: numbers are written out in words, symbols as
they are read aloud ("m equals M I t over z F", "zero point seven nine zero grams").
"""

from __future__ import annotations

import re

PACE = 2.65      # words per second used to size each beat's window
TRANSITION = 0.55   # closing fade of every scene, seconds
HOLD_SCALE = 0.62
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
# Chapter 1 — Turning electricity into matter
# ---------------------------------------------------------------------------

_scene("01", "Turning electricity into matter", [
    ("Here's a dull metal key, hanging in a blue solution of copper sulfate, beside a bar of copper. Connect both to a battery, and wait.", 3.0),
    ("Slowly, the key turns copper-coloured. No paint. No glue. A layer of real copper metal is growing on it.", 3.6),
    ("Zoom in a billion times. Copper ions drift up to the surface. Each one picks up two electrons, and becomes an atom of solid metal.", 3.8),
    ("The same trick splits water into hydrogen and oxygen. And on a giant scale, it turns aluminium oxide into the metal of aircraft and drink cans.", 3.2),
    ("Here's our challenge. Run two amperes through the copper bath for twenty minutes. How many grams of copper grow? Can we know without weighing anything?", 4.4),
    ("We can, just by counting electrons. Welcome to Data Alchemist. Electrochemistry, part four: how electricity transforms matter.", 4.2),
])

# ---------------------------------------------------------------------------
# Chapter 2 — Reversing the direction of chemistry
# ---------------------------------------------------------------------------

_scene("02", "Running a cell backwards", [
    ("In part one, a Daniell cell ran all by itself. Zinc gives up electrons, they flow through the wire to the copper, copper ions collect them, and the bulb glows.", 3.0),
    ("That's a galvanic cell: chemical energy turned into electrical work. Downhill, on its own.", 2.6),
    ("Predict: can we make it run backwards, so that copper dissolves, and zinc metal grows back?", 4.2),
    ("Yes, if we push. Swap the bulb for a power supply, set above one point one zero volts, the cell's own voltage. Now the electrons flow the other way.", 3.4),
    ("Zinc ions plate out as zinc metal, and the copper electrode dissolves. That's an electrolytic cell: electrical work driving a reaction that would never go by itself. Uphill, with outside help.", 3.2),
    ("Delta G equals minus n F E keeps the books. Forward, E cell is plus one point one zero volts, and delta G is minus two hundred and twelve kilojoules. Backwards, both signs flip.", 3.6),
    ("No law is broken. We simply pay for the uphill trip with electrical energy, and in a real cell, a little extra, to keep the current flowing.", 3.2),
])

# ---------------------------------------------------------------------------
# Chapter 3 — Inside an electrolytic cell
# ---------------------------------------------------------------------------

_scene("03", "Inside an electrolytic cell", [
    ("Let's look inside. Two electrodes, an electrolyte, and a direct-current supply.", 2.4),
    ("The supply pushes electrons into the electrode wired to its negative terminal. There, ions gain electrons: reduction. That electrode is the cathode.", 3.0),
    ("At the other electrode, ions give up electrons, and the supply pulls them away: oxidation. That's the anode.", 3.0),
    ("Positive ions drift toward the cathode, negative ions toward the anode. Electrons carry the current in the wires. Ions carry it through the liquid.", 3.2),
    ("Predict: does any electron swim across the liquid, from one electrode to the other?", 4.2),
    ("No. Charge is handed over at each surface: electrons in on one side, electrons out on the other. The liquid as a whole stays neutral.", 3.4),
    ("Now the trap. In a galvanic cell, the anode is negative. In an electrolytic cell, it's positive. The signs flip, but the names never do: oxidation is always at the anode, and reduction always at the cathode.", 4.2),
])

# ---------------------------------------------------------------------------
# Chapter 4 — Can we separate ordinary salt?
# ---------------------------------------------------------------------------

_scene("04", "Splitting table salt", [
    ("Table salt: sodium ions and chloride ions, locked in a neat three-dimensional lattice.", 3.0),
    ("As a solid, its ions can't move, so it barely conducts. Melt it, above eight hundred and one degrees Celsius, and the lattice falls apart. Now the ions are free to wander.", 3.6),
    ("Switch on the supply. Sodium ions drift to the cathode. Each one gains one electron, and becomes a sodium atom: liquid sodium metal.", 3.2),
    ("Chloride ions drift to the anode. Two of them give up two electrons, and pair up as one chlorine molecule. Chlorine gas bubbles away.", 3.2),
    ("Now balance the electrons: double the sodium step. Two electrons given, two electrons taken. Add the halves, and the electrons cancel.", 3.2),
    ("Two sodium chloride become two sodium, plus one chlorine. That's how sodium metal is really made, in a Downs cell: electricity pulling a compound apart into its elements.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 5 — The hidden competition inside an electrolyte
# ---------------------------------------------------------------------------

_scene("05", "The hidden competition", [
    ("Now dissolve the salt in water instead. Same sodium ions. Same chloride ions.", 2.4),
    ("Predict: at the cathode, do we get sodium metal again?", 4.2),
    ("No. Hydrogen bubbles appear instead. Water is a candidate too: it can take electrons, and it's far easier to reduce than sodium ions.", 3.2),
    ("Compare their standard reduction potentials. Sodium: minus two point seven one volts. Water: minus zero point eight three volts. The less negative one wins. Water gains the electrons, giving hydrogen gas and hydroxide ions.", 3.8),
    ("At the anode, chloride competes with water too. On potentials alone, oxygen should win: one point two three volts, against one point three six for chlorine.", 3.0),
    ("But making oxygen is slow at the electrode surface. It needs an extra push, called overpotential. So in concentrated brine, chlorine wins.", 3.2),
    ("Knowing the ions isn't enough. The winner depends on concentration, electrode material, voltage and speed. Get them right, and brine gives the chlor-alkali industry its chlorine, hydrogen and caustic soda.", 3.6),
])

# ---------------------------------------------------------------------------
# Chapter 6 — How much energy does it take to split water?
# ---------------------------------------------------------------------------

_scene("06", "Splitting water", [
    ("Hydrogen burns in oxygen to make water, and releases energy. To split water back, we have to pay that energy back.", 2.8),
    ("Two water molecules become two hydrogen molecules and one oxygen molecule. Count the atoms: four hydrogen and two oxygen, on both sides.", 3.4),
    ("Pure water barely conducts, as we saw in part three. So we add a little acid, to supply the ions that carry the current.", 2.6),
    ("In an acidic cell, at the cathode, hydrogen ions gain electrons, and pair up as hydrogen gas. At the anode, water gives up electrons, releasing oxygen and hydrogen ions.", 3.2),
    ("Follow four electrons around the circuit. They make two hydrogen molecules, and one oxygen molecule.", 3.2),
    ("Predict: which tube fills faster?", 4.2),
    ("The hydrogen tube, twice as fast. Two volumes of hydrogen for every one of oxygen, just as the electrons said.", 3.6),
    ("At the same temperature and pressure, equal volumes of gas hold equal numbers of molecules. So the two to one ratio of the volumes is the two to one ratio of the molecules, made visible.", 3.4),
])

_scene("07", "The price of splitting water", [
    ("How many volts does it take? Splitting two moles of water takes about four hundred and seventy-four kilojoules of Gibbs energy, carried by four moles of electrons.", 3.0),
    ("Divide by n F, and the minimum is about one point two three volts: the reversible voltage, thermodynamics' floor.", 3.4),
    ("Predict: will a real electrolyzer run at one point two three volts?", 4.2),
    ("No. Each electrode reaction has an energy barrier to climb, which costs extra voltage, called overpotential. And the electrolyte resists the current, which costs I times R.", 3.2),
    ("Stack them up: one point two three, plus about zero point three five, plus zero point two five. About one point eight three volts. These losses are illustrative.", 3.6),
    ("A catalyst lowers the barrier, without moving the start or the finish. Better membranes cut the resistance. Neither one changes the floor.", 3.2),
    ("One more landmark: about one point four eight volts, the thermoneutral voltage. Run there, and the electricity also supplies the heat the reaction needs, so the cell neither warms nor cools.", 3.6),
])

# ---------------------------------------------------------------------------
# Chapter 7 — Counting electrons
# ---------------------------------------------------------------------------

_scene("08", "Counting electrons", [
    ("Can we predict exactly how much matter changes? To find out, we count electrons.", 2.6),
    ("One electron carries a tiny charge: minus e. Its size, e, is one point six zero two times ten to the minus nineteen coulombs.", 3.4),
    ("That's far too small to count one by one. So we count electrons the way chemists count atoms: by the mole. One mole is Avogadro's number, six point zero two two times ten to the twenty-three.", 3.2),
    ("Multiply them, and you get the charge on one mole of electrons: about ninety-six thousand four hundred and eighty-five coulombs. That's the Faraday constant, F.", 3.8),
    ("Current tells us how fast charge flows. One ampere means one coulomb every second: about six point two four times ten to the eighteen electrons, every second.", 3.4),
    ("So an ammeter and a clock make an electron counter. Charge equals current, times time.", 3.0),
    ("A phone charging at one ampere for an hour moves three thousand six hundred coulombs. Divide by F: about zero point zero three seven moles of electrons. Not much, in chemist's terms.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 8 — Faraday's first law
# ---------------------------------------------------------------------------

_scene("09", "Faraday's first law", [
    ("In eighteen thirty-three, Michael Faraday weighed what electricity left behind on his electrodes, and found a startlingly simple pattern. Here's why it works.", 2.8),
    ("Back to copper. Each copper ion needs exactly two electrons to become an atom.", 2.8),
    ("Send in two electrons: one atom. Four electrons: two atoms. Double the charge, and you double the copper.", 3.4),
    ("That's Faraday's first law: the mass produced is proportional to the charge passed. m is proportional to Q.", 3.2),
    ("Now turn charge into grams, in three moves. Divide by F, to get moles of electrons.", 2.6),
    ("Divide by z, the electrons each atom needs, to get moles of copper. Multiply by the molar mass, M, to get grams.", 3.0),
    ("Put it together: m equals M I t, over z F. It assumes that every electron goes into the one reaction we want.", 3.8),
])

# ---------------------------------------------------------------------------
# Chapter 9 — Same charge, different metals
# ---------------------------------------------------------------------------

_scene("10", "Faraday's second law", [
    ("Now wire three cells in a row, so exactly the same charge passes through each: silver, copper and aluminium.", 2.8),
    ("Predict: which one gains the most mass?", 4.2),
    ("Send six electrons. Silver needs one per atom: six atoms. Copper needs two: three atoms. Aluminium needs three: just two atoms.", 3.6),
    ("And their atoms weigh different amounts. For one mole of electrons, we get about one hundred and seven point nine grams of silver, thirty-one point eight grams of copper, and only nine point zero grams of aluminium.", 3.6),
    ("That's Faraday's second law. For the same charge, mass is proportional to M over z, called the equivalent mass.", 3.2),
    ("Silver was so reliable that in nineteen oh eight, the ampere itself was defined by it: the current that deposits one point one one eight milligrams of silver every second.", 3.8),
])

# ---------------------------------------------------------------------------
# Chapter 10 — Predicting deposited mass
# ---------------------------------------------------------------------------

_scene("11", "How much copper?", [
    ("Back to our challenge. Two amperes, for twenty minutes, through a copper bath.", 2.8),
    ("First, time in seconds: twenty times sixty is one thousand two hundred seconds.", 2.6),
    ("Charge is current times time: two amperes times one thousand two hundred seconds. Two thousand four hundred coulombs.", 3.0),
    ("Divide by F: about zero point zero two four nine moles of electrons.", 2.8),
    ("Copper needs two electrons per atom, so we get half as many moles of copper: about zero point zero one two four.", 3.0),
    ("Multiply by sixty-three point five five grams per mole. About zero point seven nine zero grams of copper.", 3.8),
    ("Check the units as we go. Coulombs divided by coulombs per mole leaves moles. Moles times grams per mole leaves grams.", 3.0),
    ("We predicted the mass without a balance, just by counting electrons. The scale agrees, at ideal efficiency.", 4.2),
])

_scene("12", "Same charge, same copper", [
    ("Let the copper grow, and plot its mass against time. At a steady current, it's a straight line, starting from zero: no charge, no copper.", 3.0),
    ("Double the current, and the line climbs twice as steeply. Its slope is the deposition rate: M I, over z F.", 3.2),
    ("Here's our answer, on the two ampere line: zero point seven nine zero grams at twenty minutes.", 3.0),
    ("Your turn. At four amperes, how long until the same copper appears?", 6.0),
    ("Ten minutes. Same charge, same copper. And at one ampere, forty minutes. Only the charge matters.", 3.8),
    ("That's exactly how a plating shop works: set the current, set the timer, and the coating comes out as thick as planned.", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 11 — How a metal surface actually grows
# ---------------------------------------------------------------------------

_scene("13", "How a metal surface grows", [
    ("But how do those atoms actually build a coating? Not as one perfect sheet.", 2.6),
    ("Arriving atoms settle at steps, or gather into tiny clusters. A stable new cluster is called a nucleus. Islands form, spread, and merge into a continuous film.", 3.8),
    ("How it grows depends on how fast ions arrive, and how easily atoms settle. Gentle, steady plating gives a smooth, fine-grained film. Push too hard, and rough, branching crystals sprout.", 3.8),
    ("Same mass, very different metal. Faraday tells us how much. Materials science tells us what it becomes.", 3.0),
    ("Those branches matter far beyond plating. In a lithium battery charged too fast, lithium metal can grow the same way, as needle-like dendrites that can short the cell.", 3.0),
    ("For a smooth film, mass is density, times area, times thickness. So the thickness is the mass, over density times area.", 3.0),
    ("Spread our zero point seven nine zero grams over fifty square centimetres. Copper's density is eight point nine six grams per cubic centimetre. The thickness: about seventeen point six micrometres, roughly a quarter of the width of a human hair.", 4.0),
])

# ---------------------------------------------------------------------------
# Chapter 12 — When reality deviates from the ideal
# ---------------------------------------------------------------------------

_scene("14", "When reality isn't ideal", [
    ("So far, we assumed every electron goes into copper. Real cells aren't that tidy.", 2.6),
    ("Some charge can be stolen by a side reaction. Here, tiny hydrogen bubbles at the cathode.", 3.0),
    ("Follow one hundred units of charge. Ninety make copper. Ten make hydrogen.", 3.4),
    ("Some baths are far worse. Hard chrome plating often sends only about a fifth of its charge into chromium; the rest makes hydrogen.", 2.8),
    ("That share is the Faradaic efficiency: the fraction of the charge that makes the product we want. Here, ninety percent.", 3.0),
    ("So we get ninety percent of the ideal mass: zero point nine zero times zero point seven nine zero. About zero point seven one one grams.", 3.6),
    ("Careful: that's not energy efficiency. Faradaic efficiency asks where the electrons went. Energy efficiency also asks how hard we pushed them. Even with every electron used, our water splitter at one point eight three volts, doing a one point two three volt job, puts only about sixty-seven percent of its electrical energy into the chemistry.", 3.6),
])

# ---------------------------------------------------------------------------
# Chapter 13 — Electrolysis powers modern industry
# ---------------------------------------------------------------------------

_scene("15", "Electrolysis builds the world", [
    ("These ideas run some of the biggest factories on Earth.", 2.2),
    ("Electroplating gives taps their chrome shine and circuit boards their copper tracks: for looks, for protection, and for conduction.", 3.0),
    ("Electrorefining purifies copper. An impure copper anode dissolves, pure copper grows on the cathode, and the impurities either stay dissolved, or fall to the bottom as anode slime.", 3.6),
    ("Aluminium is made from alumina, dissolved in molten cryolite. Its carbon anodes are slowly burned away, releasing carbon dioxide.", 3.0),
    ("One fifteen gram drink can needs about one hundred and sixty thousand coulombs. A smelting cell running at three hundred thousand amperes delivers that in about half a second.", 3.8),
    ("And water electrolyzers make hydrogen fuel, which is only as clean as the electricity behind it.", 3.0),
    ("Different scales, different metals, same rule: charge moves, electrons transfer, and stoichiometry sets the amount.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 14 — The final scientific insight
# ---------------------------------------------------------------------------

_scene("16", "The final insight", [
    ("We asked whether electricity can transform matter, and whether we can predict exactly how much.", 2.6),
    ("A power supply pushes electrons. Ions drift. At each surface, electrons change hands, and matter changes form.", 3.2),
    ("Electrons carry the current in the wires; ions carry it through the liquid. Oxidation at the anode, reduction at the cathode, whatever the signs. And when water is present, it joins the competition.", 3.4),
    ("Count the charge, divide by F, and by the electrons per atom, then multiply by the molar mass: m equals M I t over z F. Two amperes for twenty minutes: zero point seven nine zero grams of copper.", 3.8),
    ("From one electron to a giant aluminium smelter, the same counting rule holds.", 2.8),
    ("Next, in part five: batteries, fuel cells and corrosion, where these same electrons power our phones, and quietly eat away our bridges.", 3.4),
    ("Thanks for watching Data Alchemist. Subscribe, and keep following the charge.", 4.2),
])
