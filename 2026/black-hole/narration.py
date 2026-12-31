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
``python -m utils.bh_data`` — change a value in ``utils/physics_models.py``
and the check names the line that no longer agrees.

Spelling for the cloned voice: numbers and years are written out in words,
symbols as they are read aloud ("r s equals two G M over c squared").
"""

from __future__ import annotations

import re

PACE = 2.75           # words per second used to size each beat's window
TRANSITION = 0.55     # closing fade of every scene, seconds
# Holds are written as intended visual pauses; this one factor tunes the
# whole film toward the brief's 42 minutes and 140-150 words per finished minute.
HOLD_SCALE = 0.46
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
# ACT I — Understanding gravity
# Chapter 1 — The darkest mystery in the universe
# ---------------------------------------------------------------------------

_scene("01", "Nothing escapes", [
    ("Imagine a place in the universe that nothing can leave.", 2.8),
    ("Not a spacecraft. Not a particle. Not even light, the fastest thing there is.", 3.0),
    ("Cross its edge, and there is no way back. Not with any rocket, any amount of fuel, or any trick of engineering.", 2.6),
    ("A place where two identical clocks, side by side at the start, end up disagreeing about how much time has passed.", 2.8),
    ("Where space and time are bent so far that every possible future points inward.", 3.0),
    ("We call these places black holes.", 3.2),
    ("But a black hole is not just a very dark star. It is not a cosmic vacuum cleaner. And it is much more than an object with very strong gravity.", 2.6),
    ("It is a place where the shape of spacetime itself has changed.", 3.4),
])

_scene("02", "Four pillars, one mystery", [
    ("And they are real. At the center of our own galaxy sits an invisible object about four million times the mass of the Sun.", 2.8),
    ("Elsewhere, black holes weigh billions of Suns. And when two of them collide, they shake spacetime itself, sending ripples across the universe.", 3.2),
    ("Yet their deepest secrets stay hidden. What happens to time near a black hole? Why can't light escape? What happens after you cross the edge? And can a black hole destroy information itself?", 3.0),
    ("For more than a century, these questions have pulled in some of the sharpest minds in physics. Einstein gave us curved spacetime. Schwarzschild found the black hole hiding in his equations. Penrose showed that singularities are hard to avoid. And Hawking found that black holes may not be completely black.", 2.6),
    ("Their work tied together four great pillars of physics: gravity, quantum mechanics, thermodynamics and information. Where those pillars meet sits a mystery we still haven't solved.", 3.0),
    ("What is a black hole, really?", 4.6),
    ("To find out, we have to start with something that seems completely familiar. Gravity.", 2.6),
])

# ---------------------------------------------------------------------------
# Chapter 2 — From Newton's gravity to Einstein's spacetime
# ---------------------------------------------------------------------------

_scene("03", "Newton's invisible force", [
    ("For centuries, gravity was a force. An invisible pull between things.", 2.2),
    ("In sixteen eighty-seven, Isaac Newton wrote down how it works. Every mass attracts every other mass. The pull grows with the masses, and weakens with the square of the distance between them.", 2.6),
    ("F equals G M m over r squared. Double the distance, and the pull drops to a quarter.", 3.2),
    ("That one line explains falling apples, the Moon's orbit, and the paths of the planets around the Sun. It was so good that in eighteen forty-six, astronomers used it to predict a new planet, Neptune, before it was recognized as a planet.", 3.2),
    ("But it hides a strange question. The Sun is about one hundred fifty million kilometers away. How does it reach across all that empty space and tug on the Earth?", 2.8),
    ("What actually carries the pull? Newton himself found that deeply uncomfortable.", 2.6),
])

_scene("04", "The falling elevator", [
    ("More than two centuries later, Albert Einstein found a way in, through a surprisingly simple thought.", 2.0),
    ("Imagine you're in a closed elevator, and the cable snaps. You and everything around you fall together. Let go of an apple, and it floats beside you.", 3.4),
    ("Now put the same elevator far out in space, away from every planet and star. Again, you float.", 3.0),
    ("From the inside, you can't tell the difference. Falling freely feels exactly like no gravity at all.", 2.6),
    ("And the reverse works too. Fire a rocket under that elevator, and the apple drops to the floor, just as it would on Earth.", 3.0),
    ("Locally, gravity and acceleration can't be told apart. This is the equivalence principle. Einstein later called it the happiest thought of his life, and it was his doorway to a new theory.", 2.8),
])

_scene("05", "Gravity is geometry", [
    ("In nineteen fifteen, Einstein completed general relativity. Its central idea is startling. Space and time are not a fixed stage. They are woven together into one four-dimensional fabric: spacetime.", 2.8),
    ("Matter and energy bend spacetime. And bent spacetime tells matter how to move.", 3.4),
    ("The Earth isn't being yanked by a force. It follows the straightest possible path through curved spacetime. These paths are called geodesics.", 3.4),
    ("One warning about this picture. The stretched sheet is only an analogy. Real curvature lives in four dimensions, and much of what makes an apple fall is the warping of time.", 2.6),
    ("Even light follows the curves. A photon has no mass, yet its path bends as it passes a star. In nineteen nineteen, astronomers photographed stars beside the eclipsed Sun, shifted just as Einstein predicted. He became famous almost overnight.", 3.2),
    ("Einstein wrote it all in his field equations. On the left, the geometry of spacetime. On the right, the energy, momentum, pressure and stress that bend it.", 3.4),
    ("Spacetime is not rigid. It responds to what it contains.", 2.4),
])

_scene("06", "Squeezing a star", [
    ("Now take two stars with the same mass, but very different sizes.", 2.4),
    ("At the same distance outside these idealized spherical stars, gravity is the same. Their external geometry depends on mass, not size.", 3.0),
    ("But near the small one, you can get much closer to all that mass. The curvature near its surface becomes far more extreme.", 3.0),
    ("Keep squeezing. The star gets smaller and denser, and the well gets deeper.", 3.6),
    ("Eventually its radius approaches a critical size. And there, something extraordinary happens. Spacetime grows a boundary that nothing can cross outward.", 3.6),
    ("That possibility was hiding in Einstein's equations almost from the moment they were written.", 2.2),
])

# ---------------------------------------------------------------------------
# Chapter 3 — The birth of the black hole concept
# ---------------------------------------------------------------------------

_scene("07", "Dark stars", [
    ("The idea of a star that traps light is older than relativity.", 2.0),
    ("Throw a ball upward, and it falls back. Throw it faster, and it climbs higher. Throw it fast enough, and it never comes back. That speed is the escape velocity.", 3.4),
    ("v e equals the square root of two G M over R. More mass, or a smaller radius, means a higher escape speed.", 3.0),
    ("From the Earth, it's about eleven kilometers per second. From the surface of the Sun, about six hundred eighteen.", 2.6),
    ("In seventeen eighty-three, the English clergyman and natural philosopher John Michell asked a daring question. What if a star were so massive and compact that its escape speed was greater than the speed of light?", 2.6),
    ("If light were made of particles slowed by gravity, as many believed then, that light could never get away. The star would be dark.", 3.0),
    ("Pierre-Simon Laplace independently reached a similar idea in seventeen ninety-six.", 2.0),
    ("But these dark stars weren't black holes. In Newton's picture, light could still climb partway up and fall back, and someone close by could see the star. A true black hole needed a new picture of space and time.", 2.6),
])

_scene("08", "From Schwarzschild to Wheeler", [
    ("In nineteen sixteen, Karl Schwarzschild was serving in the German army on the Russian front. In the middle of the war, he found the first exact solution of Einstein's equations.", 2.6),
    ("It described the spacetime around a single round, non-rotating mass. And hidden inside it was a special radius.", 2.6),
    ("r s equals two G M over c squared. Today we call it the Schwarzschild radius. He died only a few months later.", 3.2),
    ("For decades, physicists argued about what that radius meant. Was it just a mathematical curiosity? Could anything real ever be squeezed that small?", 2.6),
    ("In nineteen thirty-nine, Robert Oppenheimer and Hartland Snyder showed, in an idealized model, that a heavy enough star could keep collapsing, with nothing to stop it.", 3.0),
    ("In nineteen sixty-three, Roy Kerr found the solution for a spinning black hole, much closer to the real objects in the sky.", 2.4),
    ("In nineteen sixty-five, Roger Penrose proved that singularities form under very general conditions, not just in perfectly round collapses.", 2.6),
    ("And in nineteen sixty-seven, John Wheeler popularized a name for these objects. Black holes.", 3.0),
    ("A guess about invisible stars had become a new understanding of spacetime. But how does nature actually build one?", 2.4),
])

# ---------------------------------------------------------------------------
# ACT II — The anatomy of a black hole
# Chapter 4 — How black holes are formed
# ---------------------------------------------------------------------------

_scene("09", "A star's balancing act", [
    ("Every star lives in a tug of war with its own gravity.", 2.4),
    ("Gravity pulls every layer inward. Pressure from the hot gas below pushes back out.", 3.4),
    ("For most of a star's life, the two stay balanced. Physicists call it hydrostatic equilibrium. Our Sun has held this balance for about four and a half billion years.", 2.4),
    ("d P by d r equals minus G M of r, rho of r, over r squared. Pressure has to fall as you climb outward, just fast enough to hold up the weight above.", 3.4),
    ("In the core of a star like the Sun, fusion turns hydrogen into helium, releasing the energy that keeps the core hot and the pressure high.", 3.2),
    ("But no star has an infinite supply of fuel.", 2.6),
])

_scene("10", "The iron catastrophe", [
    ("In a massive star, when the hydrogen in the core runs out, helium starts to fuse. Then carbon. Neon. Oxygen. Silicon.", 3.6),
    ("Layer by layer, the star builds an onion of ever heavier elements, until an iron core forms at its heart. And each stage burns faster than the last. Hydrogen lasts millions of years. Silicon, about a day.", 3.2),
    ("And iron is a dead end. Its nuclei are among the most tightly bound in nature. Fusing them into anything heavier doesn't release energy. It costs energy.", 3.2),
    ("The iron core keeps growing, while the support beneath it fails. Electrons are squeezed into protons, making neutrons and neutrinos.", 3.2),
    ("Then, in less than a second, the core collapses.", 3.4),
    ("Under the right conditions, the collapse triggers one of the most powerful explosions in the universe: a supernova.", 3.8),
])

_scene("11", "What the collapse leaves behind", [
    ("What a dying star leaves behind depends on its mass.", 2.0),
    ("In lighter stars, the leftover core is held up by electrons that resist being squeezed together. That makes a white dwarf, about the size of the Earth.", 3.0),
    ("Heavier cores crush electrons and protons into neutrons. Neutron pressure and the strong nuclear force can hold up a neutron star: more mass than the Sun, packed into a ball the size of a city.", 3.2),
    ("But neutron stars have a weight limit too, the Tolman-Oppenheimer-Volkoff limit. It's probably somewhere around two to three solar masses. The exact value depends on how matter behaves at densities we can't recreate on Earth.", 2.8),
    ("Push past that limit, and no known pressure can stop the collapse. The core falls in until an event horizon forms. A black hole is born.", 4.0),
    ("Some massive stars may even skip the bright explosion and collapse almost silently.", 2.2),
    ("What matters isn't just how much mass you have. It's how tightly you pack it. Almost any mass has its own Schwarzschild radius. Even the Earth. Even you.", 3.2),
    ("Squeezing ordinary matter that small, of course, is a completely different challenge.", 2.2),
])

_scene("12", "A zoo of black holes", [
    ("And black holes come in an astonishing range of sizes.", 2.2),
    ("Stellar-mass black holes, from a few to roughly a hundred Suns, are born from collapsing stars and mergers.", 2.8),
    ("Intermediate-mass black holes, from hundreds to hundreds of thousands of Suns, may grow through repeated mergers.", 2.8),
    ("Supermassive black holes sit at the centers of most large galaxies, with up to billions of solar masses. How they grew so big, so early in cosmic history, is still an open question.", 3.0),
    ("And there may be primordial black holes, formed in the early universe before the first stars, if dense enough regions collapsed directly. None has been confirmed.", 2.8),
    ("Different origins. One defining feature. An event horizon. So what sets its size? And why does crossing it change everything?", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 5 — The Schwarzschild radius and the event horizon
# ---------------------------------------------------------------------------

_scene("13", "The radius of no return", [
    ("Let's ask a simple question, using Newton's formula for escape speed.", 1.8),
    ("At what radius would the escape speed equal the speed of light?", 2.6),
    ("Set v e equal to c. Square both sides: c squared equals two G M over R. Rearrange, and R equals two G M over c squared.", 4.0),
    ("Remarkably, that's exactly the Schwarzschild radius from Einstein's equations. But don't be fooled. The Newtonian argument gives the right radius, but it does not explain a causal horizon. That requires general relativity.", 2.6),
    ("So how small is it? Squeeze the whole Sun into a ball about three kilometers in radius, and it becomes a black hole. The Earth would have to shrink to about nine millimeters, the size of a marble.", 3.4),
    ("For Sagittarius A star, the radius is about twelve million kilometers. For M eighty-seven star, about nineteen billion kilometers, far wider than the orbit of Neptune.", 3.0),
    ("Notice the pattern. The radius grows in direct proportion to the mass. Double the mass, and you double the radius.", 2.8),
])

_scene("14", "The Schwarzschild metric", [
    ("But what makes that radius special? To see, we need the geometry itself.", 2.0),
    ("For a non-rotating, uncharged black hole, spacetime is described by the Schwarzschild metric. You don't need to memorize it. Watch what its pieces measure.", 3.2),
    ("It tells you how to measure intervals of time and distance around the mass. The first term is about clocks. The second, about rulers pointing toward the center. The third, about the angles around it.", 3.4),
    ("Far away, r s over r is tiny. Both factors approach one, and spacetime becomes the flat spacetime of special relativity.", 3.0),
    ("But at r equals r s, one factor goes to zero and the other blows up. At first glance, the equation seems to break at the horizon.", 3.2),
    ("It doesn't. That's a flaw in the coordinates, like the way lines of longitude crowd together at the North Pole. Nothing is wrong with the ground there.", 3.2),
    ("Switch to better coordinates, like Eddington-Finkelstein or Kruskal-Szekeres, and the horizon is perfectly smooth. It is not a solid surface. Not a wall of matter. It is a boundary in cause and effect.", 2.8),
])

_scene("15", "Light cones tip over", [
    ("Here's how to picture that boundary. At every event, light marks out a cone: every place you could possibly reach next.", 3.2),
    ("Far from the black hole, the cone stands upright. Light can head inward or outward.", 2.8),
    ("Closer in, drawn in coordinates that stay smooth across the horizon, the cones tilt toward the hole.", 3.4),
    ("At the horizon, light aimed straight outward can only hover in place, held on the boundary.", 3.4),
    ("Inside, the whole cone points inward. Even light aimed outward moves toward smaller r.", 3.4),
    ("Light hasn't slowed down. Every freely falling observer still measures it moving at c. It's that, inside, every future direction leads inward.", 3.0),
    ("Escaping would be like trying to travel into your own past. A black hole isn't defined by how hard it pulls. It's defined by which events can still send a signal to the outside universe, and which can't.", 3.2),
    ("And this geometry has another strange consequence. Time itself runs differently.", 2.4),
])

# ---------------------------------------------------------------------------
# Chapter 6 — Gravity and the slowing of time
# ---------------------------------------------------------------------------

_scene("16", "Clocks near a black hole", [
    ("One of Einstein's biggest surprises: time is not universal. Two identical clocks can measure different amounts of elapsed time, depending on how they move and where they are.", 2.6),
    ("Picture two observers. One stays far away, where gravity is weak. The other uses a powerful rocket to hover at a fixed distance from the black hole.", 3.4),
    ("For a clock hovering at radius r, d tau equals d t times the square root of one minus r s over r. Tau is the time on the hovering clock. t is the time on a clock far away.", 3.2),
    ("At ten Schwarzschild radii, the near clock runs at about ninety-five percent of the far clock's rate. At two, about seventy-one percent. At one point zero one, under ten percent.", 3.6),
    ("Hover at one point zero zero zero one Schwarzschild radii, and for every second on your clock, about one hundred seconds pass far away.", 3.6),
    ("Same clocks. Same physics. Different amounts of time.", 2.6),
])

_scene("17", "The astronaut who never arrives", [
    ("But there's a catch. Hovering gets harder the closer you get. The thrust you need grows without limit as you approach the horizon. No spacecraft can hover right on it.", 2.8),
    ("So let an astronaut fall freely instead, sending a flash of light at regular ticks of their own clock.", 3.2),
    ("Far away, we see the flashes arrive later and later, and redder and redder. The light grows dimmer, until the astronaut fades from view.", 3.6),
    ("In these outside coordinates, the crossing seems to take forever. But on the astronaut's own clock, nothing special happens. Their heartbeat and their thoughts carry on as normal, and they cross the horizon in a finite time.", 3.0),
    ("Both descriptions are right. They are different measurements of the same spacetime.", 2.4),
    ("And this isn't just black hole exotica. Gravity's effect on time is measured here on Earth. G P S satellites feel weaker gravity than we do, so their clocks gain about forty-six microseconds a day, while their speed slows them by about seven. Left uncorrected, positions would drift by kilometers every day.", 3.0),
    ("Black holes simply take this everyday effect to the extreme.", 2.2),
])

# ---------------------------------------------------------------------------
# Chapter 7 — What happens when you fall into a black hole?
# ---------------------------------------------------------------------------

_scene("18", "Spaghettification", [
    ("Now imagine falling toward a black hole yourself.", 2.0),
    ("The danger isn't the strength of gravity. It's the difference in gravity across your body. If your feet are closer than your head, your feet are pulled harder.", 3.0),
    ("Nearby falling objects drift apart along the radial direction, and squeeze together sideways. That's a tidal effect. Across a length L, the stretch is about two G M L over r cubed.", 3.4),
    ("As you fall closer, it grows fast. You'd be stretched along your length and squeezed across it. Physicists really do call this spaghettification.", 3.4),
    ("But here's a surprise. Put r equals r s into the formula, and the tidal stretch at the horizon falls off as one over the mass squared.", 3.2),
    ("Ten times the mass means a hundred times gentler tides at the horizon.", 2.6),
    ("At the horizon of a ten-solar-mass black hole, the stretch across a two-meter body is about twenty million g. Fatal long before you arrive. At Sagittarius A star, it's about a ten-thousandth of g. You wouldn't even feel it.", 3.4),
])

_scene("19", "Crossing the horizon", [
    ("Near a big enough black hole, with no hot gas swirling around it, you could drift across the horizon in one piece.", 2.8),
    ("And you might notice nothing at all. No surface to hit. No flash. No moment where time freezes.", 3.4),
    ("But something irreversible has happened. You can no longer send a message to the universe outside.", 2.8),
    ("Inside, moving toward smaller r is no longer a direction you choose. It's as unavoidable as moving into tomorrow.", 3.2),
    ("Firing your engines can't turn you around. In this non-rotating model, the longest anyone can last between the horizon and the end is about a minute inside Sagittarius A star, and less than a thousandth of a second inside a ten-solar-mass black hole.", 3.2),
    ("Within that finite time, classical general relativity says you reach the singularity. What that really is, nobody knows.", 2.8),
    ("So far, our black hole has been perfectly still. But real black holes almost certainly spin.", 2.4),
])

# ---------------------------------------------------------------------------
# ACT III — Rotation and observational evidence
# Chapter 8 — Rotating black holes and frame dragging
# ---------------------------------------------------------------------------

_scene("20", "Spinning black holes", [
    ("Almost everything in the universe rotates. Planets. Stars. Whole galaxies.", 3.0),
    ("When a spinning star collapses, its angular momentum doesn't disappear. As it shrinks, it spins faster, like a figure skater pulling in their arms.", 3.4),
    ("In nineteen sixty-three, the New Zealand mathematician Roy Kerr found the exact spacetime of a spinning, uncharged black hole.", 2.2),
    ("It adds a new ingredient: angular momentum, J. We measure the spin with a single number, a star, equal to c J over G M squared. For an ordinary Kerr black hole, it lies between zero and one.", 3.2),
    ("The outer horizon sits at r plus equals G M over c squared, times one plus the square root of one minus a star squared.", 3.0),
    ("With no spin, that's the Schwarzschild radius. As spin increases, this radial coordinate decreases to half its non-spinning value at maximal spin. This is a coordinate radius, not a direct measurement across the horizon.", 3.6),
])

_scene("21", "Frame dragging and the ergosphere", [
    ("And spin does something stranger still. A rotating mass drags spacetime around with it, so nearby inertial frames are pulled around too. This is frame dragging.", 3.4),
    ("Even the Earth does this, very slightly. In twenty eleven, the Gravity Probe B satellite reported the tiny twist it put on its gyroscopes.", 2.4),
    ("Near a fast-spinning black hole, the effect is overwhelming. Outside the horizon lies a region called the ergosphere.", 3.0),
    ("Inside it, nothing can stand still relative to the distant stars. Everything must be swept along with the rotation. Yet unlike the horizon, you can still escape.", 3.2),
    ("In nineteen sixty-nine, Roger Penrose found a way to steal energy from it. Send an object into the ergosphere and split it in two. One piece falls in carrying negative energy, as measured from far away. The other flies out with more energy than the whole object had.", 3.4),
    ("The extra energy comes from the black hole's spin. For a maximally spinning black hole, about twenty-nine percent of its mass-energy can, in principle, be extracted.", 3.0),
    ("Related magnetic processes, like the Blandford-Znajek mechanism, are thought to help power the enormous jets blasting out of some active black holes. Black holes aren't just passive drains. They can power some of the most energetic events in the universe.", 3.4),
    ("But if nothing escapes from inside, how did we ever establish that they exist?", 2.2),
])

# ---------------------------------------------------------------------------
# Chapter 9 — How we observe the invisible
# ---------------------------------------------------------------------------

_scene("22", "Glowing whirlpools and an unseen mass", [
    ("A black hole's interior can't talk to us. But its surroundings never stop talking.", 2.4),
    ("Gas falling toward a black hole usually has some sideways motion, so instead of dropping straight in, it swirls into a flat, spinning accretion disk.", 3.4),
    ("Turbulence and magnetic stresses carry angular momentum outward, letting the gas spiral slowly inward. Its gravitational energy turns into heat, millions of degrees hot, glowing all the way up to X-rays.", 3.2),
    ("One of the first strong candidates was Cygnus X-1: a compact, invisible object pulling gas from a giant companion star.", 3.2),
    ("Another clue comes from stars. At the center of the Milky Way, astronomers have tracked stars orbiting something they cannot see.", 2.6),
    ("One of them, S2, completes an orbit about every sixteen years, whipping around the invisible point at thousands of kilometers per second.", 3.6),
    ("Its orbit reveals about four million solar masses packed into a tiny region. Sagittarius A star: the supermassive black hole at the heart of our galaxy.", 3.2),
])

_scene("23", "Bending light, ringing spacetime", [
    ("Black holes also bend light.", 1.8),
    ("For a Schwarzschild black hole, light can circle in orbit at one and a half times the Schwarzschild radius: the photon sphere.", 3.2),
    ("These orbits are unstable. Nudge a photon, and it either escapes or falls in. Some rays loop around the hole before heading toward us, painting distorted images of everything behind it.", 3.4),
    ("Then, on September fourteenth, twenty fifteen, both LIGO detectors felt spacetime itself shiver.", 2.6),
    ("Two black holes had spiraled together and merged, more than a billion light-years away. In a fraction of a second, about three Suns' worth of energy left as gravitational waves. The signal lasted about two tenths of a second. Turned into sound, it rises like a chirp.", 3.6),
    ("For the first time, we heard black holes, not through light, but through ripples in spacetime.", 3.0),
])

_scene("24", "The first pictures", [
    ("On April tenth, twenty nineteen, the Event Horizon Telescope revealed the first image of a black hole's shadow.", 2.8),
    ("By linking radio dishes across the planet into one Earth-sized telescope, they imaged M eighty-seven star, about fifty-five million light-years away, and six and a half billion times the mass of the Sun.", 3.2),
    ("On May twelfth, twenty twenty-two, they did it for our own Sagittarius A star, about twenty-seven thousand light-years away.", 3.0),
    ("These images don't show the inside, or even the horizon itself. They show glowing gas, its light bent by gravity, around a dark central region: the black hole's shadow, about two and a half times wider than the horizon.", 3.4),
    ("The ring matched what general relativity predicted. A spectacular success. But even as observations confirmed Einstein, another branch of physics was questioning what a black hole really is. Quantum mechanics.", 3.2),
])

# ---------------------------------------------------------------------------
# ACT IV — Black holes and the quantum universe
# Chapter 10 — Hawking radiation and black hole thermodynamics
# ---------------------------------------------------------------------------

_scene("25", "The entropy of a horizon", [
    ("In classical general relativity, a black hole only takes. Matter and light fall in. Nothing comes out. Left alone, it would last forever.", 2.6),
    ("But that assumes general relativity is the whole story. And at small scales, nature follows quantum rules.", 2.4),
    ("In our film on quantum fields, we saw that empty space is not nothing. Quantum fields fill it, even in their lowest-energy state, with fluctuations and correlations. And different observers can disagree about what counts as a particle.", 3.0),
    ("Before Hawking's discovery, Jacob Bekenstein noticed a puzzle. The second law of thermodynamics says the total entropy of an isolated system never decreases.", 2.6),
    ("So throw a hot box of gas into a black hole. Its entropy vanishes behind the horizon. Has the second law just been broken?", 3.4),
    ("Bekenstein's answer: the black hole itself must have entropy. And remarkably, it grows with the area of the horizon, not the volume inside.", 3.2),
    ("Hawking's calculation fixed the exact formula. S equals k B c cubed A, over four G h bar. Or, using the Planck length, S equals k B A over four l P squared: one quarter of the area, counted in Planck-sized tiles.", 3.4),
    ("For ordinary matter, at comparable density and temperature, entropy typically grows with volume. For a black hole, it lives on the boundary. That hint later helped inspire the holographic principle: the idea that a region's information might be encoded on a surface one dimension lower.", 3.0),
])

_scene("26", "The temperature of a black hole", [
    ("In nineteen seventy-four, Stephen Hawking worked out what quantum fields do around a newly formed black hole. The answer stunned him. Black holes aren't completely black. They have a temperature. And they glow.", 2.8),
    ("For a non-rotating black hole, T H equals h bar c cubed, over eight pi G M k B.", 3.2),
    ("Look at what's inside. G, for gravity. h bar, for quantum mechanics. c, for relativity. k B, for thermodynamics. Four branches of physics in a single formula.", 3.6),
    ("The temperature goes as one over the mass. Big black holes are cold. Small ones are hot.", 2.6),
    ("A black hole with the mass of the Sun would sit at about sixty-two billionths of a kelvin. Sagittarius A star, at about ten to the minus fourteen kelvin. But one with the mass of a small mountain, ten to the twelve kilograms, would glow at over a hundred billion kelvin.", 3.4),
    ("The cosmic microwave background, the afterglow of the Big Bang, sits at about two point seven kelvin. So any black hole made by a star absorbs more from that background than it radiates. Today, it is still growing.", 3.0),
])

_scene("27", "Where the radiation comes from", [
    ("So where does the radiation come from? You've probably heard this story: pairs of virtual particles pop up near the horizon, one falls in, and the other escapes.", 2.6),
    ("It's a memorable picture. But it isn't what Hawking's calculation actually does. Treat it as a cartoon.", 2.6),
    ("The real story is about quantum field modes in curved spacetime. Trace an outgoing wave back toward the moment the horizon formed, and it gets squeezed, exponentially, into a sliver just outside the horizon.", 3.6),
    ("So the modes a distant observer uses at late times are built from very different modes in the distant past. A state that began as a vacuum ends up, far away, looking like a steady flow of particles.", 3.2),
    ("Its spectrum is thermal, set by the Hawking temperature, and filtered by the curved geometry it climbs out through.", 3.2),
    ("And nothing escapes from inside. In this semiclassical picture, the horizon stays a one-way boundary.", 2.4),
])

_scene("28", "Evaporation", [
    ("Radiation carries energy. And by E equals m c squared, energy is mass. So an isolated black hole that radiates must slowly lose mass.", 2.8),
    ("As it shrinks, it gets hotter. Hotter means it radiates faster. Faster means it shrinks faster still.", 3.4),
    ("Black holes have negative heat capacity. They heat up as they lose energy.", 2.4),
    ("In a simple estimate, the time to evaporate is five thousand one hundred twenty pi G squared M cubed, over h bar c to the fourth. It scales as the mass cubed. Ten times the mass: a thousand times longer.", 3.4),
    ("For a black hole with the mass of the Sun, that's around ten to the sixty-seven years. The universe is only about thirteen point eight billion years old.", 3.4),
    ("And the last moments are a mystery. As the black hole becomes tiny, the semiclassical calculation should fail, and quantum gravity takes over.", 3.0),
    ("Hawking radiation has never been detected from a real black hole. But it creates one of the deepest puzzles in physics. If a black hole can vanish, what happens to everything that fell in? Not just its mass and energy. Its information.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 11 — The black hole information paradox
# ---------------------------------------------------------------------------

_scene("29", "Black holes have no hair", [
    ("Imagine two identical black holes.", 2.0),
    ("Into the first, we throw a library: the collected knowledge of human civilization. Into the second, the same amount of mass, arranged completely differently.", 3.4),
    ("Once they settle down, suppose both end up with the same mass, the same spin and the same charge.", 2.8),
    ("According to classical general relativity, from the outside, they are identical. Under the right conditions, a settled black hole is described by just three numbers. Mass, angular momentum and electric charge. M, J and Q.", 3.4),
    ("Physicists say black holes have no hair. No bumps, no labels, no trace of the books. All the detail of what fell in leaves no mark on the outside geometry. So where did it go?", 2.8),
])

_scene("30", "Can information be destroyed?", [
    ("First, what do physicists mean by information? Burn a book. The pages become ash, smoke and heat. The words seem gone.", 3.0),
    ("But in the fundamental laws, the details are still there, encoded in the exact positions and correlations of every particle and photon. Recovering them would be hopeless in practice. But not impossible in principle.", 3.0),
    ("Here's a toy version. Scramble this picture with a perfectly reversible rule. It looks like noise. Run the rule backwards, and the picture comes back, untouched.", 4.0),
    ("In quantum mechanics, that reversibility is called unitarity. A state evolves as psi of t equals U psi of zero, where U dagger U equals the identity. The evolution preserves the distinctions between possible initial states.", 3.2),
    ("But Hawking's original calculation said black hole radiation is thermal. In that approximation, it carries no detailed record of what fell in. Two completely different books could leave the same glow.", 3.2),
    ("If the black hole then disappears completely, a pure quantum state would have turned into a mixed one. Information wouldn't just be hidden. It would be gone.", 3.2),
    ("That would break unitary quantum mechanics. This is the black hole information paradox. If it's real, something fundamental about quantum mechanics, or gravity, or both, has to change.", 3.0),
])

_scene("31", "The Page curve and islands", [
    ("Here's the sharpest way to see the problem. The outgoing radiation is entangled with the black hole's interior.", 2.6),
    ("So as radiation leaves, the entanglement entropy of the radiation climbs.", 3.0),
    ("If information is preserved, it can't climb forever. In nineteen ninety-three, Don Page worked out what unitarity demands. For a complete system that began in a pure state, the radiation entropy rises, peaks around the Page time, and then falls back to zero as evaporation completes.", 3.4),
    ("Hawking's original calculation keeps rising. Unitarity says it must come back down. The gap between these two curves is the paradox.", 3.2),
    ("In twenty nineteen and twenty twenty, researchers found that including new gravitational contributions in the entropy calculation reproduces the Page curve. The key ideas have evocative names: quantum extremal surfaces, replica wormholes, and islands.", 3.0),
    ("Remarkably, after the Page time, a region inside the black hole, an island, counts as part of the radiation's quantum information.", 3.4),
    ("These results are strong theoretical evidence that evaporation preserves information. But they are not yet a complete, tested description of real black holes.", 2.6),
    ("Perhaps spacetime itself isn't fundamental. Perhaps its geometry emerges from deeper quantum relationships. And black holes may be showing us the first clues.", 3.2),
])

# ---------------------------------------------------------------------------
# Chapter 12 — Singularities and the limits of physics
# ---------------------------------------------------------------------------

_scene("32", "The singularity", [
    ("We've traveled from Newton's force to Einstein's curved spacetime. From collapsing stars to horizons. From slowing clocks to quantum fields and information. But we haven't faced the deepest mystery yet. The singularity.", 3.0),
    ("In the classical Schwarzschild solution, everything that crosses the horizon heads toward a place where spacetime curvature grows without limit.", 2.6),
    ("To measure curvature without being fooled by coordinates, physicists use quantities like the Kretschmann scalar. For Schwarzschild spacetime, K equals forty-eight G squared M squared, over c to the fourth r to the sixth.", 3.4),
    ("At the horizon, K is perfectly finite. But as r goes to zero, it diverges. This time, it's not the coordinates. The classical description itself breaks down.", 3.4),
    ("Inside the horizon, the singularity isn't a point in front of you. It's a moment in your future, as unavoidable as tomorrow.", 3.4),
    ("The singularity theorems of Penrose and Hawking show that, under broad conditions, some paths through spacetime simply can't be continued. They come to an end. Physicists call this geodesic incompleteness.", 2.8),
    ("But the theorems don't prove that nature contains a real point of infinite density. They show that classical general relativity stops giving answers. So does spacetime truly end there? Or have we reached the edge of our mathematics?", 3.2),
])

_scene("33", "The quantum nature of spacetime", [
    ("General relativity describes gravity and spacetime with astonishing accuracy. Quantum mechanics does the same for matter and light. But where gravity becomes strong at tiny scales, we need both at once.", 2.6),
    ("The natural scale for that is the Planck length: the square root of h bar G over c cubed. About one point six times ten to the minus thirty-five meters. Roughly twenty orders of magnitude smaller than a proton.", 3.4),
    ("There, the smooth spacetime of general relativity may stop working. The geometry itself could fluctuate. We'd no longer be describing quantum fields on a fixed stage. We'd need the quantum nature of the stage itself. That's the challenge of quantum gravity.", 3.4),
    ("String theory replaces point particles with tiny vibrating strings, and some string models reproduce black hole entropy by counting microscopic quantum states.", 3.0),
    ("Loop quantum gravity explores quantum geometry, with discrete spectra for area and volume. That is a feature of the theory, not an observed graininess of space.", 3.0),
    ("Some models replace the singularity with a finite core, or a bounce into something new. And holography suggests that the physics inside a region can, in certain settings, be described on its boundary.", 3.0),
    ("But no experimentally confirmed theory yet tells us what replaces the singularity inside a real black hole. We don't know whether spacetime is discrete, whether the singularity disappears, or whether space and time emerge from something deeper.", 2.8),
])

_scene("34", "What a black hole really is", [
    ("A black hole begins as a consequence of gravity. But follow its physics far enough, and it becomes something much deeper.", 2.8),
    ("Its horizon challenges our ideas about cause and effect.", 2.2),
    ("Its gravity challenges our idea of time.", 2.2),
    ("Its entropy challenges our idea of information.", 2.2),
    ("Its radiation forces quantum mechanics and gravity into the same equation.", 2.4),
    ("And its singularity challenges the very existence of spacetime as we know it.", 3.0),
    ("Black holes aren't just places where matter disappears. They are places where our most successful theories are forced to confront their own limits.", 3.0),
    ("Perhaps space and time are not the fundamental ingredients of the universe. Perhaps spacetime emerges from quantum information. We don't yet know.", 3.4),
    ("But somewhere in the mathematics of black holes may lie the missing link between the quantum world and the geometry of the cosmos. Understanding them may reveal much more than what happens inside the darkest objects in the universe. It may reveal what the universe itself is made of.", 5.0),
])

_scene("35", "Stay curious", [
    ("Thanks for watching. Stay curious.", 15.0),
])


# Public recording/render scenes combine related shots. The original shot-level
# cues remain available to the animation and number checks; no beat is discarded.
from scene_structure import GROUPS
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
