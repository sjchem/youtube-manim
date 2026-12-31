# Fourier Series — teaching guide

*Visualized Mathematics* · Data Alchemist · 18:11, 16 scenes,
2,193 words. It follows the Complex Numbers and Taylor Series lessons:
scene 02 recalls Taylor (one instant), and scene 12 reuses z = x + iy.

## The central question

> **Can we find the simple motions hiding inside a complicated pattern, and
> then use them to rebuild it?**

The film opens with a sound built from three tones (1×, 3× and 5× a 220 Hz
note, sizes 1, ⅓, ⅕) and asks whether it can be taken apart again. The answer
comes in two steps:

- **06:52 (scene 07).** Lock and average recovers the hidden ⅓ clock
  exactly.
- **14:21 (scene 13).** A boxed "Yes": lock + average finds the clocks, and
  adding them back rebuilds the pattern. It is shown over the sound, the
  square wave and a drawing.

Scene 16 X-rays the opening sound in 3D and plays each hidden layer.

The three opening sizes are also the first terms of the square-wave recipe.
Scene 10 continues them (1, ⅓, ⅕, ⅐, …), so the mystery sound and the
square wave are the same story.

## The story students follow

1. **A sound is a sum** (01). Three steady tones add, point by point, into
   one tangled wave. Can we reverse it?
2. **Fourier's claim** (02). In 1807, studying heat, Fourier claimed that
   almost any repeating pattern is a sum of simple waves. A sawtooth is built
   from smooth waves, and his contemporaries doubted it. Taylor reads one
   instant; Fourier reads a whole cycle.
3. **A clock makes a sine wave** (03). A turning arrow's height is a sine
   wave. In 3D the arrow traces a spring through time, which looks like the
   sine from the side. The London Eye is a real example (radius 60 m, one
   turn in about 30 min). The clock has three settings: size = amplitude,
   speed = frequency (pitch), starting angle = phase.
4. **Clocks on clocks** (04). Clocks placed tip to tail add their waves:
   *superposition*. The 1×, 3×, 5× chain draws the opening sound. A flute and
   a clarinet play the same note with different harmonic recipes
   (illustrative).
5. **Freezing a fan** (05). A strobe at the fan's rate freezes it, and a
   slightly slower strobe makes it creep. A camera turning with the fan sees
   it stand still: a *rotating frame*.
6. **The frequency lock** (06). Watch the chain through a camera turning m
   times per cycle. The clock with speed m freezes. Students predict the
   result at m = 2: nothing freezes, because there is no 2× clock.
7. **Average away the rest** (07). Take 24 evenly spaced snapshots. A
   spinning clock's snapshots surround the centre and average to zero. The
   frozen clock survives: the average lands on its tip, size ⅓ at angle 0. At
   m = 2 the average is the centre.
8. **Waves are arrows** (08). Projecting the arrow (3, 2) onto "across"
   gives 3; across and up are perpendicular. For waves, "multiply point by
   point, then average" is the projection:
   - 1× · 3× averages to 0 (perpendicular);
   - a wave times itself averages to ½;
   - the sound against 2× gives 0, and against 3× gives ⅙ = ½ × ⅓.
9. **The two equations** (09). c_n = (1/T)∫₀ᵀ f(t)e^{−inω₀t}dt is the
   machine, labelled piece by piece: the pattern, the backwards-turning
   camera, the average. c_n *is* a clock, whose length is the size and whose
   angle is the starting angle.
   - f(t) = Σ c_n e^{inω₀t} rebuilds the pattern (under mild conditions).
   - Mirror pairs turning opposite ways cancel sideways, which gives the
     a_n, b_n form. For b_n: multiply by the matching sine, average, double.
   - On the mystery sound, b₁…b₅ = 1, 0, ⅓, 0, ⅕.
   - A radio tuning to one station is the related idea.
10. **Building a square wave** (10). Students predict whether smooth waves
    can make a jump. Watch 1, 5, 20 and 100 odd harmonics build a square of
    height π/4. At the jump every sine is 0, so the sum sits on the
    midpoint. The challenge at t = ¼ gives 1 − ⅓ + ⅕ − … = π/4
    (Madhava–Leibniz).
11. **The stubborn overshoot** (11). Zoomed in, the overshoot stays at about
    9 % of the jump for 5, 20 and 100 waves, only narrower: the *Gibbs
    phenomenon*. Away from the jump the sum still settles on the step. Its
    cousin is ringing beside sharp edges in heavily compressed pictures.
    Taylor at the middle of a step sees a flat line; Fourier sees the whole
    cycle.
12. **Drawing with clocks** (12). A pen tracing ♫ has repeating x(t) and
    y(t). Combined as z = x + iy, the clocks turn both ways (±n). With 1, 5,
    25 and 100 clocks the drawing goes from a circle, to a blob, to the
    notes, to sharp corners.
13. **Frequency layers** (13). Slow clocks give the shape, middle clocks the
    stems and heads, fast clocks the corners. With the slow layer off, the
    drawing collapses into a tangle. The 20 biggest of 1024 clocks carry
    ≥ 99 % of the motion: compression. This scene also gives the boxed
    answer to the central question.
14. **Heat in a ring** (14). Half hot (100 °C) and half cold (0 °C) is a
    square wave round the ring. Each harmonic fades separately, as e^{−n²s}:
    3× fades 9 times faster and 5× fades 25 times faster. Sharp edges melt
    first, and the ring flattens to 50 °C. This is why Fourier invented the
    series.
15. **Pictures and particles** (15).
    - A picture rebuilt from ¼, 1/16 and 1/64 of its cosine waves (DCT): the
      stars soften, then vanish, and the planet survives.
    - JPEG's 8 × 8 tiles keep fine waves only roughly.
    - A quantum particle is a wave. One wave is spread everywhere; 25 nearby
      waves cancel except in one region, a packet. A narrow place needs many
      waves: the heart of the uncertainty principle.
