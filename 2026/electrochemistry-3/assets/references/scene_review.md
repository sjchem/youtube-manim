# Scene review — Electrochemistry, Part 3 (22 December 2026)

This is the first full build: 16 scenes, 19:52, 2,558 words (about 129 wpm).
Every scene was audited right after it was written: timing at 15 fps, layout
during motion with the safe area, a storyboard every 3 plays and a 4-column
contact sheet. Each sheet was viewed twice: first as a viewer who dislikes
maths, with the sound off, then as a student.

## What changed during the build

- **Props that are moved must follow their box.** `SwarmPanel` placed its ions
  from a stored corner and unit. When scene 03 shrank the panel to the top, the
  ions spilled out of it. The panel now recomputes its unit and corner from the
  box every frame. `field_arrows` are re-laid with `put_start_and_end_on` from
  the box (with a scale-aware margin). `PopulationGrid` reads an anchor `Dot`
  instead of a stored centre, so the acetic grid in scene 12 now moves when it
  is moved. The contract audit checks the swarm after a shrink, and
  `--negative` checks the old bug.
- **Invisible axis labels.** `FadeIn(axes)` together with `FadeIn(axes.labels)`
  in one play left the labels invisible: the second FadeIn captured its target
  after the first had already faded them. Only the parent is faded now (scenes
  04, 13).
- **A `clear()` that killed the clock.** In scene 16, `clear(scene)` dropped
  the updater of the dt-driven clock, which froze the plating timer, the
  growing coat and the fuel-cell protons. Beats 2, 3 and 5 now call
  `clear(scene, clock, …)`.
- **Live readouts.** The hair timer and distance (04) and the ohm readout (07)
  are `DecimalNumber`s that are re-arranged inside the parent row's updater,
  because parent updaters run before the children's. They also set
  `group_with_commas=False` ("1420", not "1,420").
- **Ion names in TeX.** Lato draws sub- and superscripts badly, so ion names
  on tiles and labels use `chem()` (`ION_TEX`). Long names fall back to the
  small font, or sit above narrow tiles (14).
- **Li⁺ recoloured orange** (`#FB923C`). It was green like K⁺, so the race in
  scene 05 could not be read with the sound off.
