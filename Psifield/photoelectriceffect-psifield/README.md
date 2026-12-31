# The Electron That Left Too Early

A **PsiField** documentary ([@PsiFieldPhysics](https://www.youtube.com/@PsiFieldPhysics)) for anyone curious, with no science
background needed. It runs **17:34** in 16 scenes (2,249 words, about 128 words per minute), in Manim Community Edition with a
projected 3D engine.

**Central question:** *Why can an electron escape from metal in very faint light?* The old model predicted months of waiting in the
film's example. The answer starts at **11:39** in scene 12. One photon can supply the energy to escape.

## What you will see

The hero is **one grain of Moon dust**. The film opens in January 1968 with a robot on the Moon, a line of light above the horizon
after sunset, and dust that may be floating because light knocks electrons out of it. Within the first 65 seconds the viewer has the
physics of the whole film: faint light, one electron, and it is already gone. The grain returns for the answer and for the ending.
The people in the story are Hertz, who found the effect and never knew what it was, and Millikan, who tested Einstein's idea for ten
years expecting it to fail.

| Chapter | Starts | Scenes | What happens | Takeaway for students |
|---|---|---|---|---|
| The dust that wouldn't fall | 00:00 | 01–02 | Surveyor 7, a glowing horizon, one grain, one electron | Light can charge dust by freeing electrons |
| The price of leaving | 01:41 | 03–04 | A coin becomes a sea of electrons; Hertz's two sparks | Work function: caesium 2.14 eV, platinum 5.65 eV |
| What a wave would do | 03:59 | 05 | 81 columns fill together | A wave needs about half a year in very faint light |
| Three broken promises | 05:07 | 06–08 | A race, a rainbow floor, a road through time | Brightness changes the number of electrons, colour changes their energy; the delay is below 3 billionths of a second |
| The reckless idea | 07:55 | 09–11 | Drops of light, a workshop in a glass bulb, five hills in a row | E = hν; stopping voltage grows in a straight line whose slope gives h |
| Why it didn't wait | 11:39 | 12–13 | Wave and photons side by side; two prizes and a rewritten memory | hν − φ = K_max |
| So what is light? | 14:17 | 14–15 | Dots become stripes; phone camera, solar panel, eye, Moon | Individual hits build an interference pattern |
| The last clock | 16:44 | 16 | Forty attoseconds; the grain again | Leaving takes a moment, about 10⁻¹⁷ s, not half a year |

Two equations appear, each after its picture: **E = hν** (scene 09) and **hν − φ = K_max** (scene 12).

| File | What it is |
|---|---|
| [concept_summary.md](concept_summary.md) | The story, the rules it follows, and what was left out |
| [animation_plan.md](animation_plan.md) | Scene-by-scene visual plan (generated) |
| [narration_script.md](narration_script.md) | Narration, clean prose (generated) |
| [narration_script_tagged.md](narration_script_tagged.md) | The same narration with delivery tags for a cloned voice (generated) |
| [narration_cues.md](narration_cues.md) | Per-beat timing (generated) |
| [youtube_package.md](youtube_package.md) | Titles, thumbnail, description, chapters, tags, pinned comment |
| [assets/references/science_notes.md](assets/references/science_notes.md) | The basis of every number and claim, with links |

## Setup

```bash
pip install -r requirements.txt     # the comments there list the system packages
python main.py list                 # scenes, start times, lengths
```

The film imports the shared theme `../../themes/psifield.py`, so keep the folder inside the repository. It uses Manim CE, not ManimGL,
because that theme is CE-only. No Manim plugin is needed.

- `manim_scenes/stage3d.py` is the projected 3D engine.
- `utils/moon_render.py` computes the Moon's surface, the grain and the suit cloth as pictures, frame by frame.
- `manim_scenes/moon_props.py`, `photo_props.py` and `machine_props.py` hold the props.

## Render

Run these commands from `photoelectriceffect-psifield/`. Each line produces a separate scene MP4 in playback order. Scenes with the
Moon (01, 15, 16) take longest, because every frame of the landscape is computed.

### 480p preview (854 × 480, 15 fps)

```bash
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_01_dust.py Scene01Dust
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_02_psifield.py Scene02PsiField
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_03_price.py Scene03Price
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_04_spark.py Scene04Spark
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_05_wave.py Scene05Wave
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_06_brighter.py Scene06Brighter
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_07_colour.py Scene07Colour
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_08_too_early.py Scene08TooEarly
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_09_reckless.py Scene09Reckless
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_10_machine_shop.py Scene10MachineShop
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_11_line.py Scene11Line
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_12_answer.py Scene12Answer
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_13_prizes.py Scene13Prizes
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_14_light.py Scene14Light
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_15_moon.py Scene15Moon
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_16_last_clock.py Scene16LastClock
```

### 2K master (2560 × 1440, 30 fps)

```bash
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_01_dust.py Scene01Dust
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_02_psifield.py Scene02PsiField
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_03_price.py Scene03Price
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_04_spark.py Scene04Spark
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_05_wave.py Scene05Wave
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_06_brighter.py Scene06Brighter
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_07_colour.py Scene07Colour
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_08_too_early.py Scene08TooEarly
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_09_reckless.py Scene09Reckless
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_10_machine_shop.py Scene10MachineShop
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_11_line.py Scene11Line
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_12_answer.py Scene12Answer
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_13_prizes.py Scene13Prizes
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_14_light.py Scene14Light
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_15_moon.py Scene15Moon
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_16_last_clock.py Scene16LastClock
```

Scene files appear under `media/videos/<scene_module>/480p15/` or `media/videos/<scene_module>/1440p30/`.

### Whole film

```bash
python main.py preview full
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/full_video.py FullVideo
```

## Record the narration

1. `python main.py export --beats` writes clean and tagged text per scene and per beat to `assets/narration/`.
2. Record one clip per scene (or per beat) and put the clips in `assets/audio/`.
3. `python main.py audio-check` compares the recordings with the planned lengths.

Scene lengths come from the words in `narration.py`. After any edit there, export again and re-render the scenes that changed.

## Checks

`python main.py check` runs everything, up to four checks at a time. `check quick`, `check timing` and `check layout` run one group.

- `utils/physics_models.py` computes every number; `utils/photo_data.py` fails if the narration stops matching them.
- `utils/visual_contract_audit.py` reads the drawn props back and compares them with the physics. `--negative` proves that it catches
  props that are wrong on purpose.
- The timing audit runs at 15 and 30 fps and for the full film; the layout audit samples text and props during motion.
- While editing one scene, `python -m utils.scene_check 07 --every 1` gives its timing, contact sheet and layout.

## Models, simplifications and omissions

**Pictures, not data**
- The Moon, the horizon glow, the grain and the suit are computed illustrations. The glow is drawn brighter and wider than the real
  one, which was a thin line a few centimetres to a few tens of centimetres above the ground.
- How dust really moves on the Moon is unsettled, and scenes 01 and 15 say so. Grains are drawn with plus signs; in the 2016
  laboratory model, some grains in the gaps between others collect negative charge instead.
- The paths of the hopping grains (scene 15) are invented. Only the height of a few centimetres comes from the experiment.
- The five hills and the straight line in scene 11 are drawn from Einstein's equation for caesium. They are not Millikan's data; he
  used sodium, potassium and lithium.
- Millikan's bulb keeps the wheel, the three metals, the knife and the magnet from his paper. Sizes and spacing are simplified.
- The medals in scene 13 are invented designs, not copies of the real Nobel medal.
- The LADEE probe, the eye, the phone and the chip are simplified and not to scale. The heart is counted from 330 simulated photons.
- Portraits show Einstein in 1947 and Millikan in 1923. The year beside a portrait dates the event, not the photograph.

**Computed, within a simple model**
- "About half a year" is an order-of-magnitude estimate, not a measurement: caesium, light of 10⁻⁵ W/m², energy shared equally by one
  electron per atom in the top five layers. "Months" in the opening is the same estimate applied loosely to dust.
- The columns, the race, the rainbow floor and the electrons on the hill follow their equations. Speeds are slowed enormously.

**Simplified in the words**
- "A red photon carries a little" and "red light does nothing" hold for one photon at a time. Intense lasers can free electrons with
  several photons together.
- Real metals show a spread of electron speeds; the film follows the fastest ones.
- Lawrence and Beams found an upper limit (less than about 3 billionths of a second), not the delay itself.
- The 2018 tungsten experiment estimated an exit time of about 40 attoseconds for conduction-band electrons. The value depends on which electrons are timed.
- The effect alone does not prove photons, and scene 14 says so.

**Left out:** saturation current and the full current–voltage curve, Compton scattering, the measured work functions of lunar soil, and
the maths of the wave estimate.
