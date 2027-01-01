"""Narration source: continuous spoken prose, cut into visual beats.

Each beat is ``(spoken text, visual hold weight)``. A beat's window is the
time its words take at ``PACE`` words per second plus ``weight × HOLD_SCALE``
seconds of visual hold: a prediction, a wave being squeezed, a countdown.
Beat start times and scene lengths are *derived* from these windows, so
``config.SCENE_DURATIONS`` always matches the script. Scenes hold on a beat
with ``common.beat(scene, t, i)``.

Every number spoken here is checked against the model by
``python -m utils.sch_data``.

Spelling for the cloned voice: numbers are written out in words, symbols as
they are read aloud ("psi", "h over p").
"""

from __future__ import annotations

import re

PACE = 2.65      # words per second used to size each beat's window
TRANSITION = 0.55   # closing fade of every scene, seconds
HOLD_SCALE = 0.92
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
# Chapter 1 — Same material, different colour
# ---------------------------------------------------------------------------

_scene("01", "Same material, different colour", [
    ("Five bottles. Inside each one is the same material, made of the same two elements. Now switch on an ultraviolet lamp.", 3.4),
    ("Blue. Green. Yellow. Orange. Red.", 4.4),
    ("The material is the same. Only the size of the tiny crystals changes. I studied materials like these during my PhD in twenty thirteen. How can changing just their size change the colour?", 3.2),
    ("So take a guess. Which bottle holds the smallest crystals? The red one, or the blue one?", 5.4),
    ("Keep your guess. The answer is hidden in one line, written by Erwin Schrödinger in nineteen twenty-six. Today, we will learn to read it.", 3.2),
    ("Welcome back to Data Alchemist. This is the Schrödinger equation.", 4.0),
])

_scene("02", "Inside the bottle", [
    ("Let's look inside the bottles. These crystals are called quantum dots. The big one is about six nanometres wide. The small one, only about two.", 4.4),
    ("A human hair is about forty thousand times wider than that. And yet the atoms are the same: cadmium and selenium.", 3.2),
    ("How does a dot glow? Ultraviolet light lifts an electron up. A moment later it falls back down, and the energy comes out as light.", 5.0),
    ("A small fall gives red light. A big fall gives blue light.", 4.2),
    ("So here is our real question. Why should the size of a crystal change the height of a fall?", 3.6),
])

# ---------------------------------------------------------------------------
# Chapter 2 — The electron is a wave
# ---------------------------------------------------------------------------

_scene("03", "An electron is a wave", [
    ("To answer it, forget the picture of a tiny ball. In nineteen twenty-four, Louis de Broglie made a wild suggestion. What if every moving particle is also a wave?", 3.4),
    ("Three years later, physicists tested it. They sent electrons through a very thin metal film. Little balls would leave one soft spot. But the electrons drew rings.", 5.4),
    ("Only waves can do that. So an electron has a wavelength.", 3.0),
    ("And the rule is simple. The faster the electron, the shorter its wave.", 5.0),
    ("Electron microscopes are built on this. Their waves are so short that we can see the rows of atoms inside a single quantum dot.", 4.2),
])

_scene("04", "Bending is energy", [
    ("Here are two electron waves. One is long and lazy. The other is short and busy. Which electron has more energy of motion?", 5.0),
    ("The busy one. Make the wave half as long, and the energy of motion becomes four times as big.", 3.6),
    ("Now look at what a short wave has to do. It must bend much more sharply. Watch the circle that fits into each curve.", 5.4),
    ("So here is the key to the whole lesson. More bending means more energy of motion.", 3.6),
    ("And mathematics already has a symbol for bending. It is called the second derivative. It tells you how quickly the slope is changing.", 4.6),
])

# ---------------------------------------------------------------------------
# Chapter 3 — Building and reading the equation
# ---------------------------------------------------------------------------

_scene("05", "Building the equation", [
    ("An electron can also have energy because of where it is, like a ball on a hill. That is potential energy. Think of it as the landscape.", 4.8),
    ("And you know the rule. Energy of motion, plus landscape, equals total energy.", 3.6),
    ("Now replace the ball with a wave. We call the wave psi. Energy of motion becomes bending. The landscape stays. And the total stays.", 5.4),
    ("That is Schrödinger's equation. The fraction in front only sets the scale, using Planck's constant and the mass of the electron. And the minus sign is there because the top of a wave bends down.", 4.0),
    ("Can we prove it? No. Schrödinger made an inspired guess. And nature has agreed with it ever since.", 3.4),
])

