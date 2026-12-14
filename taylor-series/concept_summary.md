# Taylor Series — teaching guide

**Central question:** how much of the future is hidden inside a single instant?

The lesson has 22 scenes in seven chapters and runs 20:59. Scene 02 introduces a derivative as a measure of change, so a viewer with
basic algebra can follow the main story through a ship's guesses peeling off its orbit,
a polynomial wrapping a wave, towers rising out of a plane. Every formula
arrives after its picture, as the picture's name.

## The story students follow

1. **One instant holds layers.** A ship loses its sensors. It still knows
   where it is, its velocity, how the velocity changes (acceleration) and how
   that changes (jerk). The velocity is perpendicular to the radius and the
   acceleration points at the planet. The Class 11 formula
   x = x₀ + v₀t + ½a₀t² is the start of a Taylor series.
2. **Each layer predicts further.** Ghost paths built from 1, 2, 3 and 4
   layers peel off the orbit. After about a sixth of an orbit they miss by
   96 %, 49 %, 16 % and 4 % of the radius.
3. **Build a curve from knobs.** Near 0, eˣ is matched by a polynomial whose
   knobs are set one at a time. The constant matches the height (1). The x
   knob matches the slope, giving the tangent 1 + x.
4. **Bending needs factorials.** x² bends at 2, so matching a bend of 1 needs
   ½. x³ "falls" through 3 · 2 · 1 = 6, so it needs ⅙. That gives the recipe
   cₙ = f⁽ⁿ⁾(0)/n!.
5. **The recipe works.** P0…P6 hug eˣ, and the sums at 1 climb 2, 2.5, 2.67,
   2.708 towards e ≈ 2.718. The viewer predicts the x⁴ term (1/24) before it
   arrives.
6. **Factorials are geometry.** ½ is the triangle under a v–t line: 9 m, not
   the 18 m rectangle. The ⅙ is one of the 3! = 6 orders of three moments,
   which cut a cube into six equal tetrahedra. Seeded random points agree:
   202 of 400 pairs are in order, and 99 of 600 triples fall in one piece.
   The pattern is 1, ½, ⅙, 1/24, …, 1/n!.
7. **Anchor anywhere.** Taylor's polynomial at a matches height, slope and bend
   there; with a = 0 it is called the Maclaurin polynomial. Letting N → ∞ gives
   the Taylor series, and asks: does it equal f?
8. **A polynomial learns to wave.** sin's derivatives go round a dial: sin →
   cos → −sin → −cos. At 0 the dial reads 0, 1, 0, −1, so only odd powers
   survive, with alternating signs. Adding terms brings a wider stretch of the wave into view. For any
   fixed x, enough terms get as close as we like; the same holds for cos and
   eˣ. The ship's orbit was a cosine series across and a sine series up.
9. **The calculator's secret.** Four terms give sin 0.5 = 0.4794255, seven
   correct decimals, with an error of about five billionths. Real calculators may use tuned polynomials or other algorithms;
   the four-term calculation demonstrates the idea. Madhava of Kerala found these series around 1400, about
   three centuries before Brook Taylor (1715).
10. **An invisible wall.** 1/(1 + x²) is smooth along the real line. Yet its series
    1 − x² + x⁴ − … settles only for |x| < 1, flies away outside, and flips
    1, 0, 1, 0 at x = 1.
11. **Towers in the complex plane (the answer).** The size of the function over
    the complex plane has two towers, at ±i, where 1 + z² = 0. Both are one
    unit from 0. The largest circle that avoids them is the disc of
    convergence, and R = 1. The wall on the real line is the disc's shadow.
    For this analytic curve, the nearest complex singularities set the radius
    of this one series. This does not guarantee a physical forecast from a
    finite set of readings.
12. **Move the anchor (challenge).** Around x = 1, both towers are √2 ≈ 1.41
    away, so the series works from about −0.41 to 2.41. eˣ, sin and cos have
    no towers, so R = ∞.
13. **Smooth is not enough.** e^(−1/x²) is so flat at 0 that its value at 0.1
    has 43 zeros after the decimal point. Every derivative at 0 is 0, so its
    series is the zero line, yet the function is positive away from 0.
    Functions that equal their series near every point are *analytic*.
14. **Why bridges have gaps.** A 100 m steel bridge warmed by 30 °C grows by
    about 3.6 cm. At the bottom of two atoms' energy curve, the slope term is
    zero, so the first term that counts is the square term: a perfect spring.
    A spring swings symmetrically, so its average separation doesn't change.
15. **The lopsided bond.** The real well is steep when squeezed and gentle when
    stretched; the cubic term is that tilt. Heated atoms swing further out
    than in, the average moves outward, and hotter moves it further. Over
    billions of bonds, the bridge grows. This is a simple model; real
    materials have other effects, and a few shrink.
