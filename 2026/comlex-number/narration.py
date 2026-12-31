"""Narration source: continuous spoken prose, cut into visual beats.

Each beat is ``(spoken text, visual hold weight)``. A beat's window is the
time its words take at ``PACE`` words per second plus ``weight × HOLD_SCALE``
seconds of visual hold: a derivation step, a live rotation, a countdown.
Beat start times and scene lengths are *derived* from these windows, so
``config.SCENE_DURATIONS`` always matches the script. Scenes hold on a beat
with ``common.beat(scene, t, i)``.

Every number spoken here is checked against the model by
``python -m utils.complex_data``.

Spelling for the cloned voice: numbers are written out in words, symbols as
they are read aloud ("i squared equals minus one", "the modulus of z",
"e to the i theta", "root three").
"""

from __future__ import annotations

import re

PACE = 2.65      # words per second used to size each beat's window
TRANSITION = 0.55   # closing fade of every scene, seconds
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
# Chapter 1 — The problem with real numbers
# ---------------------------------------------------------------------------

_scene("01", "Multiplication that turns", [
    ("Here is an arrow. Multiply it by two, and it stretches. Multiply it by minus one, and it flips to point the other way.", 2.6),
    ("Now multiply it by a strange number called i. The arrow doesn't stretch, and it doesn't flip. It turns, exactly a quarter of a circle.", 3.0),
    ("Multiply by i again, and again, and again. Four quarter turns, and the arrow is back home.", 3.4),
    ("This i is a square root of minus one, a number that seemed impossible for centuries. Yet it describes alternating current, sound, signals and quantum mechanics.", 2.0),
    ("So here is our question. How can multiplication turn an arrow? And why does i make a quarter turn?", 2.6),
    ("In the trigonometry master class, we ended on a turning point. Today we build the numbers that turn. Welcome to Data Alchemist.", 3.0),
    ("From the number line to the complex plane, from arithmetic to rotation, all the way to Euler's formula. Let's begin.", 1.6),
])

_scene("02", "The number line keeps growing", [
    ("Every time mathematics met an equation it couldn't solve, it built new numbers. Watch the number line grow.", 1.6),
    ("Start with the counting numbers: one, two, three. But x plus three equals one has no counting-number answer. So we added zero and the negatives: x is minus two.", 2.6),
    ("Two x equals one needs a number between the integers: one half. The fractions fill in the gaps.", 2.2),
    ("Then x squared equals two. No fraction squares to exactly two, so we accepted a new kind of number: x is plus or minus root two, about one point four one four. Rational and irrational numbers together make the real numbers, a line with no gaps.", 2.6),
    ("Now try x squared equals minus one.", 1.8),
    ("Square any real number, positive or negative, and the result is never below zero. The parabola y equals x squared sits on or above the axis. The line y equals minus one runs underneath it. They never meet.", 3.2),
    ("No real number solves it. So is the number line complete? Or is it waiting, once again, for new numbers?", 2.2),
])

# ---------------------------------------------------------------------------
# Chapter 2 — The birth of imaginary numbers
# ---------------------------------------------------------------------------

_scene("03", "Inventing i", [
    ("Let's give the impossible equation a new kind of answer. Call the number i. Its defining rule is simple: i squared equals minus one. We can calculate with it consistently.", 2.4),
    ("Minus i works too: its square is also minus one. So the equation has two answers, i and minus i. Our number system has grown.", 2.4),
    ("But does this new number help? In fifteen seventy-two, Rafael Bombelli published work on equations such as x cubed equals fifteen x plus four. His calculation passed through imaginary numbers to reach an ordinary answer.", 2.4),
    ("Watch these two pieces: two plus i, and two minus i. The imaginary parts are opposites, so they cancel. The ordinary parts add. Out comes four. No cubic expansion needed.", 4.0),
    ("Check the answer: four cubed is sixty-four. Fifteen times four plus four is sixty-four too. The new numbers led to a real result. Imaginary is a historical name.", 2.0),
    ("One quick prediction. Root minus four times root minus nine: will the answer be positive or negative? Use our new rule.", 5.4),
    ("Write two i times three i. That is six i squared, which is minus six, not plus six. Write the i first, then multiply. ", 2.0),
])

