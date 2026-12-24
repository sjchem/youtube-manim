"""Narration source: continuous spoken prose, cut into visual beats.

Each beat is ``(spoken text, visual hold weight)``. A beat's window is the
time its words take at ``PACE`` words per second plus ``weight × HOLD_SCALE``
seconds of visual hold: a 3D camera move, a reveal, a moment to look.
Beat start times and scene lengths are *derived* from these windows, so
``config.SCENE_DURATIONS`` always matches the script. Scenes hold on a beat
with ``common.beat(scene, t, i)``.

Every number spoken here is checked against the model by
``python -m utils.field_data``.

Spelling for the cloned voice: numbers are written out in words, symbols as
they are read aloud ("E equals h f").
"""

from __future__ import annotations

import re

PACE = 2.75      # words per second used to size each beat's window
TRANSITION = 0.55   # closing fade of every scene, seconds
HOLD_SCALE = 0.64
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
# Chapter 1 — The child's question
# ---------------------------------------------------------------------------

_scene("01", "The apple", [
    ("Here's an apple. And here's the question every child asks. What is it made of?", 3.4),
    ("Look closer. The apple is made of molecules, and the molecules are made of atoms.", 3.4),
    ("Each atom is a cloud of electrons around a tiny nucleus. The nucleus is made of protons and neutrons, and those are made of quarks.", 3.4),
    ("This is where the evidence changes. No experiment has revealed smaller parts inside an electron or a quark. Instead, physics finds something far stranger. Each one is a ripple, in a field that fills the whole universe.", 3.6),
    ("So ask the child's question one more time. What is the field made of?", 3.8),
])

_scene("02", "This is PsiField", [
    ("To find out, we'll watch fields make light, and matter, and most of the weight of that apple. We'll even look for them in perfectly empty space.", 3.8),
    ("And at the very bottom, we'll meet an answer that sounds impossible.", 2.6),
    ("This is PsiField. What is a quantum field made of?", 4.6),
])

# ---------------------------------------------------------------------------
# Chapter 2 — What is a field?
# ---------------------------------------------------------------------------

_scene("03", "A number at every point", [
    ("Let's start with a field you can feel. Walk from a cold window to a warm heater. At every single point in the room, the air has a temperature.", 3.2),
    ("Give every point its number, and you have a field. Here the value is temperature. The picture helps us see how it varies from place to place.", 3.2),
    ("Some fields carry more than a number. Wind has a strength and a direction, so we draw it with arrows.", 3.2),
    ("But these two fields share a secret. They describe what the air is doing. Take away the air, and there's no air temperature or wind.", 3.2),
    ("So here's the puzzle. Could there be a field with nothing underneath it at all?", 3.0),
])

_scene("04", "Invisible lines", [
    ("Hold two magnets close, and you feel them push, straight across empty space. How does one magnet know the other is there?", 3.2),
    ("In the eighteen thirties, Michael Faraday had a daring idea. The space around a magnet isn't empty at all. It's full of invisible lines.", 3.4),
    ("Sprinkle iron filings, and there they are, curving from one end to the other. On paper you see a slice. In space, they wrap the whole magnet.", 3.6),
    ("Faraday had left school early and taught himself science while binding books. He knew little mathematics. But he saw what others had missed. The magnet doesn't reach out and touch. It changes the space around it, and that change does the pushing.", 3.2),
    ("We call it the magnetic field.", 3.0),
])

_scene("05", "A wave in nothing", [
    ("Then James Clerk Maxwell gave Faraday's picture its mathematics, and out fell a surprise.", 2.8),
    ("Shake an electric charge, and it can send out a wave. The electric and magnetic fields vary together, travelling away from the charge even through empty space.", 3.6),
    ("In eighteen sixty-five, Maxwell worked out its speed. About three hundred thousand kilometres per second. The speed of light. Light is a ripple in the electromagnetic field.", 3.6),
    ("But a ripple in what? Sea waves need water. Sound needs air. So physicists went looking for the stuff that carries light. They called it the ether.", 3.2),
    ("In eighteen eighty-seven, Albert Michelson and Edward Morley built a superb experiment to detect it. They found nothing. In nineteen oh five, Einstein showed that nobody needed it.", 3.2),
    ("Light crosses space with nothing underneath. The field isn't a ripple in some other stuff. The field is the thing.", 3.6),
])