16. **How AI takes a step.** Training lowers a loss. In the fog, the optimizer
    knows only where it is and the slope there. First-order Taylor gives
    gradient descent, shown as a small downhill step. The learning rate can overshoot (zigzag)
    or crawl.
17. **Newton jumps into the bowl.** Second-order Taylor models the loss as a
    bowl, and the jump goes to its bottom. The rule is shown in words. That takes one jump
    on an exact bowl and a few on a curved loss. With a billion parameters the
    bends fill a 10⁹ × 10⁹ = 10¹⁸ table, so large networks use clever
    first-order methods such as AdamW.
18. **Synthesis.** Learn the present, build a simple local model, take the next
    step. The Taylor series shows how far the present can take us.

## Presentation rules

- Every idea runs predict → watch → name. Predictions get a countdown or a
  hold (scenes 03, 06, 11, 15, 17).
- At most one algebra block is on screen, with at most three lines. A
  calculation and its diagram get separate screens.
- Each chapter has one real example and one hero visual:

  | Chapter | Real example | Hero visual |
  |---|---|---|
  | 1 | spaceship navigation | the live orbit with peeling ghosts |
  | 2 | eˣ, growth | the polynomial hugging the curve |
  | 3 | a car's distance | the 3D cube in six pieces |
  | 4 | the pocket calculator, Kerala history | the wave being wrapped |
  | 5 | the "innocent" bell | the 3D towers |
  | 6 | bridges, atoms, AI training | the oscillating bond with its moving average; the foggy loss landscape |
  | 7 | the ship again | its layers peeling off, then the green prediction riding the orbit |

- Colour stands for a quantity: white for the truth; teal, gold, orange and
  purple for layers 0–3; green for a better approximation; cyan for the
  anchor; rose for factorials; red for a miss, wall or pole; coral for energy;
  blue for loss.
- Illustrative and slowed pictures are labelled on screen, and old labels leave
  before new ones arrive. Headings fade after about three seconds.

## Mathematical checks

- `utils/taylor_models.py` supplies every number. Its `verify()` runs 94
  checks against textbook results and the brief's answers. They include:
  - the orbit's derivatives;
  - eˣ's sums;
  - the six equal tetrahedra;
  - sin 0.5;
  - R = 1 and √2 from the poles, confirmed by a root test on the computed
    coefficients;
  - 43 zeros;
  - 3.6 cm;
  - the closed-form Morse averages against numerical averages;
  - Newton's convergence;
  - 10¹⁸.
- `utils/taylor_data.py` rebuilds 66 spoken numbers in words and finds each one
  in its scene's narration. It also checks 19 claims, such as "each term wraps
  one more hump", "the sums at 1 flip" and "hotter shifts further".
- `utils/visual_contract_audit.py` checks 138 contracts between the model and
  the drawing functions. A broken parabola or a broken zigzag makes it fail.

## What the brief had that the film omits or converts

The blueprint remains in `assets/references/Taylor_Series_Video_Blueprint.pdf`.

**Converted:**
- Derivative-matching algebra became knobs and falling powers.
- Iterated integrals became areas, volumes and random orderings.
- The ratio and root tests became the bell experiment and the complex towers.
- The Morse expansion became one confirming line plus the tilted curve.
- The Newton derivation became the bowl jump.
- The Hessian discussion became one number and a sentence.

**Omitted:**
- Lagrange and integral remainder bounds and their proofs;
- formal convergence tests on screen;
- uniform convergence;
- the proof that the radius equals the distance to the nearest singularity;
- multivariable Taylor expansions;
- error analysis of floating-point evaluation.

## References

- NCERT Mathematics Class XII, Chapter 5 (continuity and differentiability),
  for the prerequisites.
- J. Stewart, *Calculus*, §11.10–11.11.
- T. Needham, *Visual Complex Analysis*, on singularities and the disc of
  convergence.
- C. Kittel, *Introduction to Solid State Physics*, on anharmonicity and thermal
  expansion.
- J. Nocedal and S. Wright, *Numerical Optimization*, on gradient descent and
  Newton's method.
- B. Taylor, *Methodus Incrementorum Directa et Inversa* (1715).
- K. Plofker, *Mathematics in India* (Princeton, 2009), on Madhava and the
  Kerala school.

## Accessibility review — 13 December 2026

Scene 06 leads with the recipe in words. Scene 10 keeps the moving anchor
but replaces sigma notation with three short steps. Scenes 19–20 let the
downhill motion and local bowl explain the algorithms. Scene 21 uses two
pages of three ideas. The 22 scenes and existing geometric demonstrations
remain. The opening circular orbit explicitly assumes steady motion;
new forces would change its forecast.
