# What Is the Higgs Boson Really?

*The mystery of the God particle.* A **40:08 documentary for a general audience**
in **22 separately renderable public scenes**, built from **38 authored sequences**
with **205 narration beats** and **5,249 spoken words**. It follows the creative
brief in `idea/For idea.pdf` (copied to `assets/references/creative_brief.pdf`),
its five acts and fifteen chapters, and loosely the storytelling rhythm of the
example video the brief came with. The narration carries the explanation. Familiar relations such as E₀ = mc²
and F = ma appear briefly; the Yukawa, Higgs-potential, atom-size and invariant-mass
formulas are replaced by visual comparisons and short verbal cues.

## The story

| Time | Chapter | Public scenes |
|---|---|---|
| 00:00 | The mystery of the God particle | 01 |
| 01:07 | The day physics changed forever (4 July 2012, Higgs in the audience) | 02 |
| 03:34 | What actually is mass? (mass is not weight; rest energy) | 03 |
| 05:58 | The problem that puzzled physicists (four forces, heavy W and Z) | 04 |
| 08:42 | An invisible field filling the universe | 05–06 |
| 11:47 | How particles acquire mass (the party, honey vs coupling, the mass ladder) | 07–08 |
| 15:09 | Spontaneous symmetry breaking (pencil, magnet) | 09 |
| 17:14 | The Mexican hat (energy landscape, hump, hat) | 10–11 |
| 20:21 | When the universe acquired masses | 12 |
| 22:32 | What is the Higgs boson really? (the ocean and the ripple) | 13 |
| 25:04 | The hunt at CERN (collider, detectors, the bump, five sigma) | 14–16 |
| 30:21 | The greatest misconception (≈ 99 % of your mass is not from the Higgs) | 17–18 |
| 33:12 | A universe without the Higgs | 19 |
| 35:06 | The mysteries the Higgs left behind (couplings, neutrinos, dark matter, hierarchy, self-coupling, vacuum stability, Higgs factories) | 20–21 |
| 38:59 | The structure of nothing | 22 |

The hero image is the **violet Higgs sea**, a field sheet whose height is the
field's value. It opens the film, rises off the dashed zero plane in chapter 5,
cools into place in chapter 9, is struck to make the boson in chapter 10, drains
to zero in the thought experiment and carries the closing title.

## Renderer and plugins

Manim Community Edition 0.22 in the repo's `youtube` pyenv environment, with the
shared Oceanic Next theme (`manim-themes`). It is not ManimGL: the theme is
CE-only. No Manim plugins are used. The 3D work runs on the projected `Stage`
engine in `manim_scenes/stage3d.py` (depth-sorted Mesh, Tube, Ball and Grid
bodies with an orbiting camera), which keeps every scene a plain `Scene` that
both preview and 4K renders treat the same way. Physics plugins such as
manim-physics are not needed: the rolling ball (RK4 on the energy landscape), the
falling pencil (an inverted pendulum), the curling tracks and the simulated
histogram are integrated in `utils/physics_models.py`, so each picture follows
the equation it illustrates.

## Setup

```bash
cd /home/santanu/code/sjchem/youtube-manim/2026/higgs-boson
pyenv shell youtube          # or: ~/.pyenv/versions/youtube/bin/python
pip install -r requirements.txt
```

System packages: ffmpeg, a LaTeX distribution with dvisvgm, cairo/pango headers
and the Lato font (see `requirements.txt`).

## Render

Review samples: [3D motion preview](output/review/2026-12-06/3d_motion_preview.mp4) ·
[Scene 11 at 4K](output/review/2026-12-06/scene_11_4k.png).
The full film has not been rendered in 4K; the revised narration text needs a fresh recording.

Scene 14 uses the same hollow detectors and beam occlusion as Scene 1 in both
collider views. Its commands below include `--disable_caching` so a fresh render
uses the corrected shared geometry. Add that flag when re-rendering a scene after
changes to shared models.

### All 22 scenes at 480p (854 × 480, 15 fps)

Copy this block to render all preview scenes in order:

