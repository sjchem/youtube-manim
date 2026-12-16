# Scene review: Heat Transfer (Transport Phenomena, Part 02)

Data Alchemist × eduX, Episode 2. The first build runs 20:40 across 21
scenes, with 2,668 narrated words (about 129 words per minute).

**Central question.** How can a 1 mm layer of deposit dramatically reduce an
industrial heat exchanger's performance? Scene 01 shows the effect (U 484 →
142 W/(m²·K), −71 % in this example). Scene 16 (15:15) explains it: the
deposit adds 5 units of resistance to a wall that had 2.07, and takes 42 K of
the 60 K drop.

## 2026-12-16 first-build review

Every scene was checked straight after it was written: timing at 15 fps,
`layout_audit --motion --safe-area`, a storyboard every third play and a
contact sheet viewed by eye. What changed during that pass, scene by scene:

- **01:** the exchanger stage's closure captured a rebound variable (a crash
  with mismatched shapes). Tubes became lit drums with wider pitch, and the
  near tubes are cut away so the bundle reads in depth.
- **03:** the mug and its arrows were hidden behind the bath fill. They are
  now brought to the front and added explicitly.
- **04, 06, 07, 09:** crowded labels were moved, ticks dropped or replaced by
  TeX ticks, and sub-30 pt text was split into lines or chips.
- **08:** ρc_p in Lato rendered as "pc_p", so the symbols moved into MathTex.
- **09:** 6 s of padding was filled with `finish(fill=…)`; the prediction
  question was split over two lines.
- **10:** the law box overlapped the T_s/T_∞ labels, so the flow panel was
  pulled left and the box fitted to width. The log-axis exponents were enlarged.
- **11:**
  - The inflow and velocity-profile arrows were invisible: `VecArrow(live=False)`
    never redraws after `grow_in`.
  - Computed θ bands now show the warmed air with the thermal edge.
  - Sideways temperature profiles that read poorly were dropped.
- **12:**
  - The four-fluid plate was enlarged and its labels moved to a clear right column.
  - The race lanes stored a helper as `lane.depth`, which clobbered Mobject's
    `depth` property. It is now `front_depth`; the visual-contract audit found it.
- **13:** "×40" and "drawn to scale" crowded neighbours, so they were moved;
  banding seams in the panel cells were closed.
- **14:** the predict chain is tinted per segment with gaps; the equations
  moved left so "electric circuit" stays inside the frame.
- **15–16:**
  - Layer names are staggered: steel below the wall, the deposit on a second tier.
  - The drop labels sit beside, not on, the staircase.
  - The cliff arrow moved into the empty hot-film band.
- **17:** the option cards no longer cover the "now" bar.
- **18:** lever arrows crossed the chips, so each chip now flashes its term in
  the equation instead.
- **19:** the bar labels split into two lines; pressure drop is now cyan, so
  it no longer matches pumping power's gold.
- **20:** the table columns were re-spaced; the recap lattice and film panel
  were enlarged.

No narration text changed during the review after the first export, so the
files written by `main.py export --beats` are current.

## One row per scene

