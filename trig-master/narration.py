"""Narration source: continuous spoken prose, cut into visual beats.

Each beat is ``(spoken text, visual hold weight)``. A beat's window is the
time its words take at ``PACE`` words per second plus ``weight × HOLD_SCALE``
seconds of visual hold: a derivation step, a live trace, a countdown. Beat
start times and scene lengths are *derived* from these windows, so
``config.SCENE_DURATIONS`` always matches the script.

New scenes hold on a beat with ``common.beat(scene, t, i)``; the published
course's scenes mark the same beats with ``legacy.mark(scene, i)``.

Every number spoken here is checked against the model by
``python -m utils.trig_data``.

Spelling for the cloned voice: numbers are written out in words, symbols as
they are read aloud ("sine theta", "pi over six", "root three over two").
"""

from __future__ import annotations

import re

PACE = 2.65           # words per second used to size each beat's window
TRANSITION = 0.55     # closing fade of every scene, seconds
HOLD_SCALE = 0.7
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
# Part A — From a turn to a triangle
# ---------------------------------------------------------------------------

_scene("01", "One turn writes a wave", [
    ("What if one simple motion could draw a wave?", 3.0),
    ("This point turns at a steady speed. But watch only its height: up, through the middle, down, and back.", 2.6),
    ("Record that height through time. One complete turn draws one complete sine wave.", 3.0),
    ("Freeze the motion. A right triangle appears, connecting the angle, the radius, and the height.", 2.0),
    ("That connection is trigonometry. It links the shape of a triangle to the rhythm of a wave.", 1.6),
    ("Now watch a pendulum. For small swings, its angle follows almost the same smooth rhythm: a sine wave.", 3.0),
    ("Your heartbeat repeats too. Its electrical signal isn't a sine wave, but sine waves help us understand more complex rhythms.", 3.0),
    ("Welcome to Data Alchemist. In this master class, we'll build the ideas from pictures, then use them to solve problems.", 1.6),
    ("From angles and identities to sound and Euler's formula, everything begins with the same turning point.", 1.6),
    ("Let's begin with the turn itself.", 1.2),
])

_scene("02", "Angles, degrees and radians", [
    ("That amount of turning is exactly what an angle measures. We usually meet an angle as the corner between two lines, but a corner is only a frozen moment of movement.", 1.0),
    ("Fix one ray, and turn the other. A quarter turn is ninety degrees. A half turn, one hundred and eighty. Three quarters, two hundred and seventy. And one full turn, three hundred and sixty degrees.", 5.0),
    ("Six slices of sixty degrees fill the circle exactly. But degrees are a human way of slicing. Mathematicians prefer a unit that comes from the circle itself.", 1.6),
    ("Take the radius, and bend that same length along the rim. The angle it covers is one radian: about fifty-seven point three degrees.", 2.6),
    ("How many radius lengths fit around the whole circle? The circumference is two pi r, so exactly two pi of them. A full turn is two pi radians: three hundred and sixty degrees equals two pi radians.", 2.0),
    ("Degrees count slices. Radians measure the arc in radius lengths. Because radians come from the circle itself, they keep the formulas of trigonometry, and later of calculus, beautifully simple. Let's put them to work.", 1.6),
])

_scene("03", "Radian measure at work", [
    ("Here is the one conversion you need. Half a turn is one hundred and eighty degrees, and it is also pi radians.", 1.6),
    ("So one degree is pi over one hundred and eighty radians, and one radian is one hundred and eighty over pi degrees: about fifty-seven point three.", 2.0),
    ("First example. Convert forty degrees twenty minutes into radians. Sixty minutes make a degree, so twenty minutes is one third of a degree. The angle is forty and one third degrees: one hundred and twenty-one thirds.", 2.4),
    ("Multiply by pi over one hundred and eighty. The answer is one hundred and twenty-one pi over five hundred and forty radians, about zero point seven zero four radians.", 2.6),
    ("Now the other way. Six radians is six times one hundred and eighty over pi, about three hundred and forty-three point eight degrees. Almost a full turn, and that makes sense: a full turn is two pi, about six point two eight radians.", 2.4),
    ("Radians also give the simplest formula for arc length. An angle of theta radians covers theta radius lengths of arc. So l equals r theta.", 2.2),
    ("Second example. The minute hand of a clock is one point five centimetres long. How far does its tip travel in forty minutes?", 3.0),
    ("In sixty minutes the hand makes a full turn, so in forty minutes it turns two thirds of three hundred and sixty: two hundred and forty degrees, which is four pi over three radians.", 2.4),
    ("Then l equals r theta: one point five times four pi over three. That is two pi centimetres, about six point two eight centimetres.", 2.6),
    ("Now the trap. Put the angle in degrees, and you'd get one point five times two hundred and forty: three hundred and sixty centimetres. A tiny minute hand sweeping three and a half metres? Impossible. l equals r theta works only in radians.", 2.6),
    ("Keep both facts together: pi radians is one hundred and eighty degrees, and l equals r theta, with theta in radians.", 2.0),
])

