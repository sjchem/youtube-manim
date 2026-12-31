"""Narration source: continuous spoken prose, cut into visual beats.

Each beat is ``(spoken text, visual hold weight)``. A beat's window is the
time its words take at ``PACE`` words per second plus ``weight × HOLD_SCALE``
seconds of visual hold: a piston moving, a prediction, a countdown.
Beat start times and scene lengths are *derived* from these windows, so
``config.SCENE_DURATIONS`` always matches the script. Scenes hold on a beat
with ``common.beat(scene, t, i)``.

Every number spoken here is checked against the model by
``python -m utils.entropy_data``.

Spelling for the cloned voice: numbers are written out in words, symbols as
they are read aloud ("delta G equals delta H minus T delta S", "S equals k B times the natural log of omega").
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
# Chapter 1 — The mystery of time
# ---------------------------------------------------------------------------

_scene("01", "The film that runs backwards", [
    ("Watch a glass fall. It hits the floor and shatters into pieces.", 3.4),
    ("Now run the same film backwards. The pieces leap up, fit together perfectly, and the glass rises back into place.", 3.8),
    ("You know instantly that something is wrong. But what, exactly? Energy is conserved in both films. Energy alone doesn't forbid the reverse.", 3.0),
    ("Or take a hot cup of coffee. It cools, and its energy spreads into the room. Why does that energy never gather back and reheat the coffee?", 3.6),
    ("The first law can't answer that. Energy would balance either way. So why does nature only run one way?", 3.6),
    ("The answer is entropy, the idea behind the second law of thermodynamics. Welcome to Data Alchemist. Thermodynamics, part three.", 3.8),
])

# ---------------------------------------------------------------------------
# Chapter 2 — Why energy alone cannot predict nature
# ---------------------------------------------------------------------------

_scene("02", "Energy alone can't decide", [
    ("Earlier we kept energy's books. Delta U equals q plus w. At constant pressure, with only expansion work, the heat equals the system's enthalpy change, delta H.", 2.6),
    ("So maybe nature simply runs downhill in energy. A ball rolls down a slope. Fuel burns and releases heat. Atoms bond and settle lower.", 3.0),
    ("Predict. An ice cube sits in a warm room. Melting needs energy. Will it melt?", 4.0),
    ("Of course it melts. It soaks up six point zero one kilojoules per mole from the room, and melts anyway.", 3.4),
    ("Or squeeze an instant cold pack. A salt dissolves in water, and the pack turns icy cold. It absorbs heat, and still happens on its own.", 3.4),
    ("So lower energy can't be the whole story. Something else is competing with energy. To find it, we must stop seeing smooth matter, and start counting particles.", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 3 — Entropy is about probability
# ---------------------------------------------------------------------------

_scene("03", "Counting arrangements", [
    ("Take a box with two equal halves, and four gas molecules. Each molecule can be on the left, or on the right.", 2.6),
    ("One molecule has two choices. Two molecules have four arrangements. Four molecules have two times two times two times two: sixteen.", 3.4),
    ("Watch all sixteen appear. Now sort them by what we'd actually notice: how many are on the left.", 5.0),
    ("Predict. Which split has the most arrangements?", 4.0),
    ("All four on the left: just one arrangement. Three and one: four. Two and two: six arrangements. The even split wins.", 3.6),
    ("No molecule prefers the middle. Each one is equally happy on either side. The even split wins only because there are more ways to make it.", 3.0),
])

_scene("04", "A hundred molecules", [
    ("Now add more molecules, and keep counting. With four, the bars are wide. Lopsided splits still happen often.", 3.0),
    ("With twenty molecules, the bars crowd toward the middle.", 3.4),
    ("With a hundred, there are two to the power one hundred arrangements. That's about one followed by thirty zeros.", 3.6),
    ("And all hundred on the left? Exactly one arrangement. About one chance in ten to the thirty. You could check once a second since the universe began, and almost certainly never see it.", 3.6),
    ("And a hundred molecules is almost nothing. A single mole holds about six times ten to the twenty-three of them. For real gases, the split stays close to even. It's practically certain.", 3.2),
])

_scene("05", "The gas spreads itself", [
    ("Let's watch it happen. A hundred molecules, all in the left half. They bounce, and the wall keeps them there.", 3.2),
    ("Now lift the partition.", 2.8),
    ("They spread through the whole box. And the count on the left settles near fifty, wobbling a little.", 4.4),
    ("No molecule knows where to go. No force pushes the gas apart. There are simply vastly more arrangements with the gas spread out.", 3.2),
    ("Here's something strange. Reverse every molecule's velocity at once, and the laws of motion run the film backwards. The gas gathers itself back into the left half.", 5.4),
    ("So the backward film is allowed. It needs every molecule coordinated perfectly, which is overwhelmingly unlikely by chance. That's the statistical heart of entropy.", 3.2),
])

# ---------------------------------------------------------------------------
# Chapter 4 — What entropy actually measures
# ---------------------------------------------------------------------------

_scene("06", "Macrostates and microstates", [
    ("People often call entropy disorder. That's a handy start, but let's be more precise. We need two words.", 2.4),
    ("A macrostate is what we notice in bulk: pressure, volume, temperature. Or here, simply, three on the left and one on the right.", 3.0),
    ("A microstate is one exact arrangement of every particle that gives that macrostate. Three and one has four microstates.", 3.6),
    ("Ludwig Boltzmann linked them in one line. S equals k B times the natural log of omega.", 3.0),
    ("S is entropy. Omega counts the microstates. And k B, the Boltzmann constant, about one point three eight times ten to the minus twenty-three joules per kelvin, turns a count into entropy.", 3.4),
    ("Bigger omega, bigger entropy. The macrostate with the most microstates is the one we almost always find.", 3.0),
])

_scene("07", "Why a logarithm?", [
    ("Why a logarithm? Put two systems side by side. One has ten microstates, the other has twenty.", 2.8),
    ("Every state of one can pair with every state of the other. Together, ten times twenty: two hundred combinations. Counts multiply.", 3.8),
    ("But entropy should add, like mass or energy. A logarithm turns multiplying into adding. The log of two hundred is the log of ten plus the log of twenty.", 3.2),
    ("Now watch entropy grow in three everyday ways. A gas expands: more places to be.", 3.2),
    ("A substance warms: its energy can spread over more molecular motions.", 3.2),
    ("Ice melts: molecules leave the rigid lattice and gain new ways to move and arrange. In each case, more microstates, more entropy.", 3.2),
])

# ---------------------------------------------------------------------------
# Chapter 5 — The second law
# ---------------------------------------------------------------------------

_scene("08", "The second law", [
    ("Now we can state the second law. In an isolated system, a spontaneous change never lowers the entropy.", 2.6),
    ("But most systems trade energy with their surroundings. So we keep two accounts: the system, and everything around it. Delta S total is delta S system plus delta S surroundings.", 3.0),
    ("The second law: delta S total is greater than or equal to zero. It rises in every real, spontaneous change, and stays the same only in an ideal, reversible one.", 3.2),
    ("Predict. Water freezing in a freezer becomes an orderly crystal. Its entropy falls. Does that break the law?", 4.0),
    ("No. Freezing releases heat into the freezer. At minus ten degrees, the water loses about twenty-two joules per kelvin per mole, but its surroundings gain about twenty-three.", 3.6),
    ("The total still rises. That's how a fridge cools its food, and how living things build ordered cells: order here, paid for by more entropy out there.", 3.2),
])

# ---------------------------------------------------------------------------
# Chapter 6 — Why heat flows from hot to cold
# ---------------------------------------------------------------------------

_scene("09", "Why heat flows hot to cold", [
    ("Back to the coffee. How much entropy does heat carry? When heat q flows in gently at temperature T, the entropy change is q over T, with T in kelvin.", 2.8),
    ("Gently means reversibly. Entropy is a state function, so for any real change we can still find delta S along an imagined gentle path between the same two states.", 2.6),
    ("Two large reservoirs: one at four hundred kelvin, one at three hundred. Six hundred joules of heat flow from hot to cold.", 3.4),
    ("The hot side loses six hundred over four hundred: one point five joules per kelvin. The cold side gains six hundred over three hundred: two.", 3.4),
    ("Predict the total.", 4.0),
    ("Plus zero point five joules per kelvin. The same heat counts for more entropy where it's colder. Run it backwards, and the total would be minus zero point five. Forbidden.", 3.6),
    ("That's why the coffee never reheats itself. A fridge can push heat uphill, but only with work, and it dumps even more heat outside. Energy says how much moves. Entropy says which way.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 7 — The third law
# ---------------------------------------------------------------------------

_scene("10", "The third law", [
    ("What happens to entropy when things get very cold? Take a perfect crystal. At room temperature, its atoms jiggle about their places.", 2.8),
    ("Cool it. The jiggling calms, fewer energy states are within reach, and the number of microstates shrinks.", 4.4),
    ("At absolute zero, zero kelvin, minus two hundred and seventy-three point one five degrees Celsius, a perfect crystal has just one microstate. Omega is one.", 3.2),
    ("And the log of one is zero. So S equals zero. That's the third law: a perfect crystal's entropy approaches zero as its temperature approaches absolute zero.", 3.0),
    ("Zero entropy doesn't mean frozen still. Quantum physics leaves a tiny zero point jiggle, even in the ground state.", 2.6),
    ("So entropy gets a true zero. To find absolute entropy, we start near absolute zero and add up each bit of reversible heat divided by its temperature, including both melting and boiling.", 3.8),
])

# ---------------------------------------------------------------------------
# Chapter 8 — Gibbs free energy
# ---------------------------------------------------------------------------

_scene("11", "Gibbs energy", [
    ("We now have two tendencies. Releasing heat favours a change, because that heat raises the entropy of the surroundings. Raising the system's own entropy favours it too.", 2.8),
    ("Sometimes they agree. Sometimes they fight. At fixed temperature and pressure, with only expansion work, the surroundings' entropy then changes by minus delta H over T.", 3.2),
    ("So the total is delta S of the system, minus delta H over T. Now multiply that total by minus T.", 3.4),
    ("The bar flips and stretches. That's the Gibbs energy change: delta G equals delta H minus T delta S. It's minus T times the total entropy change.", 3.6),
    ("So total entropy up means Gibbs energy down. If delta G is negative, the change is favourable. If it's positive, the reverse is. At zero, the system is at equilibrium.", 3.2),
    ("The best part: we only need facts about the system itself. Josiah Willard Gibbs gave chemists a single number for the direction of change.", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 9 — Temperature can change nature's decision
# ---------------------------------------------------------------------------

_scene("12", "Temperature decides", [
    ("Look again: delta G equals delta H minus T delta S. Temperature multiplies the entropy term. So the hotter it is, the more entropy counts.", 2.8),
    ("Back to our ice cube. Melting costs six point zero one kilojoules per mole, and liquid water has more entropy than ice: about twenty-two joules per kelvin more. Near zero degrees, both barely change.", 3.0),
    ("Predict. At minus ten degrees Celsius, does the ice melt?", 4.0),
    ("No. T delta S is smaller than delta H, so delta G is positive: about plus two hundred and twenty joules per mole. The ice stays ice.", 3.4),
    ("Now warm the room to plus ten degrees. T delta S now beats delta H. Delta G turns negative, about minus two hundred and twenty joules, and the ice melts.", 4.2),
    ("The switch comes where the two terms balance: T equals delta H over delta S. Six thousand and ten over twenty-two: about two hundred and seventy-three kelvin. Zero degrees Celsius, the melting point.", 3.4),
    ("So that's why ice melts in a warm room. Melting costs energy, but above zero degrees, the entropy it gains wins. Nature runs the way that raises total entropy.", 3.6),
])

_scene("13", "Four cases, and your turn", [
    ("Delta H and delta S can each be positive or negative, so there are four cases. Draw delta G against temperature: a line that starts at delta H, with a slope of minus delta S.", 2.8),
    ("Heat released and entropy up: delta G is negative at every temperature. Hydrogen peroxide breaking down is like that.", 3.0),
    ("Heat absorbed and entropy down: positive at every temperature. Oxygen never turns itself into ozone.", 3.0),
    ("Heat absorbed and entropy up: favourable only when it's hot enough, like melting ice. Heat released and entropy down: favourable only when it's cold enough, like water freezing.", 3.4),
    ("This assumes delta H and delta S keep their signs over the range. Your turn. A lime kiln splits limestone: delta H is plus one hundred and seventy-eight kilojoules, delta S plus one hundred and sixty joules per kelvin. Above what temperature does it go? Pause, and try it.", 6.4),
    ("T equals delta H over delta S: one hundred and seventy-eight thousand over one hundred and sixty, about eleven hundred kelvin. Roughly eight hundred and forty degrees Celsius, which is why kilns run so hot.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 10 — Why chemical reactions eventually stop changing
# ---------------------------------------------------------------------------

_scene("14", "Why reactions stop", [
    ("Now a reaction that can run both ways: A turns into B, and B back into A. We start with pure A.", 2.8),
    ("At first, the forward reaction runs downhill. But as B builds up, the mixture changes, and so does the push. Picture the Gibbs energy of the whole mixture as a valley.", 3.4),
    ("The mixture rolls downhill, to the bottom of the valley. There, the slope is zero. Delta r G equals zero. That's equilibrium.", 3.8),
    ("The slope at any moment is delta r G standard plus R T times the natural log of Q, where Q describes the mixture right now. At equilibrium, Q becomes K, so delta r G standard equals minus R T natural log K.", 3.0),
    ("Try numbers. At room temperature, a delta r G standard of about minus five point seven kilojoules gives K equals ten: ten B for every A. Make it more negative, and K grows, favouring products.", 3.4),
    ("And equilibrium isn't stillness. Molecules still flip both ways, at equal rates. The totals hold steady while the molecules never stop.", 3.8),
])

# ---------------------------------------------------------------------------
# Chapter 11 — The difference between possible and fast
# ---------------------------------------------------------------------------

_scene("15", "Possible is not fast", [
    ("One last puzzle. Under ordinary conditions, graphite is more stable than diamond. Diamond to graphite has a delta G of about minus three kilojoules per mole.", 2.8),
    ("So why doesn't a diamond ring crumble into pencil lead?", 3.6),
    ("Picture a ball in a high valley, with a deeper valley beyond a mountain. The deeper valley is favourable, but the ball must first climb the mountain.", 3.8),
    ("For diamond, that mountain is enormous: rearranging its carbon bonds needs a huge activation energy. At room temperature, the climb practically never happens.", 3.0),
    ("Spontaneous doesn't mean fast. Gibbs energy tells us the direction. The activation barrier helps set the speed. That's the job of chemical kinetics.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 12 — The three laws and the direction of the universe
# ---------------------------------------------------------------------------

_scene("16", "The three laws and the arrow of time", [
    ("Let's gather the whole story.", 1.0),
    ("The first law: energy is conserved. Delta U equals q plus w. Energy moves and changes form, but never disappears.", 2.6),
    ("The second law: total entropy never decreases. Nature drifts toward the macrostates with the most microstates.", 2.6),
    ("The third law: a perfect crystal at absolute zero has zero entropy, the reference for absolute values. And Gibbs energy, delta H minus T delta S, decides the direction at constant temperature and pressure.", 3.0),
    ("Now look again. The shattered glass. The cooling coffee. The melting ice. The spreading gas. Each runs the way that multiplies the arrangements.", 4.2),
    ("The laws for single particles run equally well backwards. But with countless particles, one direction becomes overwhelmingly likely. That is the arrow of time.", 3.4),
    ("Energy is conserved. But the ways it is spread keep growing. Thanks for watching Data Alchemist. Subscribe, and keep following the energy.", 3.8),
])
