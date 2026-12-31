"""Narration source: continuous spoken prose, cut into visual beats.

Each beat is ``(spoken text, visual hold in seconds)``. A beat's window is the
time its words take at ``PACE`` words per second (a little slower than the
narrator's natural ~2.86 words per second, so the voice never races the
picture), plus the hold: extra seconds for a 3D move, a derivation step, a
live simulation or a moment to look. Beat start times and scene lengths are
*derived* from these windows, so ``config.SCENE_DURATIONS`` always matches the
script.

Scenes hold on a beat with ``common.beat(scene, t, i)``. Export joins the prose
for a voice recording and writes cue sheets separately
(``python -m utils.narration_export``).

Every number spoken here is checked against the model by
``python -m utils.qft_data`` — change a value in ``utils/physics_models.py``
and the check names the line that no longer agrees.

Spelling for the cloned voice: numbers and years are written out in words,
symbols as they are read aloud ("E equals h f", "a dagger", "G e V").
"""

from __future__ import annotations

import re

PACE = 2.75           # words per second used to size each beat's window
TRANSITION = 0.55     # closing fade of every scene, seconds
# Holds are written as the intended visual pause; this one factor tunes the
# whole film toward the brief's 40 minutes and 140-150 words per finished minute.
HOLD_SCALE = 0.56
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


# ---------------------------------------------------------------------------
# Chapter 1 — What is reality made of?
# ---------------------------------------------------------------------------

_scene("01", "Look at your hand", [
    ("Look at your hand. It feels solid. It has weight. It takes up space.", 2.4),
    ("Everything around you seems to be made of things. The chair you're sitting on. The screen you're watching. Even the air you breathe.", 1.6),
    ("So what are those things made of? Let's zoom in.", 1.8),
    ("Your skin is made of cells. Cells are built from molecules, like the long twisting strands of DNA.", 2.6),
    ("Molecules are made of atoms. Each atom is a tiny nucleus, wrapped in a cloud of electrons.", 2.6),
    ("Inside the nucleus are protons and neutrons. And inside each of those, quarks, bound together by gluons.", 2.8),
    ("For centuries, physics moved forward exactly like this, by finding smaller and smaller pieces. So the natural next question is: what are electrons and quarks made of?", 2.4),
])

_scene("02", "Ripples, not marbles", [
    ("Here, modern physics gives a remarkably different answer.", 1.8),
    ("In our most successful theory of elementary particles, an electron is not a tiny solid sphere. A photon is not a tiny ball of light.", 2.0),
    ("Instead, particles are quantized excitations of something more fundamental. Quantum fields.", 3.0),
    ("An electron field extends throughout space. So does the electromagnetic field. Quark fields, gluon fields and the Higgs field belong to the same description.", 2.6),
    ("But that raises deeper mysteries. If particles are excitations of fields, what exactly is being excited? What remains when every particle is removed? And could two observers disagree about whether empty space contains particles at all?", 2.6),
    ("The answers will take us from nineteenth-century magnets to the most precise predictions in science. Welcome to quantum field theory.", 2.0),
    ("What is a quantum field, really?", 4.4),
])

# ---------------------------------------------------------------------------
# Chapter 2 — The birth of field theory
# ---------------------------------------------------------------------------

_scene("03", "A number at every point", [
    ("Before quantum fields, we need a simpler idea. The idea of a field itself.", 1.6),
    ("Imagine measuring the temperature all over a room. Near the window, eighteen degrees Celsius. Near the heater, twenty-six. Somewhere in between, twenty-two.", 2.8),
    ("Every point in the room gets a number. That is a field. T equals T of x, y, z and t: temperature depends on position, and possibly on time.", 2.6),
    ("A field that gives one number to each point is called a scalar field.", 1.6),
    ("Now measure the wind across a landscape. At every point it has a speed and a direction. That is a vector field: v of x, y, z and t.", 2.8),
    ("But temperature describes moving molecules, and wind describes moving air. Could a field exist without any material substance underneath it? That question changed physics.", 2.2),
])

_scene("04", "Faraday's lines of force", [
    ("In the early nineteenth century, electric and magnetic forces were familiar. But how could a magnet pull on something without touching it?", 2.0),
    ("Was the force jumping instantly across empty space?", 1.6),
    ("Michael Faraday pictured it differently. Starting in the eighteen thirties, he developed the idea of lines of force.", 1.8),
    ("Sprinkle iron filings around a magnet, and they line up into graceful curves. To Faraday, these patterns revealed a physical condition of the space around the magnet.", 3.0),
    ("A charge doesn't reach across empty space. It creates an electric field, and another charge responds to the field right where it sits.", 2.4),
    ("We can define that field with a small test charge: E equals F over q. Force per unit charge, at every point. Every interaction becomes local.", 2.6),
])

