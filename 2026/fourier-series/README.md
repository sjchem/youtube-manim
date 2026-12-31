# Fourier Series — How Simple Waves Build a Complex World

*Visualized Mathematics* · Data Alchemist · a visual
introduction for curious viewers, Class 12 and first-year college students and
their teachers. It runs **18:11** in 16 scenes and follows the Complex Numbers
and Taylor Series lessons. Scene 02 recalls Taylor (one instant against
one whole cycle), and scene 12 reuses z = x + iy from the complex-number
lesson.

**Central question:** *can we find the simple motions hiding inside a
complicated pattern, and then use them to rebuild it?* The film opens with
three plain tones (220, 660 and 1100 Hz, sizes 1, ⅓, ⅕) that add into one
tangled wave, and asks whether the wave can be taken apart again. Every wave
is the shadow of a turning clock, so the answer is a machine you can watch:
turn a camera with one clock (the frequency lock), then average away the
rest. Scene 07 (06:12–07:18) recovers the hidden ⅓ clock exactly. Scene 13
(answer at 14:21) boxes the full answer, "Yes": lock and average finds the
clocks, and adding them back rebuilds a sound, a square wave and a drawing.
Scene 16 then X-rays the opening sound in 3D.

The 16 scenes are grouped into the brief's eight YouTube chapters:

1. **The sound mystery** (01–02) Three tones become one wave; Fourier's 1807 claim, doubted; Taylor vs Fourier.
2. **Simple waves, complex patterns** (03–04) A clock and its sine shadow (3D spring, London Eye); clocks on clocks; flute vs clarinet.
3. **The frequency lock machine** (05–07) A strobe freezes a fan; a turning camera freezes one clock; 24 snapshots average to the hidden ⅓.
4. **The hidden geometry** (08–09) Waves are arrows and harmonics are perpendicular; c_n named piece by piece; b = 1, 0, ⅓, 0, ⅕.
5. **Making the impossible: square waves and Gibbs** (10–11) 1 → 100 odd harmonics build a square; 1 − ⅓ + ⅕ − … = π/4; the 9 % overshoot.
6. **Drawing with invisible clocks** (12–13) ♫ drawn by 1, 5, 25, 100 clocks; slow, middle and fast layers; 20 of 1024 clocks carry 99 %.
7. **One idea across worlds** (14–15) Heat in a ring (edges melt first, → 50 °C); pictures and JPEG tiles; the quantum wave packet.
8. **The final revelation** (16) Frequency X-ray of the opening sound; synthesis; two views; next time, the Fourier transform.

Only basic trigonometry is needed to follow the main story. Every idea runs
*predict → watch → name*: four countdown predictions (which clock freezes at
2, can smooth waves make a jump, the sum at t = ¼, which heat harmonic fades
fastest) come before their reveals. There are at most two lines of algebra on
screen at once (the textbook a_n, b_n form in scene 09).

| File | What it is |
|---|---|
| [concept_summary.md](concept_summary.md) | Teaching guide: the story students follow, presentation rules, checks, what was converted or cut |
| [animation_plan.md](animation_plan.md) | Scene-by-scene visual plan with film timestamps (generated from the scene docstrings) |
| [narration_script.md](narration_script.md) | Full timestamped narration, clean prose (generated) |
| [narration_script_tagged.md](narration_script_tagged.md) | The same narration with sparse ElevenLabs delivery tags (generated) |
| [narration_cues.md](narration_cues.md) | Per-scene timing plan: words, estimated speech and visual pause per beat (generated) |
| [youtube_package.md](youtube_package.md) | Titles, description with chapters, tags, thumbnail, pinned comment |
| [assets/references/scene_review.md](assets/references/scene_review.md) | Dated review of all 16 scenes |
| [assets/references/](assets/references/) | The two briefs: *Details idea with narration* and *Fourier Series — The Hidden Clocks* |

## What the brief asked for, and what became of it

The briefs are more symbolic than the channel's visual-first style allows.
Every formula, derivation and example in them was triaged:

