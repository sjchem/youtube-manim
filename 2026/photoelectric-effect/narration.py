"""Narration source: continuous spoken prose, cut into visual beats.

Each beat is ``(spoken text, visual hold weight)``. A beat's window is the
time its words take at ``PACE`` words per second plus ``weight × HOLD_SCALE``
seconds of visual hold: a prediction, an electron in flight, a countdown.
Beat start times and scene lengths are *derived* from these windows, so
``config.SCENE_DURATIONS`` always matches the script. Scenes hold on a beat
with ``common.beat(scene, t, i)``.

Every number spoken here is checked against the model by
``python -m utils.photo_data``.

Spelling for the cloned voice: numbers are written out in words, symbols as
they are read aloud ("h times the frequency").
"""

from __future__ import annotations

import re

PACE = 2.65      # words per second used to size each beat's window
TRANSITION = 0.55   # closing fade of every scene, seconds
HOLD_SCALE = 0.85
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
# Chapter 1 — The electron that left too early
# ---------------------------------------------------------------------------

_scene("01", "Too early", [
    ("Which light would free an electron from this metal? A bright red beam, or a very faint violet one?", 4.27),
    ("First, the bright red beam. Watch the meter. Nothing.", 2.59),
    ("Same metal. Much less light, now violet. There. An electron leaves, and the meter moves.", 3.69),
    ("Zoom in on the metal. In light this faint, a simple wave estimate gives the electron about half a year to collect enough energy.", 1.93),
    ("The beam hits, and the electron lifts off. That is the same faint violet light. Half a year too early.", 1.36),
    ("Why didn't it have to wait? What did violet light bring that even brighter red light couldn't?", 1.63),
    ("Welcome back to Data Alchemist. This is the photoelectric effect.", 3.62),
])

# ---------------------------------------------------------------------------
# Chapter 2 — The price of leaving
# ---------------------------------------------------------------------------

_scene("02", "The price of leaving", [
    ("Let's go inside. A metal is a neat crowd of atoms, and between them runs a sea of loose electrons. They can move anywhere they like. Except out.", 4.0),
    ("Watch one that tries. The moment it leaves, the metal pulls it back.", 4.4),
    ("To get away for good, it must pay a fixed price in energy. That price is called the work function.", 3.4),
    ("We measure it in electron volts, a tiny unit made for single electrons. For caesium, the price is only two point one four. So caesium will be our metal today.", 3.0),
    ("Other metals hold on more tightly. Sodium asks for two point seven five. Copper, four point six five. Platinum, five point six five.", 3.6),
])

