"""Narration source: continuous spoken prose, cut into visual beats.

Each beat is ``(spoken text, visual hold weight)``. A beat's window is the time
its words take at ``PACE`` words per second (a little slower than the
narrator's natural ~2.86 words per second, so the voice never races the
picture), plus a hold of ``weight × HOLD_SCALE`` seconds: extra time for a 3D
move, a derivation step, a live simulation or a moment to look. Beat start
times and scene lengths are *derived* from these windows, so
``config.SCENE_DURATIONS`` always matches the script.

Scenes hold on a beat with ``common.beat(scene, t, i)``. Export joins the prose
for a voice recording and writes cue sheets separately
(``python -m utils.narration_export``).

Every number spoken here is checked against the model by
``python -m utils.st_data`` — change a value in ``utils/physics_models.py``
and the check names the line that no longer agrees.

Spelling for the cloned voice: numbers and years are written out in words,
symbols as they are read aloud ("F equals G, m one m two, over r squared").
"""

from __future__ import annotations

import re

PACE = 2.75           # words per second used to size each beat's window
TRANSITION = 0.55     # closing fade of every scene, seconds
# Holds are written as intended visual pauses; this one factor tunes the
# whole film toward the brief's 42 minutes and 140-150 words per finished minute.
HOLD_SCALE = 0.42
MIN_HOLD = 0.6
_WORD = re.compile(r"[A-Za-z0-9'’]+")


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
# FOUNDATIONS
# Chapter 1 — The greatest mystery of gravity
# ---------------------------------------------------------------------------

_scene("01", "Every moment of your life", [
    ("Every moment of your life, you are taking part in one of the most mysterious phenomena in the universe.", 3.0),
    ("It keeps your feet on the ground. It holds the Moon in orbit around the Earth. It binds billions of stars into galaxies. And it builds the most extreme objects in existence: black holes.", 3.4),
    ("We call it gravity.", 3.4),
    ("For centuries, we pictured gravity as an invisible force, a pull reaching out across empty space.", 2.8),
    ("But in nineteen fifteen, Albert Einstein proposed something radically different. What if the Earth isn't pulling the Moon at all, in the ordinary sense? What if the Moon is simply following the natural geometry of space and time?", 3.4),
    ("In Einstein's picture, matter changes the geometry of space and time itself. And that geometry decides how everything moves.", 3.4),
    ("But that raises deeper questions. How can matter bend something we can't see or touch? What exactly is being curved? Does spacetime bend into another dimension? And why would curved time make an apple fall?", 3.2),
    ("How does matter actually curve spacetime?", 5.0),
])

_scene("02", "Three falls, one mystery", [
    ("Start with three things that seem to have nothing in common.", 2.4),
    ("An apple falling from a tree. The Earth circling the Sun. And starlight bending as it passes a distant galaxy.", 3.6),
    ("The apple has mass. The Earth has mass. But a photon of light has no rest mass at all. And yet all three are steered by gravity.", 3.2),
    ("Einstein's theory explains them all in the same way. All three move through spacetime, and its geometry is shaped by matter and energy.", 3.2),
    ("And here is the most surprising part. Anything falling freely feels no gravitational force at all. An astronaut in orbit floats, weightless, with the whole Earth right below.", 3.4),
    ("By the end of this journey, that will make perfect sense. But first, we need the theory that ruled physics for more than two centuries.", 2.8),
])

# ---------------------------------------------------------------------------
# Chapter 2 — Newton's universal law of gravitation
# ---------------------------------------------------------------------------

_scene("03", "Newton's universal law", [
    ("Before Isaac Newton, the heavens and the Earth seemed to follow different rules. Planets wandered across the sky. Stones fell to the ground. They were usually treated as separate problems.", 2.8),
    ("Newton saw that they were one phenomenon. The same pull that drops an apple also holds the Moon in its orbit.", 3.0),
    ("In sixteen eighty-seven, he published his law of universal gravitation. F equals G, m one m two, over r squared.", 3.6),
    ("F is the force. G is the universal gravitational constant. m one and m two are the two masses. And r is the distance between their centers.", 3.4),
    ("The bigger the masses, the stronger the pull. The farther apart they are, the weaker it gets, and it weakens fast.", 2.8),
    ("Double the distance, and the force drops to one quarter. Triple it, and it falls to one ninth. This is the famous inverse-square law.", 3.6),
])

