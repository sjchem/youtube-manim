"""Narration source: continuous spoken prose, cut into visual beats.

Each beat is ``(spoken text, visual hold weight)``. A beat's window is the
time its words take at ``PACE`` words per second plus ``weight × HOLD_SCALE``
seconds of visual hold: a meter settling, a prediction, a countdown.
Beat start times and scene lengths are *derived* from these windows, so
``config.SCENE_DURATIONS`` always matches the script. Scenes hold on a beat
with ``common.beat(scene, t, i)``.

Every number spoken here is checked against the model by
``python -m utils.echem_data``.

Spelling for the cloned voice: numbers are written out in words, symbols as
they are read aloud ("C u two plus", "E equals E standard minus", "one point one zero volts").
"""

from __future__ import annotations

import re

PACE = 2.65      # words per second used to size each beat's window
TRANSITION = 0.55   # closing fade of every scene, seconds
HOLD_SCALE = 0.58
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
# Chapter 1 — A battery with two identical metals
# ---------------------------------------------------------------------------

_scene("01", "A battery from one metal", [
    ("Take two identical strips of copper. Stand each in blue copper sulfate solution, and join them with a wire, a salt bridge and a voltmeter.", 3.4),
    ("Same metal. Same solution. Same concentration. Predict: what will the voltmeter read?", 4.4),
    ("Zero. Nothing is different between the two sides, so there's no voltage. Just what we'd expect.", 2.6),
    ("Now change just one thing. Dilute the left solution, a hundred times.", 4.4),
    ("The voltmeter wakes up: about zero point zero five nine volts. Swap the meter for a small load, and electrons start to flow, from the dilute side to the concentrated side.", 3.6),
    ("A battery made from just one metal. Its energy comes from nothing but a difference in concentration. How is that possible?", 3.2),
    ("In part one, we built batteries from two different metals. But we never explained where voltage actually comes from.", 2.4),
    ("Today we dive into the boundary between a metal and a liquid, build a scale for voltage, and discover the equation that predicts it: the Nernst equation. Welcome to Data Alchemist. Electrochemistry, part two.", 4.4),
])

# ---------------------------------------------------------------------------
# Chapter 2 — What does voltage actually measure?
# ---------------------------------------------------------------------------

_scene("02", "What does voltage measure?", [
    ("First: what is voltage, exactly?", 1.6),
    ("Picture a positive charge in an electric field. Like a ball on a hill, its position gives it energy: electrical potential energy.", 2.8),
    ("Let it roll down. Two coulombs falling here release three joules. Divide the energy by the charge: one point five joules per coulomb.", 3.6),
    ("That's the voltage. Voltage is energy per unit charge, and one volt means one joule per coulomb.", 3.0),
    ("So a one point five volt battery gives each coulomb that passes through it up to one point five joules of energy.", 2.8),
    ("Predict: leave the battery in a drawer, with nothing connected. Does it still have its voltage?", 4.2),
    ("Yes. The meter still reads one point five zero volts, with zero current. Voltage is the push that's available. Current is how fast charge actually flows.", 2.8),
    ("Close the switch, and charge starts to move. Same voltage, but now there's a current, measured in coulombs per second.", 2.6),
    ("So inside a chemical cell, where does this energy per charge come from? Let's look at the surface of an electrode.", 2.4),
])

# ---------------------------------------------------------------------------
# Chapter 3 — The invisible interface
# ---------------------------------------------------------------------------

_scene("03", "Inside the boundary", [
    ("Dip a zinc strip into a solution of zinc ions. From the outside, nothing seems to happen.", 2.2),
    ("But zoom in to the boundary. On one side, zinc atoms in a crystal, sharing a sea of mobile electrons. On the other, zinc ions, each wrapped in water.", 3.2),
    ("Watch a surface atom. It can leave as a zinc ion, leaving its two electrons behind in the metal. That's oxidation.", 3.4),
    ("And the reverse can happen too. A zinc ion sheds its water, collects two electrons from the metal, and joins the crystal. That's reduction.", 3.4),
    ("Predict: will the zinc keep dissolving forever?", 4.2),
    ("No. Every ion that leaves makes the metal a little more negative, and that pulls ions back. Soon atoms leave and ions return at the same rate.", 3.4),
    ("The net current falls to zero, but the exchange never stops. That's a dynamic equilibrium, and it leaves the metal and the solution with opposite charges.", 3.2),
])

