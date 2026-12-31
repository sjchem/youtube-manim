"""Narration source: continuous spoken prose, cut into visual beats.

Each beat is ``(spoken text, visual hold weight)``. A beat's window is the
time its words take at ``PACE`` words per second plus ``weight × HOLD_SCALE``
seconds of visual hold: a derivation step, a live rotation, a countdown.
Beat start times and scene lengths are *derived* from these windows, so
``config.SCENE_DURATIONS`` always matches the script. Scenes hold on a beat
with ``common.beat(scene, t, i)``.

Every number spoken here is checked against the model by
``python -m utils.taylor_data``.

Spelling for the cloned voice: numbers are written out in words, symbols as
they are read aloud ("x naught", "e to the x", "x squared over two",
"n factorial", "root two").
"""

from __future__ import annotations

import re

PACE = 2.65      # words per second used to size each beat's window
TRANSITION = 0.55   # closing fade of every scene, seconds
HOLD_SCALE = 0.65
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
# Chapter 1 — Can mathematics predict the future?
# ---------------------------------------------------------------------------

_scene("01", "A spaceship in the dark", [
    ("Imagine you are flying a spaceship around a planet. Suddenly, every sensor goes dark. You can no longer see where you are going.", 3.0),
    ("But in the last instant before the blackout, you recorded four things: where you were, how fast you were moving, how your velocity was changing, and even how that change was changing.", 3.0),
    ("So here is our question. How much of the future is hidden inside a single instant?", 3.2),
    ("In the complex numbers master class, an arrow turned in a plane. Today that plane comes back, to explain something strange. Welcome to Data Alchemist.", 2.6),
    ("Our tool is one of the most useful ideas in mathematics, the Taylor series. We will meet it in motion, in curves, inside your calculator, in a hot steel bridge, and in the way AI learns.", 2.4),
])

_scene("02", "What one instant knows", [
    ("Freeze the ship at that last instant. Its position is a single point. Its velocity is an arrow along the path.", 2.6),
    ("For this steady circular orbit, acceleration points toward the planet. Jerk, the change in acceleration, points backwards along the path. These predictions assume the same motion continues; an unexpected force would change the future.", 3.2),
    ("A derivative measures how something changes. Velocity is the change in position; acceleration is the change in velocity; jerk is the change in acceleration. Each gives another reading at the same instant.", 2.4),
    ("The first layers make a simple motion recipe: start where you are, add how far your speed takes you, then correct for acceleration. With constant acceleration, this familiar physics equation is exact.", 3.0),
    ("That familiar equation is secretly the start of a Taylor series. Let's see what it can predict.", 1.8),
])

_scene("03", "Predictions, layer by layer", [
    ("Let's predict the ship's path, one layer at a time. Before it moves, guess: how many layers do we need to stay on the orbit?", 3.8),
    ("Position only: the ship just stays put. That prediction fails at once.", 2.2),
    ("Add velocity: the ship flies off along a straight line, the tangent. Good for a moment, then it drifts away.", 2.8),
    ("Add acceleration, with its one half: the path curves toward the planet and hugs the orbit for longer.", 2.8),
    ("Add jerk, with a one sixth: the prediction bends back and stays close for longer still.", 2.8),
    ("Now measure the miss after about a sixth of an orbit. Position only misses by ninety-six percent of the radius. With velocity, forty-nine percent. With acceleration, sixteen percent. With jerk, just four percent.", 3.6),
    ("Here each extra layer improves the nearby prediction. But two questions remain. Where do the one half and the one sixth come from? And how far ahead can a prediction possibly reach?", 2.6),
])

# ---------------------------------------------------------------------------
# Chapter 2 — How to build a curve from nothing
# ---------------------------------------------------------------------------

_scene("04", "Copy a curve with knobs", [
    ("Leave the ship for a moment. Here is a famous curve, y equals e to the x, the curve that grows in proportion to itself. Our job: copy it near zero using only simple powers of x.", 2.4),
    ("Think of a polynomial as a machine with knobs: a constant, a number times x, a number times x squared, and so on. We turn the knobs one at a time.", 2.4),
    ("Knob one: match the height. At x equals zero every power of x vanishes, so the constant alone must equal e to the zero, which is one.", 2.6),
    ("A flat line at height one. Right height, wrong direction.", 2.0),
    ("Knob two: match the slope. The slope of e to the x at zero is also one, so we tilt the line. One plus x. Now it touches the curve and points the same way. That's the tangent line.", 3.2),
])