_scene("05", "Light is a wave of fields", [
    ("A few decades later, James Clerk Maxwell turned Faraday's intuition into mathematics.", 1.8),
    ("By the mid eighteen sixties, his equations tied electricity, magnetism and light together.", 1.6),
    ("In empty space, they combine into a wave equation for the electric field.", 2.6),
    ("The equation predicts waves that travel at one over the square root of mu zero epsilon zero. Put in the measured electric and magnetic constants, and you get about three times ten to the eight meters per second.", 2.8),
    ("The measured speed of light.", 2.0),
    ("Light itself is an electromagnetic wave: electric and magnetic fields, regenerating each other as they race through space.", 3.4),
])

_scene("06", "No ether required", [
    ("But sound needs air. Water waves need water. So nineteenth-century physicists asked: what is light waving in? They imagined an invisible medium, the luminiferous ether.", 2.0),
    ("In eighteen eighty-seven, Albert Michelson and Edward Morley split a beam of light, sent the halves along perpendicular arms, and looked for an ether wind as the Earth moved.", 2.8),
    ("They didn't find the expected shift.", 2.2),
    ("In nineteen oh five, Einstein's special relativity made the ether unnecessary. The electromagnetic field itself can carry energy and momentum through a vacuum.", 2.2),
    ("Sunlight crosses about one hundred fifty million kilometers of nearly empty space to reach us, about eight minutes of travel. The field carries that energy the whole way. Its energy density is u equals epsilon zero over two E squared, plus one over two mu zero B squared.", 2.8),
    ("Space without matter can still hold energy. The field had become something real in its own right.", 2.0),
])

# ---------------------------------------------------------------------------
# Chapter 3 — Why ordinary quantum mechanics was not enough
# ---------------------------------------------------------------------------

_scene("07", "Energy comes in lumps", [
    ("By nineteen hundred, classical physics was in trouble. It couldn't explain the glow of hot objects, the stability of atoms, or how light and matter exchange energy.", 2.0),
    ("That year, Max Planck proposed that energy is exchanged in discrete amounts. Five years later, Einstein went further: light itself comes in quanta.", 2.2),
    ("A photon of frequency f carries energy E equals h f, where h is Planck's constant.", 2.4),
    ("Shine dim blue light on potassium, and electrons fly out. Shine blindingly bright red light, below the threshold frequency, and nothing escapes. Intensity can't make up for frequency. Each photon must carry enough energy by itself.", 3.0),
    ("In the nineteen twenties, quantum mechanics arrived in a rush. De Broglie gave matter waves. Heisenberg built matrix mechanics. And in nineteen twenty-six, Schrödinger wrote an equation for how a quantum state evolves.", 2.4),
    ("i h bar, d psi by d t, equals H psi. For a particle in a potential, H is a kinetic energy term plus V.", 2.6),
    ("It explained atomic energy levels and chemical bonding. But this Schrödinger equation is a nonrelativistic approximation. New physics was needed when relativity and changing particle numbers became essential.", 2.4),
])

_scene("08", "Energy becomes matter", [
    ("Special relativity links energy, momentum and mass. E squared equals p squared c squared, plus m squared c to the fourth.", 2.8),
    ("For a particle at rest, it becomes the most famous equation in physics. E equals m c squared.", 2.2),
    ("Read it the other way, and it opens an extraordinary door. Energy can become the rest mass of brand-new particles, as long as the conservation laws are respected.", 2.0),
    ("Two energetic photons can collide and produce an electron and its antimatter partner, the positron.", 2.8),
    ("And an electron meeting a positron can vanish into two photons.", 2.6),
    ("Now a fixed-particle description reaches its limit. It follows a fixed number of particles. How can it describe a particle that appears? Or one that ceases to exist? We need a framework in which the number of particles can change.", 2.4),
])

_scene("09", "Dirac and antimatter", [
    ("In nineteen twenty-eight, Paul Dirac found a relativistic equation for the electron.", 2.6),
    ("It brought special relativity and quantum mechanics together, and the electron's spin fell out naturally.", 1.8),
    ("But its solutions held a surprise: negative-energy solutions. Their modern field-theory interpretation led to antiparticles with positive physical energy. Antimatter.", 2.4),
    ("In nineteen thirty-two, Carl Anderson photographed cosmic-ray tracks in a cloud chamber inside a magnetic field. One track curved the wrong way for an electron. It had the electron's mass, but positive charge.", 3.0),
    ("The positron. A mathematical prediction had become physical reality.", 2.0),
    ("The lesson? Quantum mechanics wasn't wrong. Describing a fixed set of particles was simply not enough. The solution was to quantize the fields themselves, and let particles appear, disappear and interact. This was the birth of quantum field theory.", 2.6),
    ("But how do you turn a continuous field into a quantum system? It starts with a mass on a spring.", 2.0),
])

# ---------------------------------------------------------------------------
# Chapter 4 — When fields become quantum
# ---------------------------------------------------------------------------