_scene("04", "The powers of i", [
    ("What happens if we keep multiplying by i?", 1.4),
    ("i to the zero is one. i to the one is i. i squared is minus one. i cubed is i squared times i: minus i. And i to the fourth is minus i times i, which is plus one. We're back where we started.", 3.0),
    ("The powers repeat every four steps: one, i, minus one, minus i. So to find any power, divide the exponent by four and keep the remainder.", 2.2),
    ("i to the thirty-five: thirty-five is eight fours plus three, so it equals i cubed, which is minus i.", 2.6),
    ("Your turn. What is i to the power two thousand and twenty-six? Pause and try it.", 5.4),
    ("Two thousand and twenty-six is five hundred and six fours plus two. So it's i squared: minus one.", 2.4),
    ("Now a preview. Place the four values as points: one on the right, i straight up, minus one on the left, minus i straight down. Each multiplication by i is a quarter turn, counterclockwise. Four turns, and we're home. We'll explain why this works in just a few minutes.", 3.2),
])

# ---------------------------------------------------------------------------
# Chapter 3 — The complex plane
# ---------------------------------------------------------------------------

_scene("05", "From a line to a plane", [
    ("But where does i live? Not on the number line. Every point there is already taken by a real number, and none of them squares to minus one.", 2.0),
    ("So keep the real line exactly as it is, and add a second direction, perpendicular to it. This vertical axis holds the imaginary numbers: i, two i, minus i.", 2.8),
    ("Together they make a plane: the complex plane, also called the Argand plane. Every complex number, z equals a plus b i, is one point in it.", 2.2),
    ("Take three plus two i. Walk three units along the real axis, then two units up. The real part, a, is three. The imaginary part, b, is two.", 3.0),
    ("Notice: the imaginary part is the real number two, not two i. Both parts are real numbers; the i only tells you the direction.", 2.4),
    ("Real numbers live on the horizontal axis, where b is zero. Purely imaginary numbers live on the vertical axis, where a is zero. Everything else fills the plane.", 2.4),
])

_scene("06", "Four numbers, four quadrants", [
    ("Let's plot four numbers. Three plus two i: right three, up two. First quadrant.", 2.2),
    ("Minus two plus three i: left two, up three. Second quadrant.", 2.0),
    ("Minus three minus two i: left three, down two. Third quadrant. And two minus three i: right two, down three. Fourth quadrant.", 2.6),
    ("The signs of a and b tell you the quadrant, just as the signs of x and y did for coordinates.", 1.8),
    ("And two complex numbers are equal only when they land on the same point: equal real parts and equal imaginary parts. One equation between complex numbers is really two equations between real numbers.", 2.4),
])

# ---------------------------------------------------------------------------
# Chapter 4 — Complex number arithmetic
# ---------------------------------------------------------------------------

_scene("07", "Adding is sliding", [
    ("Now arithmetic. To add complex numbers, add the real parts and the imaginary parts separately. Two plus i, plus one plus two i, equals three plus three i.", 2.4),
    ("In the plane, draw each number as an arrow from zero. Move the second arrow so it starts at the tip of the first. The sum is where you end up.", 2.8),
    ("Or complete the parallelogram: the sum is its diagonal. That's the parallelogram law, the same rule that adds forces and velocities in physics.", 2.4),
    ("Subtraction runs backward. Three plus two i, minus one plus i, is two plus i. In the picture, z minus w is the arrow from w to z. So a difference measures how far apart two points are.", 3.0),
    ("Adding the same number to every point slides the whole plane. Addition is a translation: nothing turns, nothing stretches. Multiplication will be very different.", 2.8),
])

