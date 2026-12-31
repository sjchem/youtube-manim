"""Narration source: continuous spoken prose, cut into visual beats.

Each beat is ``(spoken text, visual hold weight)``. A beat's window is the
time its words take at ``PACE`` words per second plus ``weight × HOLD_SCALE``
seconds of visual hold: a prediction, a live flow, a countdown. Beat start
times and scene lengths are *derived* from these windows, so
``config.SCENE_DURATIONS`` always matches the script. Scenes hold on a beat
with ``common.beat(scene, t, i)``.

Every number spoken here is checked against the model by
``python -m utils.heat_data``.

Spelling for the cloned voice: numbers are written out in words, symbols as
they are read aloud ("q double prime y", "d T by d y", "delta T l m", "mu c p over k").
"""

from __future__ import annotations

import re

PACE = 2.65      # words per second used to size each beat's window
TRANSITION = 0.55   # closing fade of every scene, seconds
HOLD_SCALE = 0.65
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

_scene("01", "The one-millimetre problem", [
    ("Imagine a heat exchanger in a chemical plant: hundreds of steel tubes, hot oil flowing around them, cold water flowing inside, moving energy across all day long.", 2.8),
    ("Everything runs normally. But slowly, a thin layer of unwanted material builds up on the tubes. Just one millimetre thick.", 3.0),
    ("Before we look, predict: how much of the exchanger's performance can that one millimetre take away? Ten percent? Thirty?", 4.4),
    ("In this example, seventy-one percent. The overall heat transfer coefficient falls from four hundred and eighty-four to one hundred and forty-two watts per square metre per kelvin.", 3.2),
    ("How can something so thin do so much? Why does heat move easily through some materials and struggle through others? And why does a faster flow usually carry heat away better?", 3.0),
    ("The answer starts where our last episode did: with molecules. Only this time, they are not carrying momentum. They are carrying energy.", 3.6),
])

# ---------------------------------------------------------------------------
# Chapter 2 — Collaboration introduction
# ---------------------------------------------------------------------------

