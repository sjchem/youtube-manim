"""Narration source: continuous spoken prose, cut into visual beats.

Each beat is ``(spoken text, visual hold weight)``. A beat's window is the time
its words take at ``PACE`` words per second (a little slower than the
narrator's natural ~2.86 words per second, so the voice never races the
picture), plus a hold of ``weight × HOLD_SCALE`` seconds: extra time for a 3D
move, a live simulation or a moment to look. Beat start times and scene
lengths are *derived* from these windows, so ``config.SCENE_DURATIONS`` always
matches the script.

Scenes hold on a beat with ``common.beat(scene, t, i)``. Export joins the prose
for a voice recording and writes cue sheets separately
(``python -m utils.narration_export``).

Every number spoken here is checked against the model by
``python -m utils.higgs_data``: change a value in ``utils/physics_models.py``
and the check names the line that no longer agrees.

Written for everyone: no algebra is needed to follow the story. Numbers and
symbols are spelled the way they are read aloud ("G e V", "m c squared").
"""

from __future__ import annotations

import re

PACE = 2.6            # words per second used to size each beat's window
TRANSITION = 0.55     # closing fade of every scene, seconds
# Holds are written as intended visual pauses; this one factor tunes the
# whole film toward the brief's ~38 minutes.
HOLD_SCALE = 0.5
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


# ===========================================================================
# ACT I — THE DISCOVERY
# Chapter 1 — The mystery of the God particle
# ===========================================================================

_scene("01", "Is empty space empty?", [
    ("Picture the emptiest place you can imagine. No air. No light. No dust. Nothing at all.", 3.4),
    ("But what if empty space is not truly empty? What if an invisible field fills every corner of the universe, "
     "and quietly decides how heavy some of nature's most basic particles are?", 3.6),
    ("For nearly half a century, physicists searched for evidence of that field. They built one of the largest "
     "machines in human history, and smashed particles together at almost the speed of light.", 3.2),
    ("Then, in twenty twelve, they found something remarkable.", 3.6),
    ("But here is the twist. The particle famous for the origin of mass is not responsible for most of the mass "
     "in your body.", 3.2),
    ("So what is the Higgs boson, really? Why do people call it the God particle? And what would happen to our "
     "universe without it?", 3.2),
    ("Let's find out.", 6.0),
])

# Chapter 2 — The day physics changed forever

_scene("02", "July fourth, twenty twelve", [
    ("Geneva, Switzerland. The fourth of July, twenty twelve. Outside an auditorium at CERN, people have been "
     "queuing all night to get a seat.", 3.0),
    ("Beneath the fields on the border of France and Switzerland lies the Large Hadron Collider: a ring "
     "twenty-seven kilometres around, buried about a hundred metres underground.", 3.6),
    ("Two giant detectors sit on that ring, named ATLAS and CMS. Thousands of scientists work on each, and the "
     "two teams work separately, so that each can check the other.", 3.4),
    ("That morning, both teams presented their results. And both said the same thing.", 2.8),
    ("They had found a new particle, with a mass of about one hundred twenty-five G e V. That's about one hundred "
     "thirty times the mass of a proton.", 3.6),
    ("The room erupted in applause.", 4.0),
])

_scene("03", "Forty-eight years of waiting", [
    ("In the audience sat an eighty-three-year-old physicist from Edinburgh: Peter Higgs.", 3.0),
    ("In nineteen sixty-four, he and several other physicists had proposed a hidden field to explain how "
     "particles get their mass. Higgs pointed out that such a field should come with a new particle.", 3.4),
    ("He had waited forty-eight years to find out whether it was real. As the results were shown, he wiped a "
     "tear from his eye.", 3.6),
    ("A year later, in twenty thirteen, Higgs and François Englert shared the Nobel Prize in Physics. Englert's "
     "partner in the work, Robert Brout, had died in twenty eleven.", 3.0),
    ("Outside physics, the particle had a more dramatic name. In nineteen ninety-three, the Nobel laureate Leon "
     "Lederman called his book The God Particle.", 3.0),
    ("He joked that he had really wanted to call it the goddamn particle, because it was so hard to find. Most "
     "physicists dislike the nickname. It has nothing to do with religion.", 3.2),
    ("But why did finding one particle take nearly fifty years, thousands of scientists and one of the most "
     "complex machines ever built? To understand that, we must return to a deceptively simple question. "
     "What is mass?", 4.0),
])