_scene("08", "Where will multiplication take us?", [
    ("Multiply two plus i by one plus i. Before calculating, make a prediction: will the arrow keep its direction, or turn somewhere new?", 5.4),
    ("Let's check with four small pieces. Two times one is two. Two times i is two i. i times one is i. The last piece is i squared. Each cell has just one multiplication.", 3.0),
    ("Here is the only new rule: i squared becomes minus one. Combine the ordinary pieces, then the imaginary pieces. That gives one plus three i.", 2.8),
    ("Now watch the geometry. The original arrow turns and stretches, landing exactly at one plus three i. The picture matches the calculation.", 3.0),
    ("Why did it turn? Hold on to that question. We'll return to this arrow to explain the movement.", 2.0),
])

_scene("09", "The conjugate is a mirror", [
    ("Every complex number has a partner. The conjugate of a plus b i is a minus b i: the same real part, the opposite imaginary part. We write it z bar.", 2.2),
    ("In the plane, the conjugate is a reflection in the real axis. Three plus two i and three minus two i are mirror images.", 2.4),
    ("Add a number to its conjugate, and the imaginary parts cancel: three plus two i, plus three minus two i, is six. Twice the real part.", 2.2),
    ("Multiply them, and something better happens. Three plus two i, times three minus two i, is nine minus four i squared: nine plus four, thirteen. A real number. In general, z times z bar equals a squared plus b squared.", 3.0),
    ("A complex number times its conjugate is always real and never negative. That's the key that unlocks division.", 1.8),
])

_scene("10", "Division is the undo button", [
    ("What does division do? It undoes multiplication. We want to divide three plus two i by one plus i. Which arrow would multiplication bring back here?", 2.4),
    ("One plus i turns an arrow forty-five degrees and stretches it by root two. Predict the undo. Which way should the arrow turn, and should it grow or shrink?", 5.0),
    ("Turn back forty-five degrees, and shrink by root two. We arrive at two point five minus zero point five i. That is division in the picture.", 3.0),
    ("Check it. Multiply back by one plus i. The arrow turns forward, grows, and gives three plus two i. Exactly what we started with.", 3.0),
    ("For the calculation, use the conjugate of the denominator, one minus i. Multiplying above and below by the same nonzero number leaves the value unchanged.", 2.4),
    ("The bottom becomes one plus i times one minus i, which is two. The top becomes five minus i. Divide that by two: two point five minus zero point five i, matching our arrow.", 3.0),
    ("Remember the action: undo the turn and undo the stretch. The divisor must be nonzero: multiplying by zero cannot be uniquely reversed.", 2.4),
])

# ---------------------------------------------------------------------------
# Chapter 5 — Modulus and argument
# ---------------------------------------------------------------------------

_scene("11", "The modulus: how far", [
    ("Every nonzero complex number has two features: a distance from zero, and a direction. First, the distance.", 1.8),
    ("Draw three plus four i. Its real part, three, and its imaginary part, four, are the two legs of a right triangle. The arrow is the hypotenuse.", 2.6),
    ("By Pythagoras, its length is the square root of three squared plus four squared: root twenty-five, which is five. This length is the modulus, written with bars. The modulus of z equals root of a squared plus b squared.", 3.0),
    ("Remember z times z bar? It was a squared plus b squared too. So z times z bar is the modulus squared.", 2.2),
    ("But the modulus alone doesn't pin down a number. Five, four plus three i, minus three plus four i, minus five i: all sit on the same circle of radius five.", 2.8),
    ("And here's a trap. Is three plus four i bigger than four plus three i? Neither. Complex numbers have no greater-than order like the real numbers. We can compare their moduli, and here those are equal.", 2.6),
])