_scene("04", "Coordinates and Pythagoras", [
    ("To turn angles into numbers, we need a map. Two perpendicular number lines, the x axis and the y axis, give every point of the plane an address.", 1.0),
    ("The point three, two means three units right, then two units up. Horizontal first, vertical second.", 1.0),
    ("Change the signs, and the point moves into a new quadrant. In quadrant two, x is negative and y is positive. In quadrant three, both are negative. In quadrant four, x is positive and y is negative. And back in quadrant one, both are positive.", 4.4),
    ("Keep these signs in mind. Very soon, they will tell us the signs of cosine and sine in every quadrant, with nothing extra to memorise.", 1.4),
    ("Now take a right triangle with legs three and four. How long is the third side, the hypotenuse?", 1.6),
    ("Build a square on each side. The square on three has area nine. The square on four has area sixteen. Together, twenty-five: exactly the square on the hypotenuse, whose side is five.", 3.0),
    ("That's the Pythagorean theorem: a squared plus b squared equals c squared, where c is the side opposite the right angle. Soon this same theorem becomes the most important identity in trigonometry. And notice: enlarge the triangle, and its lengths change, but its shape does not. That unchanging shape is where trigonometry begins.", 2.4),
])

_scene("05", "Sine, cosine and tangent", [
    ("Drop a vertical line from the tip of a turning ray, and a right triangle appears. The ray itself is the hypotenuse.", 1.0),
    ("Measured from our angle theta, the horizontal side is the adjacent side, and the vertical side is the opposite side. Our friendly triangle has opposite three, adjacent four, and hypotenuse five.", 1.6),
    ("Now compare the sides instead of just measuring them. Opposite over hypotenuse: three fifths. Adjacent over hypotenuse: four fifths. Opposite over adjacent: three quarters.", 2.0),
    ("Enlarge the triangle by one point three five. Every side grows: five point four, four point zero five, and six point seven five. But divide any two of them, and the scale factor cancels. Every ratio stays exactly the same.", 3.0),
    ("The lengths changed. The ratios did not. Every right triangle with the same angle has the same shape, and therefore the same three ratios.", 2.0),
    ("So the ratios deserve names. Sine theta is opposite over hypotenuse. Cosine theta is adjacent over hypotenuse. Tangent theta is opposite over adjacent.", 3.0),
    ("Divide the first by the second, and the hypotenuse cancels: tangent theta is sine theta over cosine theta.", 1.8),
    ("Now keep the hypotenuse fixed, and change only the angle. As theta grows, the opposite side grows and the adjacent side shrinks. Sine rises, cosine falls, and tangent, their ratio, climbs fastest of all.", 4.6),
    ("A trigonometric ratio belongs to the angle, not to the size of the triangle. That is why your calculator never asks how big your triangle is.", 2.2),
])

_scene("06", "All six trigonometric functions", [
    ("Label the sides once more: opposite, adjacent, and hypotenuse, always measured from the angle we chose.", 1.4),
    ("The memory phrase SOH CAH TOA packs the three ratios into three syllables. SOH: sine is opposite over hypotenuse. CAH: cosine is adjacent over hypotenuse. TOA: tangent is opposite over adjacent. Careful, though: choose the other acute angle, and opposite and adjacent swap roles. Only the hypotenuse never changes; it always faces the right angle.", 2.8),
    ("In short: sine is O over H, cosine is A over H, and tangent is O over A. And each of these three fractions has a mirror image.", 1.4),
    ("Turn each fraction upside down. Flip sine, and you get cosecant: hypotenuse over opposite. Flip cosine, and you get secant: hypotenuse over adjacent. Flip tangent, and you get cotangent: adjacent over opposite.", 2.6),
    ("So the six functions come in reciprocal pairs. And here's a classic trap: secant is one over cosine, while cosecant is one over sine. The co's do not line up.", 2.0),
    ("All four new functions are built from sine and cosine alone. Tangent is sine over cosine. Cosecant is one over sine. Secant is one over cosine. Cotangent is cosine over sine.", 2.4),
    ("That also tells us when a function is undefined. Wherever cosine is zero, tangent and secant divide by zero. Wherever sine is zero, cotangent and cosecant do. Learn sine and cosine deeply, and the other four follow. For exact values, we need just two simple triangles.", 2.4),
])

