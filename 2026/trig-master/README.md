# Trigonometry — The Complete Master Class

*Visualized Mathematics — Master Class* · one visual lesson for Class 11–12
students (NCERT/CBSE level), first-year college students and teachers. It joins
the two published parts of *Visual Trigonometry*
([Part 1](https://youtu.be/YJ_o45Lllcc), [Part 2](https://youtu.be/9whC6gNXqlI))
into a single 46:12 film, gives it a new 3D laboratory opening, keeps the
published lesson animations, and adds nine new chapters that the syllabus needs.

**Central question:** *how did a turn become a wave?* The hook (scene 01) asks it
with a 3D rotor and a glass recording panel. Scene 10 answers it on screen when the circle draws sin θ,
and the synthesis (scene 25) answers it aloud: a wave is the shadow of a turning
point.

**Arc, in 26 scenes:**
1. **The turn:** angle and radian → coordinates → ratios → six functions → exact values → unit circle → allied angles.
2. **The wave:** sine and cosine graphs → tan, cot, sec, cosec → amplitude, period and phase.
3. **Going backward:** inverse functions → principal values → general solutions.
4. **Identities:** one picture gives the identities → sin 15°, tan 15°, sin 3x → a sin x + b cos x.
5. **Triangles:** laws of sines and cosines → solving a triangle.
6. **The real world:** sound → beats → Fourier → Euler → synthesis.

| File | What it is |
|---|---|
| [concept_summary.md](concept_summary.md) | The mathematics in one page, with an on-screen values table and sources |
| [animation_plan.md](animation_plan.md) | Scene-by-scene visual plan with film timestamps (generated from the scene docstrings) |
| [narration_script.md](narration_script.md) | Full timestamped narration, clean prose (generated) |
| [narration_script_tagged.md](narration_script_tagged.md) | The same with sparse ElevenLabs v3/v4 delivery tags (generated) |
| [narration_cues.md](narration_cues.md) | Per-scene timing plan: words, estimated speech, visual pause per beat (generated) |
| [youtube_package.md](youtube_package.md) | Title, description with chapters, tags, thumbnail, pinned practice question |
| [assets/references/scene_review.md](assets/references/scene_review.md) | Dated review record, one row per scene |

## New opening preview

Scene 01 is a **74.2-second, 153-word** opening. The existing 3D rotor
and triangle sequence leads into two new exhibits before the Data Alchemist
welcome: a brass pendulum with a live angle trace, then a pulsing 3D heart
model beside an ECG monitor. Small pendulum swings are approximately
sinusoidal; the repeating ECG has a more complex shape.

[Watch the updated opening and see the key frames](output/new-opening-examples/index.html).
The matching voiceover is in [scene_01.txt](assets/narration/scene_01.txt).
Opening narration, its ten beat files and all later chapter timestamps have
been regenerated. Scenes 02–26 retain their narration and individual durations.

## What changed from the two published parts

| Master class | From | What happened |
|---|---|---|
| 01 Hook | new opening | A shaded 3D laboratory rotor writes one sine wave on a glass recording panel; the frozen rotor reveals a triangle; 3D pendulum and heartbeat examples precede the welcome; 74.2-second narration |
| 02 Angles | Part 1 · 02 | Kept, re-narrated |
| **03 Radian measure** | new | π rad = 180°, 40°20′ → rad, 6 rad → degrees, l = rθ on a clock, the degree trap |
| 04–08 | Part 1 · 03–07 | Coordinates, ratios, six functions, exact values, unit circle: kept, re-narrated |
| **09 Allied angles** | new | ASTC signs, four mirrors of the 30° point, cos 210°, sin 765° |
| 10 Graphs of sin/cos | Part 1 · 08 | Kept. The height line to the graph is now level, and the scene answers the central question |
| **11 tan, cot, sec, cosec** | new | Tangent-line construction, period π, the forbidden band, domain/range table |
| 12 Wave controls | Part 1 · 09 | Kept, re-narrated; the Part 1 ending bridge is gone |
| 13 Inverse functions | Part 2 · 10 | Kept, re-narrated; the Part 2 opening bridge is gone |
| **14 Principal values** | new (Class 12) | sin⁻¹ as a reflection, three ranges, sin⁻¹(−½), cos⁻¹(−½), the sin⁻¹(sin 3π/5) trap |
| **15 General solutions** | new | nπ + (−1)ⁿα, cos and tan forms, 2cos²x + 3 sin x = 0 with a rejected root |
| 16 Identities | Part 2 · 11 | Kept, re-narrated |
| **17 Identities at work** | new | sin(A+B) ≠ sin A + sin B, sin 15°, tan 15°, sin 3x |
| **18 a sin x + b cos x** | new | Max of 3 sin x + 4 cos x as rotating arrows → 5 sin(x + α) |
| 19 Non-right triangles | Part 2 · 12 | Kept, re-narrated |
| **20 Solving a triangle** | new | b = 5, c = 8, A = 60° solved completely, drawn to scale |
| 21 Sound | Part 2 · 13 | Kept, re-narrated |
| **22 Beats** | new | 440 & 442 Hz, sum-to-product, tuning by ear |
| 23–26 | Part 2 · 14–17 | Fourier, Euler, synthesis (the map gains "sound · beats"), subscribe |

The published sequences keep their visual explanations, with layout and
transition fixes for the merged course, level projector lines, a larger
minimum text size (30 pt), and `mark()` calls that tie each block of animation
to its narration beat (see *Pacing old scenes*, below). The dated
[scene review](assets/references/scene_review.md) records the follow-up fixes,
including graph-label collisions and text extending outside a card.

## Why Manim Community Edition, not ManimGL

The published course, and the shared `../../themes/oceanic_next.py` that gives
every video on the channel its look, are written against Manim CE
(`manim_themes`). One `FullVideo` render cannot mix engines, so the master
class stays on **Manim CE 0.22**. The new opening uses true 3D coordinates, shaded materials, depth sorting and
perspective through the existing `Stage` renderer in `manim_scenes/stage3d.py`.
It remains compatible with the same `Scene` used by `FullVideo`. The other
chapters retain their 2D explanations. No additional plugin is needed.

## Setup

```bash
# from the repository root (one level up)
pyenv activate youtube            # or any Python 3.10+ env with Manim CE 0.19–0.22
pip install -r trig-master/requirements.txt
cd 2026/trig-master
```

System requirements (ffmpeg, LaTeX + dvisvgm, cairo/pango, the Lato font) are
listed at the top of [requirements.txt](requirements.txt). `config.py` adds the
repository root to `sys.path`, so `themes/` imports work from this sub-folder.

## Commands

```bash
python main.py list                 # all 26 scenes with film timestamps and lengths
python main.py chapters             # the 24 YouTube chapter markers
python main.py preview 14           # fast 480p15 preview of one scene
python main.py scene 14             # one scene at 1080p30
python main.py preview all          # every scene as separate previews
python main.py preview full         # the whole film at preview quality
python main.py render               # the whole film at 1080p30 (FullVideo)
python main.py check                # every audit (see Validation)
python main.py export --beats       # regenerate scripts, ElevenLabs text, beat files, cue sheets, animation plan
python main.py audio-check          # recorded narration vs scene lengths
```

**The whole film** (one file):

```bash
python -m manim -qh --fps 30 -r 1920,1080 manim_scenes/full_video.py FullVideo   # 1080p30
python -m manim -qk --fps 30 -r 2560,1440 manim_scenes/full_video.py FullVideo   # 1440p30 master
```

Render output goes to `media/` (ignored by git); `output/` holds storyboards
and audit logs. A full render takes hours on a laptop; preview single scenes
first.


### Individual scenes — 480p previews (854 × 480, 15 fps)

```bash
python -m manim -ql --fps 15 -r 854,480 manim_scenes/scene_01_hook.py Scene01Hook
python -m manim -ql --fps 15 -r 854,480 manim_scenes/scene_02_angles.py Scene02Angles
python -m manim -ql --fps 15 -r 854,480 manim_scenes/scene_03_radian_measure.py Scene03RadianMeasure
python -m manim -ql --fps 15 -r 854,480 manim_scenes/scene_04_coordinates_pythagoras.py Scene04CoordinatesPythagoras
python -m manim -ql --fps 15 -r 854,480 manim_scenes/scene_05_ratios.py Scene05Ratios
python -m manim -ql --fps 15 -r 854,480 manim_scenes/scene_06_six_functions.py Scene06SixFunctions
python -m manim -ql --fps 15 -r 854,480 manim_scenes/scene_07_special_angles.py Scene07SpecialAngles
python -m manim -ql --fps 15 -r 854,480 manim_scenes/scene_08_unit_circle.py Scene08UnitCircle
python -m manim -ql --fps 15 -r 854,480 manim_scenes/scene_09_allied_angles.py Scene09AlliedAngles
python -m manim -ql --fps 15 -r 854,480 manim_scenes/scene_10_unrolling.py Scene10Unrolling
python -m manim -ql --fps 15 -r 854,480 manim_scenes/scene_11_other_graphs.py Scene11OtherGraphs
python -m manim -ql --fps 15 -r 854,480 manim_scenes/scene_12_wave_controls.py Scene12WaveControls
python -m manim -ql --fps 15 -r 854,480 manim_scenes/scene_13_inverse_trig.py Scene13InverseTrig
python -m manim -ql --fps 15 -r 854,480 manim_scenes/scene_14_principal_values.py Scene14PrincipalValues
python -m manim -ql --fps 15 -r 854,480 manim_scenes/scene_15_general_solutions.py Scene15GeneralSolutions
python -m manim -ql --fps 15 -r 854,480 manim_scenes/scene_16_identities.py Scene16Identities
python -m manim -ql --fps 15 -r 854,480 manim_scenes/scene_17_identities_at_work.py Scene17IdentitiesAtWork
python -m manim -ql --fps 15 -r 854,480 manim_scenes/scene_18_harmonic_form.py Scene18HarmonicForm
python -m manim -ql --fps 15 -r 854,480 manim_scenes/scene_19_non_right_triangles.py Scene19NonRightTriangles
python -m manim -ql --fps 15 -r 854,480 manim_scenes/scene_20_solving_triangle.py Scene20SolvingTriangle
python -m manim -ql --fps 15 -r 854,480 manim_scenes/scene_21_real_sound.py Scene21RealSound
python -m manim -ql --fps 15 -r 854,480 manim_scenes/scene_22_beats.py Scene22Beats
python -m manim -ql --fps 15 -r 854,480 manim_scenes/scene_23_fourier.py Scene23Fourier
python -m manim -ql --fps 15 -r 854,480 manim_scenes/scene_24_euler.py Scene24Euler
python -m manim -ql --fps 15 -r 854,480 manim_scenes/scene_25_synthesis.py Scene25Synthesis
python -m manim -ql --fps 15 -r 854,480 manim_scenes/scene_26_subscribe.py Scene26Subscribe
```

### Individual scenes — 1080p (1920 × 1080, 30 fps)

```bash
python -m manim -qh --fps 30 -r 1920,1080 manim_scenes/scene_01_hook.py Scene01Hook
python -m manim -qh --fps 30 -r 1920,1080 manim_scenes/scene_02_angles.py Scene02Angles
python -m manim -qh --fps 30 -r 1920,1080 manim_scenes/scene_03_radian_measure.py Scene03RadianMeasure
python -m manim -qh --fps 30 -r 1920,1080 manim_scenes/scene_04_coordinates_pythagoras.py Scene04CoordinatesPythagoras
python -m manim -qh --fps 30 -r 1920,1080 manim_scenes/scene_05_ratios.py Scene05Ratios
python -m manim -qh --fps 30 -r 1920,1080 manim_scenes/scene_06_six_functions.py Scene06SixFunctions
python -m manim -qh --fps 30 -r 1920,1080 manim_scenes/scene_07_special_angles.py Scene07SpecialAngles
python -m manim -qh --fps 30 -r 1920,1080 manim_scenes/scene_08_unit_circle.py Scene08UnitCircle
python -m manim -qh --fps 30 -r 1920,1080 manim_scenes/scene_09_allied_angles.py Scene09AlliedAngles
python -m manim -qh --fps 30 -r 1920,1080 manim_scenes/scene_10_unrolling.py Scene10Unrolling
python -m manim -qh --fps 30 -r 1920,1080 manim_scenes/scene_11_other_graphs.py Scene11OtherGraphs
python -m manim -qh --fps 30 -r 1920,1080 manim_scenes/scene_12_wave_controls.py Scene12WaveControls
python -m manim -qh --fps 30 -r 1920,1080 manim_scenes/scene_13_inverse_trig.py Scene13InverseTrig
python -m manim -qh --fps 30 -r 1920,1080 manim_scenes/scene_14_principal_values.py Scene14PrincipalValues
python -m manim -qh --fps 30 -r 1920,1080 manim_scenes/scene_15_general_solutions.py Scene15GeneralSolutions
python -m manim -qh --fps 30 -r 1920,1080 manim_scenes/scene_16_identities.py Scene16Identities
python -m manim -qh --fps 30 -r 1920,1080 manim_scenes/scene_17_identities_at_work.py Scene17IdentitiesAtWork
python -m manim -qh --fps 30 -r 1920,1080 manim_scenes/scene_18_harmonic_form.py Scene18HarmonicForm
python -m manim -qh --fps 30 -r 1920,1080 manim_scenes/scene_19_non_right_triangles.py Scene19NonRightTriangles
python -m manim -qh --fps 30 -r 1920,1080 manim_scenes/scene_20_solving_triangle.py Scene20SolvingTriangle
python -m manim -qh --fps 30 -r 1920,1080 manim_scenes/scene_21_real_sound.py Scene21RealSound
python -m manim -qh --fps 30 -r 1920,1080 manim_scenes/scene_22_beats.py Scene22Beats
python -m manim -qh --fps 30 -r 1920,1080 manim_scenes/scene_23_fourier.py Scene23Fourier
python -m manim -qh --fps 30 -r 1920,1080 manim_scenes/scene_24_euler.py Scene24Euler
python -m manim -qh --fps 30 -r 1920,1080 manim_scenes/scene_25_synthesis.py Scene25Synthesis
python -m manim -qh --fps 30 -r 1920,1080 manim_scenes/scene_26_subscribe.py Scene26Subscribe
```

### Individual scenes — 2K / 1440p (2560 × 1440, 30 fps)

```bash
python -m manim -qk --fps 30 -r 2560,1440 manim_scenes/scene_01_hook.py Scene01Hook
python -m manim -qk --fps 30 -r 2560,1440 manim_scenes/scene_02_angles.py Scene02Angles
python -m manim -qk --fps 30 -r 2560,1440 manim_scenes/scene_03_radian_measure.py Scene03RadianMeasure
python -m manim -qk --fps 30 -r 2560,1440 manim_scenes/scene_04_coordinates_pythagoras.py Scene04CoordinatesPythagoras
python -m manim -qk --fps 30 -r 2560,1440 manim_scenes/scene_05_ratios.py Scene05Ratios
python -m manim -qk --fps 30 -r 2560,1440 manim_scenes/scene_06_six_functions.py Scene06SixFunctions
python -m manim -qk --fps 30 -r 2560,1440 manim_scenes/scene_07_special_angles.py Scene07SpecialAngles
python -m manim -qk --fps 30 -r 2560,1440 manim_scenes/scene_08_unit_circle.py Scene08UnitCircle
python -m manim -qk --fps 30 -r 2560,1440 manim_scenes/scene_09_allied_angles.py Scene09AlliedAngles
python -m manim -qk --fps 30 -r 2560,1440 manim_scenes/scene_10_unrolling.py Scene10Unrolling
python -m manim -qk --fps 30 -r 2560,1440 manim_scenes/scene_11_other_graphs.py Scene11OtherGraphs
python -m manim -qk --fps 30 -r 2560,1440 manim_scenes/scene_12_wave_controls.py Scene12WaveControls
python -m manim -qk --fps 30 -r 2560,1440 manim_scenes/scene_13_inverse_trig.py Scene13InverseTrig
python -m manim -qk --fps 30 -r 2560,1440 manim_scenes/scene_14_principal_values.py Scene14PrincipalValues
python -m manim -qk --fps 30 -r 2560,1440 manim_scenes/scene_15_general_solutions.py Scene15GeneralSolutions
python -m manim -qk --fps 30 -r 2560,1440 manim_scenes/scene_16_identities.py Scene16Identities
python -m manim -qk --fps 30 -r 2560,1440 manim_scenes/scene_17_identities_at_work.py Scene17IdentitiesAtWork
python -m manim -qk --fps 30 -r 2560,1440 manim_scenes/scene_18_harmonic_form.py Scene18HarmonicForm
python -m manim -qk --fps 30 -r 2560,1440 manim_scenes/scene_19_non_right_triangles.py Scene19NonRightTriangles
python -m manim -qk --fps 30 -r 2560,1440 manim_scenes/scene_20_solving_triangle.py Scene20SolvingTriangle
python -m manim -qk --fps 30 -r 2560,1440 manim_scenes/scene_21_real_sound.py Scene21RealSound
python -m manim -qk --fps 30 -r 2560,1440 manim_scenes/scene_22_beats.py Scene22Beats
python -m manim -qk --fps 30 -r 2560,1440 manim_scenes/scene_23_fourier.py Scene23Fourier
python -m manim -qk --fps 30 -r 2560,1440 manim_scenes/scene_24_euler.py Scene24Euler
python -m manim -qk --fps 30 -r 2560,1440 manim_scenes/scene_25_synthesis.py Scene25Synthesis
python -m manim -qk --fps 30 -r 2560,1440 manim_scenes/scene_26_subscribe.py Scene26Subscribe
```

## How the project is organised

```
trig-master/
├── main.py                # CLI: list, chapters, preview, scene, render, check, export, audio-check
├── config.py              # palette (colour = meaning), fonts, render settings, YouTube chapters
├── narration.py           # the script: (spoken text, visual hold) beats → beat times and scene lengths
├── narration_delivery.py  # sparse ElevenLabs delivery tags (each anchor must occur once in its scene)
├── manim_scenes/
│   ├── common.py          # the visual grammar: lifecycle, beat timing, type, chips, boxes, arrows, plots
│   ├── legacy.py          # the published course's helpers + block pacing for the kept scenes
│   ├── trig_props.py      # CircleView, trig_axes, pi_labels, branch_curve, asymptote, clock_face
│   ├── scene_01_hook.py … scene_26_subscribe.py
│   └── full_video.py      # FullVideo: all 26 scenes in order, one deterministic render
├── utils/
│   ├── trig_models.py     # every worked example as a frozen dataclass, plus verify() (103 checks)
│   ├── trig_data.py       # every spoken number recomputed, turned into words, found in the script
│   ├── trig_math.py       # the published course's point_on_circle / wave helpers
│   ├── legacy_measure.py  # measures the kept scenes' authored blocks → utils/legacy_blocks.json
│   ├── visual_contract_audit.py  # the drawings obey the maths (mirrors, tan θ, sin⁻¹, triangle to scale, …)
│   ├── timing_audit.py    # every scene lands on its exact length (no frames rendered)
│   ├── layout_audit.py    # text collisions, frame edges, title expiry (optionally mid-animation)
│   ├── narration_audit.py # every beat is speakable in its window
│   └── narration_export.py, voiceover.py, storyboard.py, contact_sheet.py, math_utils.py, render_helpers.py
└── assets/ (audio, images, narration, references, sounds, textures), media/, output/
```

### Rules that keep picture, voice and model in agreement

1. **No number is typed in a new scene.** `utils/trig_models.py` holds every
   worked example. These are:
   - 40°20′ = 121π/540 ≈ 0.704 rad; 6 rad ≈ 343.8°; l = 1.5 × 4π/3 = 2π cm
   - cos 210° = −√3/2; sin 765° = √2/2
   - sin⁻¹(−½) = −π/6; cos⁻¹(−½) = 2π/3; sin⁻¹(sin 3π/5) = 2π/5
   - 2cos²x + 3 sin x = 0 → x = nπ + (−1)ⁿ(−π/6)
   - sin 15° = (√6 − √2)/4 ≈ 0.2588; tan 15° = 2 − √3; sin 3x = 3 sin x − 4 sin³x
   - 3 sin x + 4 cos x = 5 sin(x + 53.13°), maximum 5 at 36.87°
   - b = 5, c = 8, A = 60° → a = 7, B ≈ 38.2°, C ≈ 81.8°, area 10√3 ≈ 17.3
   - 440 & 442 Hz → 441 Hz, 2 beats/s

   `python -m utils.trig_data` checks 71 spoken numbers and 18 claims against
   the model. The kept scenes still show the published course's literal values
   (the 3-4-5 triangle, the special-angle table). They are textbook constants
   and were checked by eye.
2. **The drawing is the maths.** `utils/visual_contract_audit.py` (457 checks)
   rebuilds each scene's geometry from the scene modules and checks it:
   - each mirror lands on the angle its formula names;
   - the extended radius meets x = 1 at height tan θ;
   - the reflected sine piece lies on y = sin⁻¹x;
   - every drawn crossing solves its equation, and none is missing;
   - the head-to-tail arrows stay perpendicular, and their total height is 3 sin x + 4 cos x;
   - the triangle is to scale;
   - the beat outline bounds the sum and touches it;
   - the circle-to-graph height lines in scenes 01 and 10 are level.
3. **Narration drives timing.** Each beat's window is its words at 2.65 words/s
   plus a scaled visual hold (`HOLD_SCALE = 0.7`). New scenes wait on
   `beat(scene, t, i)` and end with `finish()`, which keeps something moving to
   the last frame.
4. **Pacing old scenes.** The kept scenes' animation code is unchanged. A
   `mark(scene, i)` call starts each beat's block. `utils/legacy_measure.py`
   records how much animation each block holds; the measurements are cached
   by file hash and refreshed automatically. `paced_play` and `narration_wait`
   then stretch or shrink every play in a block so that it fills its beat
   window. Plays are capped at 2.2× their authored speed; any time left over
   becomes a gentle "breathing" hold, so motion never crawls.

## Recording the narration (ElevenLabs v4, cloned voice)

1. Run `python main.py export --beats`. It writes:
   - `assets/narration/elevenlabs/scene_XX.txt` (tagged) and `assets/narration/scene_XX.txt` (clean);
   - beat files under `assets/narration/beats/`;
   - `narration_cues.md` and `assets/narration/cue_sheet.json`.
2. Generate audio with one of these layouts:
   - one clip per scene, saved as `assets/audio/scene_XX.wav` (or `.mp3`);
   - one clip per beat, saved as `assets/audio/scene_XX/beat_001.wav`, …, for cue-exact placement.
3. Run `python main.py audio-check` to compare each clip with its scene. A clip
   longer than its window is refused, not stretched. To retime, edit the holds
   in `narration.py` (or `HOLD_SCALE`); scene lengths, cue sheets and the old
   scenes' block pacing follow.

**Pacing:** 6,395 words over 46:12, about 138 words per finished minute.
Most explanation scenes run at 136–146 wpm. Worked examples and challenges run
slower (134–140 wpm), and so do the live traces at 132 wpm (scenes 08 and 10;
also scene 18's arrows and scene 22's tuning) and the two countdowns (scenes
09 and 18). Tags such
as `[pause]` guide delivery but do not fix durations in v4. Measure the real
audio and adjust the holds before the final render.

## Validation

```bash
python -m compileall -q .           # syntax
python main.py check                # trig_models, spoken numbers, visual contracts, transform cleanup, narration pace, legacy block
                                    # measurements, timing at 15 and 30 fps, FullVideo end to end, layout (mid-animation)
python -m utils.storyboard 14 --every 3 && python -m utils.contact_sheet scene_14   # look at a scene
```

## Mathematical notes

- **Notation follows NCERT.**
  - Angles are in radians unless marked with °.
  - sin⁻¹ means arcsine, never 1/sin; it is stated on screen in scene 13.
  - General solutions use n ∈ ℤ.
- **Principal ranges:**
  - sin⁻¹: [−π/2, π/2]
  - cos⁻¹: [0, π]
  - tan⁻¹: (−π/2, π/2)
- **Scene 15's answer.** It uses α = −π/6. NCERT writes the same set as
  nπ + (−1)ⁿ 7π/6. The narration says the two forms are the same angles from a
  different starting point, and the graph check shows both.
- **Scene 22's waves are slowed.** 10 and 12 cycles per second stand in for
  440 and 442 Hz. The difference is the same 2 Hz, so the number of beats
  shown per second is the real one, and the waves are labelled "slowed down".
- **Scene 23's Fourier square wave** is a conceptual partial sum; the overshoot
  near the jumps is Gibbs behaviour, named in the narration.
- **What the lesson leaves out.** It is a complete conceptual lesson with
  selected worked examples, not every textbook exercise. It skips the proofs
  of the inverse-trig identities (2 tan⁻¹x and similar), the ambiguous SSA
  case beyond one sentence, and series derivations of Euler's formula.
- **Sources:**
  - NCERT Mathematics Class XI, Ch. 3 *Trigonometric Functions*;
  - NCERT Mathematics Class XII Part I, Ch. 2 *Inverse Trigonometric Functions*;
  - S. L. Loney, *Plane Trigonometry*;
  - OpenStax *Algebra and Trigonometry 2e*, Ch. 7–10.
