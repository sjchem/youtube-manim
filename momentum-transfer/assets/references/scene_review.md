# Scene review: Momentum Transfer (Transport Phenomena, Part 01)

Data Alchemist × eduX, Episode 1. The revised episode runs 20:31 across
19 scenes, with 2,676 narrated words.

**Central question.** Halve the pipe's diameter at the same flow, and the pump must push
16 times harder when both flows stay laminar. Scene 01 asks why and scene 15 (15:24)
answers it: 4 × 2 × 2 = 16 = 2⁴.

## Collaboration and visual revision

- Scene 01 opens on a 3D pump cutaway with a spinning impeller and tracers.
  The shot leads into the two-pipe comparison, and the countdown ends at the
  pressure-drop reveal.
- Scene 02 uses the creator's revised narration. The supplied channel logos
  head the pipe cutaway and flowsheet panels. The narration closes with an
  invitation to subscribe for the next episode on heat transfer.
- Scene 04 uses matching 3D trays for the water and honey race. Both gates
  release together and an on-screen note marks the accelerated honey motion.
- Scene 05 shows the gas crossing counts, forward-speed bars and downward
  momentum takeaway one at a time beside the simulation.
- Scene 15 animates the diameter change, velocity profile and 3D pipe
  geometry. The wall-stress caption sits below the pipes, and the Reynolds
  number label has space above the laminar band.
- Scenes 10, 12, 14, 17 and 18 emphasise the diagrams and engineering
  interpretation. Scene 14 uses the projected 3D stage to show the forces
  on the circular end face and around the curved wall.
- Scene 18 hands off to the existing eduX pipe-sizing tutorial. The
  YouTube package links to the verified HYSYS and DWSIM videos.
- The PDF provided background for the episode outline and worked example.
  The revised narration, display credits and on-screen priorities follow
  the creator's request.

The original storyboard was reviewed across all 19 scenes. The revised scenes
passed the 15 fps motion and safe-area audit. Before the new narration beat
was added, the 30 fps timing audit assembled all 19 scenes in 1,224.30 seconds
with no leftover objects. The Scene 02 and Scene 14 videos
were rendered at 854 × 480 and checked for expected duration. Both are silent
because the project contains no voiceover recordings.

## 2026-12-14 first-build review

What changed during the review pass, scene by scene:

- **05:** a "seeded toy model" label now sits on the gas box. The tallies come from a seeded
  simulation, not from kinetic theory.
- **08:**
  - The dash cartoon is replaced by a computed start-up profile (PlateView).
  - The water/honey race runs on a real-time tracker labelled "slow motion".
  - The pull arrows sit on the plates.
  - The countdown sits beside the question, not over the race.
- **09:**
  - The bars, carry text and graph labels no longer overlap.
  - Graph names are scaled one by one, so they don't drift.
- **10:**
  - The 3D pipe is turned less and zoomed in, so the dye paraboloid reads.
  - The flow tag leaves before the u(r) equation arrives.
- **11:**
  - The dye thread is denser (560 particles), so it no longer looks dashed.
  - Particles are clipped softly with tanh, so they no longer pile up at the wall.
  - A byline replaces the medallion caption.
- **12:**
  - A probe sweep and pin-by-pin waits fill the 8.8 s of dead padding.
  - The chips moved left and the "wins" text sits to their right.
- **13:**
  - Eddy swirls fade by stroke opacity: `set_opacity` filled them into blobs.
  - The tangent picture became "speed gained across the same thin layer", with the other
    arrows dimmed.
- **14:**
  - The heat disc rings fade in outer-first, because draw order had painted it solid.
  - The thermometer barely moves (+0.008 °C), which is the honest picture.
  - The unit is written "°C".
  - A longer ramp fills the old padding.
- **15:**
  - Tally slots fade out before their rows fade in.
  - The tally moved inside the frame.
  - The ratio is computed (`fx(M.ratio)`), not typed.
- **16:**
  - The pipe body is stored, so it fades properly.
  - The pipe leaves before Darcy–Weisbach arrives.
  - The 64/Re line starts on the axis.
  - Curve keys and bars are re-spaced.
- **17:** the table rows are re-spaced.
- **18:**
  - Card details are right-aligned inside the frame.
  - The hot-wall teaser is longer, which fixes the duration mismatch.
  - Indicate gets more room.

No narration text changed during the review, so the exports from `main.py export --beats`
are current.

## One row per scene

