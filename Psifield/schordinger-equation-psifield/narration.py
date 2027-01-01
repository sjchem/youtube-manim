"""Narration source: continuous spoken prose, cut into visual beats.

Each beat is ``(spoken text, visual hold weight)``. A beat's window is the
time its words take at ``PACE`` words per second plus ``weight × HOLD_SCALE``
seconds of visual hold: a 3D camera move, a reveal, a moment to look.
Beat start times and scene lengths are *derived* from these windows, so
``config.SCENE_DURATIONS`` always matches the script. Scenes hold on a beat
with ``common.beat(scene, t, i)``.

Every number spoken here is checked against the model by
``python -m utils.wave_data``.

Spelling for the cloned voice: numbers are written out in words.
"""

from __future__ import annotations

import re

PACE = 2.75      # words per second used to size each beat's window
TRANSITION = 0.55   # closing fade of every scene, seconds
HOLD_SCALE = 0.72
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
# Chapter 1 — The Sun shouldn't shine
# ---------------------------------------------------------------------------

_scene("01", "The Sun shouldn't shine", [
    ("This is the Sun. And by the laws of physics that people trusted in nineteen twenty-five, it should be dark.", 5.0),
    ("Dive in, and you can see the problem. Deep in the core, protons are flying around in a heat of more than fifteen million degrees.", 4.6),
    ("The Sun shines because protons join together. But protons push each other away. So they rush in, they slow down, and they turn back.", 4.6),
    ("To join, they have to get close. In the old picture, even the Sun isn't hot enough. Repulsion acts like a wall, and they turn right back.", 3.8),
    ("So the Sun should go out. It should never have been lit at all.", 4.0),
    ("But it shines. So something is getting through that wall.", 6.0),
    ("In nineteen twenty-six, one line of mathematics explained how. The man who wrote it could describe this wave perfectly. He just didn't know what was waving.", 4.4),
])

_scene("02", "This is PsiField", [
    ("This is PsiField. And this is the story of the strangest wave we've ever found.", 5.0),
    ("We'll ride it through a wall. We'll find out why it needs a number that people call imaginary. And we'll ask the question that split the founders of quantum physics. What is actually waving? Then we'll come back, and switch the Sun on again.", 3.8),
])

# ---------------------------------------------------------------------------
# Chapter 2 — Two things that can't exist
# ---------------------------------------------------------------------------

_scene("03", "A hill too high", [
    ("Let's look at that wall. It isn't made of anything. It's a push. The closer two protons get, the harder they push apart. So picture a hill, and a proton rolling up it like a ball.", 4.6),
    ("If that hill were as tall as Mount Everest, a typical proton in the Sun's core would climb about twenty metres. Then it would roll back down.", 5.4),
    ("But surely a few of them are much faster? Count every proton in the whole Sun. You wouldn't expect even one with enough energy to go over the top.", 4.2),
    ("And yet an astronomer named Arthur Eddington was sure that stars shine by joining atoms together. His critics said that the stars aren't hot enough. He told them to go and find a hotter place.", 4.4),
    ("He couldn't say how it worked. He printed that reply in nineteen twenty-six. And in the same year, the answer arrived, from someone who wasn't thinking about stars at all.", 3.6),
])

_scene("04", "The atom that should die", [
    ("He was worried about something much smaller. The atoms that you're made of.", 3.6),
    ("People used to picture an atom as a tiny solar system, with an electron circling a nucleus. It's a lovely picture. And it can't be right.", 4.2),
    ("A charge that goes round in circles gives off light, and that costs energy. So the electron should spiral inwards, faster and faster, and crash.", 4.6),
    ("It would take about sixteen trillionths of a second. Every atom in your body, gone before you could blink.", 4.2),
    ("So now two things are broken. Atoms shouldn't last, and the Sun shouldn't shine. It turns out that both have the same cure.", 3.4),
    ("In nineteen twenty-four, a young French prince named Louis de Broglie suggested something wild. What if an electron isn't a little ball at all? What if it travels as a wave?", 4.2),
    ("Bend that wave around an atom, and it has to meet up with itself. Three waves fit. Four waves fit. Three and a half don't. Suddenly, an atom has rules.", 5.0),
])

