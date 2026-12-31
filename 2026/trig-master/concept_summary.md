# Concept Summary — Trigonometry, The Complete Master Class

## Central question

**How did a turn become a wave?** The 3D laboratory rotor in scene 01 records its marker's height on a glass
panel, drawing a sine curve. Before the welcome, a 3D pendulum illustrates approximately
sinusoidal small-angle motion, and a 3D heart with an ECG monitor introduces a more
complex repeating signal. The rest of the lesson explains why, then uses the same turning point
to solve equations, prove identities, solve triangles and describe sound.

## The one idea

Trigonometry is rotation seen through projections.

1. An angle measures a turn. A radian measures it with the circle's own
   radius: π rad = 180°, and arc length is l = rθ.
2. A point on a circle of radius r has coordinates (r cos θ, r sin θ). Its
   projections form a right triangle, and similar triangles make the side
   ratios depend only on θ.
3. On the unit circle the ratios *are* coordinates, so they extend to any
   angle. Reflections carry the first-quadrant values into every quadrant
   (the allied angles), and the quadrant fixes the sign (ASTC).
4. Recording the height through angle or time draws the sine wave. tan, cot,
   sec and cosec follow, with their own periods, asymptotes and forbidden
   bands.
5. Running the projection backward gives the inverse functions. A principal
   range makes them single-valued, and the general solution restores every
   angle: x = nπ + (−1)ⁿα, 2nπ ± α, or nπ + α.
6. Identities are the geometry of distance, reflection and composed
   rotations. They turn special angles into new exact values. They turn
   a sin x + b cos x into a single wave R sin(x + α) with R = √(a² + b²), and a
   sum of two tones into a product: beats.
7. An altitude extends right-triangle reasoning to every triangle (laws of
   sines and cosines). Many rotations together build any periodic signal
   (Fourier). A rotation is a complex exponential (Euler).

## Learning outcomes (Class 11–12)

After the lesson a student can:

- convert between degrees and radians and use l = rθ;
- state all six functions and their exact values at 0°, 30°, 45°, 60°, 90°;
- evaluate any allied angle by reflection and quadrant sign;
- sketch all six graphs with period, domain and range;
- find principal values, and avoid the sin⁻¹(sin x) trap;
- write the general solution of sin, cos and tan equations, and reject
  impossible roots such as sin x = 2;
- expand sin(A ± B), cos(A ± B), tan(A ± B), the double and triple angles,
  and sum-to-product;
- find the maximum and minimum of a sin x + b cos x;
- solve a triangle given two sides and the included angle, and check the
  result;
- explain beats, Fourier components and Euler's formula as rotations.

## On-screen values (all from `utils/trig_models.py`)

| Scene | Worked example | Result on screen |
|---|---|---|
| 03 | 40°20′ in radians | 121π/540 ≈ 0.704 rad |
| 03 | 6 rad in degrees | ≈ 343.8° |
| 03 | 1.5 cm hand, 40 minutes (240° = 4π/3) | l = 2π ≈ 6.28 cm (not 360 cm) |
| 09 | cos 210° | −√3/2 |
| 09 | sin 765° = sin(2 × 360° + 45°) | √2/2 |
| 11 | tangent-line construction at 50° | height tan 50° |
| 14 | sin⁻¹(−½) | −π/6 (not 7π/6) |
| 14 | cos⁻¹(−½) | 2π/3 = π − π/3 |
| 14 | sin⁻¹(sin 3π/5) | 2π/5 (3π/5 is outside the range) |
| 15 | sin x = ½ | nπ + (−1)ⁿ π/6 |
| 15 | 2cos²x + 3 sin x = 0 → 2sin²x − 3 sin x − 2 = 0 | sin x = −½ (sin x = 2 rejected) → nπ + (−1)ⁿ(−π/6) |
| 17 | sin 90° vs sin 30° + sin 60° | 1 vs ≈ 1.366 |
| 17 | sin 15° = sin(45° − 30°) | (√6 − √2)/4 ≈ 0.2588 (15° ≈ 0.262 rad) |
| 17 | tan 15° | 2 − √3 |
| 17 | sin 3x, checked at 30° | 3 sin x − 4 sin³x; 3·½ − 4·⅛ = 1 |
| 18 | max of 3 sin x + 4 cos x | 5 (not 7); α ≈ 53.13°, maximum at x ≈ 36.87°, minimum −5 |
| 20 | b = 5, c = 8, A = 60° | a = 7, sin B ≈ 0.619, B ≈ 38.2°, C ≈ 81.8°, area 10√3 ≈ 17.3 |
| 22 | 440 Hz and 442 Hz | 441 Hz tone, 2 beats per second |
| 04–08, 10, 12–13, 16, 19, 21, 23–24 | published course | 3-4-5 triangle, special-angle table, arcsin ½ = 30°, harmonics 1, 2, 3, 5, e^{iπ} + 1 = 0 |

`python -m utils.trig_models` runs 103 checks. `python -m utils.trig_data`
checks 71 spoken numbers and 18 claims. `python -m utils.visual_contract_audit`
runs 404 checks on the drawings.

## Accuracy boundaries

- Special-angle values come from the 45–45–90 and 30–60–90 triangles.
- Inverse functions return principal values. Complete equations need the
  general solution (scene 15).
- The law of sines in the SSA case can give zero, one or two triangles.
  Scene 20 avoids the ambiguity by starting from SAS, then explains why B
  must be acute (b < a).
- Scene 22's waves are slowed copies (10 and 12 cycles per second). They keep
  the real 2 Hz difference, so the beat rate shown is the real one.
- The Fourier square wave is a partial sum; its overshoot near the jumps is
  Gibbs behaviour.
- The film does not claim that every wave is literally circular motion. A
  uniformly rotating point projects to a sinusoid, and sinusoids are the
  building blocks of signals.
- Euler's formula is presented geometrically; the power-series proof is out
  of scope.
- This is a conceptual lesson with selected worked examples, not every
  textbook exercise.

## Sources

- NCERT Mathematics, Class XI, Chapter 3 *Trigonometric Functions*: radian
  measure, signs, allied angles, graphs, compound angles, general solutions.
- NCERT Mathematics, Class XII Part I, Chapter 2 *Inverse Trigonometric
  Functions*: principal value branches, graphs as reflections in y = x.
- S. L. Loney, *Plane Trigonometry*, Part I: a sin x + b cos x, solution of
  triangles.
- OpenStax, *Algebra and Trigonometry 2e*, Chapters 7–10: unit circle,
  identities, laws of sines and cosines.
- The published two-part course's concept summary is kept in
  [assets/references/concept_summary.md](assets/references/concept_summary.md).