```bash
cd /home/santanu/code/sjchem/youtube-manim/2026/higgs-boson
pyenv shell youtube
manim -ql --fps 15 -r 854,480 manim_scenes/scene_01_mystery.py Scene01Mystery
manim -ql --fps 15 -r 854,480 manim_scenes/scene_02_discovery_day.py Scene02DiscoveryDay
manim -ql --fps 15 -r 854,480 manim_scenes/scene_03_what_is_mass.py Scene03WhatIsMass
manim -ql --fps 15 -r 854,480 manim_scenes/scene_04_the_problem.py Scene04TheProblem
manim -ql --fps 15 -r 854,480 manim_scenes/scene_05_fields_and_ripples.py Scene05FieldsAndRipples
manim -ql --fps 15 -r 854,480 manim_scenes/scene_06_never_zero.py Scene06NeverZero
manim -ql --fps 15 -r 854,480 manim_scenes/scene_07_acquiring_mass.py Scene07AcquiringMass
manim -ql --fps 15 -r 854,480 manim_scenes/scene_08_mass_ladder.py Scene08MassLadder
manim -ql --fps 15 -r 854,480 manim_scenes/scene_09_symmetry_breaking.py Scene09SymmetryBreaking
manim -ql --fps 15 -r 854,480 manim_scenes/scene_10_energy_landscape.py Scene10EnergyLandscape
manim -ql --fps 15 -r 854,480 manim_scenes/scene_11_mexican_hat.py Scene11MexicanHat
manim -ql --fps 15 -r 854,480 manim_scenes/scene_12_early_universe.py Scene12EarlyUniverse
manim -ql --fps 15 -r 854,480 manim_scenes/scene_13_the_boson.py Scene13TheBoson
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_14_collider.py Scene14Collider
manim -ql --fps 15 -r 854,480 manim_scenes/scene_15_detection.py Scene15Detection
manim -ql --fps 15 -r 854,480 manim_scenes/scene_16_five_sigma.py Scene16FiveSigma
manim -ql --fps 15 -r 854,480 manim_scenes/scene_17_misconception.py Scene17Misconception
manim -ql --fps 15 -r 854,480 manim_scenes/scene_18_real_origin.py Scene18RealOrigin
manim -ql --fps 15 -r 854,480 manim_scenes/scene_19_without_higgs.py Scene19WithoutHiggs
manim -ql --fps 15 -r 854,480 manim_scenes/scene_20_mysteries.py Scene20Mysteries
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_21_vacuum_and_future.py Scene21VacuumAndFuture
manim -ql --fps 15 -r 854,480 manim_scenes/scene_22_conclusion.py Scene22Conclusion
```

### All 22 scenes at 2K / 1440p (2560 × 1440, 30 fps)

Here, 2K means the 16:9 YouTube format, 2560 × 1440. Copy this block to render
all scenes at that resolution:

```bash
cd /home/santanu/code/sjchem/youtube-manim/2026/higgs-boson
pyenv shell youtube
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_01_mystery.py Scene01Mystery
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_02_discovery_day.py Scene02DiscoveryDay
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_03_what_is_mass.py Scene03WhatIsMass
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_04_the_problem.py Scene04TheProblem
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_05_fields_and_ripples.py Scene05FieldsAndRipples
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_06_never_zero.py Scene06NeverZero
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_07_acquiring_mass.py Scene07AcquiringMass
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_08_mass_ladder.py Scene08MassLadder
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_09_symmetry_breaking.py Scene09SymmetryBreaking
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_10_energy_landscape.py Scene10EnergyLandscape
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_11_mexican_hat.py Scene11MexicanHat
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_12_early_universe.py Scene12EarlyUniverse
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_13_the_boson.py Scene13TheBoson
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_14_collider.py Scene14Collider
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_15_detection.py Scene15Detection
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_16_five_sigma.py Scene16FiveSigma
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_17_misconception.py Scene17Misconception
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_18_real_origin.py Scene18RealOrigin
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_19_without_higgs.py Scene19WithoutHiggs
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_20_mysteries.py Scene20Mysteries
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_21_vacuum_and_future.py Scene21VacuumAndFuture
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_22_conclusion.py Scene22Conclusion
```

`python main.py scene NN` renders one scene at the production setting
(3840 × 2160, 30 fps) and `python main.py preview NN` at 854 × 480, 15 fps.

### The full film

```bash
python main.py render                       # 4K30, several hours
manim -qk --fps 30 -r 3840,2160 manim_scenes/full_video.py FullVideo
```

The full film plays the same scene functions back to back. Without narration
files in `assets/audio/` the renders are silent.

### Checks

```bash
python main.py check            # models, spoken numbers, narration, timing at 15 and 30 fps, full film, layout
python main.py list             # scenes with start times
python main.py chapters         # YouTube chapter markers
python main.py export --beats   # narration scripts, ElevenLabs text, beat files, cue sheets, animation plan
python main.py audio-check      # recorded clips against scene lengths
python -m utils.storyboard 15 --every 3 && python -m utils.contact_sheet scene_15 --cols 5 --width 380
```

## Narration and recording

`narration.py` holds every beat as (text, hold weight). Each beat lasts its words
at the speaking pace plus a hold for the picture, and the scenes are choreographed
against those beat times, so the animation already waits for the voice. The film
averages about 131 spoken words per minute. That is a deliberately unhurried pace
for a general audience, with room for the 3D moves.

