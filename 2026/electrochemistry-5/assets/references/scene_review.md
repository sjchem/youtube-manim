# Scene review — Electrochemistry, Part 5 (24 December 2026)

This is the first full build: 16 scenes, 19:43, 2,519 words (about 128 wpm).
Every scene was audited right after it was written:
- timing at 15 fps;
- layout during motion, with the safe area;
- a storyboard every 3 plays and a 4-column contact sheet.

Each sheet was viewed twice: first as a viewer who dislikes maths, with the
sound off, then as a student.

## What changed during the build

- **Honest pictures.**
  - n in ΔG = −nFE was coloured like capacity, which implied that n *is* the
    capacity. It stays white now (02).
  - Truncated-axis "energy" shading under the load curves was misleading, so
    it was removed. Tracer dots now run down both curves instead (09).
  - The rust layer on the 3D tile was visible before it formed; it now starts
    at presence 0, fades in, then lifts (14).
- **A drawing the contract audit caught.** Fe²⁺ leaving second-row iron sites
  stayed inside the pit (y ≈ −0.07). `CorrosionView` now lifts every ion clear
  of the surface. Scenes 01 and 12 were re-audited: 0 issues.
- **Model additions.**
  - `ZN_OXIDATION` (03), so the zinc half is drawn from a model tuple;
  - Pb in `MOLAR_MASS`, `VALENCE` and `grams_per_mol_electrons` (05: Li ≪ Zn < Pb).
  - `verify()` now runs 50 checks.
- **Props.**
  - `text_readout`: sans digits, rebuilt only when the rounded value changes
    (01, 07, 09).
  - `reaction()` draws equations from model tuples, and the contract audit
    checks every term.
  - `bead_train`, `strike`, and `AgeingParticle.form` for the first-charge SEI.
- **Device plates.** `motor.png` is a sprite grid, so scene 09 uses the bulb
  plate.
- **Layout fixes**, all re-audited to 0 issues:
  - 02: sequential crossfades; chips moved above and below the tank labels.
  - 03: label spacing; gold strikes.
  - 04: the acid label as two lines right of the hydrometer; the anode/cathode
    table derived from Part 4's polarity rules.
  - 05: yaw 0.06 so the Cu foil no longer hides the graphite; the e⁻ tag at
    x −2.7.
  - 06: lithium-metal bars rescaled to stay in frame.
  - 07: retention y-range 60–106, so the 100 tick clears the axis label.
  - 08: the long energy equation split over two lines; "at 1 A / at 3 A"
    sequenced.
  - 10: labels spread to ±2.65.
  - 11: shorter ask; the bars moved right of the axis label.
  - 13: one Cl⁻ label; Evans plate zoom 1.1. Arrow labels aim at
    probe-projected points (a hidden `Tag` must be shown and refreshed before
    it is read).
  - 14: concurrent fade and move sequenced.
  - 15: labels faded instead of shifted off-screen. The zinc coat lightened and
    put at z-index 1, with the water behind it, so the scratch reads.
  - 16: the two timeline notes as one centred strip; the thanks line above the
    card; "heat" as rising shimmer, not arcs.
- **Contract audit rewritten for Part 5.** 28 contracts on Part 5's props, and
  16 broken props in `--negative`, all caught. Part 4's contracts are gone.
- **Delivery cues rewritten for Part 5.** 47 cues, each anchor unique in its
  scene.
- **Leftover fixed.** The `requirements.txt` header named Part 1 and the
  enthalpy props.

## Per-scene review

