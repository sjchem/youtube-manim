"""Narration source: continuous spoken prose, cut into visual beats.

Each beat is ``(spoken text, visual hold weight)``. A beat's window is the
time its words take at ``PACE`` words per second plus ``weight × HOLD_SCALE``
seconds of visual hold: a meter settling, a prediction, a countdown.
Beat start times and scene lengths are *derived* from these windows, so
``config.SCENE_DURATIONS`` always matches the script. Scenes hold on a beat
with ``common.beat(scene, t, i)``.

Every number spoken here is checked against the model by
``python -m utils.battery_data``.

Spelling for the cloned voice: numbers are written out in words, symbols as
they are read aloud ("E minus I R", "eleven point one watt-hours").
"""

from __future__ import annotations

import re

PACE = 2.65      # words per second used to size each beat's window
TRANSITION = 0.55   # closing fade of every scene, seconds
HOLD_SCALE = 0.56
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
# Chapter 1 — The power and destruction of matter
# ---------------------------------------------------------------------------

_scene("01", "Power and destruction", [
    ("Every time you charge your phone, countless tiny chemical changes happen inside its battery: lithium ions slip between layers of carbon.", 3.4),
    ("Meanwhile, out in the rain, a steel bridge is slowly rusting, and an iron nail is turning into flaky, red-brown powder.", 3.2),
    ("Look closely, and both stories have the same two characters. Something gives up electrons. Something else takes them.", 3.4),
    ("In the battery, the electrons travel through a wire and do useful work. On the bridge, the same transfer happens on the metal's surface: no useful work, and the metal dissolves.", 3.4),
    ("So here's our question. How can the very same electron transfer power our phones, store energy, and quietly eat away our steel?", 4.4),
    ("Let's follow electrons and ions through real materials. Welcome to Data Alchemist. Electrochemistry, part five, the final chapter: from batteries to rust.", 4.4),
])

# ---------------------------------------------------------------------------
# Chapter 2 — What does a battery actually store?
# ---------------------------------------------------------------------------

_scene("02", "What does a battery store?", [
    ("We often say a battery stores electricity. Not quite. It stores chemical energy: two materials that badly want to swap electrons, kept apart.", 3.0),
    ("Connect the terminals: electrons take the outside wire, while ions cross the electrolyte inside to keep the charges balanced. Because the paths are separate, the electrons must pass through our device, and do work there.", 3.8),
    ("Picture water in a high tank, running down through a water wheel.", 2.4),
    ("Predict: raise the tank, keep the same water. What changes?", 4.2),
    ("Every litre falls further, so every litre does more work. That's voltage: energy per unit of charge.", 3.4),
    ("Now keep the height, and double the water. Same work per litre, twice as many litres. That's capacity: how much charge the battery can deliver.", 3.4),
    ("From part two, delta G equals minus n F E: free energy per charge sets the voltage, and the amount of reactant sets the capacity. Two different numbers: volts, and ampere-hours.", 3.8),
])

# ---------------------------------------------------------------------------
# Chapter 3 — Inside an ordinary battery
# ---------------------------------------------------------------------------

_scene("03", "Inside an ordinary battery", [
    ("Let's cut open an ordinary AA battery, on screen only, the kind in your TV remote.", 2.4),
    ("The classic zinc-carbon dry cell, or Leclanche cell, has a zinc can outside, a moist paste, a manganese dioxide and carbon mix, and a graphite rod in the middle. So it's not really dry.", 3.4),
    ("Zinc is oxidized, giving up two electrons per atom. They run through your remote and back to the manganese dioxide, which is reduced. The graphite rod just collects the current.", 3.2),
    ("Predict: the alkaline battery uses the same zinc and manganese dioxide. What did engineers change?", 4.2),
    ("They turned it inside out: zinc powder in the core, manganese dioxide in the outer ring, and alkaline potassium hydroxide as the electrolyte.", 3.6),
    ("Simplified: zinc gives two electrons at the negative side, manganese dioxide takes them at the positive. Add the halves, cancel the electrons and hydroxide, and one overall reaction remains.", 3.8),
    ("Both kinds give about one point five volts. A big D cell gives the same one point five volts as an AA, but holds about six times the charge: same chemistry, more material. And these primary cells aren't meant to be recharged.", 3.8),
])

# ---------------------------------------------------------------------------
# Chapter 4 — How rechargeable batteries reverse chemistry
# ---------------------------------------------------------------------------

