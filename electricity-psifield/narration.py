"""Narration source: continuous spoken prose, cut into visual beats.

Each beat is ``(spoken text, visual hold weight)``. A beat's window is the
time its words take at ``PACE`` words per second plus ``weight × HOLD_SCALE``
seconds of visual hold: a 3D camera move, a reveal, a moment to look.
Beat start times and scene lengths are *derived* from these windows, so
``config.SCENE_DURATIONS`` always matches the script. Scenes hold on a beat
with ``common.beat(scene, t, i)``.

Every number spoken here is checked against the model by
``python -m utils.electricity_data``.

Spelling for the cloned voice: numbers are written out in words, symbols as
they are read aloud ("E equals h f").
"""

from __future__ import annotations

import re

PACE = 2.75      # words per second used to size each beat's window
TRANSITION = 0.55   # closing fade of every scene, seconds
HOLD_SCALE = 0.56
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
# Chapter 1 — The mystery
# ---------------------------------------------------------------------------

_scene("01", "The switch", [
    ("Reach for a light switch. Click. The room fills with light before you can blink.", 3.4),
    ("You've done it thousands of times. Something raced from the switch to the bulb. But what?", 2.8),
    ("Most of us picture electrons rushing through the wire, like water through a pipe. So let's follow one, and see where it goes.", 2.6),
    ("Here it is, deep inside the copper. It's shaking wildly, in every direction, but it's barely going anywhere at all. If anything, it creeps along slower than a snail.", 3.6),
    ("So if the electrons only crawl, what actually travels to the bulb when you flip a switch?", 3.4),
])

_scene("02", "This is PsiField", [
    ("Follow us into the copper, down to its electrons, and out into the space around the wire.", 3.6),
    ("The first clue comes from a piece of amber.", 3.0),
    ("This is PsiField. What is electricity, really?", 4.2),
])

# ---------------------------------------------------------------------------
# Chapter 2 — A spark of history
# ---------------------------------------------------------------------------

_scene("03", "A spark in amber", [
    ("The story begins about two and a half thousand years ago, with a piece of amber, fossilised tree resin. Rub it with wool, and it pulls on bits of straw.", 3.2),
    ("The Greek word for amber was elektron. That's where electricity gets its name.", 2.8),
    ("For centuries, it was a party trick: sparks, crackles, hair standing on end. Then people noticed the same spark in the sky. Lightning, it turned out, was electricity too.", 3.4),
    ("In seventeen forty-seven, Benjamin Franklin guessed that electricity was a single invisible fluid, and he named its two sides positive and negative.", 2.8),
    ("A good guess, with one catch. In a wire, the charges that move are negative, so they travel opposite to the arrows we still draw today.", 3.2),
    ("Then, in eighteen hundred, Alessandro Volta stacked metal discs and wet cloth, and built the first battery. For the first time, charge could flow steadily, for hours.", 3.4),
])