_scene("07", "Exact values from two triangles", [
    ("Start with a square of side one, and cut it along its diagonal.", 1.2),
    ("The diagonal splits each right angle into two forty-five degree angles. Two identical right triangles, each with legs one and one.", 0.8),
    ("By Pythagoras, the diagonal squared is one plus one, so the diagonal is root two.", 1.4),
    ("So sine forty-five is one over root two, which is root two over two. Cosine forty-five is the same, because the legs are equal. And tangent forty-five is one.", 1.8),
    ("Now an equilateral triangle with every side two. Every angle is sixty degrees.", 1.4),
    ("Drop an altitude from the top. It cuts the base into two halves of length one, and splits the top angle into two angles of thirty degrees. We now have a thirty, sixty, ninety triangle.", 1.0),
    ("Pythagoras gives the height: h squared plus one squared equals two squared, so h is root three.", 1.4),
    ("So the sides opposite thirty, sixty, and ninety degrees are in the ratio one, root three, two.", 1.0),
    ("Read off the ratios. Sine thirty is one half, and cosine thirty is root three over two. For sixty degrees, they swap. Tangent thirty is one over root three, and tangent sixty is root three.", 1.8),
    ("Add the two ends. At zero degrees, sine is zero and cosine is one. At ninety degrees, sine is one, cosine is zero, and tangent is undefined, because it would divide by zero. Now look down the sine column.", 3.2),
    ("Sine runs root zero, root one, root two, root three, root four, all over two. Cosine runs the same list backward. A neat memory aid, but the real reason is the square and the equilateral triangle.", 1.6),
    ("Place these angles around the first quarter of a circle. Each ray ends at an exact point, built from those two triangles. With symmetry, this small set will fill the entire circle.", 3.0),
])

_scene("08", "The unit circle", [
    ("Scale our three, four, five triangle until the hypotenuse is exactly one. The sides become four fifths, three fifths, and one.", 1.2),
    ("With a hypotenuse of one, dividing by it changes nothing. So the opposite side is sine theta itself, and the adjacent side is cosine theta itself.", 1.4),
    ("Now let the hypotenuse rotate about its fixed end. Its tip traces a circle of radius one: the unit circle.", 1.4),
    ("The tip's horizontal coordinate is cosine theta, and its vertical coordinate is sine theta. Every point on the unit circle is cosine theta, sine theta. This definition works for every angle, not just acute ones.", 1.6),
    ("Follow the coordinates as the point travels. In quadrant two, cosine turns negative, while sine stays positive.", 3.0),
    ("In quadrant three, both are negative.", 3.6),
    ("In quadrant four, cosine is positive again, and sine is negative.", 3.2),
    ("And back to the start. The sizes from the first quadrant return every time; only the signs change. The triangle never vanished. Its sides became signed coordinates.", 3.0),
    ("Every point on this circle satisfies x squared plus y squared equals one. Substitute, and Pythagoras becomes cosine squared theta plus sine squared theta equals one.", 1.8),
    ("Check it with our triangle: sixteen twenty-fifths plus nine twenty-fifths makes one. The most important identity in trigonometry is just Pythagoras on a circle of radius one.", 2.6),
])

_scene("09", "Signs in every quadrant and allied angles", [
    ("The circle gives every angle a sign pattern. In quadrant one, all three functions are positive. In quadrant two, only sine. In quadrant three, only tangent. In quadrant four, only cosine.", 2.4),
    ("A popular way to remember it: All Students Take Calculus. But you never need the phrase. Just ask: is the point right or left, up or down?", 1.6),
    ("Now the real power. Put a point at thirty degrees, at root three over two, one half.", 1.6),
    ("Reflect it in the y axis. It lands at one hundred and fifty degrees: the same height, but the horizontal coordinate flips. So sine of one eighty minus theta equals sine theta, while cosine changes sign.", 2.4),
    ("Reflect it through the centre. It lands at two hundred and ten degrees, and both coordinates flip. So sine and cosine of one eighty plus theta are minus sine and minus cosine.", 2.4),
    ("Reflect it in the x axis, and we reach minus thirty degrees. Cosine stays, sine flips. Cosine is an even function; sine is odd.", 2.4),
    ("And reflect it in the line y equals x: the two coordinates swap. Sine of ninety minus theta is cosine theta. That is where the co in cosine comes from: the sine of the complementary angle.", 2.4),
    ("Your turn. What is cosine of two hundred and ten degrees? Pause, and use the picture.", 1.0),
    ("Think first.", 4.6),
    ("Two hundred and ten is one eighty plus thirty, in quadrant three, where cosine is negative. So cosine two hundred and ten is minus root three over two.", 2.4),
    ("One more. Sine of seven hundred and sixty-five degrees. Remove full turns first: seven hundred and sixty-five is two full turns plus forty-five. So the answer is sine forty-five: root two over two.", 2.6),
    ("So every angle reduces in three steps: strip the full turns, find the reference angle, and attach the sign from the quadrant.", 2.4),
])

