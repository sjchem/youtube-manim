# Thermodynamics, Part 2 — scene review, 18 December 2026

This is the first edition. I reviewed:
- the brief (*The Hidden Energy Map of Chemical Reactions*, 11 narrated
  scenes);
- all 16 scene compositions;
- the full narration.

I looked at each storyboard twice:
- as a viewer who dislikes science, with the sound off: is one thing moving
  that tells the story?
- as a student: is it readable on a phone, does each formula come after its
  picture, are old panels gone before new ones arrive, and does every arrow
  and sign go the way the chemistry says?

The plan is **16 scenes, 2,353 words, 1,112.7 seconds (18:32)**, about 127
words per finished minute. The central question is answered in scene 11 at
11:02 (≈ 63 %).

## What changed during the review

- **Phone-size text (contact sheets, not audits, caught these).** In eight
  scenes `fit_width` had shrunk long one-line labels. Each became stacked
  short lines at full size:
  - 01 floor and trip labels;
  - 05 "can't read a molecule's energy", calorimeter parts, q_rxn = −q_cal;
  - 06 term tags;
  - 10 "which changed your height more?";
  - 12 the ΔH° formula, now on two lines;
  - 13 "forming a bond releases energy";
  - 14 the Born–Haber panel;
  - 16 the synthesis table, now words over a large formula.
- **Live readouts.** The thermometer readout and the heating-curve readout
  used `DecimalNumber` at the Lato size. Computer Modern sets smaller, so
  they now use `MATH_SCALE` and look the same size as the body text.
- **Scene 03:** the beaker's bubbles used coordinates captured before the
  beaker moved, so they rose outside the glass. They now follow the live
  liquid.
- **Scene 06:** the race was crowded on the left, and "+1.0 K" sat on the
  iron block. The beaker, block and thermometers now spread across the
  frame, with the rises above each thermometer.
- **Scene 07:** the "air pushes in" piston is larger, and its drop now comes
  from the model. 1½ → 1 mol of gas gives a volume × ⅔
  (`BOMB_CUP.volume_ratio`, contract-checked). "1½ mol → 1 mol" is printed
  from the model (`rd.mixed_tex`).
- **Scene 09:**
  - "every joule → U" was hidden behind the hot plates, so it moved to the
    empty right side.
  - The cylinder labels became short two-line tags.
  - The "exaggerated" note sits under the raised cylinders.
- **Scene 12:** the diamond gap is drawn larger and labelled "gap enlarged";
  the reverse/double arrows moved left so "−1780.6 kJ" fits.
- **Scene 13:**
  - The bead molecules are larger.
  - The H–H valley now carries "schematic" on screen.
- **Scene 14:**
  - Step values come from `BORN_HABER.steps`. Differences of the running
    totals had printed "+121.0".
  - The ladder is wider.
  - The −411.2 overall arrow moved to the right end, off the first step.
- **Scene 15:** the duplicate "your turn" label under the heading was
  removed.
- **Fixed from the layout audit (`--motion --safe-area`):**
  - FadeOut + move-into-the-same-spot pairs were split into two plays in
    scenes 01, 02, 05, 07, 08 and 09.
  - Out-of-frame items were pulled back in: the oxygen molecules (01), the
    CO₂ tag (01), "+9.3 K" (06), the "ground" floor tag (10), NaCl(s) (14)
    and the chips (01).

## Scene by scene