# ===========================================================================
# ACT II — THE SCIENTIFIC MYSTERY
# Chapter 3 — What actually is mass?
# ===========================================================================

_scene("04", "Mass is not weight", [
    ("Pick up a bowling ball. It feels heavy. But that heaviness is really two different things.", 2.8),
    ("The first is weight: how hard gravity pulls on the ball. Take it to the Moon, and its weight drops to "
     "about one sixth.", 3.6),
    ("The second is mass. Mass doesn't change on the Moon. It measures how strongly the ball resists being "
     "pushed.", 3.0),
    ("Push an empty shopping cart, and it shoots forward. Push a loaded one just as hard, and it barely gets "
     "going. Physicists call this resistance inertia.", 3.8),
    ("Isaac Newton captured it in one short rule. Force equals mass times acceleration. The bigger the mass, the "
     "smaller the change in motion for the same push.", 3.4),
    ("Far out in space, a bowling ball weighs nothing at all. But kick it, and it will still hurt your foot. "
     "Its mass is still there.", 3.6),
])

_scene("05", "Mass and rest energy", [
    ("Then, in nineteen oh five, Albert Einstein revealed something deeper. Mass is a form of energy.", 3.2),
    ("E naught equals m c squared. Even an object sitting perfectly still holds energy, simply because it has "
     "mass. And because c squared is enormous, a tiny mass holds a huge amount of energy.", 3.6),
    ("Now shrink down to the smallest building blocks of matter. An electron has a tiny mass. A photon, a "
     "particle of light, has no rest mass at all.", 3.4),
    ('That difference changes everything. A photon in vacuum always travels at the speed of light. An '
     'electron can move more slowly and can occupy a bound quantum state inside an atom. It does not '
     'settle there like a stationary little planet.', 3.8),
    ("But why? Why does the electron have mass, while the photon has none? For a long time, physics had no "
     "answer. Each particle's mass was just a number, measured in the lab and written into the theory by hand.", 3.6),
    ("Knowing how mass affects motion is one thing. Knowing where the mass of a fundamental particle comes from "
     "is a completely different mystery.", 3.2),
])

# Chapter 4 — The problem that puzzled physicists

_scene("06", "Four forces and their messengers", [
    ("Travel back to the nineteen sixties. Physicists were trying to understand the forces that run the "
     "universe. There are four of them.", 3.0),
    ("Gravity holds planets and galaxies together. Electromagnetism holds atoms together, and gives us light, "
     "chemistry and electricity.", 3.2),
    ("The strong force glues quarks into protons and neutrons, and binds the atomic nucleus. And the weak force "
     "can change one kind of particle into another. It helps power the Sun.", 3.4),
    ('In quantum physics, particles influence each other through interactions between fields. We often '
     'draw this as an exchange of force carriers. Skaters tossing a ball give a rough picture of momentum '
     'being exchanged, but the real process is quantum, rather than ordinary balls bouncing back and '
     'forth.', 3.8),
    ("The photon carries electromagnetism. Gluons carry the strong force. And the weak force is carried by three "
     "particles: the W plus, the W minus, and the Z.", 3.4),
])

_scene("07", "The heavy messengers", [
    ("And this is where the trouble began. Physicists realised that electromagnetism and the weak force behave "
     "like two faces of one deeper force: the electroweak force.", 3.2),
    ("The equations of that unified force have a beautiful symmetry. Mix the particles together in a certain "
     "way, and the laws stay exactly the same.", 3.4),
    ('But there was a problem. Simply assigning masses to the force carriers clashed with that symmetry. '
     'The simplest starting description left them massless, like the photon. How could the theory describe '
     'the heavy particles seen in nature?', 3.0),
    ("Nature disagreed. The photon has no mass. But the W weighs about eighty point four G e V, and the Z about "
     "ninety-one point two. Each is heavier than a whole atom of iron.", 3.8),
    ("The large W and Z masses are linked to the weak force's tiny range, about a thousandth of the width "
     'of a proton. This is a property of the interaction, rather than a rule that heavy particles cannot '
     'travel far.', 3.6),
    ("And if you simply write those masses into the equations by hand, the symmetry breaks, and the theory "
     "starts giving impossible answers, like chances bigger than one hundred percent.", 3.6),
    ("Physicists needed a way to give these particles mass without breaking the symmetry. What if mass is not "
     "something a particle simply has? What if it comes from something that fills the entire universe?", 3.8),
])

# Chapter 5 — An invisible field filling the universe