| Brief item | Kept / converted / cut | In the film |
|---|---|---|
| Three-sound hook, "can we reverse it?" | **kept** | Scene 01: 220/660/1100 Hz tones played, then mixed; the same clocks return in 04, 06–09 and 16 |
| Clock → sine wave, amplitude, frequency, phase | **kept, as actions** | Scene 03: the shadow, a 3D spring seen side-on, the London Eye, three knobs |
| Lock machine on clocks 1×, 2×, 3× | **converted** | The sound's own 1×, 3×, 5× clocks; the camera at 2 finds nothing, which later explains "odd harmonics only" (06–07) |
| Orthogonality integrals ∫ sin nt sin mt dt | **converted** | "Multiply, then average" with shaded lobes; one confirming value each, 0, ½, ⅙ (08) |
| Derivation of c_n and of the a_n, b_n formulas | **converted** | c_n labelled piece by piece after its picture; mirror pairs shown moving; the b_n recipe in words (09) |
| Square wave, partial sums, value at the jump | **kept** | 1, 5, 20, 100 terms; the midpoint at the jump; the π/4 challenge (10) |
| Gibbs phenomenon | **kept, as a zoom** | About 9 % for 5, 20 and 100 waves, ever narrower; the sine-integral derivation is cut (11) |
| Epicycle drawing | **kept, as the hero** | ♫ drawn by 1, 5, 25, 100 clocks turning both ways (12) |
| Frequency layers, compression | **kept** | Detail switch; 20 of 1024 clocks carry 99 % of the motion (13) |
| Heat equation, separation of variables | **converted** | "Each harmonic fades, keeping its shape"; n² rates as one confirming line (14) |
| JPEG (quantisation tables, zig-zag order) | **reduced** | "A close cousin, the DCT, on 8 × 8 tiles" over a computed picture (15) |
| Wave packet, uncertainty | **kept, labelled** | 1, 5, 25 waves on one cycle; "the heart of the uncertainty principle" (15) |
| Dirichlet conditions, convergence proofs | **cut** | Spoken as "under mild conditions" (09) |
| Hilbert space / inner-product formalism | **cut** | The arrow projection carries the idea (08) |
| Fourier transform | **deferred** | Teased as the next episode (16) |
| AI positional encodings | **cut** | Time; listed here and in concept_summary.md |

## Why Manim Community Edition, not ManimGL

ManimGL is installed in the `youtube` pyenv env. But the shared
`../../themes/oceanic_next.py`, which gives every video on the channel its look,
is written against Manim CE (`manim_themes`), and one `FullVideo` render cannot
mix engines. So the lesson is built on **Manim CE 0.22**.

The projected engine in `manim_scenes/stage3d.py` gives depth to the clock's
spring through time (scene 03), Fourier's metal bar (02), the harmonic
coordinate diagram (08), the heat ring (14), and the frequency X-ray
waterfall (16). The title sequence (01) also uses a perspective view of the
clock drawing. Plots and captions stay in screen space for legibility.

No Manim plugin is used. The recurring props live in
`manim_scenes/fourier_props.py`:

- `Graph.p(t, y)` and `Plane.p(z)` map the model to the screen, so the visual
  contract audit can check every curve and every clock tip.
- `ClockChain` (live tip-to-tail clocks, optionally seen from a turning
  camera), `Trail`, `CameraRing`, `Dial`, the fan, the speaker, `Switch` and
  `image_from` (model arrays → pictures).
- `play_tone` adds the synthesised tones from `assets/sounds/` during real
  renders. `python -m utils.tones` rebuilds those WAV files from the model.

## Setup

```bash
# from the repository root (one level up)
pyenv activate youtube            # or any Python 3.10+ env with Manim CE 0.19–0.22
pip install -r fourier-series/requirements.txt
cd 2026/fourier-series
```

System requirements (ffmpeg, LaTeX with dvisvgm, cairo/pango, the Lato and
DejaVu Sans fonts) are listed at the top of [requirements.txt](requirements.txt).
The ♫ outline of scenes 01, 12 and 13 is read from DejaVu Sans, so that font
must be installed. `config.py` adds the repository root to `sys.path`, so
`themes/` imports work from this sub-folder.

## Commands

```bash
python main.py list                 # all 16 scenes with film timestamps and lengths
python main.py chapters             # the 8 YouTube chapter markers
python main.py preview 12           # fast 480p15 preview of one scene
python main.py scene 12             # one scene at 1080p30
python main.py preview all          # every scene as separate previews
python main.py preview full         # the whole film at preview quality
python main.py render               # the whole film at 1080p30 (FullVideo)
python main.py check                # every audit (see Validation)
python main.py export --beats       # regenerate scripts, ElevenLabs text, cue sheets, animation plan
python main.py audio-check          # recorded narration vs scene lengths
python -m utils.tones               # rebuild the tone WAV files from the model
```