# ---------------------------------------------------------------------------
# Chapter 3 — Ripples that come in lumps
# ---------------------------------------------------------------------------

_scene("06", "Energy climbs in steps", [
    ("In nineteen hundred, the story turned quantum. Max Planck found he could explain the glow of hot objects only if energy was traded in tiny lumps.", 3.0),
    ("Imagine a swing that can't swing just any amount. Only certain heights are allowed, like the steps of a staircase. It's an analogy, but the ripples of a quantum field obey the same rule.", 3.6),
    ("One step up, and the field holds one lump of energy. Two steps, two lumps. Never one and a half.", 3.6),
    ("For light, each lump is called a photon. E equals h f. Its energy is Planck's constant times its frequency, so blue light comes in bigger lumps than red.", 3.6),
    ("The lumps are tiny. A small lamp giving out one watt of green light releases almost three billion billion photons every second. No wonder light looks smooth.", 3.2),
])

_scene("07", "Particles are ripples", [
    ("Then came the great leap. In the late nineteen twenties, Paul Dirac and others began to treat matter the same way.", 2.8),
    ("There is an electron field, everywhere, all the time. Wake it up by one step, and that single lump is an electron.", 3.8),
    ("It isn't a bead sitting on the field. It's the field itself, stirring in that one place. Think of a wave running around a stadium. The wave travels. The people stay in their seats.", 3.6),
    ("And you can catch it in the act. In nineteen eighty-nine, Akira Tonomura's team in Japan sent electrons through their apparatus, one at a time.", 3.0),
    ("Each electron landed as a single dot. But dot after dot, stripes appeared. Stripes that only waves can make.", 4.0),
    ("That's the clue. Each electron arrives at one spot, but the pattern of many arrivals shows wave behaviour.", 3.0),
])

_scene("08", "Every electron is the same", [
    ("This solves an old mystery. No two apples are exactly alike. But every electron ever measured has the same mass, and the same charge.", 3.2),
    ("Not nearly the same. The same. Our apple holds about fifty million billion billion of them, and you could swap any two without changing a thing.", 3.4),
    ("Why? They are separate excitations of the same field. Think of one piano playing middle C twice. Two sounds share the same pitch.", 3.4),
    ("An electron in your hand, and an electron in a distant star, are the same field, stirring in two places.", 3.8),
])

_scene("09", "Why the apple is solid", [
    ("But if everything is ripples, why doesn't your hand sink straight into the apple? Water waves pass right through each other.", 3.2),
    ("So does light. Cross two torch beams, and neither one notices. Ripples in the light field happily pile up in the same place.", 3.4),
    ("Electrons follow a different rule. Two can overlap in space, but they cannot share exactly the same quantum state. Wolfgang Pauli found the rule in nineteen twenty-five.", 3.4),
    ("Inside an atom, that rule makes electrons fill available states in layers. Press two atoms close, and squeezing their electrons costs energy. Electric forces also help the material push back.", 3.6),
    ("That push is what you feel as solid. When you press on the apple, the electrons and electric forces make it resist your touch.", 3.4),
])

_scene("10", "Mirror ripples", [
    ("Dirac's equation for the electron held a surprise. Beside the electron, it described a mirror twin, with the same mass and the opposite charge.", 3.2),
    ("In nineteen thirty-two, Carl Anderson saw one, curving the wrong way through his cloud chamber. We call it the positron. It's antimatter.", 3.6),
    ("It doesn't need a field of its own. It's the electron field's other kind of ripple.", 3.2),
    ("When the twins meet, both ripples vanish, and their energy passes to the light field. Flashes of gamma light race away.", 4.0),
    ("It sounds exotic. But apples contain a trace of natural radioactive potassium, and a few times a day, one atom inside yours makes a positron.", 3.4),
    ("So how many fields does it take to build a universe?", 2.8),
])

