# Scene review — Electrochemistry, Part 2 (21 December 2026)

This is the first full build: 16 scenes, 19:46, 2,563 words (about 130 wpm). Every
scene was audited right after it was written, using timing at 15 fps, layout
during motion with the safe area, a storyboard every 3 plays and a contact
sheet. Each sheet was viewed twice, first as a viewer who dislikes maths with
the sound off, then as a student.

## What changed during the build

- **Props.** `SeriesScale` and `LogRuler` stored their length in `self.width`.
  On a `VGroup` that rescales the group, and it later reads back the bounding
  box, so the scale collapsed. Both now use `self.span`. `NernstPlot` drops its
  last x tick, which sat under the axis label.
- **Sub-parts outside their group.** `Circuit2D.reading`,
  `PotentialProfile.curves` / `zero_label`, `SeriesScale.marks` and
  `PotentialLadder.bars` are not members of their prop. Every `FadeOut` of
  these props now names them, so they no longer linger after the prop leaves
  (scenes 02, 04, 06, 07).
- **LaTeX minus.** `rd.signed` writes a Unicode minus, which breaks LaTeX. Every
  signed number inside `eq()` now uses `rd.signed_tex` (scenes 11, 12, 15).
- **Layout fixes.**
  - 01: the cell was smaller and re-centred, and the meter panel moved right.
  - 03: the stage moved left, with the chips at x = 4.65.
  - 04: labels were moved off the profile.
  - 05: the Everest arrow and the chips.
  - 07: the ladder moved left and the equation block was fitted.
  - 08: the packet text now fits its circle.
  - 10: the substitution chips moved below line 2.
  - 11: the warning moved to the top.
  - 12: the example is left-aligned.
  - 13: the meter, facts and equation rows.
  - 14: the triangle nodes and edge labels.
  - 15: the half-reactions and the countdown.
  - 16: the Part 3 questions.
- **Fade, then move.** Scenes 13 and 14 faded one panel while the boxed result
  moved across it. These are now two plays.
- **Indicate on filled shapes.** The native preview of scene 14 showed `Indicate` flooding the filled node
  circles with colour and hiding ΔG° and K. Scenes 06 (warning chip) and 16 (recap card) had the same problem.
  They now flash the ring and indicate only the label.
- **Timing.** Scene 09 had 6.5 s of frozen padding. Its `finish` now carries
  motion.
- **New for Part 2:** `utils/visual_contract_audit.py` (48 contracts, 11
  negatives) and `narration_delivery.py` (Part 2 anchors). Both replaced copies
  left over from Part 1.

## Results

| Check | Result |
|---|---|
| `utils.echem_models` | 63 checks OK |
| `utils.echem_data` | 58 spoken numbers, 28 claims OK; no digits in the narration |
| `utils.visual_contract_audit` | 48 contracts OK; `--negative` 11 / 11 caught |
| timing at 15 fps, per scene | 16 / 16 OK |
| layout `--motion --safe-area` | 0 issues in all 16 scenes |
| `compileall` | clean |
| `main.py export --beats` | narration scripts, tagged text, cues, animation plan regenerated |

| `main.py check` (all of the above + transform cleanup, narration audit, timing 30 fps) | exit 0 |
| `timing_audit --full` | FullVideo 1187.00 s rendered vs 1187 s planned, 0 stray mobjects |
| native preview `main.py preview 14` | 56.60 s (target 56.6 s); frame at 50 s inspected |

## Per scene

| # | Scene | Length | Prediction | Hero visual | Real example | Honesty label | Notes |
|---|---|---|---|---|---|---|---|
| 01 | A battery from one metal | 80.7 s | what will it read? | 3D Cu \| Cu cell, meter 0 → 0.059 V | Part 1's Daniell cell | dilute / concentrated | answer held for scene 15 |
| 02 | What voltage measures | 79.9 s | still has its voltage? | analogy hill, 2 C → 3 J | AA cell in a drawer | analogy · height = energy | V = U/q named after the fall |
| 03 | The boundary | 70.3 s | dissolve forever? | 3D interface; rate curves meet | — | schematic · atoms not to scale | net → 0, exchange continues |
| 04 | The double layer | 73.7 s | — | cross-section + φ(x) | supercapacitor | schematic | surface charge "supposed" |
| 05 | Finding zero | 76.2 s | — | 3D SHE builds | Everest from sea level | — | E° = 0.00 V boxed |
| 06 | The series | 78.3 s | Cu with Ag? | E° scale, rings | zinc blocks on a hull | — | "direction, not speed" |
| 07 | 1.10 V | 79.1 s | double silver's E°? | ladder gap | AA vs D cell | — | double-minus ellipse; 1.26 V struck |
| 08 | Chemistry to energy | 96.3 s | — | one electron → a mole | hydrogen fuel cell | per mole of reaction | three sign states |
| 09 | The quotient | 71.0 s | up or down? | running 3D cell, live Q and E | dimming flashlight | schematic ion counts; illustrative | solids = 1, c / 1 mol/L |
| 10 | Nernst | 66.1 s | — | three-line derivation | — | — | ≤ 3 lines on screen |
| 11 | The shortcut | 59.7 s | — | E vs log Q line, live dot | — | 25 °C only | 30 mV per decade |
| 12 | A worked example | 81.9 s | above or below? | beakers + line markers | pH meter | schematic dot counts | Part 1 teaser 1.16 V ringed |
| 13 | Equilibrium | 58.6 s | at the very bottom? | ball on the Gibbs curve, −slope bar | flat phone battery | schematic; illustrative shape | E° = (RT/nF) ln K boxed |
| 14 | Three faces | 56.6 s | — | 38-decade log ruler; triangle | — | each tick × 10 | K ≈ 1.5 × 10³⁷ boxed |
| 15 | The mystery solved | 87.0 s | which strip is the anode? | Cu \| Cu cell runs down to 0 V | nerve K⁺ ×28 → −89 mV | 37 °C · schematic | 0.059 V boxed, "scene 1" callback |
| 16 | The hidden connection | 64.4 s | — | drifting ions | Part 3 questions | — | subscribe card |

## Known caveats

- In scene 09 the Q fraction's glyph colouring did not take on the numerator and
  denominator. The text stays white, which is cosmetic.
- The subscribe card's tagline (shared `common.subscribe_card`, scaled 0.8)
  renders just under 30 pt, as in earlier lessons.
- The nerve example is the K⁺ Nernst potential, not the full resting potential.
  The narration says "worth about".