**Full film, one file:**

```bash
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/full_video.py FullVideo   # 1080p30
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/full_video.py FullVideo   # 1440p30
```

Render output goes to `media/` (ignored by git). `output/` holds storyboards
and audit logs. A full high-quality render takes hours on a laptop, so preview
single scenes first.

### Individual scenes — 480p previews (854 × 480, 15 fps)

```bash
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_01_three_sounds.py Scene01ThreeSounds
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_02_fourier_claim.py Scene02FourierClaim
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_03_clock_shadow.py Scene03ClockShadow
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_04_clocks_on_clocks.py Scene04ClocksOnClocks
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_05_freezing_fan.py Scene05FreezingFan
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_06_frequency_lock.py Scene06FrequencyLock
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_07_average.py Scene07Average
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_08_waves_arrows.py Scene08WavesArrows
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_09_equations.py Scene09Equations
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_10_square_wave.py Scene10SquareWave
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_11_gibbs.py Scene11Gibbs
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_12_drawing.py Scene12Drawing
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_13_layers.py Scene13Layers
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_14_heat_ring.py Scene14HeatRing
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_15_pictures_particles.py Scene15PicturesParticles
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_16_revealed.py Scene16Revealed
```

### Individual scenes — 1080p (1920 × 1080, 30 fps)

```bash
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_01_three_sounds.py Scene01ThreeSounds
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_02_fourier_claim.py Scene02FourierClaim
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_03_clock_shadow.py Scene03ClockShadow
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_04_clocks_on_clocks.py Scene04ClocksOnClocks
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_05_freezing_fan.py Scene05FreezingFan
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_06_frequency_lock.py Scene06FrequencyLock
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_07_average.py Scene07Average
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_08_waves_arrows.py Scene08WavesArrows
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_09_equations.py Scene09Equations
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_10_square_wave.py Scene10SquareWave
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_11_gibbs.py Scene11Gibbs
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_12_drawing.py Scene12Drawing
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_13_layers.py Scene13Layers
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_14_heat_ring.py Scene14HeatRing
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_15_pictures_particles.py Scene15PicturesParticles
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_16_revealed.py Scene16Revealed
```

### Individual scenes — 2K / 1440p (2560 × 1440, 30 fps)

```bash
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_01_three_sounds.py Scene01ThreeSounds
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_02_fourier_claim.py Scene02FourierClaim
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_03_clock_shadow.py Scene03ClockShadow
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_04_clocks_on_clocks.py Scene04ClocksOnClocks
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_05_freezing_fan.py Scene05FreezingFan
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_06_frequency_lock.py Scene06FrequencyLock
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_07_average.py Scene07Average
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_08_waves_arrows.py Scene08WavesArrows
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_09_equations.py Scene09Equations
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_10_square_wave.py Scene10SquareWave
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_11_gibbs.py Scene11Gibbs
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_12_drawing.py Scene12Drawing
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_13_layers.py Scene13Layers
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_14_heat_ring.py Scene14HeatRing
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_15_pictures_particles.py Scene15PicturesParticles
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_16_revealed.py Scene16Revealed
```

## How the project is organised

```
fourier-series/
├── main.py                # CLI: list, chapters, preview, scene, render, check, export, audio-check
├── config.py              # palette (colour = quantity), fonts, chapters; durations come from narration.py
├── narration.py           # the script: (spoken text, visual hold) beats → beat times and scene lengths
├── narration_delivery.py  # sparse ElevenLabs delivery tags (each anchor must occur once in its scene)
├── manim_scenes/
│   ├── common.py          # the visual grammar: lifecycle, beats, type, arrows, chips, boxes, closing card
│   ├── lesson_flow.py     # one-panel-at-a-time helpers
│   ├── fourier_props.py   # Graph, Plane, ClockChain, Trail, CameraRing, Dial, fan, speaker, Switch, tones
│   ├── stage3d.py         # projected 3D engine for geometry, perspective and lighting
│   ├── scene_01_three_sounds.py … scene_16_revealed.py
│   └── full_video.py      # FullVideo: all 16 scenes in order, one deterministic render
├── utils/
│   ├── fourier_models.py  # every worked example and picture as a small dataclass; verify() checks them
│   ├── fourier_data.py    # every spoken number recomputed, turned into words, found in the script
│   ├── visual_contract_audit.py  # drawn geometry obeys the mathematics (frozen clocks, partial sums, …)
│   ├── tones.py           # the 220 Hz tones and instrument recipes, synthesised from the model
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
| white | `#F4FAFF` | the pattern, the sum, the true curve |
| indigo → sky → amber → salmon | `#818CF8` `#38BDF8` `#FBBF24` `#FB7185` | clocks and harmonics by speed: 1×, 2×, 3×, 5× (also the slow, middle and fast layers) |
| teal | `#4FE0C8` | the turning camera, the strobe |
| green | `#78D98B` | averages, survivors, results that pass |
| rose | `#F78FB3` | angles and phase |
| red | `#FF6B6B` | a mismatch, a jump, the Gibbs overshoot |
| hot orange → ice blue | `#FF5A3C` `#7FD4FF` | temperature in the heat ring |
| gold box | | a boxed result |