_scene("04", "Catching the electron", [
    ("But a flow of what? For another hundred years, nobody knew.", 2.4),
    ("Then, in eighteen ninety-seven, J. J. Thomson sent a glowing beam down a glass tube, the ancestor of old television screens. Where it struck the glass, it left a green glow. And he bent it with electric and magnetic fields.", 3.8),
    ("From how far it bent, he showed the beam was made of tiny charged particles. Today we know each one is about eighteen hundred and thirty-six times lighter than a proton, the heart of a hydrogen atom.", 3.2),
    ("He had found the electron, the first particle smaller than an atom ever discovered.", 3.0),
    ("Every wire in your home is packed with electrons. So when a current flows, how fast are they moving?", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 3 — The snail in the wire
# ---------------------------------------------------------------------------

_scene("05", "The snail in the wire", [
    ("Take an ordinary copper wire, with a cross-section of one square millimetre, carrying one amp.", 2.8),
    ("Every second, about six billion billion electrons pass through it. Count them at one per second, and you'd need two hundred billion years.", 3.4),
    ("That sounds like a flood. But copper holds so many free electrons that each one only has to shuffle forward a tiny bit.", 3.0),
    ("Slow, yes. But there are so many of them, all moving together, that the total adds up to a strong current.", 3.0),
    ("Their average speed is about seven hundredths of a millimetre per second.", 3.6),
    ("To cross one metre of wire, an electron needs almost four hours. A garden snail would win the race easily. Even a short lamp cord would take it most of a night.", 4.0),
])

_scene("06", "Why the light seems instant", [
    ("So how does the light come on at once? Because the wire is already full of electrons, from end to end.", 2.8),
    ("Picture a tube packed with marbles. Push one in at this end, and one pops out at the other, straight away. It's only an analogy, but it holds the key idea.", 3.6),
    ("Each marble moves a little while the push passes down the line. In a typical cable, that change can travel at about two hundred thousand kilometres per second, two thirds of the speed of light.", 3.4),
    ("In many homes, the current reverses one hundred times a second. In a wire like ours, with a peak current of one amp, the average motion rocks about a quarter of a micrometre to either side.", 3.6),
    ("The bulb lights long before any electron from the switch could reach it. Something else crosses that distance first.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 4 — Inside the copper
# ---------------------------------------------------------------------------

_scene("07", "Inside the copper", [
    ("To see what the electrons really do, let's shrink down, a billion times, into the copper itself.", 3.8),
    ("Copper atoms stack into a near-perfect crystal, like oranges in a crate. Each atom touches twelve neighbours, and the pattern repeats roughly every third of a nanometre.", 3.6),
    ("Each atom lets go of one electron. Those electrons don't belong to any single atom. They roam the whole crystal, while the atoms, now positive ions, stay locked in place.", 3.4),
    ("People call it a sea of electrons, but that's only a picture. In nineteen twenty-four, Louis de Broglie proposed that electrons aren't tiny marbles at all. They behave like waves. And a wave doesn't sit at one point. It spreads out, through the whole crystal.", 3.0),
    ("And waves packed this tightly follow a strange rule.", 2.6),
])

_scene("08", "The fastest crowd", [
    ("In nineteen twenty-five, Wolfgang Pauli found it. No two electrons can be in exactly the same state.", 3.0),
    ("Think of a stadium filling up. The first fans take the low seats, and everyone after them must climb higher, because no two fans can share a seat. Electrons do the same with energy.", 3.4),
    ("So in copper, even at absolute zero, the top electrons are forced to move at about sixteen hundred kilometres per second. That's fast enough to cross a country in a second.", 3.4),
    ("They race in every direction at once. For every electron going one way, another goes the other way. Add them up, and there's no current.", 3.4),
    ("Now switch on. The whole crowd tilts, ever so slightly, to one side. That tiny tilt is the current.", 3.6),
    ("So the fastest motion in the wire hides a drift about twenty billion times slower.", 3.4),
])

_scene("09", "Why copper and not rubber", [
    ("But why does copper carry a current, while the rubber and plastic around it won't?", 2.6),
    ("In a solid, electrons may only have certain energies, like the floors of a building. Between the floors are gaps where no electron can be. These rules come straight from quantum mechanics.", 3.4),
    ("In a metal, the top floor is only partly full, so electrons slip easily into empty places. That's a conductor.", 3.2),
    ("In diamond, the top floor is completely full, and the next one is a huge leap away, five and a half electronvolts. Under ordinary conditions, that gap keeps diamond from conducting.", 3.2),
    ("Silicon sits in between, with a gap of about one point one electronvolts. Add a pinch of the right impurity, and you can change how well it conducts.", 3.2),
    ("A transistor uses that control to turn a current on and off. The first transistor was built in nineteen forty-seven. Your phone holds billions of them, switching billions of times a second. It's the switch at the heart of every computer.", 3.6),
])

_scene("10", "Where the heat comes from", [
    ("Because electrons are waves, something surprising follows. A perfect crystal barely gets in their way. Felix Bloch worked this out in nineteen twenty-eight.", 3.0),
    ("An electron wave can move through a regular crystal. In room-temperature copper, a rough estimate puts the average distance between scattering events at more than a hundred atoms.", 3.4),
    ("What scatters it is imperfection: a missing atom, an impurity, and above all, atoms shaking with heat.", 3.4),
    ("Each bump hands a little energy to the lattice and makes it shake harder. That's resistance. In a thin filament, the shaking gets so violent that the metal glows white hot.", 3.6),
    ("But here's a puzzle. Electrons that crawl at a snail's pace can't be delivering all that energy. So where does it come from?", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 5 — Where the energy really goes
# ---------------------------------------------------------------------------

_scene("11", "The switch wakes the field", [
    ("Go back to the moment the switch closes.", 2.4),
    ("For a split second, charge gathers on the surfaces of the wires: a little extra on one side, a little missing on the other. Just a thin film of charge, far too small to see.", 3.4),
    ("Those surface charges set up an electric field, an invisible push, that fills the wires and the space around them.", 3.4),
    ("And moving charges make a second field, a magnetic field, curling around every wire like rings around a finger.", 3.0),
    ("This pattern of fields spreads around the whole circuit at nearly the speed of light. It's the real messenger from the switch. The change ripples outward through the fields long before the charges drift very far.", 3.6),
])

_scene("12", "Follow the energy", [
    ("In eighteen eighty-four, the English physicist John Henry Poynting asked a deceptively simple question. Where does the energy actually flow?", 3.0),
    ("Look at the gap between these two wires. The purple arrow shows the electric field across the gap. The teal arrow shows the magnetic field there.", 3.4),
    ("Which way does the energy go? Watch the gold arrow. It points across both field arrows, straight along the wires toward the bulb.", 3.4),
    ("Now draw it around our circuit. The electric field reaches from wire to wire. The magnetic field circles each wire. And the energy?", 3.4),
    ("It flows outside the wires, from the battery toward the bulb. Follow the gold paths to see the direction.", 4.4),
    ("From this angle, you can see the gap between the gold paths and the copper. The wires guide the flow through the space around them.", 3.4),
    ("That's the answer. When you flip a switch, energy travels through the fields around the wires. Charges in and on the wires help shape those fields.", 3.6),
])

_scene("13", "The bulb drinks from space", [
    ("Watch the bulb closely. Energy pours into the filament from the space around it, sideways, through its surface.", 3.6),
    ("The filament heats up and glows. A hundred-watt bulb takes in a hundred joules every second at its rated power. Heat and light carry energy away.", 3.0),
    ("Watch the blue dots. The bulb takes in energy while charge keeps moving around the circuit. The filament doesn't consume electrons.", 3.2),
    ("Think of the two wires as rails. They guide the flow of energy through the space between them.", 3.4),
    ("Even on a giant power line, the energy travels through the air between the cables, guided by the metal.", 3.2),
    ("This picture follows from Maxwell's equations of eighteen sixty-five. They link the fields around a circuit to the current in its wires.", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 6 — Colder and deeper
# ---------------------------------------------------------------------------

_scene("14", "When resistance vanishes", [
    ("Now cool a metal down. The shaking calms, and resistance falls. Cool it further, and something astonishing can happen.", 2.8),
    ("In nineteen eleven, Heike Kamerlingh Onnes cooled mercury to about four point two degrees above absolute zero. Its resistance didn't just fall. It vanished.", 3.6),
    ("A current started in a superconducting ring can keep circling for years, with no battery at all.", 3.4),
    ("The electrons pair up and move together as one quantum wave, which ordinary bumps can't slow down. The giant magnets in hospital MRI scanners, kept cold with liquid helium, rely on it.", 3.4),
    ("Some materials do this at far warmer temperatures. They were found in nineteen eighty-six, and nobody yet fully knows why they work. It's one of the great open questions in physics.", 3.6),
])

_scene("15", "Ripples in quantum fields", [
    ("So what is electricity, at the deepest level we know?", 2.8),
    ("Modern physics says the universe is filled with fields, even where space looks empty. An electron is a ripple in the electron field. Light is a ripple in the electromagnetic field.", 3.8),
    ("Light comes in tiny lumps called photons. E equals h f: each photon's energy is Planck's constant times its frequency.", 3.4),
    ("Quantum electrodynamics, the theory of how these fields interact, is one of the most precisely tested theories in all of science. It predicts the electron's magnetism to better than one part in a billion.", 3.4),
    ("In this picture, when one electron pushes on another, it does so through the electromagnetic field between them.", 3.0),
    ("One careful note. A steady current in a wire is not a stream of photons. Its energy flows in the field, and that field, in the end, is quantum.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 7 — Back to the switch
# ---------------------------------------------------------------------------

_scene("16", "Back to the switch", [
    ("So let's flip the switch one more time, and see it all.", 2.8),
    ("Inside the copper, a crowd of electrons races at sixteen hundred kilometres per second, and drifts slower than a snail.", 3.0),
    ("Around the wires, the fields spread out at nearly the speed of light.", 3.0),
    ("And through the space between them, energy streams into the bulb.", 3.6),
    ("Three layers, one switch: the slow crowd, the fast messenger, and the hidden river of energy.", 3.2),
    ("Electricity is charges and fields working together. The charge moves inside the copper, and the fields carry energy through the space around it.", 3.8),
    ("Next time you flip a switch, remember the invisible flow of energy around the wires. This was PsiField. Stay curious.", 4.4),
])
