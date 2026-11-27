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
``python -m utils.electricity_data`` — change a value in
``utils/physics_models.py`` and the check names the line that no longer agrees.

Spelling for the cloned voice: numbers and years are written out in words,
symbols as they are read aloud ("I equals d Q by d t", "E F", "k B T").
"""

from __future__ import annotations

import re

PACE = 2.75           # words per second used to size each beat's window
TRANSITION = 0.55     # closing fade of every scene, seconds
# Holds are written as the intended visual pause; this one factor tunes the
# whole film toward the brief's 39:30 and 140-150 words per finished minute.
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
# Chapter 1 — The great electricity paradox
# ---------------------------------------------------------------------------

_scene("01", "The light-switch paradox", [
    ("Flip a switch, and a room fills with light. Charge a phone, start a computer, and the same thing happens. Something arrives, almost instantly.", 2.0),
    ("We call it electricity. We have built an entire civilization around it. And yet the explanation most of us learned in school tells only a small part of the story.", 1.2),
    ("The school picture says that electricity is electrons flowing through a wire, like water flowing through a pipe.", 1.8),
    ("But zoom into a copper wire carrying a current, and follow the electrons' average motion. It is astonishingly slow. Often less than a millimeter per second. At that pace, a net drift of one meter could take hours.", 2.4),
    ("Yet the light comes on almost at once. How is that possible?", 2.2),
])

_scene("02", "Three clues", [
    ("It gets stranger. Inside a copper wire that isn't connected to anything at all, electrons occupy quantum states with speeds of more than a thousand kilometers per second.", 1.8),
    ("And another clue waits outside the copper, in the surrounding space. Keep that possibility in mind; we will return to where the energy goes.", 2.2),
    ("So what is electricity, really? Is it moving electrons? Is it energy? An electromagnetic wave? Or something deeper still?", 2.4),
    ("To find out, we'll follow more than two centuries of discovery: from a rubbed piece of amber, through the quantum structure of matter, all the way to quantum field theory.", 2.0),
    ("By the end of this journey, you may never look at an ordinary copper wire the same way again.", 1.0),
    ("What is electricity, really?", 4.4),
])

# ---------------------------------------------------------------------------
# Chapter 2 — The historical search for electricity
# ---------------------------------------------------------------------------

_scene("03", "Amber and an invisible fluid", [
    ("Long before anyone knew about atoms, electricity was already a mystery. Around six hundred B C, Greek thinkers noticed that amber, when rubbed, could pull on light objects like bits of straw.", 2.2),
    ("Their word for amber was elektron. Two thousand years later, it gave electricity its name.", 1.4),
    ("In sixteen hundred, the English physician William Gilbert studied electric and magnetic effects systematically. Yet nobody knew what electricity actually was.", 1.4),
    ("In the eighteenth century, one influential idea was that electricity was an invisible fluid, spread through all matter.", 1.4),
    ("Benjamin Franklin suggested that an object could hold an excess of this fluid, or a deficiency. He described the two states as positive and negative.", 1.8),
    ("It was a reasonable guess. And it left behind one of the strangest conventions in modern physics.", 1.2),
])

_scene("04", "Current flows backwards", [
    ("Following Franklin's picture, current was drawn flowing from positive to negative. We still draw it that way today.", 1.6),
    ("But in a metal wire, the charges that actually move are electrons, and electrons are negative. So they drift the other way.", 2.2),
    ("Conventional current points one way. Electron drift points the other. For most circuit calculations it makes no difference: negative charge moving left carries the same current as positive charge moving right.", 1.8),
    ("Why the mismatch? Simple. The convention existed long before the electron was discovered.", 2.0),
])

_scene("05", "From sparks to a steady current", [
    ("In eighteen hundred, Alessandro Volta stacked discs of zinc and copper, separated by brine-soaked cloth. His voltaic pile was an early battery, and it could drive a sustained current.", 2.2),
    ("For the first time, electric current could be studied for minutes and hours, not just in sparks.", 1.2),
    ("In eighteen twenty, Hans Christian Ørsted saw a compass needle swing beside a wire carrying current. Electricity and magnetism were connected.", 2.0),
    ("In eighteen twenty-seven, Georg Ohm found the relationship between voltage, current and resistance.", 1.4),
    ("In eighteen thirty-one, Michael Faraday showed that a changing magnetic field can drive a current. Electromagnetic induction.", 2.2),
    ("In the eighteen sixties, James Clerk Maxwell brought electricity and magnetism together in one mathematical theory. It predicted waves of electric and magnetic fields, traveling at the speed of light.", 1.8),
    ("Light itself was electromagnetic.", 3.0),
    ("In eighteen eighty-four, John Henry Poynting described how electromagnetic energy moves. Remember that name. It will come back.", 1.6),
    ("But one question remained. What actually carries electric charge through matter?", 1.6),
])

_scene("06", "Thomson finds the electron", [
    ("In eighteen ninety-seven, J J Thomson studied cathode rays in glass tubes with most of the air pumped out. A faint glow revealed their path.", 1.8),
    ("He bent the beam with charged plates, and with magnets. From how far it bent, he could work out the ratio of its charge to its mass.", 2.6),
    ("The rays were made of negatively charged particles, with a charge-to-mass ratio far larger than that of any charged atom. A singly charged hydrogen ion has a charge-to-mass ratio about eighteen hundred times smaller.", 1.8),
    ("These particles became known as electrons. For the first time, scientists had identified a constituent of matter responsible for carrying current through metals.", 2.6),
    ("But knowing what carries the charge doesn't tell us how the energy travels.", 1.0),
    ("So if electrons carry the current in a copper wire, how fast do they actually move? The answer is far more surprising than you might expect.", 1.4),
])

# ---------------------------------------------------------------------------
# Chapter 3 — The surprisingly slow electron
# ---------------------------------------------------------------------------

_scene("07", "What a current really is", [
    ("Electricity is a broad word, covering everything charges and electromagnetic fields can do. Electric current is much more precise.", 1.2),
    ("Picture a surface cutting across a wire. Current is the rate at which charge crosses that surface. I equals d Q by d t.", 2.6),
    ("One ampere means one coulomb of net charge crossing every second.", 1.6),
    ("Each electron carries a charge of about one point six times ten to the minus nineteen coulombs. So one ampere means about six point two four times ten to the eighteen electrons crossing every second.", 2.4),
    ("More than six billion billion, every second. Surely they must be racing through the wire?", 1.8),
    ("Surprisingly, no.", 2.0),
])

_scene("08", "Deriving the drift speed", [
    ("A copper wire is already packed with mobile electrons. Even with no current, they are constantly on the move, in every direction, with no overall preference.", 2.2),
    ("Apply an electric field, and their average motion picks up a tiny bias along the wire. That average is the drift velocity.", 2.4),
    ("Now count. In a short time, d t, every carrier within a distance v d d t of our surface crosses it. That's a slice of wire with volume A times v d d t.", 2.8),
    ("Multiply by n, the number of carriers per cubic meter, and by the charge each one carries, e. The current is I equals n e A v d.", 2.4),
    ("Turn it around: v d equals I over n e A.", 2.0),
    ("Take a copper wire with a cross-section of one square millimeter, carrying one ampere. With about one conduction electron per atom, n is about eight point five times ten to the twenty-eight per cubic meter.", 2.0),
    ("Put in the numbers, and the drift speed is about seven point three times ten to the minus five meters per second.", 2.6),
    ("That's about zero point zero seven three millimeters per second. At that average pace, drifting one meter would take about three point eight hours.", 2.8),
    ("The wire holds so many electrons that even this tiny average drift produces a substantial current.", 1.6),
])

_scene("09", "Three very different speeds", [
    ("A lot of confusion about electricity comes from mixing up three completely different speeds.", 1.2),
    ("First, the drift speed in our wire: about seven times ten to the minus five meters per second.", 1.6),
    ("Second, copper's characteristic Fermi velocity, the speed at the Fermi surface in a simple free-electron model: about one point five seven million meters per second. We'll see where that comes from.", 1.8),
    ("Third, the speed of an electrical signal along a cable: typically of the order of a hundred million meters per second.", 1.6),
    ("And for comparison, light in vacuum: almost three hundred million meters per second.", 1.6),
    ("Nearly thirteen orders of magnitude separate the slowest from the fastest.", 2.6),
    ("The electrons don't need to travel from the battery to the bulb. The charges are already everywhere in the circuit.", 1.6),
    ("When the switch closes, an electromagnetic disturbance spreads around the circuit, changing the local fields, and the charges already near the bulb respond.", 2.6),
    ("The response is extremely fast, but not instantaneous. No signal, and no cause, travels faster than light.", 1.8),
])

_scene("10", "Alternating current goes nowhere", [
    ("Now consider alternating current. In a direct current circuit, the electrons keep a steady average drift in one direction. In an alternating current circuit, that drift keeps reversing.", 1.6),
    ("I equals I zero sine omega t.", 2.0),
    ("At fifty hertz, the direction flips one hundred times every second.", 2.0),
    ("In our copper wire, with a peak current of one ampere, how far does the average electron move before turning back? About zero point two three micrometers.", 2.6),
    ("That's smaller than a typical bacterium. The electrons mostly just jiggle in place.", 1.8),
    ("Yet alternating current powers entire cities. So delivering electrical energy can't mean shipping electrons from the power station to your home.", 1.8),
    ("We'll return to that mystery. But first, a more basic question. Why are electrons able to move through copper at all?", 1.6),
])

# ---------------------------------------------------------------------------
# Chapter 4 — Inside a copper crystal
# ---------------------------------------------------------------------------

_scene("11", "Into the copper", [
    ("A copper wire looks smooth and uniform. Zoom in, and it's a patchwork of tiny crystal grains. Zoom further, and each grain is a neat, repeating array of atoms.", 3.0),
    ("Copper has atomic number twenty-nine: twenty-nine protons, and in a neutral atom, twenty-nine electrons.", 1.6),
    ("Its ground-state configuration is an argon core, then three d ten, four s one.", 2.4),
    ("Notice that single electron in the outermost four s orbital. It's loosely held, and spread far from the nucleus.", 2.0),
    ("That outer electron plays an important part in copper's conductivity. But in a solid, the picture changes completely.", 1.2),
    ("When enormous numbers of copper atoms come together, their outer orbitals overlap. The resulting quantum states no longer belong to individual atoms. They can extend across the whole crystal.", 2.6),
])

_scene("12", "The copper crystal", [
    ("Copper crystallizes in a face-centered cubic structure: atoms at the corners of a cube, and at the center of every face.", 2.8),
    ("The edge of that cube, the lattice constant, is about zero point three six one five nanometers.", 1.6),
    ("Each atom has twelve nearest neighbors.", 3.4),
    ("Four atoms belong to each cube. Divide by the cube's volume, and you get about eight point five times ten to the twenty-eight atoms per cubic meter. The same n we used for the drift speed.", 2.2),
    ("The positive ion cores form the lattice. The outer electrons occupy states spread through the whole crystal. Together, this collective structure is metallic bonding.", 2.2),
    ("You may have heard it called the electron sea. Handle that word with care. These electrons aren't tiny marbles swimming between atoms. They are quantum objects, described by wavefunctions.", 2.0),
    ("And copper's real electronic structure mixes its four s, four p and three d states. One free electron per atom is a useful approximation, not the complete description.", 1.4),
])

_scene("13", "Drude's pinball machine", [
    ("In nineteen hundred, just three years after Thomson's discovery, the German physicist Paul Drude proposed the first microscopic theory of electrical conduction.", 1.6),
    ("He treated the conduction electrons as a classical gas, bouncing around inside the metal.", 2.0),
    ("Apply a field, and between collisions each electron accelerates. Every collision scrambles its motion again. The result is a slow average drift, and a finite resistance.", 3.0),
    ("It worked surprisingly well. It linked conductivity to the density of electrons, and to how often they scatter.", 1.4),
    ("But it failed elsewhere. A classical gas of electrons should soak up plenty of heat. Real metals barely notice their electrons when heated. At room temperature, the electrons' share of the heat capacity is only about one percent of the classical prediction.", 2.4),
    ("Something was missing. In the nineteen twenties, quantum mechanics supplied it. Arnold Sommerfeld brought quantum statistics into the electron gas. Felix Bloch then built in the periodic crystal.", 2.2),
    ("To understand why copper conducts and diamond doesn't, we have to abandon electrons as classical balls, and look at the quantum states of an entire crystal.", 1.6),
])

# ---------------------------------------------------------------------------
# Chapter 5 — From atomic orbitals to energy bands
# ---------------------------------------------------------------------------

_scene("14", "Electrons are waves", [
    ("In nineteen twenty-four, Louis de Broglie proposed that particles such as electrons have wave-like properties.", 1.6),
    ("Their wavelength is set by their momentum. Lambda equals h over p. More momentum, shorter wavelength.", 2.8),
    ("Two years later, Erwin Schrödinger wrote down his famous wave equation. For stationary states, H psi equals E psi.", 2.2),
    ("Instead of a miniature planet orbiting a nucleus, an electron's state is described by a wavefunction, psi. Its squared magnitude gives a probability density: where the electron is likely to be found.", 2.6),
    ("And in an isolated atom, only certain bound-state energies are allowed. They form a ladder of discrete levels.", 2.2),
    ("But something remarkable happens when atoms come close together.", 1.2),
])

_scene("15", "From two atoms to a band", [
    ("Take two identical atoms, each with one orbital at the same energy. Far apart, they don't notice each other.", 1.6),
    ("Bring them closer. The orbitals overlap and mix. One combination, the bonding orbital, drops in energy. The other, the antibonding orbital, rises.", 3.0),
    ("Three atoms give three levels. Ten atoms, ten levels.", 3.0),
    ("For N atoms, one orbital each gives N spatial states, packed into a fixed energy range.", 2.4),
    ("A cubic centimeter of copper holds around ten to the twenty-three atoms. The levels crowd so closely that they merge into an almost continuous range. An energy band.", 2.6),
    ("The width of the band is set by how strongly neighbors interact, not by how many atoms there are.", 1.6),
    ("So the electronic properties of a solid don't come from single atoms alone. They emerge from the collective quantum structure of the whole material.", 1.6),
])

_scene("16", "Why band gaps appear", [
    ("An electron inside a crystal feels a potential that repeats with the lattice. V of r plus R equals V of r, where R is any lattice step.", 2.6),
    ("Electron waves traveling through this periodic landscape are partly reflected by every row of atoms. Usually, those reflections cancel out.", 1.8),
    ("But when the wavelength fits the lattice spacing just right, the reflections add up. The traveling waves turn into two standing waves.", 2.6),
    ("One piles its charge onto the positive ions, and its energy drops. The other piles it between them, and its energy rises.", 2.4),
    ("Between those two energies, there are no ordinary bulk electron states at all. That forbidden range is a band gap.", 2.4),
    ("E g equals E C minus E V: the bottom of the conduction band minus the top of the valence band.", 2.0),
    ("Band gaps shape much of how a solid handles electricity and light.", 1.2),
    ("And look at what these crystal states are like. A single state spreads over many atoms at once. That doesn't mean the electron is a tiny ball teleporting from atom to atom. It means its quantum state can't be assigned to any one atom.", 2.4),
    ("But extended states alone don't make a conductor. What matters is which states are filled, and which are empty.", 1.4),
])

# ---------------------------------------------------------------------------
# Chapter 6 — The Pauli principle and the Fermi sea
# ---------------------------------------------------------------------------

_scene("17", "The exclusion principle", [
    ("If copper is full of mobile electrons, why doesn't a disconnected wire carry a current all by itself? The answer lies in a remarkable quantum rule.", 1.6),
    ("In nineteen twenty-five, Wolfgang Pauli introduced the exclusion principle: two identical fermions cannot occupy the same complete quantum state.", 2.0),
    ("Electrons are fermions, with spin one half. So one spatial orbital can hold two electrons, one spin up and one spin down. Never a third.", 2.6),
    ("This principle explains the structure of atoms, much of the periodic table, and many properties of solids.", 1.2),
    ("Now imagine cooling a metal toward absolute zero. Classical physics suggests every electron would eventually come to rest.", 2.0),
    ("Quantum mechanics predicts something completely different. The electrons can't all crowd into the lowest state. They stack up, two per spatial state, filling higher and higher energies.", 3.0),
    ("At absolute zero, the top of that stack is called the Fermi energy.", 2.0),
])

_scene("18", "The Fermi sea", [
    ("Picture each electron state as a point in momentum space. A free electron's energy grows with the square of its momentum, so states of equal energy lie on spheres.", 2.0),
    ("Fill the lowest states first, two electrons per point, and the occupied states form a ball: the Fermi sphere. Its surface is the Fermi surface.", 3.4),
    ("For an ideal free-electron gas, the Fermi energy depends only on the electron density. E F equals h bar squared over two m, times three pi squared n, to the power two thirds.", 2.4),
    ("Put in copper's electron density, and E F comes out at about seven point zero electron volts.", 2.0),
    ("Electrons at the Fermi surface move with the Fermi velocity: v F equals the square root of two E F over m.", 1.6),
    ("That's about one point five seven million meters per second. About one thousand five hundred seventy kilometers per second, even near absolute zero.", 2.6),
    ("This large motion remains even without thermal excitation. Quantum statistics fills higher-momentum states, even in the coldest metal.", 1.6),
    ("So the mystery sharpens. If electrons occupy states this fast, why is there no current?", 1.8),
])

_scene("19", "Why fast electrons carry no current", [
    ("The answer is symmetry.", 2.0),
    ("In a metal at equilibrium, for every occupied state moving one way, there's an occupied state moving the opposite way, just as fast.", 2.0),
    ("Add up all the velocities, and they cancel. The average velocity is zero, so the net current is zero.", 2.6),
    ("Now apply an electric field. Every electron is pushed the same way, and the whole Fermi sphere shifts, very slightly.", 3.0),
    ("Now a few more electrons move one way than the other. That tiny imbalance is the electric current we measure.", 2.0),
    ("And the shift is minute. Our drift speed is about twenty billion times smaller than the Fermi velocity.", 2.0),
    ("Huge individual speeds. A tiny collective imbalance. That is a current in a metal.", 2.0),
])

_scene("20", "Fermi-Dirac and the filled band", [
    ("Above absolute zero, the occupation of states follows the Fermi-Dirac distribution. f of E equals one over e to the E minus mu over k B T, plus one.", 2.6),
    ("At absolute zero, it's a sharp step. Every state below the Fermi level is full. Every state above is empty.", 1.8),
    ("Warm the metal, and the edge softens, but only a little. At room temperature, k B T is about zero point zero two six electron volts, tiny next to copper's seven.", 3.0),
    ("So ordinary conduction is dominated by electrons near the Fermi level. States deep below are surrounded by other occupied states, with nowhere nearby to go.", 2.0),
    ("This explains why the classical Drude model predicted too much electronic heat capacity. Only a thin shell near the Fermi surface responds appreciably to a small temperature change.", 1.8),
    ("Now picture a band in which every state is occupied. A weak field shifts the states, but the band stays full. Opposite velocity contributions still cancel across the band. A completely filled band carries no ordinary current.", 2.6),
    ("A partly filled band is different. Empty states sit right next to filled ones, so the occupation can shift, and a current can flow.", 2.0),
    ("Conductivity needs electrons. But it also needs available quantum states.", 2.4),
])

# ---------------------------------------------------------------------------
# Chapter 7 — Conductors, insulators and semiconductors
# ---------------------------------------------------------------------------

_scene("21", "Metal, diamond, graphite", [
    ("Copper, silicon and diamond are all made of atoms full of electrons. Yet their electrical behavior could hardly be more different. The reason is hidden in their energy bands.", 1.4),
    ("In a metal like copper, silver or aluminum, the Fermi level falls inside an allowed band, or bands overlap. Either way, empty states sit right above the filled ones.", 2.4),
    ("Apply a field, and the electrons respond. No large jump across a gap is needed. That's why metals generally conduct so well.", 1.8),
    ("Diamond is pure carbon. Each carbon atom bonds strongly to four neighbors, in a rigid, three-dimensional tetrahedral network.", 3.2),
    ("Its valence band is completely full, and the conduction band sits about five point five electron volts higher.", 2.0),
    ("Room-temperature thermal energy, about zero point zero two six electron volts, can almost never bridge that gap. Pure diamond is an excellent electrical insulator.", 2.0),
    ("Now graphite. Also pure carbon, but arranged in flat sheets of hexagons. And graphite conducts electricity, especially along its layers.", 3.2),
    ("Same element. Different atomic arrangement. Dramatically different electrical properties. Conductivity isn't simply a property of atoms. It emerges from structure and bonding.", 1.6),
])

_scene("22", "Semiconductors", [
    ("Silicon sits in between. In the ideal picture, at absolute zero, its valence band is full and its conduction band is empty.", 1.6),
    ("But its gap is much smaller than diamond's: about one point one two electron volts at room temperature.", 2.0),
    ("So some electrons gain enough thermal energy to jump across.", 2.8),
    ("Each one leaves behind an empty state in the valence band: a hole. Neighboring electrons can shift into it, so the hole moves, and it behaves like a positively charged carrier.", 3.0),
    ("So in a semiconductor, current can be carried by electrons and by holes.", 1.6),
    ("Line up the gaps. Germanium, zero point six six. Silicon, one point one two. Gallium arsenide, one point four two. Diamond, five point five electron volts. And copper has no gap at its Fermi level at all.", 3.0),
    ("For these examples, available states at the Fermi level allow metallic conduction. In gapped materials, the gap size and the available carriers distinguish insulating and semiconducting behavior.", 1.8),
])

_scene("23", "Doping", [
    ("The remarkable thing about semiconductors is that we can engineer them.", 1.4),
    ("Replace a few silicon atoms with phosphorus. Phosphorus has five valence electrons, one more than its four bonds need. That extra electron is easily freed into the conduction band. This is n-type silicon.", 2.6),
    ("Replace a few with boron instead. Boron has only three. It leaves a bond one electron short, which can capture an electron from a neighbor, creating a hole. This is p-type silicon.", 2.6),
    ("Conductivity depends on both kinds of carriers. Sigma equals e times n mu n plus p mu p.", 2.6),
    ("Change the carrier concentrations, and you change the conductivity, by many orders of magnitude.", 1.8),
    ("And control the carriers with electric fields, and you can decide whether current flows at all.", 1.4),
])

_scene("24", "The transistor", [
    ("In nineteen forty-seven at Bell Labs, John Bardeen and Walter Brattain demonstrated the point-contact transistor. William Shockley led the group and developed the junction-transistor concept soon afterward.", 2.0),
    ("Modern chips use field-effect transistors. A voltage on the gate creates an electric field in the semiconductor below.", 1.8),
    ("The field draws carriers into a thin channel. The channel conducts, and current flows. Remove the voltage, and the channel fades away.", 3.2),
    ("On. Off. A switch with no moving parts, controlled by a field.", 2.2),
    ("Billions of these switches work together inside a modern processor.", 2.4),
    ("Every smartphone, every computer, every graphics processor and AI accelerator depends on controlling the electrical behavior of quantum materials.", 1.6),
    ("The digital revolution is, in a very real sense, an application of quantum physics.", 2.0),
    ("But if electrons occupy extended states in copper, why does a wire resist them at all? And why does a computer get hot?", 1.6),
])

# ---------------------------------------------------------------------------
# Chapter 8 — Resistance, Bloch waves and superconductivity
# ---------------------------------------------------------------------------

_scene("25", "What resistance really is", [
    ("In school we meet Ohm's law: V equals I R. And for a uniform wire, R equals rho L over A.", 2.2),
    ("A longer wire resists more. A thicker wire resists less. Rho, the resistivity, belongs to the material.", 2.4),
    ("But these equations describe resistance. They don't explain where it comes from. Why does copper resist at all? And why does that resistance usually rise when it's heated?", 1.4),
    ("Drude's model gives a first answer. Sigma equals n e squared tau over m, where tau is the characteristic time between momentum-scrambling collisions.", 2.4),
    ("More effective scattering means a shorter tau, a lower conductivity, and a higher resistivity.", 1.6),
    ("Put in copper's measured resistivity, and tau comes out at about two point five times ten to the minus fourteen seconds.", 1.8),
    ("Here's the surprise. In that time, an electron at the Fermi surface travels about forty nanometers. That's more than a hundred lattice spacings, without scattering.", 3.0),
    ("If electrons were tiny balls crashing into every atom, that would be impossible. So what lets them slip through?", 2.0),
])

_scene("26", "Bloch waves", [
    ("In nineteen twenty-eight, Felix Bloch worked out how electron waves move through a periodic crystal.", 1.6),
    ("His result is now called Bloch's theorem. Psi n k of r equals e to the i k dot r, times u n k of r.", 2.6),
    ("The function u has the same periodicity as the lattice. The exponential is a traveling wave. Together, they make a wave that carries the crystal's pattern along with it.", 3.2),
    ("The periodic arrangement of atoms is already built into the electron's state. So in the independent-electron picture, a perfectly periodic, motionless lattice doesn't, by itself, cause ordinary resistance.", 2.4),
    ("That challenges the familiar picture of electrons constantly crashing into every atom in a metal.", 2.0),
    ("Real materials, though, are neither perfectly periodic nor motionless.", 1.6),
])

_scene("27", "Where resistance comes from", [
    ("First, vibrations. Atoms jiggle around their positions, and the collective vibrations of a crystal are quantized. Each quantum of vibration is called a phonon.", 3.0),
    ("Electrons can exchange energy and crystal momentum with phonons. Heat a metal, and there are more of them, so the resistivity of copper rises.", 2.0),
    ("Second, defects. Vacancies, impurities, dislocations and grain boundaries. Each one breaks the perfect pattern and can scatter electron waves.", 2.6),
    ("Even near absolute zero, these flaws leave a residual resistance.", 2.4),
    ("Third, electrons interact with each other, and under the right conditions, with help from the lattice, that can add to the resistivity too.", 1.2),
    ("Now we can see where the heat comes from. The power delivered to a resistor is P equals I V. Or, using Ohm's law, I squared R.", 2.0),
    ("The electric field does work on the charge carriers. Scattering hands that energy on to the lattice, as vibrations. We feel it as Joule heating.", 2.6),
    ("That's why heaters glow, why power lines lose energy, and why processors need cooling. But what if ordinary resistance could disappear entirely?", 1.6),
])

_scene("28", "Resistance vanishes", [
    ("In nineteen eleven, Heike Kamerlingh Onnes and his team cooled mercury with liquid helium, which his laboratory had only recently learned to make.", 1.8),
    ("As the temperature fell to about four point two kelvin, the resistance suddenly vanished, within the precision of their instruments.", 3.0),
    ("This became known as superconductivity.", 1.8),
    ("In nineteen thirty-three, Walther Meissner and Robert Ochsenfeld found something even stranger: in the Meissner state, a superconductor expels magnetic field from its bulk, apart from a thin surface layer.", 2.4),
    ("This is the Meissner effect. A merely perfect conductor would trap whatever field it already had. Expelling it showed that superconductivity is a distinct state of matter.", 2.2),
    ("It's one reason a magnet can float above a cooled superconductor.", 3.0),
])

_scene("29", "Cooper pairs", [
    ("For decades, superconductivity resisted explanation. Then, in nineteen fifty-seven, John Bardeen, Leon Cooper and Robert Schrieffer developed the B C S theory of conventional superconductivity.", 1.8),
    ("Electrons repel each other. But in a crystal, a passing electron tugs the positive ions slightly toward its path.", 2.6),
    ("That brief pucker of positive charge can attract a second electron. Through the lattice vibrations, electrons near the Fermi level can feel an effective attraction.", 2.8),
    ("Under the right conditions, electrons form correlated Cooper pairs. The drawing is a mechanism sketch: in conventional superconductors these pairs overlap across many atomic spacings, rather than forming little molecules.", 2.4),
    ("The pairs participate in one coherent collective state. An excitation gap develops, and the condensate can carry steady current without ordinary resistive decay, below the critical temperature, field and current limits.", 2.6),
    ("Each electron still obeys the exclusion principle. It's the collective paired state that shows boson-like behavior.", 1.6),
    ("The result is a current with no ordinary DC resistance at all.", 2.4),
    ("Not every metal superconducts, and not every superconductor works this way. But superconductivity is one of the most striking examples of quantum mechanics on a scale you can see.", 1.6),
    ("So now we know how electrons carry current, and why materials resist it. But our first mystery remains. If electrons drift so slowly, how does electrical energy travel so fast?", 1.8),
])

# ---------------------------------------------------------------------------
# Chapter 9 — Where electrical energy actually travels
# ---------------------------------------------------------------------------

_scene("30", "Fields", [
    ("Return to our original circuit: a battery, copper wires, a switch, and a light bulb.", 1.8),
    ("Circuit theory says the battery creates a potential difference, which establishes a current. But it doesn't say where in space the energy travels.", 1.6),
    ("For that, we return to Maxwell. His theory has two central quantities: the electric field, E, and the magnetic field, B.", 2.4),
    ("Charges create electric fields. Moving charges create magnetic fields. These fields act on charges, and changes in them spread through space at a finite speed.", 2.4),
    ("Maxwell's theory predicts that speed from two constants of electricity and magnetism. c equals one over the square root of mu zero epsilon zero.", 2.0),
    ("It comes out at almost three hundred million meters per second. The speed of light.", 2.6),
    ("Light, radio waves and electrical signals all belong to the same electromagnetic family.", 2.2),
])

_scene("31", "When the switch closes", [
    ("So what really happens when a switch closes?", 1.4),
    ("The electromagnetic configuration of the circuit changes. Tiny amounts of charge redistribute on the surfaces of the wires.", 2.4),
    ("Those surface charges help shape the electric field inside the wire, pointing along it, and driving the current.", 2.2),
    ("The change spreads out from the switch, along the wires and through the space around them, at a speed set by the circuit's geometry and materials.", 3.0),
    ("When it reaches the bulb, the electrons already in the filament respond to the new local field. No electron had to make the journey from the battery.", 2.4),
    ("That's how slowly drifting electrons can be part of a circuit that responds almost instantly.", 1.8),
])

_scene("32", "Poynting's discovery", [
    ("In eighteen eighty-four, John Henry Poynting found a way to follow electromagnetic energy through space.", 1.4),
    ("The flow is described by a vector, now called the Poynting vector. In vacuum, S equals one over mu zero, times E cross B.", 2.6),
    ("Its direction is the direction energy flows. Its size is the power crossing each square meter: watts per square meter.", 2.2),
    ("Wherever both fields exist, energy can flow, even through empty space.", 1.6),
    ("Look at a coaxial cable: an inner wire, an outer sleeve, and insulation in between.", 2.6),
    ("The electric field points outward from the inner wire. The magnetic field circles around it. So E cross B points along the cable.", 3.0),
    ("In this ideal coaxial cable, the energy flows through the insulating gap between the conductors. Real conductors also absorb some energy because they have resistance.", 2.4),
    ("Add up S over that ring-shaped cross-section, and you get exactly V times I. With twelve volts and two amperes, twenty-four watts flow through the gap.", 2.6),
    ("The circuit equation and the field picture are two consistent descriptions of the same physical process.", 1.4),
])

_scene("33", "How energy enters a resistor", [
    ("Now a resistor. Inside and around a resistive wire, the electric field points along the wire, and the magnetic field circles it.", 2.2),
    ("E cross B now points inward. Energy flows into the wire, from the space around it.", 3.0),
    ("Poynting's theorem keeps the books. The rate of change of field energy, plus the energy flowing out, equals minus J dot E: the energy handed over to matter.", 2.6),
    ("In a steady circuit, the field energy doesn't change. So all the energy flowing in through the surface becomes heat. Exactly I squared R.", 2.4),
    ("Notice that the circuit fields can be steady. This energy flow does not require a freely propagating radiation wave, even though a hot resistor may also emit thermal radiation.", 2.0),
])

_scene("34", "The paradox, solved", [
    ("Now we can solve our opening paradox. There are two different processes at work.", 1.2),
    ("Charge transport: described by electric current, carried by charges, measured in amperes. Here, the electron drift can be incredibly slow.", 2.0),
    ("Energy transport: described by electromagnetic energy flux, carried by the fields, with power measured in watts. Here, changes in the fields propagate incredibly fast.", 2.0),
    ("In a working circuit, energy leaves the battery and flows through the space around the wires, toward the bulb. The conductors guide the fields, and set the boundaries that shape the flow.", 3.2),
    ("In the filament's resistance, the energy finally enters the material, and becomes heat and light.", 2.0),
    ("Electrons are essential. Without them, there'd be no current, and no surface charges to guide the fields. But they aren't little packages carrying energy all the way from the power station to your home.", 1.8),
    ("Charges and fields work together, continuously.", 2.0),
    ("Perhaps electricity is fundamentally an interaction between charged particles and electromagnetic fields. But quantum physics takes us one step further. What are those particles and fields made of?", 1.8),
])

# ---------------------------------------------------------------------------
# Chapter 10 — Electricity in quantum field theory
# ---------------------------------------------------------------------------

_scene("35", "Particles are ripples in fields", [
    ("We began with electrons as tiny balls flowing through a wire. Quantum mechanics replaced that picture with wavefunctions, energy bands and collective quantum states.", 1.6),
    ("Modern physics goes deeper still. In quantum field theory, the fundamental ingredients are fields, filling all of space.", 2.6),
    ("Particles are quantized excitations of these fields. These moving sheets are a visual analogy, not literal surfaces or a fabric filling space.", 3.0),
    ("An electron is an excitation of the electron field. A photon is an excitation of the electromagnetic field.", 2.6),
    ("Every electron in your copper wire is an excitation of the same electron field, which is one way to understand why all electrons are exactly identical.", 2.2),
    ("Paul Dirac laid much of the foundation in the late nineteen twenties, uniting quantum mechanics and special relativity for the electron.", 1.8),
])

_scene("36", "Quantum electrodynamics", [
    ("The theory of how charged matter and light interact is quantum electrodynamics, Q E D. It combines quantum mechanics, special relativity and electromagnetism.", 1.6),
    ("In the nineteen forties, Richard Feynman, Julian Schwinger and Sin-Itiro Tomonaga developed its modern formulations.", 2.0),
    ("Q E D explains how electrons interact electrically, how atoms absorb and emit light, and much more, with extraordinary precision.", 1.4),
    ("A photon is a quantum of electromagnetic radiation. Its energy is E equals h f.", 2.0),
    ("When an atom drops from a higher energy state to a lower one, the difference can emerge as a photon.", 2.2),
    ("In perturbative calculations, the electric repulsion between two electrons is drawn as an exchange of virtual photons.", 2.6),
    ("But virtual photons aren't tiny bullets on definite paths. They're elements of a calculation, not particles you could catch.", 1.6),
    ("So an ordinary DC current is not a stream of real photons racing through copper. Classical electromagnetic fields emerge from the underlying quantum theory, in the appropriate limits.", 1.8),
])

_scene("37", "Layers of electricity", [
    ("So what is electricity made of, then?", 1.8),
    ("At the deepest level an ordinary circuit needs, there's the electron field, whose excitations carry charge. The electromagnetic field, which couples to charged matter. And the atomic nuclei that give the material its structure.", 2.4),
    ("No single electron, photon or atom is electricity. Electricity is the name for a family of phenomena arising from electric charge and its electromagnetic interactions. An electric current is one of them.", 2.2),
    ("Now stack the layers hidden inside a simple circuit.", 1.2),
    ("Quantum mechanics shapes the atom. Atoms together build energy bands. Quantum statistics decides which states are filled. An electric field tilts the balance, and a current flows. Fields carry the energy. Scattering turns it into heat.", 4.2),
    ("And beneath it all, charged matter and the electromagnetic field interact quantum mechanically.", 1.8),
    ("The electricity powering our homes isn't separate from quantum physics. It is quantum physics, emerging at the scale of everyday life.", 2.4),
])

# ---------------------------------------------------------------------------
# Final chapter — The answer hidden in a light switch
# ---------------------------------------------------------------------------

_scene("38", "The answer in a light switch", [
    ("So the next time you turn on a light, remember what's really happening.", 1.4),
    ("Inside the copper, electrons occupy quantum states that extend through the material. The exclusion principle governs which of them are filled.", 2.0),
    ("The band structure lets them respond to an electric field. Their collective motion is an electric current, even though their average drift is incredibly slow.", 2.0),
    ("Meanwhile, electromagnetic fields carry energy from the source toward the device.", 2.0),
    ("What began with a rubbed piece of amber led us to electrons, electromagnetic waves, quantum mechanics, semiconductors and quantum fields. From lighting a room to powering artificial intelligence.", 2.0),
    ("Electricity is not merely electrons flowing through a wire. It's one of the most familiar ways the quantum universe reveals itself, hidden behind something as ordinary as a light switch.", 4.0),
])

_scene("39", "Stay curious", [
    ("Thanks for watching. Stay curious.", 9.0),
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
