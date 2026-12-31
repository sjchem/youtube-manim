# Momentum Transfer — teaching guide

**Central question:** a pump pushes a thick liquid through 100 m of 10 cm pipe.
Halve the diameter at the same flow rate. How much harder must it push?

The lesson is Transport Phenomena Part 01, a collaboration between Data
Alchemist and eduX. It has 19 scenes in ten chapters and runs 20:31.
It is written for first- and second-year chemical-engineering students and
their teachers. A viewer with school physics (force, pressure, speed) can follow
the main story through moving pictures: trains trading sandbags, honey
creeping down a slope, a plate dragging a liquid film, a dye disc stretching
into a bullet, a thread of dye bursting into eddies. Every formula arrives
after its picture, as the picture's name.

## The story students follow

1. **The mystery.** Halve a pipe's diameter at the same flow rate. Most people
   guess twice or four times as hard. The answer is sixteen times: 16 kPa
   becomes 256 kPa. Three questions follow: why the liquid resists, where the
   pressure goes, and why size matters so much.
2. **Momentum is mass times velocity**, and it moves in two ways. A river
   *carries* it along (convective). Two trains on parallel tracks that toss
   sandbags to each other *trade* it sideways (molecular): the fast train slows,
   the slow one speeds up, the total never changes.
3. **Viscosity is that trade.** Water races down a slope and honey creeps (about
   7000 times more viscous). Inside a sheared liquid, fast layers drag slow
   ones and slow layers hold fast ones back: drag is momentum handed from fast
   to slow.
4. **Molecules do the trading.** In a gas, molecules crossing a layer
   downward carry more forward speed than those crossing upward (a counted toy
   model). In a liquid, neighbours tug on each other. So hot water gets
   thinner (about a third as viscous at 80 °C) while hot air gets thicker
   (about 20 % at 100 °C).
5. **The sliding plate.** Pull a plate over a thin film. Momentum soaks down
   from the plate until the profile is a straight line. Its slope is the
   velocity gradient du/dy, and the force per area is the shear stress τ = F/A.
6. **Newton's law of viscosity.** Twice the speed needs twice the force; half
   the gap also needs twice the force. So τ = μ du/dy. Worked example:
   0.1 Pa·s, 0.4 m/s, 2 mm → 200 s⁻¹, 20 Pa, and 10 N on half a square metre.
   As a flux, τ_yx = −μ du/dy: momentum flows from fast to slow.
7. **Momentum diffusivity.** ν = μ/ρ has the units of a diffusivity, m²/s. In
   a 1 cm race, momentum crosses water in about 100 s but honey in about
   0.02 s, 5000 times faster. Ketchup, paint and blood get thinner when
   sheared; cornstarch in water gets thicker.
8. **The wall holds on.** At a wall the fluid's average velocity is zero (no
   slip), even though its molecules still jiggle. Pressure pushes the liquid;
   viscosity carries the momentum to the wall. On a cylinder of liquid, the push
   grows like r² and the side drag like r, so the stress grows in a straight
   line: zero at the centre, largest at the wall.
9. **The parabola.** A slope that grows steadily makes a parabola. In 3D, a disc
   of dye stretches into a bullet (paraboloid), named u(r) = ΔP/(4μL)(R² − r²).
   The bullet holds half the cylinder around it, so the average speed is half
   the peak: 0.5 m/s average, 1 m/s at the centre.
10. **Reynolds' dye.** In 1883 a dye thread stayed straight at low speed
    (laminar), waved faster (transition) and burst into eddies faster still
    (turbulent).
11. **Two clocks.** Travel a diameter (D/U) or spread momentum across it
    (D²/ν). Their ratio is the Reynolds number, Re = ρUD/μ. The process pipe:
    100 s against 0.2 s gives Re = 500, in the laminar range. Water at 1 m/s
    gives Re = 100 000, in the turbulent range. The limits of about 2300 and
    4000 are approximate.
12. **Eddies are giant molecules.** They flatten the average profile (mean 82 %
    of the peak instead of 50 %) and squeeze the speed drop into a thin layer
    at the wall. That means a steeper gradient, a larger wall stress and a
    larger pressure drop.
13. **Where the pressure goes.** The 3D view shows how the end push
    ΔP·πR² balances the wall drag τ_w·2πRL, so ΔP = 4Lτ_w/D. 16 kPa over
    100 m is a wall stress of only 4 Pa, on a very large wall. The energy is
    not lost: viscous friction heats the liquid, most near the wall, by about
    0.008 °C here.
14. **The mystery solved.** Halve D and the speed is ×4 (a quarter of the
    area). The same speed drop over half the distance doubles the gradient
    again (wall stress ×8). The end face is ¼ while the wall only halves
    (×2). 4 × 2 × 2 = 16 = 2⁴: Hagen–Poiseuille, ΔP = 128μLQ/(πD⁴). The
    challenge: Re goes 500 → 1000, still laminar, so 16 is exact.
15. **Turbulent pipes.** Darcy–Weisbach, ΔP = f (L/D)(ρU²/2), gives 1/D⁵,
    which would mean 32× if f stayed constant. But f depends on Re and
    roughness. On a Moody chart computed from Colebrook, water at 1 m/s in the
    wider pipe, compared at the same volumetric flow rate in the smaller pipe, gives
    about 28× in a smooth pipe and about 33× in commercial steel. Hydraulic
    power QΔP: 63 W becomes about 1 kW.