_scene("04", "The electrical double layer", [
    ("Zoom in further, to the last billionth of a metre. Here, charges sort themselves into layers.", 2.4),
    ("Suppose the metal surface carries extra electrons. Water molecules turn to face it, and positive ions crowd in close: a compact layer, just a molecule or two thick.", 3.6),
    ("Further out, the extra positive ions thin into a fuzzy cloud, the diffuse layer, until the solution looks ordinary again.", 3.0),
    ("Two layers of opposite charge, side by side. This is the electrical double layer.", 2.8),
    ("Across it, the electrical potential changes steeply, by a fraction of a volt over less than a nanometre. That's an electric field of hundreds of millions of volts per metre.", 3.6),
    ("Change the metal, and the balance changes. Copper holds on to its atoms differently from zinc, so its interface settles at a different potential.", 3.2),
    ("So an electrode potential has two parts: how strongly atoms prefer being ions, and the charge separation that creates. Supercapacitors store energy in exactly this layer, and charge in seconds.", 3.2),
])

# ---------------------------------------------------------------------------
# Chapter 4 — Finding zero volts
# ---------------------------------------------------------------------------

_scene("05", "Finding zero volts", [
    ("Here's a problem. Can we measure the potential of a single electrode, on its own?", 2.4),
    ("No. A voltmeter has two leads. It only ever measures a difference between two points.", 2.8),
    ("Mountains have the same problem. Everest's height, eight thousand eight hundred and forty-nine metres, is measured from an agreed zero: sea level. Electrochemists agreed on a zero too.", 3.2),
    ("It's the standard hydrogen electrode: platinum in acid, with hydrogen gas bubbling over it. The platinum lets hydrogen molecules and hydrogen ions turn into each other.", 3.6),
    ("Under standard conditions, with the acid at an effective concentration of one and the hydrogen at one bar, its potential is defined as exactly zero volts.", 3.2),
    ("That doesn't mean nothing happens there. It's simply the point we measure from, like sea level.", 2.4),
    ("Now connect zinc against it. At twenty-five degrees Celsius, the meter reads minus zero point seven six volts. Swap in copper: plus zero point three four volts.", 3.8),
    ("And now every electrode gets a number we can compare.", 2.6),
])

# ---------------------------------------------------------------------------
# Chapter 5 — Ranking chemical tendencies
# ---------------------------------------------------------------------------