_scene("08", "What is a field?", [
    ("To follow that idea, we need one of the most powerful concepts in physics: the field.", 2.8),
    ("A field is simply a value at every point in space. The temperature in a room is a field: warmer near the "
     "heater, cooler by the window.", 3.8),
    ('Some fields also have a direction. Around the Earth, the gravitational field points inward from '
     'every side. Around a positive electric charge, the electric field points outward. Around a negative '
     'charge, it points inward.', 3.8),
    ('A field can exist even where there is no test particle to reveal it. Place a suitable particle '
     'there, and an interaction can become visible. Thinking in fields lets us describe what is happening '
     'throughout a region, rather than only where an object happens to be.', 3.6),
])

_scene("09", "Particles are ripples", [
    ("Quantum physics took the idea much further. In our quantum field theory film, we saw that the universe is "
     "filled with fundamental fields. There is an electron field, a photon field, quark fields, and more.", 3.4),
    ("Particles are not tiny marbles. They are ripples in these fields: small, bundled packets of energy.", 3.8),
    ("An electron is a ripple in the electron field. A photon is a ripple in the electromagnetic field. Every "
     "electron in the universe is identical, because each one is a ripple in the same field.", 3.4),
    ("The vacuum is a field's lowest-energy state. In our drawing, the large ripples fade. For many "
     'familiar fields, the average value in the vacuum is zero. The field still exists, and quantum '
     'fluctuations remain.', 3.4),
    ("The Higgs background adds a crucial twist to this picture. In today's vacuum, its lowest-energy "
     "value is not zero. Let's see why that matters.", 3.2),
])

_scene("10", "The field that never switches off", [
    ("That field is the Higgs field.", 4.0),
    ("It is a special kind of field: a scalar field. At each point it has a strength, but no arrow and no "
     "preferred direction. It looks the same whichever way you face.", 3.6),
    ("And here is the key idea of this entire story. Even in perfectly empty space, the Higgs field is not "
     "zero.", 4.0),
    ("Remove every atom, every photon, every ripple. The field still sits at the same nonzero value, everywhere, "
     "from here to the most distant galaxy.", 3.6),
    ("Physicists can measure that value through the strength of the weak force. In particle physics units, it is "
     "about two hundred forty-six G e V.", 3.2),
    ("So empty space is not empty. In today's vacuum, the Higgs field has a nonzero background. But how "
     'can an invisible field give a particle something as real as mass?', 3.6),
])

# ===========================================================================
# ACT III — THE HIDDEN MECHANISM
# Chapter 6 — How particles acquire mass
# ===========================================================================

_scene("11", "A celebrity at a party", [
    ("Here is a famous analogy. Picture a crowded room at a party.", 3.0),
    ("An unknown guest walks in and crosses the room easily. Nobody notices.", 3.6),
    ("Then a celebrity arrives. Guests crowd around, and the celebrity can barely change direction. Starting and "
     "stopping become hard work.", 4.2),
    ("The guests are like the Higgs field. The celebrity is like a particle that interacts strongly with it, and "
     "so behaves as if it were heavy.", 3.2),
    ("It's a helpful picture. But like every analogy, it breaks down if we push it too far.", 3.0),
])

_scene("12", "Not friction: coupling", [
    ("The party suggests that the field slows particles down, like wading through honey. It doesn't.", 3.4),
    ("A particle with mass can glide through the Higgs field forever, at a steady speed, without losing any "
     "energy. The field is not a sticky material, and it is not friction.", 3.6),
    ("What the field changes is how hard it is to change a particle's motion: to speed it up, slow it down, or "
     "turn it. And that resistance is exactly what we called mass.", 3.8),
    ("Each kind of particle interacts with the Higgs field with its own strength. Physicists call this strength "
     "the coupling.", 3.0),
    ('The photon gets no rest mass from the Higgs background. An electron interacts weakly with it and is '
     'light. The top quark interacts strongly and is heavy. Yet a Higgs boson can still decay into photons '
     'through other particles, as we will see.', 3.8),
    ("In the language of quantum fields, a particle constantly interacts with the field's nonzero value, and "
     "that interaction gives it rest energy. And rest energy, as Einstein told us, is mass.", 3.6),
])