- `narration_script.md`: the clean script with time stamps.
- `narration_script_tagged.md` and `assets/narration/elevenlabs/`: the same words
  with sparse delivery tags (`[pause]`, `[curious]`, `[awed]`…) from
  `narration_delivery.py`. The export refuses tags that would change a word.
- `assets/narration/beats/scene_NN/`: one file per beat, for the most reliable
  alignment when recording with a cloned voice.
- `narration_cues.md` and `assets/narration/cue_sheet.json`: per beat, its start,
  word count, estimated speech and the visual hold.

Record without speeding up the voice. Put `scene_NN.mp3` (or `.wav`) in
`assets/audio/` and run `python main.py audio-check` before the final render.

## Layout

| Path | What it holds |
|---|---|
| `narration.py`, `narration_delivery.py`, `scene_structure.py` | words, delivery tags, the 38 → 22 merge |
| `config.py`, `main.py` | theme, colours, fonts, render settings; the command line |
| `utils/physics_models.py` | every number and computed curve (no Manim import), with `verify()` |
| `utils/higgs_data.py` | rebuilds each spoken number from the model and checks it is in the narration |
| `manim_scenes/segments/scene_NN_*.py` | the 38 authored sequences; each docstring describes its visuals |
| `manim_scenes/scene_NN_*.py` | the 22 public render scenes (`assembly.play_group`) |
| `manim_scenes/higgs.py` | film props: Higgs sea, hat, tokens, proton, detector, histogram, figures |
| `manim_scenes/stage3d.py`, `common.py` | projected 3D stage; beat timing and the type system |
| `assets/references/` | creative brief, merge map, science notes |

## Models and simplifications, stated honestly

Everything the narrator says as a number is computed in `utils/physics_models.py`
from PDG 2024 masses, LHC Higgs Cross Section Working Group rates and CODATA 2018
constants. `utils/higgs_data.py` checks 60 spoken numbers and 19 claims against
it. What is drawn, though, is often a picture rather than a measurement:

- **The Higgs sea** is a visual metaphor. Its height stands for the field's
  vacuum value (246 GeV, computed from the Fermi constant); the ripples are
  illustrative, not solutions of the field equation.
- **The party, honey and the ocean** are analogies, flagged on screen. The film
  says where each one breaks: mass is not friction, and the field does not slow
  anything that moves steadily.
- **The Mexican hat** is V = (r² − 1)² in units of the vacuum value; its height is
  scaled for the picture. The "cooling" hat is schematic. In the Standard Model
  the change near 160 GeV is a smooth crossover (lattice result), not a sharp
  transition, and the film says so in its labels.
- **Collider and detector** proportions follow CMS, but the rings, bunches and
  layers are drawn schematically. Charged tracks are computed circles for a 3.8 T
  field. The mass histogram is **simulated data**, labelled as such, generated
  from a falling background plus a 125 GeV peak. Its toy significance counter
  has been removed; the following scene explains the real statistical question.
- **Where your mass comes from** uses a 70 kg body of typical composition.
  "All your electrons ≈ 20 g" and "directly from the Higgs field < 1 kg"
  (electron plus valence-quark rest masses) are illustrative totals. The
  "quarks ≈ 1 % of a proton" slice is flagged on screen as a simplified picture,
  because mass in QCD does not split into neat slices.
- **A universe without the Higgs** is a thought experiment. Atom size ∝ 1/mₑ is the
  Bohr-radius scaling. The tilting proton–neutron balance is schematic.
- **The hierarchy ladder** is a true logarithmic scale up to the Planck energy.
  The pencil is an analogy, and naturalness is an open explanatory puzzle.
  The changing curve illustrates self-interaction; it is not a fitted potential.
- **Vacuum stability** is a sketch on a squeezed field axis
  (`pm.metastable_landscape`, labelled "schematic"). The real calculation runs
  the self-coupling up to around 10¹⁰ GeV and beyond. The answer depends on the
  top-quark mass and on unknown new physics, which is what the slider illustrates.
- **Future machines**: the High-Luminosity LHC is expected around 2030. The FCC
  ring (≈ 91 km, 2025 feasibility study) is drawn to scale against the LHC
  (26.7 km) and labelled "proposed".

## Images

Portraits are listed with sources and licences in
`assets/images/portrait_sources.json`. The photographs of Peter Higgs and
François Englert are by Bengt Nyman, licensed CC BY 2.0: credit them in the video
description (the text is in `youtube_package.md`). Newton, Einstein and Lederman
are public domain.

See the [animation plan](animation_plan.md), the [narration](narration_script.md),
the [YouTube package](youtube_package.md), the
[merge map](assets/references/scene_merge_map.md) and the
[science notes](assets/references/science_notes.md).