_scene("06", "Ranking chemical tendencies", [
    ("Line up the measured electrodes on one scale, and you get the electrochemical series.", 3.0),
    ("Every entry is written as a reduction: ions gaining electrons. Zinc ions plus two electrons give zinc, at minus zero point seven six volts.", 3.0),
    ("Copper sits higher. Silver, higher still. The higher the potential, the more strongly the ions grab electrons. Silver ions are strong oxidizing agents.", 3.0),
    ("Down at the low end, magnesium and zinc atoms give electrons away easily. They're strong reducing agents.", 2.8),
    ("So pair zinc with copper. The higher one, copper, is reduced: it's the cathode. The lower one, zinc, is oxidized: it's the anode. No memorizing needed.", 3.2),
    ("Predict: pair copper with silver instead. Is copper still the cathode?", 4.4),
    ("No. Now copper is the lower one, so copper is oxidized: it's the anode. Roles are relative.", 3.0),
    ("Ships use this. Zinc blocks on a steel hull sit lower than iron, so the zinc corrodes instead of the ship. One warning: the scale shows which way a reaction wants to go, not how fast.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 6 — The mystery of 1.10 volts
# ---------------------------------------------------------------------------

_scene("07", "The mystery of one point one zero volts", [
    ("Back to the Daniell cell from part one, and its mysterious one point one zero volts.", 2.4),
    ("Put both electrodes on the scale. Copper at plus zero point three four. Zinc at minus zero point seven six. The gap between them is the cell's voltage.", 3.4),
    ("E cell equals E cathode minus E anode. Zero point three four, minus minus zero point seven six: one point one zero volts. Watch that double minus. It's where most mistakes happen.", 3.6),
    ("Now a trap. With silver, the balanced equation needs two silver ions. Predict: should we double silver's voltage too?", 4.6),
    ("No. Double the reaction, and you double the energy, and you double the charge. Energy per charge stays exactly the same.", 3.4),
    ("So the copper silver cell gives zero point eight zero minus zero point three four: zero point four six volts. Voltage is an intensive property, like temperature.", 3.0),
    ("A big D cell and a small double A cell both give one point five volts. The big one stores more charge and lasts longer, but it doesn't push any harder.", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 7 — Connecting chemistry to energy
# ---------------------------------------------------------------------------

_scene("08", "From volts to energy", [
    ("Voltage is energy per charge. So how much energy can a whole reaction deliver? First, count the charge.", 2.4),
    ("One electron carries a tiny charge: one point six zero two times ten to the minus nineteen coulombs.", 2.8),
    ("Now zoom out to a whole mole of electrons, six point zero two two times ten to the twenty-three of them. Together they carry about ninety-six thousand four hundred and eighty-five coulombs. That's the Faraday constant, F.", 3.8),
    ("A reaction that moves n moles of electrons moves n F coulombs. Multiply by the voltage, coulombs times joules per coulomb, and you get joules: the maximum electrical work, drawn gently, with almost no current.", 3.2),
    ("That work comes from the fall in Gibbs energy. Delta G equals minus n F E.", 3.2),
    ("The minus sign matters. Positive voltage, negative delta G: the reaction runs by itself. Zero voltage, zero delta G. Negative voltage: it won't go that way on its own.", 3.4),
    ("For the Daniell cell, two moles of electrons at one point one zero volts: delta G is about minus two hundred and twelve kilojoules per mole of reaction.", 3.2),
    ("A hydrogen fuel cell gives one point two three volts: two hundred and thirty-seven kilojoules for every mole of water it makes. A voltmeter is a window into the energy of chemistry.", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 8 — Why concentration matters
# ---------------------------------------------------------------------------

_scene("09", "Why concentration matters", [
    ("So far, every value was a standard one, with every solution at an effective concentration of one. Real batteries don't stay standard.", 2.4),
    ("Run the Daniell cell. Predict: as it runs, does its voltage go up, or down?", 4.4),
    ("Watch the solutions. Zinc ions pile up on the left. Copper ions are used up on the right.", 3.2),
    ("To track the mixture, chemists use the reaction quotient, Q: products over reactants. Here, Q is the zinc ion concentration divided by the copper ion concentration.", 3.2),
    ("The solid metals don't appear: a pure solid counts as one. And each concentration is measured against the standard, one mole per litre, so Q is just a number.", 3.0),
    ("As the cell runs, Q climbs, and the voltage slowly falls. The reaction is losing its drive.", 3.8),
    ("That's one reason a flashlight dims as its battery runs down. A battery's voltage depends not only on its metals, but on what's in the solution.", 2.8),
])

# ---------------------------------------------------------------------------
# Chapter 9 — Discovering the Nernst equation
# ---------------------------------------------------------------------------

_scene("10", "Discovering the Nernst equation", [
    ("We now have every piece we need. From thermodynamics, delta G depends on the mixture.", 2.2),
    ("Delta G equals delta G standard, plus R T times the natural log of Q. The first term is the standard drive. The second corrects it for the real mixture.", 3.8),
    ("But we just learned that delta G equals minus n F E. And under standard conditions, delta G standard equals minus n F E standard.", 3.2),
    ("Swap them in. Minus n F E equals minus n F E standard, plus R T natural log Q.", 3.4),
    ("Now divide every term by minus n F.", 3.2),
    ("E equals E standard, minus R T over n F, natural log Q. This is the Nernst equation. It ties a cell's voltage to temperature, to the electrons transferred, and to the mixture inside.", 4.0),
    ("It didn't come from nowhere. It's thermodynamics, written in volts.", 2.6),
])

_scene("11", "The twenty-five degree shortcut", [
    ("At twenty-five degrees Celsius, about two hundred and ninety-eight kelvin, we can tidy it up.", 2.0),
    ("Put in R, T and F, and switch from natural logs to ordinary base ten logs. The whole factor becomes zero point zero five nine one six volts, divided by n.", 3.6),
    ("E equals E standard, minus zero point zero five nine one six over n, times log Q.", 3.2),
    ("Plot it for the Daniell cell, with n equal to two. When Q is one, its log is zero, and E is exactly the standard voltage.", 3.2),
    ("Every tenfold rise in Q lowers the voltage by about thirty millivolts. Every tenfold fall raises it.", 3.6),
    ("One warning: this shortcut only works at twenty-five degrees. At any other temperature, go back to R T over n F.", 2.6),
])

# ---------------------------------------------------------------------------
# Chapter 10 — A battery whose voltage changes
# ---------------------------------------------------------------------------

_scene("12", "A battery whose voltage changes", [
    ("Let's put in numbers. The Daniell cell, standard voltage one point one zero volts.", 1.8),
    ("Make the zinc ion solution zero point one zero molar, and the copper ion solution zero point zero zero one molar. Predict: will the voltage be above or below one point one zero?", 4.6),
    ("Q is zero point one zero over zero point zero zero one: one hundred. Two electrons move, so n is two.", 2.8),
    ("The log of one hundred is two. So E is one point one zero, minus zero point zero five nine one six: about one point zero four one volts. Below.", 3.4),
    ("Swap the concentrations. Now Q is zero point zero one, its log is minus two, and the correction turns positive: about one point one five nine volts.", 3.4),
    ("Remember the teaser at the end of part one? Diluting the zinc pushed the meter up to one point one six volts. Same equation.", 2.8),
    ("Same metals, different voltage. So voltage can reveal what's in a solution. A p H meter does exactly this: its glass electrode shifts about fifty-nine millivolts for every tenfold change in hydrogen ions.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 11 — When voltage disappears
# ---------------------------------------------------------------------------

_scene("13", "When voltage disappears", [
    ("Let a cell keep running. Reactants get used up, products pile up, and the drive gets weaker.", 2.4),
    ("Draw the Gibbs energy of the mixture as the reaction goes. The cell's voltage follows the slope of this curve: steep slope, big voltage.", 3.4),
    ("Predict: what does the voltmeter read at the very bottom?", 4.4),
    ("Zero. At the bottom, the curve is flat. Delta G is zero, the cell voltage is zero, and Q has become the equilibrium constant, K.", 3.4),
    ("Put E equals zero and Q equals K into the Nernst equation, and rearrange: E standard equals R T over n F, natural log K.", 3.4),
    ("One honest caution: a flat phone battery isn't at equilibrium. Losses, wear and a cut off voltage stop real batteries long before that.", 2.6),
])

_scene("14", "One drive, three faces", [
    ("Now try it on the Daniell cell. At twenty-five degrees, log K equals two times one point one zero, divided by zero point zero five nine one six.", 2.8),
    ("That's about thirty-seven point two. So K is about one point five times ten to the thirty-seven.", 3.4),
    ("A one followed by thirty-seven zeros. At equilibrium, zinc ions outnumber copper ions by more than ten trillion trillion trillion to one. A modest one point one zero volts hides an overwhelming preference.", 3.4),
    ("Three quantities, one drive. Delta G standard equals minus n F E standard. And it also equals minus R T natural log K.", 3.4),
    ("Energy, voltage and equilibrium: three views of the same thing. Measure one, and you know the other two.", 3.8),
])

# ---------------------------------------------------------------------------
# Chapter 12 — A battery made from concentration differences
# ---------------------------------------------------------------------------

_scene("15", "The mystery solved", [
    ("Now, back to our mystery. Two copper strips, in copper sulfate solutions, one dilute and one concentrated.", 2.4),
    ("Same metal, same couple, so the standard voltage is exactly zero. Predict: which strip becomes the anode?", 4.4),
    ("The dilute side. There, copper atoms dissolve, adding copper ions to the solution. On the concentrated side, copper ions plate out as copper metal.", 3.4),
    ("Both sides move toward the middle. The concentrations are evening out.", 2.6),
    ("The Nernst equation, with E standard zero, gives E equals zero point zero five nine one six over two, times the log of zero point one zero over zero point zero zero one.", 3.0),
    ("The log is two, so the voltage is about zero point zero five nine volts: exactly what our meter showed at the start.", 3.2),
    ("So the voltage didn't come from two different metals. It came from the same ions at two different concentrations. As the concentrations become equal, the voltage fades to zero.", 3.6),
    ("Your nerves use the same trick. Potassium is about twenty-eight times more concentrated inside a nerve cell than outside: worth about minus eighty-nine millivolts. Every heartbeat and every thought depends on concentration cells.", 3.6),
])

# ---------------------------------------------------------------------------
# Chapter 13 — The hidden connection
# ---------------------------------------------------------------------------

_scene("16", "The hidden connection", [
    ("So, where does voltage come from? Not from inside a piece of metal alone.", 2.2),
    ("It's born at the double layer, where atoms, electrons and ions trade places. We measure it against the hydrogen electrode, and it carries Gibbs energy: delta G equals minus n F E.", 3.2),
    ("And the Nernst equation showed that even a difference in concentration can become a source of electricity.", 3.0),
    ("But a voltage alone doesn't guarantee a big current. The charge still has to travel through the solution, carried by ions.", 2.6),
    ("Why does a pinch of salt make water conduct? Why does diluting a solution make each ion work better, while the solution as a whole conducts less? And what decides how easily ions move through a liquid?", 3.4),
    ("That's part three: how does electricity move through water? Thanks for watching Data Alchemist. Subscribe, and keep following the electrons.", 4.0),
])
