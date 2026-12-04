# Science notes — What Is a Black Hole Really?

How the film's numbers and claims were checked, where it rounds or simplifies, and what it adds to the brief
([creative_brief.pdf](creative_brief.pdf)). Every spoken number is recomputed by `python -m utils.bh_data`
from `utils/physics_models.py` (CODATA 2018 constants, IAU nominal solar values).

## Numbers from the brief, recomputed

| Quantity | Brief | Computed | Spoken / shown |
|---|---|---|---|
| r_s: person 70 kg, Earth, Sun | 1.04×10⁻²⁵ m, 8.87 mm, 2.95 km | same | "about nine millimeters", "about three kilometers" |
| r_s: Sgr A* (4×10⁶ M☉), M87* (6.5×10⁹ M☉) | 11.8 million km, 19.2 billion km | same | "about twelve million", "about nineteen billion" (128 AU, wider than Neptune's 30 AU orbit) |
| Hovering clock rate at 10, 3, 2, 1.1, 1.01, 1.0001 r_s | 94.87 … 1.00 % | same | bar chart to one decimal |
| Hawking T: 6.5×10⁹, 4×10⁶, 10, 1 M☉, Earth, 10¹² kg | 9.5×10⁻¹⁸ … 1.23×10¹¹ K | same | "sixty-two billionths", "ten to the minus fourteen", "over a hundred billion" |
| Evaporation of 1 M☉ | ~10⁶⁷ yr | 2.1×10⁶⁷ yr | "around ten to the sixty-seven years" |
| Maximal-spin extractable energy | ≈ 29 % | 1 − 1/√2 = 29.3 % | "about twenty-nine percent" |
| Photon sphere | 1.5 r_s | — | exact geodesics drawn |
| Planck length; orders below a proton | 1.616×10⁻³⁵ m; ~20 | 10^19.7 (proton radius 0.84 fm) | "roughly twenty orders" |

## Added beyond the brief (and their sources)

- **Escape speeds** of Earth (11.2 km/s) and Sun (618 km/s), computed.
- **GPS**: +45.7 μs/day from weaker gravity, −7.2 μs/day from orbital speed (orbit radius 26,560 km), net 38.5 μs/day
  ≈ 11.5 km/day if ignored; spoken as "about forty-six … about seven … kilometers every day".
- **Horizon tides across 2 m**: 2.1×10⁷ g for 10 M☉ ("about twenty million g") and 1.3×10⁻⁴ g for Sgr A*
  ("about a ten-thousandth of g").
- **Longest proper time from horizon to singularity**, πGM/c³: 62 s for Sgr A* ("about a minute") and 0.15 ms for
  10 M☉. The narration says firing engines "can't turn you around"; it does not claim engines always shorten the
  time (see Lewis & Kwan 2007, *No way back*, PASA 24, 46).
- **S2**: P = 16.05 yr, e = 0.886, a = 1020 AU (GRAVITY 2018), so Kepler's law gives 4.1×10⁶ M☉ and a pericentre
  speed of 7,700 km/s ("thousands of kilometers per second").
- **Kerr spin-up**: a fixed angular momentum with I ∝ r² gives ω ∝ 1/r²: shrinking ×3 spins up ×9.
- **History**: Neptune 1846; the 1919 eclipse; Einstein's "happiest thought" (1907); Laplace 1796; Wheeler's
  "black hole" 1967; Gravity Probe B 2011; Bekenstein 1972; GW150914 at ≈ 1.3 billion light-years, ≈ 0.2 s visible.
- **Stellar burn times** for a 25 M☉ star (Woosley, Heger & Weaver 2002): hydrogen ~7 Myr, silicon ~1 day.

## Rounding and wording choices

- **Sgr A\* mass**: the brief's "about four million" (4.0×10⁶ M☉) is used throughout; GRAVITY measures ≈ 4.3×10⁶.
- **Shadow size**: (3√3/2)·2 r_s across = 2.6 × the horizon diameter; spoken "about two and a half times wider".
- **TOV limit**: "probably somewhere around two to three solar masses", shown as an orange band marked "uncertain".
- **Page time**: the schematic model S_rad = min(κ(1 − S_BH), S_BH) with κ = 1 puts the turnover where half the
  black hole's entropy is gone (0.65 of the lifetime). Page's photon-and-graviton value κ ≈ 1.48 moves it earlier
  (≈ 0.54 of the lifetime); the film labels its curves "schematic".
- **Embedding diagrams** are of the spatial slice only, and the narration says so ("much of what makes an apple fall
  is the warping of time").

## Misconceptions the film avoids (from the brief's table)

Time does not stop for the infaller; black holes do not suck in everything nearby; nothing special happens locally
at the horizon; light does not slow down; Hawking radiation does not come from inside; the singularity is not
asserted to be a physical point; Hawking radiation is not claimed detected; the information paradox is not
claimed solved.

## Brief's references

NASA — *Anatomy of a Black Hole*; APS — *Penrose's seminal proof*; LIGO — GW150914; EHT — first images;
Hawking 1976 — *Black holes and thermodynamics*; Almheiri et al. 2021 — *The entropy of Hawking radiation*;
Almheiri et al. — *The Page curve of Hawking radiation from semiclassical geometry*.

## Documentary review — 2 December 2026

The original 35 sequences are retained in 21 public scenes, with all 235 beats and twelve chapters. Original-sequence IDs in the scientific checks remain unchanged; public narration/cue files use the merged numbers. The 23-page supplied brief is a creative and scientific reference. Its closing statement that no animation code is included describes the brief, not a restriction on this requested implementation.

Clarified idealized spherical-star comparisons, Neptune's recognition rather than its first accidental sighting, and the difference between a Newtonian estimate and a relativistic causal horizon. The metric's purpose is explained without asking viewers to memorize it. Kerr's displayed radius is the Boyer–Lindquist coordinate radius; it does not directly measure proper distance across the horizon. The finite interior-time example is explicitly the non-rotating model. Ordinary-matter entropy scaling assumes comparable conditions. Unitarity preserves state distinctions; it does not make arbitrary nonorthogonal states perfectly distinguishable. The Page curve returning to zero assumes an initially pure complete system, and its precise turnover depends on the model. Quantum-gravity discreteness remains a theoretical proposal.

Primary references consulted for the review:

- [Matt Visser: The Kerr spacetime](https://arxiv.org/abs/0706.0622), for coordinate radii and intrinsic horizon geometry.
- [NASA: Neptune’s discovery](https://www.nasa.gov/history/175-years-ago-astronomers-discover-neptune-the-eighth-planet/), for prediction versus earlier unrecognized sightings.
- [Einstein Online: space and time inside a black hole](https://eo.aei.mpg.de/en/spotlight/changing_places/), on the Schwarzschild causal structure and limits of the classical description.
- [EHT Collaboration: first M87 results](https://arxiv.org/abs/1906.11238), distinguishing the observed emission ring and shadow from the event horizon.
- [Almheiri et al.: The entropy of Hawking radiation](https://arxiv.org/abs/2006.06872), for the fine-grained entropy and unitary-evaporation context of island calculations.
- [LIGO: GW150914](https://ligo.org/science-summaries/GW150914/), for the detection and radiated-energy account.
- [Manim Astronomy documentation](https://github.com/hassamrajpoot/manim-Astronomy), reviewed as an optional graphics plugin; the existing computed geometry is retained.

The 3D theory panels, spin network, foam, Planck-area colouring and Hawking quanta are teaching illustrations, not observed microscopic structure. The accretion-disk view remains a primary-image approximation, not a full relativistic ray tracer. Review frames, sampled layout and timing reports, original-file backups and focused native previews are stored in `output/review/2026-12-02/`. A full-resolution episode and recorded-voice synchronization require a separate production render/audio pass.
