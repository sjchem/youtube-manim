# Narration — Heat Transfer

Transport Phenomena · Part 02 — Data Alchemist × eduX. Continuous prose for recording one clip per scene.
Generated from `narration.py` and `narration_delivery.py`; run `python -m utils.narration_export` after edits.
For expressive cloned-voice generation, use [the tagged script](narration_script_tagged.md) or `assets/narration/elevenlabs/scene_XX.txt` (ElevenLabs v3/v4).
The plain-text files directly inside `assets/narration/` contain clean prose. Timing targets are in `narration_cues.md`.

## Scene 01 — The one-millimetre problem — 00:00–01:10

Imagine a heat exchanger in a chemical plant: hundreds of steel tubes, hot oil flowing around them, cold water flowing inside, moving energy across all day long. Everything runs normally. But slowly, a thin layer of unwanted material builds up on the tubes. Just one millimetre thick. Before we look, predict: how much of the exchanger's performance can that one millimetre take away? Ten percent? Thirty? In this example, seventy-one percent. The overall heat transfer coefficient falls from four hundred and eighty-four to one hundred and forty-two watts per square metre per kelvin. How can something so thin do so much? Why does heat move easily through some materials and struggle through others? And why does a faster flow usually carry heat away better? The answer starts where our last episode did: with molecules. Only this time, they are not carrying momentum. They are carrying energy.

## Scene 02 — Theory meets practice — 01:10–01:48

Welcome back to our collaboration between Data Alchemist and eduX. eduX shows how engineers use the equations: equipment design, calculations, and simulation in Aspen HYSYS and DWSIM. Here, we explore why those equations work. In episode one, we followed momentum. Fast layers of fluid handed momentum to slow ones, and that explained viscosity, velocity profiles and pressure drop. Today, the second pillar: heat transfer. We will go from molecular motion, to the laws of conduction and convection, all the way to industrial heat exchangers.

## Scene 03 — Hot is not the same as full — 01:48–02:59

First, what is actually being transferred? Here is a cup of tea at eighty degrees, and a warm bath at forty. Predict: which one holds more thermal energy? The bath, by far. Measured above room temperature, it stores about two hundred times more energy than the cup, because it holds six hundred times more water. Now dip the cup into the bath. Which way does heat flow? From the tea to the bath: from the higher temperature to the lower, even though the bath holds far more energy. So we need three different words. Temperature describes the thermal state: roughly, how vigorously the molecules jiggle. Internal energy is the energy stored inside the matter. And heat is energy on the move, crossing a boundary because of a temperature difference. A hot object does not contain heat. It contains internal energy. Heat is the name for that energy only while it flows.

## Scene 04 — Molecules pass energy along — 02:59–04:06

So how does energy move? Zoom into a gas trapped between a hot wall and a cold wall. Molecules leaving the hot wall move fast. Molecules leaving the cold wall move slowly. Collisions share energy between neighbours. Count the crossings at the middle line. Almost as many molecules cross each way, but those heading toward the cold side carry more energy. So energy flows from hot to cold, with no net flow of molecules. Sound familiar? In episode one, the same molecular traffic carried momentum from fast layers to slow ones. Now the cargo is energy. In a solid, atoms cannot wander. They vibrate about fixed places, and each vibrating atom nudges its neighbours. In metals, free electrons carry energy too, which is why metals conduct so well. In every case, energy moves from hot to cold without any bulk motion of the material. That is conduction.

## Scene 05 — Three ways heat travels — 04:06–04:50

Sit by a campfire, and you meet all three ways heat travels. Hold a metal rod in the fire, and the far end warms up: conduction, energy passed from particle to particle. Above the fire, hot air rises and carries its energy with it: convection, conduction plus the bulk motion of a fluid. And your face feels warm across the open air: radiation, energy carried by electromagnetic waves, which can even cross empty space. Radiation deserves its own episode. Today we follow conduction and convection, because inside most heat exchangers, they do the work.

## Scene 06 — The metal spoon — 04:50–05:40

Leave a metal spoon and a wooden spoon in a cup of hot tea. Predict: after ten minutes, which handle burns your fingers? The metal one. Watch, in fast motion. Along the steel, the warmth creeps up toward the handle. Along the wood, it barely leaves the tea. Look at the temperature along each spoon. It falls from hot to cold, and the steepness of that fall is the temperature gradient, d T by d y. Heat always flows down that slope, from hot toward cold. The question is how much flows for a given slope. That depends on the material.

## Scene 07 — Fourier's law — 05:40–06:47