16. **One pattern.** Newton (momentum), Fourier (heat) and Fick (mass) all say
    flux = −coefficient × gradient. All three spread from a wall with the same
    shape. In water, momentum spreads about 7 times faster than heat and
    hundreds of times faster than dissolved salt.
17. **From molecules to pipelines.** The story in three cards; the hand-off to
    eduX for pipe sizing in Aspen HYSYS and a teaser for heat transfer.

## Presentation rules

- Every idea runs predict → watch → name. Predictions get a countdown or a
  hold: the half-size pipe (01), the slope race (04), the soaking plate (06),
  the 1 cm race (08), the profile's shape (09), pointier or flatter (13) and
  the Re challenge (15).
- At most one algebra block is on screen, with at most three lines. A
  longer calculation and its diagram get separate screens (07, 15).
- Each chapter has one real example and one hero visual:

  | Chapter | Real example | Hero visual |
  |---|---|---|
  | 1 | a plant pipeline and its pump | two pipes with streaming tracers and rising pressure bars |
  | 2 | Aspen HYSYS and DWSIM | three pillars with live icons |
  | 3 | trains and sandbags, a river | 16 rounds of sandbag tosses |
  | 4 | honey vs water, hot water vs hot air | the seeded gas with tracked crossers |
  | 5 | a lubricated plate; honey; ketchup and cornstarch | the start-up profile soaking down (exact solution) |
  | 6 | the process pipe | the 3D dye disc stretching into a bullet |
  | 7 | Reynolds' 1883 experiment; water mains | the dye thread bursting into eddies |
  | 8 | 100 m of process pipe | the rotating fluid cylinder and the computed heat disc |
  | 9 | the half-size pipe; water in steel pipes | the three factors; the computed Moody chart |
  | 10 | cooling and dissolving near a wall | three panels spreading with one shape |

- Colour stands for a quantity: gold for velocity and momentum; orange for
  momentum flux and shear stress; blue for pressure; green for balance;
  periwinkle for viscosity and molecules; teal for geometry; cyan for Re and
  laminar flow; purple for eddies; coral for heat; lime for concentration;
  rose for dye; red for the no-slip zero.
- Illustrative, schematic and slowed pictures are labelled on screen, and old
  labels leave before new ones arrive. Headings fade after about three seconds.

## Physics checks

- `utils/momentum_models.py` supplies every number. Its `verify()` checks
  textbook relations and the brief's answers. They include:
  - water and air viscosity with temperature (Vogel, Sutherland);
  - the plate's exact start-up series against its steady line;
  - Hagen–Poiseuille in both forms (32μLU/D² and 128μLQ/πD⁴);
  - ×16 for the halved pipe, with Re staying laminar;
  - ΔP = 4Lτ_w/D;
  - the 1/7-law mean of 49/60;
  - Colebrook factors of 27.8 (smooth), 32 (constant f) and 32.8 (steel);
  - Pr ≈ 7 for water.
- `utils/momentum_data.py` rebuilds 47 spoken numbers in words and finds each
  one in its scene's narration. It also checks 24 claims, such as "their total
  momentum never changes", "downward crossers carry more momentum" and
  "ten thousand seconds is nearly three hours".
- `utils/visual_contract_audit.py` checks 200 contracts between the model and
  the drawn props. Examples: tracers move at u(r); the bullet holds half its
  cylinder; laminar dye is a straight thread; chart points sit on their
  curves. A broken (triangular) profile makes it fail.

## What the brief had that the film omits or converts

The brief remains in `assets/references/Momentum_Transfer_Episode_Plan.pdf`.

**Converted:**
- Integrating the profile became the cylinder balance and "steadily growing
  slope → parabola".
- u_max = 2u_avg became the 3D bullet holding half its cylinder.
- The 2⁴ derivation became three visible factors.
- ΔP = 8fρLQ²/(π²D⁵) became one line, ∝ 1/D⁵.
- The turbulent factor became a Colebrook numerical experiment on a computed
  Moody chart.
- τ_yx = −ν d(ρu)/dy became the spoken phrase "momentum diffusivity" and the
  water-vs-honey race.
- The molecular origin of viscosity became a seeded toy gas with counted
  crossers.

**Omitted:**
- Bernoulli's equation;
- compressible flow;
- the full Navier–Stokes equations;
- boundary-layer theory;
- pump curves and efficiency;
- the Colebrook equation written out;
- the kinetic-theory formula for gas viscosity.

**Runtime** is 20:31, against the brief's 18–19 minutes. Trim holds in
`narration.py` after the rehearsal read if needed.

## Assumptions said in the film

Steady, fully developed, incompressible flow of a Newtonian liquid in a
straight round pipe. Laminar for Hagen–Poiseuille (checked: Re 500 → 1000). The
2300/4000 limits are approximate and depend on disturbances. The power is for
the pipe loss alone, before pump efficiency. The laminar entrance length
(≈ 2.5 m) is short against 100 m.

## References

- R. B. Bird, W. E. Stewart and E. N. Lightfoot, *Transport Phenomena*, 2nd
  ed., Wiley (2002): Newton's law, the pipe balance, the analogy between
  momentum, heat and mass.
- W. L. McCabe, J. C. Smith and P. Harriott, *Unit Operations of Chemical
  Engineering*: friction in pipes.
- F. M. White, *Fluid Mechanics*: the Moody chart, Colebrook–White and the
  1/7-power law.
- O. Reynolds, Phil. Trans. R. Soc. London 174 (1883) 935–982.
- CRC Handbook of Chemistry and Physics: properties of water.