# ---------------------------------------------------------------------------
# Part B — From the circle to waves
# ---------------------------------------------------------------------------

_scene("10", "Graphs of sine and cosine", [
    ("Now let the point keep moving, and record its height on a graph. Horizontal position is the angle; vertical position is sine theta. A guide line carries the height straight across.", 1.4),
    ("Before each stop, predict the height. At ninety degrees, pi over two radians, the point is at the top. Sine is one.", 1.6),
    ("At one hundred and eighty degrees, pi radians, it is back on the middle line. Sine is zero.", 2.4),
    ("At two hundred and seventy degrees, three pi over two, it is at the very bottom. Sine is minus one.", 2.0),
    ("And at three hundred and sixty degrees, two pi, it is home again. Sine is zero.", 2.4),
    ("Join every height, and the stops become one smooth curve: y equals sine theta. Watch its speed. The height changes fastest as the point crosses the middle, and slowest near the top and the bottom, where the point moves almost sideways.", 6.0),
    ("Cosine comes from the same point, but records the horizontal coordinate. It starts at one, where sine starts at zero. The same shape, shifted: cosine runs a quarter turn ahead. Cosine theta equals sine of theta plus pi over two.", 4.0),
    ("Keep turning past one revolution, and the pattern repeats, forever, in both directions. Sine and cosine are periodic, with period two pi. And that answers our first question: a sine wave is the height of a turning point, recorded against angle, or against time when the circle turns steadily.", 6.0),
])

_scene("11", "Graphs of tan, cot, sec and cosec", [
    ("Sine and cosine stay between minus one and one. Tangent does not. To see why, draw the vertical line touching the unit circle at the point one, zero: the tangent line.", 1.6),
    ("Extend the radius until it hits that line. By similar triangles, the height of the hit point is sine over cosine: tangent theta. That is where the name tangent comes from.", 2.4),
    ("As theta approaches ninety degrees, the ray turns almost parallel to the line, and the hit point races off to infinity. At exactly ninety degrees there is no hit point at all. Tangent ninety is undefined.", 3.0),
    ("Plot it. Tangent climbs from minus infinity to plus infinity between minus pi over two and pi over two, with vertical asymptotes wherever cosine is zero.", 2.6),
    ("And here is a trap. The period of tangent is not two pi. A ray at theta plus pi lies on the same line, so tangent repeats every pi.", 2.4),
    ("The reciprocals follow their parents. Cosecant is one over sine. Where sine peaks at one, cosecant touches one. Where sine shrinks to zero, cosecant shoots to infinity.", 2.4),
    ("Secant does the same with cosine. So secant and cosecant can never lie between minus one and one. An equation like secant x equals one half has no solution at all.", 2.6),
    ("Here is the whole family: domain and range, the table every exam expects you to know.", 2.6),
    ("Sine and cosine: every real number goes in, and values from minus one to one come out. Tangent and secant skip the odd multiples of pi over two. Cotangent and cosecant skip the multiples of pi. And notice the pattern: each reciprocal is undefined exactly where its parent is zero.", 3.4),
])

_scene("12", "Amplitude, period, phase and shift", [
    ("Real waves aren't always this tidy. So let's add four controls: y equals A sine of B theta plus C, plus D.", 1.0),
    ("A is the amplitude, the distance from the middle line to a peak. On the circle, A is the radius: a bigger wheel draws a taller wave, a smaller wheel a flatter one. The values now run from minus A to A.", 3.0),
    ("B controls how fast the angle advances. Make it bigger, and more cycles squeeze into the same width, as if the wheel spins faster. Make it smaller, and the wave stretches out. The period is two pi over the absolute value of B. So sine of two x has period pi.", 3.2),
    ("C is the phase: where the cycle begins. It's like putting the cabin at a different starting angle, so the whole wave slides sideways. Careful: for sine of B theta plus C, the actual slide is C over B, not C.", 3.2),
    ("D lifts or lowers the middle line, like raising the axle of the wheel. The rotation is unchanged; every height simply moves with it.", 3.0),
    ("Radius, spin rate, starting angle, axle height: amplitude, frequency, phase, and vertical shift. One line of algebra is really a complete set of motion instructions. We've learned to go from an angle to a value. Now, can we run it backward?", 3.2),
])

# ---------------------------------------------------------------------------
# Part C — Running trigonometry backward
# ---------------------------------------------------------------------------

