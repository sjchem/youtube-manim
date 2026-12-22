# Electrochemistry, Part 2 — teaching guide

*Visual Chemistry* · Electrochemistry · Part 2 · Data Alchemist. The film runs
19:46 in 16 scenes and 2,563 words. It covers NCERT Class 12 Chemistry Part I,
Unit 2 *Electrochemistry*:

- §2.2: the standard hydrogen electrode and Table 2.1;
- §2.3: the Nernst equation and its worked example;
- §2.4: E°cell and the equilibrium constant;
- §2.5: ΔG = −nFE.

It also covers where an electrode potential comes from, which NCERT only
mentions: the metal | solution equilibrium and the double layer. It suits
first-year college general chemistry too (OpenStax *Chemistry 2e* §17.3–17.4).
The film is visual-first: every formula arrives after the picture it names,
and no block of algebra runs longer than three lines.

## The central question

> **How can two identical metals make a battery?**

Two copper strips stand in copper sulfate. Same metal, same solution, same
concentration: the meter reads 0.000 V. Dilute one side a hundredfold and the
meter wakes up at 0.059 V, and a load draws a current. The film then builds the
ideas it needs and answers in scene 15 (17:15, about 87 % of the way in). E° is
zero for identical couples, so the whole voltage is the Nernst term:
E = (0.05916/2) log(0.10/0.001) = 0.059 V. The dilute side is the anode, and
the voltage fades to zero as the concentrations even out.

## The story students follow

1. **The hook** (01). A 3D copper | copper cell reads 0.000 V, as expected.
   Change one thing: dilute the left ×100. Ions leave and the blue fades. The
   meter climbs to 0.059 V. A load replaces the meter, and electrons run from the
   dilute side to the concentrated side. The question appears, then a Part 1
   recap (zinc | copper gave 1.10 V, "but where does voltage come from?") and
   the title.
2. **Voltage is energy per charge** (02). A + charge rolls down an analogy
   hill: 2 C release 3 J, so 1.5 J/C. *Voltage = energy per charge; 1 V = 1 J/C.*
   An AA cell (1.5 V) gives each coulomb 1.5 J. Predict whether a battery in a
   drawer still has its voltage: yes, 1.50 V at 0 A. Closing the switch makes
   current flow. Voltage is the available push; current is how fast charge
   moves.
3. **The boundary** (03). A zinc strip in Zn²⁺ seems to do nothing. Zoom into
   a 3D interface. An atom leaves as a hydrated Zn²⁺ and its two electrons stay
   behind (*oxidation*). An ion sheds its water and joins the metal
   (*reduction*). Predict: will the zinc dissolve forever? No. The metal grows
   negative and pulls ions back. A live plot shows the leaving and returning
   rates meeting: the net current goes to 0 while the exchange continues.
   This is *dynamic equilibrium*.
4. **The double layer** (04). A schematic cross-section, 1 nm scale bar:
   - the metal surface carries extra electrons (supposed, not general);
   - waters turn their hydrogens toward it;
   - cations form a *compact layer* a molecule or two thick;
   - a *diffuse layer* thins into ordinary solution.

   Below it, φ(x) falls from the metal to the bulk, about 0.1 V over 0.3 nm,
   which is roughly 3 × 10⁸ V/m. Copper settles at a different step. An electrode
   potential has two parts: the atoms' preference and the charge separation it
   creates. Supercapacitors store energy in this layer.