_scene("10", "A mass on a spring", [
    ("Pull a mass on a spring, and let go. It swings back and forth, again and again.", 2.8),
    ("Its energy is kinetic plus potential. E equals p squared over two m, plus one half m omega squared x squared.", 2.6),
    ("In classical physics, any energy is allowed. A tiny swing, a huge swing, anything in between. The energy slides smoothly.", 2.4),
    ("Quantum mechanics changes this. The allowed energies become a ladder. E n equals h bar omega, times n plus one half, where n is zero, one, two, three, and so on.", 3.2),
    ("Neighboring rungs are separated by exactly h bar omega, which equals h f.", 2.2),
    ("And the lowest rung isn't zero. It sits at one half h bar omega: the zero-point energy. Even in its ground state, the oscillator keeps some energy, and its position is never perfectly sharp.", 2.8),
    ("Hold on to that half. It will help explain why empty space is not featureless.", 2.0),
])

_scene("11", "A field is many oscillators", [
    ("Now line up many masses, each joined to its neighbors by springs.", 2.2),
    ("Nudge one, and a wave runs down the whole chain.", 2.8),
    ("Shrink the spacing until the chain becomes continuous, and the displacement becomes a field: phi of x and t. In three dimensions, phi of r and t.", 2.6),
    ("A guitar string can vibrate in its fundamental mode, and in higher harmonics. Any shape it makes is a sum of these modes.", 2.8),
    ("The free electromagnetic field works this way. Through a Fourier expansion, it splits into independent modes, each with its own wavelength, momentum and frequency.", 2.4),
    ("And here's the remarkable part. Each independent mode behaves mathematically like a harmonic oscillator. Quantize every mode, and you have quantized the field.", 3.0),
    ("One warning. The chain of springs is an analogy for the mathematics. Space is not literally a lattice of springs.", 1.8),
])

_scene("12", "Counting photons", [
    ("Take the electromagnetic field inside an ideal box, a cavity. It supports many standing-wave modes.", 2.6),
    ("Quantize them, and the energy becomes a sum over modes. H equals the sum over k and lambda of h bar omega k, times N plus one half.", 2.8),
    ("k labels a mode's wavevector. Lambda labels its polarization. And N counts how many quanta occupy that mode.", 2.2),
    ("For the electromagnetic field, each quantum is a photon. A mode with zero photons sits in its ground state. Add one photon, and its energy rises by h bar omega. Add another, and it rises by the same amount again.", 3.0),
    ("So a photon is not a little object placed inside a wave. It is one quantum of excitation of the electromagnetic field.", 2.6),
])

_scene("13", "Creation and annihilation", [
    ("Quantum field theory has a tool for this: operators that change how many quanta a mode holds.", 1.8),
    ("The creation operator, a dagger, climbs one rung. The annihilation operator, a, steps down one.", 2.4),
    ("Acting on a state with n quanta, a dagger gives the square root of n plus one, times the state with n plus one. And a gives the square root of n, times the state with n minus one.", 2.8),
    ("Their product, a dagger a, simply counts. It is the number operator.", 2.0),
    ("Start from the vacuum, ket zero. Apply a dagger once, and you get a one-quantum state. Apply it again, and a two-quantum state. Particles become steps on a ladder, not permanent little objects.", 2.8),
    ("So what exactly is a quantum field? A classical field gives an ordinary number at every point. A quantum field, phi hat of x, is an operator at every point. More precisely, an operator-valued distribution: you get well-defined quantities by smearing it over a small region.", 2.8),
    ("And the field is not the state. The field operators describe what can be measured and excited. The state describes what the system is actually doing.", 2.4),
])

# ---------------------------------------------------------------------------
# Chapter 5 — Particles are excitations of quantum fields
# ---------------------------------------------------------------------------

_scene("14", "One field, countless particles", [
    ("For centuries, physicists imagined matter as ever smaller objects. Atoms. Then electrons, protons and neutrons. Then quarks and gluons.", 2.0),
    ("Quantum field theory changes the picture. An electron is a quantum excitation of the electron field.", 2.6),
    ("A photon is a quantum of the electromagnetic field. A gluon, of a gluon field. A Higgs boson, of the Higgs field.", 2.8),
    ("One field can carry an enormous number of particles. The particles are not what the field is built from. They emerge from the field's quantum behavior.", 2.6),
])

_scene("15", "Why every electron is identical", [
    ("Take an electron from your hand, and another from a distant galaxy. Completely different histories.", 2.2),
    ("Yet their rest mass is identical: about nine point one zero nine times ten to the minus thirty-one kilograms.", 2.0),
    ("Their charge is identical: about minus one point six zero two times ten to the minus nineteen coulombs.", 1.8),
    ("And so is their spin: one half.", 1.6),
    ("Why? Because both are excitations of the same electron field, whose dynamics fix those properties. Their states can differ in momentum, spin direction or position. Their intrinsic properties cannot.", 2.8),
    ("Quantum mechanics goes further still. Identical particles carry no hidden labels. Swap two electrons, and nothing physical changes.", 2.8),
])