_scene("13", "Inverse trigonometric functions", [
    ("Forward trigonometry takes an angle, and gives a ratio. Sine of thirty degrees is one half.", 1.2),
    ("Inverse trigonometry runs it backward. It starts from the ratio and asks: which angle? Arcsine of one half is thirty degrees.", 1.6),
    ("Watch the notation. Sine to the power minus one of x means inverse sine: an angle. It does not mean one over sine x. That is cosecant, a completely different thing.", 2.2),
    ("But there's a catch. Draw the line at height one half across the sine graph. It meets the curve again and again: at thirty degrees, at one hundred and fifty, and at every full turn after them. One height, infinitely many angles.", 2.4),
    ("A function must give one answer. So arcsine uses only the piece of sine from minus ninety to ninety degrees, where the curve never doubles back. On this principal branch, every height from minus one to one has exactly one angle.", 2.2),
    ("Arccosine reverses the horizontal coordinate, and returns angles from zero to one hundred and eighty degrees. Arctangent reverses a slope, and returns angles between minus ninety and ninety, endpoints excluded. So arcsine of zero point five is thirty degrees, arccosine of zero point five is sixty, and arctangent of one is forty-five.", 2.4),
    ("A calculator always returns this one principal angle. To find every solution, return to the circle, use symmetry, and add full turns. Let's take both ideas properly, one at a time.", 2.0),
])

_scene("14", "Principal values", [
    ("In Class twelve, inverse functions get their own graphs. Take the principal piece of sine, from minus pi over two to pi over two, and the mirror line y equals x.", 1.6),
    ("Reflect the curve in that line. Every point a, b becomes b, a, so inputs and outputs trade places. The mirror image is the graph of sine inverse x.", 3.0),
    ("Its domain is minus one to one: the heights sine can reach. Its range is minus pi over two to pi over two: the branch we chose. Cosine inverse has range zero to pi, and tangent inverse has range strictly between minus pi over two and pi over two.", 2.6),
    ("Now a worked example. Find sine inverse of minus one half. Many angles have sine minus one half, like seven pi over six. But the answer must lie in the principal range. That gives minus pi over six.", 2.4),
    ("Next, cosine inverse of minus one half. Here the range is zero to pi, so a negative answer is not allowed. The angle with cosine minus one half in that range is two pi over three.", 2.4),
    ("A handy rule hides here: cosine inverse of minus x is pi minus cosine inverse of x. Pi minus pi over three is two pi over three.", 2.0),
    ("Now the famous trap. What is sine inverse of sine three pi over five? The tempting answer is three pi over five. Pause, and check it.", 1.4),
    ("Three pi over five is bigger than pi over two, so it is outside the principal range. It cannot be the answer.", 2.4),
    ("On the circle, three pi over five and two pi over five sit at the same height, mirror images in the y axis. So the answer is two pi over five.", 2.6),
    ("The rule: a principal value must always land inside the principal range. Check the range first, and the trap disappears.", 1.8),
])

_scene("15", "General solutions of trigonometric equations", [
    ("A calculator gives one angle. An equation can have infinitely many. Solve sine x equals one half, and the line at height one half crosses the sine curve again and again.", 1.6),
    ("The principal solution is pi over six. Its mirror, pi minus pi over six, is five pi over six. And every full turn repeats both.", 2.4),
    ("Look at the pattern. Even multiples of pi add pi over six. Odd multiples of pi subtract it. One formula captures them all: x equals n pi plus minus one to the power n, times pi over six, for every integer n.", 3.0),
    ("The same reasoning gives the three general solutions. Sine x equals sine alpha gives n pi plus minus one to the n, alpha. Cosine x equals cosine alpha gives two n pi, plus or minus alpha. Tangent x equals tangent alpha gives n pi plus alpha.", 3.2),
    ("Now a worked example. Solve two cos squared x plus three sine x equals zero.", 1.8),
    ("Two functions are awkward, so use the identity: cos squared x is one minus sine squared x. The equation becomes two sine squared x, minus three sine x, minus two, equals zero.", 2.4),
    ("It factors: two sine x plus one, times sine x minus two, equals zero. So sine x is minus one half, or sine x is two.", 2.4),
    ("But sine can never be two. Its range is minus one to one, so we reject it. Forgetting this check is one of the most common mistakes.", 2.4),
    ("That leaves sine x equals minus one half, which is sine of minus pi over six. So x equals n pi plus minus one to the power n, times minus pi over six.", 2.4),
    ("Check two of them on the graph: minus pi over six, and seven pi over six. Both sit exactly on the line at minus one half. Your textbook may write the same set as n pi plus minus one to the n, seven pi over six. Same angles, different starting point.", 3.0),
])

# ---------------------------------------------------------------------------
# Part D — Identities and their power
# ---------------------------------------------------------------------------

