# What Is a Black Hole Really? — Where Space and Time Break Down

A cinematic, animation-first documentary that follows one question from Newton's force to quantum gravity:
**what happens when general relativity and quantum mechanics must describe the same object?** It continues the
channel's quantum-field film into Hawking radiation, horizon entropy and the information paradox.

The edit is **40:22** across **21 render scenes** in the brief's **12 chapters** and **4 acts**, with
**5,707 spoken words** in **235 narration beats** (≈ 141 words per finished minute, inside the
brief's 140–150 target).

- [Concept summary](concept_summary.md) · [Animation plan](animation_plan.md) (generated)
- [Narration](narration_script.md) · [Tagged narration for ElevenLabs](narration_script_tagged.md) ·
  [Timing plan per scene](narration_cues.md) (all generated)
- [YouTube package](youtube_package.md) · [Science notes and sources](assets/references/science_notes.md)
- [Original brief](assets/references/creative_brief.pdf)

## What you will see

The film's black hole is **computed**, not painted: `cosmos.LensedHole` draws a thin accretion disk through
Schwarzschild light bending (Beloborodov's approximation), with Keplerian Doppler beaming and gravitational
redshift, around a shadow of exactly the critical impact parameter (3√3/2)r_s and a thin photon ring. Its far side
is lifted over the top of the shadow, as in ray-traced images. The same object returns from the first second to
the last shot, where the camera falls into its shadow.

Every other key picture is computed too: embedding diagrams of idealized spatial slices (Flamm’s paraboloid joined to a
uniform-density interior), exact Eddington–Finkelstein light cones tipping inward along an infall worldline, exact
null geodesics around the photon sphere, the closed-form infall and its ever-redder flashes, Kerr horizons,
ergosphere and frame-dragging rates, S2's Kepler orbit, a leading-order inspiral and its quadrupole wave pattern,
the Penrose diagram with its horizontal singularity, a reversible cat-map scramble and a schematic Page curve.

**Colour always means the same thing:** cyan = spacetime and ordinary geometry · gold = light · amber→white =
hot gas · purple = horizons, singularities, quantum fields and the extreme · teal = information · coral = mass-energy
and redshift · green = confirmed · red/orange = misconception, contradiction or breakdown · grey = scaffolding.

Scenes start directly on the animation (no recurring headings, following the house style set in the quantum-field
review); the title card appears once in the opening scene and returns at the end. Text is short and phone-sized (30 pt
minimum, equations scaled up), and every scene passes a safe-area audit that leaves room above player controls.

## Renderer and astronomy plugins

The channel's Oceanic theme (`themes/oceanic_next.py`) is written for Manim CE, so the film stays on CE. All 3D is
real 3D geometry on a projected **`Stage`** (`manim_scenes/stage3d.py`): bodies keep true 3D coordinates and are
turned, perspective-projected and depth-sorted every frame, which keeps spheres smooth, keeps captions plain 2D
objects and lets almost every shot keep moving.

Reviewed [manim-Astronomy](https://github.com/hassamrajpoot/manim-Astronomy), which offers celestial bodies,
orbits and illustrative spacetime grids. The film already has computed 3D geometry for its specific teaching
needs: lensing, embedding diagrams, horizon-regular light cones, Kerr geometry and causal diagrams. Keeping
these native models preserves the existing renderer and palette; no additional plugin is required.


## Setup

```bash
# from the repository root (youtube-manim/), in the environment with Manim CE:
pyenv shell youtube                     # or any env with: pip install -r black-hole/requirements.txt
cd 2026/black-hole
python main.py list                     # 21 scenes with timestamps
python main.py chapters                 # YouTube chapter markers
```

System packages: ffmpeg, a LaTeX distribution with `dvisvgm`, cairo/pango and the Lato font (see
`requirements.txt`). `config.py` and `main.py` add the repository root to `sys.path`, so the shared `themes`
package is found from inside this folder.

## Preview, render and check

Production renders use **4K UHD (3840 × 2160), 30 fps** for every scene and the full film.
`config.py` controls the `main.py` commands; project-local `manim.cfg` supplies the same defaults
for direct Manim renders. Quick previews stay at 854 × 480, 15 fps. The logical camera frame
and composition are consistent at both resolutions.

```bash
python main.py preview 8           # horizon and light cones, 480p15
python main.py scene 8             # horizon and light cones, 4K30
python main.py scene all           # all 21 scenes, separately, at 4K30
python main.py preview all         # every scene, separately, at 480p15
python main.py preview full        # the whole film at 480p15
python main.py render              # the whole film at 4K30  -> media/videos/full_video/2160p30/FullVideo.mp4
python main.py check               # models, spoken numbers, pacing, timing (15 + 30 fps), full film, safe-area layout
python main.py export --beats      # narration scripts, ElevenLabs text, cue sheets, animation plan, chapters
python main.py audio-check         # recorded narration vs scene lengths
```

Review tools that never render video:

```bash
python -m utils.storyboard 8 --every 3     # stills of each composition -> output/storyboard/
python -m utils.contact_sheet scene_08      # tile them into one sheet
python -m utils.layout_audit 8 --motion --safe-area
python -m utils.timing_audit 8 --fps 30
```

### Every scene at 480p · 854 × 480 · 15 fps

```bash
manim -ql --fps 15 -r 854,480 manim_scenes/scene_01_opening_mystery.py Scene01OpeningMystery
manim -ql --fps 15 -r 854,480 manim_scenes/scene_02_from_newton_to_freefall.py Scene02FromNewtonToFreefall
manim -ql --fps 15 -r 854,480 manim_scenes/scene_03_geometry_and_collapse.py Scene03GeometryAndCollapse
manim -ql --fps 15 -r 854,480 manim_scenes/scene_04_from_dark_stars_to_black_holes.py Scene04FromDarkStarsToBlackHoles
manim -ql --fps 15 -r 854,480 manim_scenes/scene_05_death_of_a_massive_star.py Scene05DeathOfAMassiveStar
manim -ql --fps 15 -r 854,480 manim_scenes/scene_06_remnants_and_black_hole_families.py Scene06RemnantsAndBlackHoleFamilies
manim -ql --fps 15 -r 854,480 manim_scenes/scene_07_radius_of_no_return.py Scene07RadiusOfNoReturn
manim -ql --fps 15 -r 854,480 manim_scenes/scene_08_horizon_and_causality.py Scene08HorizonAndCausality
manim -ql --fps 15 -r 854,480 manim_scenes/scene_09_clocks_and_falling_observers.py Scene09ClocksAndFallingObservers
manim -ql --fps 15 -r 854,480 manim_scenes/scene_10_tides_and_crossing.py Scene10TidesAndCrossing
manim -ql --fps 15 -r 854,480 manim_scenes/scene_11_spin_and_frame_dragging.py Scene11SpinAndFrameDragging
manim -ql --fps 15 -r 854,480 manim_scenes/scene_12_accretion_and_stellar_orbits.py Scene12AccretionAndStellarOrbits
manim -ql --fps 15 -r 854,480 manim_scenes/scene_13_light_waves_and_first_images.py Scene13LightWavesAndFirstImages
manim -ql --fps 15 -r 854,480 manim_scenes/scene_14_horizon_entropy.py Scene14HorizonEntropy
manim -ql --fps 15 -r 854,480 manim_scenes/scene_15_hawking_radiation.py Scene15HawkingRadiation
manim -ql --fps 15 -r 854,480 manim_scenes/scene_16_evaporation.py Scene16Evaporation
manim -ql --fps 15 -r 854,480 manim_scenes/scene_17_information_paradox.py Scene17InformationParadox
manim -ql --fps 15 -r 854,480 manim_scenes/scene_18_page_curve_and_islands.py Scene18PageCurveAndIslands
manim -ql --fps 15 -r 854,480 manim_scenes/scene_19_singularities.py Scene19Singularities
manim -ql --fps 15 -r 854,480 manim_scenes/scene_20_quantum_spacetime.py Scene20QuantumSpacetime
manim -ql --fps 15 -r 854,480 manim_scenes/scene_21_synthesis_and_close.py Scene21SynthesisAndClose
```

### Every scene at 4K · 3840 × 2160 · 30 fps

```bash
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_01_opening_mystery.py Scene01OpeningMystery
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_02_from_newton_to_freefall.py Scene02FromNewtonToFreefall
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_03_geometry_and_collapse.py Scene03GeometryAndCollapse
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_04_from_dark_stars_to_black_holes.py Scene04FromDarkStarsToBlackHoles
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_05_death_of_a_massive_star.py Scene05DeathOfAMassiveStar
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_06_remnants_and_black_hole_families.py Scene06RemnantsAndBlackHoleFamilies
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_07_radius_of_no_return.py Scene07RadiusOfNoReturn
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_08_horizon_and_causality.py Scene08HorizonAndCausality
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_09_clocks_and_falling_observers.py Scene09ClocksAndFallingObservers
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_10_tides_and_crossing.py Scene10TidesAndCrossing
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_11_spin_and_frame_dragging.py Scene11SpinAndFrameDragging
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_12_accretion_and_stellar_orbits.py Scene12AccretionAndStellarOrbits
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_13_light_waves_and_first_images.py Scene13LightWavesAndFirstImages
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_14_horizon_entropy.py Scene14HorizonEntropy
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_15_hawking_radiation.py Scene15HawkingRadiation
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_16_evaporation.py Scene16Evaporation
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_17_information_paradox.py Scene17InformationParadox
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_18_page_curve_and_islands.py Scene18PageCurveAndIslands
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_19_singularities.py Scene19Singularities
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_20_quantum_spacetime.py Scene20QuantumSpacetime
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_21_synthesis_and_close.py Scene21SynthesisAndClose
```

### The full film at 4K

```bash
manim -qk --fps 30 -r 3840,2160 manim_scenes/full_video.py FullVideo
```

`full_video.py` plays the 21 public scenes in order inside one Scene; each lands on its exact derived length and fades
out completely, and every random element is seeded from `config.SEED`, so two renders are frame-for-frame equal.

## Merged render structure

All **35 original sequences** and **235 beats** are preserved in **21 public render scenes**. The twelve chapters
and four acts retain their story boundaries. [The merge map](assets/references/scene_merge_map.md) identifies
each original sequence. Fewer render jobs simplify editing; they do not reduce the computational cost of
rendering the same forty-minute film by the same proportion.

The opening questions and closing synthesis use one prompt at a time. Display labels are shortened, the disk
uses smoother tonal shading, and stars have restrained glows. The quantum-spacetime comparison and spin
network now use moving 3D geometry. The full metric clears before its coefficient graph, which uses a compact
legend. No recurring scene titles are added. Camera margins and lower caption clearance remain consistent.

## Recording the narration (ElevenLabs v4, cloned voice)

`narration.py` holds every spoken word as beats of `(text, visual hold)`. A beat's window is its words at 2.75
words per second (slightly slower than the narrator's ~2.86) plus its hold; scene lengths are **derived** from
these windows, so script and picture cannot drift. `narration_delivery.py` adds sparse delivery tags
(`[short pause]`, `[pause]`, `[long pause]` and a few emotional cues) without changing the words — the exporter
refuses any tag that would.

- **Use the new 01–21 numbering** for recordings. Old 01–35 clips need remapping; updated narration needs new recordings.
- Each JSON cue records `source_segment` and `source_beat`, so original recordings can be identified.
- Clean text per scene: `assets/narration/scene_XX.txt`; tagged: `assets/narration/elevenlabs/scene_XX.txt`.
- Optional per-beat text: `assets/narration/beats/` and `assets/narration/elevenlabs/beats/`.
- `narration_cues.md` is the timing plan: per scene, its word count, estimated speech time, and for every beat the
  start time, estimated speech and the visual pause that follows it. `assets/narration/cue_sheet.json` holds the same.

After generating audio, place `assets/audio/scene_XX.wav` (or per-beat `assets/audio/scene_XX/beat_001.wav` …) and run
`python main.py audio-check`. Tags guide delivery but do not fix timing: if a clip runs long, lengthen that beat's
hold in `narration.py` (or tune `HOLD_SCALE`), re-run `python main.py check`, and re-export; never speed up the voice.
Matching audio is attached automatically when a scene renders.

## Project layout

```text
black-hole/
├── main.py                  CLI: list, chapters, preview, scene, render, check, export, audio-check
├── config.py                canvas, palette with meanings, type scale, derived durations, chapters, theme
├── narration.py             every spoken word, cut into timed beats (durations derive from here)
├── narration_delivery.py    sparse ElevenLabs delivery tags
├── scene_structure.py       21 public groups and 35 original sequence IDs
├── manim_scenes/
│   ├── common.py            lifecycle (beats, cues, fades), type, chips, plots, portraits, subscribe card
│   ├── stage3d.py           the projected 3D stage and its bodies (balls, meshes, tubes, glow dots …)
│   ├── cosmos.py            black-hole props: LensedHole, Starfield, light cones, wells, clocks, figures
│   ├── full_video.py        the whole film as one Scene
│   ├── assembly.py          composes original sequences into public scenes
│   ├── segments/            all 35 original sequences, preserved in order
│   └── scene_01_… scene_21_…  one file per public render scene
├── utils/
│   ├── physics_models.py    every number and computed picture (no Manim import)
│   ├── bh_data.py           checks every spoken number and on-screen claim against the models
│   ├── math_utils.py        rotations, projection, hulls, colour
│   ├── render_helpers.py    safe-frame fitting
│   ├── timing_audit.py · layout_audit.py · narration_audit.py · storyboard.py · contact_sheet.py
│   ├── narration_export.py  scripts, cue sheets, animation plan, chapter block
│   └── voiceover.py         attaches recorded narration
└── assets/ (audio, images, narration, references, sounds, textures) · media/ · output/
```

## Models and simplifications (stated honestly)

- **Lensed disk** — primary image only, Beloborodov's light-bending approximation, a thin Keplerian disk from the
  ISCO with a schematic emissivity and a swirling texture. A faithful sketch, not a GR ray tracer. The EHT shots use
  the same model and are labelled "model, not the EHT image".
- **Embedding diagrams** show the curvature of *space* only (the narration says time is warped too). The two-star
  comparison uses uniform-density interior and Flamm exterior spatial sections. Its shrinking sequence illustrates
  increasing compactness; it is not a dynamical stellar-collapse calculation.
- **Light cones, infall, messages** — exact Schwarzschild results in ingoing Eddington–Finkelstein coordinates; some
  diagrams use unequal axis scales, applied consistently to cones, rays and worldlines.
- **Escape-speed throws, Kepler orbits, Lane–Emden star, binding-energy curve** — textbook models (liquid-drop formula).
- **Inspiral and chirp** — leading-order shapes, not a fit to GW150914's data.
- **Hawking quanta, the vacuum sheet, spacetime foam and the cube's glowing faces** are pictures, not mechanisms;
  the pair-creation story is shown and explicitly flagged as a cartoon.
- **Page curve** — the simplest schematic model (min of radiation and black-hole entropy), labelled "schematic".
- **Cat map** — a reversible scrambler used as a metaphor for unitary evolution, not a model of a black hole.
- **Quoted values** — Sgr A* ≈ 4 million Suns (the brief's rounding; GRAVITY gives ≈ 4.3 million), M87* 6.5 billion
  Suns, TOV limit "around 2–3 Suns, uncertain", burn times for a 25-Sun star, S2's period and eccentricity,
  GW150914's three radiated Suns, EHT dates and distances.

`python -m utils.bh_data` recomputes every number the narrator says (61 phrases) and 30 on-screen or spoken claims
from these models; `python -m utils.physics_models` checks the models themselves.