| # | Length | Prediction / prompt | Real example | Hero visual | Checks | Caveats |
|---|---|---|---|---|---|---|
| 01 | 70 s | "How much can 1 mm take away? 10 %? 30 %?" | A plant shell-and-tube exchanger | **3D** exchanger, deposit sleeves growing; U bars 484 → 142 | data: 484, 142, 71 %; contract: sleeve grows with deposit | "illustrative example", 71 % "in this example" |
| 02 | 39 s | — | eduX: equipment design, HYSYS, DWSIM | Episode 1 recap; three live pillars | — | Collaboration card |
| 03 | 70 s | "Which holds more thermal energy?" | Tea at 80 °C, bath at 40 °C | Cup dips in; readouts meet at 40.1 °C | data: ×200, ×600; contract: hot → cold, bath barely moves | Energy measured above 20 °C |
| 04 | 68 s | — | Gas between walls; metals | Seeded gas with counted crossings; lattice + electrons | data: crossings balance; contract: molecules in box, right-movers carry more | **Toy model**, labelled; lattice schematic |
| 05 | 44 s | — | A campfire | Rod, plumes, rays, one at a time | — | Radiation set aside, said aloud |
| 06 | 50 s | "Which handle burns?" | Steel and wooden spoons in tea | Warmth racing up the spoons (erfc, fast motion) | data: 48 °C vs 20 °C; contract: monotone, steel ≥ wood | Idealised: side losses ignored |
| 07 | 67 s | — | 1 mm walls of steel and wood; a k ladder | Slab whose gradient doubles; log ladder | data: 30 000 vs 300 W/m²; contract: flux ratio = k ratio | Sign of Fourier's law explained |
| 08 | 60 s | — | Steel vs wood spoons again | Bucket chain (exact solution); ν and α panels | data: ×40; contract: small buckets lead | Bucket chain is an analogy, labelled |
| 09 | 68 s | "At the surface, is the air moving?" | Blowing on coffee | Magnified film thinning 2.6 → 0.65 mm, parcels | data: film values; contract: film ∝ 1/h | Film model, "magnified" |
| 10 | 66 s | — | Coffee in still and moving air | Bars 600 vs 2 400; the h-range chart | data: 600, 2 400, ×4; contract: ranges ordered | Ranges from Incropera Table 1.1 |
| 11 | 52 s | "Thicker or thinner?" | Cool air over a hot plate | Parcels at Blasius speed, θ bands, both edges | data: claim; contract: edges thicken, δ_t ≈ 1.15 δ, arrows ∝ 1/√x | Laminar plate; illustrative scale |
| 12 | 69 s | "Which reaches further?" | Water; liquid sodium coolant; process oil | √Pr race; four-fluid thermal-layer morph | data: 2.64, Pr values; contract: depth ratio √Pr, order Na > air > water > oil | Sodium layer clipped at the frame top |
| 13 | 61 s | — | Water in a 2.4 cm tube | Still vs flowing panels; to-scale film ring that thins | data: Nu 40, 0.6 mm, ×1.7; contract: film × Nu = D | Turbulent tube flow for ×1.7 |
| 14 | 62 s | "Which one controls the heat flow?" | Electric circuit; garden hose | Circuit ↔ heat twin; resistance bar; hose bottleneck | contract: bars ∝ R, longest is the deposit; hose continuity | Bars are the fouled wall, unlabelled until 16 |
| 15 | 70 s | — | 1 m² of exchanger wall | Resistance bar built up; temperature staircase | data: 1, 0.07, 2.07, 484; contract: staircase monotone, drops add to 60 K | Schematic widths; tube corrections named |
| 16 | 61 s | "Where does the total land?" | The fouled exchanger | 2.07 → 7.07 bars; U 484 → 142; the 42 K cliff | data: 0.2, 75, 5, 71 %; contract: deposit drop > all the rest | **Answer to the central question** |
| 17 | 63 s | **Challenge:** "Which helps most?" (A/B/C) | Copper tubes; kettle limescale | Three fix bars against "now" | data: 143, 152, 484; contract: copper < double h < clean | Kettle illustrative, labelled |
| 18 | 80 s | — | A shell-and-tube exchanger, 50 m² | **3D** exchanger; computed counterflow profiles; area squares | data: 100/45/20/40, 60/25, 40, 50, 3.4; contract: profiles, gap open, LMTD between ends | F = 1 assumed (pure counterflow) |
| 19 | 54 s | "What else rises?" | Baffled exchanger; eduX tutorials | Shell cutaway with zig-zag flow; trade bars; balance | data: 1.7, 3.4, 6.7; contract: path through baffle windows, bars ordered | Exponents for turbulent smooth tubes |
| 20 | 59 s | The mystery returns | Dye in water (Episode 3) | 3D exchanger; Newton / Fourier / Fick rows; spreading dye | — | Dye cloud illustrative |
| 21 | 9 s | — | — | Subscribe card | — | — |

## Validation at hand-over

| Check | Result |
|---|---|
| `heat_models.verify()` | OK |
| `heat_data` | 53 spoken numbers, 22 claims: OK |
| `visual_contract_audit` | 48 checks: OK. Negative test: swapping the copper and double-h fixes and reversing the h ranges fails scenes 10 and 17 |
| timing, layout | Per scene, 15 fps: every scene OK, 0 layout issues (`--motion --safe-area`); contact sheets viewed |
| `main.py check` (full) | exit 0: maths, models, data, 48 contracts, transform cleanup (3), narration audit, timing at 15 and 30 fps (21/21 OK), full film 1,239.80 s vs 1,240 s planned with 0 stray mobjects, layout `--motion --safe-area` 0 issues in all 21 scenes |
| `compileall`, `main.py list`, `main.py chapters` | OK; 21 scenes, 10 chapters (00:00 … 19:32) |
| native preview | Scene 16 at 480p15: 60.66 s (planned 60.7 s); frames at 20, 33 and 47 s checked by eye (prediction and countdown, bars and −71 %, the 42 K cliff) |

Not done: full-film render, narration recording and audio sync, commit.
