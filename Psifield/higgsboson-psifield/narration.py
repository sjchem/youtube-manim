"""Narration source: continuous spoken prose, cut into visual beats.

Each beat is ``(spoken text, visual hold weight)``. A beat's window is the
time its words take at ``PACE`` words per second plus ``weight × HOLD_SCALE``
seconds of visual hold: a 3D camera move, a reveal, a moment to look.
Beat start times and scene lengths are *derived* from these windows, so
``config.SCENE_DURATIONS`` always matches the script. Scenes hold on a beat
with ``common.beat(scene, t, i)``.

Every number spoken here is checked against the model by
``python -m utils.higgs_data``.

Spelling for the cloned voice: numbers are written out in words, symbols as
they are read aloud ("E equals m c squared").
"""

from __future__ import annotations

import re

PACE = 2.75      # words per second used to size each beat's window
TRANSITION = 0.55   # closing fade of every scene, seconds
HOLD_SCALE = 0.60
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
# Chapter 1 — The switch
# ---------------------------------------------------------------------------

_scene("01", "The switch in empty space", [
    ("Imagine a switch. It doesn't turn off your lights. It turns off something hidden in empty space itself.", 3.4),
    ("Flip it, and every electron in your body loses its mass. Your atoms can't hold them. They stream away at the speed of light. No chemistry, no solid ground, no you.", 4.0),
    ("Luckily, nobody can reach that switch. But what it controls is real. It's an invisible field, and it runs through everything, including you, right now.", 3.8),
    ("For forty-eight years, nobody could prove it was there. Then, in twenty twelve, the largest machine ever built struck it as hard as it could. And something answered.", 4.0),
    ("They called it the Higgs boson. So what is it, really? And what does it have to do with you?", 3.6),
])

_scene("02", "This is PsiField", [
    ("You may know it as the God particle. Most physicists wish you didn't, and we'll find out where that name came from.", 3.0),
    ("On the way, we'll watch the young universe switch on its own masses, and chase protons around a ring twenty-seven kilometres long. And we'll find out why the Higgs explains much less about your weight than people think, and much more about why you exist.", 3.4),
    ("This is PsiField. What is the Higgs boson, really?", 5.0),
])

# ---------------------------------------------------------------------------
# Chapter 2 — What is mass?
# ---------------------------------------------------------------------------

_scene("03", "How hard is it to move?", [
    ("Let's start with something you can feel. Here's a bowling ball and a table tennis ball, floating in deep space. Out here, neither one weighs anything.", 3.4),
    ("Now give each of them the same push. The little ball shoots away. The bowling ball barely moves. That stubbornness is mass. It tells you how hard it is to change the way something moves.", 3.8),
    ("So where does a bowling ball keep its stubbornness? In its atoms. And atoms keep it in smaller pieces, down to pieces that have no smaller parts, as far as anyone can tell. The electron is one of them.", 3.8),
    ("An electron has a little mass. A photon, a particle of light, has none. That's why light always travels at the speed of light, and an electron can never quite catch it.", 3.8),
    ("But an electron has nothing inside it to be heavy. So where does its mass come from?", 3.0),
    ("For most of history, the answer was a shrug. It just has some. Then, in the nineteen sixties, a shrug stopped being good enough.", 3.0),
])

_scene("04", "A beautiful theory with a hole", [
    ("Physicists had noticed something beautiful. Two of nature's forces looked like one force in disguise. The electric force that lights your home, and the weak force that helps the Sun burn.", 3.4),
    ("Every force has messengers, particles that carry it. The electric force has the photon. The weak force has three, called W plus, W minus, and Z.", 3.4),
    ("In the beautiful theory, all four belong to one family, and none of them has any mass.", 3.2),
    ("Nature disagreed. Light has no mass, and it crosses the whole universe. But the weak force fades out in a tiny fraction of the width of a proton. Its messengers had to be heavy. Today we can weigh them, and one W is as heavy as about eighty-six protons.", 4.0),
    ("And you couldn't just write those masses in. When people tried, the equations broke. They started predicting chances of more than one hundred percent.", 3.4),
    ("In nineteen sixty-four, a way out appeared. Robert Brout and François Englert found it first, then Peter Higgs, then three more physicists, all within a few months. Leave the particles alone, they said. Change empty space.", 4.0),
])