_scene("04", "The falling Moon", [
    ("So why doesn't the Moon fall down onto the Earth? The surprising answer is that it does. It is falling all the time.", 3.0),
    ("Imagine a cannon on a very tall mountain. Fire slowly, and the ball lands nearby. Fire faster, and it lands farther away. Fire fast enough, and the ground curves away beneath it as quickly as it falls. It never lands. It's in orbit.", 4.2),
    ("Now combine the law of gravity with Newton's second law, F equals m a. The mass of the falling object cancels out. Its acceleration is a equals G M over r squared.", 3.6),
    ("Leave out air resistance, and a heavy object and a light one fall together. On the Moon, in nineteen seventy-one, an astronaut dropped a hammer and a feather. They landed at the same moment.", 3.2),
    ("Newton's theory was spectacularly successful. It explained the orbits of planets, eclipses, ocean tides and the paths of comets.", 2.8),
    ("But it said how strong gravity is, not how it works. The Sun is about one hundred fifty million kilometers away. How does it reach across all that empty space? What carries its influence?", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 3 — Why Einstein challenged Newton
# ---------------------------------------------------------------------------

_scene("05", "The cosmic speed limit", [
    ("More than two centuries later, a discovery about light exposed a deep problem in Newton's universe.", 2.6),
    ("In nineteen oh five, Einstein's special theory of relativity set a universal speed limit. No cause, no signal, no information travels faster than light in a vacuum: about three hundred thousand kilometers every second.", 3.4),
    ("But in Newton's law, the force depends on where the masses are right now. The influence is instantaneous.", 2.8),
    ("So imagine, purely as a thought experiment, that the Sun's gravity suddenly changed. Would the Earth feel it at once?", 3.0),
    ("In Newton's picture, yes. The Earth's path would change immediately, while the sky still showed the old Sun.", 3.2),
    ("In relativity, no influence can outrun light. Sunlight takes about eight minutes and twenty seconds to reach us. A change in the Sun's gravity should take about that long too.", 3.6),
    ("On this point, Newton's gravity and special relativity simply could not both be right.", 2.8),
])

_scene("06", "Mercury's stubborn orbit", [
    ("There was also a puzzle in the sky. Mercury travels around the Sun on a stretched ellipse. But the ellipse itself slowly turns.", 3.2),
    ("Astronomers call this the precession of the perihelion, the orbit's closest point to the Sun.", 2.8),
    ("Newton's law explained most of the turning, as tugs from the other planets. But a tiny part was left over: about forty-three arcseconds per century.", 3.2),
    ("That's a sliver of angle, about the width of a coin seen from more than a hundred meters away. Yet no one could make it go away.", 3.0),
    ("Einstein didn't just patch Newton's equation. He questioned the stage itself. In Newton's universe, space and time were absolute: a fixed stage, and one clock ticking the same everywhere.", 3.2),
    ("In Einstein's universe, space and time would be woven together, dynamic, and shaped by what they contain. Gravity would become geometry.", 3.6),
    ("To see how, we first need to understand what Einstein meant by spacetime.", 2.6),
])

# ---------------------------------------------------------------------------
# RELATIVITY
# Chapter 4 — Special relativity and four-dimensional spacetime
# ---------------------------------------------------------------------------

_scene("07", "Light is the same for everyone", [
    ("In classical physics, space tells you where something happens, and time tells you when. Time was supposed to flow at the same rate for everyone, everywhere.", 2.8),
    ("Then came light. Imagine two observers: one standing on Earth, the other racing past in a spaceship at enormous speed. Both measure the same beam of light.", 3.2),
    ("They get exactly the same speed. Always. Experiments confirm it again and again.", 3.0),
    ("If the speed of light is the same for everyone, something else has to give. Distances and time intervals must depend on how you move.", 3.0),
    ("Watch a light clock: a pulse bouncing between two mirrors. On the moving ship, the pulse has to travel a longer, slanted path. Light can't go any faster, so each tick takes longer.", 4.0),
    ("That's time dilation. Delta t equals delta tau, over the square root of one minus v squared over c squared. At eighty percent of light speed, the moving clock ticks three seconds while the other ticks five.", 3.8),
    ("Lengths contract too, and observers even disagree about which events happen at the same time. The lesson isn't the formula. It's that time is not universal.", 3.2),
])

_scene("08", "Events and the interval", [
    ("In nineteen oh eight, Hermann Minkowski saw the geometry hiding in Einstein's theory. Space and time, he argued, form one four-dimensional whole.", 3.0),
    ("Think about meeting a friend. Knowing the place isn't enough. You also need the time. Every event needs four numbers: c t, x, y and z.", 3.4),
    ("In ordinary space, the distance between two nearby points comes from Pythagoras: d l squared equals d x squared, plus d y squared, plus d z squared.", 3.2),
    ("In flat spacetime, the interval becomes: d s squared equals minus c squared d t squared, plus d x squared, plus d y squared, plus d z squared.", 3.4),
    ("That minus sign is the whole story. Time is a dimension, but it doesn't behave like the others.", 3.0),
    ("Here's why it matters. Take two events, five seconds and three light-seconds apart. A ship moving at sixty percent of light speed sees them at the same place, just four seconds apart.", 4.0),
    ("They disagree about space. They disagree about time. But they agree on the interval. Everyone measures four.", 3.6),
])

_scene("09", "Worldlines", [
    ("Every object traces a path through spacetime. Physicists call it a worldline.", 2.8),
    ("Even sitting perfectly still, you are moving. Your worldline runs straight up the time axis, one second per second.", 3.2),
    ("Your whole life, from your first breath to this moment, is one stretch of that line.", 3.2),
    ("Move, and your worldline tilts. Light's worldline tilts the most of all. The light leaving an event forms a cone.", 3.4),
    ("Nothing with mass can leave its light cone. The cone holds every future event you could ever influence.", 3.2),
    ("A planet, an electron, a star, a photon: all of them draw worldlines. In flat spacetime, free objects draw straight ones.", 3.0),
    ("But what happens to those lines when matter changes the geometry they run through? Einstein's answer began with a falling elevator.", 2.8),
])

# ---------------------------------------------------------------------------
# Chapter 5 — The equivalence principle
# ---------------------------------------------------------------------------

_scene("10", "The happiest thought", [
    ("In nineteen oh seven, Einstein had what he later called the happiest thought of his life. A person falling freely does not feel their own weight.", 3.0),
    ("Imagine you're inside a closed elevator. Normally, you feel the floor pressing up on your feet.", 2.8),
    ("Now the elevator falls freely. You float. Let go of an apple, and it floats beside you. For a short time, in a small room, it feels just like drifting in deep space. Yet the Earth's gravity hasn't gone anywhere.", 3.8),
    ("Now take a spaceship, far from any planet or star. At first, you float. Then the engines fire, accelerating the ship at nine point eight one meters per second squared.", 3.2),
    ("The floor pushes on your feet. Release the apple, and the floor rushes up to meet it. It looks exactly like falling on Earth.", 3.6),
    ("Inside a small enough lab, no experiment can tell these two situations apart. That's the equivalence principle.", 3.4),
])

_scene("11", "What you actually feel", [
    ("Look at the astronauts on the International Space Station. They float. But up there, gravity is still about ninety percent as strong as on the ground.", 3.2),
    ("They float because the station, the astronauts and everything inside are falling together, all the way around the Earth.", 3.4),
    ("Now carry an accelerometer, a device that measures acceleration. Standing on the ground, it reads about nine point eight one meters per second squared.", 3.0),
    ("Falling freely, it reads zero. In orbit, zero. In a ship firing its engines, it reads a value again.", 3.4),
    ("So what are you really feeling when you stand? The ground. Atoms in the floor push electrically on the atoms in your feet, and stop you from falling freely.", 3.2),
    ("In Einstein's picture, the ground is pushing you off your natural path through spacetime. The feeling of weight is the feeling of being prevented from falling.", 3.8),
])

_scene("12", "Tides", [
    ("So can free fall make gravity disappear completely? Not quite.", 2.8),
    ("Drop two balls side by side, high above the Earth. Each falls toward the Earth's center, so as they fall, they drift closer together.", 3.6),
    ("Stack them one above the other instead, and the lower ball feels slightly stronger gravity. They drift apart.", 3.4),
    ("These differences are tidal effects. A falling lab cancels the average pull, but a precise enough experiment inside it still sees the tides.", 3.2),
    ("Free fall removes the uniform part of gravity. It cannot remove the tides. And the tides are the signature of real spacetime curvature.", 3.6),
    ("If gravity can be switched off locally just by falling, maybe it isn't an ordinary force at all. Maybe it is a property of geometry itself.", 3.2),
])

# ---------------------------------------------------------------------------
# GEOMETRY
# Chapter 6 — What does curved spacetime actually mean?
# ---------------------------------------------------------------------------

_scene("13", "The flat creatures' triangle", [
    ("So what does it actually mean for geometry to be curved? Geometry is the study of distances, angles and directions.", 2.8),
    ("In school, we learn its rules. Parallel lines never meet. A triangle's angles add up to one hundred eighty degrees. A circle's circumference is two pi r.", 3.4),
    ("But those rules describe flat geometry. They aren't true of every possible space.", 2.8),
    ("Imagine flat creatures living on a huge sphere. They can move in any direction along the surface, but never up off it. How could they find out that their world is curved?", 3.2),
    ("They don't need to see it from outside. They can draw a triangle. Start at the north pole. Walk south to the equator. Turn ninety degrees. Walk a quarter of the way around. Turn again, and walk back to the pole.", 4.4),
    ("Every corner is ninety degrees. Ninety plus ninety plus ninety: two hundred seventy degrees. Impossible on a flat surface.", 3.8),
    ("The creatures discovered curvature entirely from measurements made inside their own world.", 3.0),
])

_scene("14", "Three kinds of geometry", [
    ("Circles reveal it too. On the sphere, walk a fixed distance r from the pole in every direction, and measure all the way around.", 3.4),
    ("The circumference comes out less than two pi r. Take the equator, measured from the pole: only about sixty-four percent of two pi r.", 3.6),
    ("That's positive curvature: triangles with more than one hundred eighty degrees, circles smaller than two pi r.", 3.0),
    ("On a saddle, the opposite happens. Triangles have less than one hundred eighty degrees, and circles are longer than two pi r. That's negative curvature.", 3.4),
    ("And on a flat plane, the school rules hold exactly. Zero curvature.", 2.8),
    ("These are two-dimensional examples. Curvature in four-dimensional spacetime is richer, but the idea is the same: geometry that departs from flat.", 3.2),
])

_scene("15", "Bent, or truly curved?", [
    ("But careful. Not everything that looks curved really is.", 2.8),
    ("Take a flat sheet of paper with a triangle drawn on it, and roll it into a cylinder, without stretching or tearing.", 3.6),
    ("From the outside, it looks curved. But on the paper, every distance and every angle is unchanged. The triangle still adds up to one hundred eighty degrees.", 3.6),
    ("That's extrinsic curvature: bending relative to a space outside. The sphere is different. You can't flatten it without stretching. That's intrinsic curvature.", 3.4),
    ("Einstein's theory is about intrinsic curvature. Spacetime doesn't need to bend into some mysterious fifth dimension. The curvature shows up in measurements made within it.", 3.6),
])

_scene("16", "The rubber sheet", [
    ("You've probably seen gravity explained with a heavy ball on a stretched rubber sheet. Smaller balls roll toward the dip.", 3.2),
    ("It's a helpful first picture. But it has real problems.", 2.8),
    ("First, the ball dents the sheet only because Earth's gravity pulls it down. It uses gravity to explain gravity.", 3.2),
    ("Second, it shows only two dimensions of space. Third, it leaves out time, and for everyday gravity, time turns out to be the most important part.", 3.4),
    ("And fourth, it suggests spacetime must bend down into another dimension. General relativity needs no such thing.", 3.2),
    ("Real spacetime curvature is a measurable change in the relationships between events: distances, durations, and the paths of falling things.", 3.6),
])

_scene("17", "The metric", [
    ("To describe that precisely, go back to the interval. In flat spacetime, d s squared equals minus c squared d t squared, plus d x squared, plus d y squared, plus d z squared.", 3.0),
    ("In general, it becomes: d s squared equals g mu nu, d x mu, d x nu. The quantity g mu nu is the metric tensor.", 3.4),
    ("Forget tensor algebra. Think of the metric as the universe's local measuring kit: at every event, a ruler and a clock.", 3.2),
    ("It tells you how far apart nearby points are, how much time passes along a worldline, and which directions light can travel.", 3.2),
    ("Near a mass, the metric changes from place to place. Rulers and clocks there no longer agree with distant ones.", 3.6),
    ("One caution. Changing numbers alone don't prove curvature. Even a flat sheet, described in circular coordinates, has a metric that varies.", 3.2),
    ("Einstein's great challenge was to find how matter and energy decide this geometry. And if the geometry changes, the natural paths of objects must change too.", 2.8),
])

# ---------------------------------------------------------------------------
# Chapter 7 — Geodesics: the true nature of falling and orbiting
# ---------------------------------------------------------------------------

_scene("18", "The straightest path", [
    ("In flat space, an object with no force on it moves in a straight line at constant speed. But what does straight mean in a curved geometry?", 3.0),
    ("Fly from London to Tokyo. The shortest route along the Earth's surface follows part of a great circle.", 3.4),
    ("On a Mercator map, that route looks curved. But on the globe itself, it's the straightest path there is.", 3.6),
    ("Measured on the globe, the great-circle route is about nine thousand six hundred kilometers. The straight line on the Mercator map would be about eleven thousand three hundred.", 3.2),
    ("The straightest possible paths through a geometry are called geodesics.", 2.8),
    ("In general relativity, a freely falling object follows a timelike geodesic through spacetime. Light follows a different kind, called a null geodesic.", 3.4),
])

_scene("19", "An orbit in spacetime", [
    ("Now look at the Earth's orbit. Newton says the Sun pulls the Earth with a force, so its path curves.", 2.8),
    ("Einstein says something different. The Sun's mass-energy shapes the geometry around it, and the Earth simply moves through that geometry, falling freely.", 3.2),
    ("Add time as a direction, and the Earth's orbit becomes a helix: a spiral winding up through spacetime, around the Sun's own worldline.", 4.0),
    ("Drawn to scale, that helix is astonishingly stretched. Each loop is about seventeen light-minutes across, but one light-year long. More than thirty thousand times longer than it is wide.", 3.6),
    ("In spacetime, the Earth's path is very nearly straight. The gentle curvature around the Sun is enough to bring it back every year.", 3.6),
    ("For the solar system, both theories predict nearly the same motion. But the pictures are completely different. For Newton: mass, force, acceleration. For Einstein: matter and energy, geometry, geodesic motion.", 3.4),
])

_scene("20", "The geodesic equation", [
    ("Here is the equation of a geodesic. d two x mu by d tau squared, plus Gamma mu alpha beta, d x alpha by d tau, d x beta by d tau, equals zero.", 3.4),
    ("x mu are the object's spacetime coordinates. Tau is the time on the object's own clock. And d x by d tau is its four-velocity.", 3.4),
    ("Gamma is the connection. It's built from the metric and how it changes from place to place, and it tells you how directions are compared from one point to the next.", 3.2),
    ("Without Gamma, the equation says: no acceleration, a straight line. With it, the geometry itself bends the path.", 3.2),
    ("Notice what's missing. No force on the falling object. Not even its mass. Just geometry and motion.", 3.4),
])

_scene("21", "Light and tides in curved spacetime", [
    ("That's also why gravity bends light. Light has no rest mass, but it travels through spacetime like everything else.", 3.0),
    ("When spacetime is curved, light's natural path curves too. Locally, it always moves at c. But seen from far away, its trajectory bends.", 3.4),
    ("That bending gives us gravitational lenses, and the brilliant rings of light around black holes.", 3.0),
    ("Now picture two spacecraft coasting side by side, engines off. In flat spacetime, their separation stays the same forever.", 3.2),
    ("In curved spacetime, it changes. They drift together or apart, though neither one feels any force. This is geodesic deviation.", 3.4),
    ("Mathematically, it's governed by the Riemann curvature tensor. It ties the tides we met earlier directly to spacetime curvature. Tides are curvature you can measure.", 3.6),
])

# ---------------------------------------------------------------------------
# Chapter 8 — How gravity changes time
# ---------------------------------------------------------------------------

_scene("22", "The mountain clock", [
    ("So far, we've talked about the geometry of motion. But the strangest part of Einstein's theory is what gravity does to time.", 2.8),
    ("Take two perfectly identical atomic clocks. Put one at sea level, and the other on top of a mountain.", 3.0),
    ("Wait, then bring them together. The mountain clock has ticked slightly more. For a mountain three thousand meters high, about twenty-eight billionths of a second more each day.", 3.4),
    ("Gravity didn't damage the lower clock or slow its parts. Both clocks worked perfectly. They lived through genuinely different amounts of time.", 3.4),
    ("In twenty ten, clocks at the National Institute of Standards and Technology measured this difference over a height change of just thirty-three centimeters.", 3.2),
    ("Time itself runs differently at different heights in a gravitational field.", 3.4),
])

_scene("23", "Light climbing out of gravity", [
    ("Why? Go back to the accelerating spaceship. Send a pulse of light from the floor up to the ceiling.", 2.8),
    ("While the light travels, the ceiling picks up speed, moving away from it. So the person at the top receives the light at a lower frequency than it was sent. It's a Doppler shift.", 3.6),
    ("By the equivalence principle, the same must happen in gravity. Light climbing out of a gravitational field arrives with a lower frequency. That's gravitational redshift.", 3.4),
    ("Now treat each wave crest as the tick of a clock. If fewer crests per second arrive at the top, then seen from above, the clock below is running slow.", 3.4),
    ("In nineteen fifty-nine, Robert Pound and Glen Rebka sent gamma rays up a tower at Harvard, about twenty-two meters tall. The shift was about two and a half parts in a million billion. And it matched Einstein's prediction.", 3.6),
])

_scene("24", "Clocks near a mass", [
    ("For a clock hovering outside a spherical, non-rotating mass, Karl Schwarzschild's solution gives the exact rate. d tau equals d t, times the square root of one minus two G M over r c squared.", 3.2),
    ("d tau is the time on the local clock. d t is the time on a clock far away. M is the mass, and r is the distance from its center.", 3.2),
    ("On the Earth's surface, clocks run slow by less than a billionth. At the surface of a neutron star, a clock ticks at only about eighty percent of the far-away rate.", 3.4),
    ("Near the horizon of a black hole, a hovering clock slows dramatically compared with a distant one.", 3.4),
    ("But someone falling freely across the horizon of a large, quiet black hole need not notice anything special there. Their own clock ticks normally. The hovering-clock formula simply doesn't describe them.", 3.4),
])

_scene("25", "Time makes things fall", [
    ("Now for one of the deepest connections in the whole theory. Could warped time explain why things fall?", 3.0),
    ("In weak gravity, the time part of the metric is g zero zero, approximately minus, one plus two Phi over c squared. Phi is Newton's gravitational potential.", 3.4),
    ("Work out how slow objects move in that geometry, and out comes a equals minus the gradient of Phi. Newton's gravity, in this limit.", 3.4),
    ("Here's the intuition. Between nearby fixed events, a freely falling object locally maximizes the time on its own clock. Climbing higher gains time, because clocks run faster up there. Moving fast loses time. The best trade-off is a parabola: the arc of a thrown ball.", 4.4),
    ("So for everyday objects, moving slowly in weak gravity, the warping of time does most of the work.", 3.4),
    ("But not all of it. Light bending, for example, needs the warping of space as well.", 3.0),
    ("Time is not a universal background. It is part of the geometry. And now we can ask the central question. What creates this curvature?", 3.2),
])

# ---------------------------------------------------------------------------
# FIELD EQUATIONS
# Chapter 9 — How matter and energy curve spacetime
# ---------------------------------------------------------------------------

_scene("26", "Mass is energy", [
    ("In Newton's theory, mass is the source of gravity. Einstein found that the source is something richer.", 2.8),
    ("Take a hydrogen atom: a proton and an electron, bound together. The atom weighs slightly less than its two parts apart, because binding them released energy.", 3.4),
    ("The difference is tiny, about one part in seventy million. But it's real, and the most famous equation in physics explains it. E equals m c squared.", 3.4),
    ("Go deeper, and it's even more striking. Most of a proton's mass doesn't come from the masses of the quarks inside it. It comes from the energy of the fields that bind them.", 3.2),
    ("Mass is a form of energy. And in general relativity, gravity doesn't come from the amount of stuff. It comes from energy, momentum, pressure and stress.", 3.6),
])

_scene("27", "Heat and light have weight", [
    ("Does heat produce gravity? Take two identical sealed boxes of gas, one cold, one hot.", 2.8),
    ("The hot gas holds more thermal energy. Add an energy delta E, and the box's mass grows by delta M equals delta E over c squared.", 3.4),
    ("Add a million joules, and the box gains about one point one times ten to the minus eleven kilograms. Far too little to weigh, but real. Heat gravitates.", 3.4),
    ("What about light? A photon has no rest mass, but it carries energy, E equals h f, and momentum.", 3.0),
    ("Fill a perfectly mirrored box with light, and it is heavier than the same box empty. Light doesn't just feel curvature. It helps create it.", 3.6),
])

_scene("28", "Pressure pulls", [
    ("Now something even stranger. Pressure also acts as a source of gravity.", 3.0),
    ("In everyday objects, its effect is negligible. But inside a neutron star, matter is squeezed so hard that the pressure becomes enormous.", 3.2),
    ("That pressure holds the star up against collapse. But pressure also adds to the source of gravity, and so to the very pull it is fighting.", 3.4),
    ("In a simple model of a neutron star with uniform density, the pressure at the center adds about forty percent to the source of gravity there.", 3.4),
    ("Squeeze such a star further, and the pressure it needs runs away to infinity. Beyond that limit, this model has no static star.", 3.6),
    ("Energy, radiation, momentum and pressure. Einstein's theory counts them all.", 2.8),
])

_scene("29", "The stress-energy tensor", [
    ("Mass alone can't describe all that. Einstein needed one object that captures everything spacetime contains.", 2.8),
    ("It's called the stress-energy tensor, T mu nu. In four dimensions, it's a four-by-four grid of numbers.", 3.2),
    ("The top corner is the energy density: the energy stored in each bit of volume.", 3.0),
    ("Along the top row and the first column: the flow of energy, and the density of momentum.", 3.0),
    ("Down the diagonal: pressures, pushing in each direction. And off the diagonal: shear stresses, the sideways forces that twist and drag.", 3.4),
    ("For a perfect fluid at rest, it simplifies beautifully. Energy density in the corner, the same pressure three times down the diagonal, and zeros everywhere else.", 3.6),
])

_scene("30", "A conversation", [
    ("So how does matter actually talk to spacetime? It doesn't push it down into another dimension.", 3.0),
    ("Instead, the contents of the universe and its geometry are tied together by a physical law.", 3.0),
    ("Change how energy and momentum are arranged, and you change the conditions on the geometry.", 2.8),
    ("When matter moves, the geometry evolves. And the evolving geometry guides how matter moves next. A continuous conversation.", 3.6),
    ("A star collapses. Two black holes spiral together. The universe expands. Each time, matter moves and the geometry answers.", 3.4),
    ("And news of each change spreads outward at the speed of light, not instantly.", 3.2),
    ("In November nineteen fifteen, after years of struggle, Einstein found the equations that make this conversation precise.", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 10 — Decoding Einstein's field equations
# ---------------------------------------------------------------------------

_scene("31", "The field equations", [
    ("Here they are: Einstein's field equations. G mu nu plus Lambda g mu nu, equals eight pi G over c to the fourth, times T mu nu.", 3.6),
    ("On the left: geometry. The shape of space and time.", 3.0),
    ("On the right: energy, momentum, pressure and stress. The contents of spacetime.", 3.0),
    ("Einstein discovered that these two descriptions of reality aren't independent. They are bound together.", 3.4),
    ("The little indices, mu and nu, each run over the four directions of spacetime. So this is really ten separate equations, woven together.", 3.2),
    ("As the physicist John Wheeler put it: spacetime tells matter how to move, and matter tells spacetime how to curve.", 3.6),
])

_scene("32", "Inside the equation", [
    ("The Einstein tensor is G mu nu equals R mu nu, minus one half R g mu nu. So the full equation reads like this.", 3.2),
    ("g mu nu is the metric: our rulers and clocks. R mu nu is the Ricci curvature: it tells how a small ball of falling particles starts to shrink or grow.", 3.4),
    ("R is the Ricci scalar, a single number distilled from it. Lambda is the cosmological constant. T mu nu is the energy, momentum and stress. And eight pi G over c to the fourth couples them.", 3.4),
    ("You don't need to calculate any of these. Just follow the chain.", 2.6),
    ("Start with the metric. How it changes gives the connection, Gamma. That gives the Riemann tensor, the full curvature. Distill that into Ricci and R. Combine them into Einstein's tensor, and set it equal to the matter.", 4.2),
    ("Physicists then work backwards: given the matter and the starting conditions, find the metric that fits.", 3.0),
])

_scene("33", "Why so weak? And Lambda", [
    ("Look at the coupling: kappa equals eight pi G over c to the fourth. Put in the numbers, and it's about two point one times ten to the minus forty-three, in meters per joule.", 3.4),
    ("That's why ordinary amounts of energy curve spacetime so slightly, and why it takes stars, black holes and galaxies to show it dramatically.", 3.2),
    ("One caution: that number depends on our units. By itself, it isn't the full story of why gravity is so weak compared with the other forces.", 3.0),
    ("Then there's Lambda. Einstein added the cosmological constant in nineteen seventeen, while building models of the whole universe.", 3.0),
    ("Today, a positive cosmological constant is the simplest explanation for the accelerating expansion of the universe. It's closely tied to what physicists call dark energy. Even empty space can have gravitational properties.", 3.6),
])

_scene("34", "Newton returns", [
    ("A new theory has to explain why the old one worked so well.", 2.6),
    ("Make gravity weak, let matter move slowly, and ignore pressure. Einstein's equations then shrink to one line: del squared Phi equals four pi G rho. Poisson's equation for gravity.", 3.6),
    ("Outside a spherical mass, its solution is Phi equals minus G M over r.", 3.0),
    ("And the acceleration, minus the gradient of Phi, is a equals G M over r squared. Newton's inverse-square law, recovered.", 3.6),
    ("And the rest of Einstein's equations? Around the Sun, they add tiny corrections: an extra turn in Mercury's orbit, and the full bending of starlight.", 3.0),
    ("Einstein didn't destroy Newton's theory. He found the deeper theory inside which Newton's is an excellent approximation.", 3.4),
])

_scene("35", "Empty space can be curved", [
    ("Now one of the field equations' biggest surprises. Outside a star, there's no matter at all. T mu nu equals zero.", 3.0),
    ("Ignore Lambda, and the equations become R mu nu equals zero. So is the space around the star flat? No.", 3.4),
    ("Ricci curvature is only part of the full Riemann curvature. Inside matter, a ball of falling particles shrinks. In empty space, its volume at first stays the same, but it is stretched one way and squeezed the others. That remaining part is Weyl curvature.", 4.2),
    ("It's why the empty space around stars and black holes is curved. And it's how gravitational waves can cross empty space.", 3.4),
    ("So how does matter actually curve spacetime? General relativity tells us precisely how stress-energy couples to geometry. The equations even follow from a deeper rule, the principle of stationary action.", 3.4),
    ("But whether spacetime comes from something more fundamental, some quantum mechanism underneath, is still an open question. The theory is not a picture of matter pressing on a fabric. It's a law connecting contents and geometry.", 3.4),
])

# ---------------------------------------------------------------------------
# EVIDENCE AND MYSTERIES
# Chapter 11 — Experimental evidence for curved spacetime
# ---------------------------------------------------------------------------

_scene("36", "Mercury, solved", [
    ("Elegant mathematics isn't enough. How do we know Einstein was right? Start where he did: with Mercury.", 2.8),
    ("General relativity adds an extra turn to the orbit each time around: delta phi equals six pi G M, over a, times one minus e squared, times c squared.", 3.4),
    ("a is the orbit's semi-major axis, and e its eccentricity. For Mercury, it adds up to about forty-three arcseconds per century.", 3.2),
    ("Exactly the leftover that Newton couldn't explain. It was one of the theory's earliest successes.", 3.6),
    ("Einstein later wrote that when his calculation gave the right answer, he was beside himself with joy for days.", 3.0),
])

_scene("37", "Starlight and lenses", [
    ("Einstein also predicted that light passing the Sun would be deflected. The angle is alpha equals four G M over b c squared, where b is how closely the light passes.", 3.2),
    ("For starlight grazing the Sun's edge, that's about one point seven five arcseconds.", 3.0),
    ("During the total solar eclipse of May twenty-ninth, nineteen nineteen, astronomers photographed stars beside the darkened Sun. They had shifted, supporting Einstein. Those early measurements were rough. Modern ones agree precisely.", 3.4),
    ("Today, astronomers see gravitational lensing all over the sky. Massive galaxies and clusters create multiple images, stretched arcs, complete Einstein rings, and magnified views of extremely distant galaxies.", 3.6),
    ("The universe becomes a giant telescope. Lensing even maps dark matter we can't otherwise see.", 3.2),
])

_scene("38", "Relativity in your pocket", [
    ("Relativity isn't only for eclipses and galaxies. Every time you use satellite navigation, you're relying on Einstein.", 2.8),
    ("GPS satellites carry extremely precise atomic clocks. Two relativistic effects change their rates.", 2.8),
    ("They circle about twenty thousand kilometers up, and their clocks are deliberately set to tick slightly slow before launch, to cancel what relativity adds.", 3.0),
    ("Their speed slows them by about seven microseconds a day. That's special relativity.", 3.0),
    ("But they orbit high up, where gravity is weaker, so they gain about forty-six microseconds a day. That's general relativity.", 3.2),
    ("Net: about thirty-eight microseconds fast, every day. In that time, light travels more than eleven kilometers. Ignore relativity, and position errors would build up by kilometers every day.", 3.6),
])

_scene("39", "Ripples in spacetime", [
    ("Einstein's theory also predicts that geometry can ripple. When massive objects orbit each other, they send out waves in spacetime itself, traveling at the speed of light: gravitational waves.", 3.2),
    ("On September fourteenth, twenty fifteen, the LIGO detectors caught one for the first time, from two black holes merging more than a billion light-years away. The discovery was announced on February eleventh, twenty sixteen.", 3.6),
    ("As a wave passes, it stretches the distance between freely falling test masses one way, and squeezes it the other, back and forth.", 3.6),
    ("LIGO's four-kilometer arms changed length by just a few thousandths of the width of a proton.", 3.2),
    ("Spacetime is not a rigid background. Its geometry is alive. It can evolve, oscillate, and carry energy across the universe.", 3.6),
])

# ---------------------------------------------------------------------------
# Chapter 12 — The mystery of quantum spacetime
# ---------------------------------------------------------------------------

_scene("40", "Two great theories", [
    ("Einstein's theory has passed more than a century of tests. Yet it may not be the final word.", 2.8),
    ("Modern physics rests on two great foundations. General relativity describes gravity, with a geometry that bends and evolves. Quantum theory describes particles and fields, with superposition and fluctuation, usually on a fixed spacetime stage.", 3.4),
    ("Both work brilliantly in their own domains. But joining them into one tested theory remains one of the greatest challenges in physics.", 3.0),
    ("Here's the problem in a single picture. Put a particle into a quantum superposition of two places at once.", 3.2),
    ("Matter shapes geometry. So which geometry goes with this particle? Should spacetime itself be in a superposition? Can geometry fluctuate?", 3.8),
])

_scene("41", "The Planck scale", [
    ("There's a second clue. Under extreme conditions, general relativity predicts that collapse produces singularities, where its own description breaks down. Quantum effects should take over there, but we don't yet have a tested theory for it.", 3.2),
    ("Combine the constants of gravity, quantum mechanics and relativity, G, h bar and c, and you get a length. The Planck length: the square root of h bar G over c cubed. About one point six times ten to the minus thirty-five meters.", 3.6),
    ("Near that scale, quantum gravity is expected to matter. But is space made of tiny pieces? Is there a smallest length? We don't know. The Planck length is not proof that space is grainy.", 3.4),
    ("Physicists are exploring several paths. String theory, where gravity emerges from tiny vibrating strings. Loop quantum gravity, where area and volume come in discrete steps. Emergent spacetime, where geometry grows out of quantum information. And effective theories, which treat gravity quantum mechanically at low energies.", 3.8),
    ("None is yet confirmed by experiment. Perhaps what Einstein called spacetime is not the deepest layer of reality.", 3.4),
])

_scene("42", "What spacetime really is", [
    ("For centuries, gravity was an invisible force connecting distant objects. Newton found its laws.", 2.8),
    ("Einstein found something far stranger. Space and time are not just the background of the universe. They take part in it.", 3.2),
    ("Matter and energy shape geometry. Geometry guides motion. And motion rearranges matter and energy once again.", 3.6),
    ("Every falling apple, every orbit, every bending beam of light and every merging black hole reveals this relationship. Even the passage of your own time depends on it.", 3.4),
    ("Yet one mystery remains. If the matter shaping spacetime obeys quantum mechanics, must spacetime itself obey it too? Is space infinitely divisible? Or does the familiar structure of reality break down at some unimaginably small scale?", 3.6),
    ("To find out, we will have to travel down to the Planck length. And there, perhaps, we will discover that spacetime is not quite what we thought it was.", 5.4),
])

_scene("43", "Stay curious", [
    ("Thanks for watching. Stay curious.", 15.0),
])


# Public recording/render scenes combine related shots. The original shot-level
# cues remain available to the animation and number checks; no beat is discarded.
from scene_structure import GROUPS  # noqa: E402

SEGMENT_SCRIPT, SEGMENT_TITLES = SCRIPT, TITLES
SEGMENT_HOLDS, SEGMENT_DURATIONS = HOLDS, DURATIONS
SCRIPT, TITLES, HOLDS, DURATIONS, SEGMENT_OFFSETS = {}, {}, {}, {}, {}
for _group, _definition in GROUPS.items():
    _offset, _beats, _holds = 0.0, [], []
    for _segment in _definition["segments"]:
        SEGMENT_OFFSETS[_segment] = (_group, round(_offset, 1), len(_beats))
        _beats.extend((round(_offset + _t, 1), _line) for _t, _line in SEGMENT_SCRIPT[_segment])
        _holds.extend(SEGMENT_HOLDS[_segment])
        _offset += SEGMENT_DURATIONS[_segment]
    SCRIPT[_group], HOLDS[_group] = _beats, _holds
    TITLES[_group] = _definition["title"]
    DURATIONS[_group] = round(_offset, 1)
