# Heat Transfer — teaching guide

**Central question:** how can a 1 mm layer of deposit dramatically reduce an
industrial heat exchanger's performance?

The lesson is Transport Phenomena Part 02, the second collaboration between
Data Alchemist and eduX. It has 21 scenes in ten chapters and runs 20:40.
It is written for first- and second-year chemical-engineering students and
their teachers. A viewer with school physics (temperature, energy, speed) can
follow the main story through moving pictures:
- a cup of tea dipped into a bath;
- molecules racing across a box;
- warmth creeping up a steel spoon but not a wooden one;
- breath thinning the film above coffee;
- two layers growing over a hot plate;
- a resistance bar that a single amber segment dwarfs;
- a temperature staircase with a cliff in it.

Every formula arrives after its picture, as the picture's name.

## The story students follow

1. **The mystery.** A shell-and-tube exchanger runs for months while a 1 mm
   deposit builds up on its tubes. Most people guess it loses 10 or 30 %. In
   this example it loses 71 %: U falls from 484 to 142 W/(m²·K). Three questions
   follow: how something so thin does so much, why some materials pass heat
   easily, and why faster flow carries heat away better.
2. **Hot is not the same as full.** A cup of tea at 80 °C holds far less
   thermal energy than a bath at 40 °C (×200, because the bath holds 600 times
   more water). Yet dip the cup in, and heat flows from tea to bath: from higher
   *temperature* to lower, not from more energy to less. Temperature, internal
   energy and heat are three different words. Heat is energy in transit.
3. **Molecules pass energy along.** In a gas between a hot and a cold wall,
   almost as many molecules cross the middle each way (186 vs 176 in a counted
   toy model), but those heading cold-ward carry more energy. That is net energy
   flow without net mass flow, the same traffic that carried momentum in
   Episode 1. In a solid, atoms vibrate about fixed places and nudge their
   neighbours; in metals, free electrons help. All of this is conduction.
4. **Three ways.** A campfire shows conduction (a rod warming), convection (hot
   air rising: conduction plus bulk motion) and radiation (warmth on the face).
   Radiation is set aside; exchangers run on the first two.
5. **The spoon.** After 10 minutes in 80 °C tea, the steel handle reaches 48 °C
   at the fingers and the wood stays at 20 °C. The temperature falls along each
   handle; its steepness is the gradient dT/dy, and heat flows down it.
6. **Fourier's law.** Double the temperature drop and the heat flux doubles:
   q''_y = −k dT/dy, the minus sign meaning "downhill". A 1 mm wall with 2 K
   across it passes 30 000 W/m² in steel (k = 15) and 300 W/m² in wood (0.15).
   Conductivities run from copper (about 400) to still air (about 15 000 times
   lower), an excellent insulator.
7. **Thermal diffusivity.** Heat must warm each bit of material on its way, so
   α = k/(ρc_p) sets how fast a temperature change spreads (the bucket chain:
   small buckets fill fast). Steel's α is about 40 times wood's. Its units,
   m²/s, are those of ν from Episode 1: the first bridge between the episodes.
8. **Blowing on coffee.** At the surface the air does not slip, so heat must
   cross a still film by conduction. Moving air sweeps the warmed air away and
   keeps the film thin. Blowing harder thins it from about 2.6 to 0.65 mm, and
   the gradient steepens four-fold. Motion does not replace conduction at the
   wall; it keeps conduction working hard.
9. **Newton's law of cooling.** q'' = h(T_s − T_∞). Still air (h ≈ 10) and
   60 K → 600 W/m²; blowing (h ≈ 40) → 2 400 W/m², four times as much. The
   trap: h is not a property of air like k; it depends on the fluid, how fast
   it moves and the shape. Typical h runs from a few W/(m²·K) for still air
   to thousands for moving water and more for boiling and condensing.
10. **Two boundary layers.** Over a hot plate, the slowed region (velocity
    layer) and the warmed region (thermal layer) both thicken downstream. For
    air they are almost the same thickness (δ_t ≈ 1.15 δ). Thin layers mean
    steep wall gradients: most heat leaves near the leading edge.
11. **The Prandtl number.** Race a sliding wall against a hot wall in water:
    momentum reaches 2.64 times deeper, because ν ≈ 7α. Pr = ν/α = μc_p/k
    compares how fast momentum and heat spread. Liquid sodium (Pr ≈ 0.01) grows
    a thermal layer far thicker than its velocity layer; air (0.7) similar;
    water (7) about half; a viscous oil (1600) a thin skin, under a tenth.
