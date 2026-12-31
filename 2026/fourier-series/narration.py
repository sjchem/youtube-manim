"""Narration source: continuous spoken prose, cut into visual beats.

Each beat is ``(spoken text, visual hold weight)``. A beat's window is the
time its words take at ``PACE`` words per second plus ``weight × HOLD_SCALE``
seconds of visual hold: a tone being played, a clock locking, a countdown.
Beat start times and scene lengths are *derived* from these windows, so
``config.SCENE_DURATIONS`` always matches the script. Scenes hold on a beat
with ``common.beat(scene, t, i)``.

Every number spoken here is checked against the model by
``python -m utils.fourier_data``.

Spelling for the cloned voice: numbers are written out in words, symbols as
they are read aloud ("c n", "e to the minus i n omega naught t", "pi over
four", "x plus i y").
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
# Chapter 1 — The sound mystery
# ---------------------------------------------------------------------------

_scene("01", "Three sounds, one wave", [
    ("Watch these circles. Nothing but circles, each turning at its own steady speed.", 3.4),
    ("Now listen to three simple sounds. The first hums two hundred and twenty times a second.", 3.0),
    ("The second is three times as fast. The third, five times as fast.", 4.2),
    ("Each one alone is simple. Almost boring. But play them together, and something new appears: one richer sound, and one tangled wave.", 3.6),
    ("Now imagine you never heard the three ingredients. All you have is this wave. Could you reverse the process, and find exactly what is hiding inside?", 2.6),
    ("That is our question today. Can we find the simple motions hiding inside a complicated pattern, and then use them to rebuild it?", 3.4),
    ("Welcome to Data Alchemist. This is Fourier series: how simple waves build a complex world.", 3.0),
])

_scene("02", "Fourier's bold claim", [
    ("In eighteen oh seven, the French mathematician Joseph Fourier was studying how heat spreads through metal.", 2.4),
    ("He made a bold claim: almost any repeating pattern, however jagged, can be built by adding simple waves.", 2.6),
    ("Leading mathematicians doubted him. Smooth waves building a sharp corner? Surely not. We will test that claim ourselves.", 2.4),
    ("Last time, Taylor series built a curve from everything known at a single instant. Fourier works the other way: he uses one whole repeat of the pattern.", 3.0),
    ("Here is our plan. First, a simple wave and its hidden clock. Then a machine that unmixes waves. Then sharp corners, drawings, and the real world.", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 2 — Simple waves, complex patterns
# ---------------------------------------------------------------------------

_scene("03", "A clock and its shadow", [
    ("Start with the simplest motion there is: an arrow turning at a steady speed, like the hand of a clock.", 2.0),
    ("Follow only its height. Let time slide past, and the height draws a wave: a sine wave.", 3.6),
    ("Seen in three dimensions, the turning arrow traces a spring through time. Look at the spring from the side, and there is our wave.", 4.4),
    ("You may have ridden one. The London Eye is a wheel sixty metres in radius that turns once in about thirty minutes. A capsule's height rises and falls as this same wave.", 3.0),
    ("Every clock has three settings. Its size sets how tall the wave is: the amplitude.", 2.6),
    ("Its speed sets how often the wave repeats: the frequency. For sound, that is the pitch.", 2.6),
    ("And its starting angle sets where the wave begins: the phase. A quarter turn head start slides the whole wave along.", 3.0),
])

_scene("04", "Clocks on clocks", [
    ("Now the trick. Put a second clock on the tip of the first, and a third on the tip of the second.", 2.4),
    ("The first turns once. The second turns three times, and is a third as long. The third turns five times, and is a fifth as long.", 3.4),
    ("Follow the height of the last tip. The three waves add, point by point, into one shape. It is our tangled sound from the start.", 4.0),
    ("Adding waves like this is called superposition. It is why a flute and a clarinet can play the same note and still sound different.", 2.0),
    ("Both repeat two hundred and twenty times a second. But each mixes in its own set of faster waves, called harmonics. Listen.", 5.0),
    ("So adding waves is easy. The hard question is the reverse: given only the final wave, how do we find the clocks?", 2.6),
])

# ---------------------------------------------------------------------------
# Chapter 3 — The Frequency Lock Machine
# ---------------------------------------------------------------------------

_scene("05", "Freezing a fan", [
    ("Here is a clue from everyday life. A fan turns ten times a second, far too fast to follow.", 2.2),
    ("Now light it with a strobe, a lamp that flashes ten times a second. Every flash catches the blades in the same place. The fan seems frozen.", 3.8),
    ("Flash a little slower, nine and a half times a second, and the fan seems to creep forward, half a turn each second.", 3.6),
    ("There is another way to freeze it. Instead of flashing, turn the camera with the fan, at exactly its speed. In the turning camera's view, the fan stands still.", 3.8),
    ("Mathematicians call this a rotating frame. Keep that turning camera in mind: it is the key to unmixing waves.", 2.2),
])

_scene("06", "The frequency lock", [
    ("Back to our three clocks. Their tip traces this looping path: the hidden motion behind our sound.", 2.6),
    ("Now add a camera that turns at a speed we choose, and watch everything through it.", 2.0),
    ("Set the camera to one turn per cycle. The first clock freezes. The others keep spinning.", 3.8),
    ("Before we turn the dial to two, predict: which clock will freeze?", 4.4),
    ("None of them. No clock turns twice per cycle, so nothing locks.", 3.0),
    ("At three, the gold clock freezes. At five, the coral one. Each hidden clock freezes when the camera matches its speed.", 5.2),
    ("That is the frequency lock. To find a hidden motion, we don't chase it. We move with it.", 2.6),
])

_scene("07", "Average away the rest", [
    ("But the clocks are tangled together in one moving tip. How do we read off just the frozen one?", 2.0),
    ("Lock the camera at three. Now take snapshots of the tip at twenty-four evenly spaced moments in one full cycle.", 3.8),
    ("Look at one spinning clock alone. Its snapshots spread evenly around a circle, so their average sits exactly at the centre.", 3.8),
    ("The same happens to every clock that spins in the camera's view. Over a whole cycle, they average to zero.", 2.8),
    ("Only the frozen clock looks the same in every snapshot, so it survives. The average lands right on its tip: size one third, starting angle zero.", 4.0),
    ("With the camera at two, the average lands on the centre: no clock there. Lock, then average. That is how we take a pattern apart.", 3.2),
])

# ---------------------------------------------------------------------------
# Chapter 4 — The hidden geometry
# ---------------------------------------------------------------------------

_scene("08", "Waves are arrows", [
    ("Why does this work so cleanly? It helps to think of a wave as an arrow.", 1.8),
    ("Take an ordinary arrow, three across and two up. To find how far across it goes, drop it onto the across direction. You get three.", 3.0),
    ("That works because across and up are perpendicular: moving up never changes how far across you are.", 2.2),
    ("Waves have their own version: multiply two waves point by point, then average. Try a one-times wave against a three-times wave.", 2.6),
    ("Above zero and below zero, in equal amounts. The average is exactly zero. These two waves are perpendicular.", 3.8),
    ("But a wave times itself is never negative, so its average is positive: one half.", 3.0),
    ("Now test our sound. Against a two-times wave, the average is zero: no such ingredient. Against a three-times wave, it is one sixth, half of the hidden size, one third.", 4.0),
    ("So each harmonic is its own perpendicular direction, and finding an ingredient is just reading off a coordinate.", 2.4),
])

_scene("09", "The two Fourier equations", [
    ("Now we can write the machine in symbols. The pattern is f of t, repeating every T seconds.", 1.8),
    ("Multiply it by the backwards-turning camera, e to the minus i n omega naught t. Then average over one full period.", 3.0),
    ("The result, c n, is the n-th hidden clock: its length is the size, and its angle is the starting angle.", 3.0),
    ("Rebuilding is the reverse: set every clock spinning at its own speed and add them all. Under mild conditions, the sum is the pattern.", 2.8),
    ("A real sound only moves up and down, so its clocks come in mirror pairs, turning opposite ways. Their sideways motions cancel, leaving a sine or a cosine.", 3.6),
    ("That gives the textbook form, with a n and b n. To find b n, multiply by the matching sine, average, and double.", 2.8),
    ("Feed in our mystery sound. The machine reads one, zero, one third, zero, one fifth. Exactly the clocks we hid.", 4.2),
    ("A radio does something related: it locks onto one station's frequency, and the other stations average away.", 2.2),
])

# ---------------------------------------------------------------------------
# Chapter 5 — Making the impossible
# ---------------------------------------------------------------------------

_scene("10", "Building a square wave", [
    ("Those sizes, one, one third, one fifth, follow a pattern. What if we keep going, one seventh, one ninth, forever?", 2.4),
    ("Each new wave is smooth. So predict: can smooth waves ever build a sharp jump?", 4.0),
    ("Watch. With five waves, the tops flatten. With twenty, the sides get steep. With one hundred, it is almost a perfect square.", 5.0),
    ("Only odd harmonics, sizes one over n. That is the recipe for a square wave whose top step sits at pi over four.", 2.6),
    ("What happens right at the jump? Every sine is zero there, so the series lands on the midpoint, halfway between top and bottom.", 2.8),
    ("Your turn. At the middle of the top step, every sine is plus one or minus one. What does the recipe add up to?", 5.0),
    ("One, minus a third, plus a fifth, minus a seventh, and so on, closes in on pi over four. The square wave hands us a famous series for pi.", 3.6),
])

_scene("11", "The stubborn overshoot", [
    ("But look closely at the edge of the jump. The sum overshoots, then ripples.", 2.6),
    ("More waves should fix that. Five waves: the overshoot is about nine percent of the jump.", 2.6),
    ("Twenty waves: still about nine percent, just narrower. One hundred waves: narrower again, and still about nine percent.", 4.0),
    ("This is the Gibbs phenomenon. Every finite sum overshoots. The ripple squeezes toward the jump, so at any point away from it, the series still settles on the square.", 2.8),
    ("You may have seen its cousin: faint ripples beside sharp edges in heavily compressed pictures.", 2.0),
    ("Here is how Fourier differs from Taylor. Taylor, at the middle of a step, sees a perfectly flat line. Every derivative there is zero, so it never learns about the jump.", 3.4),
    ("Fourier looks at the whole cycle at once. Local knowledge, against global knowledge.", 2.6),
])

# ---------------------------------------------------------------------------
# Chapter 6 — Drawing with invisible clocks
# ---------------------------------------------------------------------------

_scene("12", "Drawing with clocks", [
    ("If clocks can rebuild a wave, could they rebuild a drawing?", 2.6),
    ("Trace this music symbol with a pen, round and round. Its across position repeats, and so does its up position.", 3.0),
    ("Combine the two into one complex number, x plus i y, just like in our complex numbers lesson. Now the pen is one repeating pattern in the plane.", 2.8),
    ("Run the lock machine on it. This time the clocks can turn both ways, counterclockwise and clockwise.", 2.2),
    ("One clock draws a circle. Five clocks, a lumpy blob. Twenty-five clocks, and the notes appear.", 5.0),
    ("One hundred clocks, and even the sharp corners snap into place.", 7.0),
])

_scene("13", "Frequency layers", [
    ("Let's sort the clocks into layers: the slow ones, the middle ones, and the fast ones.", 2.2),
    ("The slow layer alone draws the broad shape: where the notes sit, and how big they are.", 3.0),
    ("Add the middle layer: the stems, the beam, the rounded heads.", 3.0),
    ("Add the fast layer: crisp corners and fine edges.", 3.0),
    ("Now flip the switch the other way. Turn off the slow clocks, and the drawing collapses into a small tangle. Fine detail has nothing to sit on without the broad shape.", 3.4),
    ("Here is the payoff. Out of one thousand and twenty-four clocks, just the biggest twenty already carry ninety-nine percent of the motion. Keeping the few big clocks is the heart of compression.", 3.4),
    ("So, our question. Yes: lock and average to find the hidden clocks, then add them back to rebuild the pattern. A sound, a square, even a drawing.", 3.6),
])

# ---------------------------------------------------------------------------
# Chapter 7 — One idea across worlds
# ---------------------------------------------------------------------------

_scene("14", "Heat in a ring", [
    ("Now the problem where it all began. Take a metal ring, one half at one hundred degrees, the other half at zero.", 2.6),
    ("Around the ring, the temperature is a square wave. So it is made of the same odd harmonics we just built.", 2.6),
    ("Fourier found that heat treats each harmonic separately. Each one simply fades, keeping its shape.", 2.4),
    ("Predict: which fades fastest, the slow wave or the fast ones?", 4.0),
    ("The fast ones. The three-times harmonic fades nine times faster than the first. The five-times harmonic, twenty-five times faster.", 3.2),
    ("So the sharp edges melt first, leaving one gentle wave, which slowly flattens to fifty degrees everywhere.", 4.0),
    ("That is why Fourier invented his series: one hard problem became many easy ones.", 2.2),
])

_scene("15", "Pictures and particles", [
    ("The same idea lives in your phone's photos. A picture is a pattern of brightness across space, so it has slow waves and fast waves too.", 2.2),
    ("Keep a quarter of the wave ingredients: the planet barely changes, and the stars soften. Keep one in sixteen: the tiny stars almost vanish. Keep one in sixty-four: only the broad shapes remain.", 4.4),
    ("JPEG uses a close cousin, the discrete cosine transform, on small eight by eight tiles. It keeps the fine waves only roughly, because your eye barely notices them.", 2.4),
    ("Physics uses it too. In quantum mechanics, a particle is described by a wave.", 1.6),
    ("One pure wave is spread out everywhere. Add five nearby waves, and bumps form. Add twenty-five, and they cancel almost everywhere, except in one small region: a particle-like packet.", 4.4),
    ("To make something sit in one place, you need a spread of many waves. That idea sits at the heart of the uncertainty principle.", 2.6),
])

# ---------------------------------------------------------------------------
# Chapter 8 — The final revelation
# ---------------------------------------------------------------------------

_scene("16", "The hidden clocks revealed", [
    ("Let's return to where we began: the tangled wave from the start.", 1.8),
    ("Scan it with a frequency X-ray. Turn it sideways, and three layers appear, one behind the other.", 4.4),
    ("One times, size one. Three times, size one third. Five times, size one fifth. Listen to each again.", 6.0),
    ("Put them back together, and the original sound returns.", 3.0),
    ("In one picture: a clock makes a sine wave. Lock and average finds each clock. Adding the clocks rebuilds the pattern. Odd sizes build a square. Slow clocks give shape, fast clocks give detail.", 4.4),
    ("So what did Fourier really discover? Not just a way to separate waves, but another way of looking at patterns.", 2.0),
    ("In one view, we see complexity. In the other, simple clocks working together. The pattern hasn't changed. Only our perspective has.", 3.4),
    ("Next time: what if the pattern never repeats? That leads to the Fourier transform. Thanks for watching Data Alchemist. Subscribe, and stay curious.", 3.6),
])