_scene("05", "Where one half comes from", [
    ("Knob three: match the bend. The curve bends upward, and its second derivative at zero is one. How much x squared do we need? Make a guess.", 3.6),
    ("Watch x squared. Differentiate it once and you get two x. Differentiate again and you get two. So x squared bends twice as fast as we need.", 2.6),
    ("We need only one half of it. That's where the one half comes from: one plus x plus x squared over two.", 2.8),
    ("Now x cubed. Watch the power fall down every time we differentiate: three, then two, then one. Three times two times one is six. So the next knob is one sixth.", 3.2),
    ("The numbers piling up are factorials. Three factorial is six, four factorial is twenty-four, and five factorial is one hundred and twenty.", 2.4),
])

_scene("06", "The recipe and the number e", [
    ("So the recipe is simple. Measure a change, divide by the matching factorial, and add a correction. That is what this compact formula says. Nobody needs to memorize it; the pictures explain why it works.", 2.6),
    ("For e to the x, every derivative at zero is one. Watch each new term hug the curve a little further from zero.", 4.2),
    ("Check at x equals one. One plus one is two. Add one half: two point five. Add one sixth: about two point six seven.", 2.4),
    ("Your turn. What is the next term? Pause and guess.", 4.6),
    ("It's one over twenty-four, giving about two point seven zero eight. The terms shrink fast, and the sum closes in on e, about two point seven one eight.", 2.8),
    ("But why factorials? There is a second, beautiful answer, and it is geometry.", 1.8),
])

# ---------------------------------------------------------------------------
# Chapter 3 — The hidden geometry of factorials
# ---------------------------------------------------------------------------

_scene("07", "The one half is a triangle", [
    ("Back to motion. On a velocity time graph, the distance travelled is the area under the graph.", 2.0),
    ("Constant velocity: four metres per second for three seconds. The area is a rectangle, twelve metres. One layer, one stretch of time.", 2.8),
    ("Now start from rest with a constant acceleration of two metres per second squared. The velocity climbs in a straight line, up to six metres per second.", 2.6),
    ("Predict: what shape is the area now?", 3.4),
    ("A triangle, exactly half of the rectangle around it. Half of three times six is nine metres. And one half a t squared gives the same nine metres. The one half is a triangle.", 3.2),
])

_scene("08", "Two moments, two orders", [
    ("Why exactly half? Pick two moments inside those three seconds, and call them s and u. Every pair is one point in a square.", 2.8),
    ("The triangle holds the pairs where u comes before s. The other half holds the opposite order.", 2.6),
    ("A numerical experiment: drop four hundred random pairs. Two hundred and two land in our triangle, about half.", 3.6),
    ("Two moments can be ordered in two ways, and by symmetry each order gets an equal share. That two is two factorial.", 2.6),
])

_scene("09", "Six pieces of a cube", [
    ("Now add jerk, so the acceleration itself grows. Three layers of accumulation means three moments to order, and the square becomes a cube.", 2.8),
    ("Three moments can be ordered in three times two times one, six ways. Each ordering fills a pointed solid inside the cube, a tetrahedron.", 3.2),
    ("Watch the cube come apart. Six tetrahedra, all the same size, each one sixth of the cube.", 5.0),
    ("Random points agree: of six hundred, ninety-nine land in one piece, close to one in six.", 3.2),
    ("That is the one sixth in jerk times t cubed over six. Four moments give twenty-four orderings, so one over twenty-four. In general, one over n factorial.", 3.0),
    ("The factorial is not just algebra. It is the geometry of putting moments in order.", 2.4),
])

# ---------------------------------------------------------------------------
# Chapter 4 — The universal language of functions
# ---------------------------------------------------------------------------

_scene("10", "Anchor anywhere", [
    ("So far we have always expanded around zero. But the instant we know can be anywhere. Call that anchor point a.", 2.2),
    ("Watch a matching parabola slide along a sine wave. Wherever we anchor it, it copies the height, the slope and the bend at that point.", 4.0),
    ("Measure distance from the anchor and use the same recipe: start at its height, follow its slope, correct for its bend, and keep building. A finite version is a Taylor polynomial. Anchored at zero, it is called a Maclaurin polynomial.", 2.8),
    ("Keep adding terms forever and you get the Taylor series. Does it really equal the function? That question will matter soon.", 2.4),
    ("The input could be time, temperature, a sound wave, or a setting inside an AI model. The language is universal.", 2.2),
])