# ---------------------------------------------------------------------------
# Chapter 3 — The field that is always on
# ---------------------------------------------------------------------------

_scene("05", "The field that never rests at zero", [
    ("Empty space is full of fields. A field is something that has a value at every point. The space around a fridge magnet has one. You can't see it, but you can feel it pull.", 3.4),
    ("Let's draw a field as a sheet, where height means strength. Most fields rest at zero. Stir one, and it ripples. Leave it alone, and it settles back to zero.", 3.8),
    ("Now imagine a field that doesn't. Take away every star, every atom, every ray of light. All the others settle down to zero. This one stays up here.", 4.2),
    ("That's the Higgs field. It has the same strength in your kitchen, on the Moon, and in the farthest galaxy. In the units of particle physics, it's about two hundred forty-six G e V.", 3.8),
    ("You'd never notice it. It isn't a wind, and it has no direction. However fast you move through it, it looks exactly the same.", 3.6),
    ("But some particles feel it, and some don't. And that turns out to be the whole trick.", 3.2),
])

_scene("06", "The party", [
    ("In nineteen ninety-three, the British science minister offered a bottle of champagne to anyone who could explain the Higgs on a single page. One winner, David Miller, described a party.", 3.4),
    ("Picture a room full of guests, spread out evenly. The guests are the Higgs field. A stranger walks through, and nobody turns around. That's a photon.", 3.8),
    ("Then a film star comes in. Everyone crowds around. Now it takes real effort to get the star moving, and just as much effort to stop. The star has gained mass.", 4.2),
    ("It's a lovely picture, with one flaw. It makes the field sound like honey, slowing everything down. It doesn't do that. Leave an electron alone, and it glides through the Higgs field forever, and never loses speed.", 3.8),
    ("What the field changes is the effort. An electron that feels the field carries energy even when it's sitting still. And energy at rest is exactly what we call mass.", 3.8),
])

