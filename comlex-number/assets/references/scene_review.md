# Complex Numbers Visualized — visual-first edition

Updated 11 December 2026 following the requested change for students who know
basic arithmetic. All **23 scenes** and the nine-chapter order remain. The
script contains **3,647 spoken words**, with a planned length of **1,660.4 seconds
(27:40)**, including visual holds and transitions.

The teaching sequence is **predict → watch → name the mathematics**. A viewer
can follow the main story through movement before reading trigonometric or
exponential notation. The masterplan PDF remains the original content reference;
the current presentation follows the user's request to reduce long derivations.

## What changed

- Scene 3 uses cancellation of opposite imaginary pieces instead of the Cardano
  formula and cubic expansion. Moving pieces travel in a separate row so they
  do not cross the real terms.
- Scene 8 asks for a prediction, checks the product in four cells, then shows the
  turn and stretch. The grid and geometric diagram occupy separate screens.
- Scene 10 makes division an undo action, verifies it by multiplying back, and
  keeps the conjugate calculation short. The divisor is explicitly nonzero.
- Scene 12 introduces heading with a sweep, then compares opposite rays with the
  same ratio. The calculator notation follows the picture.
- Scene 14 removes the decimal-angle calculation and keeps the two actions:
  stretch by √2, turn 45°.
- Scene 16 compares across/up with distance/heading before naming the projected
  components cosine and sine. The polar formula comes last.
- Scene 17 replaces the trig expansion with a 30° turn, another 60° turn and a
  stretch by 3. Lengths multiply, angles add, and the result is 6i.
- Scene 18 presents powers as repeated actions, with a circle, spiral and a
  prediction. The general trigonometric theorem is omitted.
- Scene 19 compares one approximation path at a time. Euler's notation follows
  the numerical experiment; the formal limit calculation is omitted.
- Scene 20 retains the 3D helix and its projections. Its ending animates the half
  turn to −1 and the +1 step back to zero, replacing the exponential product
  calculation. The earlier rotating arrow leaves before the addition arrow.
- Scene 21 uses 36%/64% probability bars for two illustrative quantum outcomes.
  The four applications appear one at a time, and the graphics explanation uses
  a plain-language action label.
- Scene 4 retains the requested **“why?”** caption and the narration promise to
  explain it in a few minutes.

## Every scene

| Scene | Current presentation and review |
| --- | --- |
| 01 | Opening arrow: stretch, flip, quarter turn. Existing uncluttered question retained. |
| 02 | Growing number line and the impossible real square. Existing staged examples retained. |
| 03 | One rule, two answers, cancellation puzzle, short square-root prediction. |
| 04 | Four-step cycle, remainder challenge, “why?” preview. |
| 05 | Across/up coordinates and the imaginary axis. Existing layout retained. |
| 06 | Four points and four quadrants. Existing separated labels retained. |
| 07 | Sliding arrows and the parallelogram. Existing geometric demonstration retained. |
| 08 | Predict a product; four cells; then a turn-and-stretch reveal. |
| 09 | Mirror reflection and the conjugate. Existing compact worked examples retained. |
| 10 | Undo a turn and stretch, multiply back, then confirm the calculation. |
| 11 | Modulus as distance and the circle of equal lengths. Existing diagram retained. |
| 12 | Heading, opposite-ray prediction, clockwise angle, zero without direction. |
| 13 | Quarter turn and a rigid shape. Existing visual explanation retained. |
| 14 | Scale, flip and complete the square; shorter product confirmation. |
| 15 | Separate angle and length controls. Existing interactive-looking dials retained. |
| 16 | Two routes to one destination; shadows; polar formula as a final label. |
| 17 | Two visible turns and one stretch replace the long symbolic proof. |
| 18 | Repeated actions create a circle and spiral; a six-step challenge ends the scene. |
| 19 | Four, eight, sixteen and sixty-four steps compared in sequence. |
| 20 | Circle, 3D helix, two waves, half turn and a step back to zero. |
| 21 | Circuit waves, signal synthesis, quantum probability bars and a sprite turn. |
| 22 | Existing two-page recap, followed by the opening quarter-turn question. |
| 23 | Existing clear closing card and quiet rotating-arrow background. |

## Script and render assets

`narration.py` is the spoken source; delivery cues remain in
`narration_delivery.py`. Clean and tagged scene scripts, per-beat text, full
scripts, cue sheets and the animation plan have been regenerated. YouTube
chapter and challenge timestamps follow the revised narration. Existing
recordings must be regenerated or checked against the new script.

## Validation and review artifacts

Logs and previews are saved in `output/review/2026-12-11-visual-first/`:

- All 23 scenes have final motion/safe-area layout checks with zero reported
  issues. Checks sample intermediate states as well as static compositions.
- Scene timing checked at 30 fps; revised scenes also checked at 15 fps.
- Continuous full-film construction at 30 fps checks chapter durations and
  cleanup between scenes without rendering every video frame.
- 114 mathematical model checks; 93 spoken values and 13 mathematical claims;
  177 visual contracts; 3 transform-cleanup cases; narration-window checks.
- Fresh storyboard frames for the eleven revised visual scenes, inspected by
  eye. Native animation excerpts cover cancellation, combined turns and the
  final half-turn/addition explanation. A native 2560 × 1440 still checks the
  quantum probability panel.

The first layout passes found grid-heading crowding and a crowded quantum
footer; both were corrected and checked again. A visual inspection also found
crossing terms in cancellation, corrected before the native excerpt was made.
Final validation uses the later result for any scene checked more than once;
`validation.json` records that aggregation and the source hashes.

These checks complement visual inspection; sampled states cannot guarantee
that every possible frame is perfect. No full-film raster render or voiced
synchronization review has been performed. Before the final release, record the
updated narration, run `python main.py audio-check`, and render the full film.