_scene("13", "A ladder of masses", [
    ("The couplings are wildly different. Let's put the particles on a ladder, where each step makes the mass "
     "ten times larger.", 3.2),
    ("The electron weighs about half an M e V. The muon, about two hundred times more. The tau, more than three "
     "thousand times the electron.", 3.8),
    ("The bottom quark is heavier still. And far up at the top sits the top quark, about one hundred seventy-three "
     "G e V: almost as heavy as an entire atom of gold.", 3.8),
    ("The top quark is more than three hundred thousand times heavier than the electron. Same field. Completely "
     "different couplings.", 3.4),
    ("You don't need a formula to read this ladder. These particles share the same background, but "
     'interact with it differently. Stronger interaction, larger rest mass. We can measure the pattern. '
     'Why nature chose these strengths remains a mystery.', 3.8),
    ("And the photon? It doesn't appear on this ladder at all. Its mass is exactly zero, so it has no step to "
     "stand on.", 3.0),
    ("But this raises an even deeper question. Why does the Higgs field have a nonzero value in the first "
     "place?", 3.4),
])

# Chapter 7 — Spontaneous symmetry breaking

_scene("14", "The balanced pencil", [
    ("To answer that, balance a pencil perfectly on its tip.", 3.2),
    ("Right now, the situation is perfectly symmetric. Gravity pulls straight down, and every direction around "
     "the pencil looks the same.", 3.4),
    ("But this balance is unstable. The tiniest breath of air, and the pencil falls.", 3.8),
    ("It lands pointing in one particular direction. The law of gravity didn't prefer that direction. The "
     "symmetry is still there in the law, but it is hidden in the result.", 3.4),
    ("Try again, and it falls a different way. Every direction was possible. Only one was chosen.", 4.0),
    ("Physicists call this spontaneous symmetry breaking. The laws stay symmetric. The outcome does not.", 3.6),
])

_scene("15", "Symmetric laws, lopsided worlds", [
    ("You have seen this before. Heat a magnet, and its tiny atomic magnets point every which way. Overall, no "
     "direction is special.", 3.2),
    ('Now let it cool. Within a region of the material, the tiny magnetic moments can line up with their '
     'neighbours. A direction emerges. Real magnets can contain many such regions, called domains; our '
     'drawing follows just one.', 4.2),
    ("Which way? Nothing in the laws of magnetism decides. The direction is chosen spontaneously, as the magnet "
     "settles into its lowest energy state.", 3.4),
    ("The Higgs mechanism uses a related idea, but its symmetry belongs to the fields' internal "
     'description. It does not pick a northward direction in your room. The analogy helps us separate the '
     'symmetry of the laws from the state we observe.', 3.2),
    ("When the universe settled into that state, the symmetry became hidden. The equations keep it. The vacuum "
     "does not show it.", 3.6),
    ("To see why the universe makes this choice, we have to look at the energy landscape of the Higgs field.", 3.0),
])

# Chapter 8 — The Mexican hat potential

_scene("16", "An energy landscape", [
    ('Think of potential energy as a landscape. A ball rolling downhill pictures a system approaching a '
     'lower-energy state. This is a map of possibilities, rather than a landscape somewhere in space.', 3.6),
    ('For a simple field, the landscape can look like a bowl. The lowest point is at zero background '
     'value. The field still exists there. Lowest energy does not mean absolute nothingness, and quantum '
     'fluctuations are still part of the picture.', 3.6),
    ("Give the field a little energy, and it wobbles around the bottom. Those wobbles are the field's "
     "particles.", 4.0),
])

_scene("17", "A hump in the middle", [
    ("The Higgs field's landscape has a different shape. In the middle, the ground rises into a hump.", 3.6),
    ("Zero field now sits on top of the hill. It is perfectly balanced, like the pencil on its tip. And just as "
     "unstable.", 3.4),
    ("The ball rolls off the hump and settles in a valley. And that valley is not at zero. The lowest energy "
     "state has a nonzero field value.", 4.0),
    ('Read the picture this way. Height means potential energy. Moving away from the centre means changing '
     'the field value. The centre is now unstable, and the lowest points lie in a valley around it. No '
     'algebra is needed: the shape carries the idea.', 4.0),
    ("That's all you need to remember. The valley sits at the field value we met before: about two hundred "
     "forty-six G e V.", 3.4),
])