5. **An agreed zero** (05). A meter with one lead reads nothing, because voltmeters
   measure differences. Everest (8 849 m) is measured from sea level. A 3D
   standard hydrogen electrode is built: acid, platinum, H₂ at 1 bar,
   2H⁺ + 2e⁻ ⇌ H₂, E° = 0.00 V by definition ("not nothing happens, just the
   zero"). Against it, zinc reads −0.76 V and copper +0.34 V.
6. **The electrochemical series** (06). The couples on one scale: Mg −2.37,
   Zn −0.76, H 0, Cu +0.34, Ag +0.80 V, all written as reductions. Higher means
   a stronger oxidizing agent; lower means a stronger reducing agent. Zn–Cu:
   the higher one, copper, is the cathode. Predict Cu–Ag: now copper is the
   anode, so roles are relative. Zinc blocks protect a steel hull (Fe −0.44).
   The scale gives direction, not speed.
7. **The 1.10 V mystery** (07). The Daniell cell reads 1.10 V. On a ladder,
   copper +0.34 sits above zinc −0.76, and the gap is the voltage:
   E°cell = E°cathode − E°anode = 0.34 − (−0.76) = 1.10 V. Watch the double
   minus. The trap: Cu + 2Ag⁺ needs two silver ions, so should E° be doubled?
   Predict, then no: energy ×2 and charge ×2 leave the ratio unchanged. The
   answer is 0.80 − 0.34 = 0.46 V (not 1.26). Voltage is intensive: AA and D
   cells are both 1.5 V.
8. **From volts to energy** (08). One electron carries 1.602 × 10⁻¹⁹ C. Zoom out to
   a mole (6.022 × 10²³) and the charge is F ≈ 96 485 C/mol. n moles of electrons
   carry nF coulombs; × E (J/C) gives joules of maximum work. *ΔG = −nFE*, with
   three sign states (E > 0 means spontaneous). Daniell:
   −2 × 96 485 × 1.10 ≈ −212 kJ/mol. A hydrogen fuel cell gives 1.23 V → 237 kJ
   per mole of water.
9. **Concentration matters** (09). Predict whether a running Daniell cell's
   voltage goes up or down. Watch: Zn²⁺ piles up (1.0 → 1.9 M) and Cu²⁺ is used
   up (1.0 → 0.1 M). *Q = [Zn²⁺]/[Cu²⁺]*: products over reactants, solids count
   as 1, concentrations are divided by 1 mol/L. Q climbs 1 → 19 while E falls
   1.100 → 1.062 V. A flashlight dims (illustrative).
10. **The Nernst equation** (10). Three lines, colour-matched (teal ΔG, rose E,
    periwinkle Q): ΔG = ΔG° + RT ln Q. Substitute ΔG = −nFE and ΔG° = −nFE°,
    then divide by −nF to get *E = E° − (RT/nF) ln Q*, boxed. It ties voltage to
    temperature, electrons transferred and the mixture: "thermodynamics,
    written in volts".
11. **The 25 °C shortcut** (11). (RT/F) × ln 10 at 298 K = 0.05916 V, so
    *E = E° − (0.05916/n) log Q*. The Daniell line has intercept 1.10 V at
    log Q = 0 and falls about 30 mV per tenfold rise in Q. Warning: 25 °C only.
12. **A worked example** (12). Zn²⁺ 0.10 M, Cu²⁺ 0.001 M; predict above or below
    1.10 V. Q = 100, n = 2, log Q = 2, so E = 1.10 − 0.05916 ≈ 1.041 V (below).
    Swapped: Q = 0.01, so E ≈ 1.159 V (above). Both points sit on the line, and so
    does Part 1's teaser, 1.16 V. A pH meter's glass electrode steps about
    59 mV per tenfold change in H⁺.
13. **When voltage disappears** (13). A schematic run: reactant down, product
    up, the drive bar sinks. Then the hero: a ball rolls down an illustrative
    Gibbs curve G(ξ) carrying its tangent, while a voltmeter bar follows −slope.
    Predict the reading at the bottom: 0. The curve is flat, so ΔG = 0, E = 0
    and Q = K. Put these in Nernst to get *E° = (RT/nF) ln K*. A flat phone
    battery is *not* at equilibrium: losses, wear and a cut-off voltage stop it
    first.
14. **One drive, three faces** (14). log K = 2 × 1.10 / 0.05916 ≈ 37.2, so
    K ≈ 1.5 × 10³⁷. A bar grows along a ruler of 38 powers of ten, and the number
    is written out (a one and 37 zeros). A modest 1.10 V hides an overwhelming
    preference: zinc ions outnumber copper ions at equilibrium. The triangle
    links ΔG°, E° and K with ΔG° = −nFE°, ΔG° = −RT ln K and E° = (RT/nF) ln K.
    Measure one and you know the other two.
15. **The mystery solved** (15). The copper cell returns. E° = 0 (same couple).
    Predict the anode: the dilute side, where copper dissolves (Cu → Cu²⁺ + 2e⁻);
    copper plates out on the concentrated side. Both concentrations move toward
    the middle. E = (0.05916/2) log(0.10/0.001) = (0.05916/2) × 2 ≈ 0.059 V,
    exactly what scene 1 showed. The run continues to 14 | 14 ions and the meter
    falls to 0.000 V: the same ions at two concentrations. A nerve cell holds K⁺
    ×28 inside, so E_K ≈ −89 mV at 37 °C, which matters for every heartbeat and
    every thought.
16. **The hidden connection** (16). Four cards: the double layer, the hydrogen
    scale, ΔG = −nFE, and Nernst (concentration → voltage). But voltage alone
    doesn't guarantee a current: ions must carry the charge (live drifting ions).
    Three questions for Part 3 (salt, dilution, ion mobility), then next episode
    and subscribe.

## Presentation rules used in the film

- **Predict → watch → name.** Nine countdown predictions (01, 02, 03, 06, 07,
  09, 12, 13, 15). Each textbook word or equation appears only after its
  picture.
- **Colour = quantity**, using the brief's particle palette, the same as
  Part 1:
  - gold: electrons;
  - zinc grey, copper and blue: Zn, Cu, and Cu²⁺ with its solution;
  - purple / green: anions / cations;
  - coral / cyan: oxidation and the anode / reduction and the cathode;
  - rose: voltage, E and E°;
  - teal: Gibbs energy;
  - periwinkle: Q;
  - green: K, equilibrium and boxed answers.
- **One hero visual per chapter:**
  - the copper cell's meter waking up;
  - the analogy hill;
  - the 3D interface and the meeting rate curves;
  - the double layer with φ(x) beneath it;
  - the 3D SHE;
  - the series scale;
  - the potential ladder;
  - the zoom from one electron to a mole;
  - the running cell with live Q and E;
  - the three-line derivation;
  - the Nernst line with its markers;
  - the rolling Gibbs ball;
  - the log ruler and the triangle;
  - the concentration cell running down;
  - the drifting ions.
- **Maths budget.**
  - At most three lines on screen at once: the Nernst derivation (10),
    E = 0 / Q = K → E° = (RT/nF) ln K (13), and the worked examples (12, 15).
  - Every calculation sits on its own screen, apart from its diagram.
  - The ln → log conversion is a single factor line (11), not a derivation.
- **Honesty labels on screen:**
  - "analogy · height = electrical potential energy";
  - "schematic · atoms not to scale";
  - "schematic" (double layer, run-down beakers);
  - "schematic dot counts" / "schematic ion counts";
  - "illustrative" (flashlight);
  - "illustrative shape" (Gibbs curve);
  - "37 °C · schematic" (nerve).

  The narration says "one honest caution" for the flat phone.

## The checks behind the picture

- `python -m utils.echem_models` runs 63 checks. Among them:
  - the E° table and the Daniell and Cu | Ag cells, including the 1.26 V trap;
  - F = N_A e;
  - ΔG° ≈ −212 kJ, and the fuel cell's 237 kJ;
  - the hill's 1.5 J/C;
  - the exchange rates settling;
  - the double-layer field (10⁸–10⁹ V/m) and Debye length;
  - the run's Q and E;
  - the 0.05916 factor;
  - the examples 1.041 / 1.159 V;
  - the teaser 1.16 V;
  - 59 mV per pH unit;
  - the Gibbs minimum, flat with the voltage at zero;
  - log K = 37.2 and −RT ln K = −nFE°;
  - the concentration cell's 0.059 V and its run-down to zero;
  - the nerve's −89 mV;
  - the drift directions.
- `python -m utils.echem_data` checks two things in the script:
  - 58 spoken numbers, each recomputed from the model and written in words;
  - 28 qualitative claims, for example "K > 10³⁷", "the dilute side is the
    anode", "the voltage falls to zero as the concentrations become equal".

  It fails if any digit appears in the narration.
- `python -m utils.visual_contract_audit` checks 48 contracts without
  rendering:
  - the concentration cell's wire direction and electron flow;
  - drawn ion counts at every event (and neutrality in the Daniell cell);
  - the meter falling to zero;
  - the hill's drop;
  - the exchange traces;
  - the φ(x) curves;
  - the linear series and ladders;
  - the Nernst line and its markers;
  - the Gibbs tangent;
  - the log ruler;
  - ion drift;
  - beaker dot counts.

  `--negative` feeds 11 deliberately broken props and all are caught.

## Omitted on purpose

The brief's editorial note keeps these outside the main narration:

- **Full interfacial electrostatics** (Helmholtz, Gouy–Chapman, Stern models;
  potential of zero charge). The double layer is a labelled schematic. The film
  never claims that a negative E° means a negatively charged surface.
- **Activity coefficients** (Debye–Hückel and beyond). Q uses c / 1 mol/L, said
  as "effective concentration", and the README notes that real 0.1 M
  solutions deviate.
- **Electrode kinetics**: exchange current density, Butler–Volmer,
  overpotential, and the difference between open-circuit and loaded voltage
  beyond one sentence.
- **Formal E° calculations for half-reactions combined into new half-reactions**
  (where ΔG°, not E°, adds). The silver trap covers the common error.
- **Liquid-junction potentials** in real salt bridges and concentration cells.
- **The Goldman equation**: the nerve example uses a single ion (the Nernst
  potential for K⁺) and says "worth about −89 mV", not the full resting
  potential.
- **Calomel and silver chloride reference electrodes**: only the SHE is shown.

Converted rather than cut:

- **ln Q = 2.302585 log Q with R, T and F substituted** became one factor line,
  (RT/F) × ln 10 = 0.05916 V.
- **"Voltage follows the slope of G"** became a ball rolling down a Gibbs curve
  with a slope-driven voltmeter bar.
- **"A one followed by thirty-seven zeros"** became a log ruler of 38 decades
  with the number written out.
- **Activity and the standard state** became [X] = c / 1 mol/L, "Q is just a number".

## References

- NCERT Chemistry Part I, Class 12, Unit 2 *Electrochemistry*: §2.2 (SHE,
  Table 2.1), §2.3 (Nernst equation, worked example), §2.4 (E° and K),
  §2.5 (ΔrG = −nFE).
- OpenStax *Chemistry 2e*, §17.3 Electrode and Cell Potentials, §17.4
  Potential, Free Energy, and Equilibrium.
- IUPAC Gold Book: *electrode potential*, *standard hydrogen electrode*.
- P. Atkins & J. de Paula, *Physical Chemistry*, ch. 6 and the electrical
  double layer.
- Typical intracellular / extracellular K⁺ (140 / 5 mM), from any
  physiology text.
- The brief,
  [assets/references/Electrochemistry_Part_2_Detailed_Script.pdf](assets/references/Electrochemistry_Part_2_Detailed_Script.pdf).
