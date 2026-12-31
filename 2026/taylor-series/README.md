# Taylor Series — The Formula That Predicts the Future

*Visualized Mathematics — Master Class* · a visual introduction for curious
viewers, young students and their teachers. Changes in motion introduce
derivatives before the notation appears. It runs **20:59** in 22
scenes and follows on from the Complex Numbers master class. Scene 01 recalls
that class, and scene 14 brings its complex plane back.

**Central question:** *how much of the future is hidden inside a single
instant?* A spaceship loses its sensors. It knows only where it was, its
velocity, how the velocity was changing and how that change was changing.
Predictions built layer by layer from those readings run through the whole
film. Scene 14 (13:04–14:23) explains why the series
for our bell-shaped curve stops at its nearest complex singularities. This
is a statement about that analytic model's series, not a guarantee of future
physical events or finite-term accuracy. The orbit assumes steady circular
motion; unexpected forces would change the prediction. Scene 21 closes the
loop with useful local estimates and their limits.

The 22 scenes are grouped into the brief's seven YouTube chapters:

1. **Can mathematics predict the future?** (01–03) The ship, its four readings, and ghost predictions P0–P3 peeling off the orbit.
2. **How to build a curve from nothing** (04–06) Polynomial knobs, falling powers, the recipe cₙ = f⁽ⁿ⁾(0)/n!, and eˣ → e ≈ 2.718.
3. **The hidden geometry of factorials** (07–09) ½ as a triangle, two moments in order, and the cube cut into 3! = 6 pieces.
4. **The universal language of functions** (10–12) The anchor anywhere, sine wrapping the wave, and the calculator plus Madhava.
5. **The invisible wall of mathematics** (13–16) The bell's wall at ±1, towers at ±i, moving the anchor, and smooth ≠ analytic.
6. **From vibrating atoms to artificial intelligence** (17–20) The bridge joint, the lopsided bond, gradient descent and Newton.
7. **How much of reality can we predict?** (21–22) Synthesis and close.

No prior calculus is needed to follow the main story. Scene 02 explains a
derivative as a measure of change. Every idea runs *predict → watch → name*.
Some optional notation remains, but the general summation and AI update
equations are replaced on screen by short visual instructions.

| File | What it is |
|---|---|
| [concept_summary.md](concept_summary.md) | Teaching guide: the story students follow, presentation rules, checks, what was omitted |
| [animation_plan.md](animation_plan.md) | Scene-by-scene visual plan with film timestamps (generated from the scene docstrings) |
| [narration_script.md](narration_script.md) | Full timestamped narration, clean prose (generated) |
| [narration_script_tagged.md](narration_script_tagged.md) | The same narration with sparse ElevenLabs v3/v4 delivery tags (generated) |
| [narration_cues.md](narration_cues.md) | Per-scene timing plan: word count, estimated speech, visual pause per beat (generated) |
| [youtube_package.md](youtube_package.md) | Titles, description with chapters, tags, thumbnail, pinned comment |
| [assets/references/scene_review.md](assets/references/scene_review.md) | Dated review of all 22 scenes |
| [assets/references/Taylor_Series_Video_Blueprint.pdf](assets/references/Taylor_Series_Video_Blueprint.pdf) | The brief |

## What the brief asked for, and what became of it

The blueprint is more symbolic than the channel's visual-first style allows.
Every formula, derivation and example in it was triaged:

| Brief item | Kept / converted / cut | In the film |
|---|---|---|
| Spaceship hook, the four readings, layered predictions | **kept** | Scenes 01–03: live orbit, ghost paths P0–P3, misses 96 / 49 / 16 / 4 % of the radius after one radian |
| Matching derivatives to find the coefficients (a page of algebra) | **converted** | Polynomial knobs (scene 04) and *falling powers*, x² → 2x → 2 and x³ → 3·2·1 (scene 05) |
| The general coefficient recipe | **simplified** | Plain-language rule plus a smaller formula (06); three visual instructions replace the summation (10) |
| Iterated integrals as the origin of 1/n! | **converted** | Areas, volumes and random orderings: triangle ½ (07), 202 of 400 pairs (08), 3D cube in 6 tetrahedra and 99 of 600 points (09) |
| sin x series and convergence for all x | **kept, as an experiment** | The derivative dial, then P1…P17 wrapping one more hump each (scene 11) |
| sin 0.5 by hand | **kept** | The calculator display locking in 0.4794255, error ≈ 5 billionths (scene 12) |
| Radius of convergence via the ratio and root tests | **converted** | The bell experiment (13) and the 3D towers at ±i (14). The root test only checks the model |
| Convergence tests, remainder (Lagrange) bounds, proofs | **cut** | Listed here and in concept_summary.md |
| e^(−1/x²) and analyticity | **kept, as zooms** | Three zooms, 43 zeros, the flat zero series, the red gap (scene 16) |
| Thermal expansion via the Morse expansion | **converted** | Bridge, a spring well, a lopsided well; the cubic term is one confirming line (17–18) |
| Gradient descent / Newton derivations | **converted** | A small downhill step and a local bowl fit; plain-language rules replace update equations (19–20) |
| Hessian cost discussion | **converted to words + one number** | 10⁹ × 10⁹ = 10¹⁸ bends to store; AdamW named (scene 20) |
| Madhava / Kerala history | **kept** | Timeline c. 1400 → 1715, about three centuries (scene 12) |

## Why Manim Community Edition, not ManimGL

ManimGL is installed in the `youtube` pyenv env. But the shared
`../../themes/oceanic_next.py`, which gives every video on the channel its look, is
written against Manim CE (`manim_themes`), and one `FullVideo` render cannot mix
engines. So the lesson is built on **Manim CE 0.22**.

Its 3D shots use the projected engine in `manim_scenes/stage3d.py`, not
`ThreeDScene`. They are the six-piece cube (scene 09), the |f(z)| landscape
with its two towers (scene 14) and the foggy loss landscape (scene 19). The
engine gives depth-sorted, perspective geometry inside an ordinary `Scene`, with
crisp text and none of `ThreeDScene`'s fixed-in-frame pitfalls. The landscapes
use `stage3d.Mesh`, the wireframe heat-binned sheet first written for the Higgs
film.

No Manim plugin is used. The recurring props are small helpers in
`manim_scenes/taylor_props.py`:

- `Graph.p(x, y)` maps the model to the screen and back, so the visual
  contract audit can check every curve.
- The others are `OrbitView` (ring, ghost predictions, the ship), the planet,
  springs and `Knob3`.

## Setup

```bash
# from the repository root (one level up)
pyenv activate youtube            # or any Python 3.10+ env with Manim CE 0.19–0.22
pip install -r taylor-series/requirements.txt
cd 2026/taylor-series
```

System requirements (ffmpeg, LaTeX with dvisvgm, cairo/pango, the Lato and
DejaVu Sans Mono fonts) are listed at the top of [requirements.txt](requirements.txt).
`config.py` adds the repository root to `sys.path`, so `themes/` imports work
from this sub-folder.

## Commands

```bash
python main.py list                 # all 22 scenes with film timestamps and lengths
python main.py chapters             # the 7 YouTube chapter markers
python main.py preview 14           # fast 480p15 preview of one scene
python main.py scene 14             # one scene at 1080p30
python main.py preview all          # every scene as separate previews
python main.py preview full         # the whole film at preview quality
python main.py render               # the whole film at 1080p30 (FullVideo)
python main.py check                # every audit (see Validation)
python main.py export --beats       # regenerate scripts, ElevenLabs text, cue sheets, animation plan
python main.py audio-check          # recorded narration vs scene lengths
```

**Full film, one file:**

```bash
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/full_video.py FullVideo   # 1080p30
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/full_video.py FullVideo   # 1440p30
```

Render output goes to `media/` (ignored by git). `output/` holds storyboards and
audit logs. A full high-quality render takes hours on a laptop, so preview
single scenes first.

### Individual scenes — 480p previews (854 × 480, 15 fps)