_scene("18", "The Mexican hat", [
    ('But the real Higgs field has several components. We can picture two of them with a surface made by '
     'spinning our curve around its centre. It is a simplified map of field values, not the shape of '
     'space.', 4.0),
    ("Physicists call it the Mexican hat, or the bottom of a wine bottle. In the middle, a hump. All around it, "
     "a circular valley.", 3.8),
    ("A ball balanced on top could roll into the valley in any direction. Every point around the valley has "
     "exactly the same energy. The hat itself is perfectly symmetric.", 3.6),
    ("But the ball must land somewhere. Once it settles at one point, the symmetry is spontaneously broken. That "
     "is the Higgs vacuum.", 4.0),
    ('Compare resting points around the valley: they have the same potential energy. Moving still takes '
     'kinetic energy. In the full theory, the Higgs and weak-force fields fit together so that the W and Z '
     'acquire mass. Our hat is a guide to that mechanism.', 3.8),
    ("Rocking up and down the walls of the valley does cost energy. That wobble is a ripple in the Higgs field "
     "itself. Hold on to that idea. We will meet it again.", 3.8),
])

# Chapter 9 — When the universe acquired elementary particle masses

_scene("19", "The universe cools", [
    ("So when did the ball roll into the valley? To find out, we go back almost to the very beginning.", 3.0),
    ("A hundred-billionth of a second after the Big Bang, the universe was a searing soup of particles, at "
     "about two million billion degrees.", 3.6),
    ('At such high temperatures, our simplified Higgs landscape looks like an ordinary bowl. Its lowest '
     'point is at zero background value. The hot universe still teems with energy and interactions. Zero '
     'background does not mean that the field is absent.', 3.6),
    ("As space expanded, the universe cooled. The bottom of the bowl rose into a hump, and the valley "
     "appeared.", 4.2),
    ("The Higgs field settled to its nonzero value. Calculations show that in the Standard Model this happened "
     "smoothly, like fog lifting, rather than with a sudden snap.", 3.6),
])

_scene("20", "Masses switch on", [
    ('As the Higgs background grew, its effect on particle masses grew with it.', 2.8),
    ('Electrons and quarks acquired their Higgs-generated rest masses. This changed their properties; it '
     'was no cosmic brake. The hot particles continued moving rapidly, with motion depending on their '
     'energy and interactions with the surrounding plasma.', 4.0),
    ("The W and Z bosons became heavy, and the weak force shrank to a tiny range.", 3.6),
    ('The photon stayed massless. The Higgs background gives it no rest mass, and electromagnetism keeps '
     'its long reach. That does not mean photons can never be involved in a Higgs interaction.', 3.6),
    ('Today, every electron has the same rest mass. The common Higgs background helps explain that '
     'consistency. The early universe was more complicated than our drawing, but this change helped '
     'establish the particle properties we measure today.', 3.4),
    ("We now understand why physicists proposed the Higgs field. But an invisible field is only an idea, until "
     "you find evidence that it is real.", 3.2),
])

# Chapter 10 — What is the Higgs boson really?

_scene("21", "The ocean and the ripple", [
    ("So now we can finally answer the central question. What is the Higgs boson, really?", 3.4),
    ("Imagine a calm ocean, stretching in every direction. Its surface height represents the Higgs field's "
     'value, above zero. The real field is no liquid and has no surface. This picture simply separates a '
     'background from a ripple.', 3.6),
    ("Now strike the surface hard enough, and a ripple runs across it. That ripple is the Higgs boson.", 4.2),
    ("The field is everywhere, all the time. The boson is a brief, local excitation of that field: the wobble "
     "up and down the walls of the Mexican hat.", 3.8),
    ('The background helps give some elementary particles their rest masses. The boson lets us test that '
     'explanation experimentally. Finding the right ripple is powerful evidence for the field, and '
     'measuring its properties checks whether the theory describes nature.', 3.6),
    ("And making that ripple is hard. The Higgs boson has a mass of about one hundred twenty-five G e V, so "
     "creating one takes a concentrated burst of energy.", 3.2),
])

_scene("22", "A strange particle", [
    ("The Higgs boson is unlike any particle found before it.", 2.8),
    ('It has spin zero. Spin is an intrinsic quantum property. Other known elementary particles have '
     'nonzero spin. The circling symbols are visual shorthand: particles are not little spinning tops.', 3.6),
    ("It has no electric charge.", 2.6),
    ("And it is extraordinarily short-lived. It lasts less than a thousandth of a billionth of a billionth of a "
     "second. In that time, even light crosses only a few atomic nuclei.", 3.8),
    ('That makes it the first fundamental scalar particle ever discovered. Scalar means spin zero, with no '
     'intrinsic spin direction. Electrical neutrality is a separate property. Its measured properties '
     'match what the Higgs theory predicts.', 3.2),
    ("And one more thing. The Higgs boson does not fly around handing out mass to other particles. The mass "
     "comes from the field. The boson is a ripple in it.", 3.6),
    ("If physicists could make even one of these ripples, and catch the traces it leaves behind, they could "
     "finally test one of the most important predictions of modern physics.", 3.2),
])