| Scene | Length | Hero visual | Real example | Prediction | Layout | Notes |
|---|---|---|---|---|---|---|
| 01 Hook | 63.7 s | 3D Li-ion cell charging; iron surface dissolving | a phone on charge; a rusting bridge and nail | (the central question) | 0 issues | split screen "gives up e⁻ / takes e⁻"; work vs metal lost |
| 02 Store | 71.5 s | water tower: per-litre and total bars | a battery's two numbers | raise the tank? | 0 issues | ΔG = −nFE, n white; "analogy · illustrative units" |
| 03 Dry cell | 85.3 s | radial section turning inside out | a TV remote; AA vs D | what did alkaline change? | 0 issues | halves added, cancelled terms struck; ×6 charge, illustrative capacities |
| 04 Lead–acid | 72.7 s | 3D car battery exploding; live compartment | a car battery; hydrometer | what do both plates become? | 0 issues | 12 → 4 acid tokens; 6 × 2 V = 12 V; anode/cathode trap |
| 05 Lithium | 82.3 s | 3D graphite / separator / host shuttle | a phone | which way do ions and e⁻ go? | 0 issues | 12 Li⁺, 12 e⁻; charging reverses; "not a block of lithium metal" |
| 06 Capacity | 79.7 s | LiC₆ honeycomb; bars rescaling to Li metal | LiFePO₄ cells; dendrites | LiFePO₄: higher or lower? (your turn) | 0 issues | 372 mAh/g boxed; 170; ×10; five criteria |
| 07 Ageing | 67.5 s | SEI forming; trapped tokens; cracking particle | an old phone's battery health | (why does it die?) | 0 issues | 4 of 20 trapped at 1000; "conceptual curve, not measured data" |
| 08 Label | 59.3 s | clock + coulomb counter; energy as area | a phone cell label | how much energy? | 0 issues | 10 800 C, 0.112 mol, 11.1 Wh ≈ 40 kJ |
| 09 Power | 69.6 s | the voltage drop growing with current; two discharge curves | phone vs power tool | 3 A: power and time? (your turn) | 0 issues | V = E − Ir, 0.10 Ω illustrative, ×9 heat; 10.7 vs 9.7 Wh; 2.75 s finish remainder (moving tracers) |
| 10 Fuel cell | 75.5 s | PEM cell pair by pair; 3D stack | a fuel-cell bus | what about the electrons? | 0 issues | 2H₂ + O₂ → 2H₂O = Part 4 reversed |
| 11 Hydrogen | 58.9 s | voltage ladder; same-charge energy blocks | solar → H₂ tank → fuel cell | all the energy back? | 0 issues | 0.70 / 1.83 ≈ 38 %, illustrative; carrier, not source |
| 12 Rust | 64.2 s | iron lattice under a water film | a rusty nail | where do the electrons go? | 0 issues | e⁻ through the metal; reaction in acidic conditions as a note |
| 13 Droplet | 93.3 s | drop cross-section; 3D Evans plate | a salt-water drop on iron; sea air | where does the iron dissolve? | 0 issues | **the central answer** (≈ 14:19–15:53); four-row checklist; battery vs drop split screen |
| 14 Rate | 82.7 s | 3D iron tile shedding a layer | a coastal bridge | 10× current: how fast? (your turn) | 0 issues | 11.6 µm/yr boxed; dh/dt = iM/(zFρ); 116 µm/yr; pits |
| 15 Protect | 82.3 s | scratched zinc coat; hull anodes | galvanized steel, ship hulls, stainless steel | which metal corrodes? | 0 issues | Zn −0.76 < Fe −0.44; 10.7 kg/A·yr; ≥ 10.5 % Cr |
| 16 Insight | 62.4 s | apart + wire → battery; together → corrosion + heat | electron → car → bridge | — | 0 issues | five-part timeline; no next-episode tease; subscribe card |

Lengths are from the 15 fps timing audit. The scene lengths derived from the
narration are about 0.5 s longer, because they include the closing transition.

## Validation (final run)

| Check | Result |
|---|---|
| `utils.battery_models` | 50 checks, all OK |
| `utils.battery_data` | 48 spoken numbers, 22 claims, all OK |
| `utils.visual_contract_audit` | 28 contracts, all OK |
| `utils.visual_contract_audit --negative` | 16 / 16 broken props caught |
| `utils.transform_cleanup_audit` | 3 cases, OK |
| `utils.narration_audit` | 2,519 words over 1183 s; 122–133 wpm per scene |
| `utils.timing_audit` (15 fps) | 16 / 16 OK |
| `utils.timing_audit --fps 30` | 16 / 16 OK |
| `utils.timing_audit --full` | FullVideo 1182.80 s rendered vs 1183 s planned, 0 stray mobjects — OK |
| `utils.layout_audit --motion --safe-area` | 16 / 16 scenes, 0 issues |
| `python -m compileall -q .` | OK |
| `main.py check` (all of the above, sequential) | exit 0 |
| native preview (scene 16, 480p15) | 63.00 s vs 63.0 s planned; frames at 0:30 (battery: bulb lit, electrons on the wire) and 0:58 (end card) checked by eye |

## Caveats

- The molecular pictures (the lithium shuttle, iron dissolving, the drop) are
  schematic and slowed down, and labelled so.
- Illustrative values, labelled on screen:
  - AA/D capacities and the ageing curve;
  - the 0.10 Ω, the OCV curve and the cut-off;
  - the fuel cell's 0.70 V, and with it the 38 %;
  - the corrosion currents;
  - the drop's O₂ profile.
- The corrosion rate assumes uniform loss; the film says pits dig deeper.
- No narration has been recorded yet. `HOLD_SCALE = 0.56` is a guess until real
  audio is measured with `python main.py audio-check`.