```bash
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_01_hook.py Scene01Hook
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_02_one_instant.py Scene02OneInstant
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_03_predictions.py Scene03Predictions
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_04_knobs.py Scene04Knobs
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_05_bend.py Scene05Bend
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_06_recipe.py Scene06Recipe
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_07_triangle.py Scene07Triangle
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_08_two_orders.py Scene08TwoOrders
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_09_cube.py Scene09Cube
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_10_anchor.py Scene10Anchor
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_11_sine.py Scene11Sine
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_12_calculator.py Scene12Calculator
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_13_bell.py Scene13Bell
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_14_towers.py Scene14Towers
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_15_move_anchor.py Scene15MoveAnchor
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_16_flat.py Scene16Flat
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_17_bridge.py Scene17Bridge
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_18_lopsided.py Scene18Lopsided
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_19_gradient.py Scene19Gradient
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_20_newton.py Scene20Newton
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_21_synthesis.py Scene21Synthesis
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_22_subscribe.py Scene22Subscribe
```

### Individual scenes — 1080p (1920 × 1080, 30 fps)

```bash
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_01_hook.py Scene01Hook
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_02_one_instant.py Scene02OneInstant
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_03_predictions.py Scene03Predictions
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_04_knobs.py Scene04Knobs
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_05_bend.py Scene05Bend
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_06_recipe.py Scene06Recipe
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_07_triangle.py Scene07Triangle
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_08_two_orders.py Scene08TwoOrders
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_09_cube.py Scene09Cube
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_10_anchor.py Scene10Anchor
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_11_sine.py Scene11Sine
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_12_calculator.py Scene12Calculator
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_13_bell.py Scene13Bell
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_14_towers.py Scene14Towers
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_15_move_anchor.py Scene15MoveAnchor
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_16_flat.py Scene16Flat
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_17_bridge.py Scene17Bridge
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_18_lopsided.py Scene18Lopsided
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_19_gradient.py Scene19Gradient
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_20_newton.py Scene20Newton
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_21_synthesis.py Scene21Synthesis
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_22_subscribe.py Scene22Subscribe
```

### Individual scenes — 2K / 1440p (2560 × 1440, 30 fps)

```bash
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_01_hook.py Scene01Hook
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_02_one_instant.py Scene02OneInstant
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_03_predictions.py Scene03Predictions
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_04_knobs.py Scene04Knobs
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_05_bend.py Scene05Bend
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_06_recipe.py Scene06Recipe
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_07_triangle.py Scene07Triangle
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_08_two_orders.py Scene08TwoOrders
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_09_cube.py Scene09Cube
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_10_anchor.py Scene10Anchor
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_11_sine.py Scene11Sine
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_12_calculator.py Scene12Calculator
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_13_bell.py Scene13Bell
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_14_towers.py Scene14Towers
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_15_move_anchor.py Scene15MoveAnchor
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_16_flat.py Scene16Flat
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_17_bridge.py Scene17Bridge
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_18_lopsided.py Scene18Lopsided
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_19_gradient.py Scene19Gradient
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_20_newton.py Scene20Newton
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_21_synthesis.py Scene21Synthesis
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_22_subscribe.py Scene22Subscribe
```

## How the project is organised

```
taylor-series/
├── main.py                # CLI: list, chapters, preview, scene, render, check, export, audio-check
├── config.py              # palette (colour = quantity), fonts, chapters; durations come from narration.py
├── narration.py           # the script: (spoken text, visual hold) beats → beat times and scene lengths
├── narration_delivery.py  # sparse ElevenLabs delivery tags (each anchor must occur once in its scene)
├── manim_scenes/
│   ├── common.py          # the visual grammar: lifecycle, type, arrows, chips, boxes, readouts, closing card
│   ├── lesson_flow.py     # one-panel-at-a-time helpers (words_panel, math_panel, replace_panel, freeze)
│   ├── taylor_props.py    # Graph (p(x, y) ↔ screen), OrbitView, ship, planet, springs, Knob3
│   ├── stage3d.py         # projected 3D engine (cube, |f(z)| towers, loss landscape; Mesh sheets)
│   ├── scene_01_hook.py … scene_22_subscribe.py
│   └── full_video.py      # FullVideo: all 22 scenes in order, one deterministic render
├── utils/
│   ├── taylor_models.py   # every worked example and picture as a small dataclass; verify() checks them
│   ├── taylor_data.py     # every spoken number recomputed, turned into words, found in the script
│   ├── visual_contract_audit.py  # drawn geometry obeys the mathematics (ghosts on p(predict), bowls touch, …)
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
| white | `#F4FAFF` | the true function, the true orbit |
| teal → gold → orange → purple | `#4FE0C8` `#F8CE59` `#FF9F43` `#B79AFF` | the layers: order 0 (value), 1 (slope / velocity), 2 (bend / acceleration), 3 (jerk / cubic term) |
| green | `#78D98B` | a higher-order approximation, a sum that works, a check that passes |
| cyan | `#42D9EB` | the anchor point a, "average" markers, prompts |
| rose | `#F78FB3` | factorials and orderings |
| red | `#FF6B6B` | a miss, a wall, a pole, a trap |
| coral | `#FF7A59` | energy (the bond curve, heat) |
| periwinkle | `#8FA8FF` | atoms |
| blue | `#42C6FF` | loss (AI) |
| gold box | | a boxed result |

