> Public-audience edition: the active 30-minute film uses a subset of these
> background calculations. The tables also support the archived mathematical
> cut; they are not a list of equations shown in the public film. See the
> current animation plan for the actual visual sequence.

# Science notes — How Does Matter Actually Curve Spacetime?

Every number on screen or in the narration comes from `utils/physics_models.py`. `python -m utils.st_data`
rebuilds each spoken phrase from the model (61 phrases) and asserts it appears in the right sequence's narration. It
also checks 25 qualitative claims. `physics_models.verify()` checks the models against textbook values.

## Constants and inputs

| Quantity | Value | Source |
|---|---|---|
| c, h, ħ, e, m_p, m_e | exact SI / CODATA 2018 | CODATA |
| G | 6.67430 × 10⁻¹¹ m³ kg⁻¹ s⁻² | CODATA 2018 |
| GM_⊙, GM_⊕, R_⊙, R_⊕, AU | IAU nominal values | IAU 2015 B3; IERS |
| Mercury a, e, period | 5.7909 × 10¹⁰ m, 0.2056, 87.969 d | JPL planetary fact sheet |
| Mercury budget | observed 574.10″, planets 531.63″ per century | Clemence (1947) |
| GPS orbit radius | 26,560 km | GPS ICD; Ashby (2003) |
| Pound–Rebka height | 22.5 m | Pound & Rebka (1960) |
| NIST height step | 0.33 m | Chou et al. (2010) |
| GW150914 | peak strain 1.0 × 10⁻²¹; ≈ 1.3 billion light-years | LIGO/Virgo (2016) |
| Proton charge radius | 0.84 fm | CODATA 2018 |
| Quark masses | u 2.16 MeV, d 4.70 MeV; m_p 938.272 MeV | PDG 2024 |
| Flat ΛCDM | Ωm = 0.31, ΩΛ = 0.69 | Planck 2018 (rounded) |
| Neutron star, white dwarf | 1.4 M_⊙ / 12 km; 0.6 M_⊙ / 8,700 km | typical values |

## Computed results the film quotes

| Claim | Model | Result |
|---|---|---|
| Sunlight takes 8 min 20 s | AU/c | 499.0 s |
| ISS keeps ≈ 90% of g | (R⊕/(R⊕+400 km))² | 0.885 |
| Mercury: 43″ per century | Δφ = 6πGM/(a(1−e²)c²) per orbit | 42.98″ |
| Starlight grazing the Sun: 1.75″ | α = 4GM/(R⊙c²) | 1.751″ |
| Mountain clock: +28 ns a day | ΔΦ/c² × day for 3,000 m | 28.3 ns |
| Pound–Rebka: 2.5 × 10⁻¹⁵ | gh/c² | 2.46 × 10⁻¹⁵ |
| Neutron-star surface clock ≈ 80% | √(1 − r_s/R) | 0.81 |
| Hydrogen binding: 1 part in 70 million | 13.6 eV / m_H c² | 1 / 6.9 × 10⁷ |
| A million joules weighs 1.1 × 10⁻¹¹ kg | ΔE/c² | 1.11 × 10⁻¹¹ kg |
| Quarks ≈ 1% of the proton's mass | (2m_u + m_d)/m_p | 0.96% |
| Pressure adds ≈ 40% at a model neutron star's centre | 3p_c/ρc², uniform density, r_s/R = 0.345 | 0.40 |
| Diverges at r_s/R = 8/9 | p_c/ρc² = (1 − √(1−k))/(3√(1−k) − 1) | Buchdahl |
| κ = 8πG/c⁴ ≈ 2.1 × 10⁻⁴³ m/J | | 2.08 × 10⁻⁴³ (2.1 × 10⁻⁴⁸ cm/erg) |
| Ten field equations | symmetric 4 × 4 | 4·5/2 = 10 |
| GPS: −7, +46, net +38 μs a day; > 11 km | v²/2c²; ΔΦ/c² | −7.2, +45.7, +38.5 μs; 11.5 km |
| LIGO: ΔL ≈ 4 × 10⁻¹⁸ m, a few thousandths of a proton | hL | 4.0 × 10⁻¹⁸ m = 0.0024 proton widths |
| Planck length ≈ 1.6 × 10⁻³⁵ m | √(ħG/c³) | 1.616 × 10⁻³⁵ m; ≈ 20 orders below a proton |
| London–Tokyo ≈ 9,600 km (great circle) vs ≈ 11,300 km (rhumb line) | spherical Earth, haversine and Mercator | 9,559 km; 11,296 km |
| A circle on a sphere is ≈ 64% of 2πr | circumference at r = πR/2 | 2/π = 0.637 |