_scene("16", "Identities from one picture", [
    ("Trigonometric identities can look like a wall of unrelated formulas. Can one picture generate all of these?", 1.6),
    ("We need only three moves: resize a triangle, combine two turns, and reuse or reverse a turn.", 1.2),
    ("Move one. Start with the right triangle inside the unit circle. Its sides are cosine theta, sine theta, and one, and Pythagoras says cosine squared plus sine squared equals one.", 1.4),
    ("Divide every side by cosine theta. The shape stays the same; only the scale changes. The base becomes one, the vertical side becomes tangent theta, and the hypotenuse becomes secant theta. So one plus tangent squared equals secant squared.", 2.4),
    ("Divide the original triangle by sine theta instead, and its sides become cotangent theta, one, and cosecant theta. Cotangent squared plus one equals cosecant squared. One triangle, the whole Pythagorean family.", 2.2),
    ("Move two: combine two turns. Rotate through alpha, then through beta. The gold radius ends at alpha plus beta.", 1.6),
    ("Split it into a green piece along the first ray and a purple piece sideways to it. Reading the vertical pieces gives sine of alpha plus beta equals sine alpha cos beta plus cos alpha sine beta. Reading the horizontal pieces gives cos alpha cos beta minus sine alpha sine beta. The minus appears because the purple horizontal piece points left.", 3.0),
    ("What if the second turn runs backward? Watch beta reverse. The signs flip with it, and we get the subtraction formulas.", 1.8),
    ("Move three: reuse a turn. Set beta equal to alpha. Two equal turns make two alpha, so sine two alpha equals two sine alpha cos alpha, and cos two alpha equals cos squared alpha minus sine squared alpha. Using cos squared plus sine squared equals one, it can also be one minus two sine squared alpha, or two cos squared alpha minus one.", 2.6),
    ("Finally, reverse the double-angle step. Replace alpha by alpha over two and rearrange. We get the half-angle formulas. If you later take a square root, the quadrant decides plus or minus.", 2.2),
    ("So don't hunt through a formula wall. Ask which move you need: resize, combine, reuse, or reverse. Then rebuild the identity.", 2.0),
])

_scene("17", "Identities at work", [
    ("Before using the addition formula, let's kill the most common wrong one. Is sine of A plus B equal to sine A plus sine B? Test it with thirty and sixty degrees.", 1.6),
    ("On the left, sine ninety degrees is one. On the right, one half plus root three over two, about one point three six six. They're not equal. Sine does not split over a sum.", 2.6),
    ("Now use the real formula to find sine fifteen degrees exactly. Fifteen is forty-five minus thirty.", 1.6),
    ("Sine of A minus B is sine A cos B minus cos A sine B. Substitute the exact values: root two over two times root three over two, minus root two over two times one half.", 2.4),
    ("That simplifies to root six minus root two, over four: about zero point two five eight eight.", 2.4),
    ("Sanity check. Fifteen degrees is about zero point two six two radians, and for small angles sine x is close to x in radians. Zero point two five eight eight: very close. The answer is believable.", 2.6),
    ("Tangent works the same way. Tangent of A minus B is tangent A minus tangent B, over one plus tangent A tangent B. With tangent forty-five equal to one, and tangent thirty equal to one over root three, tangent fifteen comes out as two minus root three.", 3.0),
    ("Now reuse and combine together. Sine three x is sine of two x plus x. Expand, use the double-angle formulas, and replace cos squared with one minus sine squared.", 2.2),
    ("Everything collects into sine three x equals three sine x minus four sine cubed x.", 2.4),
    ("Test it at thirty degrees: three times one half, minus four times one eighth, is one. And sine ninety is one. The identity passes.", 2.6),
])

_scene("18", "The maximum of a sin x plus b cos x", [
    ("Here's a classic exam question. What is the largest value of three sine x plus four cos x? Pause, and make your guess.", 1.0),
    ("Think first.", 4.6),
    ("Many students say seven: three plus four. But sine peaks at ninety degrees, where cosine is zero. They can never both be at their maximum together. Seven is never reached.", 2.4),
    ("So let's see it as motion. Three sine x is the height of an arrow of length three turning with angle x. Four cos x is the height of an arrow of length four, a quarter turn ahead.", 2.4),
    ("Add the arrows head to tail. They are always perpendicular, so the total arrow has length root of three squared plus four squared: five. Our three, four, five triangle is back.", 2.8),
    ("As the arrows turn together, the height of the total arrow traces the sum. Its peak is five, and its lowest point is minus five.", 4.4),
    ("Now the algebra. Write three sine x plus four cos x as R sine of x plus alpha. Expanding gives R cos alpha equal to three, and R sine alpha equal to four.", 2.6),
    ("Square and add: R is five. Divide: tangent alpha is four thirds, so alpha is about fifty-three point one three degrees.", 2.4),
    ("So three sine x plus four cos x equals five sine of x plus alpha. The maximum is five, reached when x is about thirty-six point eight seven degrees. The minimum is minus five.", 2.6),
    ("In general, a sine x plus b cos x always runs between minus and plus root of a squared plus b squared. Two waves with the same period always add to one wave: a new amplitude and a new phase.", 2.4),
])