# ===========================================================================
# ACT IV — THE REVELATION
# Chapter 11 — Returning to CERN: the hunt for the invisible
# ===========================================================================

_scene("23", "Racing protons", [
    ("So let's go back to CERN, and this time, follow the experiment from the inside.", 2.8),
    ("It begins with hydrogen gas. Strip away the electrons, and you are left with protons.", 3.4),
    ("Bunches of protons fly around the ring in opposite directions, steered by more than a thousand "
     "superconducting magnets, cooled to one point nine degrees above absolute zero. That's colder than outer "
     "space.", 3.6),
    ("In twenty twelve, each proton travelled only about eight metres per second slower than light, lapping the "
     "ring more than eleven thousand times every second.", 3.8),
    ("At four points around the ring, the beams cross. And the protons collide.", 3.6),
])

_scene("24", "Turning energy into matter", [
    ("A proton is not a solid ball. It's a crowded bag of quarks and gluons. In a collision, it is really one "
     "piece from each proton that hits head on.", 3.6),
    ('And when they hit, their energy can produce brand-new particles. Energy is conserved: some of the '
     "incoming motion becomes the rest energy of the particles created. Einstein's connection between mass "
     'and energy tells us why such a transformation is possible.', 3.8),
    ("Most collisions make familiar debris. A Higgs boson appears in only about one collision in three "
     "billion.", 3.6),
    ("Fortunately, in twenty twelve the LHC produced hundreds of millions of collisions every second.", 3.2),
    ("But even when a Higgs boson is made, nobody can see it directly. It falls apart almost instantly, long "
     "before it could reach any detector.", 3.4),
])

_scene("25", "Catching the debris", [
    ("So physicists look for what it leaves behind. Detectors like ATLAS and CMS are built like giant onions, "
     "with layers that each catch a different kind of particle.", 3.6),
    ("A powerful magnet bends charged particles, so their paths curl. The tighter the curl, the lower the "
     "particle's momentum.", 3.6),
    ('One clear signature is two photons. A Higgs boson can decay into a pair of high-energy photons, '
     'through quantum interactions involving charged particles. The photons fly apart and deposit energy '
     'in the calorimeter. So photons can help reveal the Higgs, even though its background gives them no '
     'rest mass.', 3.6),
    ("It happens in only about two of every thousand Higgs decays.", 3.0),
    ('Another signature is four leptons: electrons or muons. The Higgs decays through two Z particles, '
     "with at least one off its usual mass, and each produces a lepton pair. It's rare, about one Higgs in "
     'eight thousand for these electron and muon channels, but beautifully clean.', 3.8),
])

_scene("26", "The bump at 125", [
    ("From the energies and directions of the two photons, physicists can rebuild the mass of the particle that "
     "made them.", 3.6),
    ('For Higgs decays, the reconstructed values cluster around about one hundred twenty-five G e V. They '
     'do not all land on exactly one number. The detector has limited precision, which spreads the signal '
     'into a narrow peak.', 3.4),
    ("But ordinary collisions also make pairs of photons, all the time, at every possible mass. That's the "
     "background.", 3.2),
    ("So they plot every event. The background forms a smooth slope. And if a new particle is hiding there, it "
     "adds a small bump at one particular mass.", 4.0),
    ('More data make random fluctuations less important relative to the growing sample. The bump becomes '
     'easier to distinguish. These are simulated events. The real discovery required detailed background '
     'models, detector calibration and many cross-checks.', 4.4),
    ("But a bump could be a fluke. How sure do you need to be?", 3.0),
])

_scene("27", "Five sigma", [
    ("Particle physicists use a strict rule, called five sigma.", 2.8),
    ('Suppose the background model is right and there is no new particle. Five sigma means a result at '
     'least this extreme has a probability of about one in three and a half million at a specified mass, '
     'under that model. Searches across many masses need an additional statistical correction.', 3.8),
    ('That number is not the probability that the Higgs is false. It asks how surprising the data would be '
     'under the background explanation. Physicists also check the detectors, other decay channels and an '
     'independent experiment. A rare-looking bump alone is not enough.', 4.0),
    ("On the fourth of July, twenty twelve, ATLAS and CMS each reached about five sigma, independently, with "
     "two different detectors. That is why the room erupted.", 3.8),
    ('After nearly half a century, a new particle consistent with the Higgs had been found. Further '
     'measurements established its Higgs-like properties. But the discovery leaves us with a surprise '
     'about the mass of everything around us.', 3.6),
])

