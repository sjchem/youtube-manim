# How Does Matter Actually Curve Spacetime?

A **30:00 public-audience documentary** with **24 separately renderable scenes**,
**seven story chapters**, **3,476 spoken words** and **144 visual beats**.
The narration assumes no algebra or knowledge of relativity. It connects a
falling stone, an orbiting astronaut, clocks, light and measurements.

## The story

- 00:00 Falling, orbiting and Newton's connection (scenes 01–03).
- 03:10 Einstein's falling laboratory and the meaning of weight (04–06).
- 07:00 Clocks, light signals and measuring geometry (07–10).
- 12:00 Curvature, tides and natural paths (11–14).
- 17:00 Matter, energy and the relationship with geometry (15–18).
- 21:00 Mercury, lensing, GPS and gravitational waves (19–22).
- 27:00 What remains open, followed by the closing synthesis (23–24).

## Authoring and recording

`public_story.json` owns the spoken text and editorial scene durations.
`narration.py` derives beat starts and distributes visual holds. Speech is
budgeted at 144 words per minute; the final film averages about 116 words per
minute, including roughly six minutes of visual pauses and transitions.

Record the **new** text: the older narration does not match this edit.
`assets/narration/scene_XX.txt` contains clean scene prose. The `elevenlabs/`
folder contains optional delivery tags. Record individual beat files from the
`beats/scene_XX/` folders for the most reliable alignment. The JSON cue sheet
and `narration_cues.md` give speech windows and intended visual holds.
Generate the recording without speeding up the voice; measure its duration
and use `python main.py audio-check` before the final render.

## Visual design

The active choreography is `manim_scenes/public_visuals.py`. Existing public
module and class names remain stable, so rendering scene 02 still uses the
same command. Some internal filenames retain the old mathematical titles;
the scene list, recording files and animation plan display the new titles.

Earths use the NASA texture on lit projected 3D spheres. Orbits and light
rays are split into short depth-sorted pieces. Open laboratory models are lit
3D cutaways. Captions occupy a reserved bottom band; explanatory notes use a
separate upper band. There are no repeated scene headings. A single equation
appears briefly, without derivation, in scene 18.

Clock-rate differences, tidal motion and the sheet are deliberately enlarged
and labelled. The clock framework depicts measurements, not physical rods;
its deformation is schematic. The rubber sheet is explicitly limited and
then fades. Ray paths, lensing images and the wave detector are explanatory
diagrams, not high-accuracy relativistic simulations. The quantum ending
presents an open question, not an experimentally confirmed microscopic model.

## Render and verify

### Every scene at 4K UHD · 3840 × 2160 · 30 fps

Run from `space-time/` with the `youtube` environment active:

```bash
cd /home/santanu/code/sjchem/youtube-manim/2026/space-time
pyenv shell youtube
```

Each command renders one scene from the revised 30-minute film:

```bash
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_01_opening_mystery.py Scene01OpeningMystery
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_02_newtons_gravity.py Scene02NewtonsGravity
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_03_einstein_challenges_newton.py Scene03EinsteinChallengesNewton
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_04_light_time_interval.py Scene04LightTimeInterval
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_05_worldlines.py Scene05Worldlines
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_06_equivalence_principle.py Scene06EquivalencePrinciple
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_07_tides.py Scene07Tides
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_08_curvature_from_inside.py Scene08CurvatureFromInside
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_09_intrinsic_curvature.py Scene09IntrinsicCurvature
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_10_metric.py Scene10Metric
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_11_geodesics_and_orbits.py Scene11GeodesicsAndOrbits
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_12_geodesic_equation.py Scene12GeodesicEquation
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_13_clocks_and_redshift.py Scene13ClocksAndRedshift
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_14_time_makes_things_fall.py Scene14TimeMakesThingsFall
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_15_energy_is_the_source.py Scene15EnergyIsTheSource
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_16_pressure_and_stress_energy.py Scene16PressureAndStressEnergy
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_17_matter_talks_to_geometry.py Scene17MatterTalksToGeometry
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_18_field_equations.py Scene18FieldEquations
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_19_coupling_lambda_newton.py Scene19CouplingLambdaNewton
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_20_empty_space_curvature.py Scene20EmptySpaceCurvature
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_21_mercury_and_light.py Scene21MercuryAndLight
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_22_gps_and_waves.py Scene22GpsAndWaves
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_23_quantum_frontier.py Scene23QuantumFrontier
manim -qk --fps 30 -r 3840,2160 manim_scenes/scene_24_synthesis_and_close.py Scene24SynthesisAndClose
```

### Full film at 4K

```bash
manim -qk --fps 30 -r 3840,2160 manim_scenes/full_video.py FullVideo
```

The full-film output is `media/videos/full_video/2160p30/FullVideo.mp4`.
Without recordings in `assets/audio/`, the renders contain the animation only.

### Preview and checks

From `space-time/`, using the Manim CE environment:

```bash
python main.py list
python main.py chapters
python main.py preview 2
python main.py scene 2
python main.py scene all
python main.py render
python main.py check
python main.py export --beats
python main.py audio-check
```

Production defaults are **3840 × 2160 at 30 fps**; previews use 854 × 480 at
15 fps. All 24 scenes use the same logical framing and safe caption margins.
The full film plays the same scene functions and closes each scene cleanly.

`python -m utils.layout_audit --motion --safe-area` checks moving captions
and marked geometry. Storyboards and native previews supplement the audit
for composition, occlusion, and animation quality. It is not a guarantee of
pixel-perfect separation for every possible recording or future edit.

## Earlier material

The earlier 41:33 script, scene map and publishing package are preserved in
`assets/references/advanced_cut/`. Its 43 source sequences remain in
`manim_scenes/segments/` for reference and reuse. Those old sequences are not
part of this public cut and are not maintained as independent render targets.
The active map is 24 sequences in 24 public scenes.

See [animation plan](animation_plan.md), [narration](narration_script.md),
[YouTube package](youtube_package.md), and
[science notes](assets/references/science_notes.md). NASA image provenance
remains in `assets/textures/sources.json`.