_scene("11", "A polynomial learns to wave", [
    ("Let's build the series for sine. Differentiate sine and you get cosine; then minus sine, then minus cosine, then sine again. The derivatives go round in a cycle of four.", 3.0),
    ("At zero, that cycle reads zero, one, zero, minus one. So only odd powers survive, with alternating signs: x minus x cubed over six, plus x to the fifth over one hundred and twenty, and so on.", 2.6),
    ("Predict: these nonconstant polynomials eventually shoot away. Can adding more terms help them follow a wave that wiggles forever?", 3.4),
    ("Watch. Adding terms brings a wider stretch of the wave into view. The green curve follows more of the white wave.", 5.6),
    ("For any fixed input, enough terms bring the sum as close to sine as we like. The sine series works for every real number in radians, and so do the series for cosine and for e to the x.", 2.4),
    ("And remember the spaceship? Its predictions across were the cosine series, and its predictions upward were the sine series. The orbit was a Taylor series all along.", 3.2),
])

_scene("12", "The secret inside your calculator", [
    ("How can we find the sine of zero point five without drawing a triangle? Let us build a simple demonstration using ordinary arithmetic.", 2.0),
    ("Use four terms of the series. Start with zero point five. Subtract zero point five cubed over six. Add the fifth power over one hundred and twenty. Subtract the seventh power over five thousand and forty.", 2.4),
    ("Watch the digits lock in, one term at a time.", 4.6),
    ("Four terms give seven correct decimal places. The error is about five billionths.", 2.6),
    ("Real calculators may use tuned polynomials or other algorithms. This is a demonstration of the idea: turn a hard function into simpler arithmetic.", 2.0),
    ("And the idea is older than Taylor. Around fourteen hundred, Madhava of Sangamagrama in Kerala found infinite series for sine and cosine, about three centuries before Brook Taylor published his general method in seventeen fifteen.", 2.6),
])

# ---------------------------------------------------------------------------
# Chapter 5 — The invisible wall of mathematics
# ---------------------------------------------------------------------------

_scene("13", "An innocent curve", [
    ("More terms helped our first examples. Will they always help? Meet an innocent curve: one over one plus x squared. Along the real number line, it is smooth everywhere. No corners, no cliffs.", 2.4),
    ("Its series is simple: one minus x squared plus x to the fourth minus x to the sixth, and so on.", 2.2),
    ("Watch the partial sums. Between minus one and one, they settle onto the curve.", 3.8),
    ("Outside, they fly away wildly, and more terms only make it worse.", 3.6),
    ("At x equals one, the sums just flip: one, zero, one, zero, forever.", 2.6),
    ("But look at the curve at one. Nothing happens there. So why does the prediction hit an invisible wall at a distance of one?", 3.6),
])

_scene("14", "Towers in the complex plane", [
    ("The clue hides in a bigger map: the complex plane. The horizontal direction holds real numbers; the other holds imaginary numbers. Let our input move across this map.", 2.6),
    ("Above every point of the plane, plot the size of the function. Over the real line, we see our gentle bell.", 3.8),
    ("But off the line, two towers shoot up to infinity, at i and at minus i. There, one plus z squared is zero.", 4.4),
    ("Both towers stand exactly one unit from zero. Draw the largest circle around zero that avoids them. Its radius is one.", 3.6),
    ("That circle is the disc of convergence, and its radius is the radius of convergence. Inside it the series works; beyond it, the series must fail. The wall on the real line is the shadow of towers we couldn't see.", 3.6),
    ("So here is our answer. For this curve, the nearest hidden singularities set how far this one series can reach. That is a limit of the series, not a promise of perfect forecasts from a few readings.", 3.4),
])

_scene("15", "Move the anchor", [
    ("Your turn. Expand the same function around x equals one instead of zero. How far will the series reach now?", 2.2),
    ("Think about distances in the plane.", 5.0),
    ("The towers are at i and minus i. From one, each is root two away, about one point four one. So the series around one works from about minus zero point four one to two point four one.", 3.2),
    ("And e to the x, sine and cosine? Their landscapes have no towers at all. Their radius of convergence is infinite, so their series work everywhere.", 2.8),
])

_scene("16", "Smooth is not enough", [
    ("One last warning. Smooth is not enough. Meet e to the minus one over x squared, with the value zero at x equals zero.", 2.2),
    ("Zoom in near zero. Flatter, and flatter, and flatter. At x equals one tenth, its value has forty-three zeros after the decimal point.", 3.8),
    ("Every derivative at zero is exactly zero. So its Taylor series is zero, term after term: a flat line.", 2.6),
    ("Yet the function is positive everywhere except at zero. All those readings at zero miss the rise away from zero.", 2.8),
    ("Functions that really equal their Taylor series near every point are called analytic. Sine, cosine and e to the x are analytic. This one is smooth, but not analytic.", 2.4),
])

