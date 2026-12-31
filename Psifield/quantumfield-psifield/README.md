# What Is a Quantum Field Made Of?

*One question, all the way down.* A **PsiField** documentary ([@PsiFieldPhysics](https://www.youtube.com/@PsiFieldPhysics))
for anyone curious, with no science background needed. It runs **18:09** in 20 scenes (2,354 words, about 130 words
per minute), in Manim Community Edition with a projected 3D engine.

**Central question:** *everything is made of something, so what is a quantum field made of?* The answer arrives around **14:31** in scene 17. Quantum fields have no known smaller parts.
The crystal analogy in scene 18 shows why physicists keep looking.

## What you will see

The hero is a **3D apple**. It opens the film, comes apart into dust, atoms and fields, and returns at the end.

| Chapter | Starts | Scenes | What happens | Takeaway for students |
|---|---|---|---|---|
| What is an apple made of? | 00:00 | 01–02 | An apple dissolves into dust, atoms, quarks, and at last a ripple | Nothing smaller has ever been found inside an electron or a quark |
| What is a field? | 01:15 | 03–05 | A room of temperature points; Faraday's lines in 3D; light runs through nothing | A field is a value at every point; light needs no ether (1887, 1905) |
| Ripples that come in lumps | 04:09 | 06–08 | A staircase of energy; stripes built one electron at a time; one note, many times | E = hf; one electron at a time still makes stripes (1989) |
| Why matter feels solid | 06:58 | 09–10 | A fingertip presses on an apple; mirror ripples vanish into light | Pauli's rule (1925) and electric forces help matter resist compression; the positron (1932) |
| Particle families, one universe | 08:52 | 11–14 | Four particle families share one space; protons collide; the Higgs valley; a proton's mass | Quark masses are about 1 % of a proton; the rest is energy |
| The restless vacuum | 12:36 | 15–16 | Simulated vacuum measurements vary; two plates are pushed together | Casimir (1948): half the gap, 16 times the pressure |
| What is a field made of? | 14:20 | 17–19 | The answer; a crystal that fools its own creature; strings and quantum links | Electron magnetism tests the theory at roughly one part in a trillion |
| Back to the apple | 17:17 | 20 | The apple again, now as something the fields are doing | Things are made of fields |

There are two equations on screen, each after its picture: **E = hf** (scene 06) and **E = mc²** (scene 14).

| File | What it is |
|---|---|
| [concept_summary.md](concept_summary.md) | The story, the rules it follows, and what was cut |
| [animation_plan.md](animation_plan.md) | Scene-by-scene visual plan (generated) |
| [narration_script.md](narration_script.md) | Narration, clean prose (generated) |
| [narration_script_tagged.md](narration_script_tagged.md) | The same narration with delivery tags for a cloned voice (generated) |
| [narration_cues.md](narration_cues.md) | Per-beat timing (generated) |
| [youtube_package.md](youtube_package.md) | Titles, thumbnail, description, chapters, tags, pinned comment |
| [assets/references/science_notes.md](assets/references/science_notes.md) | The source of every number and claim |

## Setup

```bash
pip install -r requirements.txt     # the comments there list the system packages
python main.py list                 # scenes, start times, lengths
```

The film imports the shared theme `../../themes/psifield.py`, so keep the folder inside the repository. It uses Manim CE, not
ManimGL, because that theme is CE-only. No Manim plugin is needed.

## Render

Run these commands from `quantumfield-psifield/`. Each line produces a separate scene MP4 in playback order.

### 480p preview (854 × 480, 15 fps)

```bash
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_01_apple.py Scene01Apple
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_02_psifield.py Scene02PsiField
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_03_numbers.py Scene03Numbers
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_04_lines.py Scene04Lines
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_05_light.py Scene05Light
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_06_steps.py Scene06Steps
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_07_ripples.py Scene07Ripples
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_08_identical.py Scene08Identical
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_09_solid.py Scene09Solid
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_10_mirror.py Scene10Mirror
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_11_seventeen.py Scene11Seventeen
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_12_talk.py Scene12Talk
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_13_higgs.py Scene13Higgs
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_14_weight.py Scene14Weight
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_15_vacuum.py Scene15Vacuum
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_16_casimir.py Scene16Casimir
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_17_answer.py Scene17Answer
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_18_phonon.py Scene18Phonon
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_19_deeper.py Scene19Deeper
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_20_home.py Scene20Home
```

### 2K master (2560 × 1440, 30 fps)

```bash
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_01_apple.py Scene01Apple
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_02_psifield.py Scene02PsiField
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_03_numbers.py Scene03Numbers
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_04_lines.py Scene04Lines
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_05_light.py Scene05Light
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_06_steps.py Scene06Steps
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_07_ripples.py Scene07Ripples
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_08_identical.py Scene08Identical
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_09_solid.py Scene09Solid
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_10_mirror.py Scene10Mirror
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_11_seventeen.py Scene11Seventeen
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_12_talk.py Scene12Talk
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_13_higgs.py Scene13Higgs
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_14_weight.py Scene14Weight
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_15_vacuum.py Scene15Vacuum
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_16_casimir.py Scene16Casimir
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_17_answer.py Scene17Answer
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_18_phonon.py Scene18Phonon
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_19_deeper.py Scene19Deeper
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_20_home.py Scene20Home
```

Scene files appear under `media/videos/<scene_module>/480p15/` or `media/videos/<scene_module>/1440p30/`.

### Whole film

```bash
python main.py preview full
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/full_video.py FullVideo
```

Look for `FullVideo.mp4` under `media/videos/full_video/` in the folder for the selected preset.

## Record the narration

1. `python main.py export --beats` writes clean and tagged text per scene and per beat to `assets/narration/`.
2. Record one clip per scene (or per beat) and put the clips in `assets/audio/`.
3. `python main.py audio-check` compares the recordings with the planned lengths.

Scene lengths come from the words in `narration.py`. After any edit there, export again and re-render the scenes that changed.

## Checks

`python main.py check` runs the maths, model, spoken-number, narration, timing (15 and 30 fps, and full film) and layout checks.
Numbers are computed in `utils/physics_models.py`; `utils/field_data.py` fails if the narration stops matching them.

## Models, simplifications and omissions

**Pictures, not data**
- Field sheets are 2D drawings of fields that fill 3D space. Height stands for the field's value. The film says so in scenes 11 and 17.
- Electrons are drawn as wave packets with a visible bump. A real electron's field is not an ordinary height you could photograph.
- The Higgs valley (scene 13) is schematic, as are electron clouds, proton interiors and collision tracks.
- The electron layers in scene 09 follow the order 2, 8, 8, and are drawn as rings to show the order in which the states fill.
- The swing, stadium wave, piano and North Pole are analogies. The first three carry an "analogy" chip on screen.

**Computed, within a simple model**
- Magnet: two opposite poles. Stripes: ideal two-slit pattern, with seeded random dots.
- Empty space (scenes 15, 16, 19): seeded samples of a free field's lowest state on a small patch with a cutoff. Scene 15 holds each sample independently.
  Motion between samples is a visual transition.
- Casimir pressure: ideal parallel plates at zero temperature. The 1997 experiment used a plate and a curved lens.
- The crystal's wave: a lattice with nearest-neighbour springs.

**Simplified in the words**
- "Seventeen" is the usual count of particle kinds. It does not count colours, antiparticles or separate gluons, and other counts are possible.
- "The Higgs gives the electron its mass" is the Standard Model account. Neutrino masses are left out.
- Solidity comes from the exclusion rule working together with electric forces. The film stresses the rule.
- "One percent" uses the quark masses quoted at 2 GeV. The split between quarks and energy depends on that convention.
- The Standard Model treats its fields as fundamental. The question of a deeper description remains open.
- Strings are taken to be about one Planck length. Their real size, if they exist, is unknown.

**Left out:** spin, renormalisation, Feynman diagrams, symmetry breaking in detail, the weak force, dark matter, and the
cosmological-constant problem.
