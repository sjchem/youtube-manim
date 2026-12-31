"""Narration source: continuous spoken prose, cut into visual beats.

Each beat is ``(spoken text, visual hold weight)``. A beat's window is the
time its words take at ``PACE`` words per second plus ``weight × HOLD_SCALE``
seconds of visual hold: a prediction, a sliding point, a countdown.
Beat start times and scene lengths are *derived* from these windows, so
``config.SCENE_DURATIONS`` always matches the script. Scenes hold on a beat
with ``common.beat(scene, t, i)``.

Every number spoken here is checked against the model by
``python -m utils.conic_data``.

Spelling for the cloned voice: numbers are written out in words, symbols as
they are read aloud ("x squared", "e").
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
# Chapter 1 — Four curves hiding in one cone
# ---------------------------------------------------------------------------

_scene("01", "Four strangers", [
    ("A planet circles its star. A dish catches a signal from space. A comet swings past, and never comes back. And a raindrop makes a ring on a pond.", 5.0),
    ("Now take away the planet, the dish, the comet and the water. Keep only the curves. An ellipse. A parabola. A hyperbola. And a circle.", 3.4),
    ("They look like strangers. Two of them close up. One opens wide. And one even comes in two pieces.", 2.8),
    ("But all four are hiding inside one simple object. A cone.", 5.0),
    ("So how can four such different curves belong to one family? That is our question today.", 2.6),
    ("Welcome back to Data Alchemist. This is coordinate geometry, part two: one cone, four incredible curves.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 2 — Slicing a cone
# ---------------------------------------------------------------------------

_scene("02", "Spin a line, get a cone", [
    ("Take a straight line, and lean it against an upright axis. Now spin it.", 4.6),
    ("The line sweeps out a cone. And because a line runs both ways, we really get two cones, tip to tip. It is called a double cone.", 3.0),
    ("Now slide in a flat sheet of glass. Where the glass meets the cone, there is a curve.", 3.4),
    ("If the glass is level, every point of that curve is equally far from the axis. That is our circle, from part one.", 3.2),
    ("The cone will not change again. From here on, we change only one thing: the tilt of the glass.", 2.8),
])

_scene("03", "Four ways to slice", [
    ("Tilt the glass a little, and the circle stretches. This is an ellipse.", 4.2),
    ("Keep tilting. What will happen when the glass runs exactly parallel to the side of the cone? Take a guess.", 4.8),
    ("It never reaches the far side, so the curve never closes. That is a parabola.", 4.4),
    ("Tilt it even more, and the glass cuts the second cone too. Two separate pieces, but one curve: a hyperbola.", 4.4),
    ("Circle, ellipse, parabola, hyperbola. They are all sections of a cone, so we call them conic sections.", 3.6),
    ("There are special cuts too. If the glass passes exactly through the tip, you get a single point, one line, or two crossing lines.", 4.4),
])

_scene("04", "Try it with a torch", [
    ("You can try this tonight. A torch sends out a cone of light, and your wall is the sheet of glass.", 3.2),
    ("Point it straight at the wall, and you get a circle. Lean it back, and the light stretches into an ellipse.", 4.2),
    ("Lean it until the top edge of the beam runs parallel to the wall. Now the patch never closes. A parabola.", 4.2),
    ("Lean a little further, and the edge becomes one branch of a hyperbola. You may find the same curve on the wall beside a lampshade.", 4.0),
])

# ---------------------------------------------------------------------------
# Chapter 3 — The hidden rule
# ---------------------------------------------------------------------------

_scene("05", "A fire and a river", [
    ("Let's leave the cone for a moment, and go to a flat field. Here is a campfire. And here is a straight river.", 2.8),
    ("Stand anywhere you like. You have two distances: one to the fire, and one straight across to the river. Compare them.", 4.8),
    ("Now a rule. Stay exactly as far from the fire as you are from the river. Predict: what path will you walk?", 5.0),
    ("A parabola. The same curve that we cut from the cone.", 5.0),
    ("The fixed point is called the focus. The fixed line is the directrix. Divide the first distance by the second, and you get one number: the eccentricity, e.", 4.2),
    ("On this path, e is exactly one.", 2.4),
])

_scene("06", "One knob, every curve", [
    ("What if we choose a different number? Let's turn e into a knob.", 2.4),
    ("At zero point six, you must stay closer to the fire than to the river. So you can never wander far away, and the path closes up. An ellipse.", 4.2),
    ("Turn the knob up. The ellipse grows longer, and longer. And at exactly one, it opens.", 5.0),
    ("Past one, the path opens wider, and a second branch appears on the far side of the river. A hyperbola.", 4.6),
    ("And the circle? Keep the size fixed, and let e shrink towards zero. The fire slides to the centre, and the river runs away to infinity.", 5.0),
    ("So, zero for a circle. Below one, an ellipse. Exactly one, a parabola. Above one, a hyperbola. One number, four curves.", 4.0),
])

# ---------------------------------------------------------------------------
# Chapter 4 — Dandelin's ball
# ---------------------------------------------------------------------------

_scene("07", "A ball in the cone", [
    ("But why should a sliced cone know anything about a fire and a river? In eighteen twenty-two, Germinal Dandelin found a beautiful answer.", 2.6),
    ("Drop a ball into the cone, like a scoop of ice cream. It touches the cone all the way round, along a ring.", 4.0),
    ("Now bring in the glass, until it just touches the ball. At a single point. That point is the focus.", 4.4),
    ("Pick any point P on the curve. From P, draw two lines that just touch the ball. One runs across the glass, to the focus. One runs down the side of the cone, to the ring.", 4.2),
    ("Two touching lines, from the same point, to the same ball. They are always equal. Move P anywhere you like, and they stay equal.", 5.6),
])

_scene("08", "Why the number is fixed", [
    ("Now where is the river? Spread the ring out into a flat, level sheet. Where it meets the glass, we get a straight line. That is the directrix.", 4.2),
    ("Look from the side. From P, two slides run down to the same level. One follows the cone. One follows the glass.", 4.4),
    ("Same drop, different slopes. So wherever P sits, their lengths keep the same ratio.", 4.6),
    ("And that ratio is e. It depends only on two angles: alpha, between the axis and the glass, and beta, between the axis and the side.", 4.2),
    ("So tilt the glass, and watch e. Level, zero. Tilted, below one. Parallel to the side, exactly one. Steeper still, above one.", 7.0),
    ("The tilt of a cut, and a walk beside a river, are the same story.", 2.6),
])

# ---------------------------------------------------------------------------
# Chapter 5 — The parabola
# ---------------------------------------------------------------------------

_scene("09", "The equation of a parabola", [
    ("Let's give the parabola its equation. Put the focus at p, zero, and the directrix at x equals minus p.", 3.0),
    ("Every point on the curve is in balance. Its distance to the focus equals its distance to the directrix.", 4.6),
    ("The distance formula from part one gives x minus p, squared, plus y squared. The way to the directrix is just x plus p. So we square that too.", 3.6),
    ("Both sides hide an x squared, and a p squared. They cancel. What is left is y squared equals four p x.", 5.0),
    ("Try p equals two, so y squared equals eight x. When x is two, y is four. How far is that point from the focus? Four. And from the directrix? Also four.", 5.0),
])

_scene("10", "An old friend", [
    ("The tip of the curve is called the vertex. Slide the focus away from it, and the parabola opens wider. Bring it closer, and it narrows.", 4.8),
    ("Now turn the whole picture by ninety degrees. x and y trade places, and here is an old friend: y equals x squared, over four p.", 4.4),
    ("So every graph of y equals x squared has been quietly balancing a point and a line.", 3.0),
    ("Throw a ball, and if we ignore the air, gravity draws the same curve. Upside down, with its vertex moved to h, k.", 5.0),
])

_scene("11", "How a dish listens", [
    ("A satellite dish catches a faint signal from very far away. The waves arrive almost parallel. Predict: where will they go?", 4.4),
    ("Each ray bounces off the curve with equal angles, in and out. And every single one passes through the focus.", 5.0),
    ("There is something even better. They all arrive at the same moment.", 5.2),
    ("Why? Because on a parabola, the way to the focus is as long as the way to the directrix. So every path has the same total length.", 5.0),
    ("Spin the parabola around its axis, and you have a real dish. Satellite dishes, radio telescopes, even car headlights, with the light running backwards.", 5.0),
])

# ---------------------------------------------------------------------------
# Chapter 6 — The ellipse
# ---------------------------------------------------------------------------

_scene("12", "Two pins and a string", [
    ("Now take our circle, and stretch it. The centre splits into two special points. An ellipse has two foci.", 4.2),
    ("Remember the two pins and the loose string from part one? The pins are the foci. The two distances keep changing, but their sum never does.", 6.0),
    ("The long way across is the major axis, two a. It equals the string: ten. The short way across is the minor axis, two b.", 4.4),
    ("Now stop at the top. Each half of the string is five, and the pin is four from the centre. So b must be three. A three, four, five triangle. b squared plus c squared equals a squared.", 4.8),
])

_scene("13", "Why the string works", [
    ("Why should a sliced cone obey a rule about string? Drop in a second ball.", 3.2),
    ("One ball touches the glass from below, and one from above. Two balls, two touching points, two foci.", 4.4),
    ("From P, the way to the lower focus is as long as the way down to the lower ring. And the way to the upper focus is as long as the way up to the upper ring.", 5.2),
    ("Add them, and you get the distance from ring to ring, along the side of the cone. And that is the same all the way round.", 6.6),
    ("No algebra at all. Just two balls in a cone.", 2.8),
])

_scene("14", "The equation of an ellipse", [
    ("For the equation, start with a circle that we know. Its radius is five, so we can write it as two fractions that add up to one.", 3.4),
    ("Now squash every height, from five down to three. Only the number under y changes. And that is the equation of an ellipse.", 5.0),
    ("How stretched is it? Compare c, the distance to a focus, with a. Four over five is zero point eight. And this is the same e as before.", 4.2),
    ("Keep a fixed, and turn e down to zero. A perfect circle.", 3.6),
    ("Now turn it up, towards one. The ellipse flattens into a line segment. Not a parabola. For that, the size must grow too.", 5.0),
])

_scene("15", "The whispering room", [
    ("Some old buildings have a curved wall shaped like an ellipse. Stand at one focus, and whisper.", 3.6),
    ("The sound spreads out in every direction. Predict: where will it gather again?", 4.6),
    ("At the other focus. Every path is one string long, so every part of the whisper arrives together.", 6.0),
    ("A friend standing there can hear you across a noisy room. Doctors use the same idea with shock waves, to break kidney stones without cutting.", 4.0),
])

# ---------------------------------------------------------------------------
# Chapter 7 — The hyperbola
# ---------------------------------------------------------------------------

_scene("16", "Swap the sum for a difference", [
    ("Keep two fixed points. But now, instead of the sum, let's keep the difference the same.", 3.2),
    ("Here, one distance is always six more than the other. Both of them grow as you walk, but the difference stays six.", 6.0),
    ("You can walk forever, and the curve never closes. Swap the two points, and you get its mirror image. Two branches, one hyperbola.", 5.0),
    ("The two turning points are the vertices. They are three from the centre, and the foci are five. So e is five over three. Bigger than one, just as we expected.", 4.4),
])

_scene("17", "One sign changes everything", [
    ("Look at the equation of our ellipse once more. Two squares, that add up to one.", 3.0),
    ("If one grows, the other must shrink. So the point is trapped, and the curve has to close.", 5.0),
    ("Now change one sign. Plus becomes minus. What do you think will happen?", 4.8),
    ("Both parts can grow forever, as long as their difference stays one. The curve breaks open.", 5.6),
    ("One small sign. One curve always comes home. The other never does.", 3.0),
])

_scene("18", "The straight lines inside", [
    ("Go back to the hyperbola with a equals three, and b equals four. Build a box around the centre, and draw its diagonals.", 4.2),
    ("Now send a point out along the curve, and watch the gap between the curve and the line.", 5.6),
    ("It keeps shrinking, but it never becomes zero. These two lines are called the asymptotes.", 4.0),
    ("Now zoom out. And out. The curve has almost turned into two straight lines, crossing at a point.", 5.4),
    ("Look familiar? It is like our double cone, lying on its side.", 3.8),
])

_scene("19", "A tower of straight sticks", [
    ("Here is a trick. Take two rings, joined by straight, upright sticks. It looks like a plain cylinder.", 3.4),
    ("Now twist the rings. Every stick stays perfectly straight. But watch the outline.", 6.0),
    ("A waist appears, and the outline is a hyperbola. Many cooling towers have this shape, and it can be built from straight beams.", 4.8),
])

# ---------------------------------------------------------------------------
# Chapter 8 — One equation behind the family
# ---------------------------------------------------------------------------

_scene("20", "One equation for all of them", [
    ("We now have three equations, for three curves. Can one equation hold them all?", 3.0),
    ("Go back to the fire and the river. The distance to the fire is e times the distance to the river. That is the whole rule.", 4.0),
    ("Square it, and collect the x squared terms. In front of them, we find one minus e squared.", 4.4),
    ("Now everything depends on its sign. Below one, it is positive: an ellipse. At exactly one, it is zero, and x squared disappears: a parabola. Above one, it is negative: a hyperbola.", 8.0),
    ("So, how can four such different curves be one family? They all obey one rule. Only one number changes.", 5.0),
])

_scene("21", "Name it without drawing it", [
    ("In fact, every conic fits one long equation. And when the curve is turned, a new part appears: x times y.", 5.0),
    ("To name the curve, you need only three of its numbers: A, B and C. Work out B squared, minus four A C.", 4.0),
    ("Negative means an ellipse, or a circle. Zero means a parabola. Positive means a hyperbola.", 4.0),
    ("Your turn. x times y equals one. Which curve is it?", 5.6),
    ("A is zero, C is zero, and B is one. So the answer is one. It is positive, so this is a hyperbola, turned by forty-five degrees.", 4.6),
])

# ---------------------------------------------------------------------------
# Chapter 9 — Conics in nature
# ---------------------------------------------------------------------------

_scene("22", "Throw something at the sky", [
    ("Gravity knows these curves too. Isaac Newton imagined a cannon on top of a very high mountain. Fire it at just the right speed, and the ball falls around the planet in a circle.", 5.0),
    ("Fire it faster, and the orbit stretches into an ellipse, with the planet at one focus.", 5.4),
    ("Faster still, with just enough speed to escape: a parabola. And any faster, a hyperbola. It never comes back.", 6.0),
    ("For the Earth's own orbit, e is about zero point zero two. Almost a circle. For Halley's comet, about zero point nine seven. And in twenty seventeen, a visitor from another star came past, with an e of about one point two.", 5.0),
])

_scene("23", "Who clapped?", [
    ("Close your eyes. Someone claps. Two microphones hear it, but one of them hears it a moment earlier.", 5.0),
    ("That small delay tells us how much further the sound had to travel. A fixed difference. So the clap must be somewhere on a hyperbola.", 5.0),
    ("On which branch? The one that bends around the microphone that heard it first.", 3.2),
    ("Add a third microphone, and we get a second hyperbola. The two curves cross where the clap happened.", 5.0),
    ("Before satellites, ships crossed the ocean this way. They compared the arrival times of radio signals, and read their position from a map of hyperbolas.", 4.4),
])

# ---------------------------------------------------------------------------
# Chapter 10 — One family
# ---------------------------------------------------------------------------

_scene("24", "One family", [
    ("So let's bring the whole family home. One cone, and one sheet of glass, turning.", 8.0),
    ("Slice it, and you get four curves. Walk it, and you get one rule. Write it down, and you get one equation.", 5.0),
    ("Now look at our four strangers again. The ring on the pond: e is zero. The planet: below one. The dish: exactly one. And the comet: above one.", 5.0),
    ("Different shapes, one geometry. You don't have to memorise four separate facts. You can see where each one comes from.", 3.6),
    ("Thank you for watching. Stay curious.", 4.0),
])
