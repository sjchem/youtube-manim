# The Schrödinger Equation — teaching guide

*Visualized Physics* · Data Alchemist · 19:35, 19 scenes. For Class 11–12
(NCERT Chemistry *Structure of Atom*; Physics *Dual Nature* and *Atoms*) and
first-year college quantum mechanics.

## The central question

> **Same material, different size. Why a different colour?**

Five bottles hold cadmium selenide crystals of five sizes. Scene 01 asks for a
guess. Scene 12 answers it with the equation. Scene 19 returns to the bottles.

## The story students follow

1. **Five bottles** (01, 02). A lifted electron falls, and light comes out. A small
   fall is red, a big one blue. Why should size change the fall?
2. **An electron is a wave** (03). Electrons draw rings. Faster means a shorter wave.
3. **Bending is energy** (04). Half the wavelength, four times the energy of motion.
   The symbol for bending is the second derivative.
4. **The equation** (05). Motion + landscape = total. Put a wave in place of the ball:
   bending + landscape = total energy.
5. **Reading it** (06). Over a higher floor the wave is longer. Above the total energy
   it fades, but it reaches a little way in.
6. **What is ψ?** (07). One electron, one spot. Many electrons, a pattern: |ψ|².
7. **The box** (08, 09). Only some energies land on the wall. They form a ladder
   1 : 4 : 9, and a smaller box lifts it: E = n²h²/8mL².
8. **Numbers** (10, 11). One nanometre: 0.38 eV. Half of it: 1.50 eV. A cricket ball:
   nothing to see.
9. **The answer** (12). Smaller room → more bending → higher step → bluer light.
10. **Real dots** (13, 14). Where the simple box fails, how dots are grown, and how QLED layers use their colours.
11. **The atom** (15, 16). The same equation with a round pit gives the orbitals and
    the red line of hydrogen.
12. **Time and i** (17). ψ turns. Multiplying by i is a quarter turn.
13. **Through the wall** (18). The part that reached in comes out behind: tunnelling.

## Presentation rules

- **Predict → watch → name.** Countdowns give time to guess in 01, 04, 10 and 16.
- **Pictures before formulas.** Each part of the equation is a picture first.
- **One colour per quantity.** Green is always bending, orange always the landscape,
  gold always total energy.
- **The dot that shrinks** (12) is the picture to remember.

## Traps the lesson shows

| Trap | Where |
|---|---|
| ψ is the path of the electron, or the chance. Its square is the chance | 07 |
| The electron itself is smeared out. You always find one whole electron | 07 |
| The steps are evenly spaced. In a box they go 1 : 4 : 9 | 09 |
| A trapped electron can rest. Its lowest energy is not zero | 09 |
| Half the box, twice the energy. It is four times | 10 |
| Everything should show quantum steps. Mass and size hide them | 11 |
| Colour comes from a dye or another material. Here only the size changes | 01, 12 |
| The box model is exact. It exaggerates for the smallest dots | 13 |
| ψ swings up and down like a string. It turns | 17 |
| Tunnelling electrons borrow energy. Their energy stays the same | 18 |

## For teachers

- Scene 08 is the "shooting method". Students can repeat it in a spreadsheet: start at
  zero, choose E, follow the bending, and see where the wave lands.
- Ask before scene 12: which bottle has the largest gap between steps, and why?
- Scene 10 follow-up: a box of 2 nm gives 0.38 ÷ 4 ≈ 0.09 eV.
- Be clear that the equation is **not derived** here. Scene 05 says so: it was an
  inspired guess, tested ever since.
- Extra question for college: why does the "simple box" curve of scene 13 include two
  particles? (The electron leaves a hole.)

## What was checked

`python main.py check` recomputes every number the narrator says, tests the waves
against the equation itself, and reads the drawn shapes back: crystals to scale,
steps at their energies, dots that follow |ψ|², a rope that turns the right way.

## Left out on purpose

Operators, normalisation, spin and Pauli, quantum numbers l and m, spherical
harmonics, the hole as its own particle, exact tunnelling formulas.

## Sources

See [assets/references/science_notes.md](assets/references/science_notes.md).