### Rules that keep picture, voice and model in agreement

1. **Worked values come from the model.** `utils/taylor_models.py` holds every
   example used by the visuals and their mathematical checks:
   - Orbit (illustrative units: radius 1, one radian per time unit): misses of
     P0–P3 after one radian (about a sixth of an orbit) are 96 %, 49 %, 16 %,
     4 % of the radius.
   - eˣ: coefficients 1, 1, ½, ⅙, 1/24; sums at 1 are 1, 2, 2.5, 2.67, 2.708 →
     e ≈ 2.718.
   - Falling powers: x² bends at 2; x³ → 3·2·1 = 6. The factorials 3! = 6,
     4! = 24, 5! = 120, 7! = 5040.
   - v–t areas: 4 m/s × 3 s = 12 m; 2 m/s² from rest to 6 m/s gives a 9 m
     triangle.
   - Random orderings: 202 of 400 pairs (seed 20261222); 99 of 600 triples in
     one tetrahedron (seed 20261218). Both seeds were picked for a
     representative sample, and any seed gives about ½ and ⅙.
   - sin x = x − x³/3! + x⁵/5! − …; degree 31 hugs the whole drawn wave.
   - sin 0.5 from four terms: 0.4794255 (seven decimals), error 5.37 × 10⁻⁹.
   - Madhava c. 1400 → Brook Taylor 1715: about three centuries.
   - 1/(1 + x²): poles ±i, R = 1; the sums at 1 flip 1, 0, 1, 0. Around 1,
     R = √2 ≈ 1.41 and the reach is −0.41 … 2.41.
   - e^(−1/x²) at 0.1 = 3.72 × 10⁻⁴⁴: 43 zeros after the decimal point.
   - Bridge: 100 m × 12 × 10⁻⁶ /°C × 30 °C = 3.6 cm.
   - Bond (Morse, illustrative D = b = m = 1): the expansion is q² − q³ +
     (7/12)q⁴ − …. The average shift is 0.079 (warm) and 0.271 (hot), in closed
     form and checked numerically.
   - Loss bowl ½(x² + 5y²), η = 0.3: 14 steps that zigzag and creep.
   - Newton on (w − 2)²/2 + (w − 2)⁴/8: 4 → 3.14 → 2.50 → 2.09 → 2.0008. On
     the exact bowl, one jump.
   - A billion parameters → 10¹⁸ Hessian entries.

   `python -m utils.taylor_models` runs 94 checks.
   `python -m utils.taylor_data` finds all 66 spoken values, plus 19 claims,
   in the script.
2. **The drawing obeys the mathematics.** `python -m utils.visual_contract_audit`
   builds the props from the scenes' own graphs, views and stages and checks
   138 contracts without rendering. Examples:
   - every ghost path runs through p(predict(order, t)) and the ship's nose
     follows the velocity;
   - the layer arrows point along r′, r″ and r‴;
   - the six tetrahedra fill the cube exactly once;
   - the sliding parabola matches sin in height, slope and bend at every
     anchor;
   - the calculator colours exactly the matching decimals;
   - the towers peak over ±i and the disc reaches them;
   - the scene 15 circle passes through both towers;
   - the spring is the square term and averages to zero;
   - the average marker equals the true time average;
   - every gradient step goes downhill, against the gradient;
   - every Newton bowl touches the loss and every jump lands on its bottom.

   Deliberately broken versions make the audit fail: a parabola without its
   bend, and a path that stops zigzagging.