- **Honest moving size.** Stokes' law gives K⁺ a moving radius (125 pm)
  *smaller* than its bare radius (138 pm), which is unphysical. Scene 05 now
  shows the moving sizes as relative water spheres, "lithium moves like a ball
  1.9 × wider", labelled "relative, estimated from mobility (Stokes' law)",
  and gives no picometre values.
- **Relay model.** The hopping proton used to teleport between oxygens. Each
  forward hydrogen now crosses its own hydrogen bond, so every proton moves
  once, a short hop, and the contract audit checks it. The relay's "+" mark
  was drawn in the background colour and is now hydronium green.
- **Model additions.** `DriftSpeed.v_at`, the `METAL` / `SOLUTION` swarms for
  scene 04 (electrons against the field; cations with, anions against), and
  `Column.conc`. `Swarm.mean_shift` now handles a swarm with only one sign.
  The model checks went from 71 to 75.
- **Layout fixes**, all re-audited to 0 issues:
  - 03: the panel shrinks to (0, 1.6) at 0.72; rows sit below it.
  - 05: the size pair and the factor chips.
  - 06: the Na⁺ lane moved to y −1.8.
  - 08: the R labels, the brace and two-line chips at y −2.85.
  - 09: the fringe view, the boxed results and the ladder markers.
  - 11: the tank at y −0.15; the +9.6 % chip; the inline working line.
  - 12: the legend at the top; the bars; the vinegar bottle.
  - 13: the plot at (−1.6, 0.35); the prediction; the closing line.
  - 14: tile rows, right-aligned labels, signs at x −6.75.
  - 15: the given block and the chain of chips.
  - 16: the cards, the formula, the bars and the recap.
- **Padding.** Long static `finish()` tails in scenes 09 and 14 got a `fill`
  (an Indicate or a slow drift), so something moves to the last frame.
- **Contract audit rewritten for Part 3.** It is no longer Part 2's: 46
  contracts on Part 3's props, and 14 broken props in `--negative`, all
  caught. `main.py check` now runs `--negative` too.

## Per-scene review

| Scene | Length | Hero visual | Real example | Prediction | Layout | Notes |
|---|---|---|---|---|---|---|
| 01 Glasses | 67.7 s | three 3D glasses, log dials | table salt, sugar, ultrapure water | which will conduct? | 0 issues | dials are qualitative, as the brief asks; κ↓ / Λm↑ bars unlabelled until scene 11 |
| 02 Carriers | 92.7 s | 3D salt crystal losing hydrated ions | copper wire; sugar | (in water: what moves?) | 0 issues | "schematic · not to scale"; separation, not creation, of ions |
| 03 Drift | 73.3 s | seeded walk that starts to drift | — | which way will the ions go? | 0 issues | tracer tangle, F = qE; I = I₊ + I₋ |
| 04 Mobility | 65.1 s | real-time hair crossing at 7.6 µm/s | a human hair (illustrative); copper wire | — | 0 issues | v = u\|E\| named after the doubling |
| 05 Baggage | 59.1 s | Li⁺ / K⁺ race with shells | lithium vs potassium | lithium is smaller: which is faster? | 0 issues | moving sizes relative only (see above) |
| 06 Relay | 64.1 s | six-water proton relay | — | (how?) | 0 issues | each proton one short hop; Grotthuss 1806 |
| 07 Resistance | 70.4 s | 3D column with sliding length and area | 0.010 M KCl | twice as long: R = ? | 0 issues | 710 → 1420 → 355 Ω, live |
| 08 Conductivity | 47.3 s | three columns, one κ | — | (how easily?) | 0 issues | two equation lines; brace gathers the boxes |
| 09 Measure | 96.7 s | 3D probe; DC vs AC panels | water plants, seawater, drinking water | — | 0 issues | 1.00 cm⁻¹ and 2.00 mS/cm boxed; ≈ 2 % per °C |
| 10 Per mole | 75.7 s | litre cube splitting into 1000 cm³ | — | — | 0 issues | the forgotten-1000 trap |
| 11 Paradox | 88.9 s | widening tank, fixed window | 0.10 / 0.010 M KCl standards | κ? Λm? | 0 issues | **the central answer** (11:57) |
| 12 Weak | 81.9 s | churning 200-molecule grid | vinegar, 0.83 M, ≈ 1 in 200 | α up, down, or the same? | 0 issues | α rises while cα falls |
| 13 Curves | 74.3 s | Λm vs √c plot with extrapolation | — | a line we can follow to zero? | 0 issues | labelled limiting law; ring at 390.7 |
| 14 Kohlrausch | 71.1 s | cancelling λ° tiles | — | — | 0 issues | 426.2 + 91.0 − 126.5 ≈ 390.7 boxed |
| 15 Alpha | 71.6 s | grid lighting 25 of 200 | — | (how many have split?) | 0 issues | α ≈ 0.125, Ka ≈ 1.8 × 10⁻⁵ boxed; 49.0 labelled illustrative |
| 16 Matters | 82.7 s | three live cards; plating electrode | batteries, water plant, fuel cell, nerve | (how much metal?) | 0 issues | κ = FΣ\|z\|uc, 1.50 vs 1.408 (+6 %); Part 4 tease |

Lengths are the 15 fps timing audit. The scene lengths derived from the
narration are 0.4–0.6 s longer, because they include the closing transition.

## Validation (final run)

| Check | Result |
|---|---|
| `utils.conduct_models` | 75 checks, all OK |
| `utils.conduct_data` | 53 spoken numbers, 33 claims, all OK |
| `utils.visual_contract_audit` | 46 contracts, all OK |
| `utils.visual_contract_audit --negative` | 14 / 14 broken props caught |
| `utils.transform_cleanup_audit` | 3 cases, OK |
| `utils.narration_audit` | 2,558 words over 1192 s; 122–134 wpm per scene |
| `utils.timing_audit` (15 fps) | 16 / 16 OK |
| `utils.timing_audit --fps 30` | 16 / 16 OK |
| `utils.timing_audit --full` | FullVideo 1191.93 s rendered vs 1192 s planned, 0 stray mobjects — OK |
| `utils.layout_audit --motion --safe-area` | 16 / 16 scenes, 0 issues |
| `python -m compileall -q .` | OK |
| native preview (scene 11, 480p15) | 89.46 s vs 89.5 s planned; frames at 0:40 (κ bars, −89 %) and 1:06 (ion atmosphere) checked by eye |

## Caveats

- The molecular pictures (counts, shells, walk speeds, the relay chain) are
  schematic and labelled. The swarm's drift is exaggerated: real thermal speed
  is about a million times the drift.
- The worked α example uses the brief's illustrative 49.0 S cm²/mol, labelled
  "measured (illustrative)".
- Tables differ in the last digit (NCERT 425.9 vs the brief's 426.2 for HCl).
  The film uses the brief's values.
- No narration has been recorded yet. `HOLD_SCALE = 0.58` is a guess until real
  audio is measured with `python main.py audio-check`.