_scene("16", "Fermions and bosons", [
    ("But not all fields behave alike. Their excitations come in two great families: fermions and bosons.", 2.0),
    ("Fermions have half-integer spin: electrons, quarks, neutrinos. Bosons have integer spin: photons, gluons, the Higgs boson.", 2.6),
    ("The difference is written into the operators. For bosons, a and a dagger obey a commutation relation. For fermions, b and b dagger obey an anticommutation relation.", 2.8),
    ("And one consequence is striking. b dagger squared equals zero. Try to create two identical fermions in the same complete quantum state, and you get nothing at all.", 2.8),
    ("That is the Pauli exclusion principle. It builds atomic shells, the periodic table, chemical bonds, and the stability of ordinary matter.", 2.4),
    ("Bosons are the opposite. Many photons can crowd into the same mode. That is what makes a laser possible.", 2.6),
    ("One small mathematical sign. Two completely different worlds.", 2.0),
])

_scene("17", "Why particles look like dots", [
    ("So if particles are field excitations, why do detectors register single, localized clicks?", 2.0),
    ("Send electrons, one at a time, toward two slits. The quantum state spreads through both, like a wave.", 2.6),
    ("But each detection is a single dot on the screen.", 2.8),
    ("Keep going, and the dots build an interference pattern. Wave-like evolution. Discrete detection events.", 3.6),
    ("Quantum field theory keeps both features, and adds one more: particles can be created and destroyed. The word particle is still useful. It just doesn't mean what it meant in classical physics.", 2.4),
])

# ---------------------------------------------------------------------------
# Chapter 6 — The invisible architecture of the universe
# ---------------------------------------------------------------------------

_scene("18", "The Standard Model", [
    ("So how many fields does the universe contain, and how do they fit together?", 1.8),
    ("Through the twentieth century, physicists organized a zoo of discoveries into one framework: the Standard Model.", 2.0),
    ("It is a quantum field theory of three fundamental interactions: electromagnetic, weak and strong. Gravity is not included.", 2.6),
    ("The matter fields come in two kinds, quarks and leptons, in three generations. Up, charm, top. Down, strange, bottom. Electron, muon, tau. And three neutrinos.", 3.2),
    ("Ordinary stable matter mostly needs just three: up quarks, down quarks and electrons. A proton's valence quarks are up, up, down. A neutron's are up, down, down.", 2.8),
    ("But that's only the outline. Inside, quark and gluon fields seethe with activity, far beyond three valence quarks. An atom is not a pile of little balls. It is a bound quantum system of interacting fields.", 2.6),
])

_scene("19", "Symmetry writes the rules", [
    ("The Standard Model also contains gauge fields, which carry the interactions.", 1.6),
    ("The photon carries electromagnetism between charged matter. Eight gluons carry the strong interaction between color-charged quarks and gluons. The W plus, W minus and Z bosons carry the weak interaction, behind processes like beta decay.", 2.8),
    ("The underlying structure is a gauge symmetry: S U three, times S U two, times U one.", 2.6),
    ("You don't need the group theory to see the point. These symmetries strictly limit how fields can interact. Nature doesn't let them couple any way they like.", 2.2),
    ("In nineteen eighteen, the mathematician Emmy Noether proved a deep link between symmetry and conservation. If the laws don't change with time, energy is conserved. If they don't depend on position, momentum is conserved. And if they don't depend on direction, angular momentum is conserved.", 3.2),
    ("The architecture of the universe is written in symmetry.", 2.0),
])

_scene("20", "The Higgs field", [
    ("But symmetry created a puzzle. The electroweak symmetry seemed to demand massless force carriers. Yet the weak force has an extremely short range, as if its bosons were heavy.", 2.2),
    ("In nineteen sixty-four, Robert Brout, François Englert, Peter Higgs and others found a way out: a new scalar field with an unusual potential.", 2.2),
    ("V of H equals minus mu squared H dagger H, plus lambda times H dagger H, squared. Its shape is like the bottom of a wine bottle.", 2.8),
    ("The center is not the lowest point. The field settles in the trough, with a nonzero vacuum expectation value: v, about two hundred forty-six G e V.", 3.2),
    ("Elementary fermions gain mass through their Yukawa coupling to it: m f equals y f times v, over root two. A stronger coupling means a heavier particle. The top quark couples strongly. The electron, barely at all.", 3.0),
    ("The same mechanism gives mass to the W and Z bosons, while the photon stays massless.", 2.2),
    ("And the Higgs field is not a thick syrup slowing particles down. There's no friction. It changes the mass terms in the equations themselves.", 2.4),
])

_scene("21", "July 4, 2012", [
    ("For almost fifty years, the mechanism was a prediction waiting for its particle.", 1.8),
    ("On July fourth, twenty twelve, the ATLAS and CMS collaborations at CERN announced a new particle consistent with the Higgs boson.", 2.2),
    ("Its mass: about one hundred twenty-five G e V. A long-missing piece of the Standard Model had appeared.", 3.0),
    ("But it raises a strange question. The Higgs field has a nonzero value even where there are no Higgs particles. So what does it really mean for space to be empty?", 2.8),
])