## Computed pictures

- **Null geodesics** past a mass: RK4 integration of u'' + u = (3/2) r_s u².
- **Weak-lens paths** and the half-versus-full bend (time warping alone gives half of light's deflection).
- **Point-lens images**: θ± = (β ± √(β² + 4θ_E²))/2 for every point of a source disc. The Einstein ring appears when
  the source is aligned.
- **Tidal balls**: displacement ½Ex with E = diag(2, −1, −1) in vacuum (Weyl-like; volume kept at first order) and
  E = −I inside matter (Ricci-like).
- **Wristwatch principle**: for the arc z(t) = 4h(t/T)(1 − t/T), the weak-field proper-time excess is
  (2/3)ghT − (8/3)h²/T, maximal at h = gT²/8, which is exactly free fall.
- **Inspiral and chirp**: leading-order a ∝ τ^(1/4), f ∝ τ^(−3/8), amplitude ∝ f^(2/3); a shape, not a fit.
- **ΛCDM**: a(x) = (Ωm/ΩΛ)^(1/3) sinh^(2/3)(1.5√ΩΛ x), x = H₀t; acceleration begins where sinh² = ½.
- **Sphere geometry**: octant triangle angles, circle circumference ratio on a sphere (64% of flat at the radius shown),
  great circle and rhumb line.

## Simplifications and wording choices

- "About eight minutes" is written 8 min 20 s on screen (499 s).
- The surface-rate bar chart is logarithmic and labelled "how much slower".
- The "≈ 40%" is narrated as "in a simple model of a neutron star with uniform density".
- "Einstein later wrote that … he was beside himself with joy for days" paraphrases his letter to Paul Ehrenfest
  (January 1916). The screen uses the paraphrase, not a quotation card.
- Wheeler's sentence is quoted as published in Wheeler & Ford (1998).
- The κ caution ("that number depends on our units") is shown by restating κ in cm/erg; the comparison of gravity's
  weakness with other forces is left as "not the full story".
- The research paths in the quantum chapter are described neutrally. None is presented as confirmed.


## Visual review — 5 December 2026

- The opening uses a sparse lattice, a shaded 3D Earth–Moon vignette, and two legible clock faces. Equal-rate
  clocks initially tick in phase. The lattice's spatial displacement is schematic; it is not an embedding diagram
  or a material fabric. Interior nodes have a visibility floor for their rate; only exterior single-source rates
  have the static Schwarzschild interpretation.
- The orbit guides are short arcs, each sorted by its own depth. Mass markers keep natural relative depth, so an
  orbiting body can pass in front of the central sphere.
- The hydrogen balance raises the lighter bound atom; the mirrored-light balance lowers the heavier filled box.
- The London–Tokyo comparison uses a Mercator map: its straight segment is the rhumb line whose length is
  calculated by the model. The same projection places the grid, both cities, and every great-circle sample.
- The helix contracts to the model's actual light-distance aspect ratio; its spatial width becomes subpixel.
  The initial expanded view is an illustration, then the labelled physical ratio is reached.
- The vacuum tidal cloud is three-dimensional: it stretches radially and contracts in both transverse directions.
  The trace of its tidal tensor is zero, so its initial volume acceleration is zero. Its finite deformed volume
  need not remain constant; a two-dimensional cross-section need not preserve area.
- The weak-field Newtonian acceleration is a limit, with an inward radial vector on screen. The proper-time
  maximum is stated locally between fixed events. The compact-star pressure limit is restricted to the static,
  uniform-density model. Horizon crossing is discussed for a large, quiet black hole.

Primary references checked during review:
- [Einstein Online — Gravity: from weightlessness to curvature](https://www.einstein-online.info/en/spotlight/geometry_force/)
- [GeographicLib — rhumb lines and Mercator projection](https://cran.r-project.org/web/packages/geographiclib/refman/geographiclib.html)
- [David Tong — Geodesics in Spacetime](https://www.damtp.cam.ac.uk/user/tong/gr/grhtml/S1.html)
- [Baez and Bunn — Tidal forces](https://math.ucr.edu/home/baez/einstein/node5.html) (the initial-volume argument;
  its historical section predates the direct detection of gravitational waves).