_scene("12", "Which way is the arrow pointing?", [
    ("Distance tells us how far away a point is. Now ask which way it lies. Sweep from the right-hand direction to the arrow. That angle is called the argument. ", 3.0),
    ("For three plus four i, the heading is about fifty-three point one three degrees. If you know trigonometry, tan theta is four thirds. The picture gives the ratio meaning.", 3.0),
    ("Now a trap. Take minus three minus four i. Its vertical and horizontal parts are both negative, so their ratio is four thirds again. Does that make the heading the same? Predict first.", 5.4),
    ("But look at the point. It is down and left. The other ray goes up and right. The ratios agree, but a calculator needs the picture to choose the heading.", 3.0),
    ("Using a clockwise turn, this heading is minus one hundred and twenty-six point eight seven degrees. The minus sign tells us which way we turned. Angles differing by a full turn describe the same heading.", 2.4),
    ("So sketch the point first. And zero? It sits at the starting point, with no arrow pointing anywhere. Its argument is undefined. ", 2.4),
])

# ---------------------------------------------------------------------------
# Chapter 6 — Multiplication as rotation
# ---------------------------------------------------------------------------

_scene("13", "Multiplying by i is a quarter turn", [
    ("Now the heart of the lesson. What does multiplying by i do to a point?", 1.6),
    ("Take z equals a plus b i, and multiply by i. i times a is a i. i times b i is b i squared, which is minus b. So i z equals minus b plus a i.", 2.8),
    ("In coordinates, the point a comma b moves to minus b comma a. The two numbers swap, and one changes sign.", 2.4),
    ("Try it with two plus i. Times i, it becomes minus one plus two i. The length is the same, root five. And the new arrow is perpendicular to the old one: exactly a quarter turn, counterclockwise.", 3.0),
    ("It isn't just one point. Multiply every point of a shape by i, and the whole shape turns ninety degrees about zero, without stretching.", 3.4),
    ("Now we can see why i squared is minus one. Multiplying by i twice is two quarter turns: a half turn. And a half turn sends every number to its negative. That's exactly what multiplying by minus one does.", 3.0),
    ("The impossible rule is just geometry: i is a quarter turn.", 1.8),
])

_scene("14", "Stretch, flip and turn", [
    ("What about other multipliers? Multiply by two, and every arrow doubles in length. Multiply by one half, and it shrinks. Positive real numbers only change size.", 3.0),
    ("Multiply by minus one, and every arrow spins a half turn. It turns one hundred and eighty degrees. Negative multipliers combine scaling with that half turn.", 2.6),
    ("Now a true complex multiplier: one plus i. Think of its two pieces. Keep the original arrow, then add a copy turned by i. Add the arrows.", 2.8),
    ("The copies have equal lengths and meet at a right angle. Complete the square. Its diagonal points forty-five degrees farther round and is root two times as long. The picture explains both changes.", 3.0),
    ("Back to our earlier product. Multiplying by one plus i stretches by root two and adds forty-five degrees. The answer is exactly one plus three i, matching our calculation.", 3.4),
    ("It was turned. Addition slides the plane; multiplication by this number turns and stretches it about zero. Next, control those effects separately.", 2.2),
])

_scene("15", "Two dials: angle and length", [
    ("Let's turn the two features of a multiplier into two dials. One dial sets its length, the modulus. The other sets its direction, the argument.", 2.2),
    ("Turn only the angle dial, and the shape rotates by exactly that angle, keeping its size.", 3.6),
    ("Turn only the length dial, and the shape grows or shrinks, keeping its direction.", 3.6),
    ("Turn both, and the shape turns and scales at once. Squares stay squares, and the angles inside the shape never change. The whole plane is rotated and scaled about zero.", 3.6),
    ("So here is the answer to our question. Multiplying by a nonzero complex number w rotates by the argument of w, and scales by the modulus of w. Lengths multiply. Angles add.", 2.8),
    ("And i is simply the multiplier with length one and angle ninety degrees. That's why it turns, and why turning twice gives minus one. Complex multiplication is geometry disguised as algebra.", 2.8),
])

