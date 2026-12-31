# Coordinate Geometry, Part 1 — teaching guide

*Visualized Mathematics* · Data Alchemist · 22:14, 23 scenes. Syllabus: NCERT
Mathematics Class 11, *Straight Lines*, and the circle section of *Conic
Sections*.

## The central question

> **How does an equation know which shape to draw?**

It doesn't draw anything. It is a rule, and the shape is every point that obeys
it. Fix the direction and you get a line; fix the distance and you get a circle.
The question is asked at 00:46, answered at 13:08, and closed at the end when the
opening page of points returns.

## The story students follow

1. **A question for every point** (01). y = x asks, "is your height the same as
   your distance across?" The points that say yes form a line. Change the
   question, and they form a circle.
2. **Addresses** (02). A fly on a ceiling needs two numbers: across, then up.
3. **Rules** (03). x = 3 lights a vertical line, and y = 2 a horizontal one. The
   set of points that obey a rule is a *locus*.
4. **Distance and midpoint** (04, 05). A taxi drives 7 blocks; a drone flies 5.
   16 + 9 tiles fill a square of 25. The midpoint is the average address.
5. **Slope** (06, 07). Rise over run is the same for every triangle on a line.
   Turn the line and m goes 0, 1, √3, then disappears at the vertical, and comes
   back negative. m = tan θ.
6. **The equation of a line** (08, 09). m turns the line, c slides it. The same
   line has three names, and only the general form can be vertical.
7. **Two lines** (10, 11). Rails never meet. Other lines meet once, where both
   equations are true. A quarter turn swaps the step's sides, so ½ becomes −2.
8. **The shortest path** (12). It meets the road at a right angle. The numbers 3
   and 4 in 3x + 4y − 12 = 0 already point that way.
9. **The circle** (13, 14). A pin and a string: x² + y² = r². The same sum says
   whether a point is inside, on or outside.
10. **Moving and decoding** (15, 16, 17). Measure from the new centre. Complete
    the square with tiles. A bowl of water shows a circle, a point, then nothing.
11. **Line and circle** (18, 19). A sunset: one touch, two crossings, one touch,
    none. Compare d with r. A tangent meets the radius at a right angle.
12. **Uses, and what comes next** (20–23). A robot, an earthquake, and one cone
    that hides four curves.

## Presentation rules

- **Predict → watch → name.** The viewer guesses before the reveal in 03, 04, 05,
  06, 07, 12, 14, 15 and 19.
- **Pictures before formulas.** At most three short lines of algebra at a time.
- **One thing moves.** Old panels leave before new ones arrive.
- **Colour = quantity:** blue across and lines, green up, gold circles and
  results, magenta crossings, orange shortest distance, red traps.

## Traps the lesson shows

| Trap | Where |
|---|---|
| A vertical line has a "very big" slope. It has none | 07 |
| Two different points on a line give a different slope | 06 |
| m₁m₂ = −1 for every perpendicular pair. Not for flat × vertical | 11 |
| (y + 1)² means k = 1. It means k = −1 | 15 |
| r² = 9 means the radius is 9. It is 3 | 15 |
| Every equation of this kind draws a circle. It can be a point or nothing | 17 |

## For teachers

- Pause at each countdown; each one works as a one-minute discussion.
- **Scene 04 on paper:** cut 16 + 9 squares and fill the 5 × 5 square.
- **Scene 10, extra question:** what if both the slope *and* the intercept are
  equal? The film doesn't say: it is the same line, and every point is a solution.
- **Scene 12, extra question:** how far is the origin from the same road? Also
  12/5 = 2.4, which scene 19 uses.
- **Scene 16, next step:** repeat the tiles with letters to get the centre
  (−D/2, −E/2) and r² = (D² + E²)/4 − F.
- **Scene 20, extra question:** for which C does the path 3x − 4y + C = 0 just
  touch the circle of radius 2? (C = ±10.)

## What was cut or converted from the brief

- **Cut:** x and y intercept rearrangement −A/B, −C/B; coincident lines; the
  test point (0, 3); the general D, E, F formulas; the focus–directrix teaser.
- **Converted to pictures:** the general intersection formula, the (a, b)
  derivation of m₁m₂ = −1, and the dot-product derivation of the distance
  formula.
- **Added:** the fly, the taxi and drone, the road sign, taxi fares, the railway,
  the healing circle, the 3D bowl, the sunset, the stone on a string, the
  earthquake.

The [README](README.md) has the full table.

## Checks

- `python -m utils.coord_models`: 110 checks of the examples.
- `python -m utils.coord_data`: 62 spoken numbers and 18 claims.
- `python -m utils.visual_contract_audit`: 161 checks of the drawings.

## References

- NCERT Mathematics, Class 11: *Straight Lines*; *Conic Sections*.
- R. Descartes, *La Géométrie* (1637).
- S. L. Loney, *The Elements of Coordinate Geometry*.
- The brief: [assets/references/brief.pdf](assets/references/brief.pdf).
