# Complex Numbers Visualized — teaching guide

**Central question:** how can multiplication turn an arrow?

The lesson keeps 23 scenes and nine chapters, with a planned length of about
27:40. It is designed so a viewer with basic arithmetic can follow the main
story. Trigonometry and exponential notation arrive after their pictures.

## The story students follow

1. **Numbers grow when we need new answers.** The equation x² = −1 has no real
   solution. Defining i² = −1 extends the number system consistently.
2. **Imaginary pieces can produce real results.** In the short Bombelli puzzle,
   (2 + i) + (2 − i) = 4: opposite imaginary parts cancel. The cubic calculation
   is background context, not a required derivation.
3. **A number can be a destination.** The complex plane gives two instructions:
   across and up. Addition slides; conjugation reflects in the horizontal axis.
4. **Multiplication moves the whole plane.** Predict a product, check it in four
   cells, then watch the arrow turn and stretch to the same answer.
5. **Division undoes that movement.** For a nonzero divisor, undo its turn and
   stretch. Multiplying back checks the answer. A short conjugate calculation
   confirms (3 + 2i)/(1 + i) = 2.5 − 0.5i.
6. **Distance and heading are another description.** Modulus means distance;
   argument means heading, up to full turns. Zero has distance zero but no
   heading. The quadrant decides which direction a calculator angle represents.
7. **Multiplying by i is a quarter turn.** It preserves length and turns every
   point 90° counterclockwise about zero. Two such turns produce a half turn,
   explaining i² = −1.
8. **A multiplier has two controls.** Its length sets the stretch, its heading
   sets the turn. Lengths multiply; headings add. A zero multiplier collapses
   every point to zero and is excluded from the angle/division rules.
9. **Polar form labels the picture.** Across/up and distance/heading reach the
   same point. Cosine and sine name the two projected components:
   z = r(cos θ + i sin θ). For 1 + √3 i, distance 2 and heading 60° suffice.
10. **Two turns combine.** Turn 30°, then another 60°, then stretch from length
    2 to length 6. The result is 6i. This demonstrates composition of turns and
    stretches; it is not presented as a trigonometric proof.
11. **Powers repeat an action.** Twelve 30° steps return a unit arrow to 1.
    Repeating 1 + i produces an outward spiral, reaching −8i after six steps.
    The prediction (1 + √3 i)⁶ = 64 follows from six doublings and a full turn.
    This introduces De Moivre's idea for positive integer powers.
12. **Smaller turns approach smooth rotation.** The numerical paths
    (1 + iπ/n)ⁿ for n = 4, 8, 16, 64 approach a half circle ending at −1. Only
    one approximation is shown at a time. This provides intuition, not a proof.
13. **Euler's formula names a unit turn.** With θ in radians,
    e^{iθ} = cos θ + i sin θ. The 3D helix and its sine/cosine projections show
    the two components. A half turn takes 1 to −1; adding 1 returns to zero:
    e^{iπ} + 1 = 0.
14. **The same pictures are useful.** Rotating arrows describe electrical phase
    and signal synthesis. For an illustrative quantum state with two outcomes,
    amplitudes 0.6 and 0.8i give probabilities 36% and 64%, shown as bars.
    Multiplying every point of a sprite by a unit complex number rotates it.

## Presentation rules

- Ask a question, show the action, then name it mathematically.
- Keep one active explanation panel beside the diagram.
- Retire old panels before replacements enter.
- Use colour consistently: real cyan, imaginary purple, input gold, multiplier
  orange, result green, angle rose.
- Keep 3D for the helix, where changing the view explains projections.
- Reserve quiet time for predictions and looking at the result.

## Mathematical checks

`utils/complex_models.py` supplies the arithmetic. `utils/complex_data.py`
checks 93 spoken values and 13 mathematical claims against that model.
`utils/visual_contract_audit.py` checks the mapping between the models and the
actual drawing functions, including the live forward/reverse operations.

The masterplan remains in `idea/Complex_Numbers_Visualized_Masterplan.pdf`.
The current visual-first presentation omits the long Cardano calculation,
trigonometric angle-addition proof, formal limit calculation, general
trigonometric power identity and exponential product expansion. It retains
short worked examples and their geometric meaning. Complex logarithms,
complex calculus, roots of unity and a rigorous proof of Euler's formula
remain outside this lesson.

Background references retained from the project: NCERT Mathematics Class XI,
*Complex Numbers and Quadratic Equations*; T. Needham, *Visual Complex Analysis*;
R. Bombelli, *L'Algebra* (1572).
