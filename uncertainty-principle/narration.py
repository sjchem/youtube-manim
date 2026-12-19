"""Narration source: continuous spoken prose, cut into visual beats.

Each beat is ``(spoken text, visual hold weight)``. A beat's window is the
time its words take at ``PACE`` words per second plus ``weight × HOLD_SCALE``
seconds of visual hold: a tone being played, a clock locking, a countdown.
Beat start times and scene lengths are *derived* from these windows, so
``config.SCENE_DURATIONS`` always matches the script. Scenes hold on a beat
with ``common.beat(scene, t, i)``.

Every number spoken here is checked against the model by
``python -m utils.uncertainty_data``.

Spelling for the cloned voice: numbers are written out in words, symbols as
they are read aloud ("delta x", "h-bar over two", "lambda equals h over p").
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
# Chapter 1 — A secret hiding inside waves
# ---------------------------------------------------------------------------

_scene("01", "A secret inside waves", [
    ("Last time, simple waves, added together, built a sharp square wave out of smooth curves.", 2.6),
    ("Today, those same waves reveal something stranger: a limit on how precisely we can describe matter.", 2.2),
    ("Picture an electron flying through empty space. Two simple questions. Where exactly is it? And what exactly is its momentum, its mass times its velocity?", 3.0),
    ("For a cricket ball, we can answer both, as precisely as our instruments allow.", 2.0),
    ("Prepare an electron in a smaller region, and its possible momenta spread out. Give it a sharper momentum, and its possible positions spread out.", 4.6),
    ("This is Heisenberg's uncertainty principle. But why does nature behave like this?", 1.8),
    ("Pause and pick a suspect. Clumsy instruments? Looking at the electron disturbs it? Or is it built into nature itself?", 4.6),
    ("Hold on to your answer. To find out, we only need waves, and what happens when they come together.", 1.6),
    ("Welcome to Data Alchemist. This is the uncertainty principle: the hidden geometry of quantum waves.", 3.2),
])

# ---------------------------------------------------------------------------
# Chapter 2 — A world built from waves
# ---------------------------------------------------------------------------

_scene("02", "A world built from waves", [
    ("Let's begin with something familiar: a piano note.", 2.6),
    ("What reaches your ear is a vibration in the air. It looks complicated, but underneath, it is a few simple waves added together.", 3.0),
    ("Each simple wave has three settings. How fast it wiggles: its frequency. How tall it is: its amplitude. And where it starts: its phase.", 3.6),
    ("Mix the settings, and you mix the sound. That is Fourier's great idea.", 2.6),
    ("Now a new question. Every one of these waves runs on forever. Can we add them to build something that lives in just one small place, big here and almost nothing everywhere else?", 4.0),
    ("We can. And how we do it is where quantum uncertainty begins. First, the simplest case: one perfect wave.", 1.8),
])

# ---------------------------------------------------------------------------
# Chapter 3 — The problem with a perfect wave
# ---------------------------------------------------------------------------

_scene("03", "The problem with a perfect wave", [
    ("Here is one perfect wave, running on forever in both directions, like the hum of a tuning fork that never, ever stops.", 2.6),
    ("Its peaks are evenly spaced, so its wavelength, the distance from one peak to the next, is perfectly sharp.", 2.8),
    ("Now, where is this wave? Point to it.", 4.2),
    ("That peak? Why not this one? Or this one? Every peak is identical. No place is special.", 3.2),
    ("So a perfect wave has a sharp wavelength, but no position at all.", 2.8),
    ("Hold on to this picture. In a moment, it becomes an electron.", 1.6),
])

_scene("04", "Matter waves", [
    ("In nineteen twenty-four, Louis de Broglie made a bold guess: matter, like light, behaves as a wave.", 2.4),
    ("An electron's wavelength depends on its momentum. Predict: speed it up. Does its wave get longer, or shorter?", 4.4),
    ("Shorter. Double the momentum, and the wavelength halves. Lambda equals h over p.", 3.0),
    ("Here h is Planck's constant, a tiny fixed number of nature. Physicists also count wiggles: the wavenumber k is two pi over the wavelength. Then momentum is simply h-bar times k.", 3.0),
    ("One wavenumber means one momentum. Wiggles in space are momentum.", 2.4),
    ("A textbook example: an electron accelerated through one hundred volts has a wavelength of about zero point one two three nanometres, about the width of an atom.", 3.0),
    ("That tiny wavelength is why electron microscopes can picture rows of single atoms.", 2.4),
    ("But a perfect electron wave stretches everywhere: one sharp momentum, and no place at all. It is an ideal. A real electron, sitting somewhere, needs a different kind of wave.", 2.6),
])

# ---------------------------------------------------------------------------
# Chapter 4 — Building a localized quantum wave
# ---------------------------------------------------------------------------

_scene("05", "Two waves make beats", [
    ("Nature's tool for building that wave is interference. Start with just two waves, with slightly different wavelengths.", 2.4),
    ("Where peak meets peak, they reinforce: constructive interference. Where peak meets trough, they cancel: destructive interference.", 3.4),
    ("So the sum swells and shrinks. An outline appears around it, called the envelope.", 2.8),
    ("You can hear this. Two guitar strings slightly out of tune go wah, wah, wah. Musicians tune until the beats slow down and disappear.", 4.4),
    ("Predict: bring the two wavelengths closer together. Do the lumps get longer, or shorter?", 4.4),
    ("Longer. Twice as close, twice as long. Closer wavelengths make longer lumps. Remember that.", 3.2),
    ("But two waves only make a row of lumps, repeating forever. We want just one.", 1.8),
])

_scene("06", "Building a wave packet", [
    ("So add a third wave. Then a fourth. Then ten.", 5.6),
    ("Watch the sum. The waves all agree in the middle, and fight everywhere else.", 3.4),
    ("Use a smooth spread of forty wavelengths, tallest in the middle, and the far lumps vanish. What is left is one small bundle of waves: a wave packet.", 4.4),
    ("The Fourier series used separate frequencies to build patterns that repeat. A packet that never repeats needs a continuous spread of wavenumbers. That is the Fourier transform.", 3.0),
    ("In quantum mechanics, this packet describes an electron whose likely positions cluster in one small region.", 2.6),
])

_scene("07", "What the wave tells us", [
    ("But what is this wave? It is not the electron smeared out like a cloud of jelly.", 2.8),
    ("Square the size of the wave at each place. The result is a probability density: a map of where the electron is likely to be found.", 3.0),
    ("Watch the detections arrive, one electron at a time.", 5.4),
    ("Many land where the density is high, few where it is low. Each electron lands in one spot, but together they follow the wave.", 2.8),
    ("To build this packet, we used many wavenumbers. Each corresponds to a different possible momentum for the electron.", 3.0),
    ("So this electron has no single momentum. We gained position, and paid with momentum. That is our first glimpse of the uncertainty principle.", 3.2),
])

# ---------------------------------------------------------------------------
# Chapter 5 — The unavoidable trade-off
# ---------------------------------------------------------------------------

_scene("08", "The trade-off machine", [
    ("Let's experiment. On the left, the packet in space. On the right, its spread of wavenumbers.", 2.4),
    ("Start wide: a position spread of two units. Its wavenumber spread is only a quarter. Its waves are almost identical.", 2.8),
    ("Predict: squeeze the packet to half its width. What happens on the right?", 4.4),
    ("It doubles. Half as wide in space, twice as wide in wavenumber.", 3.4),
    ("Squeeze again. A quarter of the width, four times the spread.", 3.4),
    ("Multiply the spreads. Two times a quarter. One times a half. A half times one. For this bell-shaped packet, always one half.", 3.8),
    ("This is a property of all waves. A wave cannot be squeezed into a small place and into a narrow band of wavenumbers at the same time.", 2.6),
])

_scene("09", "The same trade-off in sound", [
    ("You already know this trade-off. You have heard it.", 1.8),
    ("Listen to a long, steady note. Its pitch is clear: one narrow spike in its spectrum.", 4.6),
    ("Now a very short click.", 3.4),
    ("Sharp in time, but no clear pitch. A short sound is made of a broad range of frequencies.", 2.8),
    ("Your phone's radio lives by this rule. Shorter pulses carry data faster, but they need a wider band of frequencies. That is why fast Wi-Fi needs wide channels.", 2.6),
    ("For sound, the trade is time against frequency. For an electron, it is position against momentum. The electron is not hiding anything. The limit is built into its wave.", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 6 — Discovering Heisenberg's equation
# ---------------------------------------------------------------------------

_scene("10", "Heisenberg's equation", [
    ("Now let's turn the picture into the famous equation. First, measure the spreads.", 1.8),
    ("Delta x is the spread of positions: how wide the probability hill is. Delta p is the spread of momenta. Precisely, each is a standard deviation.", 3.2),
    ("The bell hits the minimum. The general rule is that delta x times delta k is at least one half.", 2.6),
    ("De Broglie says p equals h-bar k. So the momentum spread is h-bar times the wavenumber spread.", 2.4),
    ("Multiply both sides by h-bar, and out comes Heisenberg's uncertainty principle: delta x times delta p is at least h-bar over two.", 4.4),
    ("Your textbook may write h over four pi. It is the same number.", 2.2),
    ("So, our question: why can't an electron have a sharp position and a sharp momentum at once? Because localizing a wave needs a spread of wavenumbers, which means a spread of momenta.", 4.0),
    ("Notice the words at least. A smooth bell-shaped packet sits exactly on the floor. A tent-shaped packet scores zero point five five. Two separate bumps, about one point five. Nothing goes below one half.", 3.6),
])

_scene("11", "One state, two views", [
    ("Here is the electron's wave in full. At each place it is a little turning arrow, so along the line it draws a spiral.", 3.6),
    ("From the side, the spiral is the wave we have been drawing. From above, its partner, a quarter turn behind.", 4.2),
    ("The spiral's thickness gives the probability hill. That is the position view.", 2.6),
    ("The momentum view lists the waves needed to build this spiral, and how much of each.", 2.8),
    ("Two descriptions of one electron, linked by the Fourier transform. Squeeze one, and the other spreads.", 4.4),
])

# ---------------------------------------------------------------------------
# Chapter 7 — Seeing uncertainty in a real experiment
# ---------------------------------------------------------------------------

_scene("12", "Seeing it: the single slit", [
    ("Is this just beautiful mathematics? Let's test it. Fire electrons, one at a time, at a wall with a narrow slit. Behind it waits a detector screen.", 2.8),
    ("If electrons were tiny marbles, they would fly straight through and make one narrow stripe.", 2.4),
    ("Instead, they spread out into a diffraction pattern.", 5.0),
    ("Now make the slit narrower. Predict: does the pattern shrink, or grow?", 4.4),
    ("It grows. The narrower the slit, the wider the spread.", 5.0),
    ("Why? The slit pins down the electron's sideways position. A tighter pin needs more sideways wavenumbers, so more sideways momentum, so more directions.", 3.2),
    ("The gap sets the scale of the position spread. Real electrons showed this trade-off in nineteen sixty-one. A laser through a thin gap shows it with light.", 2.6),
])

# ---------------------------------------------------------------------------
# Chapter 8 — Is uncertainty caused by observation?
# ---------------------------------------------------------------------------

_scene("13", "Is it caused by looking?", [
    ("A popular explanation says: to see an electron, you must hit it with light, and the light kicks it.", 3.4),
    ("That disturbance is real. But it is not the root of the principle.", 2.2),
    ("Remember the packet. Before any light, before any instrument, its two spreads were already there.", 2.6),
    ("So prepare thousands of electrons in exactly the same state. Measure the positions of half of them, and the momenta of the other half.", 3.2),
    ("Each pile has a spread. Delta x from one, delta p from the other. Their product never drops below h-bar over two.", 4.6),
    ("So, our suspects. Clumsy instruments: no. Disturbance: real, but not the reason. Nature itself: yes. The limit belongs to the state, and no better microscope will remove it.", 3.8),
])

# ---------------------------------------------------------------------------
# Chapter 9 — Why don't we notice it in everyday life?
# ---------------------------------------------------------------------------

_scene("14", "Why we never notice it", [
    ("If this is a law of nature, why can we track a cricket ball perfectly well?", 2.0),
    ("Because h-bar is incredibly small: about one point zero five five times ten to the minus thirty-four joule seconds.", 2.6),
    ("Momentum is mass times velocity, so the rule gives a smallest velocity spread: h-bar over two m delta x.", 2.4),
    ("A cricket ball of one hundred and sixty grams, with a position spread of one micrometre, has a minimum velocity spread of about three times ten to the minus twenty-eight metres per second.", 3.0),
    ("A drift that slow would take about ten billion years to cross a single atom.", 2.8),
    ("Now take an electron with a position spread of zero point one nanometres. Its minimum velocity spread is about five hundred and eighty thousand metres per second.", 3.0),
    ("That spread is about three times the Parker Solar Probe's record speed. A tiny position spread matters at the scale of an atom.", 2.6),
    ("Your turn. Put a proton, one thousand eight hundred and thirty-six times heavier, at the same position spread. What is its minimum velocity spread?", 6.4),
    ("About three hundred and fifteen metres per second. At the same position spread, more mass means a smaller minimum velocity spread. The same law applies to the cricket ball.", 2.8),
])

# ---------------------------------------------------------------------------
# Chapter 10 — One wave, two realities
# ---------------------------------------------------------------------------

_scene("15", "One wave, two realities", [
    ("Let's return to Fourier one last time.", 2.0),
    ("One wavenumber gives a sharp momentum, but no place. A spread of wavenumbers builds a place, but costs momentum. The tighter the place, the bigger the cost.", 4.4),
    ("Put it together. A perfect wave has sharp momentum and no preferred place. Adding waves builds a packet. Its square gives the chances. Narrow in space means wide in wavenumber. And with p equals h-bar k, that becomes Heisenberg's principle.", 5.0),
    ("Fourier built his mathematics to study heat. A century later, it became the language of the quantum world. The same mathematics runs music, photos and radio.", 2.6),
    ("So the uncertainty principle is not a flaw in our instruments. It is the geometry of waves, built into reality.", 3.2),
    ("Next time: if an electron is a spread of possibilities, what happens when we catch it in one single place? Thanks for watching Data Alchemist. Subscribe, and stay curious.", 3.6),
])