# Chapter 12 — The greatest misconception about the Higgs boson

_scene("28", "Seventy kilograms", [
    ("If the Higgs field gives particles their mass, does it give you yours? Imagine a person weighing seventy "
     "kilograms. How much of that comes from the Higgs field?", 3.6),
    ("Zoom in. The body is made of atoms. Each atom is a cloud of electrons around a tiny nucleus.", 3.8),
    ("The electrons do get their mass from the Higgs field. But they are so light that all the electrons in your "
     "body add up to only about twenty grams.", 3.6),
    ("Almost everything else is in the nuclei: protons and neutrons.", 3.2),
    ("And inside each proton are three quarks: two up quarks and one down quark. Their masses come from the "
     "Higgs field too.", 3.4),
])

_scene("29", "The missing ninety-nine percent", [
    ("So let's weigh them. An up quark is about two point two M e V. A down quark, about four point seven.", 3.2),
    ("Add them up, two ups and a down, and you get about nine M e V.", 3.2),
    ("But the proton weighs about nine hundred thirty-eight M e V. The quarks' rest masses make up only about "
     "one percent of it.", 4.0),
    ("So where does the other ninety-nine percent come from? Energy.", 3.8),
    ("Inside the proton, quarks race around at nearly the speed of light, bound by gluons into a seething knot "
     "of strong-force energy. And by E equals m c squared, that trapped energy shows up as mass.", 3.8),
    ("This picture is simplified. A proton's mass can't be cut into neat separate slices. But the conclusion is "
     "solid: most of a proton's mass comes from the strong force, not directly from the Higgs field.", 3.4),
])

_scene("30", "Where your mass really comes from", [
    ("Now go back to our seventy-kilogram person.", 2.8),
    ("The rest masses that come directly from the Higgs field, all the electrons plus all the quarks, add up to "
     "less than a kilogram.", 3.8),
    ("Nearly everything else, about ninety-nine percent of you, is energy locked up by the strong force inside "
     "protons and neutrons.", 3.8),
    ("So the Higgs field is not the source of most of your mass. That is one of the most common misconceptions "
     "about it.", 3.6),
    ("Where mass really comes from is a story big enough for a film of its own. But it leaves an obvious "
     "question. If the Higgs field adds so little to a proton, why does it matter so much?", 3.6),
])

# Chapter 13 — A universe without the Higgs mechanism

_scene("31", "Switch the field off", [
    ("Let's try a thought experiment. Remove the usual Higgs-generated masses while holding other "
     'ingredients fixed in our sketch. This is a simplified comparison. Predicting a complete alternative '
     'universe would be much harder.', 3.6),
    ("Protons and neutrons would still be heavy, because most of their mass comes from the strong force. Matter "
     "would not simply vanish.", 3.4),
    ("But the electron would lose its mass. And the size of an atom depends on the electron's mass. Make the "
     "electron ten times lighter, and every atom grows ten times wider.", 4.0),
    ("With a massless electron, atoms as we know them could not form. No stable atoms, no chemical bonds, no "
     "molecules, no chemistry.", 3.6),
    ("Nuclear physics would change too. The W and Z would become far lighter, the weak force would be "
     "transformed, and the delicate balance between protons and neutrons would shift.", 3.4),
])

_scene("32", "Why the Higgs matters", [
    ('Stars would burn differently, if at all. In our Sun, a crucial weak-interaction step allows protons '
     'to start the fusion chain. Changing elementary particle masses would change that process, and the '
     'conditions needed for familiar stars.', 3.6),
    ("No familiar atoms, no chemistry, no planets like ours, and no one to ask the question.", 3.8),
    ("So here is the real message. The Higgs field does not directly create most of your mass. But it sets the "
     "masses of electrons, quarks and the W and Z bosons, and those properties make our familiar universe "
     "possible.", 3.8),
    ("The Higgs field isn't the source of all mass. It is part of the foundation the universe is built on.", 3.8),
])

# ===========================================================================
# ACT V — BEYOND THE HIGGS
# Chapter 14 — The mysteries the Higgs left behind
# ===========================================================================