3. **Narration drives timing.**
   - Each beat's window is its words at 2.65 words/s plus a scaled visual hold
     (`HOLD_SCALE = 0.65`).
   - Scenes wait on `beat(scene, t, i)` and end with `finish()`, which keeps
     something moving to the last frame.
4. **Live objects are never `.animate`d.**
   - Arrows, curves, the ship, the atoms and the dial follow `ValueTracker`s
     through `live()` rebuilds.
   - The stage changes only through `Param` tweens (`stage.turn`, `stage.fade`,
     `stage.zoom_to`).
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

**Pacing:** 2,728 words over 20:59, about 130 words per finished minute.

- Predictions, the wrapping sine, the 3D towers, the loss landscape and the
  closing orbit get the longest holds.
- `HOLD_SCALE` was lowered from 0.7 to 0.65 to bring the pace near the
  channel's 130–140 wpm while leaving time to
  watch each demonstration. The current plan runs about 21 minutes.
- Tags such as `[pause]` guide delivery but do not fix durations in v4. Measure
  the real audio and adjust the holds before the final render.

## Validation

See [the 13 December review](assets/references/scene_review.md) for the
current checks, preview evidence and recording limitations.


```bash
python -m compileall -q .           # syntax
python main.py check                # maths model, spoken numbers, visual contracts, transform cleanup, narration pace,
                                    # timing at 15 and 30 fps, FullVideo end to end, layout (mid-animation, safe area)
python -m utils.storyboard 14 --every 3 && python -m utils.contact_sheet scene_14
```

## Mathematical notes

* **Intuition vs proof.** The orderings (scenes 07–09) show *why* 1/n!
  appears. They are believable pictures backed by exact volumes and a seeded
  numerical experiment, not a proof of Taylor's theorem. The sine "for every
  real x" claim is shown as an experiment: degree 31 hugs the whole drawn wave,
  and more terms reach further. The narration says "for any fixed input,
  enough terms".
* **The complex-plane explanation** (scene 14) is the real reason for the wall
  (for this analytic function, the Taylor radius is the distance from the
  anchor to the nearest complex singularity).
  The film shows it and doesn't prove it. The towers are cut off at height 3.2,
  and the screen says they go to infinity.
* **Illustrative values are labelled on screen:** the orbit units, the bond
  ("illustrative units", motion "slowed down"), the bridge gap ("exaggerated")
  and the loss landscapes ("illustrative loss"). The bridge numbers are typical
  engineering values for steel (α ≈ 12 × 10⁻⁶ /°C). Scene 18 says aloud that
  this is a simple model: real materials have other effects, and a few shrink
  when heated.
* **History:**
  - Madhava of Sangamagrama (c. 1340–1425) and the Kerala school found the sine
    and cosine series. The film says "around fourteen hundred".
  - Brook Taylor published the general method in *Methodus Incrementorum*
    (1715).
  - Maclaurin is named only as the a = 0 case.
* **Omitted on purpose:**
  - convergence tests (ratio, root) on screen;
  - Lagrange or integral remainder bounds and their proofs;
  - complex-analytic proofs of the radius theorem;
  - multivariable Taylor and the Hessian beyond one number;
  - formal definitions of uniform convergence.

  The root test is used only inside `taylor_models.verify()` to confirm the
  radii.
* **Sources:**
  - NCERT Mathematics Class XII (derivatives, Chapter 5) for prerequisites;
  - Stewart, *Calculus*, §11.10–11.11 "Taylor and Maclaurin Series";
  - T. Needham, *Visual Complex Analysis* (singularities and the disc of
    convergence);
  - Kittel, *Introduction to Solid State Physics* (anharmonic thermal
    expansion);
  - Nocedal & Wright, *Numerical Optimization* (gradient descent, Newton);
  - the brief in [assets/references/](assets/references/Taylor_Series_Video_Blueprint.pdf).

## Review of this edition

The [scene review](assets/references/scene_review.md) records the checks for
all 22 scenes. Timings are editorial, derived from the narration. Recorded
voice must be measured and matched before a final render.