# ---------------------------------------------------------------------------
# Chapter 7 — Why empty space is not empty
# ---------------------------------------------------------------------------

_scene("22", "The quantum vacuum", [
    ("Imagine a perfectly sealed chamber.", 1.8),
    ("Pump out every gas molecule. Remove every speck of dust. Shield it from all outside radiation, and cool it toward absolute zero.", 3.2),
    ("Classically, that's empty space. But quantum field theory separates two things: the absence of particles, and the absence of fields. The fields are still there.", 2.8),
    ("The vacuum is the lowest-energy state of the fields. H acting on ket zero gives E vacuum times ket zero. The vacuum isn't the absence of quantum physics. It is a particular quantum state.", 2.6),
    ("Remember the half? Every bosonic mode keeps its zero-point energy, one half h bar omega. Add them all up, and the formal sum is E vacuum equals one half the sum of h bar omega k.", 2.6),
    ("Include modes of ever higher frequency, and the sum diverges. The absolute vacuum energy needs careful treatment. But differences in vacuum energy, and vacuum correlations, can be measured.", 2.8),
])

_scene("23", "Fluctuations, carefully", [
    ("The uncertainty principle says some pairs of quantities can't both be sharp. For position and momentum, delta x delta p is at least h bar over two.", 2.4),
    ("A field and its conjugate momentum obey a similar rule.", 1.6),
    ("So in the vacuum, the average field can be exactly zero, while its spread is not. The expectation of phi squared, minus the square of the expectation of phi, is greater than zero.", 2.8),
    ("Zero average. Nonzero uncertainty.", 2.4),
    ("Here are sample field shapes drawn from the vacuum's probability distribution. They are snapshots of possibilities, not a movie of space boiling.", 3.0),
    ("In a stationary vacuum, nothing is literally shaking from moment to moment. The fluctuations live in the statistics and correlations of measurements. So can they have consequences you can measure?", 2.4),
])

_scene("24", "The Lamb shift", [
    ("In nineteen forty-seven, Willis Lamb and Robert Retherford probed hydrogen with microwaves.", 2.0),
    ("Dirac's theory said two of its states, two S one half and two P one half, should have exactly the same energy.", 2.6),
    ("They don't. The experiment found a small gap, at a frequency of about one thousand fifty-eight megahertz.", 2.8),
    ("Using delta E equals h delta f, that's about four point three seven times ten to the minus six electron volts. Tiny. And yet it revealed a limit of the original relativistic electron theory.", 2.6),
    ("Quantum electrodynamics explains the shift through radiative corrections: the electron's self-energy and vacuum polarization. An electron in hydrogen can't be understood without the quantum electromagnetic field around it.", 2.6),
])

_scene("25", "The Casimir effect", [
    ("In nineteen forty-eight, Hendrik Casimir predicted something even more striking.", 1.8),
    ("Place two uncharged, perfectly conducting plates a small distance a apart, in vacuum.", 2.6),
    ("The conducting surfaces change the electromagnetic boundary conditions. They reshape the field's allowed modes, and the zero-point energy depends on the plates' separation.", 3.0),
    ("The energy difference depends on the separation, and the result is a pressure. F over A equals minus pi squared h bar c, over two hundred forty a to the fourth. The minus sign means the plates attract.", 2.8),
    ("Notice the fourth power. Halve the gap, and the pressure grows sixteen times.", 2.8),
    ("In nineteen ninety-seven, Steven Lamoreaux made a landmark precision measurement of the force, between a sphere and a plate.", 2.0),
    ("Careful, though. This doesn't prove tiny particles are popping in and out of the gap. It shows that the quantum electromagnetic field, interacting with matter at boundaries, has real mechanical consequences.", 2.4),
])

_scene("26", "Sampling the vacuum", [
    ("For decades, the vacuum was studied through its effects on matter.", 1.6),
    ("In twenty fifteen, researchers at the University of Konstanz probed it more directly.", 1.6),
    ("An ultrashort laser pulse passes through a special crystal. The electric field there slightly rotates the pulse's polarization. Repeat the measurement again and again, and you can read the statistics of the field.", 3.0),
    ("Even with no light coming in, the measurements carried an extra spread: a contribution from vacuum field fluctuations.", 2.6),
    ("You may have heard that empty space is filled with virtual particles popping in and out of existence. Treat that as a cartoon.", 2.0),
    ("Virtual particles are internal pieces of certain calculations. They aren't detectable particles borrowing energy from nothing. The deeper story is fields, their states, and their correlations. And those correlations are stranger still.", 2.6),
])

# ---------------------------------------------------------------------------
# Chapter 8 — The entangled quantum vacuum
# ---------------------------------------------------------------------------