12. **The Nusselt number.** Compare the real heat flow with conduction alone
    across the same still fluid: Nu = hL/k. Water in a 2.4 cm tube with
    h = 1000 gives Nu = 40. The heat effectively crosses a still film only k/h
    = 0.6 mm thick, 1/40 of the tube. Doubling the speed raises h about
    1.7 times. Re, Pr and Nu each compare two ways of moving something.
13. **Thermal resistance.** Like I = ΔV/R, Q̇ = ΔT/R. A wall resists with L/k,
    a fluid film with 1/h. In series, resistances add, and the biggest one
    controls the flow, like the narrowest part of a hose.
14. **Adding up the wall.** Per square metre, in m²·K/kW: hot film 1, steel
    0.07, cold film 1. The total is 2.07, so U = 1/ΣR ≈ 484 W/(m²·K). The
    temperature staircase from 80 °C to 20 °C drops 29 K in each film and only
    1.9 K across the steel. Real tubes need small geometry corrections.
15. **The mystery solved.** Add the deposit: 1 mm with k = 0.2, 75 times worse
    than steel, so 5 units. The total jumps from 2.07 to 7.07, U from 484 to
    142: 71 % gone. The deposit alone now takes 42 K of the 60 K drop (71 %).
    Heat transfer is not limited by the thickest layer; it is controlled by the
    greatest thermal resistance.
16. **Fix it.** Copper instead of steel: U 142 → 143. Double the cold-side h:
    152. Clean the deposit: 484. Attack the biggest resistance first. A kettle
    with limescale shows the same thing at home: the element must run hotter to
    push the same heat.
17. **Inside an exchanger.** Q̇ = U A F ΔT_lm. In counterflow, hot oil cools
    100 → 45 °C while water warms 20 → 40 °C; the gap shrinks from 60 to 25 K,
    and its logarithmic mean is about 40 K. With F = 1 and 50 m² clean, Q̇ ≈
    967 kW, nearly a megawatt. Fouled, the same duty needs about 3.4 times the
    area: hence fouling allowances and cleaning. Four levers: area, mixing
    (higher h), less fouling, a larger temperature difference.
18. **The engineer's balance.** Baffles make the shell fluid zig-zag across
    the tubes, which raises h. Doubling velocity gives h ×1.7 but pressure drop
    ×3.4 (Episode 1) and pumping power ×6.7. Engineering is the balance.
19. **One pattern, three transports.** Momentum flows down a velocity gradient
    (Newton), heat down a temperature gradient (Fourier), a dissolved substance
    down a concentration gradient (Fick). Next: mass transfer.

## Presentation rules

- Every idea runs predict → watch → name. These predictions get a countdown or
  a hold:
  - how much 1 mm can take (01);
  - which holds more energy (03);
  - which spoon burns (06);
  - is the air at the surface moving (09);
  - thicker or thinner (11);
  - which reaches further (12);
  - which resistance controls (14);
  - where the total lands (16);
  - the three fixes (17);
  - what else rises (19).
- At most one algebra block is on screen, with at most three lines. A
  calculation and its diagram get separate screens: 07, 10, 13, 15, 16 and 18.
- Each chapter has one real example and one hero visual:

  | Chapter | Real example | Hero visual |
  |---|---|---|
  | 1 | a fouled plant exchanger | the projected 3D exchanger with growing deposit sleeves |
  | 2 | Aspen HYSYS and DWSIM | three live pillars, heat framed "Episode 2" |
  | 3 | tea and a bath; a campfire | the seeded gas with counted crossings; the vibrating lattice |
  | 4 | steel and wooden spoons; walls of steel and wood | warmth racing up the spoons (computed erfc) |
  | 5 | blowing on coffee | the magnified still film thinning as air speeds up |
  | 6 | air over a plate; liquid sodium coolant; process oil | Blasius/Pohlhausen layers and the four-fluid morph |
  | 7 | electric circuits; a garden hose | the resistance bar and the clean-wall staircase |
  | 8 | the fouled exchanger; kettle limescale | the 42 K cliff inside the deposit |
  | 9 | a shell-and-tube exchanger | the 3D exchanger; counterflow profiles; the baffle zig-zag |
  | 10 | a drop of dye in water | three transports side by side |