Take a thin wall, one millimetre thick, with two degrees of temperature difference across it. Fourier found that the heat flux, the heat flowing through each square metre every second, is proportional to the temperature gradient. The constant is the thermal conductivity, k. This is Fourier's law: q double prime y equals minus k d T by d y. The minus sign says heat flows downhill, toward lower temperature. Now the numbers. Steel has k equal to fifteen watts per metre per kelvin. Across our wall, that is thirty kilowatts through every square metre. Wood has k of zero point one five. The same wall and the same two degrees pass just three hundred watts: a hundred times less. Conductivities span a huge range: from copper, at about four hundred, down to still air, about fifteen thousand times lower. Still air is an excellent insulator. Remember that.

## Scene 08 — Thermal diffusivity — 06:47–07:47

But conductivity is not the whole story of the spoon. Before heat can travel on, it must first warm each bit of material it passes through. Divide the conductivity by the heat needed to warm a cubic metre by one degree, rho c p, and you get the thermal diffusivity, alpha. It tells us how quickly a temperature change spreads. Steel's diffusivity is about forty times wood's. That is why the warmth raced up the metal spoon. Look at the units: square metres per second. We have met these units before. In episode one, the kinematic viscosity, nu equals mu over rho, told us how fast momentum spreads. Same units, same idea. Nu spreads a change in velocity. Alpha spreads a change in temperature. This is the first bridge between the two episodes.

## Scene 09 — Blowing on coffee — 07:47–08:54

Now heat meets a moving fluid. Why does blowing on a hot cup of coffee cool it faster? Zoom in to the surface. Predict: right at the surface, is the air moving? No. Just as in episode one, the fluid touching a surface does not slip. Right at the surface, the air is still, so heat must cross that first layer by conduction. Further out, the moving air sweeps the warmed air away and brings in cool air. That keeps the warm layer near the surface thin, and the temperature gradient steep. Blow harder, and the warm film gets thinner, so the gradient gets steeper and more heat flows. Here, the film shrinks from about two point six millimetres to about zero point six five. So fluid motion does not replace conduction at the wall. It keeps the conditions that let conduction work harder.

## Scene 10 — Newton's law of cooling — 08:54–10:01

Engineers wrap all of this into one coefficient. The heat flux equals h times the temperature difference between the surface and the fluid far away. This is Newton's law of cooling. h is the convective heat transfer coefficient. For our coffee, still air gives h of about ten watts per square metre per kelvin. With sixty degrees of difference, that is six hundred watts per square metre. Blow on it, and h rises to about forty. The same sixty degrees now drive two thousand four hundred watts per square metre: four times faster cooling. Careful: h is not a property of air, the way conductivity is. It depends on the fluid, on how fast it moves, and on the shape of the surface. That is why h covers such a range: a few units for still air, thousands for moving water, and more again for boiling and condensing.

## Scene 11 — Two boundary layers — 10:01–10:53

Let's watch it properly. Cool air flows along a hot plate. From episode one you know the first layer: the velocity boundary layer. The air is stopped at the plate, and the slowed region grows thicker downstream. Now a second layer appears: the thermal boundary layer, where the air has been warmed by the plate. Predict: will it be thicker or thinner than the velocity layer? For air, almost the same. Momentum and heat both diffuse out from the plate, and in air their diffusivities are close. The thermal layer is where the temperature changes. The thinner it is, the steeper the gradient at the wall, and the more heat flows.

## Scene 12 — The Prandtl number — 10:53–12:03

To compare the two layers, race them. A sliding wall spreads momentum and a hot wall spreads heat, in the same water, for the same time. Predict: which reaches further? Momentum, more than two and a half times deeper. In water, nu is about seven times alpha. That ratio is the Prandtl number: P r equals nu over alpha, or mu c p over k. It compares how fast momentum spreads with how fast heat spreads. Watch the plate again with different fluids. A liquid metal, with a Prandtl number near one hundredth, grows a thermal layer far thicker than its velocity layer. In air, at about zero point seven, the two are similar. In water, at about seven, the thermal layer is about half as thick. In a viscous oil, at about sixteen hundred, it is a thin skin, less than a tenth of the velocity layer.

## Scene 13 — The Nusselt number — 12:03–13:04

How much does the flow help? Compare the real heat flow with what conduction alone would carry, if the fluid stood still across the same distance. That ratio is the Nusselt number: N u equals h L over k. For water in a tube two point four centimetres wide, with h of one thousand, the Nusselt number is forty. Picture it this way: the heat crosses an effective still film only k over h thick. Here that is just zero point six millimetres, one fortieth of the tube. Speed the flow up, and mixing thins that film. In turbulent tube flow, doubling the velocity raises h about one point seven times. So three numbers tell the story. Reynolds compares inertia with momentum diffusion. Prandtl compares momentum diffusion with heat diffusion. Nusselt compares convection with conduction.

## Scene 14 — Thermal resistance — 13:04–14:06