# ---------------------------------------------------------------------------
# Chapter 3 — One line in the snow
# ---------------------------------------------------------------------------

_scene("05", "A wave without an equation", [
    ("In Zurich, a physicist named Erwin Schrödinger gave a talk about this idea. As a student in the room remembered it, a colleague called it childish. If you want to talk about waves, he said, you need a wave equation.", 4.0),
    ("Schrödinger didn't have one. Nobody did.", 3.0),
    ("That Christmas, he went up into the Swiss Alps, with de Broglie's wave still on his mind. He was thirty-eight years old, in a field that was full of twenty-year-olds.", 7.0),
    ("Think of a guitar string. Pluck it, and it can't do whatever it likes. It's held at both ends, so only certain shapes fit, and each shape has its own note.", 4.8),
    ("He wanted that kind of rule for an electron. Something that tells the wave how to bend, and how to move. By the end of January, his first paper was finished. By June, he had the whole thing.", 4.0),
])

_scene("06", "What the equation says", [
    ("Here it is. Don't worry about the symbols. This line says just one thing, and you can watch it happen.", 4.0),
    ("Start with the wave itself. Physicists write it with a Greek letter, psi. Yes, that's where this channel gets its name.", 3.4),
    ("This part asks how sharply the wave bends. A slow electron makes long, lazy curls. A fast one makes tight ones.", 5.0),
    ("This part is the land that it's moving through. A valley. A hill. For two protons in the Sun, it's that enormous hill.", 4.4),
    ("And on the other side, how the wave changes from one moment to the next. So the whole thing says this. Tell me how the wave bends, and what land it's in, and I'll tell you what it does next.", 4.6),
    ("That's all. And from that one rule come the colours of atoms, the strength of steel, and the chips inside your phone.", 3.8),
    ("But look at the very first letter. It's an i. And that one letter made Schrödinger miserable.", 4.0),
])

# ---------------------------------------------------------------------------
# Chapter 4 — Why is there an i?
# ---------------------------------------------------------------------------

_scene("07", "Why is there an i?", [
    ("To see why it's there, let's try to live without it. Here's an ordinary wave, held between two walls. Up and down. Up and down.", 4.6),
    ("Now watch closely. There. For one instant, the whole wave is flat. There's nothing, anywhere. And that's a disaster. Where did the electron go?", 5.6),
    ("An electron doesn't vanish and come back. So when the wave goes down, it must have somewhere else to go. Not up. Not down. Sideways.", 4.0),
    ("Look at it from the side. It was never going flat. It was turning, like a skipping rope. You were only watching its shadow.", 7.4),
    ("When one shadow shrinks, the other one grows. And the rope itself never disappears.", 5.0),
    ("Now let the wave travel. Each piece turns a little later than its neighbour. And the rope winds itself up into this.", 9.0),
    ("This corkscrew plots two parts of the electron wave along a line. Each point has a value. Multiplying by i rotates that value by a quarter turn.", 5.0),
])

_scene("08", "The number that means turn", [
    ("So why the strange name? Think of a number as an arrow. Multiply it by minus one, and the arrow turns around. That's half a turn.", 4.2),
    ("Then which number makes a quarter turn? Do it twice, and you must land on minus one. No ordinary number can do that. So people invented one, and called it i.", 5.0),
    ("In sixteen thirty-seven, René Descartes called numbers like this imaginary. It wasn't a compliment, and the name stuck. But there's nothing ghostly about it. It's a quarter turn.", 3.8),
    ("Schrödinger couldn't stand it. In June, nineteen twenty-six, he wrote to the great physicist Hendrik Lorentz that it was unpleasant to use these numbers, and that his wave must surely be an ordinary one underneath.", 4.0),
    ("About two weeks later, he finished the last paper of the series. The i was still in it.", 4.0),
    ("Compare these two waves using the same reference for energy. Here, the higher-energy wave turns faster. The difference between their turning rates tells us the difference in energy.", 5.6),
])