_scene("19", "Law of sines and law of cosines", [
    ("Now a triangle with no right angle at all. Label the vertices A, B, and C, and each side with the small letter of the angle opposite it. SOH CAH TOA can't be used directly: there is no hypotenuse. But we can create a right angle.", 1.2),
    ("Drop an altitude from C to the opposite side. One triangle becomes two right triangles sharing the same height. The base splits into b cos A and a cos B.", 1.4),
    ("In the left triangle, the height is b sine A. In the right triangle, the same height is a sine B. One height, two descriptions: b sine A equals a sine B.", 1.6),
    ("Divide, and a over sine A equals b over sine B. Repeat from another vertex, and c over sine C joins in. This is the law of sines. Each side is paired with the angle facing it, so the longest side always faces the largest angle. One warning: given two sides and an angle that is not between them, there can be zero, one, or two triangles. That is the ambiguous case, and a sketch decides it.", 2.2),
    ("For the law of cosines, use Pythagoras twice. In the right-hand triangle, a squared equals h squared, plus c minus b cos A, squared. In the left-hand triangle, h squared equals b squared minus b squared cos squared A. Substitute and expand: the cos squared terms cancel.", 2.6),
    ("We get the law of cosines: a squared equals b squared plus c squared minus two b c cos A. Put A equal to ninety degrees: cos A is zero, and it collapses to Pythagoras. The law of cosines is Pythagoras with a correction for the angle.", 2.2),
    ("So which tool, when? A right triangle: SOH CAH TOA. A side with its opposite angle: the law of sines. Three sides, or two sides and the angle between them: the law of cosines. And the altitude gives one more gift: the area is one half a b sine C.", 2.0),
    ("Every triangle hides right triangles inside it. Now let's solve one completely.", 2.0),
])

_scene("20", "Solving a triangle step by step", [
    ("Here is our triangle. Side b is five, side c is eight, and the angle A between them is sixty degrees. Find everything else.", 1.6),
    ("Before any calculation, predict: which angle will be the largest? Remember, the largest angle faces the longest side.", 1.4),
    ("Two sides and the angle between them: that calls for the law of cosines. a squared equals five squared plus eight squared, minus two times five times eight times cos sixty.", 2.2),
    ("Cos sixty is one half. So a squared is twenty-five plus sixty-four minus forty: forty-nine. Side a is seven.", 2.8),
    ("Now the law of sines for angle B. Sine B over five equals sine sixty over seven. So sine B is five root three over fourteen, about zero point six one nine.", 2.4),
    ("Is there an ambiguity? Side b is shorter than side a, so angle B must be smaller than sixty degrees. B is acute: about thirty-eight point two degrees.", 2.6),
    ("The angles add to one hundred and eighty, so C is about eighty-one point eight degrees.", 2.2),
    ("Check the prediction. The longest side is c, eight, and it faces the largest angle, C, at eighty-one point eight degrees. Exactly as expected.", 2.0),
    ("Finally, the area: one half b c sine A. One half times five times eight times root three over two, which is ten root three, about seventeen point three square units.", 2.6),
    ("Law of cosines, then law of sines, then the angle sum, then the area. Four steps, and a complete triangle.", 2.0),
])

# ---------------------------------------------------------------------------
# Part E — Waves in the real world
# ---------------------------------------------------------------------------

_scene("21", "Trigonometry becomes sound", [
    ("When a sine signal reaches a speaker, the changing electrical value pushes the cone forward and back in a smooth, repeating motion.", 2.6),
    ("The cone squeezes and stretches the air, creating a pressure wave our ears hear as a pure tone. More vibrations each second mean a higher pitch. A larger pressure swing usually sounds louder.", 2.6),
    ("Real musical sounds are richer than one perfect sine. Imagine a fundamental wave, a smaller wave at twice its frequency, and another at three times its frequency.", 2.4),
    ("Add their values point by point, and the result is no longer a simple sine curve, yet every component still shapes it. Change the strengths of the components, and the character of the tone, its timbre, changes.", 3.0),
    ("Similar sums describe mechanical vibrations and alternating current. Not every wave is literally made by one rotating circle. The precise idea is this: uniform circular motion projects to a perfect sine wave, and sine waves are building blocks for complex repeating signals. Two of them can even create a rhythm.", 2.6),
])

