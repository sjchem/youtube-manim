# Concept summary — What Is Electricity, Really?

**Central question:** what actually happens inside a wire when you turn on a light?

## The answer in one paragraph

A copper wire is a crystal whose outer electrons occupy quantum states that extend through the whole
material. The Pauli exclusion principle fills those states up to the Fermi energy (about 7 eV in
copper), so even at absolute zero a broad range of velocity states is occupied, up to a Fermi speed of about
1.57 × 10⁶ m/s in the free-electron model. Opposite velocities cancel in equilibrium. An electric field shifts the occupation very slightly; that tiny
imbalance is the current, and its average drift is only about 7 × 10⁻⁵ m/s in a 1 mm², 1 A wire.
The light still comes on almost at once because the circuit's charges are already everywhere: when
the switch closes, surface charges rearrange and the electromagnetic change propagates near light
speed. The **energy** travels through the electromagnetic fields around the conductors (the
Poynting vector S = E × B / μ₀), and enters resistive parts such as the filament from the space
around them. At the deepest level used here, electrons and photons are excitations of quantum
fields, and electricity is a family of phenomena arising from charge and its electromagnetic
interactions.

## The chain of ideas, chapter by chapter

| Chapter | Idea | Key number or law (computed in `utils/physics_models.py`) |
|---|---|---|
| 1 Paradox | Slow drift, instant light; fast quantum states; energy in fields | drift < 1 mm/s; v_F > 1000 km/s |
| 2 History | Amber → Gilbert → Franklin's fluid → Volta, Ørsted, Ohm, Faraday, Maxwell, Poynting → Thomson | electron e/m ≈ 1836 × hydrogen ion's |
| 3 Slow electron | I = dQ/dt; I = n e A v_d; three speeds; AC barely moves electrons | 6.24 × 10¹⁸ e/s per A; v_d ≈ 7.3 × 10⁻⁵ m/s; 3.8 h per metre; ±0.23 µm at 50 Hz |
| 4 Copper crystal | Cu [Ar]3d¹⁰4s¹; FCC; Drude's classical gas and its heat-capacity failure | a = 0.3615 nm; 12 neighbours; n = 4/a³ ≈ 8.5 × 10²⁸ m⁻³; C_el ≈ 1 % of classical |
| 5 Bands | λ = h/p; Hψ = Eψ; N atoms → N levels → a band; periodic potential → gaps | tight-binding levels; nearly-free-electron gap = 2\|V₁\| |
| 6 Fermi sea | Pauli; Fermi sphere; symmetric occupation gives no current; Fermi–Dirac; filled bands | E_F ≈ 7.0 eV; v_F ≈ 1.57 × 10⁶ m/s; k_BT ≈ 0.026 eV; v_F/v_d ≈ 2 × 10¹⁰ |
| 7 Materials | Metal vs insulator vs semiconductor; holes; doping; transistors | gaps: Ge 0.66, Si 1.12, GaAs 1.42, diamond 5.5 eV |
| 8 Resistance | σ = ne²τ/m; Bloch waves don't scatter off a perfect lattice; phonons, defects; Joule heat; superconductivity, Meissner effect, BCS | τ ≈ 2.5 × 10⁻¹⁴ s; mean free path ≈ 40 nm ≈ 108 lattice spacings; Hg T_c ≈ 4.2 K |
| 9 Energy flow | Maxwell's c; surface charges; S = E × B/μ₀; coax: energy in the dielectric; resistor: energy flows in | c = 1/√(μ₀ε₀); ∫S·dA = VI = 24 W (12 V, 2 A); inflow = I²R |
| 10 QFT | Particles as field excitations; QED; real vs virtual photons | E = hf |
| Final | The layers, stacked | — |

## Simplifications and metaphors (named on screen or here)

* **Water in a pipe** (scene 01) and the **electron sea** (scene 12) are labelled as metaphors; the
  film immediately qualifies both.
* **One conduction electron per copper atom** and the **ideal free-electron gas** are approximations;
  copper's real bands mix 4s, 4p and 3d states (said in scene 12). The free-electron model is what
  gives E_F ≈ 7.0 eV and v_F ≈ 1.57 × 10⁶ m/s.
* **Atom shells** in scene 11 are labelled "schematic shells" (a Bohr-style count of 2, 8, 18, 1).
* The **dimer splitting**, **tight-binding chain** and **nearly-free-electron E(k)** are 1D toy
  models; the E(k) figure uses a deliberately strong lattice potential so the gap is visible (labelled
  "schematic").