_scene("27", "Entanglement", [
    ("Take two quantum systems, A and B. Classically, you could describe each one on its own.", 1.8),
    ("Quantum mechanics allows states that can't be split into separate pieces. Consider the singlet: one over root two, times up-down minus down-up.", 2.8),
    ("Neither spin has a definite direction of its own. Yet measure both along the same axis, and they always come out opposite. This entangled state predicts those opposite outcomes. Opposite results alone would not establish entanglement.", 3.0),
    ("And entanglement isn't limited to pairs of particles. A quantum field can be entangled between different regions of space, even in its vacuum state.", 2.2),
    ("Pick two points, x and y, and look at the correlation function: G of x y equals the vacuum expectation of phi at x times phi at y.", 2.6),
    ("Each field value averages zero. Their product doesn't. Here it is, computed for a simple field on a chain. Nearby regions are strongly correlated, and the correlation fades with distance, but not abruptly.", 3.2),
    ("The vacuum is not a collection of independent little regions. Its structure reaches across space.", 1.8),
])

_scene("28", "Correlation is not a signal", [
    ("That sounds like it clashes with relativity. No causal influence can travel faster than light.", 1.8),
    ("Take two events separated by a distance delta r and a time delta t. If delta r is greater than c delta t, not even light can connect them. They are spacelike separated.", 2.8),
    ("So how can field measurements there be correlated? Because correlation is not causation.", 2.4),
    ("For this scalar field, causality demands that the commutator of phi at x and phi at y is zero whenever they are spacelike separated. This is microcausality. A local operation here cannot be used to send a message there. But the vacuum correlation itself need not vanish.", 2.8),
    ("In twenty twenty-two, researchers reported measuring vacuum-field correlations between spacelike-separated regions. Two ultrashort laser pulses, each about one hundred ninety-five femtoseconds long, sampled regions separated by about four hundred seventy femtoseconds of light-travel time.", 2.8),
    ("No message traveled faster than light. And this alone wasn't a Bell test. But the vacuum's correlation structure was detected.", 2.2),
    ("Back in nineteen sixty-one, Reeh and Schlieder proved something stranger. Acting on the vacuum with operators in one small region can approximate any state of the whole theory. It doesn't allow faster-than-light signals. But it shows how deeply the vacuum ties local and global together.", 2.6),
])

# ---------------------------------------------------------------------------
# Chapter 9 — Are particles observer-dependent?
# ---------------------------------------------------------------------------

_scene("29", "The Unruh effect", [
    ("Two observers carry ideal particle detectors through the same vacuum.", 1.8),
    ("One drifts at constant velocity. The other accelerates, steadily, forever.", 2.6),
    ("The inertial detector sees nothing. The accelerating one responds as if it were bathed in warm thermal radiation.", 3.0),
    ("This is the Unruh effect, worked out by William Unruh in nineteen seventy-six, building on work by Stephen Fulling and Paul Davies. The temperature is T U equals h bar a, over two pi c k B.", 2.6),
    ("It grows in proportion to the acceleration, but the numbers are absurdly small. At Earth's surface gravity, nine point eight one meters per second squared, it's about four times ten to the minus twenty kelvin.", 2.6),
    ("To reach just one kelvin, you'd need an acceleration of about two point four seven times ten to the twenty meters per second squared. No wonder it's so hard to observe directly.", 2.6),
])

_scene("30", "Horizons and Hawking", [
    ("Why would acceleration matter? A particle is defined by how we split a field into positive- and negative-frequency modes. And that split depends on whose clock you use.", 2.4),
    ("The inertial and accelerating observers use different coordinates, so they split the same field differently. Their operators are related by a Bogoliubov transformation: b equals alpha a, plus beta a dagger.", 2.8),
    ("One observer's vacuum can contain the other's particles.", 2.2),
    ("An eternally accelerating observer also has a horizon: a region of spacetime they can never see. Restrict the vacuum to the side they can see, and it looks thermal. The Unruh effect is a fingerprint of vacuum entanglement.", 2.8),
    ("In nineteen seventy-four, Stephen Hawking predicted something related: black holes should emit thermal radiation. T H equals h bar c cubed, over eight pi G M k B. The heavier the black hole, the colder it glows.", 2.8),
    ("The standard Unruh effect has not been directly measured with an accelerating detector, though laboratory analogues have been explored. But the lesson stands. The particle content of a field state can depend on the observer.", 2.6),
])

# ---------------------------------------------------------------------------
# Chapter 10 — How quantum fields interact
# ---------------------------------------------------------------------------