_scene("33", "A finished map with blank spaces", [
    ("The discovery completed the Standard Model, physics' most successful map of particles and forces. Every "
     "particle the theory predicted had now been found.", 3.6),
    ("But a finished map is not the whole territory. The Higgs opened at least six new mysteries.", 3.2),
    ("First, the couplings. Why does the top quark couple to the Higgs field hundreds of thousands of times "
     "more strongly than the electron? Nobody knows.", 3.4),
    ("Second, neutrinos. They have mass, but at least a million times less than the electron. Do they get it "
     "from the Higgs field too, or from something new?", 3.4),
    ("Third, dark matter. Most of the matter in the universe is invisible. Could the Higgs field be a bridge to "
     "it?", 3.4),
])

_scene("34", "Too light, and talking to itself", [
    ('Fourth, the hierarchy problem. Calculations suggest the Higgs mass could be sensitive to physics at '
     'energies roughly one hundred thousand trillion times larger. Yet we find it at one hundred '
     'twenty-five G e V. Why so small? This is a puzzle, rather than proof of new particles.', 3.8),
    ("It's like a pencil standing on its tip: the balance looks delicate. Perhaps an unknown principle or "
     'new physics explains it. Perhaps our expectations are wrong. Experiments must decide which ideas '
     'survive.', 3.6),
    ("Fifth, the Higgs field's conversation with itself. The shape of the Mexican hat is set by how the field "
     "interacts with itself. Measure that, and we test the shape of the hat directly.", 3.6),
    ("To do it, colliders must catch two Higgs bosons made together, an event far rarer still. It is one of the "
     "main goals of the coming years.", 3.2),
])

_scene("35", "Is our vacuum stable?", [
    ("And sixth, the most dramatic mystery of all. Is our vacuum stable?", 3.6),
    ("When physicists extend the Higgs landscape to enormous field values, using the measured masses of the "
     "Higgs boson and the top quark, something strange appears. Far beyond our valley, the ground may dip even "
     "lower.", 3.8),
    ("If so, our universe sits in a valley that is low, but not the lowest. Physicists call this a metastable "
     "vacuum.", 3.4),
    ("In principle, quantum physics would let the universe tunnel through the barrier, someday, somewhere. A "
     "bubble of a different vacuum would then spread at nearly the speed of light.", 3.8),
    ("But don't worry. The calculations suggest this is extraordinarily unlikely. The expected waiting time is "
     "vastly longer than the thirteen point eight billion years the universe has existed so far.", 3.6),
    ("And the answer depends on precise measurements, especially of the top quark's mass, and on whether new "
     "physics changes the landscape. It's an open question, not a prediction of doom.", 3.6),
])

_scene("36", "Higgs factories", [
    ("To answer these questions, physicists are planning the next generation of machines.", 2.8),
    ("First, the High-Luminosity LHC, expected to start around twenty thirty, will produce many more collisions, "
     "and many more Higgs bosons.", 3.4),
    ("Beyond that, physicists have proposed Higgs factories: colliders built to make millions of Higgs bosons in "
     "clean collisions of electrons and positrons.", 3.6),
    ("One proposal, the Future Circular Collider at CERN, would be a ring more than three times longer than the "
     "LHC.", 3.6),
    ("Each Higgs boson is a tiny window into the vacuum itself. Measure it precisely enough, and the cracks in "
     "our understanding may finally show.", 3.6),
])

# Chapter 15 — Cinematic conclusion

_scene("37", "The structure of nothing", [
    ("For centuries, people believed that mass was simply a basic property of matter. Something stuff just had.", 3.2),
    ("But quantum physics revealed something far stranger. Even what we call empty space has a hidden "
     "structure.", 3.8),
    ("The Higgs field is part of that structure. Its interactions help set the masses of the fundamental "
     "particles, shaping the matter and forces of our universe.", 3.8),
    ("In twenty twelve, humanity finally caught a ripple of this invisible field.", 4.0),
    ("But perhaps the greatest discovery was not a new particle. It was the realisation that the properties of "
     "matter are deeply connected to the nature of the vacuum itself.", 3.8),
    ("And somewhere within that seemingly empty space may lie the answers to some of the greatest mysteries of "
     "existence.", 6.0),
])

_scene("38", "Stay curious", [
    ("Thanks for watching. Stay curious.", 15.0),
])


# Public recording/render scenes combine related sequences. The original
# sequence-level cues remain available to the animation and number checks;
# no beat is discarded.
from scene_structure import GROUPS  # noqa: E402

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
