# Thermodynamics, Part 3 — scene review, 19 December 2026

This is the first edition. I reviewed:
- the brief (*Thermodynamics Part 3: Entropy — Why Nature Chooses a
  Direction*, 12 scenes);
- all 16 scene compositions;
- the full narration.

I looked at each storyboard twice:
- as a viewer who dislikes science, with the sound off: is one thing moving
  that tells the story?
- as a student: is it readable on a phone, does each formula come after its
  picture, are old panels gone before new ones arrive, and does every arrow,
  bar and sign go the way the thermodynamics says?

The plan is **16 scenes, 2,266 words, 1,071.8 seconds (17:51)**, about 127
words per finished minute. The coffee is answered in scene 09 (08:53), and
the central question in scene 12 at 12:54 (≈ 72 %).

## What changed during the review

- **Contact sheets caught what the audits could not:**
  - 09: the "favourable"/fraction labels sat on top of the bars; each
    fraction now sits beside its bar, and its value at the bar's end. The
    fridge labels were italic maths text; they are plain text now.
  - 10: the crystal turned edge-on (yaw ≈ π/2) and looked like flat columns;
    its yaw now stays diagonal throughout.
  - 13: a 2 × 2 grid of sign cases was too crowded; it became four columns.
  - 14: the Gibbs valley's axis was drawn above the curve (every G is
    negative); G is now drawn relative to a floor below the minimum.
  - 15: a straight "favourable" arrow cut through the mountain; it is now a
    vertical drop inside the graphite valley from a dashed diamond-level line.
  - 16: the four example tiles became one larger row.
- **Layout audit (mid-motion):** boxes that moved while other panels faded
  in the same play (11, 14) were split into fade, then move. A faded axis
  label returned during `FadeOut(axes)` in 12; it is now detached from the
  axes. Labels were respaced in 03, 08, 09, 10, 12, 13 and 16.
- **Padding:** scene 08 had 6.2 s of frozen remainder; its holds were
  lengthened and `finish()` gained a closing motion.
- **Contracts:** the "glass is whole" contract now uses the model's flared
  radius; the floor contract carries a stated 10⁻⁴ (sub-pixel) tolerance for
  interpolated shard rotations.
- **Model ticks:** the absolute-entropy plot's 273/373 ticks are computed
  from the model rather than typed.

## Scene by scene

| Scene | Length | Hero visual | Real example | Prediction | Check |
|---|---|---|---|---|---|
| 01 The film that runs backwards | 59.0 s | 3D glass shatters, then reassembles in reverse | falling glass; cooling coffee | — (the question) | energy balances both ways; glass whole at t = 0 |
| 02 Energy alone can't decide | 65.4 s | 3D ice cube melting on a plate | ice in a warm room; cold pack | will it melt? | +6.01 kJ/mol |
| 03 Counting arrangements | 57.8 s | 16 arrangements sort into 1-4-6-4-1 | two halves of a box | which split wins? | binomial counts |
| 04 A hundred molecules | 53.7 s | share bars narrowing for 4, 20, 100 | a mole of gas | — | 1.27 × 10³⁰; 7.9 × 10⁻³¹ |
| 05 The gas spreads itself | 58.5 s | 3D gas box: spread, then exact reversal | a gas filling a room | — | reversal error ≈ 4 × 10⁻¹⁶ |
| 06 Macrostates and microstates | 60.2 s | microstates of 3 left / 1 right | — | — | S = k_B ln Ω; k_B value |
| 07 Why a logarithm? | 56.4 s | 10 × 20 grid; ln bars end to end | expanding gas, warming, melting | — | ln 200 = ln 10 + ln 20 |
| 08 The second law | 70.5 s | 3D freezer: water locks into a lattice | freezer; fridge; living cell | does freezing break the law? | −22.0 + 22.8 = +0.8; bar signs |
| 09 Why heat flows hot to cold | 80.3 s | 3D reservoirs with heat packets | coffee; fridge | predict the total | +0.5; reversed −0.5 red |
| 10 The third law | 67.2 s | 3D crystal cooling to 0 K | a perfect crystal; water | — | jiggle > 0 at 0 K; S(T) jumps |
| 11 Gibbs energy | 71.4 s | the total bar flips × (−T) into ΔG | ice in a +10 °C room | — | +22.0 − 21.2; −220 J |
| 12 Temperature decides | 88.2 s | race plot ΔH vs TΔS + melting cube | ice at ±10 °C | at −10 °C, does it melt? | ±220 J; crossing at 273.15 K |
| 13 Four cases, and your turn | 83.7 s | four ΔG(T) lines, one at a time | H₂O₂, ozone, melting, freezing; lime kiln | the kiln challenge | signs match; 1112.5 → 1100 K |
| 14 Why reactions stop | 79.1 s | Gibbs valley driven by a 3D box of flipping molecules | — | — | bottom at ξ = 0.909; K = 10 |
| 15 Possible is not fast | 52.3 s | 3D energy landscape with an enormous pass | a diamond ring | why doesn't it crumble? | graphite deeper; ball on surface |
| 16 The arrow of time | 68.1 s | four examples replayed; boxes along the arrow | glass, coffee, ice, gas | — | synthesis from the model |