16. **The hidden clocks revealed** (16). A 3D frequency X-ray of the opening
    sound shows three layers one behind the other, each played in turn with
    its spectrum bar. The synthesis table and the two views (time and
    frequency) follow, then a look ahead to the Fourier transform.

## Presentation rules used

- **Predict → watch → name.** Predictions come before each reveal:
  - which clock freezes at 2 (countdown);
  - whether smooth waves can make a jump (countdown);
  - the sum at t = ¼ (countdown);
  - which heat harmonic fades fastest (countdown).
- **Pictures before formulas.** c_n appears only after the lock machine and
  the averaging have been shown. Each formula gets its own screen, labelled
  piece by piece. There are at most two lines of algebra (the textbook form
  in scene 09).
- **One thing moves at a time.** Panels retire before the next arrives, and
  labels cross-fade in sequence, never on top of each other.
- **Colour = quantity:**
  - white for the pattern/sum;
  - clocks by speed: 1× indigo, 2× sky, 3× gold, 5× coral;
  - teal for the turning camera;
  - green for averages and survivors;
  - rose for angles;
  - red for mismatches and overshoots;
  - hot orange and ice blue for temperature.
- **Honest labels on screen:**
  - "slow motion: 10× slower than life" (fan);
  - "illustrative recipes" (instruments);
  - "illustrative clock" (c_n);
  - "illustrative" (radio, ringing picture);
  - "illustrative times" (heat);
  - "illustrative picture, 64 × 64";
  - "one cycle shown" (packets);
  - "schematic" (heat bar in 02);
  - "under mild conditions" (reconstruction).
- **Phone-readable.** Text is at least 30 px; scene headings fade after about
  3 s.

## Mathematical checks

- `python -m utils.fourier_models` runs the model checks. They include:
  - orthogonality;
  - lock averages;
  - b_n of the sound;
  - partial sums at the jump and the middle;
  - Gibbs at 9.12 %, 8.96 % and 8.95 % (limit 8.95 %);
  - drawing errors falling from 0.56 to 0.0013;
  - 20 of 1024 clocks keeping 99.91 %;
  - heat decay n²;
  - DCT fractions, star and planet survival;
  - packet widths 1.0 → 0.25 → 0.094.
- `python -m utils.fourier_data` rebuilds all 61 spoken numbers from the
  model and finds each one in its scene's narration. It also checks 15
  qualitative claims.
- `python -m utils.visual_contract_audit` checks 113 drawing contracts. They
  include:
  - level projectors;
  - the helix (circle end on, sine side on);
  - the chain tip equals the model;
  - the strobe freezes and creeps forward;
  - a clock is frozen exactly at the matching camera speed;
  - snapshot averages;
  - the mirror pair moves only vertically;
  - partial sums;
  - the overshoot narrows but stays about 9 %;
  - drawing stages improve;
  - the layers partition the clocks;
  - the ring is hot on top;
  - harmonics fade n² times faster;
  - the 3D layers add up to the sound.

  `--negative` breaks five props on purpose, and all five are caught:
  - a tilted projector;
  - a shifted baseline;
  - the wrong camera speed;
  - a same-direction pair;
  - the wrong lock.

## What was converted or cut from the brief

| Brief item | Decision | Where |
|---|---|---|
| Lock machine on clocks 1×, 2×, 3× | **converted** to the sound's 1×, 3×, 5× clocks; the camera at 2 finds nothing, which sets up "odd harmonics only" | 06–07 |
| Orthogonality integrals ∫sin nt sin mt dt | **converted** to "multiply, then average" with shaded lobes; one confirming value each (0, ½, ⅙) | 08 |
| Derivation of c_n and of the a_n/b_n formulas | **converted**: c_n labelled piece by piece; mirror pairs shown moving; b_n recipe in words | 09 |
| Convergence theorems (Dirichlet conditions) | **cut**, replaced by the spoken "under mild conditions" | 09 |
| Gibbs constant derivation (sine integral) | **cut** from screen; checked in `fourier_models.verify()` (8.95 %) | 11 |
| Hilbert space / inner-product formalism | **cut**; the arrow projection carries the idea | 08 |
| Heat equation and its separation of variables | **converted** to "each harmonic fades, keeping its shape", n² rates as one confirming line | 14 |
| JPEG details (quantisation tables, zig-zag order) | **reduced** to "a close cousin, the DCT, on 8 × 8 tiles" | 15 |
| Fourier transform of a single wave packet | **deferred** to the next episode (the packet is shown on one cycle and labelled) | 15–16 |
| AI positional encodings | **cut** (time) | — |

Pace: 2,193 words over 18:11 is about **121 words per minute**. This is below
the channel's usual 130–140 on purpose: the brief asked for about 1,900–2,200
words, and the visual-first holds (fan, lock dial, averaging, the X-ray) need
time to watch.

## References

- G. Strang, *Introduction to Applied Mathematics*, ch. 4 (Fourier series,
  heat equation).
- E. Kreyszig, *Advanced Engineering Mathematics*, ch. 11 (Fourier series,
  Gibbs phenomenon).
- J. Fourier, *Théorie analytique de la chaleur* (1822; memoir of 1807).
- T. Needham, *Visual Complex Analysis* (rotating vectors, e^{iθ}).
- G. K. Wallace, "The JPEG still picture compression standard",
  *IEEE Trans. Consumer Electronics* 38 (1992).
- The London Eye: 135 m tall (radius about 60 m), one rotation in about 30
  minutes (operator figures).
- The briefs: [assets/references/](assets/references/).