# ---------------------------------------------------------------------------
# Chapter 7 — Polar form and De Moivre's theorem
# ---------------------------------------------------------------------------

_scene("16", "One destination, two instructions", [
    ("How would you reach this point? One instruction tells you how far to go across, then how far to go up. ", 2.4),
    ("Here the instructions are one across, root three up: one plus root three i. Both routes reach the same point.", 3.0),
    ("There is another route. Face sixty degrees above the horizontal, then travel a distance of two. Same destination, different instructions: how far, which way. ", 3.4),
    ("Drop the arrow's shadows onto the two directions. Cosine tells us the across part; sine tells us the up part. Multiply each by the arrow's length. ", 3.0),
    ("Now the formula is just a label for that picture: z equals r times cos theta plus i sine theta. This is polar form. r is the distance, theta the heading. Nothing has moved; we changed how we described it.", 3.0),
])

_scene("17", "Two turns make one turn", [
    ("Let's explain angle addition with movement. Start with an arrow of length two, pointing right. Build the multiplication one action at a time.", 2.4),
    ("First turn it thirty degrees. This gives our starting number: length two, heading thirty degrees. The length stays the same.", 3.0),
    ("Now multiply by a number whose heading is sixty degrees. Before it moves, predict the heading. Thirty degrees, then another sixty: where will the arrow point?", 5.4),
    ("Straight up, at ninety degrees. Our multiplier also has length three, so now stretch the arrow by three. Its length becomes six. ", 3.0),
    ("Put the instructions together. Two at thirty degrees, times three at sixty degrees, is six at ninety degrees. That's six i. No brackets needed.", 3.0),
    ("Lengths multiply. Angles add. This works for nonzero complex numbers, with headings understood up to full turns. Two multipliers combine two turns and two stretches.", 3.0),
    ("Division by a nonzero number runs it backward. Undo the stretch, then turn back by the multiplier's angle. We return to our starting arrow. The reverse action explains why lengths divide and angles subtract.", 2.4),
])