### Rules that keep picture, voice and model in agreement

1. **Worked values come from the model.** `utils/fourier_models.py` holds every
   example used by the visuals and their mathematical checks:
   - The mystery sound: 220 Hz with harmonics 1×, 3×, 5× (220, 660, 1100 Hz),
     sizes 1, ⅓, ⅕.
   - The London Eye: radius about 60 m, one turn in about 30 minutes.
   - Flute and clarinet: illustrative recipes on the same 220 Hz note.
   - Fan: 10 turns/s; a strobe at 10 flashes/s freezes it, and at 9.5/s it
     creeps forward half a turn each second. The screen shows it 10× slower
     than life (labelled).
   - Lock machine: 24 snapshots per cycle; the camera at 3 averages to ⅓ at
     angle 0, and the camera at 2 to 0.
   - Arrow (3, 2) projects to 3 on "across". Waves: 1× · 3× → 0, 3× · 3× → ½,
     sound · 2× → 0, sound · 3× → ⅙ = ½ × ⅓.
   - b₁…b₅ of the sound = 1, 0, ⅓, 0, ⅕.
   - Square wave: odd harmonics of size 1/n with 1, 5, 20, 100 terms; top
     step π/4; the midpoint at the jump; 1 − ⅓ + ⅕ − ⅐ + … = π/4.
   - Gibbs: overshoot 9.12 %, 8.96 %, 8.95 % of the jump for 5, 20, 100
     waves (limit 8.95 %), each narrower.
   - Drawing: ♫ from DejaVu Sans sampled at 1024 points; 1, 5, 25, 100
     clocks with errors 0.56, 0.16, 0.013, 0.0013; layers slow |n| ≤ 3,
     middle 4–15, fast 16–50; the 20 biggest clocks keep 99.91 %.
   - Heat ring: 100 °C and 0 °C halves; harmonic n fades as e^{−n²s}
     (3× nine times and 5× twenty-five times faster); it ends at 50 °C.
   - Picture: 64 × 64 planet with 26 stars (seed 20261217) keeping ¼, 1/16,
     1/64 of its cosine waves; JPEG tiles are 8 × 8.
   - Packets: 1, 5, 25 waves around speed 24; widths 1.0 → 0.25 → 0.094.

   `python -m utils.fourier_models` runs the model checks.
   `python -m utils.fourier_data` finds all 61 spoken values, plus 15 claims,
   in the script.
2. **The drawing obeys the mathematics.** `python -m utils.visual_contract_audit`
   builds the props from the scenes' own graphs, planes and stages and checks
   113 contracts without rendering. Examples:
   - every projector is level, and the 3D spring is a circle end on and a sine
     side on;
   - every chain tip sits on the model's sum;
   - the strobe freezes the fan and the slower strobe creeps forward;
   - a clock is frozen exactly when the camera turns at its speed;
   - snapshot averages land where the model says;
   - a mirror pair moves only vertically;
   - partial sums match, and the overshoot narrows but stays about 9 %;
   - each drawing stage improves on the last, and the layers partition the
     clocks;
   - the ring is hot on top, and harmonics fade n² times faster;
   - the 3D X-ray layers add up to the sound.

   `--negative` deliberately breaks five props (a tilted projector, a shifted
   baseline, the wrong camera speed, a same-direction pair, the wrong lock),
   and the audit catches all five.
3. **Narration drives timing.**
   - Each beat's window is its words at 2.65 words/s plus a scaled visual hold
     (`HOLD_SCALE = 0.75`).
   - Scenes wait on `beat(scene, t, i)` and end with `finish()`, which keeps
     something moving to the last frame.
