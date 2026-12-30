# The Photoelectric Effect — teaching guide

*Visualized Physics* · Data Alchemist · 16:23, 17 scenes. Syllabus: NCERT
Physics Class 12, *Dual Nature of Radiation and Matter*.

## The central question

> **Why doesn't the electron have to wait?**

Bright red and faint violet light shine on the same caesium photocell. The
violet beam frees an electron promptly. A simple continuous-wave estimate for
that faint beam predicts a wait of about half a year. Scene 01 poses the puzzle,
Scene 10 answers it, and Scene 17 returns to the same metal.

## The story students follow

1. **Too early** (01). Ask which beam will free an electron, then compare the meter and stopwatch with the prediction.
2. **The price of leaving** (02). A metal pulls its electrons back. The energy
   needed to get away is the work function φ.
3. **A strange spark** (03). Hertz notices it, and Hallwachs makes it simple:
   ultraviolet light removes charge from zinc.
4. **Three promises of a wave** (04). Brighter means faster. Any colour works.
   Faint light means a long wait.
5. **Three knobs** (05–08). Brightness changes how many, not how fast. Colour
   decides whether any come out. Voltage is a hill that measures the fastest.
6. **The stopwatch** (09). Less than three billionths of a second. All three
   promises are broken.
7. **Lumps** (10). A wave lifts every column a little. A photon lifts one column
   all the way. This is the answer.
8. **The accounts** (11). hν − φ = K_max, as a bar cut into two pieces.
9. **The doubter** (12). Millikan tests it for ten years and finds straight,
   parallel lines with slope h/e.
10. **Your turn** (13). Sodium, green light and then violet.
11. **In use** (14, 15). Photon counters, camera chips, solar panels, Moon dust.
12. **Wave or particle?** (16, 17). A photon does not split, yet many of them draw
    stripes. Then: could an electron act like a wave?

## Presentation rules

- **Predict → watch → name.** Countdowns give time to guess in 06, 07 and 13.
- **Pictures before formulas.** E = hν and hν − φ = K_max each arrive after their picture.
- **One colour per quantity.** Coral is always the price; green is always what is left.
- **The energy field** (04, 10, 13) is the picture to remember: one column per
  atom, and a glass sheet at the price of leaving.

## Traps the lesson shows

| Trap | Where |
|---|---|
| Brighter light makes faster electrons. It makes more of them | 06 |
| Very bright red light must work in the end. It never does | 07, 10 |
| Every electron leaves with hν − φ. That is only the largest value | 11 |
| The stopping voltage depends on brightness. Both curves start at the same point | 08 |
| A different metal changes the slope. It only shifts the line | 12 |
| "Very bright green light" on sodium. The brightness is a distraction | 13 |
| The photoelectric effect alone proves that light is particles | 16 |

## For teachers

- Pause at each countdown; each one works as a one-minute discussion.
- **Scene 04:** let students write the three promises first. Come back to them
  after scenes 06, 07 and 09.
- **Scene 08:** the hill is drawn to scale: height ∝ voltage, and each electron turns
  back at the height equal to its energy.
- **Scene 08, extra question:** what happens to both curves if violet is
  replaced by blue? (V₀ shrinks, so the start moves right.)
- **Scene 11, next step:** which wavelength gives V₀ = 0.60 V on caesium?
  (1240 / 2.74 ≈ 453 nm; the NCERT example, with unrounded constants, gives 454 nm.)
- **Scene 12, next step:** the slope is 0.414 V for every 10¹⁴ Hz. Multiply by e to get h.
- **Scene 16:** separate two claims: "light carries energy in lumps" and "light is
  only particles". The film supports the first and not the second.

## Checks behind the pictures

- Every spoken number is rebuilt from `utils/photo_models.py` and searched for in the script.
- Drawn columns, electrons, hills, bars and lines are read back and compared with
  the model (`utils/visual_contract_audit.py`).

## Left out

Photon momentum, the de Broglie wavelength (the bridge to the next lesson), the Compton
effect, Lenard's work, and the numerical value of h from the slope.
The estimate behind "half a year" is in the [README](README.md), not in the film.
