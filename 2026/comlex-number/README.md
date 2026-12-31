# Complex Numbers Visualized — From Imaginary Numbers to Euler's Formula

*Visualized Mathematics — Master Class* · a visual lesson for Class 11–12
students (NCERT Mathematics Class XI, "Complex Numbers and Quadratic
Equations"), their teachers, and curious viewers. It runs about 28 minutes and
follows on from the Trigonometry Master Class.

**Central question:** *how can multiplication turn an arrow?* The opening arrow is stretched by 2, flipped by −1 and turned by i. The
answer lands in scene 15, around the middle of the lesson: multiplying by w rotates
by arg w and scales by |w|. Lengths multiply, angles add, and i is the multiplier
with length 1 and angle 90°. Scene 22 returns to the question:
*complex multiplication is geometry disguised as algebra.*

The film has 23 scenes, grouped into the brief's nine YouTube chapters:

1. the gap in the real numbers
2. inventing i, a short Bombelli puzzle and the powers of i
3. the complex plane
4. arithmetic (addition, multiplication, conjugate, division)
5. modulus and argument
6. multiplication as rotation
7. polar form and De Moivre
8. Euler's formula, including the helix and e^{iπ} + 1 = 0
9. applications and the synthesis

This is a visual introduction with short worked examples and prediction pauses.
Students need basic arithmetic; unfamiliar trigonometric notation is explained
through distance, heading and shadows before it appears as a formula. Complex logarithms, complex calculus, roots of unity and
the power-series proof of Euler's formula are left out on purpose. The lesson
labels Euler’s small-turn experiment as visual intuition, with proof left for another lesson.

| File | What it is |
|---|---|
| [concept_summary.md](concept_summary.md) | The mathematics on one page, with the on-screen values and sources |
| [animation_plan.md](animation_plan.md) | Scene-by-scene visual plan with film timestamps (generated from the scene docstrings) |
| [narration_script.md](narration_script.md) | Full timestamped narration, clean prose (generated) |
| [narration_script_tagged.md](narration_script_tagged.md) | The same narration with sparse ElevenLabs v3/v4 delivery tags (generated) |
| [narration_cues.md](narration_cues.md) | Per-scene timing plan: word count, estimated speech, visual pause per beat (generated) |
| [youtube_package.md](youtube_package.md) | Titles, description with chapters, tags, thumbnail, pinned comment |
| [assets/references/scene_review.md](assets/references/scene_review.md) | Dated review of all 23 scenes |
| [assets/references/Complex_Numbers_Visualized_Masterplan.pdf](assets/references/Complex_Numbers_Visualized_Masterplan.pdf) | The brief |

## Why Manim Community Edition, not ManimGL

ManimGL is installed in the `youtube` pyenv env. But the shared
`../../themes/oceanic_next.py`, which gives every video on the channel its look, is
written against Manim CE (`manim_themes`), and one `FullVideo` render cannot mix
engines. So the lesson is built on **Manim CE 0.22**.

Its single 3D moment, the e^{iθ} helix seen end-on, from the side and from above
in scene 20, uses the projected engine in `manim_scenes/stage3d.py`. That gives
depth-sorted, perspective geometry inside an ordinary `Scene`, with crisp text
and none of `ThreeDScene`'s fixed-in-frame pitfalls.

No Manim plugin is used:

- The complex plane, arrows, arcs, the test "house" and the carried grid are
  small props in `manim_scenes/complex_props.py`.
- Every prop maps a complex number to the screen through one function,
  `ComplexPlane.p(z)`, which is what lets the visual contract audit check them.

## Setup

```bash
# from the repository root (one level up)
pyenv activate youtube            # or any Python 3.10+ env with Manim CE 0.19–0.22
pip install -r comlex-number/requirements.txt
cd 2026/comlex-number
```

System requirements (ffmpeg, LaTeX with dvisvgm, cairo/pango, the Lato font) are
listed at the top of [requirements.txt](requirements.txt). `config.py` adds the
repository root to `sys.path`, so `themes/` imports work from this sub-folder.
(The folder name `comlex-number` is kept as created.)

## Commands

```bash
python main.py list                 # all 23 scenes with film timestamps and lengths
python main.py chapters             # the 9 YouTube chapter markers
python main.py preview 13           # fast 480p15 preview of one scene
python main.py scene 13             # one scene at 1080p30
python main.py preview all          # every scene as separate previews
python main.py preview full         # the whole film at preview quality
python main.py render               # the whole film at 1080p30 (FullVideo)
python main.py check                # every audit (see Validation)
python main.py export --beats       # regenerate scripts, ElevenLabs text, cue sheets, animation plan
python main.py audio-check          # recorded narration vs scene lengths
```

**Final 1080p render** (one file, the whole film):

```bash
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/full_video.py FullVideo
```

Render output goes to `media/` (ignored by git). `output/` holds storyboards and
audit logs. A full 1080p render takes hours on a laptop, so preview single scenes
first.

### Individual scenes — 480p previews (854 × 480, 15 fps)

```bash
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_01_hook.py Scene01Hook
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_02_number_line.py Scene02NumberLine
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_03_inventing_i.py Scene03InventingI
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_04_powers_of_i.py Scene04PowersOfI
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_05_complex_plane.py Scene05ComplexPlane
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_06_quadrants.py Scene06Quadrants
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_07_addition.py Scene07Addition
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_08_multiplication.py Scene08Multiplication
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_09_conjugate.py Scene09Conjugate
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_10_division.py Scene10Division
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_11_modulus.py Scene11Modulus
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_12_argument.py Scene12Argument
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_13_times_i.py Scene13TimesI
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_14_stretch_turn.py Scene14StretchTurn
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_15_two_dials.py Scene15TwoDials
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_16_polar_form.py Scene16PolarForm
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_17_angles_add.py Scene17AnglesAdd
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_18_de_moivre.py Scene18DeMoivre
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_19_small_turns.py Scene19SmallTurns
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_20_euler_identity.py Scene20EulerIdentity
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_21_applications.py Scene21Applications
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_22_synthesis.py Scene22Synthesis
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_23_subscribe.py Scene23Subscribe
```

### Individual scenes — 2K / 1440p (2560 × 1440, 30 fps)

```bash
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_01_hook.py Scene01Hook
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_02_number_line.py Scene02NumberLine
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_03_inventing_i.py Scene03InventingI
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_04_powers_of_i.py Scene04PowersOfI
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_05_complex_plane.py Scene05ComplexPlane
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_06_quadrants.py Scene06Quadrants
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_07_addition.py Scene07Addition
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_08_multiplication.py Scene08Multiplication
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_09_conjugate.py Scene09Conjugate
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_10_division.py Scene10Division
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_11_modulus.py Scene11Modulus
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_12_argument.py Scene12Argument
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_13_times_i.py Scene13TimesI
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_14_stretch_turn.py Scene14StretchTurn
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_15_two_dials.py Scene15TwoDials
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_16_polar_form.py Scene16PolarForm
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_17_angles_add.py Scene17AnglesAdd
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_18_de_moivre.py Scene18DeMoivre
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_19_small_turns.py Scene19SmallTurns
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_20_euler_identity.py Scene20EulerIdentity
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_21_applications.py Scene21Applications
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_22_synthesis.py Scene22Synthesis
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_23_subscribe.py Scene23Subscribe
```

For 1080p30, replace `-ql --fps 15 -r 854,480` with `-qh --fps 30 -r 1920,1080`
(or use `python main.py scene NN`).

## How the project is organised

```
comlex-number/
├── main.py                # CLI: list, chapters, preview, scene, render, check, export, audio-check
├── config.py              # palette (colour = quantity), fonts, render settings; durations come from narration.py
├── narration.py           # the script: (spoken text, visual hold) beats → beat times and scene lengths
├── narration_delivery.py  # sparse ElevenLabs delivery tags (each anchor must occur once in its scene)
├── manim_scenes/
│   ├── common.py          # the visual grammar: lifecycle, type, arrows, chips, boxes, readouts, plots, closing card
│   ├── complex_props.py   # ComplexPlane (p(z) ↔ screen), arrows, arcs, legs, the house, the carried grid, cnum
│   ├── stage3d.py         # projected 3D engine (scene 20's helix)
│   ├── scene_01_hook.py … scene_23_subscribe.py
│   └── full_video.py      # FullVideo: all 23 scenes in order, one deterministic render
├── utils/
│   ├── complex_models.py  # every worked example and picture as a small dataclass; verify() checks them
│   ├── complex_data.py    # every spoken number recomputed, turned into words, found in the script
│   ├── visual_contract_audit.py  # drawn geometry obeys the mathematics (iz ⟂ z, arcs end on arrows, …)
│   ├── math_utils.py, render_helpers.py
│   ├── timing_audit.py    # every scene lands on its exact length (no frames rendered)
│   ├── layout_audit.py    # text collisions, frame edges, safe area, title expiry (sampled mid-animation)
│   ├── narration_audit.py # every beat is speakable in its window
│   ├── transform_cleanup_audit.py
│   └── narration_export.py, voiceover.py, storyboard.py, contact_sheet.py
└── assets/ (audio, images, narration, references, sounds, textures), media/, output/
```

### Colour = quantity

| Colour | Hex | Always means |
|---|---|---|
| cyan | `#42D9EB` | real part, real axis |
| purple | `#B79AFF` | imaginary part, imaginary axis |
| gold | `#F8CE59` | the number z, its modulus, a boxed result |
| orange | `#FF9F43` | a second number / the multiplier w |
| green | `#78D98B` | the outcome of an operation, a check that passes |
| rose | `#F78FB3` | angles and arguments (not purple, so an angle never reads as an imaginary part) |
| red | | a trap or a wrong step |

### Rules that keep picture, voice and model in agreement

1. **Worked values come from the model.** `utils/complex_models.py` holds the
   examples used by the visuals and their mathematical checks:
   - x + 3 = 1 → −2; 2x = 1 → ½; x² = 2 → √2 ≈ 1.414.
   - Bombelli: x³ = 15x + 4; opposite imaginary pieces cancel to the real answer 4.
   - The trap √−4·√−9 = −6, not 6.
   - i³⁵ = −i, and the challenge i²⁰²⁶ = −1.
   - Quadrant points: 3 + 2i, −2 + 3i, −3 − 2i, 2 − 3i.
   - Addition and subtraction: (2 + i) + (1 + 2i) = 3 + 3i; (3 + 2i) − (1 + i) = 2 + i.
   - Multiplication: (2 + i)(1 + i) = 1 + 3i.
   - Conjugate: 3 − 2i, with z + z̄ = 6 and z z̄ = 13.
   - Division: (3 + 2i)/(1 + i) = 2.5 − 0.5i.
   - Modulus: |3 + 4i| = 5.
   - Argument: arg(3 + 4i) ≈ 53.13°; the calculator trap arg(−3 − 4i) ≈ −126.87°.
   - Quarter turn: i(2 + i) = −1 + 2i.
   - The multiplier 1 + i: stretch by √2 and turn 45°.
   - The dials: 60°, 1.5, then 1.3 at 135°.
   - Polar form: the point 1 + √3 i has distance 2 and heading 60°.
   - 2∠30° × 3∠60° = 6i.
   - De Moivre: (1 + i)⁶ = −8i, and the challenge (1 + √3 i)⁶ = 64.
   - Euler walks: compare n = 4, 8, 16, 64; the last endpoint has modulus about 1.08.
   - Euler’s identity: a half turn takes 1 to −1, then adding 1 returns to 0.
   - Quantum outcome probabilities: 36% + 64% = 100%.

   `python -m utils.complex_models` runs 114 checks, and
   `python -m utils.complex_data` finds all 93 spoken values, plus 13
   claims, in the script.
2. **The drawing obeys the mathematics.** `python -m utils.visual_contract_audit`
   builds the props from the scenes' own planes and checks 177 contracts without
   rendering. Examples:
   - an arrow's tip is p(z);
   - the parallelogram closes;
   - z̄ is a mirror image;
   - the modulus circle has radius 5 units;
   - the argument arcs end on their arrows;
   - iz ⟂ z with equal length, and the house keeps every side and angle;
   - every dial setting scales by |w| and turns by arg w;
   - De Moivre's dots sit 30° apart on the unit circle;
   - the Euler walks end at the model's points;
   - the helix projects to a circle, a sine and a cosine.

   Deliberately broken versions of these contracts (the top-view sign flipped,
   iz turned the wrong way) make the audit fail.
3. **Narration drives timing.**
   - Each beat's window is its words at 2.65 words/s plus a scaled visual hold
     (`HOLD_SCALE = 0.7`).
   - Scenes wait on `beat(scene, t, i)` and end with `finish()`, which keeps
     something moving to the last frame.
4. **Live objects are never `.animate`d.**
   - Arrows, arcs and the house follow `ValueTracker`s through `live()`
     rebuilds.
   - The stage changes only through `Param` tweens (`stage.turn`, `stage.fade`).
   - Updaters are cleared before anything fades.

## Recording the narration (ElevenLabs v4, cloned voice)

1. `python main.py export --beats` writes these files:
   - `assets/narration/elevenlabs/scene_XX.txt` (tagged)
   - `assets/narration/scene_XX.txt` (clean)
   - per-beat files
   - `narration_cues.md`
   - `assets/narration/cue_sheet.json`
2. Generate the audio one of two ways:
   - one clip per scene, saved as `assets/audio/scene_XX.wav` (or `.mp3`);
   - or record the beats separately (`assets/audio/scene_XX/beat_001.wav`, …)
     for cue-exact placement.
3. `python main.py audio-check` compares each clip with its scene. A clip longer
   than its window is refused rather than stretched. To retime, edit the holds in
   `narration.py` (or `HOLD_SCALE`); scene lengths and cue sheets follow.

**Pacing:** 3,647 words over about 27:40, about 132 words per finished minute.

- Time is reserved for predictions, visible turn-and-stretch experiments,
  comparing approximation paths and the 3D helix. Long symbolic derivations
  have been replaced by geometric explanations.
- Narration beat windows are checked by `python -m utils.narration_audit`.
- Tags such as `[pause]` guide delivery but do not fix durations in v4. Measure
  the real audio and adjust the holds before the final render.

## Validation

```bash
python -m compileall -q .           # syntax
python main.py check                # maths model, spoken numbers, visual contracts, transform cleanup, narration pace,
                                    # timing at 15 and 30 fps, FullVideo end to end, layout (mid-animation, safe area)
python -m utils.storyboard 15 --every 3 && python -m utils.contact_sheet scene_15
```

## Mathematical notes

* Notation follows NCERT:
  - z = a + ib with Re z = a and Im z = b (both real numbers, which the lesson
    stresses);
  - |z| = √(a² + b²);
  - the clockwise heading example uses the principal value −126.87°;
    equivalent headings differ by full turns;
  - the polar form is z = r(cos θ + i sin θ).
* The √a·√b = √(ab) rule is shown failing for two negatives (scene 03). It is
  not used anywhere with negative radicands.
* Euler's formula is made believable, not proven. The walk (1 + iπ/n)ⁿ → −1 is
  compared with the target circle, ending near modulus 1.08 for 64 steps.
  A note labels this visual intuition and leaves the proof for another lesson.
* The applications (scene 21) are labelled schematic or illustrative on screen:
  - the phase of 40° and the current amplitude are illustrative;
  - the three odd harmonics are the start of a square wave's Fourier series;
  - the amplitudes 0.6 and 0.8i are a textbook-style example.
* Bombelli's cubic, the 1572 date and the "imaginary" naming story are standard
  history (Bombelli, *L'Algebra*, 1572; Descartes' *La Géométrie*, 1637, for the
  word "imaginary").
* Sources:
  - NCERT Mathematics Class XI, Chapter 5, "Complex Numbers and Quadratic
    Equations";
  - T. Needham, *Visual Complex Analysis* (the multiplication-as-rotation-and-scaling
    viewpoint);
  - the brief in [assets/references/](assets/references/Complex_Numbers_Visualized_Masterplan.pdf).

## Review of this edition

The [scene review](assets/references/scene_review.md) records the checks and
changes for all 23 scenes.

- Scene headings fade after three seconds.
- Old labels leave before new ones arrive.
- Tick labels that collided with point labels were removed.
- Short equations follow the visual explanation; the longest derivations are omitted.

The nine-chapter outline of the brief is kept. Its timings are editorial,
derived from the narration. Recorded voice must be measured and matched before a
final render.