_scene("07", "Same field, different grip", [
    ("So why is one particle heavy, and another one light? They all sit in the same field. The difference is how strongly each one grips it.", 3.4),
    ("The electron has a weak grip. Its cousin, the muon, grips about two hundred times harder. Another cousin, the tau, more than three thousand times harder.", 3.8),
    ("And then there's the top quark. If an electron weighed as much as a grape, a top quark would weigh as much as a car.", 4.0),
    ("The rule fits on one line. Mass equals grip times field. Physicists call the grip a coupling, and write it with the letter y.", 3.8),
    ("The W and the Z grip the field too, so they're heavy. The photon doesn't, so it's free. The beautiful theory survives, and nobody had to write in a mass by hand.", 3.8),
    ("But that leaves a bigger question. Why is this field switched on at all?", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 4 — Why is it switched on?
# ---------------------------------------------------------------------------

_scene("08", "The hill and the valley", [
    ("Balance a pencil on its tip. For a moment, no direction is special. But it can't last.", 3.4),
    ("It falls, and now it points one way. No law told it which way. The rule was fair to every direction. The result isn't.", 3.6),
    ("Something like that happens to a field. Let's draw its energy as a landscape. The centre is zero field, and walking outward means a stronger field. It's a map of energy, and you won't find it anywhere in space.", 3.8),
    ("An ordinary field lives in a bowl. The lowest point is right in the middle, at zero. So that's where it rests.", 3.4),
    ("The Higgs field lives in this. A hill in the middle, with a round valley all the way around it. Physicists call it the Mexican hat. And zero is now the top of the hill, like the pencil on its tip.", 4.2),
    ("So the field rolls off, and comes to rest in the valley, away from zero. For this field, being on costs less energy than being off. That's why empty space is full of it.", 4.2),
])

_scene("09", "The moment the field switched on", [
    ("It wasn't always on. Run time backwards. The galaxies rush together, and the whole sky turns to fire.", 3.8),
    ("A hundred-billionth of a second after the Big Bang, the universe was about two million billion degrees hot. In that heat, the landscape was a simple bowl. The Higgs field sat at zero.", 4.0),
    ("Electrons had no mass. Quarks had none. They all flew at the speed of light. The switch from our opening was off, everywhere.", 3.8),
    ("Then the universe grew, and cooled. The middle of the bowl rose into a hill, and the field slid out into the valley. Calculations say it happened smoothly, like mist clearing.", 4.2),
    ("And the particles took on mass. Without that, there could be no atoms. The first ones formed about three hundred eighty thousand years later.", 3.8),
    ("It's a wonderful story. But in nineteen sixty-four, it was only a story. How do you prove a field is there, when it's the same everywhere?", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 5 — The hunt
# ---------------------------------------------------------------------------

_scene("10", "Hit empty space", [
    ("Think of a fish that has spent its whole life in still water. It might never notice the water at all. But hit the water hard enough, and a wave runs through it.", 3.6),
    ("That was the plan. Peter Higgs had pointed out that if the field is real, a hard enough knock should make it ripple. And that ripple would show up as a new particle.", 3.6),
    ("So near Geneva, about a hundred metres underground, physicists built a ring twenty-seven kilometres around. The Large Hadron Collider.", 4.0),
    ("Inside it, protons fly both ways. In twenty twelve, they were only about eight metres per second slower than light, and they circled the ring more than eleven thousand times every second.", 4.0),
    ("Then the beams meet. Two protons crash, and their energy is squeezed into a speck far smaller than an atom.", 3.8),
    ("E equals m c squared works both ways. Mass is a kind of energy, so energy can become mass. Out fly particles that weren't there before.", 3.8),
])

_scene("11", "Gone before you can look", [
    ("Most crashes make nothing new. Only about one in three billion makes a Higgs boson. But the machine made hundreds of millions of crashes every second, so one appeared every few seconds.", 3.6),
    ("And you can't take its picture. It's gone in less than a billionth of a trillionth of a second. In that time, light itself couldn't cross a single atom.", 3.8),
    ("So physicists look at what it leaves behind. Around each crash sits a giant detector. This one, called ATLAS, is twenty-five metres tall, and built in layers, like an onion. Each layer catches a different kind of particle.", 4.0),
    ("Now and then, a Higgs boson turns into two flashes of light. That's rare too. About two in every thousand.", 3.8),
    ("Each flash lands in the detector and leaves its energy there. Take the two energies, and the angle between them, and you can work out the mass of the thing that made them. Even though it's long gone.", 3.8),
    ("But there's a catch. Ordinary crashes make pairs of flashes too, and far more of them. So how do you know which pair came from a Higgs?", 3.4),
])

_scene("12", "The bump", [
    ("For any single pair, you don't. So you collect them all, and sort them by mass.", 3.4),
    ("Ordinary pairs make a smooth slope. But if something real is hiding in there, its pairs keep landing at the same mass, and a small bump begins to grow.", 4.2),
    ("And it did grow, at about one hundred twenty-five G e V. That's about one hundred thirty-three times the mass of a proton.", 3.6),
    ("Could it be luck? Physicists use a strict test, called five sigma. At any one spot, luck alone would make a bump that big about once in three and a half million tries. That's like tossing nearly twenty-two heads in a row.", 4.0),
    ("On the fourth of July, twenty twelve, two teams stood up, one after the other. ATLAS and CMS had worked separately. Both had reached five sigma, at the same mass.", 3.6),
    ("In the audience sat Peter Higgs, eighty-three years old. He had waited forty-eight years. He reached for a tissue, and wiped his eyes.", 4.4),
])

# ---------------------------------------------------------------------------
# Chapter 6 — What it really is
# ---------------------------------------------------------------------------

_scene("13", "What is the Higgs boson, really?", [
    ("So now we can answer the question. What is the Higgs boson, really?", 3.4),
    ("It's a ripple in the one field that's always on. Strike that field, and for an instant its strength wobbles, up and down. The wobble is the Higgs boson.", 4.6),
    ("On our map of energy, it's the ball in the valley, rocking up the side and back. Rocking takes energy, and that energy is the boson's own mass.", 4.2),
    ("So the boson doesn't hand out mass. The field does that, silently, all the time. The boson is how we know the field is there. If the field is a bell, the boson is the sound it made when we finally hit it.", 4.2),
    ("And it's one of a kind. Every other elementary particle we know has a built-in spin. This one has none. Nothing like it had ever been found.", 3.6),
    ("And the God particle? That was the title of a book by Leon Lederman, from nineteen ninety-three. He joked that he'd wanted to call it the goddamn particle, because it was so hard to find.", 3.6),
])

_scene("14", "The surprise about your weight", [
    ("Now, a surprise. If the Higgs field gives particles their mass, does it give you yours? Say you weigh seventy kilograms.", 3.4),
    ("Let's count only what comes straight from the Higgs field. Every electron in you, and the three main quarks in every proton and neutron. Add it all up, and you get less than one kilogram.", 4.0),
    ("So where's the rest? It's energy. Inside each proton, quarks race around, bound by the strongest force in nature. That trapped energy is about ninety-nine percent of you.", 4.2),
    ("So the Higgs field isn't why you're heavy. That's the biggest misunderstanding about it.", 3.2),
    ("But remember the switch. Turn the field off, and your protons would still be heavy. It's the electrons that change. Make them ten times lighter, and every atom swells to ten times the size. Take their mass away completely, and atoms can't hold together at all.", 4.4),
    ("The Higgs gives you less than one kilogram. But that kilogram is what gives the rest of you a shape.", 3.8),
])

# ---------------------------------------------------------------------------
# Chapter 7 — What nobody knows yet
# ---------------------------------------------------------------------------

_scene("15", "What nobody knows yet", [
    ("Is the story finished? Far from it. Nobody knows why the grips are what they are, or why the top quark's is hundreds of thousands of times stronger than the electron's. The theory just takes the numbers as they come.", 3.6),
    ("Nobody knows if the Higgs field also touches dark matter, the invisible stuff that outweighs ordinary matter about five to one.", 3.6),
    ("And here's the strangest one. Is our valley really the lowest? Follow today's measurements up to enormous field strengths, and the ground seems to dip again. Far away, and deeper than where we are.", 4.2),
    ("If that's right, then someday, somewhere, the field could slip through into the deeper valley, and matter as we know it would end. Don't lose any sleep. The likely wait is vastly longer than the age of the universe. And new physics could change the map.", 4.2),
    ("To find out, physicists need the shape of the valley itself. That means catching two Higgs bosons born together. The collider is being upgraded for that right now, and it should wake up around twenty thirty.", 3.8),
])

_scene("16", "Leave it on", [
    ("So let's go back to that switch, and leave it on.", 3.4),
    ("You're standing in a sea you've never felt. It was here before the first atom. Wherever you've been, it was already there, at the same level.", 4.0),
    ("Every electron in you is gripping it, right now. That's why your atoms have a size, and your hand has an edge.", 4.0),
    ("And once, deep under a field near Geneva, we knocked on empty space. And for less than a billionth of a trillionth of a second, it answered.", 4.4),
    ("Empty space was never empty. It's part of what holds you together.", 4.2),
    ("This was PsiField. Stay curious.", 9.0),
])