## Validation

`python main.py check` (19 December, exit 0):

| Check | Result |
|---|---|
| `utils.math_utils` | passed |
| `utils.entropy_models` | 55/55 checks |
| `utils.entropy_data` | 50 spoken numbers, 25 claims, no digits in the narration |
| `utils.visual_contract_audit` | 39 contracts; `--negative` 7/7 broken props caught |
| `utils.transform_cleanup_audit` | 3 cases OK |
| `utils.narration_audit` | 2,266 words, every beat speakable (fastest beat ≤ 2.38 w/s) |
| `utils.timing_audit` (15 fps and 30 fps) | all 16 scenes OK, total 1072 s |
| `utils.timing_audit --full` | FullVideo 1071.80 s vs 1072 s planned, 0 stray mobjects |
| `utils.layout_audit --motion --safe-area` | 0 issues in all 16 scenes |

- `python -m compileall -q .`: clean.
- `main.py list` and `main.py chapters`: 16 scenes and 12 chapters.
- `main.py export --beats`: every delivery anchor found exactly once.
- Native preview, `main.py preview 12` (854 × 480, 15 fps): 88.198 s against
  88.2 s planned. Frames at 40 s (the race plot at −10 °C, ΔG ≈ +220, "ice
  stays ice") and 66 s (T = 6010/22 ≈ 273 K, the puddle, "0 °C the melting
  point") read cleanly.

Not done: a full-film render, audio recording and sync, and a git commit.

## Visual and narration revision

The revised lesson has 16 scenes, 2,266 words and 1,071.8 seconds of planned
runtime (17:52). The chapter offsets and beat times are preserved.

- Scene 01 uses the same clock for the glass and the camera through the fall
  and reversal. The rim catches light and the floor glows briefly at impact.
- The shared 3D ice prop has a more distinct plate and puddle. The liquid
  spreads and the cube fades at the end of the same melt animation.
- Scene 07 uses three 3D chambers. The partition lifts before the gas can
  fill its chamber, warming raises molecular speed, and melting loosens a
  lattice into a liquid.
- Scene 11 clears the entropy bars before the Gibbs energy bar changes units.
  Scene 14 gives the equations and the Gibbs valley separate zones.
- The narration identifies the conditions for the heat and Gibbs relations,
  describes the reverse gas expansion as overwhelmingly unlikely, and
  explains that absolute entropy uses reversible heat divided by temperature.

Representative shots were reviewed across all 16 scenes. Updated visual
scenes passed the sampled motion and safe-area checks, and scenes affected by
layout or narration changes passed the 30 fps timing audit. The 55 model
checks, 39 visual contracts and narration checks passed. The preview sheet
and two silent rendered excerpts are in `output/review/2026-12-19-entropy`.
Voice recording and the full-film render remain pending.

The physics review used [IUPAC’s definition of entropy](https://goldbook.iupac.org/terms/view/E02149),
[OpenStax on entropy and reversible heat](https://openstax.org/books/chemistry-2e/pages/16-2-entropy),
and [OpenStax on Gibbs energy](https://openstax.org/books/chemistry-2e/pages/16-4-free-energy).