_scene("03", "A spark in the dark", [
    ("The first clue came by accident. In eighteen eighty-seven, Heinrich Hertz was making sparks, to show that light is a wave. And he did show it.", 3.4),
    ("But he noticed something strange. His small receiver sparked more easily when the light of the big spark fell on it. When he put glass in between, its spark grew weaker.", 4.4),
    ("Glass lets ordinary light through, but it stops most ultraviolet. So it was invisible light that helped the spark to jump.", 3.0),
    ("A year later, Wilhelm Hallwachs made it simpler. He gave a zinc plate a negative charge, and shone ultraviolet light on it. The charge leaked away.", 4.4),
    ("Light was knocking electrons out of the metal. That is the photoelectric effect.", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 3 — What a wave should do
# ---------------------------------------------------------------------------

_scene("04", "Three promises of a wave", [
    ("In those days, everyone was sure that light is a wave. So what should a wave do to our metal?", 3.0),
    ("A wave spreads its energy smoothly. Every atom gets the same small share. Here, each column shows the energy one atom has collected. The glass sheet is the price of leaving.", 5.0),
    ("So the wave makes us three promises. One: brighter light pushes harder, so the electrons should fly out faster.", 3.0),
    ("Two: any colour should work, if it is bright enough.", 2.6),
    ("Three: in faint light, the electrons must wait, while the columns slowly fill. That is our half a year.", 4.6),
    ("Three clear promises. Let's test them, one by one.", 2.4),
])

# ---------------------------------------------------------------------------
# Chapter 4 — Three knobs
# ---------------------------------------------------------------------------

_scene("05", "The machine", [
    ("Here is our machine. A glass tube with the air pumped out, and two metal plates inside.", 3.4),
    ("Light falls on the first plate. Electrons fly out, and cross to the second plate. Then they return through a wire, and a meter counts them. We call that flow the photocurrent.", 4.4),
    ("And we have three knobs. Brightness. Colour. And the voltage between the plates.", 3.6),
])

_scene("06", "Knob one: brightness", [
    ("Knob one, brightness. We shine violet light on caesium, and then we double the brightness. What will change? The number of electrons, or their speed? Take a guess.", 4.6),
    ("The number. Twice the light, twice as many electrons.", 4.4),
    ("So the photocurrent grows in step with the brightness. A straight line.", 3.6),
    ("But now compare the fastest electrons. Same speed. In bright light, or in faint light, the top speed is the same.", 5.0),
    ("The first promise is broken. Brighter light gives more electrons, not faster ones.", 3.0),
])

_scene("07", "Knob two: colour", [
    ("Knob two, colour. We start with red light, and nothing comes out. So let's make it a hundred times brighter. What do you expect?", 4.6),
    ("Still nothing. Not one electron.", 3.4),
    ("Now keep the light faint, and change its colour instead. Orange, nothing. And then, at yellow, the first electrons appear.", 5.0),
    ("Green. Blue. Violet. They come out faster and faster.", 5.0),
    ("There is a sharp border. For caesium it lies at a wavelength of five hundred and seventy-nine nanometres. Its frequency is called the threshold frequency.", 3.6),
    ("So the second promise is broken too. A blinding red lamp loses to a faint violet one.", 3.4),
])

_scene("08", "Knob three: a hill for electrons", [
    ("But how do you measure the speed of an electron? You build it a hill.", 3.0),
    ("Make the second plate a little negative. It pushes the electrons back, just like a slope. The slow ones roll back down. Only the fast ones reach the top.", 5.4),
    ("Now raise the hill. Fewer and fewer get over. Until, at one exact height, even the fastest electron stops right at the top.", 6.0),
    ("That height is the stopping voltage. For violet light on caesium, it is zero point nine six volts. So the fastest electrons carried zero point nine six electron volts.", 3.6),
    ("Here is the graph from your textbook. Brighter light lifts the whole curve. But both curves begin at the same point: the stopping voltage.", 5.0),
])

_scene("09", "The stopwatch", [
    ("And the third promise, the long wait? In nineteen twenty-eight, Ernest Lawrence and Jesse Beams timed it with very short flashes of light.", 3.4),
    ("The electrons came out in less than three billionths of a second.", 3.2),
    ("Let's put that on a ruler of time, where every step is ten times longer than the last. Here is the wave's half a year. And here is the stopwatch.", 5.0),
    ("Even in the faintest light, nobody has ever seen the wait that the wave promised.", 3.0),
    ("Three promises, and all three are broken. So light must do something that a smooth wave cannot do.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 5 — Light comes in lumps
# ---------------------------------------------------------------------------

_scene("10", "Light comes in lumps", [
    ("In nineteen oh five, a young clerk in a patent office found the way out. His name was Albert Einstein.", 3.2),
    ("What if light does not arrive smoothly? What if it arrives in lumps? Today, we call each lump a photon.", 4.0),
    ("Every photon carries a fixed amount of energy, and only the colour decides how much. A red photon carries little. A violet one carries more. Its energy is h, times the frequency.", 4.4),
    ("Now go back to our metal. The wave shared its energy among all the atoms. But a photon gives everything to one electron, at once. The others get nothing.", 6.0),
    ("And that is our answer. Faint light brings fewer photons. One hit can free an electron.", 4.0),
    ("And the red light? Every red photon brings too little. You can send billions of them. Each one falls short, and the energy drains away before the next one comes.", 5.6),
])

_scene("11", "Einstein's equation", [
    ("Let's do the accounts. Divide twelve hundred and forty by the wavelength in nanometres. That gives you the resulting photon energy in electron volts. For violet light, four hundred nanometres, that is three point one.", 4.0),
    ("Leaving caesium costs two point one four. What is left? Zero point nine six. That's the most it can carry.", 4.0),
    ("And that is exactly the hill it could just climb: zero point nine six volts.", 3.0),
    ("Now give each part its name, and you have Einstein's equation. Photon energy, minus work function, is the largest kinetic energy.", 4.0),
    ("Why the largest? Because some electrons start deeper inside, and lose a little on the way out. Those are slower. But none is faster.", 4.4),
    ("So every knob now makes sense. Brighter light means more photons, so more electrons. Bluer light brings more energetic photons, so faster electrons. And below the threshold, nothing at all.", 4.6),
])

# ---------------------------------------------------------------------------
# Chapter 6 — The man who did not believe it
# ---------------------------------------------------------------------------

_scene("12", "The man who did not believe it", [
    ("Not everyone was happy. Robert Millikan was sure that Einstein was wrong. He spent about ten years on experiments to test the idea.", 3.0),
    ("Einstein's equation makes a bold prediction. Measure the stopping voltage for many colours, and plot it against the frequency. The points must fall on a straight line.", 4.0),
    ("And they did.", 4.0),
    ("Now change the metal. The line moves sideways, because the price is different. But the slope stays exactly the same.", 4.4),
    ("For every metal, the slope is h, divided by the charge of the electron. So a simple straight line lets you measure Planck's constant.", 4.0),
    ("Millikan had tried to prove Einstein wrong. Instead, he gave him his best evidence. And this work, not relativity, is what Einstein's Nobel Prize names.", 3.4),
])

_scene("13", "Your turn", [
    ("Your turn. The metal is now sodium, and its price is two point seven five. We shine a very bright green light on it, with a wavelength of five hundred nanometres. Do any electrons come out?", 7.4),
    ("Twelve hundred and forty, divided by five hundred, is two point four eight. That is less than two point seven five. So, no electrons. The brightness was a trap.", 4.0),
    ("Now try violet, four hundred nanometres. What is the stopping voltage?", 6.6),
    ("Three point one, minus two point seven five. That gives zero point three five volts.", 3.6),
])

# ---------------------------------------------------------------------------
# Chapter 7 — From your pocket to the Moon
# ---------------------------------------------------------------------------

_scene("14", "Counting photons", [
    ("Some detectors use exactly this effect. One photon frees one electron. That electron hits a plate, and knocks out several more. Then again, and again. From a single photon, an avalanche.", 5.0),
    ("A close cousin of the effect is in your pocket. In a camera chip, a photon sets an electron free inside the silicon. Count the electrons in every pixel, and you have a picture.", 4.4),
    ("In the dark, only a few photons arrive, so the photo looks grainy. Collect more, and it becomes clear.", 4.6),
])

_scene("15", "Sunlight and Moon dust", [
    ("Solar panels use the same cousin. Photons set electrons free inside the panel, and the electrons run through your wires.", 4.4),
    ("And on the Moon, there is no air to stop the ultraviolet. Sunlight knocks electrons off the dust, and the grains become charged.", 4.6),
    ("Scientists think this may even lift the finest dust off the ground. They are still studying it.", 4.4),
])

# ---------------------------------------------------------------------------
# Chapter 8 — Wave or particle?
# ---------------------------------------------------------------------------

_scene("16", "Wave or particle?", [
    ("So, is light just a stream of particles? Careful. The photoelectric effect alone does not fully prove it.", 3.0),
    ("A cleaner test came in nineteen eighty-six. Send one photon at a time to a half-silvered mirror, with a detector on each side. A wave would split, and could set off both.", 4.0),
    ("But the detectors almost never clicked together. One photon, one click. A photon does not split.", 5.0),
    ("And yet, send single photons through two narrow slits. Each one lands as a single dot. But slowly, the dots draw the stripes of a wave.", 7.0),
    ("So light travels like a wave, and it arrives like a particle. We call this wave particle duality.", 4.0),
])

_scene("17", "The last clock", [
    ("One question is left. Is the electron really instant? In twenty eighteen, physicists timed it on a crystal of tungsten.", 3.0),
    ("Some took about forty attoseconds. An attosecond is a billionth of a billionth of a second.", 3.6),
    ("So look at our ruler again. Half a year, said the wave. Less than three billionths of a second, said the first stopwatch. And now, almost nothing at all.", 5.4),
    ("Here is our metal once more, in the same faint light. The energy comes in lumps. One lucky electron catches one. It can leave without saving up.", 5.6),
    ("But now there is a new question. If a wave can act like a particle, could a particle act like a wave?", 4.0),
    ("Thank you for watching. Stay curious.", 4.4),
])
