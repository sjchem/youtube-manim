# YouTube package — Heat Transfer (Transport Phenomena Part 02)

A collaboration between **Data Alchemist** and **eduX**.

## Title options

1. The Physics Behind Heat Transfer and Heat Exchangers (preferred)
2. How 1 mm Can Steal 71% of a Heat Exchanger | Heat Transfer, Visualized
3. Heat Transfer — How Heat Really Moves | Transport Phenomena Part 02

## Description

A heat exchanger runs for months while a deposit just one millimetre thick
builds up on its tubes. How much performance can that thin layer take away? In
this example, 71 %: the overall heat transfer coefficient falls from 484 to 142
W/(m²·K).

This visual lesson answers that engineering mystery from the molecules up.
Predict, watch the motion, then name the idea:

- heat vs temperature: a cup of tea and a warm bath;
- molecules and vibrating lattices passing energy from hot to cold;
- conduction, convection and radiation at a campfire;
- steel vs wooden spoons, Fourier's law and thermal conductivity;
- thermal diffusivity, the first bridge to momentum transfer;
- why blowing on coffee works: the still film at a surface;
- Newton's law of cooling, and why h is not a material property;
- velocity and thermal boundary layers, computed;
- the Prandtl number as a race between momentum and heat;
- the Nusselt number and the effective film;
- thermal resistances in series: why the biggest one controls;
- the mystery solved, a fix-it challenge for you, and kettle limescale;
- inside a shell-and-tube exchanger: Q̇ = UAFΔT_lm, the log-mean temperature
  difference, fouling allowances;
- baffles and the engineer's balance between heat transfer and pressure drop;
- one pattern for momentum, heat and mass: Newton, Fourier and Fick.

**Data Alchemist** visualises the physics. **eduX** demonstrates how engineers
apply it to heat exchanger design and simulation.

Missed Episode 1? **Momentum Transfer — The Hidden Physics of Fluid Flow**.

Subscribe to Data Alchemist for **Episode 3 · Mass Transfer**. [Data Alchemist on YouTube](https://www.youtube.com/@DataAlchemistAI)

Follow eduX for more practical chemical engineering. [eduX on YouTube](https://www.youtube.com/@eduXinsight)

Chapters:

00:00 The engineering mystery
01:09 Theory meets practice
01:48 Understanding heat
04:50 Fourier's law
07:46 Conduction and convection
10:00 Boundary layers, Prandtl and Nusselt numbers
13:04 Thermal resistance
15:15 The mystery solved
17:18 Heat exchanger engineering
19:32 The grand connection

Assumptions: one-dimensional conduction with constant properties; a thin plane
wall with h = 1000 W/(m²·K) on both sides; a 1 mm deposit with k = 0.2
W/(m·K) (illustrative; real deposits range widely); a laminar flat plate for
the boundary layers; turbulent tube flow for the speed trade; pure counterflow
in the exchanger example. The 71 % belongs to this example, not to fouling in
general. The gas model, the lattice, the magnified coffee film and the kettle
are illustrative and labelled on screen. All numbers are computed and checked
in the project code.

References: Bergman, Lavine, Incropera & DeWitt, *Fundamentals of Heat and Mass
Transfer*; Bird, Stewart & Lightfoot, *Transport Phenomena*; Schlichting &
Gersten, *Boundary-Layer Theory*; McCabe, Smith & Harriott, *Unit Operations of
Chemical Engineering*.

## Tags

heat transfer, transport phenomena, chemical engineering, heat exchanger,
shell and tube heat exchanger, fouling, thermal resistance, overall heat
transfer coefficient, Fourier's law, thermal conductivity, thermal diffusivity,
convection, Newton's law of cooling, heat transfer coefficient, boundary layer,
thermal boundary layer, Prandtl number, Nusselt number, LMTD, log mean
temperature difference, baffles, pressure drop, Fick's law, Aspen HYSYS, DWSIM,
Data Alchemist, eduX, manim, visualized

## Thumbnail

* Left: a glowing steel tube in cross-section, wrapped in a thin amber ring
  labelled **1 mm**.
* Right: two bars for U: a tall steel-grey **484** and a short amber **142**,
  with a red **−71 %**.
* Big text (two lines, high contrast, gold with a dark outline):
  **1 MM** / **−71 % HEAT?**
* Small corner: the temperature staircase with its cliff in the deposit.
* Footer chip: "Data Alchemist × eduX".
* Oceanic background `#041A2F`.

## Pinned comment

Challenge from 16:21: the exchanger is fouled (U ≈ 142). Which fix helps most?
A: replace the steel with copper. B: double the cold-side h. C: clean the
deposit.

Answer (16:37–16:56): copper gives 143, doubling h gives 152, cleaning gives
484. The deposit's 5 units of resistance dwarf everything else, so attack the
biggest resistance first.

Next challenge: with everything else as in the film, how thick must the
deposit be to halve the clean U (484 → 242)? (Answer: the deposit must add
another 2.07 units, the clean wall's whole resistance. At k = 0.2 that is just
0.41 mm.)

Want to see how heat exchangers are designed in practice? Follow eduX for heat
exchanger design and simulation tutorials.
