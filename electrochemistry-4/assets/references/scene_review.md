# Scene review — Electrochemistry, Part 4 (22 December 2026)

This is the first full build: 16 scenes, 19:15, 2,436 words (about 127 wpm).
Every scene was audited right after it was written: timing at 15 fps, layout
during motion with the safe area, a storyboard every 3 plays and a 4-column
contact sheet. Each sheet was viewed twice: first as a viewer who dislikes
maths, with the sound off, then as a student.

## What changed during the build

- **A prop method that shadowed Manim.** `ElectroCell.fade(v)` overrode
  `Mobject.fade`, so the `FadeOut` in every scene's ending crashed. It is now
  `ElectroCell.present(v)` (scenes 03, 04, 05, 14, 15, 16).
- **A colour that shadowed Manim.** `GrowthPanel` stored its colour as
  `self.color`, which collides with CE's colour property. It is `self.tint`
  now, so the lithium dendrite (13) is orange as intended.
- **A barrier that never moved.** `BarrierPlot`'s hump is redrawn by the
  group's own updater, which runs only when the group itself is in the scene.
  Scene 07 now calls `scene.add(plot)`, and the catalyst visibly lowers the hump
  while both ends stay pinned.
- **Balance readout.** The unit "g" crowded the digits; the number now sits
  left of centre with a 0.3 gap (09, 11, 14).
- **Voltameter molecule rows.** `Voltameter.molecule_rows(i)` derives the dot
  count from the drawn column height, so the 2 : 1 picture in scene 06 is the
  model's, and the contract audit checks it.