_scene("06", "Reading the landscape", [
    ("Let's read it. This electron has a fixed total energy. The floor is low, so a lot is left for motion. The wave bends sharply.", 4.2),
    ("Now raise the floor on one side. Less energy is left for motion there. So the wave relaxes, and becomes longer.", 5.2),
    ("And if we raise the floor above the total energy? Then nothing is left for motion. The wave cannot wiggle any more. It fades away.", 5.2),
    ("But look closely. It does not stop at the wall. It reaches a little way inside. Remember that. We will need it later.", 4.0),
])

_scene("07", "What is waving?", [
    ("But what is psi? What is actually waving? Schrödinger first hoped that it was the electron itself, spread out like a cloud. That did not work.", 3.2),
    ("Because whenever you look, you find one whole electron, in one place.", 4.0),
    ("Where will it be? Nobody can say. But repeat it thousands of times, and a pattern appears.", 5.6),
    ("Max Born understood it. Take the size of psi and square it. Where that number is larger, you are more likely to find the electron. That is the probability density.", 4.4),
    ("So psi is not the path of the electron. To predict where we will find it, use the probability density.", 4.0),
])

# ---------------------------------------------------------------------------
# Chapter 4 — A wave in a box
# ---------------------------------------------------------------------------

_scene("08", "Trapped", [
    ("Now let's trap the electron between two perfect walls. That is the simplest model of a quantum dot. Your textbook calls it a particle in a box.", 3.6),
    ("The electron is never outside. So the wave must be zero at both walls, like a guitar string that is held at both ends.", 4.0),
    ("Let's use the equation as a machine. Start at the left wall. Choose an energy. And follow the bending.", 4.4),
    ("Too little energy, and the wave misses the wall. Too much, and it overshoots. But here, it lands exactly.", 6.4),
    ("Go higher, and nothing fits until two half waves fit between the walls. Then three. Each half wave runs from one zero to the next.", 6.0),
    ("So a trapped electron cannot have just any energy. Only certain steps are allowed. That is what the word quantum means.", 3.4),
])

_scene("09", "The ladder", [
    ("Put each wave at the height of its energy, and you get a ladder. One half wave. Two half waves. Three half waves.", 4.8),
    ("But the steps are not even. Two half waves bend more, so the energy is four times as big. With three half waves, nine times.", 4.4),
    ("And the lowest step is not zero. A trapped wave has to bend at least once. So a trapped electron can never be completely still.", 4.4),
    ("Here is the whole ladder in one line. And the length of the box sits down here, squared. A smaller box means a higher ladder. Keep an eye on that.", 4.6),
])

_scene("10", "Your turn: a tiny box", [
    ("Let's put in real numbers. One electron, in a box one nanometre long. The first step comes out at zero point three eight electron volts.", 4.2),
    ("The second step is four times as high. One point five. So the jump between them is about one point one electron volts. That is infrared light.", 4.4),
    ("Now it's your turn. Make the box half as long. How high is the first step now?", 6.6),
    ("Half the length, four times the energy. One point five electron volts.", 4.6),
])

_scene("11", "What about a cricket ball?", [
    ("But wait. If every moving thing is a wave, why doesn't a cricket ball make rings, or jump from step to step?", 3.6),
    ("On paper, the ball has a wave too. But the ball is heavy, so its wave is about ten billion billion times smaller than a proton. Nobody will ever notice it.", 4.4),
    ("And a ball in a room has a ladder too. But the bigger the box, and the heavier the thing inside, the closer the steps. In the end, they look like a smooth ramp.", 5.6),
    ("So quantum steps only show when something very light is trapped in something very small. Like an electron, in a quantum dot.", 4.0),
])

# ---------------------------------------------------------------------------
# Chapter 5 — The answer
# ---------------------------------------------------------------------------

_scene("12", "Size makes colour", [
    ("Now we can solve our puzzle. Here is a dot, and the electron that the lamp has lifted. It rests on its lowest step. When it falls, the dot glows red.", 5.0),
    ("Now squeeze the dot. The wave has less room, so it must bend more. More bending, more energy. The step climbs.", 5.0),
    ("And the fall gets bigger. Orange. Yellow. Green. Blue. The photon carries that energy. Divide h c by the energy and you get the wavelength. A bigger energy gap means a shorter wavelength.", 5.4),
    ("So the smallest crystals glow blue. Did you guess it?", 5.0),
    ("Same atoms. Same electrons. Only a smaller room, and a wave that has to bend more. That is how size becomes colour.", 4.0),
])

_scene("13", "Real quantum dots", [
    ("A real dot is a little richer than our box. Even a big piece of cadmium selenide has a fall of its own, in the deep red. Squeezing adds the rest.", 4.4),
    ("This curve comes from absorption measurements. About six nanometres lies at the red end. About two nanometres, at the blue end. The emitted light is usually a little redder than the absorption peak, but it follows the same trend.", 4.4),
    ("The simple box gets the direction right. But for the smallest dots, it exaggerates. One reason is that real walls are not perfect. The wave leaks out a little.", 4.2),
])