_scene("18", "Powers repeat an action", [
    ("A power means doing the same multiplication repeatedly. Watch its pattern. Can you predict when the arrow will get home?", 2.4),
    ("Start on the circle at thirty degrees. Every multiplication adds thirty degrees, keeping the length one. Its square is at sixty degrees, its cube at ninety. How many steps make a whole turn?", 5.0),
    ("Twelve steps bring us back to one. That is the idea behind De Moivre's theorem: repeated multiplication repeats the turn. For positive integer powers, multiply the heading by the step count. Length one stays one.", 3.0),
    ("What if the multiplier stretches too? One plus i has length root two, at forty-five degrees. Each step turns forty-five degrees and stretches by root two. The points spiral outward. A multiplier shorter than one makes an inward spiral.", 3.4),
    ("After six steps, the length is eight, and the total turn is two hundred and seventy degrees. We point straight down. So it's minus eight i. ", 3.0),
    ("Your turn. One plus root three i, to the sixth power. Each step doubles the length and turns sixty degrees. Picture six steps. Which direction will the answer point?", 5.4),
    ("Two to the sixth is sixty-four. Sixty degrees times six is three hundred and sixty, one full turn. We point right again. The answer is simply sixty-four. ", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 8 — Euler's formula
# ---------------------------------------------------------------------------

_scene("19", "Can tiny turns draw a circle?", [
    ("Let's try an experiment. Can a sequence of tiny turns trace a smooth circle? Make the steps smaller and compare their paths.", 2.4),
    ("Here's the idea. Add a tiny perpendicular piece to the arrow by multiplying by one plus a little i. It turns a little and stretches a little. Repeat it.", 3.0),
    ("First split the intended half turn into four steps. These large turns land outside the circle. Watch the endpoint.", 3.0),
    ("Eight smaller steps improve the path. Sixteen, closer still. With sixty-four steps, the length is only about one point zero eight. Which path hugs the circle most closely?", 5.0),
    ("As the steps become smaller and more numerous, the path approaches a half circle, ending at minus one. This connects with the exponential built from e, about two point seven one eight. ", 3.0),
    ("Mathematicians write a unit-length turn through angle theta as e to the i theta. Here theta is measured in radians. It names the rotating arrow.", 3.0),
    ("That's Euler's formula: e to the i theta equals cos theta plus i sine theta. Those are the horizontal and vertical parts. This experiment builds intuition, rather than proving the formula. Next, this motion makes waves.", 3.0),
])

_scene("20", "A turn, two waves, one identity", [
    ("Follow one point around a circle of radius one. Its heading changes; its length stays fixed. We measure the angle in radians: a half turn is pi radians, and a full turn is two pi.", 3.0),
    ("Lift the angle into a third direction, and the trace becomes a helix. Its height draws a sine wave; the other component draws a cosine wave. One rotation, two waves.", 5.0),
    ("Now stop at theta equals pi. Predict where half a turn will take us from one. Exactly: minus one, on the opposite side. Written in Euler's notation, e to the i pi equals minus one.", 3.0),
    ("Add one to both sides, and we get e to the i pi plus one equals zero. The symbols e, i, pi, one and zero come together. The picture explains the equation.", 3.0),
    ("Watch the addition happen. After the half turn we are at minus one. Adding one is a single step to the right, taking us back to zero. Turning, then sliding.", 3.0),
    ("Euler's identity describes that journey in one line. The helix and waves show that rotation from different views.", 2.4),
])

# ---------------------------------------------------------------------------
# Chapter 9 — Applications and conclusion
# ---------------------------------------------------------------------------

_scene("21", "Where complex numbers work", [
    ("Where does this picture help? Let's look at one application at a time: electricity, sound, quantum physics and graphics. ", 2.4),
    ("In electrical engineering, an alternating voltage can be represented by a rotating arrow. Its vertical component draws the wave. Another arrow describes current. An angle between them tells us how far their cycles are out of step. ", 4.0),
    ("For sound and signals, combine rotating arrows of different speeds and sizes. Their combined tip draws a more complicated wave. Fourier analysis describes signals through simpler waves. Watch the little rotations build the shape.", 3.4),
    ("Quantum physics also uses complex amplitudes. For two possible measurement outcomes, square each amplitude's length to get its probability. Here an amplitude of zero point six gives thirty-six percent, and zero point eight i gives sixty-four percent. Two possibilities, one hundred percent altogether. These bars show probabilities.", 3.4),
    ("And in computer graphics, multiply every point of a picture by the same turning number. The whole picture rotates together, keeping its shape. Numbers can describe motion.", 3.0),
])

_scene("22", "Geometry disguised as algebra", [
    ("Let's put it all together. We started with an equation the real numbers couldn't solve, x squared equals minus one, and invented i.", 2.0),
    ("A complex number became a point in a plane. Adding became sliding, by the parallelogram law. The conjugate became a mirror.", 2.4),
    ("The modulus became a distance, and the argument became a direction.", 2.0),
    ("And multiplying became rotating and scaling: lengths multiply, angles add. Polar form wrote it down, De Moivre repeated it, and Euler's formula wrote it as an exponential.", 2.6),
    ("So, what does it mean to multiply by i? It means: turn a quarter of a circle. That is all i squared equals minus one ever said.", 2.8),
    ("We introduced imaginary numbers to solve equations that seemed impossible. What we discovered was an entirely new geometry of numbers. The imaginary was not the opposite of reality. It was an extension of our understanding of it.", 3.4),
])

_scene("23", "Stay curious", [
    ("Thank you for watching. If complex numbers finally clicked, subscribe for the next master class. Stay curious, and keep following the mathematics.", 2.0),
])