_scene("31", "Quantum electrodynamics", [
    ("If fields never interacted, the universe would be unrecognizable. No atoms. No light emitted or absorbed. No chemistry, no starlight, no electronics.", 2.4),
    ("Everything interesting comes from interactions. The electron field couples to the electromagnetic field. Quark fields couple to gluon fields. Many fields couple to the Higgs field.", 2.2),
    ("Quantum electrodynamics, Q E D, describes charged matter and light. Its Lagrangian, in natural units, has three parts.", 2.6),
    ("The first describes the free electron field. The second, the free electromagnetic field. And the third, minus e psi bar gamma mu psi A mu, couples them together.", 2.8),
    ("In the late nineteen forties, Richard Feynman introduced diagrams to organize these calculations. Every diagram is built from one basic vertex, where an electron line meets a photon line.", 2.4),
    ("Join vertices, and you can calculate annihilation, pair production, Compton scattering, and electrons repelling each other.", 3.0),
    ("But a Feynman diagram is not a photograph of particles on definite paths. It's a term in a calculation.", 2.0),
])

_scene("32", "Matter into light, light into matter", [
    ("When an electron meets a positron, their energy can turn into electromagnetic excitations.", 1.8),
    ("From a pair nearly at rest, two photons fly out back to back, each carrying about five hundred eleven k e V.", 2.8),
    ("This isn't just accelerator physics. It is how P E T scans work. A ring of detectors catches the photon pairs from positrons annihilating inside the body.", 3.0),
    ("The reverse works too. Two photons can make an electron-positron pair, if their energy in the center-of-momentum frame is at least two m e c squared: about one point zero two two M e V.", 2.8),
    ("A single photon alone in empty space can't do it. Energy and momentum can't both be conserved. It needs a partner: another photon, or a nucleus.", 2.6),
    ("And one more distinction. Real photons are observable excitations, with E equals p c. Virtual photons, inside diagrams, don't obey that rule. They aren't particles borrowing energy. Energy and momentum are conserved throughout.", 2.6),
])

# ---------------------------------------------------------------------------
# Chapter 11 — Taming infinity
# ---------------------------------------------------------------------------

_scene("33", "Renormalization", [
    ("Then came a crisis. Physicists tried to calculate how the quantum field changes an electron's own mass and charge.", 1.8),
    ("The calculations integrate over arbitrarily large momenta. And the answers came out infinite.", 2.8),
    ("How could a theory predict an infinite correction, when experiments measure perfectly finite values?", 1.8),
    ("In the late nineteen forties, Feynman, Schwinger and Tomonaga found powerful ways to tame the problem, and Freeman Dyson showed that their approaches agree.", 2.2),
    ("The key insight: the parameters written in the equations are not the quantities we measure. A bare mass, m zero, equals a renormalized mass, m R, plus a counterterm, delta m. The infinities are absorbed into a consistent redefinition.", 2.8),
    ("Fix a few quantities by experiment, and everything else becomes a finite prediction. Feynman, Schwinger and Tomonaga shared the nineteen sixty-five Nobel Prize.", 2.0),
    ("Kenneth Wilson later gave renormalization a physical meaning. A description depends on the scale you look at. Water flows like a smooth fluid, even though it's made of molecules. In the same way, a field theory can describe low energies without knowing every short-distance detail. That's effective field theory.", 2.8),
])

_scene("34", "The most precise prediction", [
    ("Renormalization has a stunning consequence. The strength of an interaction depends on the energy scale.", 2.0),
    ("The fine-structure constant, alpha equals e squared over four pi epsilon zero h bar c, is about one over one hundred thirty-seven at low energies. Near the Z boson mass, it's roughly one over one hundred twenty-eight. Electromagnetism grows stronger at short distances.", 2.8),
    ("The strong force does the opposite. At high energies it weakens. That's asymptotic freedom, discovered in nineteen seventy-three by David Gross, Frank Wilczek and David Politzer. It's why quarks act almost free when probed up close, yet stay confined inside protons.", 2.8),
    ("Now the electron's magnetism. Dirac's theory predicts a g-factor of exactly two.", 2.0),
    ("Q E D adds a small correction. In nineteen forty-eight, Schwinger computed the first term: alpha over two pi, about zero point zero zero one one six.", 2.6),
    ("In twenty twenty-three, a measurement found g over two equals one point zero zero one one five nine six five two one eight zero five nine. A relative uncertainty of about zero point one three parts per trillion.", 3.0),
    ("Comparing theory and experiment at that level also depends on independent measurements of alpha. But a theory built from abstract fields predicts the electron's magnetism to about one part in a trillion.", 2.4),
])

# ---------------------------------------------------------------------------
# Chapter 12 — Simulating quantum reality and the origin of mass
# ---------------------------------------------------------------------------

_scene("35", "Where your mass comes from", [
    ("Electromagnetism is weak enough to calculate step by step. The strong interaction is a much harder problem. And it hides where most of your mass comes from.", 2.0),
    ("You may have heard that the Higgs field gives everything its mass. That's incomplete.", 2.2),
    ("Take a proton. Its mass-energy is about nine hundred thirty-eight M e V. Its valence quarks: two up quarks, about two point two M e V each, and one down quark, about four point seven.", 2.8),
    ("Add them up: about nine point one M e V. Roughly one percent of the proton.", 2.8),
    ("The rest comes from the quark and gluon fields themselves: their motion, their interactions, the nonperturbative structure of the proton. E equals m c squared, read backwards. Energy bound inside a system adds to its mass.", 2.8),
    ("So the Higgs is essential for the masses of elementary particles like quarks and electrons. But most of the mass of ordinary matter comes from strong-interaction dynamics.", 2.2),
    ("The theory behind it is quantum chromodynamics. Unlike photons, gluons carry the charge they respond to, color charge, so gluons interact with each other. At ordinary energies the coupling is strong, and step-by-step perturbation theory breaks down.", 2.6),
])