| Scene | Length | Hero visual | Real example | Prediction | Check |
|---|---|---|---|---|---|
| 01 A reaction you can't run cleanly | 71.7 s | 3D flame: CO and CO₂ rise together; the carbon floors | burning charcoal | — (the question) | "illustrative mixture"; floors ∝ kJ |
| 02 A reaction needs room | 59.5 s | piston lifted 1 → 2 L as molecules double | a gas-making reaction under air | what will the piston do? | V ∝ n contract |
| 03 Meet enthalpy | 63.1 s | U bar + pV block = H | open beaker, cooking pot, your body | — | conditions shown before q_p = ΔH |
| 04 ΔH or ΔU? | 76.3 s | two energy accounts to scale | — | how much U was lost? | −105 kJ; 2RT = 4.96 kJ |
| 05 A thermometer reads chemistry | 68.5 s | 3D coffee-cup calorimeter, live °C | lab calorimetry | what energy? | 12 kJ; thermometer contract |
| 06 Same energy, different warming | 60.7 s | water vs iron thermometers race | iron pan vs the water in it | which warms more? | +1.0 / +9.3 K; c bars ∝ c |
| 07 Two calorimeters, two answers | 77.3 s | 3D bomb, then 3D cup with air arrows | food energy values | — | −281.8 vs −283.0; volume × ⅔ |
| 08 Heat without a temperature rise | 69.6 s | computed heating curve + molecule box | steam burns | — | flats at 0 / 100 °C; box phases |
| 09 The state matters | 59.6 s | rigid vs free-piston argon | — | which needs more heat? | 44.0 kJ; R = 8.3 J |
| 10 Hess's law: the staircase | 56.1 s | turning 3D building, lift vs detour | a building's lift | which changed height more? | both +3 floors |
| 11 The puzzle, solved | 74.3 s | carbon map with drops | — (the answer) | the missing step | drops add up; −110.5 |
| 12 Sea level for chemistry | 81.8 s | mountains → zero line; methane ladder | sea level; a kitchen stove | — | −890.3; reverse/double arrows |
| 13 Breaking bonds costs energy | 86.2 s | atoms lifted out of the energy valley | fuels | release or cost? | valley at r_e, 436 deep |
| 14 Salt's energy story | 89.2 s | 3D NaCl crystal flies apart and snaps back | table salt | the lattice release | ladder closes; −788; neighbours |
| 15 Your turn | 40.2 s | reverse and double arrows | splitting CO₂ | the challenge | +566.0 |
| 16 Powerful, but incomplete | 78.6 s | the carbon map's two routes; melting ice | ice in a warm room; a diamond ring | — | +6.01; −1.9 |

## Validation

`python main.py check` (18 December, exit 0):

| Check | Result |
|---|---|
| `utils.math_utils` | passed |
| `utils.enthalpy_models` | 41/41 checks |
| `utils.enthalpy_data` | 59 spoken numbers, 23 claims, no digits in the narration |
| `utils.visual_contract_audit` | 81 contracts; `--negative` 5/5 broken props caught |
| `utils.transform_cleanup_audit` | 3 cases OK |
| `utils.narration_audit` | 2,353 words, every beat speakable (fastest beat ≤ 2.33 w/s) |
| `utils.timing_audit` (15 fps and 30 fps) | all 16 scenes OK, total 1113 s |
| `utils.timing_audit --full` | FullVideo 1112.67 s vs 1113 s planned, 0 stray mobjects |
| `utils.layout_audit --motion --safe-area` | 0 issues in all 16 scenes |

Scene 13 gained its "schematic" label after that run. I re-ran its timing at
15 and 30 fps and its layout audit: both OK, 0 issues. `export --beats` was
re-run afterwards.

- `python -m compileall -q .`: clean.
- `main.py list` and `main.py chapters`: 16 scenes and 11 chapters.
- Native preview, `main.py preview 11` (854 × 480, 15 fps): 74.27 s against
  74.3 s planned. Frames at 30 s (the carbon map with both drops and the "?"
  step) and 50 s (the boxed −110.5 kJ/mol) read cleanly.

Not done: a full-film render, audio recording and sync, and a git commit.

## Lesson revision

The 16-scene lesson runs 18:33. The revised opening names enthalpy, calorimetry,
and Hess’s law before the first demonstration. It describes the mixed products
and combined calorimeter reading for the setup on screen. The narration exports
and beat cues include the revised wording.

- Scene 03 builds enthalpy from two lit blocks. The pressure–volume block eases
  onto the internal-energy block before the formula appears.
- Scene 05 gives the coffee-cup calorimeter a moving stirrer and water surface.
  The thermometer and liquid motion follow the same warming sequence.
- Scene 08 places the particle model beside the heating curve. The graph extends
  continuously to the temperature marker while the particles change phase on
  the flat sections at 0 °C and 100 °C.
- Scene 11 shows the shorter enthalpy step reversing before revealing the net
  change for forming carbon monoxide.

The motion and safe-area checks reported zero issues across all 16 scenes.
The five updated scenes passed timing checks at 15 and 30 fps. The heating
curve, tracer and particle model agreed at 185 sampled states, and all 81
visual contracts passed.

The storyboard and the rendered calorimetry and melting excerpts are in
`output/review/2026-12-18-enthalpy`. The project contains the updated narration
script and cues. A recorded voice track and a full-film render remain pending.

References for the science review include the [IUPAC definition of enthalpy](https://goldbook.iupac.org/terms/view/E02141)
and the NIST standard enthalpies of formation for [carbon monoxide](https://webbook.nist.gov/cgi/cbook.cgi?ID=C630080&Mask=2B)
and [carbon dioxide](https://webbook.nist.gov/cgi/cbook.cgi?ID=C124389&Mask=1).