# ---------------------------------------------------------------------------
# Chapter 4 — A universe of fields
# ---------------------------------------------------------------------------

_scene("11", "Four particle families", [
    ("Our best answer so far is called the Standard Model. By the usual count, it describes seventeen kinds of particle. On screen, we'll group them into four families.", 3.6),
    ("Six fields for the quarks. Six more for the electron and its relatives, including the ghostly neutrinos. Four for the carriers of force, light among them. And one more, called the Higgs.", 3.8),
    ("These sheets stand for groups of fields. Watch the separate sheets come together. In our theory, the fields share the same space, including the space you occupy.", 3.6),
    ("To build an ordinary apple, a few kinds do most of the work. Electrons, two kinds of quark, and the forces that hold them together.", 3.2),
])

_scene("12", "Fields that talk", [
    ("If fields ignored each other, nothing would ever happen. No light, no chemistry, no you. But they're linked, like instruments that set each other humming.", 3.2),
    ("Shake a ripple in the electron field, and the light field answers with a wave. That's how a radio mast sends out music.", 3.6),
    ("With enough energy, you can even wake a sleeping field. Near Geneva, the Large Hadron Collider smashes protons together at almost the speed of light.", 3.2),
    ("Out fly particles that were never hiding inside. The energy of the crash has poured into other fields, and set them rippling.", 3.8),
    ("In twenty twelve, that's how scientists found the ripple of the Higgs field. It weighed more than a hundred and thirty times as much as a proton, and it was gone almost at once.", 3.2),
])

_scene("13", "The field that's switched on", [
    ("Most fields rest at zero, on average, when nothing is happening. The Higgs field is different. It's switched on, everywhere, all the time.", 3.6),
    ("Picture a ball on top of a hill, inside a round valley. At the top, the field would be zero. But it can't stay there. It rolls down, and rests in the valley.", 3.8),
    ("And that matters, because the electron field feels it. That constant contact gives the electron its mass. It isn't cosmic treacle, and it doesn't slow things down. It's a link between two fields.", 3.4),
    ("Without it, electrons would have no mass. They'd fly off at the speed of light, and no atom could ever form.", 3.6),
    ("So does the Higgs explain the weight of our apple? You'd think so. It doesn't even come close.", 3.0),
])

_scene("14", "The weight of an apple", [
    ("Now pick up the apple again, and feel its weight. Where does that weight come from?", 2.8),
    ("Almost all of it sits in the protons and neutrons, and each of those holds three main quarks. So weigh the quarks, and you should have your answer.", 3.2),
    ("But you don't. Add up the three quarks in a proton, and you get only about one percent of its mass.", 3.6),
    ("The rest is energy. The quarks race around inside, bound by the gluon field, and that knot of motion and field is packed with energy. E equals m c squared. Trapped energy has mass.", 3.6),
    ("So nearly all the weight in your hand is the energy of fields, humming inside protons and neutrons. The solid world isn't solid stuff. It's activity.", 3.6),
])

# ---------------------------------------------------------------------------
# Chapter 5 — Empty space
# ---------------------------------------------------------------------------

_scene("15", "The restless vacuum", [
    ("So let's take everything away. The apple, the air, every atom, every last ray of light. What's left?", 3.6),
    ("The fields. You can remove every ripple, but you can't remove the field itself.", 3.0),
    ("And here the quantum rules add a twist. Even at the lowest possible energy, measurements of the field can vary. That spread is a property of the vacuum itself.", 3.4),
    ("These are simulated snapshots. Each shows one possible pattern for a measurement on a freshly prepared vacuum. Compare how the shapes differ.", 3.8),
    ("Think of the snapshots as possible readouts. Even with no particles present, the field has a spread of possible measurements. Physicists call its lowest energy state the vacuum.", 3.2),
])