_scene("22", "Beats and sum-to-product", [
    ("Play two notes that are almost, but not quite, the same: four hundred and forty hertz and four hundred and forty-two hertz. You hear one tone that swells and fades, again and again. Musicians call it beats.", 1.6),
    ("Here are two waves with slightly different frequencies, slowed down so we can see them. Sometimes they line up and reinforce each other. A moment later they oppose and cancel.", 3.0),
    ("Add them, and the sum swells and shrinks inside a slowly changing outline. Where does that outline come from? From an identity.", 2.6),
    ("Add the two subtraction-and-addition formulas: sine of A plus B, plus sine of A minus B, equals two sine A cos B.", 2.2),
    ("Now call A plus B x, and A minus B y. Then A is the average of x and y, and B is half their difference. This gives the sum-to-product formula: sine x plus sine y equals two sine of x plus y over two, times cos of x minus y over two.", 3.2),
    ("Read it physically. The sum is a fast wave at the average frequency, multiplied by a slow cosine at half the difference. The slow cosine is the outline we saw.", 3.0),
    ("For the real notes, the tone is at four hundred and forty-one hertz, and the outline swells twice per second. Two beats per second: exactly the difference between the frequencies.", 2.6),
    ("That's how a guitarist tunes by ear: turn the peg until the beats slow down and vanish. When the beats stop, the frequencies match. A product formula you can hear.", 2.4),
])

_scene("23", "Fourier: waves inside waves", [
    ("Look at one complicated waveform. In the time view we see how the signal changes from instant to instant, but its simple ingredients are hidden. Which simple frequencies are inside this shape?", 1.6),
    ("Start with a slow sine wave. Add a smaller wave that completes two cycles in the same time, another at three times the first frequency, and another at five times. Each component has its own amplitude, frequency, and phase. Fourier analysis asks exactly this: how much of each frequency is present?", 2.4),
    ("Add their heights point by point, and the complicated waveform returns. Nothing was lost; we simply separated one shape into simpler motions.", 1.6),
    ("Now draw the same signal as a frequency spectrum. The horizontal axis is now frequency, not time, and the height of each bar is the amplitude of that component. Phase also matters for rebuilding a signal, though our bars show amplitude only. The time view tells us when; the frequency view tells us what is inside.", 2.6),
    ("The idea becomes vivid with a square wave. Start with one sine. Add the third harmonic at one third the amplitude, then the fifth at one fifth, then the seventh. The top flattens and the jumps steepen. Near each jump, small ripples remain: the Gibbs phenomenon. Infinitely sharp corners demand infinitely many frequencies.", 3.0),
    ("Every component can be drawn as a rotating arrow. Fourier analysis has brought us back to circles, many circles turning together. One final formula writes each rotating arrow in a single, astonishing line.", 2.4),
])

_scene("24", "Euler's formula", [
    ("Extend the number line into a plane. The horizontal axis holds the real numbers; the vertical axis holds multiples of i, the number whose square is minus one. Draw the unit circle on this complex plane.", 1.2),
    ("Rotate a point through angle theta. Its horizontal coordinate is cos theta, and its vertical coordinate is sine theta, so the point is cos theta plus i sine theta.", 2.4),
    ("Euler's formula says this same rotating point is e to the power i theta. With an imaginary exponent, the exponential does not grow; it turns.", 2.4),
    ("Multiplying two such numbers adds their angles. That one fact reproduces the addition formulas for sine and cosine that we built earlier with pictures. Let the point make a full turn, and e to the i two pi returns to one.", 2.0),
    ("Now stop at half a turn, theta equals pi. The point lands on minus one. So e to the i pi equals minus one, or e to the i pi plus one equals zero, five fundamental constants in one line. Underneath, it is simply a half turn on the unit circle.", 2.2),
    ("Right triangle, unit circle, sine wave, complex exponential. They are not competing ideas. They are four languages for the same rotating point.", 2.0),
])

_scene("25", "The whole picture", [
    ("Let's put the whole journey together. An angle measured a turn, and radians measured it with the circle's own radius. Coordinates gave the moving point an address, and Pythagoras connected its distances. Freezing the turn revealed a right triangle, whose unchanging ratios became the six functions.", 2.4),
    ("Two special triangles supplied exact values, and the unit circle carried them into every quadrant through reflections. Recording the coordinates drew the graphs; four controls shaped any wave; inverse functions ran the graphs backward, and general solutions found every angle. Identities came from resizing, combining, reusing, and reversing turns, and an altitude carried it all into every triangle.", 2.4),
    ("Then the same mathematics left the page: vibrations became sound, two close tones became beats, Fourier analysis split signals into rotations, and Euler's formula wrote each rotation as one complex exponential.", 2.4),
    ("So, how did a turn become a wave? A wave is the shadow of a turning point. Trigonometry is the language of rotation, seen through triangles, coordinates, and waves. Many formulas, one moving idea.", 3.0),
])

_scene("26", "Stay curious", [
    ("Thank you for watching. If this master class made trigonometry click, subscribe for the next one. Stay curious, keep asking why, and keep following the mathematics.", 1.6),
])