# ---------------------------------------------------------------------------
# Chapter 5 — The atom, rebuilt
# ---------------------------------------------------------------------------

_scene("09", "The atom, rebuilt", [
    ("Let's give our dying atom a turning wave. Wrap it around the nucleus, and let go.", 4.0),
    ("The nucleus pulls the wave in. But if you squeeze a wave into a smaller space, it has to bend more sharply. And bending costs energy.", 4.4),
    ("So there's a size where the pull and the bending balance. The wave settles there, and it can't get any smaller. The atom doesn't crash. And that's why you're still here.", 4.0),
    ("And this is what it looks like, calculated from the equation. This is hydrogen, the simplest atom there is.", 6.0),
    ("Give it more energy, and new shapes appear. These aren't the paths of a little ball. They're the wave itself, standing around the nucleus, and turning.", 8.0),
    ("Each shape has its own energy. When the wave drops from one to another, it gives off light of one exact colour. Hydrogen's most famous one is this red. You'll find it in photographs of glowing clouds between the stars.", 4.6),
    ("Schrödinger's equation got those colours right. So the wave had to be telling the truth. But it was a wave of what?", 3.6),
])

# ---------------------------------------------------------------------------
# Chapter 6 — What is actually waving?
# ---------------------------------------------------------------------------

_scene("10", "A wave of what?", [
    ("Ocean waves are water. Sound waves are air. So what's this one made of?", 4.4),
    ("Schrödinger thought he knew. He believed that the electron really was smeared out, like a small cloud of electric charge. The wave was the electron.", 4.0),
    ("All right. Let the cloud go, and follow the equation. It spreads out. And it doesn't stop.", 5.0),
    ("Start with an electron wave as wide as an atom. After one second in empty space, its cloud would be more than a thousand kilometres wide.", 5.4),
    ("But nobody has ever caught a thousand-kilometre electron. Whenever you look for it, you find one tiny dot, in one place. Always.", 4.6),
    ("So the wave goes everywhere, and the electron turns up somewhere. How can both be true?", 4.0),
])

_scene("11", "One dot at a time", [
    ("Here's an experiment that shows it. Send a wave at a plate with two narrow openings. It goes through both of them, and then the two halves overlap.", 6.0),
    ("Now send electrons, one at a time. Each one lands as a single dot. Here. And here. There's no pattern at all.", 5.0),
    ("So keep going. A hundred. A thousand.", 7.0),
    ("Stripes. Every electron arrived alone. And together, they drew the wave.", 5.0),
    ("Physicists in Italy, and later Japan, used a thin wire to split the electron wave. They saw the same stripes build up dot by dot.", 3.8),
    ("So the wave can't tell you where the electron will be. But it knows something.", 3.6),
])

_scene("12", "The footnote", [
    ("The answer came in the summer of nineteen twenty-six, from Max Born, in Germany.", 3.8),
    ("He was working out how electrons bounce off atoms. He wrote that the wave must give a probability. Then he spotted a mistake, and repaired it in a footnote. The chance comes from taking the wave's size and squaring it.", 4.2),
    ("So take our corkscrew, and measure how far it reaches from the middle. Then square that. Where the corkscrew is wide, you're likely to find the electron. Where it's thin, you almost never will.", 6.4),
    ("And that's the answer. What's waving isn't water, or air, or electric charge. It's possibility.", 7.0),
    ("And now the i makes sense too. Add up every chance, and the total must always be a hundred percent, because the electron is always somewhere. A wave that goes flat breaks that promise. A wave that turns can keep it.", 5.4),
    ("One of the strangest ideas in all of science was hiding in a footnote. Twenty-eight years later, it won him a Nobel Prize.", 3.8),
    ("Schrödinger never liked it. Neither did Einstein, who told Born he was sure that God doesn't play dice. But in a hundred years of experiments, the footnote has never been wrong.", 4.2),
])