* The **Fermi-sphere shift** in scene 19 is exaggerated (labelled); the true shift is v_d/v_F ≈ 5 × 10⁻¹¹ of the radius.
* **Drude's pinball electrons** are shown as Drude imagined them, then explicitly abandoned. The
  Sommerfeld mean free path (v_F τ) is what makes "more than a hundred lattice spacings" meaningful.
* **Bloch–Grüneisen ρ(T)** and **mercury R(T)** curves are shape-only; the residual resistivity
  fraction is illustrative.
* **Surface charges** in scene 31 are schematic: positive on the wire joined to the battery's +
  terminal, negative on the other, with the change concentrated across the bulb.
* The **energy streamlines** around the 3D circuit (scenes 34, 38) are illustrative paths for a
  two-wire circuit, concentrated between the conductors; the coaxial-cable and resistor results
  (scenes 32, 33) are computed exactly.
* **Feynman diagrams and virtual photons** are presented as terms in a perturbative calculation, not
  trajectories; the film states that an ordinary DC current is not a stream of real photons.
* **Signal speed** "of the order of 10⁸ m/s" depends on cable geometry and insulation; the film
  uses 2 × 10⁸ m/s only to place the marker on the log axis.

## References used

* OpenStax *University Physics* Vol. 2 (Model of Conduction in Metals) and Vol. 3 (Band Theory of Solids).
* C. Kittel, *Introduction to Solid State Physics*; N. W. Ashcroft & N. D. Mermin, *Solid State Physics*.
* D. J. Griffiths, *Introduction to Electrodynamics* (Poynting's theorem; coaxial cable; resistive wire).
* J. Bardeen, L. N. Cooper, J. R. Schrieffer, *Phys. Rev.* 108, 1175 (1957).
* J. J. Thomson, *Phil. Mag.* 44, 293 (1897); J. C. Maxwell, *Phil. Trans. R. Soc.* 155, 459 (1865).
* CODATA 2018 constants; copper data: ρ = 8.96 g/cm³, M = 63.546 g/mol, a = 0.3615 nm,
  resistivity 1.68 × 10⁻⁸ Ω m at 20 °C, Debye temperature 343 K.

## Reviewed 24-scene assembly

The documentary retains all 39 authored sequences and all 268 narration beats in 24 public scenes. Original sequence numbers in the model notes above refer to `manim_scenes/segments/`; use [the merge map](assets/references/scene_merge_map.md) to find their current recording and render scene.

Scientific qualifications are spoken as well as documented: the stationary-state Schrödinger equation is distinguished from its time-dependent form; N atomic orbitals produce N spatial states before counting spin; the Fermi speed characterizes the Fermi surface, not every electron; and a full band has no net group velocity even when its states respond to a field. The classical electronic heat-capacity prediction is too large. The 1947 point-contact transistor is distinguished from the later junction concept and the field-effect device used to explain modern switching.

The superconductivity section uses overlapping Cooper-pair correlations, a coherent condensate and an excitation gap, with critical temperature, field and current limits. QED pictures are schematic analogies. Circuit fields need not be freely propagating radiation, while a hot resistor can emit thermal radiation. The ideal coax calculation is a specific geometry, not a universal map for every circuit.

## Reviewed 24-scene assembly

The documentary retains all 39 authored sequences and all 268 narration beats in 24 public scenes. Original sequence numbers in the model notes above refer to `manim_scenes/segments/`; use [the merge map](assets/references/scene_merge_map.md) to find their current recording and render scene.

Scientific qualifications are spoken as well as documented: the stationary-state Schrödinger equation is distinguished from its time-dependent form; N atomic orbitals produce N spatial states before counting spin; the Fermi speed characterizes the Fermi surface, not every electron; and a full band has no net group velocity even when its states respond to a field. The classical electronic heat-capacity prediction is too large. The 1947 point-contact transistor is distinguished from the later junction concept and the field-effect device used to explain modern switching.

The superconductivity section uses overlapping Cooper-pair correlations, a coherent condensate and an excitation gap, with critical temperature, field and current limits. QED pictures are schematic analogies. Circuit fields need not be freely propagating radiation, while a hot resistor can emit thermal radiation. The ideal coax calculation is a specific geometry, not a universal map for every circuit.