- Colour stands for a quantity:
  - coral for hot fluid and heat flux, ice blue for cold;
  - orange for temperature and its gradient;
  - periwinkle for properties (k, α);
  - amber for the deposit, purple for resistance;
  - rose for h, cyan for dimensionless numbers;
  - gold for velocity and momentum, teal for geometry;
  - lime for concentration.
- Illustrative, schematic and slowed pictures are labelled on screen, and old
  labels leave before new ones arrive. Headings fade after about three seconds.

## Physics checks

- `utils/heat_models.py` supplies every number. Its `verify()` checks textbook
  relations and the brief's answers. They include:
  - the tea-bath energy balance;
  - the toy gas's crossing balance;
  - erfc spreading (steel 48 °C, wood 20 °C);
  - an exact eigen-decomposition of the bucket chain;
  - Blasius f''(0) = 0.33206 and δ₉₉ at η = 4.91 (RK4 shooting);
  - Pohlhausen thermal layers by quadrature, ordered by Pr;
  - Nu = 40;
  - the clean and fouled walls (U 483.9 and 141.5, −71 %);
  - the three fixes;
  - LMTD 39.98 K and 967 kW;
  - the 3.42× area;
  - water's Pr ≈ 7 and Sc ≈ 670.
- `utils/heat_data.py` rebuilds 53 spoken numbers in words and finds each one
  in its scene's narration. It also checks 22 claims, such as "one
  millimetre outweighs the metal and both films" and "pressure drop rises faster
  than h".
- `utils/visual_contract_audit.py` checks 48 contracts between the model and
  the drawn props:
  - spoon handles cool outward, steel above wood;
  - layer edges thicken downstream;
  - race depths stand in the ratio √Pr;
  - bars are ∝ R;
  - staircase drops add to 60 K;
  - counterflow profiles end at the right temperatures;
  - the shell path passes every baffle window.

  A deliberately broken model makes it fail.

## What the brief had that the film omits or converts

The brief remains in `assets/references/Heat_Transfer_Episode_Plan.pdf`.

**Converted:**
- The molecular picture of conduction became a counted toy gas and a lattice
  with free electrons.
- Transient conduction became the spoon race and the campfire rod (erfc,
  idealised).
- The boundary-layer equations became computed layers shown as parcels and two
  edges.
- The meaning of Pr became a race and a four-fluid morph.
- 1/U = ΣR became a bar built segment by segment, then a staircase.
- The LMTD formula became computed profiles and a boxed value.
- The turbulent correlations became three bars of exponents.

**Omitted:** transient-conduction detail (Biot number, lumped capacitance),
radiation calculations, boiling and condensation (only in the h range), fins,
the ε-NTU method, written-out correlations, cylindrical-wall resistance (named
as a geometry correction), F-factor charts and fouling-factor tables.

**Runtime** is 20:40, against the brief's 16:30. Trim holds in `narration.py`
(`HOLD_SCALE`) after the rehearsal read if needed.

## Assumptions said in the film

The film states these where they are used:
- one-dimensional conduction with constant properties;
- a thin plane wall with the same illustrative h = 1000 W/(m²·K) on both sides,
  where real tubes need geometry corrections;
- 71 % "in this example";
- a laminar flat plate for the boundary layers;
- turbulent tube flow for the ×1.7 / ×3.4 / ×6.7 trade;
- pure counterflow (F = 1);
- a deposit with k = 0.2 W/(m·K), the brief's illustrative value (real deposits
  span roughly 0.1–2).

## References

- T. L. Bergman, A. S. Lavine, F. P. Incropera and D. P. DeWitt, *Fundamentals
  of Heat and Mass Transfer*, Wiley: Fourier's law, convection coefficients
  (Table 1.1), boundary layers, resistances, exchangers.
- R. B. Bird, W. E. Stewart and E. N. Lightfoot, *Transport Phenomena*, 2nd
  ed., Wiley (2002): the analogy between momentum, heat and mass.
- H. Schlichting and K. Gersten, *Boundary-Layer Theory*, Springer: Blasius and
  Pohlhausen solutions.
- W. L. McCabe, J. C. Smith and P. Harriott, *Unit Operations of Chemical
  Engineering*: exchangers, LMTD and fouling.