# ---------------------------------------------------------------------------
# Chapter 6 — From vibrating atoms to artificial intelligence
# ---------------------------------------------------------------------------

_scene("17", "Why bridges have gaps", [
    ("Now, two real payoffs. First: why do solids expand when heated? A one hundred metre steel bridge, warmed by thirty degrees, grows by about three point six centimetres. That's why bridges have expansion joints.", 2.6),
    ("Zoom in to two neighbouring atoms. Their energy depends on their separation. At the resting distance the force is zero, so the energy curve is flat at the bottom.", 2.6),
    ("Taylor-expand around that bottom. The constant doesn't matter, the slope term is zero, so the first term that counts is the square term: a parabola. A perfect spring.", 2.8),
    ("Heat the spring. The atoms swing wider. But a parabola is symmetric, so they spend as long stretched as squeezed. Predict: does the average separation change?", 3.8),
    ("It doesn't. A perfect spring can't explain expansion.", 3.0),
])

_scene("18", "The lopsided bond", [
    ("A real bond is lopsided. Squeezing atoms together costs a lot of energy; pulling them apart is easier. The next Taylor term, the cubic, captures this tilt.", 2.6),
    ("Heat the lopsided well. The atoms swing further on the stretched side than on the squeezed side, so the average separation shifts outward.", 4.0),
    ("Hotter still, and it shifts further. Add that tiny shift over billions of bonds, and the whole bridge grows.", 3.6),
    ("A term we might throw away as a tiny correction changes the behaviour of a whole solid. This is a simple model; real materials have other effects too, and a few even shrink when heated.", 2.4),
])

_scene("19", "How AI takes a step", [
    ("Second payoff: how does an AI learn? Training means lowering a number called the loss, which measures how wrong the model is.", 2.0),
    ("The loss is a landscape over millions of settings. The optimizer can't see the whole landscape. Like our spaceship in the dark, it only knows where it is, and the derivatives there.", 3.2),
    ("First-order Taylor: near here, the landscape looks like its tangent. So take a step downhill, against the slope. That's gradient descent.", 2.6),
    ("Step, measure the slope again, and step again.", 5.0),
    ("The step size is called the learning rate. Too large, and you overshoot; too small, and learning crawls.", 2.6),
])

_scene("20", "Newton jumps into the bowl", [
    ("Second-order Taylor adds the bend. Now the local model is a parabola, a bowl. Instead of a small step, jump straight to the bottom of the bowl.", 2.6),
    ("That is Newton's method. For this exact upward-opening parabola, one jump lands exactly on the minimum.", 3.6),
    ("On a more complicated landscape the bowl is only a local guess. We repeat the fit, taking care with each step. Here it takes a few jumps; other landscapes can be harder.", 3.8),
    ("So why doesn't every AI do this? With a billion parameters, the bend becomes a table with a billion times a billion entries: ten to the eighteen. Far too many. Large networks mostly use clever first-order methods, such as Adam W.", 2.6),
    ("A different machine, the same idea as our spaceship: learn from the present, build a simple local model, take the next step.", 2.2),
])

# ---------------------------------------------------------------------------
# Chapter 7 — How much of reality can we predict?
# ---------------------------------------------------------------------------

_scene("21", "How far the present can take us", [
    ("Let's put it all together. One instant holds layers: value, slope, bend, and more.", 2.0),
    ("Each measured change gives a correction, scaled by the matching factorial.", 2.0),
    ("And the factorial is geometry: n moments can be ordered in n factorial ways.", 2.0),
    ("For sine, cosine and e to the x, these series can reach any fixed input. Complicated curves become arithmetic.", 2.0),
    ("Some series have limits, like the circle around our hidden towers. And a perfectly smooth curve can still escape its series.", 2.0),
    ("The lopsided motion of atoms helps explain expanding bridges. Small local models also guide learning machines.", 2.0),
    ("Back to our spaceship in the dark. We start with what we know. We measure how it changes, then how that change changes. Layer by layer, we build an approximation of the unknown.", 3.0),
    ("The Taylor series does not give us unlimited knowledge of the future. It shows us how far our knowledge of the present can take us.", 3.6),
])

_scene("22", "Stay curious", [
    ("Thank you for watching. If Taylor series finally clicked, subscribe for the next master class. Stay curious, and keep following the mathematics.", 2.0),
])