Now the heart of the episode. Think of an electric circuit. A voltage difference drives a current through a resistance: I equals delta V over R. Heat works the same way. A temperature difference drives a heat flow through a thermal resistance: Q dot equals delta T over R. A wall resists with its thickness over its conductivity. A fluid film resists with one over h. Thicker, or less conductive, means more resistance. Line the resistances up, one after another, and the heat must pass through every one. In series, resistances simply add. Predict: if one resistance is far bigger than the rest, which one controls the heat flow? The biggest one. Like the narrowest section of a hose, it sets the flow, no matter how wide the rest is.

## Scene 15 — Adding up the wall — 14:06–15:15

Let's build the exchanger wall, one square metre of it: hot fluid on one side, cold fluid on the other, and a steel wall between. The hot-side film, with h of one thousand, resists one unit, measured in square metre kelvin per kilowatt. The cold-side film is the same: one unit. The steel wall, one millimetre of conductivity fifteen, resists just seven hundredths of a unit. Thin metal is almost no obstacle. Add them: about two point zero seven units. One over that total is the overall heat transfer coefficient, U: about four hundred and eighty-four watts per square metre per kelvin. One over U equals the sum of the resistances. Watch the temperature fall through the wall: almost all of the drop happens in the two fluid films. For a real tube, the inner and outer areas differ, so engineers add small geometry corrections. The idea stays the same.

## Scene 16 — The mystery solved — 15:15–16:16

Now add the deposit: one more millimetre, on the hot side of the wall. Its conductivity is only zero point two, seventy-five times lower than steel's. Same thickness, seventy-five times the resistance: five whole units. Predict where the total lands when we add it to the stack. The total jumps from about two units to about seven. U falls from four hundred and eighty-four to one hundred and forty-two. Seventy-one percent of the heat flow is gone. Look at the temperature now. The deposit alone takes seventy-one percent of the whole temperature drop. One millimetre outweighs the metal and both fluid films combined. Heat transfer is not limited by the thickest layer. It is controlled by the greatest thermal resistance.

## Scene 17 — Fix the exchanger — 16:16–17:19

Your turn. The exchanger is fouled, and you have three options. A: replace the steel with copper, which conducts more than twenty-five times better. B: double the cold-side heat transfer coefficient. C: clean off the deposit. Which helps most? Copper: U barely moves, from one hundred and forty-two to one hundred and forty-three. The wall was never the problem. Doubling the cold-side h gives about one hundred and fifty-two. Better, but small, because the deposit still dominates. Cleaning takes it back to four hundred and eighty-four. Attack the biggest resistance first. The same thing happens in your kettle. Hard water leaves limescale on the heating element. The scale insulates it, so the element must run hotter to push the same heat into the water.

## Scene 18 — Inside a heat exchanger — 17:19–18:39

Back to the plant. In a shell-and-tube exchanger, one fluid flows through the tubes, and the other flows around them, inside the shell. The design equation is Q dot equals U A F delta T l m. U we now understand. A is the heat transfer area: hundreds of tubes give a lot of it. Delta T l m is the right average temperature gap. In counterflow, the hot fluid cools from one hundred to forty-five degrees, while the cold fluid warms from twenty to forty. The gap shrinks from sixty to twenty-five, and its logarithmic mean is about forty. F corrects for flow arrangements that are not pure counterflow. Here F is one. Fifty square metres of clean area then carry nearly a megawatt. Fouled, the same duty at the same temperatures needs about three point four times the area. That is why designers add a fouling allowance, and why plants clean their exchangers. So engineers have four levers: more area, more mixing for a higher h, less fouling, and a larger temperature difference.

## Scene 19 — The engineer's balance — 18:39–19:32

Inside the shell, engineers install baffles. They hold the tubes in place, and force the shell-side fluid to zigzag across the bundle. Crossing the tubes again and again, the fluid mixes better, and h rises. But there is a price. Predict: what else rises? The pressure drop, from episode one. In turbulent tube flow, doubling the velocity raises h about one point seven times, but the pressure drop about three point four times, and the pumping power about six point seven times. More motion means better heat transfer, and more friction. Chemical engineering is about finding the right balance. To see that balance in practice, visit eduX for heat exchanger design and simulation.

## Scene 20 — One pattern, three transports — 19:32–20:31

We began with a mystery: how can one millimetre of deposit cripple a heat exchanger? Molecules pass energy from hot to cold, and Fourier's law measures it. At a wall, a moving fluid keeps a thin film, and conduction across that film sets h. Resistances in series add, and the largest one controls the flow. A one-millimetre deposit with poor conductivity became the largest of them all. Step back. Momentum flows down a velocity gradient: Newton's law. Heat flows down a temperature gradient: Fourier's law. And a dissolved substance flows down a concentration gradient: Fick's law. Momentum, energy, and next, matter itself. In our final episode: mass transfer, the physics behind diffusion, absorption and distillation. Until then: understand the theory, and master the practice.

## Scene 21 — Stay curious — 20:31–20:40

Thank you for watching. Subscribe to Data Alchemist and eduX so you don't miss mass transfer. Stay curious.