_scene("36", "Computing the proton", [
    ("In nineteen seventy-four, Kenneth Wilson introduced lattice gauge theory.", 1.8),
    ("Replace continuous spacetime with a grid. Quark fields live on the sites. Gluon fields live on the links between them. The spacing acts as a short-distance regulator.", 3.0),
    ("Then repeat the calculation with finer and finer spacing, to approach the continuum.", 2.8),
    ("The lattice is a computational tool. It doesn't mean space is really a grid.", 1.6),
    ("Working in imaginary time with statistical sampling, supercomputers can explore Q C D where perturbation theory fails. In two thousand eight, an international collaboration computed the masses of the proton, the neutron and other light hadrons from quarks and gluons, consistent with experiment.", 2.8),
    ("Some problems, especially real-time dynamics, are still brutally hard for classical computers. In twenty sixteen, a team in Innsbruck used a few trapped ions as a tiny quantum simulator of a simple lattice gauge theory, the Schwinger model: Q E D in one spatial dimension. They watched particle-antiparticle pairs being created, and entanglement grow.", 3.0),
    ("It isn't our universe's vacuum. It's a controllable quantum system mimicking a field theory. But it's a glimpse of how quantum computers might help us explore quantum fields.", 2.2),
])

# ---------------------------------------------------------------------------
# Chapter 13 — Is there something beneath quantum fields?
# ---------------------------------------------------------------------------

_scene("37", "Open questions", [
    ("Quantum field theory explains matter, the vacuum and particle interactions with remarkable precision. But is it the final theory? Some of the deepest mysteries come from quantum field theory itself.", 2.0),
    ("Imagine a field whose potential has two valleys, a higher one and a lower one. A field in the higher valley can sit there for an extremely long time: a false vacuum. Through quantum tunneling, it could eventually drop into the lower one.", 2.8),
    ("Calculations with the Standard Model Higgs suggest our vacuum may be metastable, depending on particle masses and on physics at very high energies. If so, its expected lifetime is vastly longer than the age of the universe. Not a threat. An open question.", 2.4),
    ("Then there's the cosmological constant. Add up zero-point energies with a Planck-scale cutoff, and you get an enormous vacuum energy. The observed dark energy density is only about ten to the minus nine joules per cubic meter. The naive mismatch is roughly one hundred twenty orders of magnitude, depending on how you estimate it.", 2.8),
    ("And gravity is still missing. Einstein's general relativity describes gravity as the geometry of spacetime. It works as an effective quantum field theory at low energies, but not all the way down to the Planck length: about one point six times ten to the minus thirty-five meters.", 2.6),
    ("Even the mathematics is unfinished. Proving that four-dimensional quantum Yang-Mills theory exists and has a mass gap is one of the Clay Institute's Millennium Prize Problems.", 2.2),
    ("String theory, loop quantum gravity, holography, and ideas linking spacetime to quantum information explore possible deeper structures. None is an experimentally established theory of quantum gravity. Perhaps fields are fundamental. Perhaps they emerge from something deeper. Modern physics doesn't yet know.", 2.6),
])

_scene("38", "What it means to exist", [
    ("We began with a simple question. What is reality made of?", 2.2),
    ("Molecules revealed atoms. Atoms revealed electrons and nuclei. Nuclei revealed quarks and gluons.", 2.6),
    ("But quantum field theory changed the question itself. Perhaps the fundamental ingredients aren't tiny objects moving through empty space. Perhaps particles are manifestations of underlying quantum fields.", 2.4),
    ("Even with no particles, the vacuum keeps its quantum structure. Its correlations extend across space. Its interactions shift the energy levels of atoms. Energy can create new particles. And most of the mass of matter comes from interacting fields.", 2.8),
    ("Yet deep questions remain. What sets the structure of the vacuum? How does gravity fit with quantum physics? Are quantum fields the deepest layer of reality, or just the most successful description we've found so far?", 2.6),
    ("The light reaching your eyes, the atoms in your hand, the matter in distant stars: all follow the same underlying laws.", 2.4),
    ("Quantum field theory may not be the final answer to what the universe is made of. But it is one of humanity's deepest discoveries about what it means for something to exist.", 4.4),
])

_scene("39", "Stay curious", [
    ("Thanks for watching. Stay curious.", 15.0),
])


# Public recording/render scenes combine related shots. The original shot-level
# cues remain available to the animation and number checks; no beat is discarded.
from scene_structure import GROUPS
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