_scene("04", "Running chemistry backwards", [
    ("Now, a battery whose chemistry can run backwards: push electrical energy back in, and the original materials are rebuilt. That's a rechargeable, or secondary, battery.", 2.8),
    ("The classic one is the lead-acid car battery: six compartments, each with plates of lead and lead dioxide in sulfuric acid.", 3.2),
    ("Predict: as it discharges, what do the two different plates turn into?", 4.2),
    ("The same thing. Lead is oxidized at the negative plate, lead dioxide reduced at the positive, and both become lead sulfate. The acid is used up and water appears, so a hydrometer can test the charge.", 3.8),
    ("To charge it, a charger pushes electrons back the other way, rebuilding lead, lead dioxide and acid. Discharge is galvanic; charging is electrolysis, as in part four.", 3.8),
    ("Each cell gives about two volts. Six in series: about twelve volts.", 3.4),
    ("Careful: anode means oxidation, so anode and cathode swap when charging. That's why makers label the plates positive and negative: those never change.", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 5 — The lithium-ion revolution
# ---------------------------------------------------------------------------

_scene("05", "The lithium-ion shuttle", [
    ("Lead is heavy. Phones and electric cars need lots of energy in little mass, and lithium is the lightest metal of all.", 2.6),
    ("A lithium-ion battery stores energy by moving lithium ions between two solid materials.", 2.4),
    ("The negative side is usually graphite: stacked sheets of carbon. Lithium slips between the sheets, like cards slid into a deck. That's intercalation.", 4.0),
    ("The positive side is another lithium host, such as a metal oxide or lithium iron phosphate. Between them, a porous separator lets ions through, but no electrons.", 3.2),
    ("Predict: while the phone runs, which way do the ions travel, and which way do the electrons go?", 4.2),
    ("Lithium ions leave the graphite and cross the separator to the positive host. Their electrons can't follow, so they take the outside wire, through the phone, and meet the ions again in the host.", 4.2),
    ("Charging runs the shuttle backwards: the charger drives electrons back, and lithium slides back between the graphite sheets.", 3.8),
    ("So the cell is a reversible shuttle. The graphite holds lithium inside its layers; it is not a block of lithium metal.", 2.8),
])

# ---------------------------------------------------------------------------
# Chapter 6 — How much charge can a material store?
# ---------------------------------------------------------------------------

_scene("06", "How much charge per gram?", [
    ("Why hunt for new electrode materials? Partly for specific capacity: how much charge each gram can store.", 2.6),
    ("In fully charged graphite, one lithium fits for every six carbon atoms, and each lithium brings one electron.", 3.4),
    ("One mole of electrons carries ninety-six thousand four hundred and eighty-five coulombs, and needs six moles of carbon: six times twelve point zero one, about seventy-two point zero six grams.", 3.6),
    ("Divide, and convert: one milliampere-hour is three point six coulombs. About three hundred and seventy-two milliampere-hours per gram of graphite, the host alone, not the whole battery.", 4.0),
    ("Your turn. Lithium iron phosphate: molar mass one hundred and fifty-seven point seven six grams per mole, one lithium. Higher capacity, or lower?", 6.0),
    ("Lower: about one hundred and seventy milliampere-hours per gram. A heavier host stores less per gram.", 3.2),
    ("And capacity isn't everything. Lithium metal stores about ten times more than graphite, but grows dangerous dendrites. Good materials also need the right voltage, fast ions, a stable structure and a long life.", 3.6),
])

# ---------------------------------------------------------------------------
# Chapter 7 — Why batteries grow old
# ---------------------------------------------------------------------------

_scene("07", "Why batteries grow old", [
    ("If it's reversible, why does an old phone die so fast? Because no real process is perfectly reversible.", 2.6),
    ("On the first charge, a little electrolyte breaks down on the graphite, forming a thin skin: the solid electrolyte interphase, or S E I.", 3.0),
    ("A good S E I protects: lithium ions pass through, electrons are blocked, so the breakdown nearly stops.", 3.4),
    ("But over hundreds of cycles, the skin thickens, and each bit of growth traps lithium that can never carry charge again.", 3.8),
    ("Particles also swell and shrink every cycle. Cracks appear, exposing fresh surface where more S E I grows.", 3.8),
    ("On a conceptual curve, capacity falls fast at first, then slowly. After a thousand cycles here, about eighty percent remains, a common point to call a battery worn out.", 3.8),
    ("Batteries also age on the shelf. Ageing is electrochemistry, mechanics and materials science, all at once.", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 8 — Voltage, capacity, energy and power (the worked example)
# ---------------------------------------------------------------------------

_scene("08", "Reading a battery label", [
    ("Battery labels hold numbers that look alike but measure different things. Let's read one.", 2.2),
    ("A hypothetical phone cell: three point seven volts, three thousand milliampere-hours. Volts are energy per charge; milliampere-hours are the charge itself.", 3.6),
    ("Three thousand milliampere-hours is three ampere-hours. An ampere-hour is one ampere for thirty-six hundred seconds, so the charge is ten thousand eight hundred coulombs.", 3.6),
    ("Divide by Faraday's constant: about zero point one one two moles of electrons in one full discharge.", 3.6),
    ("Predict: how much energy? Multiply the charge by the voltage.", 4.2),
    ("Three point seven volts times three ampere-hours: eleven point one watt-hours, about forty kilojoules.", 4.0),
    ("A nominal estimate: the real energy depends on how the voltage changes during discharge.", 2.6),
])

_scene("09", "Energy, power and resistance", [
    ("Energy is how much work a battery can do; power is how fast. Power equals voltage times current.", 2.6),
    ("At one ampere, our phone cell gives three point seven watts, for about three hours.", 3.0),
    ("Your turn. At three amperes, what's the power, and how long does it last?", 6.0),
    ("Eleven point one watts, for about one hour: three times the power, a third of the time, the same energy, ideally.", 3.6),
    ("But a real cell has internal resistance, and current through it costs voltage: the terminal voltage is E minus I R.", 3.0),
    ("With an illustrative zero point one ohms, one ampere leaves three point six volts; three amperes leave three point four. And the heat goes with current squared: three times the current, nine times the heat.", 4.0),
    ("So under heavy load, the voltage hits the cut-off sooner, and less energy comes out. Power-tool batteries are built for bursts; phone batteries for a long, steady day.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 9 — A battery that continuously eats fuel
# ---------------------------------------------------------------------------

_scene("10", "A battery that eats fuel", [
    ("Now, a battery that never runs flat, as long as we keep feeding it: a fuel cell.", 2.4),
    ("A battery carries its reactants inside. A fuel cell is fed from outside: hydrogen on one side, air on the other, a thin membrane between.", 3.0),
    ("In a proton exchange membrane, or P E M, cell, a platinum catalyst at the anode splits each hydrogen molecule into two protons and two electrons.", 3.6),
    ("Predict: the membrane lets protons through. What about the electrons?", 4.2),
    ("They're blocked, so they take the outside wire, through the motor, doing work, while the protons cross the membrane.", 3.4),
    ("At the cathode, oxygen meets the arriving protons and electrons, and makes water.", 3.4),
    ("Two hydrogen molecules give four protons and four electrons; one oxygen molecule takes them all. Overall: two hydrogen plus one oxygen make two water.", 3.6),
    ("That's part four's water electrolysis, in reverse. Stack a few hundred cells, and you can drive a bus, leaving only heat and a trickle of water.", 3.2),
])

# ---------------------------------------------------------------------------
# Chapter 10 — The hydrogen energy cycle
# ---------------------------------------------------------------------------

_scene("11", "The hydrogen round trip", [
    ("Join electrolysis and the fuel cell, and you get a loop: spare electricity splits water, the hydrogen is stored, and later a fuel cell turns it back into electricity.", 3.2),
    ("On paper the reactions are exact opposites. Predict: do we get back all the energy we put in?", 4.2),
    ("No. Both share one reversible voltage, one point two three volts. But part four's electrolyzer needed about one point eight three volts, and a fuel cell under load gives less: here, an illustrative zero point seven zero volts.", 3.8),
    ("The same electrons flow both ways, so energy follows voltage: only about thirty-eight percent comes back, before storage and compression take their share.", 3.8),
    ("So hydrogen is not an energy source. It's an energy carrier, only as clean as the electricity that made it.", 3.2),
])

# ---------------------------------------------------------------------------
# Chapter 11 — Why does iron rust?
# ---------------------------------------------------------------------------

_scene("12", "Why does iron rust?", [
    ("Now let's watch electron transfer where nobody wants it: on bare iron, in damp air.", 2.4),
    ("Zoom in: iron atoms in a metal lattice, under a thin water film with dissolved oxygen.", 3.0),
    ("At one spot, iron atoms give up two electrons each, and leave as iron two plus ions. That spot is an anode.", 3.4),
    ("Predict: where do the electrons go? The water film won't carry them.", 4.2),
    ("Through the metal, to another spot, where oxygen and water take them and form hydroxide ions: a cathode. The metal is the wire; the water is the electrolyte.", 3.8),
    ("Iron ions and hydroxide meet as iron hydroxide, which oxidizes further into a reddish-brown mix of iron oxides and oxyhydroxides: rust.", 3.6),
    ("Rust is porous and flaky, not protective, so water and oxygen keep reaching fresh metal, and the attack goes on.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 12 — The invisible cell beneath a water droplet (the answer)
# ---------------------------------------------------------------------------

_scene("13", "The battery under a raindrop", [
    ("Here's the most surprising cell of all: one drop of salty water on clean iron.", 2.8),
    ("Oxygen reaches the drop's thin edge easily; the thick centre runs short.", 3.0),
    ("Predict: where will the iron dissolve? Under the oxygen-rich edge, or the oxygen-poor centre?", 4.6),
    ("The centre. The oxygen-poor region becomes the anode, and its iron dissolves. At the oxygen-rich rim, oxygen is reduced: the cathode.", 3.4),
    ("With two indicators in the drop, you can see it: blue in the middle, where iron ions appear, pink at the edge, where hydroxide forms, and a ring of rust where they meet.", 4.0),
    ("Now compare it with the battery from the start: anode, cathode, electrolyte, and a path for electrons. Every part is here. The drop is a tiny galvanic cell, short-circuited through its own metal.", 4.2),
    ("So that's our answer. Batteries and rust run on the same electron transfer. A battery keeps the halves apart and sends the electrons through a wire, to do work. Corrosion lets them happen side by side on one metal, so the energy just becomes heat.", 4.4),
    ("Salt makes it worse: ions carry the current more easily, and chloride attacks protective films. That's why sea air is so hard on cars and bridges.", 2.8),
])

_scene("14", "How fast does iron disappear?", [
    ("How fast does the metal disappear? Part four's counting rule, run in reverse, can tell us.", 2.4),
    ("Take an illustrative corrosion current: one microampere on each square centimetre of iron, for one year.", 3.0),
    ("A year is thirty-one million, five hundred and thirty-six thousand seconds, so about thirty-one point five coulombs flow through each square centimetre.", 3.6),
    ("Divide by F, and by two electrons per iron atom, then multiply by iron's molar mass: about nine point one three milligrams of iron, gone.", 3.6),
    ("Divide by iron's density, seven point eight seven grams per cubic centimetre: a layer about eleven point six micrometres thick, every year.", 4.0),
    ("In one line: thinning rate equals current density times M, over z F rho. The rule that grew part four's copper coat now measures metal lost.", 3.2),
    ("Your turn. A salty coast might push ten times the current. How fast now?", 6.0),
    ("Ten times faster: about one hundred and sixteen micrometres a year, a millimetre of steel in under nine years, if the loss were uniform. Real pits can dig far deeper in places.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 13 — How chemistry protects metals
# ---------------------------------------------------------------------------

_scene("15", "How chemistry protects metals", [
    ("If corrosion is electrochemistry, can electrochemistry stop it?", 2.2),
    ("First, a barrier: paint keeps water and oxygen away. No electrolyte, no cell.", 3.0),
    ("Second, galvanizing: coating steel with zinc. Predict: if the zinc is scratched and steel shows through, which metal corrodes?", 4.6),
    ("The zinc. On the potential ladder, zinc, at minus zero point seven six volts, sits below iron, at minus zero point four four, so it gives up electrons first, and the steel becomes the protected cathode.", 3.8),
    ("That's sacrificial protection. Ship hulls carry zinc blocks that dissolve instead of the steel. By Faraday's law, one ampere for a year eats about ten point seven kilograms of zinc, so the blocks are replaced.", 3.8),
    ("Or skip the zinc: a power supply pushes electrons into the steel. That's impressed-current cathodic protection.", 3.0),
    ("Last, passivation. Stainless steel has at least ten point five percent chromium, which forms a compact oxide film just nanometres thick. Unlike porous rust, it seals the surface, though salt can break it locally.", 3.8),
    ("Sometimes we don't stop electron transfer; we redirect it, so the metal we care about survives.", 2.8),
])

# ---------------------------------------------------------------------------
# Chapter 14 — The final scientific insight
# ---------------------------------------------------------------------------

_scene("16", "The final insight", [
    ("Across five episodes, we've followed charge, energy and matter.", 2.2),
    ("Part one: chemical reactions push electrons through a wire. Part two: free energy sets the voltage. Part three: ions carry the current through solutions.", 3.4),
    ("Part four: electricity drives chemistry uphill, and Faraday counts the atoms. Today: batteries, fuel cells, and rust, a cell we never asked for.", 3.6),
    ("So: keep the two halves apart, connect them by a wire, and you have a battery. Let them meet on one surface, and you have corrosion.", 3.8),
    ("From a single electron to an electric car or a steel bridge, the same rules hold.", 3.0),
    ("Understand electron transfer, and you begin to understand the chemistry of the modern world.", 3.6),
    ("Thanks for watching Data Alchemist, and for following the charge through this whole series. Subscribe, and stay curious.", 4.4),
])
