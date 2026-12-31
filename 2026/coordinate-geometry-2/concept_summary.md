# Coordinate Geometry, Part 2 — teaching guide

*Visualized Mathematics* · Data Alchemist · 22:01, 24 scenes. Syllabus: NCERT
Mathematics Class 11, *Conic Sections*, with a first look at eccentricity as one
idea behind all four curves.

## The central question

> **How can four such different curves belong to one family?**

They all obey one rule: *the distance to a fixed point is e times the distance to
a fixed line*. Only one number, e, changes. The question is asked in scene 01,
answered in scene 20, and closed in scene 24, when the four curves of the opening
return, each with its own e.

## The story students follow

1. **Four strangers** (01). An orbit, a dish, a flyby and a ring on a pond look
   unrelated. All four hide in one cone.
2. **Slice a cone** (02, 03, 04). Spin a leaning line and you get a cone. Tilt a
   sheet of glass: circle, ellipse, parabola, hyperbola. A torch on a wall does
   the same.
3. **A fire and a river** (05, 06). Walk so that the fire is as far as the river,
   and your path is a parabola. Change the ratio e, and you get the others.
4. **Why the cone knows** (07, 08). A ball in the cone touches the glass at the
   focus. Its ring, spread out level, meets the glass in the directrix. The tilt
   fixes e.
5. **The parabola** (09, 10, 11). Balance gives y² = 4px. A quarter turn gives the
   familiar y = x². In a dish, all signals reach the focus together.
6. **The ellipse** (12, 13, 14, 15). The string keeps the sum fixed, and a second
   ball shows why. Squash a circle to get the equation. A whisper at one focus is
   heard at the other.
7. **The hyperbola** (16, 17, 18, 19). Keep the difference instead of the sum. One
   changed sign opens the curve. Far away it looks like two straight lines.
   Straight sticks can build it.
8. **One equation** (20, 21). The sign of 1 − e² decides. For any equation, the
   sign of B² − 4AC names the curve.
9. **In nature** (22, 23). Four cannon shots, four orbits. Two microphones and a
   clap give a hyperbola, and a third finds the place.

## Presentation rules

- **Predict → watch → name.** A countdown gives time to guess in 03, 05, 11, 15,
  17 and 21.
- **Pictures before formulas.** At most three short lines of algebra at a time.
- **One thing moves.** Old panels leave before new ones arrive.
- **One colour per curve:** gold circle, cyan ellipse, green parabola, magenta
  hyperbola. The focus is orange, and the directrix is a pale dashed line.

## Traps the lesson shows

| Trap | Where |
|---|---|
| A hyperbola is two parabolas. It is one curve in two pieces, from one cut | 03 |
| With the fire and river fixed, e → 0 gives a circle. It shrinks to a point; the size must be held | 06 |
| Stretching an ellipse at fixed length ends in a parabola. It ends in a segment | 14 |
| The curve reaches its asymptote. The gap shrinks but never becomes zero | 18 |
| A waist needs bent beams. Straight ones make it | 19 |
| B² − 4AC = −4AC. The xy term matters once the curve is turned | 21 |

## For teachers

- Pause at each countdown; each one works as a one-minute discussion.
- **Scene 04 at home:** a torch and a dark wall. Ask which edge of the beam decides
  between ellipse, parabola and hyperbola.
- **Scene 05 on paper:** draw a point and a line on squared paper. Mark points at
  equal distances with a compass and a ruler.
- **Scene 12 with string:** two pins, a loop and a pencil. Move the pins closer:
  what happens to e?
- **Scene 14, next step:** derive b² = a²(1 − e²) from the 3-4-5 triangle of scene 12.
- **Scene 16, next step:** show that PF₁ − PF₂ = 2a at the vertex, where the
  distances are c + a and c − a.
- **Scene 20, extra question:** put e = 1 into (1 − e²)x² + y² − 2e²dx − e²d² = 0.
  Which parabola do you get? (y² = 2dx + d²: the vertex is halfway to the river.)
- **Scene 21, extra question:** which curve is x² + 2xy + y² = x? (B² − 4AC = 0: a
  parabola.)

## What was cut or converted from the brief

- **Cut:** the algebraic derivations of the ellipse and hyperbola from focus and
  directrix, PF = a ± ex, the polar orbit equation, the remark about b as the
  semi-conjugate axis, and the time-difference formula.
- **Converted to pictures:** the equal vertical drop behind e = cos α / cos β, the
  constant sum (a second ball), the ellipse equation (a squashed circle), the
  hyperbola equation (one changed sign), and orbits (Newton's cannon).
- **Added:** the torch, the whispering room, kidney stones, the tower of sticks,
  and radio navigation at sea.

The [README](README.md) has the full table.

## Checks

`python main.py check` runs the model, the spoken numbers and claims, the drawn
geometry, the narration, the timing at 15 and 30 frames per second, and the
layout during motion.

## References

- NCERT, *Mathematics*, Class 11, chapter *Conic Sections*.
- G. P. Dandelin, *Mémoire sur quelques propriétés remarquables de la focale
  parabolique*, 1822.
- I. Newton, *A Treatise of the System of the World*: the cannon on a mountain.
- Eccentricities: NASA planetary fact sheet (Earth); JPL Small-Body Database
  (1P/Halley, 1I/ʻOumuamua).
