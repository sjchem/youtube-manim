# YouTube package — Momentum Transfer (Transport Phenomena Part 01)

A collaboration between **Data Alchemist** and **eduX**.

## Title options

1. Momentum Transfer — The Hidden Physics of Fluid Flow | Transport Phenomena Part 01
2. Halve the Pipe, 16× the Pressure Drop: Why? | Momentum Transfer, Visualized
3. Why Pumps Work So Hard: Viscosity, Reynolds Number and Pressure Drop, Visualized

## Description

A pump pushes a thick liquid through 100 metres of pipe. To save money, you
halve the diameter and keep the same flow rate. How much harder must the pump
push? In this example, the pressure drop rises sixteenfold because the flow
stays laminar in both pipes.

This visual lesson answers that engineering mystery from the molecules up.
Predict, watch the motion, then name the idea:

- momentum, carried by a river or traded between two trains;
- viscosity as momentum handed from fast layers to slow ones, from honey on a
  slope to molecules crossing a gas;
- Newton's law of viscosity, with a sliding plate and a 10 N worked example;
- momentum diffusivity: why momentum crosses honey 5000 times faster than water;
- no slip, the force balance and the parabola, as a 3D dye bullet;
- Reynolds' 1883 dye experiment and the Reynolds number as a race between two
  clocks;
- eddies, the flatter turbulent profile, and where the pressure goes;
- the mystery solved, 4 × 2 × 2 = 16 (Hagen–Poiseuille), and a challenge for
  you;
- turbulent pipes: Darcy–Weisbach and a Moody chart computed from Colebrook
  (≈ 28× smooth, ≈ 33× steel);
- one pattern for momentum, heat and mass: Newton, Fourier and Fick.

**Data Alchemist** visualises the physics. **eduX** demonstrates how engineers
apply it to equipment design and process simulation.

- [Pipe sizing and pressure-drop calculations in Aspen HYSYS](https://www.youtube.com/watch?v=2nBuwyHhsSE)
- [Pump selection for water supply using DWSIM](https://www.youtube.com/watch?v=WIl1UCcld-U)
- [Introduction to Aspen HYSYS tutorial collection](https://www.eduxinsight.com/introduction-to-aspen-hysys/)

Subscribe to Data Alchemist for **Episode 2 · Heat Transfer**. [Data Alchemist on YouTube](https://www.youtube.com/@DataAlchemistAI)

Follow eduX for more practical chemical engineering. [eduX on YouTube](https://www.youtube.com/@eduXinsight)

Chapters:

00:00 The engineering mystery
01:08 Theory meets practice
01:56 Understanding momentum
03:09 The origin of viscosity
05:28 Newton's law of viscosity
08:57 Flow inside a pipe
11:14 Flow regimes and the Reynolds number
14:05 The physics of pressure drop
15:24 The engineering mystery solved
18:20 The unity of transport phenomena

Assumptions: steady, fully developed, incompressible Newtonian flow in a
straight round pipe; laminar for Hagen–Poiseuille. The process liquid
(0.1 Pa·s), the gas model, Reynolds' dye and the eddies are illustrative and
labelled on screen. The Re limits of 2300 and 4000 are approximate. All numbers
are computed and checked in the project code.

References: Bird, Stewart & Lightfoot, *Transport Phenomena*; McCabe, Smith &
Harriott, *Unit Operations of Chemical Engineering*; White, *Fluid
Mechanics*; Reynolds (1883).

## Tags

momentum transfer, transport phenomena, chemical engineering, viscosity,
Newton's law of viscosity, Reynolds number, laminar flow, turbulent flow,
pressure drop, Hagen-Poiseuille, Darcy-Weisbach, Moody chart, Colebrook
equation, fluid mechanics, pipe flow, velocity profile, no-slip condition,
momentum diffusivity, kinematic viscosity, Fourier's law, Fick's law, Aspen
HYSYS, DWSIM, pipe sizing, Data Alchemist, eduX, manim, visualized

## Thumbnail

* Left: two pipes, one above the other. The lower one is half the size, with
  gold tracer streaks racing faster through it.
* Right: a tall blue pressure bar labelled **256 kPa** beside a stub labelled
  16 kPa.
* Big text (two lines, high contrast, gold with a dark outline):
  **HALF THE PIPE** / **16× THE PUSH?**
* Small corner: the gold parabola profile in a pipe section.
* Footer chip: "Data Alchemist × eduX".
* Oceanic background `#041A2F`.

## Pinned comment

Challenge from 16:24: after halving the diameter, the speed went up four times
and the diameter halved. Is the flow still laminar?

Answer (16:37): Re = ρUD/μ goes ×4 × ½ = ×2, from 500 to 1000, below about 2300.
Still laminar, so the ×16 is exact: 16 kPa → 256 kPa.

Next challenge: keep the same flow rate but cut the diameter to a **third**.
What is the new Reynolds number, and how much larger is the laminar pressure
drop? (Answer: U ×9 and D ×⅓ give Re ×3 = 1500, still laminar; ΔP ∝ 1/D⁴
gives ×81, about 1.3 MPa.)

See how eduX sizes a pipe and calculates pressure drop in Aspen HYSYS. [Watch the companion tutorial](https://www.youtube.com/watch?v=2nBuwyHhsSE)