_scene("14", "Growing a colour", [
    ("So how do you make crystals of exactly the right size? You use time. In a hot flask, tiny seeds of cadmium selenide begin to grow.", 4.2),
    ("Now watch the glow. First blue. Then green. Yellow. Orange. And finally red, as the crystals get bigger.", 7.0),
    ("Cool the flask at the right moment, and the growth stops. The colour is locked in.", 4.4),
    ("For discovering quantum dots, and learning to make them, Moungi Bawendi, Louis Brus and Alexei Ekimov won the Nobel Prize in Chemistry in twenty twenty-three.", 3.6),
    ("You can see this idea in a quantum dot television. Here is a common design. Behind the picture, there is a blue backlight.", 4.4),
    ("Now look inside. Some blue light passes through the film. The dots absorb part of it and glow red and green. The liquid crystals control how much light gets through, and colour filters separate the three colours at each pixel.", 7.0),
    ("The same trick is useful in biology. Researchers can use dots that glow in different colours to tell parts of a cell apart.", 4.0),
])

# ---------------------------------------------------------------------------
# Chapter 6 — Nature's own trap
# ---------------------------------------------------------------------------

_scene("15", "The atom", [
    ("Nature has its own trap. Take away the walls, and put a single proton in the middle. Its pull digs a deep, round pit.", 4.4),
    ("Now ask the same equation. Which waves fit in here? This is the lowest one. A round cloud.", 4.8),
    ("The next ones have new shapes. These are the orbitals from your chemistry book. Nobody invented these shapes. They come out of one line.", 6.0),
    ("The atom has a ladder too. But here, the steps crowd together near the top. The lowest one lies at minus thirteen point six electron volts.", 4.2),
])

_scene("16", "Your turn: the red of hydrogen", [
    ("Your turn again. In a hydrogen atom, an electron falls from step three to step two. The higher step is minus one point five one electron volts. The lower one is minus three point four zero. Subtract the lower energy from the higher energy. The photon gets one point eight nine electron volts. What colour is the light?", 7.0),
    ("Divide twelve hundred and forty by one point eight nine. The answer is six hundred and fifty-six nanometres. Red.", 4.6),
    ("And you may have seen it already. It is the red glow of the great hydrogen clouds between the stars.", 5.0),
])

# ---------------------------------------------------------------------------
# Chapter 7 — Time, and the letter i
# ---------------------------------------------------------------------------

_scene("17", "Why is there an i?", [
    ("One thing is still missing. Time. What does the wave do while the electron waits on its step?", 3.0),
    ("It turns. Not just up and down, like a guitar string. It goes round and round, like a skipping rope.", 5.6),
    ("Mathematics has a perfect tool for turning. The number i. Multiply by i, and you make a quarter turn. That is why there is an i in the full equation.", 4.6),
    ("The higher the energy, the faster the rope turns. But its width never changes, so the chance never changes. That is why an atom can sit quietly for ever.", 5.2),
    ("Now mix two steps. They turn at different speeds, and the chance begins to rock from side to side. It rocks in exactly the same rhythm as the light that comes out.", 6.4),
])

# ---------------------------------------------------------------------------
# Chapter 8 — Through the wall, and back to the bottles
# ---------------------------------------------------------------------------

_scene("18", "Through the wall", [
    ("Remember how the wave reached a little way into the wall? Now make that wall very thin, and send an electron towards it.", 3.4),
    ("Most of the wave bounces back. But a small part comes out on the other side.", 5.4),
    ("The electron did not have enough energy to climb over. And still, sometimes, we find it there. This is called tunnelling.", 4.0),
    ("And we can use it. Bring a sharp needle very close to a metal, without touching it. Electrons tunnel across the gap.", 4.2),
    ("Lift the needle by just a tenth of a nanometre, and the current becomes about nine times smaller. That is how a tunnelling microscope can feel single atoms.", 5.4),
])

_scene("19", "Read the whole line", [
    ("So let's read the whole line once more. Bending. Landscape. Total energy.", 4.2),
    ("Trap the wave, and only certain steps fit. Squeeze the trap, and the steps climb.", 4.2),
    ("Square the wave, and you know where the electron is likely to be.", 3.4),
    ("Five bottles. The same material. And now you know what you are looking at. You can see the size of a wave, with your own eyes.", 5.6),
    ("But what happens if a second electron moves into the same box? That is a story for another day.", 4.0),
    ("Thank you for watching. Stay curious.", 4.4),
])
