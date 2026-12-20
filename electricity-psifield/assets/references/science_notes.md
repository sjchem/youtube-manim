# Science notes — What Is Electricity, Really?

Every number the narrator says is computed in `utils/physics_models.py` and
checked against the narration by `python -m utils.electricity_data` (32 spoken
phrases, 20 claims). This file lists each one with its model and source, so a
teacher can check it.

## Constants

CODATA 2018 SI values: e, mₑ, mₚ, h, ħ, k_B, N_A, and c (exact). Copper:
density 8960 kg/m³, molar mass 63.546 g/mol, FCC lattice constant 0.3615 nm,
resistivity 1.68 × 10⁻⁸ Ω m at 20 °C (CRC Handbook).

## Spoken numbers

| Scene | Said | Model value | How |
|---|---|---|---|
| 03 | about two and a half thousand years ago | 2026 − (−600) | Thales of Miletus and amber, about 600 BCE (traditional attribution; the story comes from later writers) |
| 03 | 1747; 1800 | — | Franklin's single-fluid, plus/minus letters (1747); Volta's pile (letter of 1800) |
| 04 | 1897; about 1836 times lighter than a proton | mₚ/mₑ = 1836.15 | J. J. Thomson, *Phil. Mag.* 44, 293 (1897) |
| 05 | 1 mm², 1 A; about six billion billion electrons per second | I/e = 6.24 × 10¹⁸ s⁻¹ | |
| 05 | two hundred billion years (counting one per second) | 6.24 × 10¹⁸ s ≈ 1.98 × 10¹¹ yr | |
| 05 | about seven hundredths of a millimetre per second | v_d = I / (n e A) = 7.3 × 10⁻⁵ m/s | n = 8.5 × 10²⁸ m⁻³, one free electron per Cu atom |
| 05 | almost four hours per metre | 1 / v_d = 3.8 h | A garden snail does about 1 mm/s |
| 06 | about two hundred thousand kilometres per second | 2.0 × 10⁸ m/s | Typical cable velocity factor ≈ ⅔ |
| 06 | one hundred times a second; about a quarter of a micrometre | 50 Hz → 100 reversals; amplitude v₀/ω = 0.23 µm at 1 A peak | |
| 07 | twelve neighbours | FCC coordination 12 (counted) | |
| 07 | 1924 | — | de Broglie's thesis |
| 08 | 1925; about sixteen hundred kilometres per second | v_F = ħ k_F / mₑ = 1.57 × 10⁶ m/s, E_F = 7.0 eV | Free-electron gas at n = 8.5 × 10²⁸ m⁻³ |
| 08 | about twenty billion times slower | v_F / v_d ≈ 2.1 × 10¹⁰ | |
| 09 | five and a half electronvolts; about one point one | Diamond 5.5 eV, Si 1.12 eV at 300 K | Kittel, *Introduction to Solid State Physics* |
| 09 | 1947 | — | Point-contact transistor, Bell Labs, December 1947 |
| 10 | 1928; more than a hundred atoms | ℓ = v_F τ, τ = mₑ / (n e² ρ) = 2.5 × 10⁻¹⁴ s → ℓ ≈ 39 nm ≈ 108 lattice spacings | Drude model with the Fermi velocity |
| 12 | 1884 | — | J. H. Poynting, *Phil. Trans. R. Soc.* 175, 343 (1884) |
| 13 | a hundred-watt bulb takes in a hundred joules every second | 1 W = 1 J/s | |
| 13 | 1865 | — | Maxwell, *A Dynamical Theory of the Electromagnetic Field* |
| 14 | 1911; about 4.2 degrees above absolute zero | Hg T_c = 4.15 K | Kamerlingh Onnes, *Comm. Leiden* 120b (1911) |
| 14 | 1986 | — | Bednorz and Müller, cuprate superconductivity |
| 15 | one part in a billion | QED vs experiment for the electron g-factor agree to about 10⁻¹² (relative) | Fan et al., *PRL* 130, 071801 (2023). "Better than one part in a billion" is a safe rounding. |
| 16 | sixteen hundred kilometres per second | as scene 08 | |

## The answer, stated carefully

- **Poynting's theorem.** The energy flux density is S = E × B / μ₀. Around a
  DC circuit, E points from the + wire toward the − wire (set up by surface
  charges on the wires) and B circles each wire. The field between the conductors carries energy along the pair toward the
  load. Near the load, the flux also has a component entering the resistive
  material through its surface. Integrated over any surface that
  encloses the load, the inflow of S equals V I. The coax and
  resistor models (`COAX`, `RESISTOR`) recover P = V I numerically.
- **Two-wire close-up.** The purple arrow shows the electric field across
  the gap. The teal arrow shows the magnetic field at its midpoint, where
  the fields due to the opposite currents reinforce each other. The gold
  arrow gives the local Poynting direction along the pair. The colors and
  lengths are illustrative. See [MIT's parallel-plate transmission-line example](https://ocw.mit.edu/courses/6-013-electromagnetics-and-applications-fall-2005/d271a338f6d6db8bf70df4ad95d805d6_lec10.pdf#page=2) and
  [MIT's derivation for energy entering a resistive load](https://ocw.mit.edu/courses/6-641-electromagnetic-fields-forces-and-motion-spring-2005/46fa864d218a89b5235120301027be82_11.pdf#page=15).
- **Signal speed.** What spreads at about ⅔ c is the change in the field
  pattern (the guided wave along the wires), not any particle.
- **"A current is not a stream of photons."** A steady (DC) field is a
  classical field configuration. Describing it in terms of photons is not
  helpful, and the film says only that the field "in the end, is quantum".

## Analogies (labelled in the film)

- Marbles in a tube: the push travels, not the marbles.
- A stadium filling seat by seat: the Pauli exclusion principle.
- The floors of a building: allowed energy bands and gaps.
- Rails, not delivery trucks: the wires guide the energy.

## Pictures that are schematic

The E arrows and B rings illustrate the field pattern. The gold paths and
filament arrows illustrate directions of energy transfer. None of their shapes
are computed from the actual loop or bulb geometry. The R(T) curve is shape only. The pairing animation is a
cartoon of Cooper pairing. The quantum-field sheets are a visual metaphor.
