"""Narration source: continuous spoken prose, cut into visual beats.

Each beat is ``(spoken text, visual hold weight)``. A beat's window is the
time its words take at ``PACE`` words per second plus ``weight × HOLD_SCALE``
seconds of visual hold: a prediction, a sliding point, a countdown.
Beat start times and scene lengths are *derived* from these windows, so
``config.SCENE_DURATIONS`` always matches the script. Scenes hold on a beat
with ``common.beat(scene, t, i)``.

Every number spoken here is checked against the model by
``python -m utils.coord_data``.

Spelling for the cloned voice: numbers are written out in words, symbols as
they are read aloud ("x squared", "y equals m x plus c").
"""

from __future__ import annotations

import re

PACE = 2.65      # words per second used to size each beat's window
TRANSITION = 0.55   # closing fade of every scene, seconds
HOLD_SCALE = 0.75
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
# Chapter 1 — Every equation hides a shape
# ---------------------------------------------------------------------------

_scene("01", "Every equation hides a shape", [
    ("Here is an equation. y equals x. Don't solve it. This time, let's look at it.", 2.2),
    ("Think of it as a question, asked to every point on this page. Is your height the same as your distance across?", 2.4),
    ("Most points say no, and go dark. The ones that say yes line up, perfectly straight.", 4.2),
    ("Now change the question. x squared plus y squared equals nine. The points run to new places, and this time, they make a circle.", 4.2),
    ("Change one number, and the circle grows. Change another, and it moves.", 4.0),
    ("So how does an equation know which shape to draw? That is our question today.", 2.4),
    ("Welcome to Data Alchemist. This is coordinate geometry, part one: how equations become shapes.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 2 — Giving space an address
# ---------------------------------------------------------------------------

_scene("02", "An address for every point", [
    ("There is an old story, probably just a legend, that the French thinker René Descartes lay in bed one morning, watching a fly on the ceiling.", 2.4),
    ("How could he tell someone exactly where that fly was? Over there is not good enough.", 2.2),
    ("So choose a starting point, the origin. Draw one number line across, the x axis, and one straight up, the y axis.", 2.8),
    ("Now the fly has an address. Three steps across, then two steps up. Three, two.", 3.4),
    ("Go left, or go down, and the numbers turn negative. Here is minus four, one. And here is minus two, minus two.", 3.2),
    ("In sixteen thirty-seven, Descartes published a book joining algebra to geometry, and Pierre de Fermat had the same idea. Two subjects began to speak one language.", 2.4),
])

_scene("03", "A rule picks the points", [
    ("One address gives one point. But what if we give a rule instead?", 1.8),
    ("Our first rule: x must equal three. y can be anything it likes. Predict: what shape will light up?", 4.6),
    ("A vertical line. Every point on it is exactly three steps across.", 2.8),
    ("New rule: y equals two. Now the height is fixed, and across is free. A horizontal line.", 3.2),
    ("Notice, nobody told the points to make a line. We only set a condition, and the shape appeared by itself.", 2.4),
    ("All the points that obey a rule are called a locus. And the rule, written in symbols, is an equation. Keep that idea. It unlocks everything that follows.", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 3 — Measuring space
# ---------------------------------------------------------------------------

_scene("04", "How far apart?", [
    ("Here is a small city. A taxi must go from A, at one, one, to B, at five, four.", 2.2),
    ("It has to follow the streets. Four blocks across, and three blocks up. Seven blocks in all.", 3.2),
    ("But a drone can fly straight. Predict: how long is its path?", 4.4),
    ("The two streets and the flight path make a right-angled triangle. So build a square on each side.", 2.8),
    ("Sixteen small tiles, and nine small tiles. Together, they fill the big square exactly. Twenty-five. So its side is five.", 5.0),
    ("That is Pythagoras. And in symbols, it is the distance formula: the difference in x, squared, plus the difference in y, squared, all under a square root.", 3.6),
])

_scene("05", "Slide it, then halve it", [
    ("Slide both points together, anywhere you like. The addresses change, but the distance stays five. Only the differences matter.", 3.4),
    ("Even walk it backwards, from B to A. The differences turn negative, but their squares do not. Still five.", 3.0),
    ("Now two friends live at A and B. Where should they meet, to be fair to both?", 3.6),
    ("Halfway across, and halfway up. That is three, two and a half.", 3.2),
    ("It is simply the average of the two addresses. We call it the midpoint.", 3.2),
])

# ---------------------------------------------------------------------------
# Chapter 4 — Slope
# ---------------------------------------------------------------------------

_scene("06", "One number for steepness", [
    ("A flat road. A gentle hill. A steep mountain trail. How could one number say how steep each one is?", 2.6),
    ("Compare how much you climb with how far you move across. Rise, divided by run. That is the slope, and we write it m.", 2.8),
    ("This line passes through two, two, and six, four. The run is four. The rise is two. So the slope is one half.", 3.4),
    ("But what if we pick two different points on the same line? Predict: does the slope change?", 3.8),
    ("Small triangle, large triangle, the ratio is always one half. They are similar triangles: the same shape, only zoomed.", 4.0),
    ("Road signs use the same number. Ten percent means you climb ten metres for every hundred metres across.", 2.8),
])

_scene("07", "The turning line", [
    ("Let's turn a line, and watch its slope. Flat: there is no rise, so the slope is zero.", 2.4),
    ("At forty-five degrees, rise equals run, and the slope is one. At sixty degrees, it is the square root of three, about one point seven.", 4.0),
    ("Now predict. What is the slope when the line is exactly vertical?", 4.0),
    ("The number races away. And at vertical, there is no run at all, so we would be dividing by zero. The slope is not a huge number. It is undefined.", 3.6),
    ("Turn a little further, and the line falls from left to right. Its slope is negative.", 3.0),
    ("So the angle decides the slope. Rise over run is what trigonometry calls the tangent. m equals tan theta. Slope is direction, written as a number.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 5 — Building the equation of a line
# ---------------------------------------------------------------------------

_scene("08", "Building y = mx + c", [
    ("Direction alone is not enough. These roads all point the same way, but they are in different places.", 2.4),
    ("Start with a line through the origin. At every point on it, apart from the origin itself, y divided by x is the slope. So y equals m x.", 3.4),
    ("Now lift the whole line by c. Every height grows by the same amount. y equals m x, plus c.", 3.4),
    ("Two knobs. Turn m, and the line swings around the place where it crosses the y axis.", 3.8),
    ("Turn c, and it slides up and down, without tilting at all.", 3.4),
    ("You meet this line in a taxi. The starting fee is c. The price per kilometre is m. Fifty rupees to start, and twenty for each kilometre. Five kilometres costs one hundred and fifty.", 3.8),
])

_scene("09", "One line, three names", [
    ("Suppose you know one point on a line, two, two, and its slope, one half. Is that enough to draw it?", 2.8),
    ("Yes. From that point, every other point must give the same rise over run. That is the point-slope form.", 3.8),
    ("The same line can be written y equals one half x, plus one. Or, with everything on one side, x minus two y, plus two, equals zero. That is the general form.", 3.4),
    ("Three equations, and the line has not moved. They are three names for one thing.", 2.2),
    ("So why keep the general form? Turn the line until it is vertical. Now it has no slope, and y equals m x plus c breaks. But the general form still works. x minus three equals zero.", 3.8),
])

# ---------------------------------------------------------------------------
# Chapter 6 — When lines meet
# ---------------------------------------------------------------------------

_scene("10", "When lines meet", [
    ("Stand on a railway track, and the rails seem to meet, far away. Do they?", 3.2),
    ("Fly up, and look down. The gap never changes. Same slope, different places. These are parallel lines.", 3.8),
    ("Now take two lines with different slopes. One half x, plus one. And minus two x, plus six. They must cross, exactly once.", 3.2),
    ("The crossing point lies on both lines, so it must pass both tests. Try two, two. Half of two, plus one, is two. Yes. Minus four, plus six, is two. Yes again.", 3.6),
    ("So when you solve two equations together, you are really asking where two lines meet.", 2.2),
    ("Remember our taxi? A second one charges one hundred to start, but only ten for each kilometre. Which one is cheaper? Look for the crossing. Below five kilometres, take the first. Beyond five, take the second.", 4.2),
])

_scene("11", "The right-angle secret", [
    ("Those two lines seem to cross at a perfect right angle. Can their slopes prove it?", 2.4),
    ("Take one step along the first line: two across, one up. Now turn that step by ninety degrees, and watch its two sides.", 4.0),
    ("They trade places. The two, that went across, now goes up. The one, that went up, now goes backwards.", 3.2),
    ("The slope was one half. Now it is minus two. Flipped over, with its sign changed. Multiply the two slopes, and you get minus one.", 3.4),
    ("Turn the pair as far as you like. Both slopes change, but their product stays at minus one.", 4.6),
    ("There is one exception. A flat line and a vertical line are perpendicular too, but the vertical one has no slope to multiply.", 2.6),
])

# ---------------------------------------------------------------------------
# Chapter 7 — The shortest path
# ---------------------------------------------------------------------------

_scene("12", "The shortest path", [
    ("You are standing beside a straight road. You want the shortest way to reach it. Which way do you walk?", 3.6),
    ("Slide the target along the road, and watch the distance. It shrinks, and shrinks, and then it grows again.", 4.4),
    ("The shortest path meets the road at a right angle. Every other path is the long side of a right triangle.", 3.0),
    ("And the equation already knows this direction. In three x, plus four y, minus twelve, equals zero, read three and four as a step. Three across, four up. It points straight away from the road.", 3.8),
    ("So put our point, four, three, into the left side. We get twelve. Divide by the length of that step, which is five. The distance is two point four.", 3.8),
    ("This works for any point and any line. The two bars keep the distance positive, whichever side you stand on.", 4.0),
])

# ---------------------------------------------------------------------------
# Chapter 8 — The circle
# ---------------------------------------------------------------------------

_scene("13", "One simple rule: a circle", [
    ("Every line we have met keeps one thing fixed: its direction. What if we fix something else? A distance.", 2.4),
    ("Push in a pin. Tie on a string. Pull it tight, and walk the pencil around.", 4.6),
    ("A circle. Every point on it is the same distance from the pin. That distance is the radius, r.", 2.8),
    ("Stop anywhere. The string is the long side of a right triangle: x across, and y up. So x squared, plus y squared, equals r squared. It is just the distance formula again.", 4.0),
    ("Now watch the two squares as the pencil moves. One grows while the other shrinks, but together, they always make nine.", 5.0),
    ("So, how does an equation know which shape to draw? It keeps something fixed. Fix the direction, and you get a line. Fix the distance, and you get a circle.", 4.0),
])

_scene("14", "Inside, on, outside", [
    ("Test a few points on this circle of radius three. Three, zero gives nine. Yes, it is on the circle.", 2.8),
    ("Two, two gives four plus four, which is eight. Predict: where is that point?", 4.2),
    ("Eight is less than nine, so it is just inside. And three, two gives thirteen. That is outside.", 3.2),
    ("So one equation sorts the whole page. This is how a game checks who is standing in a healing circle. It compares x squared plus y squared with r squared.", 4.2),
    ("And spin the circle. Nothing changes. A line that turns gets a new slope, but a circle has no favourite direction.", 3.2),
])

# ---------------------------------------------------------------------------
# Chapter 9 — Moving and decoding circles
# ---------------------------------------------------------------------------

_scene("15", "Moving the circle", [
    ("Now move the centre to a new place, h, k. The rule is the same: every point is r away from the centre.", 2.8),
    ("But we measure from the centre now. So across becomes x minus h, and up becomes y minus k.", 3.4),
    ("Three knobs. h slides the circle sideways. k slides it up and down. And r changes its size.", 5.6),
    ("Your turn. x minus two, squared, plus y plus one, squared, equals nine. Where is the centre, and what is the radius?", 5.0),
    ("The centre is two, minus one. Watch the signs: y plus one means y minus minus one. And the radius is three, not nine.", 3.4),
])

_scene("16", "A circle in disguise", [
    ("Some equations hide their shape. This one is a circle too, but it is wearing a disguise.", 2.6),
    ("Let's use tiles. y squared is a square. Two y is two thin strips, each one unit wide.", 3.0),
    ("Put the strips on two sides. It is almost a bigger square. One small corner is missing.", 3.4),
    ("Add that one tile, and it is complete: y plus one, squared. For the x part, the missing corner is four tiles.", 3.6),
    ("Whatever we add on the left, we add on the right. Four, plus four, plus one, is nine. And there is our circle: centre two, minus one, and radius three.", 4.0),
    ("This trick is called completing the square. It turns a messy equation back into a picture.", 2.2),
])

_scene("17", "When a circle vanishes", [
    ("Here is a way to see many circles at once. Above every point, build a height of x squared plus y squared. We get a bowl.", 3.8),
    ("Fill it with water up to height nine. The shoreline is a circle of radius three.", 3.6),
    ("Let the water drop. At height four, the radius is two. At height one, it is one.", 3.6),
    ("At zero, only a single point is left. And below zero? Nothing. Two squares can never add up to a negative number.", 4.0),
    ("So before you draw anything, the equation tells you what is there: a circle, a single point, or nothing at all.", 2.4),
])

# ---------------------------------------------------------------------------
# Chapter 10 — When a line meets a circle
# ---------------------------------------------------------------------------

_scene("18", "When a line meets a circle", [
    ("Watch the sun go down over the sea. It touches the horizon at one point. Then it crosses at two. Then one again, and it is gone.", 5.0),
    ("A sunset is a circle meeting a line. Let's hold the circle still, and move the line instead.", 2.2),
    ("At height two, x squared plus four equals nine. So x squared is five, and there are two answers: plus and minus root five. Two crossing points.", 4.0),
    ("Raise the line. The two points slide together, and at height three, they merge. x squared is zero. The line just touches the circle. We call it a tangent.", 4.6),
    ("Go up to height four, and x squared would have to be minus seven. No real number can do that. The line has missed.", 3.4),
    ("Two answers, one answer, no answer. The algebra counts the meeting points for you.", 2.2),
])

_scene("19", "Tangents", [
    ("There is a faster test, and you already have it: d, the shortest distance from the centre to the line.", 2.8),
    ("If d is less than r, there are two crossings. If they are equal, one touch. If d is greater, no meeting at all.", 4.0),
    ("Your turn. Does our circle of radius three meet the road from before, three x plus four y minus twelve equals zero?", 4.6),
    ("Its distance from the centre is twelve over five, two point four. That is less than three. So it crosses twice.", 3.4),
    ("Now roll a tangent around the circle. At every point of contact, the radius meets it at a right angle.", 4.8),
    ("Let go of a stone on a string, and this is the way it flies: along the tangent. That idea is also the beginning of calculus.", 3.2),
])

# ---------------------------------------------------------------------------
# Chapter 11 — Robots, earthquakes and a cone
# ---------------------------------------------------------------------------

_scene("20", "Will the robot hit the pillar?", [
    ("Here is a delivery robot in a warehouse. It wants to drive in a straight line, past a round pillar. Will it hit?", 3.0),
    ("The robot doesn't need to try. Its path is a line. The danger zone is a circle. So it only compares d with r.", 3.4),
    ("Here d is one, and r is two. Too close. So it slides its path sideways, until d is bigger than r. Now the way is clear.", 4.4),
    ("Same slope, new intercept. One small change in an equation, and nobody gets hurt.", 2.4),
])

_scene("21", "Three circles find an earthquake", [
    ("The ground shakes. One station can work out how far away the earthquake was, but not in which direction.", 2.8),
    ("So it could be anywhere on a circle. A second station draws a second circle, and now only two places are left.", 4.2),
    ("A third circle, and all three meet at a single point. That is the epicentre.", 3.8),
    ("Your phone finds you in a similar way, with satellites, and with spheres instead of circles.", 2.6),
])

_scene("22", "One cone, four curves", [
    ("One last question. A circle uses one pin. What if we use two pins, and one loose string?", 2.6),
    ("The two distances change, but their total stays fixed. The pencil draws an ellipse.", 4.4),
    ("And here is the real surprise. The circle and the ellipse are both hiding inside one object: a cone.", 3.4),
    ("Slice it level, and you get a circle. Tilt the slice, an ellipse. Tilt it until it runs along the side, a parabola. Tilt it further, and you cut both halves: a hyperbola.", 9.5),
    ("One cone. Four curves. One family. That is part two.", 2.6),
])

_scene("23", "An equation is a rule", [
    ("So let's put it all together. A line keeps its direction. A circle keeps its distance. Where they meet, both rules are true at once.", 4.2),
    ("And now we can return to where we began: a page full of points, and one question.", 3.0),
    ("The equation never draws anything. It is a rule, and the shape is every point that obeys it.", 4.0),
    ("Thank you for watching. Stay curious, and see you in part two.", 3.6),
])