| # | Length | Prediction / prompt | Real example | Hero visual | Checks | Caveats |
|---|---|---|---|---|---|---|
| 01 | 68 s | "Twice? Four times?" (halve D, same Q) | 100 m × 10 cm process pipe and pump | Pump pushing flow; gauges 16 → 256 kPa | data: ×16, kPa values | Laminar process liquid assumed (stated) |
| 02 | 43 s | — | The two channels' roles (HYSYS, DWSIM) | Two-channel bridge, three pillars | — | Collaboration card |
| 03 | 73 s | "What happens to the two speeds?" | Two trains swapping sandbags | Sandbags crossing; speeds meet at 8 m/s | contract: total momentum conserved, speeds converge without overshoot | Trains are an analogy |
| 04 | 58 s | "Which reaches the bottom first?" | Water vs honey on a slope | Sheared layers sliding | data: honey ≈ 7000× water; contract: slope runs downhill | Honey viscosity illustrative |
| 05 | 81 s | — | Water 20 → 80 °C; air 20 → 100 °C | Seeded gas: crossers carry momentum down | models: seeded run; down-crossers faster | **Toy model**, labelled on screen |
| 06 | 60 s | "Does the whole film move at once?" | Sliding plate on an oil film | Start-up profile diffusing (exact series) | contract: arrows horizontal and monotone at every time | Slow motion, labelled |
| 07 | 76 s | — | 0.1 Pa·s liquid, 2 mm gap, 0.4 m/s | Double V / halve h → 2F | data: 200 /s, 20 Pa, 10 N | Sign convention spoken once |
| 08 | 74 s | "Which bottom layer feels the pull first?" | 1 cm race: water vs honey | Two start-up profiles side by side | data: ≈100 s vs 0.02 s, 5000× | Non-Newtonian curves illustrative |
| 09 | 62 s | "Predict the profile's shape" | Water at the pipe wall | Magnified wall molecules, cylinder balance | contract: τ(r) straight and balances the push | Steady, fully developed flow (stated) |
| 10 | 74 s | — | Dye injected across a pipe | **3D** dye disc stretching into a paraboloid | contract: paraboloid holds ½ the cylinder | Laminar only |
| 11 | 46 s | — | Reynolds' 1883 dye experiment | Dye thread → wave → eddies | contract: dye stays in the tube; turbulent fills more than the wave | Dye motion illustrative, labelled |
| 12 | 76 s | — | Process liquid (Re 500), water main (Re 100 000) | Two clocks; log-time race; Re line | data: 0.2 s/100 s, 2300/4000 | Clocks "not to scale"; limits are rough |
| 13 | 46 s | "Pointier or flatter?" | Turbulent water main | Eddies flatten parabola to the 1/7 profile | contract: 1/7 above parabola for s ≥ 0.2; 82 % vs 50 % | 1/7 law is empirical |
| 14 | 76 s | Why does the pressure fall? | 16 kPa over the 100 m pipe | Plug balance; heat disc | data: τw = 4 Pa, +0.008 °C; contract: gauges fall downstream | Adiabatic heating estimate |
| 15 | 88 s | **Challenge:** "Is the flow still laminar?" | Halved pipe | ¼ area, ×4 speed, ×8 wall stress, 2⁴ tally | data: ×16, 16 → 256 kPa, Re 500 → 1000; contract: speed factor = area ratio | Answer to the central question |
| 16 | 84 s | — | Water in smooth vs steel pipe | Computed Moody chart; pump 63 W → 1 kW | data: 32×, ≈28×, ≈33×; contract: 64/Re line, bars 28 < 32 < 33 | Colebrook shown, not taught |
| 17 | 53 s | — | Momentum, heat and salt in water | Same erfc spreading three ways | data: ν ≈ 7× α, ≫ D; contract: three panels share one erfc shape | Diffusivities at room temperature |
| 18 | 66 s | The ×16 question returns | HYSYS flowsheet (eduXinsight) | Recap cards; hot-wall lattice teaser | — | Flowsheet schematic, labelled |
| 19 | 9 s | — | — | Subscribe card | — | — |

## Validation at hand-over

| Check | Result |
|---|---|
| `momentum_models.verify()` | OK |
| `momentum_data` | 47 spoken numbers, 24 claims: OK |
| `visual_contract_audit` | 200 checks: OK. Negative test: a triangular profile fails scene 10's half-cylinder contract |
| timing, layout | Per scene, 15 fps: every scene OK, 0 layout issues (`--motion --safe-area`); contact sheets viewed |
| `main.py check` (full) | exit 0: models, data, 200 contracts, transform cleanup (3), narration audit, timing at 15 and 30 fps (19/19 OK), full film 1212.67 s vs 1213 s planned with 0 stray mobjects, layout `--motion` 0 issues in all 19 scenes |
| native preview | Scene 10 at 480p15: 74.26 s; frames at 22, 40 and 58 s checked by eye (3D paraboloid, equation panel, tracer profile) |