_scene("02", "Theory meets practice", [
    ("Welcome back to our collaboration between Data Alchemist and eduX.", 2.0),
    ("eduX shows how engineers use the equations: equipment design, calculations, and simulation in Aspen HYSYS and DWSIM. Here, we explore why those equations work.", 2.4),
    ("In episode one, we followed momentum. Fast layers of fluid handed momentum to slow ones, and that explained viscosity, velocity profiles and pressure drop.", 2.6),
    ("Today, the second pillar: heat transfer. We will go from molecular motion, to the laws of conduction and convection, all the way to industrial heat exchangers.", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 3 — Understanding heat
# ---------------------------------------------------------------------------

_scene("03", "Hot is not the same as full", [
    ("First, what is actually being transferred? Here is a cup of tea at eighty degrees, and a warm bath at forty.", 2.4),
    ("Predict: which one holds more thermal energy?", 4.4),
    ("The bath, by far. Measured above room temperature, it stores about two hundred times more energy than the cup, because it holds six hundred times more water.", 3.2),
    ("Now dip the cup into the bath. Which way does heat flow? From the tea to the bath: from the higher temperature to the lower, even though the bath holds far more energy.", 3.4),
    ("So we need three different words. Temperature describes the thermal state: roughly, how vigorously the molecules jiggle. Internal energy is the energy stored inside the matter. And heat is energy on the move, crossing a boundary because of a temperature difference.", 3.6),
    ("A hot object does not contain heat. It contains internal energy. Heat is the name for that energy only while it flows.", 2.6),
])

_scene("04", "Molecules pass energy along", [
    ("So how does energy move? Zoom into a gas trapped between a hot wall and a cold wall.", 2.4),
    ("Molecules leaving the hot wall move fast. Molecules leaving the cold wall move slowly. Collisions share energy between neighbours.", 3.2),
    ("Count the crossings at the middle line. Almost as many molecules cross each way, but those heading toward the cold side carry more energy. So energy flows from hot to cold, with no net flow of molecules.", 3.4),
    ("Sound familiar? In episode one, the same molecular traffic carried momentum from fast layers to slow ones. Now the cargo is energy.", 2.8),
    ("In a solid, atoms cannot wander. They vibrate about fixed places, and each vibrating atom nudges its neighbours. In metals, free electrons carry energy too, which is why metals conduct so well.", 3.4),
    ("In every case, energy moves from hot to cold without any bulk motion of the material. That is conduction.", 2.4),
])

_scene("05", "Three ways heat travels", [
    ("Sit by a campfire, and you meet all three ways heat travels.", 1.8),
    ("Hold a metal rod in the fire, and the far end warms up: conduction, energy passed from particle to particle.", 2.6),
    ("Above the fire, hot air rises and carries its energy with it: convection, conduction plus the bulk motion of a fluid.", 2.6),
    ("And your face feels warm across the open air: radiation, energy carried by electromagnetic waves, which can even cross empty space.", 2.6),
    ("Radiation deserves its own episode. Today we follow conduction and convection, because inside most heat exchangers, they do the work.", 2.4),
])

# ---------------------------------------------------------------------------
# Chapter 4 — Fourier's law
# ---------------------------------------------------------------------------

_scene("06", "The metal spoon", [
    ("Leave a metal spoon and a wooden spoon in a cup of hot tea.", 2.0),
    ("Predict: after ten minutes, which handle burns your fingers?", 4.4),
    ("The metal one. Watch, in fast motion. Along the steel, the warmth creeps up toward the handle. Along the wood, it barely leaves the tea.", 4.6),
    ("Look at the temperature along each spoon. It falls from hot to cold, and the steepness of that fall is the temperature gradient, d T by d y.", 3.0),
    ("Heat always flows down that slope, from hot toward cold. The question is how much flows for a given slope. That depends on the material.", 2.6),
])

_scene("07", "Fourier's law", [
    ("Take a thin wall, one millimetre thick, with two degrees of temperature difference across it.", 2.2),
    ("Fourier found that the heat flux, the heat flowing through each square metre every second, is proportional to the temperature gradient. The constant is the thermal conductivity, k.", 2.8),
    ("This is Fourier's law: q double prime y equals minus k d T by d y. The minus sign says heat flows downhill, toward lower temperature.", 3.0),
    ("Now the numbers. Steel has k equal to fifteen watts per metre per kelvin. Across our wall, that is thirty kilowatts through every square metre.", 3.0),
    ("Wood has k of zero point one five. The same wall and the same two degrees pass just three hundred watts: a hundred times less.", 3.0),
    ("Conductivities span a huge range: from copper, at about four hundred, down to still air, about fifteen thousand times lower. Still air is an excellent insulator. Remember that.", 3.2),
])

_scene("08", "Thermal diffusivity", [
    ("But conductivity is not the whole story of the spoon. Before heat can travel on, it must first warm each bit of material it passes through.", 2.4),
    ("Divide the conductivity by the heat needed to warm a cubic metre by one degree, rho c p, and you get the thermal diffusivity, alpha. It tells us how quickly a temperature change spreads.", 3.0),
    ("Steel's diffusivity is about forty times wood's. That is why the warmth raced up the metal spoon.", 2.8),
    ("Look at the units: square metres per second. We have met these units before. In episode one, the kinematic viscosity, nu equals mu over rho, told us how fast momentum spreads.", 3.0),
    ("Same units, same idea. Nu spreads a change in velocity. Alpha spreads a change in temperature. This is the first bridge between the two episodes.", 3.2),
])

# ---------------------------------------------------------------------------
# Chapter 5 — Conduction and convection
# ---------------------------------------------------------------------------

_scene("09", "Blowing on coffee", [
    ("Now heat meets a moving fluid. Why does blowing on a hot cup of coffee cool it faster?", 2.4),
    ("Zoom in to the surface. Predict: right at the surface, is the air moving?", 4.4),
    ("No. Just as in episode one, the fluid touching a surface does not slip. Right at the surface, the air is still, so heat must cross that first layer by conduction.", 3.2),
    ("Further out, the moving air sweeps the warmed air away and brings in cool air. That keeps the warm layer near the surface thin, and the temperature gradient steep.", 3.2),
    ("Blow harder, and the warm film gets thinner, so the gradient gets steeper and more heat flows. Here, the film shrinks from about two point six millimetres to about zero point six five.", 3.6),
    ("So fluid motion does not replace conduction at the wall. It keeps the conditions that let conduction work harder.", 2.6),
])

_scene("10", "Newton's law of cooling", [
    ("Engineers wrap all of this into one coefficient. The heat flux equals h times the temperature difference between the surface and the fluid far away. This is Newton's law of cooling.", 2.8),
    ("h is the convective heat transfer coefficient. For our coffee, still air gives h of about ten watts per square metre per kelvin. With sixty degrees of difference, that is six hundred watts per square metre.", 3.2),
    ("Blow on it, and h rises to about forty. The same sixty degrees now drive two thousand four hundred watts per square metre: four times faster cooling.", 3.2),
    ("Careful: h is not a property of air, the way conductivity is. It depends on the fluid, on how fast it moves, and on the shape of the surface.", 3.0),
    ("That is why h covers such a range: a few units for still air, thousands for moving water, and more again for boiling and condensing.", 3.0),
])

# ---------------------------------------------------------------------------
# Chapter 6 — Boundary layers, Prandtl and Nusselt numbers
# ---------------------------------------------------------------------------

_scene("11", "Two boundary layers", [
    ("Let's watch it properly. Cool air flows along a hot plate.", 1.8),
    ("From episode one you know the first layer: the velocity boundary layer. The air is stopped at the plate, and the slowed region grows thicker downstream.", 3.0),
    ("Now a second layer appears: the thermal boundary layer, where the air has been warmed by the plate. Predict: will it be thicker or thinner than the velocity layer?", 4.4),
    ("For air, almost the same. Momentum and heat both diffuse out from the plate, and in air their diffusivities are close.", 3.2),
    ("The thermal layer is where the temperature changes. The thinner it is, the steeper the gradient at the wall, and the more heat flows.", 3.0),
])

_scene("12", "The Prandtl number", [
    ("To compare the two layers, race them. A sliding wall spreads momentum and a hot wall spreads heat, in the same water, for the same time.", 2.8),
    ("Predict: which reaches further?", 4.0),
    ("Momentum, more than two and a half times deeper. In water, nu is about seven times alpha.", 3.0),
    ("That ratio is the Prandtl number: P r equals nu over alpha, or mu c p over k. It compares how fast momentum spreads with how fast heat spreads.", 3.0),
    ("Watch the plate again with different fluids. A liquid metal, with a Prandtl number near one hundredth, grows a thermal layer far thicker than its velocity layer. In air, at about zero point seven, the two are similar.", 3.6),
    ("In water, at about seven, the thermal layer is about half as thick. In a viscous oil, at about sixteen hundred, it is a thin skin, less than a tenth of the velocity layer.", 3.6),
])

_scene("13", "The Nusselt number", [
    ("How much does the flow help? Compare the real heat flow with what conduction alone would carry, if the fluid stood still across the same distance.", 2.6),
    ("That ratio is the Nusselt number: N u equals h L over k. For water in a tube two point four centimetres wide, with h of one thousand, the Nusselt number is forty.", 3.2),
    ("Picture it this way: the heat crosses an effective still film only k over h thick. Here that is just zero point six millimetres, one fortieth of the tube.", 3.2),
    ("Speed the flow up, and mixing thins that film. In turbulent tube flow, doubling the velocity raises h about one point seven times.", 3.0),
    ("So three numbers tell the story. Reynolds compares inertia with momentum diffusion. Prandtl compares momentum diffusion with heat diffusion. Nusselt compares convection with conduction.", 3.4),
])

# ---------------------------------------------------------------------------
# Chapter 7 — Thermal resistance
# ---------------------------------------------------------------------------

_scene("14", "Thermal resistance", [
    ("Now the heart of the episode. Think of an electric circuit. A voltage difference drives a current through a resistance: I equals delta V over R.", 2.6),
    ("Heat works the same way. A temperature difference drives a heat flow through a thermal resistance: Q dot equals delta T over R.", 2.8),
    ("A wall resists with its thickness over its conductivity. A fluid film resists with one over h. Thicker, or less conductive, means more resistance.", 3.0),
    ("Line the resistances up, one after another, and the heat must pass through every one. In series, resistances simply add.", 2.8),
    ("Predict: if one resistance is far bigger than the rest, which one controls the heat flow?", 4.4),
    ("The biggest one. Like the narrowest section of a hose, it sets the flow, no matter how wide the rest is.", 2.8),
])

_scene("15", "Adding up the wall", [
    ("Let's build the exchanger wall, one square metre of it: hot fluid on one side, cold fluid on the other, and a steel wall between.", 2.4),
    ("The hot-side film, with h of one thousand, resists one unit, measured in square metre kelvin per kilowatt. The cold-side film is the same: one unit.", 3.0),
    ("The steel wall, one millimetre of conductivity fifteen, resists just seven hundredths of a unit. Thin metal is almost no obstacle.", 3.0),
    ("Add them: about two point zero seven units. One over that total is the overall heat transfer coefficient, U: about four hundred and eighty-four watts per square metre per kelvin.", 3.4),
    ("One over U equals the sum of the resistances. Watch the temperature fall through the wall: almost all of the drop happens in the two fluid films.", 3.6),
    ("For a real tube, the inner and outer areas differ, so engineers add small geometry corrections. The idea stays the same.", 2.4),
])

_scene("16", "The mystery solved", [
    ("Now add the deposit: one more millimetre, on the hot side of the wall.", 2.0),
    ("Its conductivity is only zero point two, seventy-five times lower than steel's. Same thickness, seventy-five times the resistance: five whole units.", 3.4),
    ("Predict where the total lands when we add it to the stack.", 4.0),
    ("The total jumps from about two units to about seven. U falls from four hundred and eighty-four to one hundred and forty-two. Seventy-one percent of the heat flow is gone.", 3.6),
    ("Look at the temperature now. The deposit alone takes seventy-one percent of the whole temperature drop. One millimetre outweighs the metal and both fluid films combined.", 3.4),
    ("Heat transfer is not limited by the thickest layer. It is controlled by the greatest thermal resistance.", 3.0),
])

_scene("17", "Fix the exchanger", [
    ("Your turn. The exchanger is fouled, and you have three options.", 1.8),
    ("A: replace the steel with copper, which conducts more than twenty-five times better. B: double the cold-side heat transfer coefficient. C: clean off the deposit. Which helps most?", 6.0),
    ("Copper: U barely moves, from one hundred and forty-two to one hundred and forty-three. The wall was never the problem.", 3.0),
    ("Doubling the cold-side h gives about one hundred and fifty-two. Better, but small, because the deposit still dominates.", 3.0),
    ("Cleaning takes it back to four hundred and eighty-four. Attack the biggest resistance first.", 3.0),
    ("The same thing happens in your kettle. Hard water leaves limescale on the heating element. The scale insulates it, so the element must run hotter to push the same heat into the water.", 2.6),
])

# ---------------------------------------------------------------------------
# Chapter 8 — Heat exchanger engineering
# ---------------------------------------------------------------------------

_scene("18", "Inside a heat exchanger", [
    ("Back to the plant. In a shell-and-tube exchanger, one fluid flows through the tubes, and the other flows around them, inside the shell.", 2.6),
    ("The design equation is Q dot equals U A F delta T l m. U we now understand. A is the heat transfer area: hundreds of tubes give a lot of it.", 3.0),
    ("Delta T l m is the right average temperature gap. In counterflow, the hot fluid cools from one hundred to forty-five degrees, while the cold fluid warms from twenty to forty. The gap shrinks from sixty to twenty-five, and its logarithmic mean is about forty.", 3.6),
    ("F corrects for flow arrangements that are not pure counterflow. Here F is one. Fifty square metres of clean area then carry nearly a megawatt.", 3.0),
    ("Fouled, the same duty at the same temperatures needs about three point four times the area. That is why designers add a fouling allowance, and why plants clean their exchangers.", 3.2),
    ("So engineers have four levers: more area, more mixing for a higher h, less fouling, and a larger temperature difference.", 3.0),
])

_scene("19", "The engineer's balance", [
    ("Inside the shell, engineers install baffles. They hold the tubes in place, and force the shell-side fluid to zigzag across the bundle.", 2.6),
    ("Crossing the tubes again and again, the fluid mixes better, and h rises. But there is a price. Predict: what else rises?", 4.0),
    ("The pressure drop, from episode one. In turbulent tube flow, doubling the velocity raises h about one point seven times, but the pressure drop about three point four times, and the pumping power about six point seven times.", 3.6),
    ("More motion means better heat transfer, and more friction. Chemical engineering is about finding the right balance.", 2.8),
    ("To see that balance in practice, visit eduX for heat exchanger design and simulation.", 2.4),
])

# ---------------------------------------------------------------------------
# Chapter 9 — The grand connection
# ---------------------------------------------------------------------------

_scene("20", "One pattern, three transports", [
    ("We began with a mystery: how can one millimetre of deposit cripple a heat exchanger?", 2.0),
    ("Molecules pass energy from hot to cold, and Fourier's law measures it. At a wall, a moving fluid keeps a thin film, and conduction across that film sets h.", 3.0),
    ("Resistances in series add, and the largest one controls the flow. A one-millimetre deposit with poor conductivity became the largest of them all.", 3.0),
    ("Step back. Momentum flows down a velocity gradient: Newton's law. Heat flows down a temperature gradient: Fourier's law. And a dissolved substance flows down a concentration gradient: Fick's law.", 3.4),
    ("Momentum, energy, and next, matter itself. In our final episode: mass transfer, the physics behind diffusion, absorption and distillation.", 3.0),
    ("Until then: understand the theory, and master the practice.", 2.4),
])

_scene("21", "Stay curious", [
    ("Thank you for watching. Subscribe to Data Alchemist and eduX so you don't miss mass transfer. Stay curious.", 2.4),
])