4. **Live objects are never `.animate`d.**
   - Clock chains, trails, the fan, the dial and the heat ring follow
     `ValueTracker`s or `dt` updaters through `live()` rebuilds.
   - The stage changes only through `Param` tweens (`stage.turn`,
     `stage.fade`, `stage.zoom_to`, `stage.glide`).
   - A chain fades (`fade_to`) before it is frozen; updaters are cleared before
     anything leaves.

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
3. `python main.py audio-check` compares each clip with its scene. A clip
   longer than its window is refused rather than stretched. To retime, edit the
   holds in `narration.py` (or `HOLD_SCALE`); scene lengths and cue sheets
   follow.

The film also plays synthesised tones (scenes 01, 04 and 16). They are part of
the picture track, not the narration, and they sit in the holds so they never
talk over the voice.

**Pacing:** 2,193 words over 18:11, about 121 words per finished minute.

- This is below the channel's usual 130–140 wpm on purpose. The brief asked
  for about 1,900–2,200 words, and the visual-first holds need time to watch:
  the strobe fan, the lock dial, the averaging dots, the 100-clock drawing and
  the 3D X-ray.
- Tags such as `[pause]` guide delivery but do not fix durations in v4.
  Measure the real audio and adjust the holds before the final render.

## Validation

See [the 17 December review](assets/references/scene_review.md) for the
current checks, preview evidence and recording limitations.

```bash
python -m compileall -q .           # syntax
python main.py check                # maths model, spoken numbers, visual contracts, transform cleanup, narration pace,
                                    # timing at 15 and 30 fps, FullVideo end to end, layout (mid-animation, safe area)
python -m utils.visual_contract_audit --negative   # the audit must catch five broken props
python -m utils.storyboard 12 --every 3 && python -m utils.contact_sheet scene_12
```

## Mathematical notes

* **Intuition vs proof.** The lock machine (06–07) and "multiply, then
  average" (08) show *why* the coefficient formula works. They are pictures
  backed by exact averages, not a proof. Reconstruction is stated "under mild
  conditions", and the convergence theorems are not proved.
* **The complex form comes first.** The lesson builds c_n as a clock (size and
  starting angle), then shows the textbook a_n, b_n form as mirror pairs whose
  sideways motions cancel. On screen, the b_n recipe is "multiply by the
  matching sine, average, double".
* **Gibbs** is shown as a numerical experiment (5, 20, 100 waves), and the
  narration says the ripple squeezes toward the jump, so the series still
  settles at every point away from it. The limit 8.95 % (from the sine
  integral) is checked only in `fourier_models.verify()`.
* **Illustrative values are labelled on screen:** the fan ("slow motion: 10×
  slower than life"), the instrument recipes, the example clock, the radio,
  the ringing picture, the heat times ("illustrative times"), the planet
  picture ("illustrative picture, 64 × 64"), the packets ("one cycle shown")
  and the heat bar in scene 02 ("schematic").
* **The packet** is a finite series, so it repeats every cycle; the screen
  shows one cycle. A single lonely packet needs the Fourier transform, which
  is the next episode.
* **History:** Joseph Fourier presented his memoir on heat in 1807; it was
  doubted (notably by Lagrange) and published in full as *Théorie analytique
  de la chaleur* (1822). The series 1 − ⅓ + ⅕ − … = π/4 is named for Madhava
  and Leibniz.
* **Omitted on purpose:**
  - Dirichlet conditions and convergence proofs;
  - the sine-integral derivation of the Gibbs constant;
  - Hilbert spaces and the inner-product formalism;
  - the heat equation's separation of variables written out;
  - JPEG quantisation tables and zig-zag ordering;
  - the Fourier transform (next episode);
  - AI positional encodings (in the brief, cut for time).
* **Sources:**
  - G. Strang, *Introduction to Applied Mathematics*, ch. 4;
  - E. Kreyszig, *Advanced Engineering Mathematics*, ch. 11;
  - M. L. Boas, *Mathematical Methods in the Physical Sciences*, ch. 7;
  - J. Fourier, *Théorie analytique de la chaleur* (1822);
  - T. Needham, *Visual Complex Analysis* (rotating vectors, e^{iθ});
  - G. K. Wallace, "The JPEG still picture compression standard" (1992);
  - the briefs in [assets/references/](assets/references/).

## Review of this edition

The [scene review](assets/references/scene_review.md) records the checks for
all 16 scenes. Timings are editorial, derived from the narration. The
recorded voice must be measured and matched before a final render.