_scene("16", "Two plates in nothing", [
    ("Could you ever feel that emptiness? In nineteen forty-eight, the Dutch physicist Hendrik Casimir found a way.", 3.0),
    ("Take two metal plates, with no charge, in a vacuum, and bring them extremely close. Between them, only waves that fit the gap are allowed. Outside, there's no such limit.", 3.6),
    ("That changes the force between the plates. For ideal parallel plates, if you halve the gap, the pressure grows sixteen times.", 3.8),
    ("In nineteen ninety-seven, Steve Lamoreaux measured the pull, and it closely matched the prediction.", 3.0),
    ("Physicists still debate the best way to picture it. You can also describe it as a quantum force between the charges in the metal. Either way, the pull is real.", 3.2),
])

# ---------------------------------------------------------------------------
# Chapter 6 — The bottom
# ---------------------------------------------------------------------------

_scene("17", "What is a field made of?", [
    ("So we've come all the way down. Apple, atom, electron, field. Now, what is the field made of?", 3.4),
    ("Here's the honest answer. We know of no smaller parts. In our best tested theory, quantum fields are fundamental.", 4.4),
    ("Sometimes a question assumes too much. Imagine walking north until you reach the North Pole. Ask which way is farther north. Every step from there takes you south.", 3.4),
    ("Made of usually means built from smaller pieces. That works for the apple and for its atoms. Our best theory stops at fields. Whether there is another layer is open.", 3.4),
    ("The glowing mesh is a way to draw a tiny slice of space. A quantum field is described by rules for what we can measure, which outcomes can occur, and how they are related across space.", 3.4),
    ("And those rules work. Comparing their prediction for an electron's magnetism with experiment tests the theory to about one part in a trillion. That's like knowing the distance to the Moon to within half a millimetre.", 3.6),
])

_scene("18", "The sound that is a particle", [
    ("But should we stop there? Nature has fooled us before.", 2.8),
    ("Look at this smooth ripple. It spreads like a field. Its energy comes in lumps, like a field. Physicists even give the lumps a name. Phonons.", 3.4),
    ("Now zoom in. It was never smooth. This is a crystal, and the ripple is atoms, nudging their neighbours. This field is made of something.", 4.2),
    ("Imagine a creature that lives inside the crystal, and can only sense those ripples. It might swear that the field was the bottom of everything.", 3.4),
    ("Could we be that creature?", 3.4),
])

_scene("19", "Something deeper?", [
    ("Nobody knows. But there's a good reason to keep looking. Gravity doesn't fit. No one has fully joined our best theory of gravity to our quantum fields.", 3.2),
    ("In string theory, every field we know comes from tiny vibrating strings. For one imagined scale, blow an atom up to the size of the observable universe. A string at the Planck scale would then be about as tall as a building.", 3.8),
    ("Another idea says that space itself is woven from quantum links, from pure information, and that fields emerge from it, like a picture from pixels.", 3.8),
    ("These are bold ideas, and serious people work on them. But so far, no experiment has confirmed either one.", 3.0),
    ("The fields are tested. What lies beneath them, if anything, is still open.", 3.2),
])

# ---------------------------------------------------------------------------
# Chapter 7 — Back to the apple
# ---------------------------------------------------------------------------

_scene("20", "Back to the apple", [
    ("So let's go back to the apple, and ask one last time.", 3.0),
    ("It's made of molecules. Of atoms. Of electrons and quarks. And every one of those is a ripple, in fields that run through the apple, through your hand, and out past the farthest galaxy.", 3.8),
    ("The apple isn't sitting in the fields. The apple is something the fields are doing.", 3.8),
    ("And so are you. The same fields, rippling in a pattern that can look up, and ask what it's made of.", 3.6),
    ("And beneath the fields? Maybe nothing. Maybe something nobody has imagined yet.", 3.2),
    ("This was PsiField. Stay curious.", 5.0),
])
