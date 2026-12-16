"""Narration source: continuous spoken prose, cut into visual beats.

Each beat is ``(spoken text, visual hold weight)``. A beat's window is the
time its words take at ``PACE`` words per second plus ``weight × HOLD_SCALE``
seconds of visual hold: a prediction, a live flow, a countdown. Beat start
times and scene lengths are *derived* from these windows, so
``config.SCENE_DURATIONS`` always matches the script. Scenes hold on a beat
with ``common.beat(scene, t, i)``.

Every number spoken here is checked against the model by
``python -m utils.momentum_data``.

Spelling for the cloned voice: numbers are written out in words, symbols as
they are read aloud ("tau y x", "delta P", "d u by d y", "rho U D over mu").
"""

from __future__ import annotations

import re

PACE = 2.65      # words per second used to size each beat's window
TRANSITION = 0.55   # closing fade of every scene, seconds
HOLD_SCALE = 0.7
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
# Chapter 1 — The engineering mystery
# ---------------------------------------------------------------------------

_scene("01", "The half-size pipe", [
    ("Imagine you are designing a pipeline for a chemical plant. A pump pushes a thick process liquid through one hundred metres of pipe, ten centimetres wide.", 2.6),
    ("To save money, you halve the diameter and keep the same flow rate. Before we look, predict: how much harder must the pump push? Twice as hard? Four times?", 4.4),
    ("Sixteen times. The pressure drop jumps from sixteen kilopascals to two hundred and fifty-six, as long as the flow stays smooth, or laminar. In turbulent flow, it can be even worse.", 3.2),
    ("Why? What is the liquid actually fighting? Why does it race through the centre of the pipe and crawl near the walls? And why does one small change in diameter matter so much?", 3.0),
    ("The answer is something happening at a scale we cannot see: the transfer of momentum. Today, instead of memorising equations, we are going to watch where they come from.", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 2 — Collaboration introduction
# ---------------------------------------------------------------------------

_scene("02", "Theory meets practice", [
    ("Welcome to a special collaboration between Data Alchemist and eduX.", 2.2),
    ("If you follow eduX, you know practical chemical engineering: equipment design, engineering calculations, and process simulation in Aspen HYSYS and DWSIM.", 2.2),
    ("Behind every simulation and every piece of equipment sits a physical principle. eduX shows how engineers use the equations. Here, we explore why those equations exist.", 2.4),
    ("We begin with three pillars of chemical engineering: momentum transfer, heat transfer and mass transfer. Episode one is momentum: how it moves through a fluid, and how it explains everything from viscosity to pressure drop.", 3.0),
    ("If you haven't already, subscribe to Data Alchemist for the next episode on heat transfer.", 1.0),
])

# ---------------------------------------------------------------------------
# Chapter 3 — Understanding momentum
# ---------------------------------------------------------------------------

_scene("03", "Momentum can move sideways", [
    ("First, what is being transferred? A moving lump of fluid has momentum: its mass times its velocity, p equals m v.", 2.4),
    ("When fluid flows, it carries that momentum along with it, the way a river carries a boat. That is convective transport: momentum riding with the bulk flow.", 2.6),
    ("But momentum can also move sideways. Picture two trains on side-by-side tracks, one fast and one slow, with passengers throwing sandbags across.", 2.6),
    ("Predict: what happens to the two speeds?", 4.4),
    ("Every bag from the fast train lands with extra forward momentum and speeds up the slow train. Every bag from the slow train drags the fast one back. The speeds creep together, while their average, eight metres per second, never changes.", 3.6),
    ("Nothing pushed the trains forward or back. Momentum simply moved sideways, across the tracks. In a fluid, molecules play the passengers. That is molecular transport: momentum moving between neighbouring layers, even while the fluid flows straight ahead.", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 4 — The origin of viscosity
# ---------------------------------------------------------------------------

_scene("04", "Honey versus water", [
    ("Pour two liquids down the same slope: water and honey. Predict: which reaches the bottom first?", 4.4),
    ("The water, easily. Honey resists flowing. But resists what, exactly? Gravity pulls on both. The difference is inside the liquid.", 2.6),
    ("Slice each liquid into thin layers. To flow, the layers must slide past each other: the top fast, the bottom slow. That sliding is called shear.", 3.0),
    ("A liquid's resistance to shear is its viscosity. Honey is several thousand times more viscous than water. Its neighbouring layers drag on one another far more strongly.", 2.8),
    ("And here is the key idea of this whole film: that drag is momentum transfer. The fast layer hands momentum to the slow layer, and the slow layer holds the fast one back.", 3.0),
])

_scene("05", "Molecules carry momentum", [
    ("Let's zoom in on a gas. Molecules fly in every direction, but in this flow the upper layers drift to the right faster than the lower ones.", 2.8),
    ("Watch one molecule drop from a fast layer. It arrives carrying extra forward momentum, and a few collisions share it with its new neighbours. A molecule rising from below brings a deficit.", 3.4),
    ("Count the crossings at the middle line. Downward travellers carry more forward momentum than upward travellers. So forward momentum flows downward, from fast to slow, with no net flow of molecules at all.", 3.4),
    ("In a liquid, molecules are packed tightly. They also tug on their neighbours through attractive forces, and those tugs pass momentum along too.", 2.4),
    ("That explains a strange fact. Heat a liquid, and its molecules escape those tugs more easily: water at eighty degrees is about a third as viscous as at twenty. Heat a gas, and molecules fly faster and cross more often: air at one hundred degrees is about twenty percent more viscous.", 3.4),
    ("So viscosity describes how effectively momentum is exchanged between neighbouring regions moving at different velocities.", 2.6),
])

# ---------------------------------------------------------------------------
# Chapter 5 — Newton's law of viscosity
# ---------------------------------------------------------------------------

_scene("06", "The sliding plate", [
    ("Now an experiment you could do on a table. Trap a thin film of liquid between two plates. The bottom plate stays still. Then pull the top plate to the right.", 2.4),
    ("Predict: does the whole film start moving at once?", 4.4),
    ("No. Watch in slow motion. Only the layer touching the plate moves first. Momentum then diffuses downward, layer by layer, like warmth soaking into a cold block.", 4.4),
    ("Soon the flow settles into a straight-line profile: fast at the top, still at the bottom. The steepness of that line is the velocity gradient, d u by d y.", 3.0),
    ("To keep the plate moving, you must keep pulling. Divide that force by the plate's area, and you get the shear stress: tau equals F over A.", 2.6),
])

_scene("07", "Newton's law of viscosity", [
    ("Measure it, and a simple rule appears. Double the plate's speed, and the force doubles. Halve the gap, and the force doubles again.", 3.4),
    ("Shear stress is proportional to the velocity gradient, and the constant is the viscosity, mu. This is Newton's law of viscosity.", 2.8),
    ("Let's try numbers. Our process liquid has a viscosity of zero point one pascal seconds, a hundred times water. The gap is two millimetres, and the plate moves at zero point four metres per second.", 2.6),
    ("That speed across that gap gives a gradient of two hundred per second. Times the viscosity: twenty pascals. On a plate of half a square metre, that is a steady pull of ten newtons.", 3.4),
    ("Transport phenomena reads the same law as a flow. Tau y x is the flux of x momentum moving in the y direction. The minus sign says momentum flows downhill: from fast layers to slow ones.", 3.2),
    ("Many mechanics books drop that minus sign. They describe the same physics with a different sign convention.", 2.2),
])

_scene("08", "Momentum diffusivity", [
    ("Divide viscosity by density, and you get the kinematic viscosity, nu. Its units are square metres per second: the units of a diffusivity. Nu tells you how fast momentum spreads.", 2.6),
    ("So here is a race. Two gaps, each one centimetre deep: one filled with water, one with honey. Start both top plates together. Predict: in which liquid does the bottom layer feel the pull first?", 4.6),
    ("Honey, by far. The time to spread across a gap is roughly the gap squared over nu. For water, about one hundred seconds. For honey, about two hundredths of a second: five thousand times faster.", 3.4),
    ("That strong coupling is exactly why honey resists flow. Its layers are so tightly linked that sliding them past each other takes a big force.", 2.6),
    ("Fluids that follow Newton's straight-line law, like water, air and most oils, are called Newtonian. Ketchup, paint and blood get thinner when sheared faster; cornstarch in water gets thicker. Those are non-Newtonian fluids, a story for another day.", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 6 — Flow inside a pipe
# ---------------------------------------------------------------------------

_scene("09", "The wall holds on", [
    ("Now the pipe. Right at a solid wall, the fluid does not slide: its average velocity there is zero. This is the no-slip condition.", 2.8),
    ("The molecules are not frozen. They still jiggle furiously. But their average motion along the wall is zero.", 3.0),
    ("Pressure pushes the liquid forward. Viscosity carries that forward momentum sideways, out to the wall, where the wall takes it away. Watch the balance on one cylinder of liquid around the centre line.", 2.8),
    ("The push on its two ends grows with its end area, with r squared. The drag on its curved side grows with its side area, with r. Balance them, and the shear stress grows in a straight line: zero at the centre, largest at the wall.", 3.6),
    ("Before we draw the velocity profile, predict its shape.", 4.4),
])

_scene("10", "The parabola", [
    ("If the shear stress grows in a straight line, so does the slope of the velocity profile. A curve whose slope grows steadily is a parabola.", 2.8),
    ("Here it is in three dimensions. Inject a flat disc of dye across the pipe and let the flow carry it. The centre races ahead; the edge stays at the wall. The disc stretches into a paraboloid, a bullet shape.", 5.0),
    ("Look across the pipe. At the wall, the fluid speed is zero. Move toward the centre and the speed rises to its peak. That is the parabolic velocity profile.", 2.8),
    ("How does the average speed compare with the peak? The bullet holds exactly half the volume of the cylinder around it, so the average speed is half the maximum.", 3.2),
    ("In our process pipe the average is zero point five metres per second, so the centre runs at one metre per second.", 2.6),
    ("The parabola is a balance: pressure pushing the fluid forward, and viscosity carrying momentum to the wall.", 2.6),
])

# ---------------------------------------------------------------------------
# Chapter 7 — Flow regimes and the Reynolds number
# ---------------------------------------------------------------------------

_scene("11", "Reynolds' dye", [
    ("But not every flow is this calm. In eighteen eighty-three, Osborne Reynolds sent a thin stream of dye into water flowing through a glass tube.", 2.4),
    ("At low speed, the dye stays a perfect thread. The layers slide smoothly past each other: laminar flow.", 3.4),
    ("Faster, and the thread begins to wave. This is the transition.", 3.4),
    ("Faster still, and the thread bursts into swirling eddies that fill the tube. This is turbulent flow.", 4.2),
    ("Reynolds found that speed alone does not decide it. Diameter, density and viscosity all matter, combined into a single number.", 2.4),
])

_scene("12", "The Reynolds number", [
    ("Think of a race between two clocks. One clock is how long the flow takes to travel one diameter: D over U. The other is how long viscosity needs to spread momentum across the pipe: D squared over nu.", 3.2),
    ("Divide the spreading time by the travel time and you get the Reynolds number. A larger value means that diffusion has less time to smooth out disturbances as the fluid travels.", 2.8),
    ("In our process pipe, momentum spreads across in about one hundred seconds, while the liquid travels a diameter in a fifth of a second. The Reynolds number is five hundred. That's in the laminar range.", 3.2),
    ("Now water at one metre per second in the same pipe. Viscosity would need ten thousand seconds, nearly three hours. The water crosses a diameter in a tenth of a second. The Reynolds number is one hundred thousand. That's in the turbulent range.", 3.2),
    ("In a pipe, flow below about two thousand three hundred is usually laminar, and above about four thousand generally turbulent, with a transition between. These limits are approximate; disturbances matter.", 2.8),
])

_scene("13", "Eddies carry momentum", [
    ("In turbulent flow, eddies act like giant molecules. Whole lumps of fluid swirl across the pipe, carrying momentum far faster than molecules can.", 3.0),
    ("Predict: with all that mixing, will the average velocity profile be pointier than the parabola, or flatter?", 4.4),
    ("Flatter. Eddies even out the speeds in the core, so the average runs at about eighty-two percent of the peak, instead of fifty.", 3.2),
    ("But at the wall the speed must still fall to zero, now across a much thinner layer. A steeper gradient means a larger wall stress, and generally a larger pressure drop.", 3.2),
])

# ---------------------------------------------------------------------------
# Chapter 8 — The physics of pressure drop
# ---------------------------------------------------------------------------

_scene("14", "Where does the pressure go?", [
    ("Here is a puzzle. In a straight pipe of constant width, the liquid leaves just as fast as it enters. Yet the pressure keeps falling along the pipe. Where does it go?", 3.2),
    ("Picture the whole plug of liquid inside the pipe. The pressure difference pushes on the circular end face. At the same time, friction pulls back along the entire curved wall, all the way around.", 2.8),
    ("In steady flow the two forces balance. A longer pipe has more wall to drag on. At the same wall stress, a narrower pipe needs a larger pressure drop.", 2.8),
    ("For our pipe, a pressure drop of sixteen kilopascals over one hundred metres means a wall stress of just four pascals, acting on a very large wall.", 2.6),
    ("And the energy? It is not destroyed. Viscous friction turns it into internal energy. The heating is strongest near the wall, where the layers shear fastest.", 3.6),
    ("Here it warms the liquid by only about eight thousandths of a degree. The pressure falls because the wall takes momentum. The lost mechanical energy becomes internal energy.", 2.8),
])

# ---------------------------------------------------------------------------
# Chapter 9 — The engineering mystery solved
# ---------------------------------------------------------------------------

_scene("15", "The mystery solved", [
    ("Now we can solve the mystery. Halve the diameter, keep the flow rate, and watch one effect at a time.", 2.4),
    ("First, the same flow must squeeze through a quarter of the area. The liquid moves four times faster.", 3.2),
    ("Second, that faster speed now falls to zero across half the distance. The velocity gradient at the wall doubles again: the wall stress is eight times larger.", 3.2),
    ("Third, the pressure pushes on an end face four times smaller, while the wall it must balance only halves. So each pascal of wall stress needs twice the pressure.", 3.4),
    ("Four times two times two: sixteen. Two to the fourth power. This is the Hagen-Poiseuille equation: delta P equals one hundred and twenty-eight mu L Q over pi D to the fourth.", 3.2),
    ("Your turn. The speed went up four times and the diameter halved. Is the flow still laminar? Work out the new Reynolds number.", 6.0),
    ("Four times the speed, half the diameter: the Reynolds number doubles, from five hundred to one thousand. Still laminar, so sixteen is exact. The pressure drop climbs from sixteen to two hundred and fifty-six kilopascals.", 3.2),
])

_scene("16", "Turbulent pipes", [
    ("What if the flow is turbulent? Engineers use the Darcy-Weisbach equation: the pressure drop is a friction factor f, times L over D, times rho U squared over two.", 2.8),
    ("At a fixed flow rate, halving D makes U four times larger and U squared sixteen times. With L over D doubling too, the pressure drop grows like one over D to the fifth. If f stayed constant, halving the diameter would cost thirty-two times.", 3.4),
    ("But f is not constant. It depends on the Reynolds number and the wall's roughness. Engineers read it from the Moody chart, or from correlations like Colebrook's, the same kind your process simulator uses.", 3.4),
    ("Let's run water at one metre per second in the wider pipe, then halve the diameter at the same flow rate. The pressure drop rises about twenty-eight times for smooth pipes, or about thirty-three times for commercial steel. The steel roughness matters more in the narrower pipe.", 3.6),
    ("At a fixed flow rate, the hydraulic power, Q times delta P, grows by the same factor. In our laminar line, about sixty-three watts becomes about one kilowatt, before pump efficiency and the rest of the system are counted.", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 10 — The unity of transport phenomena
# ---------------------------------------------------------------------------

_scene("17", "One pattern, three transports", [
    ("Step back. Momentum moves from faster layers to slower ones. Newton's law tells us that a sharper change in speed moves more momentum.", 2.6),
    ("Heat moves from hot to cold. That is Fourier's law. A dissolved substance, like salt in water, spreads from high to low concentration. That is Fick's law. In each case, a steeper change gives a stronger transfer.", 3.0),
    ("Watch all three spread from a wall. The profiles have the same shape. One pattern connects them: momentum, heat and dissolved salt all spread down their gradients.", 3.8),
    ("Each has its own diffusivity, in square metres per second. In water, momentum spreads about seven times faster than heat, and hundreds of times faster than dissolved salt.", 3.2),
])

_scene("18", "From molecules to pipelines", [
    ("We started with a simple question: why does halving a pipe's diameter make the pressure drop sixteen times larger in our laminar example?", 2.2),
    ("Molecules jumping and tugging carry momentum from fast layers to slow ones. That exchange is viscosity, and Newton's law measures it.", 2.6),
    ("No slip and a force balance shape the parabola. The Reynolds number helps us tell when to expect smooth layers or eddies.", 2.6),
    ("The wall stress sets the pressure drop, and halving the diameter multiplies it sixteen times. What looked like separate equations is one physical story.", 3.2),
    ("Now that you understand the theory, visit eduX to see these principles at work: pipe sizing and pressure-drop calculations in Aspen HYSYS.", 2.6),
    ("And our story does not end here. The molecular motions that carry momentum also carry thermal energy. Change what is being transported, and a new branch of engineering begins. Next episode: the hidden physics of heat transfer.", 3.4),
])

_scene("19", "Stay curious", [
    ("Thank you for watching. Subscribe to Data Alchemist and eduX so you don't miss heat transfer. Stay curious.", 2.4),
])
