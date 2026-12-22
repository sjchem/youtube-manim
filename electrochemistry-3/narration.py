"""Narration source: continuous spoken prose, cut into visual beats.

Each beat is ``(spoken text, visual hold weight)``. A beat's window is the
time its words take at ``PACE`` words per second plus ``weight × HOLD_SCALE``
seconds of visual hold: a meter settling, a prediction, a countdown.
Beat start times and scene lengths are *derived* from these windows, so
``config.SCENE_DURATIONS`` always matches the script. Scenes hold on a beat
with ``common.beat(scene, t, i)``.

Every number spoken here is checked against the model by
``python -m utils.conduct_data``.

Spelling for the cloned voice: numbers are written out in words, symbols as
they are read aloud ("kappa equals G times l over A", "one point four zero eight millisiemens per centimetre").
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
# Chapter 1 — The strange behaviour of water
# ---------------------------------------------------------------------------

_scene("01", "Three glasses of water", [
    ("Here are three glasses. Ultrapure water. Water with a pinch of table salt. And water with a spoonful of sugar. Each gets the same two electrodes and the same small, safe voltage.", 3.2),
    ("Predict: which ones will conduct electricity?", 4.4),
    ("Pure water: almost nothing, just a tiny current. Salt water: the meter leaps. Sugar water: almost nothing again.", 3.4),
    ("Strange. Salt and sugar both dissolve completely, and both vanish from sight. Yet electrically, they could hardly be more different.", 2.8),
    ("And here's something stranger. Dilute the salt water with pure water. The solution conducts less, as you'd expect. But a quantity called molar conductivity goes up.", 3.6),
    ("Weaker and stronger at the same time. How can that be?", 3.8),
    ("To find out, we'll follow electric charge through water, one ion at a time. Welcome to Data Alchemist. Electrochemistry, part three: how does electricity move through water?", 4.4),
])

# ---------------------------------------------------------------------------
# Chapter 2 — Why salt changes everything
# ---------------------------------------------------------------------------

_scene("02", "Why salt changes everything", [
    ("To carry a current, a material needs charges that can move. In a copper wire, those are electrons. So what moves in water?", 2.6),
    ("A water molecule is neutral overall, though its oxygen end is slightly negative, and its hydrogen ends slightly positive.", 2.6),
    ("Very rarely, one water molecule hands a proton to another. That makes a hydronium ion and a hydroxide ion: water's own charge carriers.", 3.4),
    ("But they are rare. At twenty-five degrees Celsius, each is about ten to the minus seven moles per litre: roughly one hydronium ion for every half a billion water molecules. So pure water conducts very poorly, though not quite zero.", 3.4),
    ("Now drop in a crystal of sodium chloride. It's already built from ions: sodium plus, and chloride minus.", 2.6),
    ("Water molecules turn their negative oxygen ends toward sodium, and their positive hydrogen ends toward chloride, and pull the ions away from the crystal, one by one.", 3.8),
    ("Each ion leaves wrapped in water, free to wander. Now the liquid is full of mobile charges.", 2.6),
    ("Sugar dissolves too, but its molecules come away whole, and neutral. No charges, no current.", 3.0),
    ("That's the difference. Salt is an electrolyte. Sugar is a non-electrolyte. Dissolving is not the same as making charge carriers.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 3 — Electricity without electrons moving through water
# ---------------------------------------------------------------------------

_scene("03", "Random motion, then drift", [
    ("Let's zoom into salt water. Even with no voltage, every ion is moving, jostled by water molecules, changing direction again and again.", 3.0),
    ("Follow one ion. Its path is a tangle. Averaged over all the ions, there's no net movement, and no current.", 3.6),
    ("Now switch on an electric field across the solution, pointing from the positive plate to the negative plate. Predict: which way will the ions go?", 4.4),
    ("Sodium ions feel a push along the field. Chloride ions feel a push the opposite way. The force is the charge times the field.", 3.2),
    ("But they don't speed up and race away. Water keeps bumping them. On top of the random jiggle, a slow, steady average motion appears. This is called drift.", 3.8),
    ("Here's the surprise. The ions move in opposite directions, yet both carry current the same way. Moving negative charge to the left is, electrically, the same as moving positive charge to the right.", 3.6),
    ("So the two currents add.", 2.8),
])

_scene("04", "How easily does an ion move?", [
    ("How fast is the drift? Double the field, and the drift speed doubles.", 2.8),
    ("The constant in between is called the ionic mobility, u. Drift speed equals mobility times the field strength. A more mobile ion drifts faster in the same field.", 3.2),
    ("And drift is slow. In a field of one volt per centimetre, a potassium ion drifts about seven point six micrometres per second: roughly a hair's width every ten seconds.", 3.8),
    ("Compare a metal. In copper, electrons flow through a fixed lattice of atoms. In salt water, the ions themselves travel.", 3.0),
    ("Where the wire meets the solution, the two kinds of current meet. Electrons arrive through the wire, and a reaction at the electrode surface hands the charge over to the ions.", 3.2),
    ("So the current through a solution depends on two things: how many ions there are, and how easily each one moves.", 3.2),
])

# ---------------------------------------------------------------------------
# Chapter 4 — The invisible baggage carried by ions
# ---------------------------------------------------------------------------

_scene("05", "The invisible baggage", [
    ("Which ion should move more easily: a small one, or a big one? Here are lithium and potassium. Lithium is the smaller ion. Predict the winner.", 4.6),
    ("Same field, same start. Go.", 3.2),
    ("Potassium wins. It drifts nearly twice as fast as lithium.", 3.0),
    ("Why? An ion in water never travels alone. Its charge holds water molecules close: a hydration shell.", 2.8),
    ("Lithium's small size packs its charge tightly, so it grips its water strongly. To move, it must drag that shell along. Its moving size ends up bigger than potassium's, even though its bare size is smaller.", 3.8),
    ("The shell isn't a rigid ball: waters come and go all the time. But on average, this baggage, together with the charge and how sticky the water is, decides the speed.", 3.4),
])

_scene("06", "The proton relay", [
    ("Some ions break all the rules. Hydrogen ions move about seven times faster than sodium ions. How?", 3.0),
    ("Water molecules link up through hydrogen bonds into a loose network. Put an extra proton on one of them, and you have a hydronium ion.", 3.0),
    ("Watch. The hydronium passes a proton to its neighbour. That neighbour passes one on, and the next, and the next.", 4.0),
    ("No single proton travels far. Each one only shifts a little. But the positive charge races along the chain, like buckets passed down a line of people.", 3.6),
    ("This relay is called the Grotthuss mechanism, first proposed more than two hundred years ago. Hydroxide ions use a similar trick, which is why they're fast too.", 3.2),
    ("A sodium ion, by contrast, has to carry its own shell the whole way. Nature found more than one way to move charge.", 3.2),
])

# ---------------------------------------------------------------------------
# Chapter 5 — What determines electrical resistance?
# ---------------------------------------------------------------------------

_scene("07", "What decides resistance?", [
    ("Now let's connect moving ions to things we can measure. Fill a simple box with salt solution, with metal plates at the two ends.", 2.8),
    ("Apply a voltage, and a current flows. Here the current is proportional to the voltage: V equals I R. Resistance, R, measures how strongly the box opposes the current.", 3.2),
    ("Our box holds zero point zero one molar potassium chloride. It's one centimetre long, with ends of one square centimetre. It measures about seven hundred and ten ohms.", 3.2),
    ("Predict: make the box twice as long. What happens to the resistance?", 4.4),
    ("It doubles. The ions must cross twice as much solution.", 2.8),
    ("Now make the ends twice as big instead. That opens twice as many side-by-side lanes for the ions, so the resistance halves.", 3.2),
    ("Put both together: R equals rho, times l over A. Length l, area A, and rho, the resistivity: a property of the solution itself.", 3.6),
])

_scene("08", "Flip it over", [
    ("Chemists usually prefer to ask how easily current flows. So let's flip resistance over.", 2.4),
    ("Conductance, G, is one over R. Its unit is the siemens: one siemens is one over an ohm.", 3.0),
    ("Flip resistivity too. Conductivity, kappa, is one over rho.", 2.8),
    ("Then G equals kappa, times A over l. Turn it around, and kappa equals G, times l over A.", 3.2),
    ("Here's why that matters. Three boxes of the same solution give three different resistances, but just one conductivity.", 3.8),
    ("Resistance and conductance belong to the apparatus. Conductivity belongs to the solution itself, at a given concentration and temperature.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 6 — How do we measure conductivity?
# ---------------------------------------------------------------------------

_scene("09", "Measuring conductivity", [
    ("In the lab, a conductivity probe does this job: two small parallel plates, dipped into the liquid.", 2.6),
    ("Real probes aren't perfect boxes. The field spreads out around the plates. So we fold all the geometry into one number: the cell constant.", 3.0),
    ("For ideal plates, it's l over A. Then kappa is simply the cell constant divided by the resistance.", 3.0),
    ("To find the cell constant, we calibrate. Dip the probe in a standard potassium chloride solution of known conductivity: one point four zero eight millisiemens per centimetre. It reads seven hundred and ten ohms, so the cell constant is about one point zero zero per centimetre.", 3.4),
    ("Now an unknown sample reads five hundred ohms. Kappa is one point zero zero over five hundred: zero point zero zero two zero zero siemens per centimetre. That's two point zero zero millisiemens per centimetre.", 3.6),
    ("Two tricks keep the reading honest. A steady direct current would pile ions onto the plates and drive reactions there, and the reading would creep. So meters use a small alternating signal, and the ions just shuffle back and forth.", 3.6),
    ("And conductivity climbs about two percent for every degree, so meters measure temperature too.", 2.8),
    ("Real example: water quality. Ultrapure water reads about zero point zero five five microsiemens per centimetre. Seawater conducts about a million times better.", 3.8),
])

# ---------------------------------------------------------------------------
# Chapter 7 — Conductivity per mole
# ---------------------------------------------------------------------------

_scene("10", "Conductivity per mole", [
    ("Conductivity tells us how well a whole solution conducts. But a stronger solution has more ions, so of course it conducts better.", 2.8),
    ("Picture two solutions, one with twice as many ions. If every ion worked just as hard, the conductivity would simply double.", 3.2),
    ("To compare fairly, divide by how much electrolyte is there. That's the molar conductivity, capital lambda m: kappa divided by the concentration, c.", 3.4),
    ("It's conductivity per mole of electrolyte. For our two solutions, it comes out exactly the same.", 2.8),
    ("Now, the units. Chemists measure kappa in siemens per centimetre, and concentration in moles per litre. And a litre is a cube, ten centimetres on each side.", 3.2),
    ("That's a thousand cubic centimetres. Converting litres into cubic centimetres brings in a factor of one thousand: lambda m equals one thousand kappa over c, in siemens square centimetres per mole.", 3.8),
    ("That thousand is not a law of nature. It's just a litre, counted in cubic centimetres. Forget it, and your answer is a thousand times off.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 8 — The dilution paradox
# ---------------------------------------------------------------------------

_scene("11", "The dilution paradox", [
    ("Now, back to our mystery. Take potassium chloride solution, and add water until it's ten times more dilute.", 2.6),
    ("The salt is all still there, just spread through ten times the volume. Watch the probe's window: it now holds only a tenth as many ions.", 3.6),
    ("Predict: what happens to kappa? And what happens to lambda m?", 4.4),
    ("Kappa falls. At zero point one zero molar, it's twelve point eight five millisiemens per centimetre. At zero point zero one molar, just one point four zero eight. About eighty-nine percent lower.", 3.4),
    ("Now divide by the concentration. One thousand times zero point zero one two eight five, over zero point one zero, gives one hundred and twenty-eight point five. After dilution: one hundred and forty point eight.", 3.4),
    ("So per mole, the salt conducts about nine point six percent better.", 3.2),
    ("Why? In a crowded solution, every ion is surrounded by a cloud of opposite charges, tugging back as it moves. Spread the ions out, and that drag weakens. Each ion moves more freely.", 3.8),
    ("So there's no contradiction. Fewer ions in every centimetre: less conductivity. Freer ions: more conductivity per mole. Two different questions, two different answers.", 4.0),
])

# ---------------------------------------------------------------------------
# Chapter 9 — Not all electrolytes behave the same way
# ---------------------------------------------------------------------------

_scene("12", "Strong and weak electrolytes", [
    ("So far, our salts split completely into ions. They're called strong electrolytes. Hydrochloric acid is one too.", 2.6),
    ("But meet acetic acid, the acid in vinegar. It's a weak electrolyte: most of its molecules stay whole. Only a few split into acetate and hydronium ions, and they keep pairing back up.", 3.4),
    ("The fraction that has ionized is called the degree of dissociation, alpha. At zero point one zero molar, alpha is only about one percent.", 3.0),
    ("Predict: dilute it tenfold, and tenfold again. Does alpha go up, go down, or stay the same?", 4.4),
    ("It goes up: to about four percent, then about twelve and a half percent. With more room, ions are less likely to meet and pair back up.", 3.4),
    ("Careful, though: the ions per litre still fall. Only the fraction rises.", 2.8),
    ("That's why diluting a weak electrolyte boosts its molar conductivity so much more than a strong one: more of it becomes ions.", 3.0),
    ("And strong or weak doesn't mean concentrated or dilute. In kitchen vinegar, only about one molecule in two hundred is ionized. It's concentrated, yet weak.", 3.6),
])

# ---------------------------------------------------------------------------
# Chapter 10 — The hidden shape of conductivity
# ---------------------------------------------------------------------------

_scene("13", "The hidden shape", [
    ("Let's plot it. Up: molar conductivity. Across: the square root of the concentration. Dilution moves us to the left.", 3.0),
    ("Hydrochloric acid traces an almost straight line. Its molar conductivity falls gently as the square root of the concentration grows.", 3.0),
    ("Follow the line to zero concentration, where the ions are so far apart that they ignore each other. The value there is the limiting molar conductivity: for hydrochloric acid, about four hundred and twenty-six point two.", 3.6),
    ("That gives a simple rule for dilute strong electrolytes: lambda m equals lambda m zero, minus B times the square root of c.", 3.0),
    ("Now acetic acid. Predict: will it make a line we can follow to zero?", 4.2),
    ("No. It hugs the floor, then shoots up near zero, as more and more molecules ionize. There's no straight line to follow to its end.", 3.6),
    ("Its limit, about three hundred and ninety point seven, is real, but we can't reach it this way. We need a cleverer route.", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 11 — Discovering Kohlrausch's law
# ---------------------------------------------------------------------------

_scene("14", "Kohlrausch's law", [
    ("At infinite dilution, each ion moves on its own, ignoring its partners. So each ion adds its own fixed share. This is Kohlrausch's law of independent migration of ions.", 3.4),
    ("Sodium chloride: one sodium share, plus one chloride share.", 2.6),
    ("Calcium chloride gives one calcium ion and two chloride ions, so: one calcium share, plus two chloride shares.", 3.0),
    ("Look at the sizes. The hydrogen ion's share dwarfs the others: that's the proton relay again.", 3.0),
    ("Now the trick for acetic acid. Take hydrochloric acid, add sodium acetate, and subtract sodium chloride.", 3.2),
    ("The sodium shares cancel. The chloride shares cancel. What's left is hydrogen plus acetate: exactly acetic acid.", 3.8),
    ("Four hundred and twenty-six point two, plus ninety-one point zero, minus one hundred and twenty-six point five: about three hundred and ninety point seven siemens square centimetres per mole.", 3.6),
    ("A number we couldn't measure directly, built from three that we can.", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 12 — Measuring invisible dissociation
# ---------------------------------------------------------------------------

_scene("15", "Counting the invisible", [
    ("Now we can count something invisible. How much of a weak acid has actually split into ions?", 2.6),
    ("In a dilute solution, molar conductivity is roughly proportional to the fraction ionized. So alpha is about lambda m, divided by its limiting value.", 3.0),
    ("Take zero point zero zero one molar acetic acid. Suppose it measures forty-nine point zero siemens square centimetres per mole.", 2.8),
    ("Alpha is forty-nine point zero over three hundred and ninety point seven: about zero point one two five. One molecule in every eight.", 3.6),
    ("Now go one step further. The acid left over is c times one minus alpha. Hydronium and acetate are c times alpha, each.", 3.0),
    ("Put them into the equilibrium expression: K a is about c alpha squared, over one minus alpha. That's about one point eight times ten to the minus five.", 3.6),
    ("From an electrical reading, we've counted ionized molecules and found an equilibrium constant, without ever seeing a single molecule.", 3.6),
])

# ---------------------------------------------------------------------------
# Chapter 13 — Why conductivity matters
# ---------------------------------------------------------------------------

_scene("16", "Why conductivity matters", [
    ("Conductivity reaches far beyond the textbook.", 1.8),
    ("In a battery, the electrolyte sets the internal resistance: two cells with the same voltage can deliver very different currents.", 3.2),
    ("Water plants track conductivity to spot dissolved salts. Fuel cells depend on how fast protons cross their membranes. And every nerve signal is ions moving through channels.", 3.4),
    ("It all comes down to three things: how many charge carriers, how much charge each one carries, and how easily it moves. Kappa equals F, times the sum of z, u and c over every ion.", 3.4),
    ("For our zero point zero one molar potassium chloride, that simple sum gives about one point five zero millisiemens per centimetre, within about six percent of the measured value. The ion atmosphere explains the rest.", 3.4),
    ("Part two showed where voltage comes from. Part three showed how charge moves. Next: what happens when we push charge through a cell on purpose, to make metal appear? Can we predict exactly how much, from just the current and the time?", 3.6),
    ("That's part four: electrolysis and Faraday's laws. Thanks for watching Data Alchemist. Subscribe, and keep following the charge.", 4.0),
])
