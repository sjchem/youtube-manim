"""Narration source: continuous spoken prose, cut into visual beats.

Each beat is ``(spoken text, visual hold weight)``. A beat's window is the
time its words take at ``PACE`` words per second plus ``weight × HOLD_SCALE``
seconds of visual hold: a 3D camera move, a reveal, a moment to look.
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

PACE = 2.75      # words per second used to size each beat's window
TRANSITION = 0.55   # closing fade of every scene, seconds
HOLD_SCALE = 0.66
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
# Chapter 1 — Dust that wouldn't fall
# ---------------------------------------------------------------------------

_scene("01", "Dust that wouldn't fall", [
    ("January, nineteen sixty-eight. A robot is standing on the Moon, and the Sun has just gone down. There's no air up there to glow, so the sky should go black at once.", 3.6),
    ("But its camera sees a thin line of light, hanging above the horizon.", 3.4),
    ("One possibility is stranger still. Tiny grains of dust may be hanging just above the ground, with no wind.", 3.0),
    ("And the thing that lifts it may be light itself. Sunlight knocks tiny electrons out of the grains. That leaves the dust electrically charged, and charged grains push each other away.", 3.8),
    ("So let's go closer. One grain. One electron. And very faint light. If light shares its energy out slowly, this electron should wait. It must soak up energy for months before it can leave.", 4.2),
    ("It's already gone.", 3.6),
    ("Why didn't it have to wait? It took a genius, and one very stubborn doubter, to answer that. And the answer changed what we think light is.", 3.2),
])

_scene("02", "This is PsiField", [
    ("This is PsiField. And this is the story of the electron that left too early.", 5.0),
    ("On the way, you'll see a secret hiding inside a spark, a workshop built inside a glass bulb, and a man who spent ten years testing an idea he didn't believe. Then we'll come back for the dust.", 4.0),
])

# ---------------------------------------------------------------------------
# Chapter 2 — The price of leaving
# ---------------------------------------------------------------------------

_scene("03", "The price of leaving", [
    ("Start with something you can hold. A coin will do. Zoom in far enough, and the metal turns into a neat crowd of atoms. And between them runs a sea of loose electrons, racing about.", 4.4),
    ("They can go anywhere they like. Except out.", 2.8),
    ("Watch one try. The moment it gets away, the metal pulls it back. It's like jumping. You leave the ground, and then the ground wins.", 4.2),
    ("To escape for good, an electron needs enough energy to break free. Every material sets its own price. Physicists call that price the work function.", 3.8),
    ("For some metals, like caesium, the price is low. For platinum, it's more than twice as high. But no metal lets its electrons go for free. So who pays? Sometimes, light does.", 4.4),
])

_scene("04", "The crack in the spark", [
    ("The first clue came to a man who was looking for something else. In eighteen eighty-seven, Heinrich Hertz made a big electric spark. Across the room, a broken ring of wire answered, with a tiny spark of its own.", 4.2),
    ("Something invisible had crossed the gap. Hertz had found radio waves. They bounced and bent just like light. So light had to be a wave too. Case closed.", 3.4),
    ("But that tiny spark was hard to see, so he put it inside a dark box. And it got weaker.", 3.6),
    ("He tried one thing after another. A sheet of glass weakened the spark. A sheet of quartz didn't. The difference was ultraviolet, light our eyes can't see. Glass stops most of it. Quartz lets it through.", 4.4),
    ("So invisible light was helping the spark to jump. Hertz wrote down what he saw, offered no theory, and went back to his waves.", 2.8),
    ("He died at thirty-six. He never learned what he had found. In the same experiment that made light a wave, there was already a crack in that idea.", 4.0),
])

# ---------------------------------------------------------------------------
# Chapter 3 — What a wave would do
# ---------------------------------------------------------------------------

_scene("05", "What a wave would do", [
    ("So, light is a wave. What should a wave do to an electron? Think of the sea. Waves roll in, and they wash over every pebble on the beach. No pebble gets the whole wave. Each one gets a small, equal share.", 4.2),
    ("Now here's our metal, as a wave would treat it. Each column is the energy one atom has collected. The sheet of glass above them is the price of leaving. The light comes in, and all the columns rise together.", 4.6),
    ("Bright light fills them quickly. Faint light fills them slowly. So take light about a hundred times fainter than a full Moon, and work out the wait.", 2.8),
    ("About half a year.", 3.6),
    ("So the wave makes three promises. Brighter light hits harder. Any colour works, if you're patient. And in faint light, the electron has to wait.", 3.6),
    ("Light was about to break all three.", 2.4),
])

# ---------------------------------------------------------------------------
# Chapter 4 — Three broken promises
# ---------------------------------------------------------------------------

_scene("06", "Brighter isn't harder", [
    ("Here's how you test them. Take a glass tube, and pump out the air. Light hits the first plate. Electrons fly across to the second. A meter measures the flow.", 4.4),
    ("In nineteen oh two, Philipp Lenard turned up the brightness. What would you expect? A bigger wave should throw the pebbles harder.", 3.4),
    ("More electrons came out. A lot more. But they weren't any faster.", 4.0),
    ("Line them up and let them race. On top, faint light. Below, bright light. The crowd is bigger, but the fastest ones finish together.", 5.0),
    ("Imagine a storm at sea that throws ten times more pebbles, and every one of them lands just as gently as before. That's not what waves do.", 3.2),
])

_scene("07", "The wrong colour", [
    ("Now change the colour. Shine red light on the metal. Nothing. Make it a hundred times brighter. Still nothing. You could leave that lamp on all night.", 4.4),
    ("So switch it off, and take a violet lamp instead, so faint you can hardly see it. And there they go.", 3.8),
    ("Let's lay out the whole rainbow, and let every colour shine on the same metal. On this side, silence. Then there's a sharp border. And past it, the electrons jump. The further you go, the higher they fly.", 5.6),
    ("So a blinding red lamp loses to a whisper of violet. For a wave, that makes no sense. Somehow, the colour of the light matters more than how much of it there is.", 3.4),
])

_scene("08", "Too early", [
    ("And the wait? That's the strangest part. People dimmed their lamps again and again, and looked for the delay. Later, in nineteen twenty-eight, Ernest Lawrence and Jesse Beams timed it, with very short flashes of light.", 3.6),
    ("Here's a road through time. At every gate, the time gets ten times shorter. We start at half a year. This is when the wave says the electron should leave.", 3.8),
    ("A day. An hour. One second. A thousandth of a second. A millionth. And here, at three billionths of a second, is the stopwatch. By now, the electrons were already out.", 7.0),
    ("That's more than a million billion times too early. You can't fix that with a small correction. Something in the story of light had to go.", 3.6),
])

# ---------------------------------------------------------------------------
# Chapter 5 — The reckless idea
# ---------------------------------------------------------------------------

_scene("09", "The reckless idea", [
    ("The way out had already been found, in nineteen oh five, by a clerk in a patent office. He was twenty-six years old. His name was Albert Einstein.", 3.4),
    ("He asked a simple question. What if light doesn't pour in, like water from a tap? What if it arrives in separate drops, like rain?", 5.0),
    ("A lamp looks smooth to us. But so does heavy rain, from far away. Come closer, and there are only drops.", 3.4),
    ("Today, we call each drop a photon. And the colour decides how much energy it carries. A red photon carries a little. A violet photon carries more.", 4.2),
    ("In symbols, the energy is h times the frequency. The frequency is how fast the light ripples, and h is a tiny number called Planck's constant.", 3.8),
    ("And brighter light? That doesn't mean bigger drops. It just means more of them.", 3.6),
    ("It was simple, and almost nobody believed it. Everyone knew that light was a wave. Years later, an American physicist called it the bold, not to say the reckless, hypothesis. And he set out to test it.", 3.4),
])

_scene("10", "A machine shop in a bulb", [
    ("His name was Robert Millikan. He had already measured the charge of the electron, with tiny drops of oil. He was one of the most careful experimenters alive. And he expected Einstein to be wrong.", 3.4),
    ("But the test was painfully hard. Metal doesn't stay clean. Even in a good vacuum, a thin skin forms on it, and that skin spoils everything.", 3.4),
    ("So he built a workshop inside a glass bulb. On a wheel, three soft metals: sodium, potassium and lithium. And beside them, a tiny knife, driven from outside by a magnet.", 4.6),
    ("Shave off a thin slice, and underneath is perfectly fresh metal. Turn the wheel. Now let the light in, and measure, before the skin comes back.", 5.4),
    ("He called it a machine shop in a vacuum. And he kept at it for years. In his own words, ten years of testing and changing and learning, and sometimes blundering.", 3.4),
])

_scene("11", "The straight line", [
    ("But how do you measure how hard an electron was kicked? You build it a hill. This one is made of voltage, and it pushes electrons back. Slow ones roll down again. Fast ones get over.", 4.6),
    ("Now raise the hill, until even the fastest one only just fails. That height tells you its energy.", 4.4),
    ("Einstein's idea makes a sharp prediction here. Step through the colours, and the hill you need must grow in a perfectly straight line.", 3.6),
    ("So Millikan measured one colour. Then another. And another.", 5.0),
    ("A straight line.", 3.4),
    ("And its slope gave him Planck's constant, with a precision of about half a percent. It was the best value anyone had. The man who expected Einstein to be wrong had just shown that his equation was right.", 3.4),
    ("And he still didn't believe the reason. In the same paper, he wrote that the theory behind it had been pretty generally abandoned.", 3.2),
])

# ---------------------------------------------------------------------------
# Chapter 6 — Why it didn't wait
# ---------------------------------------------------------------------------

_scene("12", "Why it didn't wait", [
    ("So let's go back to our electron, and ask again. Why didn't it have to wait?", 2.8),
    ("On the left, light as a wave. Everyone gets a little, and everyone waits. On the right, the same faint light, as photons. Watch the right side.", 5.6),
    ("One photon. One electron. The whole price, paid at once.", 4.2),
    ("And that's the answer. The electron never saved up. Faint light doesn't bring weaker hits. It brings fewer hits. And one hit is enough.", 4.4),
    ("Now everything falls into place. Brighter light brings more photons, so more electrons, but no faster ones. But every red photon carries too little energy. You can send billions of them. Each falls short of what an electron needs to escape in a single hit.", 5.0),
    ("You already know this one from summer. Sit by a glowing heater all evening, and you'll never get a sunburn. Its photons carry too little energy. Ultraviolet photons from the Sun carry more, and a single one can damage a molecule.", 4.4),
    ("So take the energy of one photon. Subtract the price of leaving. What's left is the most energy an electron can carry away. That's Einstein's equation.", 4.6),
])

_scene("13", "Two prizes and a memory", [
    ("In nineteen twenty-two, Einstein was given a Nobel Prize. Most people guess it was for relativity. But the citation names this: his law of the photoelectric effect.", 3.8),
    ("A year later, it was Millikan's turn. And in his Nobel lecture, he admitted that his result had come out contrary to his own expectation.", 3.4),
    ("Not everyone was so honest with himself. Philipp Lenard, whose experiments had shown the puzzle in the first place, never forgave Einstein for solving it. He joined the Nazis, and attacked what he called Jewish physics.", 3.4),
    ("As for Millikan, something very human happened. In nineteen fifty, at eighty-two, Millikan published the story of his life. In that version, his experiment had simply proved that photons exist. The years of doubt were gone.", 3.8),
    ("It's easy to smile at that. But he did something hard. He was sure of an answer. Nature told him no. And he published it anyway.", 3.6),
])

# ---------------------------------------------------------------------------
# Chapter 7 — So what is light?
# ---------------------------------------------------------------------------

_scene("14", "So what is light?", [
    ("So light is a stream of tiny bullets? Careful. That's the most common mistake in this whole story.", 3.0),
    ("Send light through two narrow slits, so faint that the photons come one at a time. Each one lands as a single dot. Here. And here. It looks completely random.", 5.4),
    ("But be patient. After thousands of dots, stripes appear. And stripes are what you get when waves overlap.", 5.6),
    ("The dots land one by one, but together they make a wave pattern. It isn't a tiny ball, and it isn't a ripple on a pond. It's something we have no everyday word for.", 3.8),
    ("And to be fair to the doubters, the electron that left early doesn't prove photons all by itself. Cleaner proof came in nineteen eighty-six. A single photon meets a half mirror, with a detector on each side. And the two almost never click together. A photon doesn't split.", 5.0),
])

_scene("15", "From your pocket to the Moon", [
    ("You've probably used this idea today. In your phone's camera, a photon sets an electron free inside a chip. Count the electrons in every pixel, and you have a picture.", 5.0),
    ("A solar panel uses the same trick, and sends the electrons down a wire. And your eye counts photons too. In deep darkness, a single photon can set off a single cell at the back of your eye.", 4.4),
    ("And the Moon? There's no air to stop the ultraviolet. So it hits the dust directly, and electrons really do fly off. In twenty sixteen, a team in Colorado tried it in the lab. Under ultraviolet light, dust grains jumped several centimetres high.", 5.4),
    ("But the case isn't closed. When a NASA probe went looking for dust high above the Moon, it found far less than people expected. How that dust really moves is still an open question.", 3.8),
    ("And it matters. Moon dust clung to the Apollo astronauts, clogged their equipment, and wore at their suits. Whoever goes back will have to live with it.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 8 — The last clock
# ---------------------------------------------------------------------------

_scene("16", "The last clock", [
    ("One last clock. In twenty eighteen, physicists timed electrons leaving a crystal of tungsten. Some took about forty attoseconds. An attosecond is a billionth of a billionth of a second.", 5.0),
    ("So leaving does take a moment. It just doesn't take half a year.", 3.2),
    ("Now picture it once more. The Sun is down. There's a thin line of light on the horizon. And in one grain of dust, one electron catches one photon.", 5.0),
    ("It never left too early. We just had the wrong idea about light.", 5.0),
    ("Thank you for watching. Stay curious.", 7.0),
])