- **Numbers moved into the model.** "1833" (Faraday's laws) became
  `em.FARADAY_LAWS_YEAR`; the hard-chrome range "10–25 %" became
  `em.EFFICIENCY.chrome_range`, with a new model check that the drawn fifth
  lies inside it. The model checks went from 43 to 44.
- **Honesty label added.** The ×10⁹ surface in scene 01 now says "schematic ·
  slowed down".
- **Layout fixes**, all re-audited to 0 issues:
  - 05: the two cells' labels under the tanks; the "water is a candidate too"
    chip at the top after the heads fade; the anode ladder zoomed with a
    "scale zoomed in" note; the overpotential label fades out before the bar
    lifts.
  - 06: the voltameter at (−3.2, 0.45); the electron row and products laid out
    from fixed x positions.
  - 07: the volt stack at y −2.55; the thermoneutral side labels lifted.
  - 10: the law heading fades before its box arrives; the countdown at
    (0, −2.85).
  - 11: one step per screen with a results trail; `clear(scene, *row)` keeps
    the trail.
  - 12: the challenge and "same charge" chips at the top right.
  - 13: the "rough, branching" tag at (3.4, 3.35).
  - 14, 15, 16: fade-outs and fade-ins at the same place are sequenced.
- **Contract audit rewritten for Part 4.** It is no longer Part 3's: 30
  contracts on Part 4's props, and 19 broken props in `--negative`, all caught.
- **Leftover removed.** Part 3's spoken-number checker (`utils/conduct_data.py`)
  was deleted; nothing in Part 4 ran it.

## Per-scene review

| Scene | Length | Hero visual | Real example | Prediction | Layout | Notes |
|---|---|---|---|---|---|---|
| 01 Hook | 65.9 s | 3D bath, key turning copper; ×10⁹ surface | copper plating a key; water splitting; aluminium | (how many grams, without weighing?) | 0 issues | challenge 2.00 A × 20 min; "no new atoms" |
| 02 Backwards | 82.7 s | Daniell cell from Part 1 run backwards | Part 1's Daniell cell and its bulb | run it backwards? | 0 issues | supply 1.50 V labelled illustrative; ΔG = −nFE, ±212 kJ |
| 03 Inside | 71.9 s | cutaway cell, two traffic lanes | — | does an electron swim across? | 0 issues | the sign/name table: names fixed, signs flip |
| 04 Molten | 65.7 s | 3D lattice melting above 801 °C | the Downs cell | — | 0 issues | ×2, cancel 2e⁻ as moves; hazard note |
| 05 Competition | 74.7 s | molten vs brine cells; two ladders | chlor-alkali | sodium again? | 0 issues | "less negative wins"; O₂ push 0.6 V illustrative |
| 06 Water | 80.9 s | voltameter filling 2 : 1 | hydrogen fuel | which tube fills faster? | 0 issues | six beads regroup; molecule rows from column height |
| 07 Voltage | 78.1 s | the volt bill; catalyst lowers the hump | a real electrolyser | will it run at 1.23 V? | 0 issues | 474 kJ ÷ (4 × 96 485) ≈ 1.23 V; 1.83 V; 1.48 V |
| 08 Counting | 80.5 s | electron counter on a wire | a phone charging for an hour | (how many electrons?) | 0 issues | F = N_A e boxed; 3600 C ≈ 0.037 mol |
| 09 First law | 64.3 s | live tallies; the four-box chain | Faraday 1833 | — | 0 issues | m = MIt/(zF) after the chain; 100 % assumption chip |
| 10 Second law | 63.7 s | three cells in series, atom piles | the 1908 silver ampere | which gains most mass? | 0 issues | Al idealised, labelled; 107.9 / 31.8 / 9.0 g |
| 11 Answer | 66.9 s | step-by-step trail; the balance | the plating bath | (the answer) | 0 issues | **the central answer** (12:13); 0.790 g boxed; unrounded note |
| 12 Rate | 56.3 s | m–t lines at 1, 2, 4 A | a plating shop | 4 A: how long? (your turn) | 0 issues | 10 min and 40 min; same 2400 C |
| 13 Growth | 81.9 s | nucleating 3D surface with island count | lithium dendrites | — | 0 issues | 300 atoms each; d = m/(ρA) ≈ 17.6 µm ≈ ¼ hair |
| 14 Efficiency | 76.5 s | 10 × 10 charge grids | hard chrome | — | 0 issues | η_F 90 % → 0.711 g; 67 % energy efficiency |
| 15 Industry | 64.9 s | Hall–Héroult cell; the half-second can | tap, circuit board, refining, aluminium, hydrogen | — | 0 issues | 15 g can ≈ 160 000 C ≈ 0.5 s at 300 kA |
| 16 Insight | 71.1 s | synthesis cell; electron → key → smelter | — | (both questions ticked) | 0 issues | Part 5 tease; subscribe card |

Lengths are the 15 fps timing audit. The scene lengths derived from the
narration are about 0.5 s longer, because they include the closing transition.

## Validation (final run)

| Check | Result |
|---|---|
| `utils.electrolysis_models` | 44 checks, all OK |
| `utils.electrolysis_data` | 52 spoken numbers, 26 claims, all OK |
| `utils.visual_contract_audit` | 30 contracts, all OK |
| `utils.visual_contract_audit --negative` | 19 / 19 broken props caught |
| `utils.transform_cleanup_audit` | 3 cases, OK |
| `utils.narration_audit` | 2,436 words over 1155 s; 119–130 wpm per scene |
| `utils.timing_audit` (15 fps) | 16 / 16 OK |
| `utils.timing_audit --fps 30` | 16 / 16 OK |
| `utils.timing_audit --full` | FullVideo 1154.87 s rendered vs 1155 s planned, 0 stray mobjects — OK |
| `utils.layout_audit --motion --safe-area` | 16 / 16 scenes, 0 issues (scene 01 re-audited after its label change: 0 issues) |
| `python -m compileall -q .` | OK |
| native preview (scene 12, 480p15) | 56.80 s vs 56.8 s planned; frames at 0:18 (slope lines, rate box) and 0:44 (10 / 20 / 40 min on one level) checked by eye |

## Caveats

- The molecular pictures (the ×10⁹ surface, ion drift, nucleation, growth, the
  dendrite) are schematic and labelled. Ion speeds are slowed down and the
  electron counter is schematic.
- The supply voltage (1.50 V), oxygen's overpotential (0.60 V) and the cell
  losses (0.35 + 0.25 V) are illustrative, labelled on screen; real values
  depend on electrodes, current density and temperature.
- The Ag/Cu/Al series is a thought experiment: aluminium cannot be plated from
  water, and the scene says so.
- No narration has been recorded yet. `HOLD_SCALE = 0.62` is a guess until real
  audio is measured with `python main.py audio-check`.