# ---------------------------------------------------------------------------
# Chapter 7 — Switching on the Sun
# ---------------------------------------------------------------------------

_scene("13", "Through the wall", [
    ("Now we can go back to our wall. Here comes a corkscrew with less energy than it needs to get over. A ball would bounce back, every single time.", 4.4),
    ("But a wave doesn't stop dead. Inside the wall it stops curling, and it fades. And if the wall is thin enough, a little of it is still alive on the other side.", 9.0),
    ("And remember what's waving. A little wave over there means a little chance of being over there.", 4.6),
    ("So send in the electrons, one after another. Back. Back. Back. Back. And then.", 6.0),
    ("Through. It didn't drill a hole. It didn't borrow any energy. And it isn't tired on the other side. It was always a little bit possible.", 4.6),
    ("This is called tunnelling. Many memory chips use it, and push electrons through a wall less than ten millionths of a millimetre thick. Make the wall thicker, and the chance all but disappears. That's why you can't walk through your front door.", 4.0),
])

_scene("14", "Switching on the Sun", [
    ("In nineteen twenty-nine, Robert Atkinson and Fritz Houtermans carried this idea up into the stars.", 3.6),
    ("Here are our two protons again. They climb their twenty metres of Everest, and they turn back. But now we know that they're waves. And a wave leaks a little way into the hill.", 5.6),
    ("For a typical pair, the chance of leaking all the way through is roughly one in six million. That sounds hopeless. But the Sun has an enormous number of protons, and they never stop trying.", 4.4),
    ("And even then, most pairs fall apart again. One of the protons has to become a neutron at just the right moment. So on average, a proton waits for billions of years.", 4.2),
    ("But there are so many of them that somewhere, it's always somebody's turn.", 8.0),
    ("Every second, about six hundred million tonnes of hydrogen turn into helium. And the Sun shines.", 7.0),
    ("Houtermans loved to tell what happened next. The evening after they finished, he went for a walk with a friend. The stars came out, and she said how beautifully they were shining. And he said that since yesterday, he'd known why.", 5.4),
    ("And it's lucky for us that the wave leaks so slowly. Litre for litre, the Sun's core makes less heat than your own body. That's how it has lasted long enough for you to be here.", 4.4),
])

# ---------------------------------------------------------------------------
# Chapter 8 — What we still don't know
# ---------------------------------------------------------------------------

_scene("15", "The part nobody knows", [
    ("So the equation works. But there's a hole in this story, and it's still open.", 3.4),
    ("The wave spreads out smoothly, just as the equation says. Then you look, and there's one dot. So what happened to the rest of the wave? The equation doesn't say.", 5.6),
    ("Schrödinger thought this was absurd, and he invented a cat to prove it. The cat is in a box, and its life depends on one atom. If the atom is in two states at once, is the cat alive and dead at once?", 5.6),
    ("Some physicists think the rest of the wave simply vanishes. Some think that every possibility really happens, each in a world of its own. Others think we're missing a piece. So far, no experiment has settled it.", 5.0),
    ("Even the i is still being argued over. In twenty twenty-one, physicists found a test one real-number version couldn't pass. Later work found ways to keep real numbers by changing how separate systems combine.", 4.0),
    ("A hundred years on, we can use this equation to calculate almost anything about atoms. We just can't agree on what it's telling us.", 3.8),
])

_scene("16", "Morning", [
    ("But look at what it's already given you. Somewhere in the Sun, right now, two protons are much too slow to touch.", 5.0),
    ("Their wave is turning. A little of it slips through the hill. And this time, the possible happens.", 6.4),
    ("That energy takes many thousands of years to work its way out. Then it crosses space in about eight minutes, and lands on your face.", 6.4),
    ("It's warm. And it's only there because something was never quite impossible.", 6.0),
    ("Thank you for watching. Stay curious.", 9.0),
])
