# Why Nature Chooses a Direction — Entropy, the Second & Third Laws, Gibbs Energy

*Visual Chemistry* · Thermodynamics · Part 3 · Data Alchemist. A visual lesson
on **entropy and the direction of change** for Class 11 students (NCERT
Chemistry, Unit 5 *Thermodynamics*, §5.6), first-year college students and
their teachers. It runs **17:51** in 16 scenes. It follows
[Part 1](../thermodynamics-1/) (the first law) and [Part 2](../thermodynamics-2/)
(enthalpy, calorimetry, Hess), and keeps their sign convention, **ΔU = q + w**.

**Central question:** *why does nature only run one way?* A falling glass
shatters, and its film run backwards breaks no energy law. Coffee cools and
never reheats itself. The answer arrives in this order:

- **02:04–05:54 (scenes 03–06).** Count arrangements. With four molecules,
  the even split has six of the sixteen. With a hundred, "all on the left" has
  one arrangement in 1.27 × 10³⁰. The gas spreads because spread-out
  arrangements vastly outnumber the rest. Boltzmann named the count:
  S = k_B ln Ω.
- **06:50–09:21 (scenes 08–09).** The second law, ΔS_total ≥ 0. Freezing
  water loses entropy but its freezer gains more. 600 J flowing 400 K → 300 K
  gives +0.5 J/K, and the reverse would give −0.5 J/K, which is forbidden.
  **This is why the coffee never reheats itself.**
- **10:29–12:54 (scenes 11–12, the answer at ≈ 72 %).** Gibbs energy turns
  the total-entropy rule into facts about the system alone: ΔG = ΔH − TΔS.
  The ice cube: ΔG ≈ +220 J/mol at −10 °C, −220 J/mol at +10 °C, and the
  switch at 6010/22 ≈ 273 K. **The ice melts in a warm room because, above
  0 °C, the entropy it gains wins.**
- After that, the idea is extended:
  - four sign cases and a lime kiln that needs ≈ 1100 K (13);
  - equilibrium as the bottom of a Gibbs valley, ΔrG° = −RT ln K (14);
  - diamond, which is "possible but not fast" (15);
  - the three laws and the arrow of time (16).

The 16 scenes are grouped into the brief's 12 YouTube chapters:

1. **The film that runs backwards** (01) A 3D glass of 41 computed shards falls, shatters and runs backwards; coffee cools 80 → 22 °C. Energy balances both ways.
2. **Why energy alone can't predict nature** (02) Downhill examples, then a 3D ice cube melts while absorbing 6.01 kJ/mol, and an instant cold pack absorbs heat.
3. **Entropy is about probability** (03–05) Four molecules: 16 arrangements sorted 1-4-6-4-1. Share bars for 4, 20, 100. A 3D box of 100 molecules spreads; reversing every velocity gathers it back.
4. **What entropy actually measures** (06–07) Macrostate vs microstate; S = k_B ln Ω; 10 × 20 = 200 and ln 200 = ln 10 + ln 20; three ways entropy grows.
5. **The second law** (08) ΔS_total = ΔS_sys + ΔS_surr ≥ 0; a 3D freezer: −22.0 + 22.8 = +0.8 J K⁻¹ mol⁻¹. Fridges and living cells.
6. **Why heat flows from hot to cold** (09) ΔS = q/T; 3D reservoirs 400 K / 300 K, 600 J: −1.5 + 2.0 = +0.5; the reverse is forbidden.
7. **The third law: absolute zero** (10) A 3D crystal cools to 0 K: Ω = 1, S = k ln 1 = 0; zero-point motion; water's absolute-entropy staircase.
8. **Gibbs energy: two tendencies** (11) Warm-room ice: +22.0 and −21.2 → +0.8; × (−T) → ΔG = −220 J/mol. ΔG = ΔH − TΔS = −TΔS_total; the criteria.
9. **Temperature changes nature's decision** (12–13) The race plot of ΔH vs TΔS and the melting ice cube; the answer; four sign cases; the kiln challenge.
10. **Why reactions stop changing** (14) A valley of G for A ⇌ B (K = 10); the ball follows a 3D box of 44 flipping molecules to the bottom; ΔrG° ≈ −5.7 kJ.
11. **Possible is not fast** (15) Diamond → graphite ΔG ≈ −3 kJ/mol; a 3D energy landscape with an enormous pass.
12. **The three laws and the arrow of time** (16) The synthesis table, the four examples replayed, the arrow of time.

Each idea runs *predict → watch → name*. There are five countdown predictions
(02 "will it melt?", 03 "which split?", 08 "does freezing break the law?",
09 "predict the total", 12 "at −10 °C, does it melt?"), one question held
without a countdown (15, "why doesn't a diamond ring crumble?") and one
"pause and try it" challenge (13, the lime kiln). The film never shows more than three lines of algebra at once, and
every formula arrives after its picture.

| File | What it is |
|---|---|
| [concept_summary.md](concept_summary.md) | Teaching guide: the story students follow, presentation rules, checks, what was converted or cut |
| [animation_plan.md](animation_plan.md) | Scene-by-scene visual plan with film timestamps (generated from the scene docstrings) |
| [narration_script.md](narration_script.md) | Full timestamped narration, clean prose (generated) |
| [narration_script_tagged.md](narration_script_tagged.md) | The same narration with sparse ElevenLabs delivery tags (generated) |
| [narration_cues.md](narration_cues.md) | Per-scene timing plan: words, estimated speech and visual pause per beat (generated) |
| [youtube_package.md](youtube_package.md) | Titles, description with chapters, tags, thumbnail, pinned comment |
| [assets/references/scene_review.md](assets/references/scene_review.md) | Dated review of all 16 scenes |
| [assets/references/idea.pdf](assets/references/idea.pdf) | The brief, *Thermodynamics Part 3: Entropy — Why Nature Chooses a Direction* (12 scenes) |

## What the brief asked for, and what became of it

The brief is maths-heavier than the channel's visual-first style. Each item
was kept, converted into a picture or an action, or cut:

| Brief item | In the film |
|---|---|
| Glass, coffee, ice, cold salts | **Kept** as the film's real examples (01, 02, 12, 16) |
| 4 molecules: 1/4/6/4/1 | **Kept**: all 16 arrangements appear and sort themselves (03) |
| 2¹⁰⁰ ≈ 1.27 × 10³⁰, P ≈ 7.9 × 10⁻³¹, a mole 6.022 × 10²³ | **Kept** as one line each, beside share bars that narrow (04) |
| S = k_B ln Ω and "why a log" (ln(Ω₁Ω₂) = ln Ω₁ + ln Ω₂) | **Converted**: a 10 × 20 grid fills to 200, then two log bars add end to end (07) |
| dS = δq_rev/T | **Converted**: ΔS = q/T after the coffee picture, with the reversible path said aloud and shown as a gentle vs messy path (09) |
| The 600 J / 400 K / 300 K example | **Kept** as 3D reservoirs with signed bars (09) |
| Absolute entropy ∫C_p/T dT | **Converted**: a computed S(T) staircase for water, "approximate model" (10) |
| Derivation ΔG = −TΔS_total | **Converted** into an action: the surroundings bar, the total, then "× (−T)" flips and stretches it into ΔG (11) |
| Four-case sign table | **Converted**: four schematic ΔG(T) lines, one at a time, each with a real reaction (13) |
| Ice T = ΔH/ΔS ≈ 273 K | **Kept** as the race plot of ΔH vs TΔS (12) |
| ΔrG = ΔrG° + RT ln Q, ΔrG° = −RT ln K | **Converted**: the slope of a Gibbs valley, then one boxed line (14) |
| Diamond vs graphite kinetics | **Kept** as a 3D energy landscape (15) |
| **Cut:** the C_p/T integral, the Clausius inequality, Carnot engines and efficiency, activities, non-PV work, the residual entropy of ice | Listed in [concept_summary.md](concept_summary.md#omitted-on-purpose) |

## Why Manim Community Edition, not ManimGL

ManimGL is installed in the `youtube` pyenv env. But the shared
`../../themes/oceanic_next.py`, which gives every video on the channel its look,
is written against Manim CE (`manim_themes`), and one `FullVideo` render cannot
mix engines. So the lesson is built on **Manim CE 0.22**.

The projected engine in `manim_scenes/stage3d.py` (no `ThreeDScene`) draws the
3D views: the shattering glass, the coffee mug, the ice cube, the gas box, the
freezer, the reservoirs, the crystal, the flask of flipping molecules and the
energy landscape. Graphs, bars, equations and captions stay in screen space for
legibility.

No Manim plugin is used. The recurring props live in
`manim_scenes/entropy_props.py`:
- `glass_stage` (41 seeded ballistic shards), `coffee_stage`, `ice_stage`;
- `SplitBox` and `share_bars` (counting), `MiniBox` (expand / warm / melt);
- `gas_box_stage`, driven by `pm.EXPANSION`'s exactly reversible gas;
- `SignedBar` + `verdict_color` (entropy and Gibbs accounts);
- `FreezeBox`, `reservoir_stage`, `crystal_stage`, `Thermometer`;
- `EntropyPlot`, `LinePlot`, `ValleyPlot`;
- `flask_stage` (driven by `pm.FLIPS`) and `landscape_stage`.

## Setup

```bash
# from the repository root (one level up)
pyenv activate youtube            # or any Python 3.10+ env with Manim CE 0.19–0.22
pip install -r thermodynamics-3/requirements.txt
cd 2026/thermodynamics-3
```

System requirements are listed at the top of
[requirements.txt](requirements.txt): ffmpeg, LaTeX with dvisvgm, cairo/pango
and the Lato font. `config.py` adds the repository root to `sys.path`, so
`themes/` imports work from this sub-folder.

## Commands

```bash
python main.py list                 # all 16 scenes with film timestamps and lengths
python main.py chapters             # the 12 YouTube chapter markers
python main.py preview 12           # fast 480p15 preview of one scene
python main.py scene 12             # one scene at 1080p30
python main.py preview all          # every scene as separate previews
python main.py preview full         # the whole film at preview quality
python main.py render               # the whole film at 1080p30 (FullVideo)
python main.py check                # every audit (see Validation)
python main.py export --beats       # regenerate scripts, ElevenLabs text, cue sheets, animation plan
python main.py audio-check          # recorded narration vs scene lengths
```

### Individual scenes — 480p previews (854 × 480, 15 fps)

```bash
python -m manim --disable_caching -ql manim_scenes/scene_01_backwards.py Scene01Backwards
python -m manim --disable_caching -ql manim_scenes/scene_02_energy_alone.py Scene02EnergyAlone
python -m manim --disable_caching -ql manim_scenes/scene_03_counting.py Scene03Counting
python -m manim --disable_caching -ql manim_scenes/scene_04_hundred.py Scene04Hundred
python -m manim --disable_caching -ql manim_scenes/scene_05_spread.py Scene05Spread
python -m manim --disable_caching -ql manim_scenes/scene_06_micro.py Scene06Micro
python -m manim --disable_caching -ql manim_scenes/scene_07_log.py Scene07Log
python -m manim --disable_caching -ql manim_scenes/scene_08_second_law.py Scene08SecondLaw
python -m manim --disable_caching -ql manim_scenes/scene_09_hot_cold.py Scene09HotCold
python -m manim --disable_caching -ql manim_scenes/scene_10_third_law.py Scene10ThirdLaw
python -m manim --disable_caching -ql manim_scenes/scene_11_gibbs.py Scene11Gibbs
python -m manim --disable_caching -ql manim_scenes/scene_12_temperature.py Scene12Temperature
python -m manim --disable_caching -ql manim_scenes/scene_13_four_cases.py Scene13FourCases
python -m manim --disable_caching -ql manim_scenes/scene_14_equilibrium.py Scene14Equilibrium
python -m manim --disable_caching -ql manim_scenes/scene_15_possible_fast.py Scene15PossibleFast
python -m manim --disable_caching -ql manim_scenes/scene_16_synthesis.py Scene16Synthesis
```

### Individual scenes — 1080p (1920 × 1080, 30 fps) and 1440p (2560 × 1440, 30 fps)

Replace `-ql` above with `-qh --fps 30 -r 1920,1080` (1080p) or
`-qh --fps 30 -r 2560,1440` (1440p), for example:

```bash
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_12_temperature.py Scene12Temperature
```

**Full film, one file:**

```bash
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/full_video.py FullVideo   # 1080p30
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/full_video.py FullVideo   # 1440p30
```

Render output goes to `media/`, which git ignores. `output/` holds storyboards
and audit logs. A full high-quality render takes hours on a laptop, so preview
single scenes first.

## How the project is organised

```
thermodynamics-3/
├── main.py                # CLI: list, chapters, preview, scene, render, check, export, audio-check
├── config.py              # palette (colour = quantity), fonts, chapters; durations come from narration.py
├── narration.py           # the script: (spoken text, visual hold) beats → beat times and scene lengths
├── narration_delivery.py  # sparse ElevenLabs delivery tags (each anchor must occur once in its scene)
├── manim_scenes/
│   ├── common.py          # the visual grammar: lifecycle, beats, type, arrows, chips, boxes, closing card
│   ├── lesson_flow.py     # one-panel-at-a-time helpers
│   ├── entropy_props.py   # glass, coffee, ice, counting boxes, gas box, bars, freezer, reservoirs, crystal, plots, flask, landscape
│   ├── stage3d.py         # projected 3D engine for geometry, perspective and lighting
│   ├── scene_01_backwards.py … scene_16_synthesis.py
│   └── full_video.py      # FullVideo: all 16 scenes in order, one deterministic render
├── utils/
│   ├── entropy_models.py  # every worked example and moving picture as a small dataclass; verify() checks them
│   ├── entropy_data.py    # every spoken number recomputed, turned into words, found in the script
│   ├── visual_contract_audit.py  # drawn props obey the thermodynamics
│   ├── timing_audit.py, layout_audit.py, narration_audit.py, transform_cleanup_audit.py
│   └── narration_export.py, voiceover.py, storyboard.py, contact_sheet.py, math_utils.py, render_helpers.py
└── assets/ (audio, images, narration, references, sounds, textures), media/, output/
```

### Colour = quantity

| Colour | Hex | Always means |
|---|---|---|
| orange | `#FF9F43` | heat q |
| gold | `#F8CE59` | internal energy U, and counts Ω |
| rose | `#F78FB3` | enthalpy H and ΔH |
| purple | `#B79AFF` | entropy S, ΔS of the system, TΔS |
| blue | `#42C6FF` | entropy of the surroundings, ΔS_surr |
| teal | `#4FE0C8` | Gibbs energy G and ΔG |
| green | `#78D98B` | a result; an allowed total (ΔS_total ≥ 0, ΔG < 0) |
| red | `#FF6B6B` | forbidden, or ΔG > 0 |
| cyan / coral | `#42D9EB` `#FF7A59` | gas molecules; species A and B |
| ice → warm → hot | `#7FD4FF` `#FFD08A` `#FF5A3C` | thermometers, crystals and reservoirs by temperature |

### Rules that keep picture, voice and model in agreement

1. **Worked values come from the model.** `utils/entropy_models.py` holds
   every example used by the visuals and the narration:
   - Counting: 4 molecules → 1, 4, 6, 4, 1 of 16; 2¹⁰⁰ = 1.27 × 10³⁰;
     P(all left) = 7.9 × 10⁻³¹; N_A = 6.022 × 10²³; k_B = 1.380649 × 10⁻²³ J/K.
   - The gas box: 100 molecules, a seeded, exactly time-reversible simulation
     (reversal error ≈ 4 × 10⁻¹⁶).
   - The log: 10 × 20 = 200, ln 200 = ln 10 + ln 20.
   - Fusion of ice (NCERT): ΔH = 6.01 kJ/mol, ΔS = 6010/273.15 = 22.0 J K⁻¹ mol⁻¹.
     - Freezer at −10 °C: −22.0 + 22.8 = +0.8 (0 °C values, approximate).
     - Warm room +10 °C: +22.0 − 21.2 = +0.8 → ΔG = −220 J/mol; at −10 °C +220.
     - Switch: 6010/22 ≈ 273 K.
   - Reservoirs: 600 J, 400 K → 300 K: −1.5, +2.0, total +0.5 J/K.
   - Absolute entropy of water: simple C_p model with jumps 22.0 and 109.3 J K⁻¹ mol⁻¹.
   - Four cases at 298 K: H₂O₂ decomposition (−196.0 kJ, +125.8 J/K), ozone
     formation (+285.4 kJ, −137.8 J/K), melting, freezing.
   - Lime kiln: 178 kJ / 160 J/K = 1112.5 K ≈ 1100 K ≈ 840 °C.
   - Equilibrium A ⇌ B: K = 10 at 298.15 K → ΔrG° = −5.708 kJ, ξ_eq = 0.909;
     the flask of 44 molecules flips at 0.5 and 0.05 per second (ratio K).
   - Diamond → graphite: ΔG° = −2.9 kJ/mol (NIST).

   `python -m utils.entropy_models` runs 55 model checks.
   `python -m utils.entropy_data` finds all 50 spoken values (in words), plus
   25 claims, in the script. It also fails on any digit in the narration.
2. **The drawing obeys the science.** `python -m utils.visual_contract_audit`
   builds the props and checks 39 contracts without rendering: the glass is
   whole at t = 0 and never sinks below the floor; the gas stays left behind
   the partition and spreads to about half; share bars ∝ binomial counts;
   signed bars point the way their sign says, totals are green or red
   correctly; packets flow hot → cold; the crystal never stops jiggling; S(T)
   never falls and jumps only at melting and boiling; ΔH and TΔS cross at
   273.15 K; each schematic ΔG line agrees with its real reaction; the valley
   bottoms at ξ = K/(1+K); the flask's coral dots are exactly the B
   molecules; graphite's valley is deeper; frozen water sits on its lattice.
   `--negative` breaks seven props and the audit catches all seven.
3. **Narration drives timing.**
   - Each beat's window is its words at 2.65 words/s plus a scaled visual hold
     (`HOLD_SCALE = 0.64`).
   - Scenes wait on `beat(scene, t, i)` and end with `finish()`, which keeps
     something moving to the last frame.
4. **Live objects are never `.animate`d.** Stages, bars, plots and boxes
   change only through `Knob`/`Param` tweens and updaters (`ns.time.to`,
   `melt.to`, `stage.turn`, `stage.fade`, `zoom_to`).

## Recording the narration (ElevenLabs v4, cloned voice)

1. `python main.py export --beats` writes the tagged scene files
   (`assets/narration/elevenlabs/scene_XX.txt`), clean scene files, per-beat
   files, `narration_cues.md` and `assets/narration/cue_sheet.json`.
2. Generate one clip per scene as `assets/audio/scene_XX.wav` (or `.mp3`), or
   record beats separately (`assets/audio/scene_XX/beat_001.wav`, …).
3. `python main.py audio-check` compares each clip with its scene. A clip
   longer than its window is refused rather than stretched. To retime, edit the
   holds in `narration.py` (or `HOLD_SCALE`); scene lengths and cue sheets
   follow.

**Pacing:** 2,266 words over 17:51, about 127 words per finished minute. The
voice runs at 2.65 words/s (159 wpm while speaking); the rest is time to
watch the predictions, the 3D views and the race plot. This is just under the
channel's 130–140 wpm on purpose, as in Part 2. Measure the real audio and
adjust the holds before the final render.

## Validation

See [the 19 December review](assets/references/scene_review.md) for the
current results and preview evidence.

```bash
python -m compileall -q .
python main.py check                # model, spoken numbers, visual contracts, transform cleanup, narration pace,
                                    # timing at 15 and 30 fps, FullVideo end to end, layout (mid-animation, safe area)
python -m utils.visual_contract_audit --negative
python -m utils.storyboard 12 --every 3 && python -m utils.contact_sheet scene_12
```

## Science notes

* **Sign convention.** Chemistry (IUPAC/NCERT): ΔU = q + w. Entropy in
  J K⁻¹ (mol⁻¹), Gibbs energy in J or kJ mol⁻¹.
* **ΔS = q/T** holds for heat transferred reversibly. The film says so
  (scene 09) and shows that, because S is a state function, any real change
  can be evaluated along an imagined gentle path between the same states.
  The reservoirs are large enough that their temperatures don't change.
* **ΔG = ΔH − TΔS** and "ΔG < 0 is favourable" hold at constant temperature
  and pressure with only pV work; said aloud in scene 11. Scene 13 says that
  the four-case reasoning assumes ΔH and ΔS keep their signs over the range.
* **Approximations, labelled on screen:** the freezer bars use the 0 °C
  values ("approximate"); the "ways" meter of scene 10 and the landscape of
  scene 15 are schematic; the S(T) staircase uses a simple heat-capacity model
  ("approximate model"); the four ΔG(T) lines are schematic.
* **The reversed gas** in scene 05 is an exact reversal of a seeded
  simulation, an honest picture of Loschmidt's point: the laws allow it, but
  it needs perfect coordination.
* **Omitted on purpose:** see [concept_summary.md](concept_summary.md#omitted-on-purpose).
* **Sources:**
  - NCERT Chemistry Part I, Class 11, Unit 5 *Thermodynamics*, §5.6;
  - NIST Chemistry WebBook and CRC Handbook, for formation enthalpies,
    standard entropies and the diamond value;
  - P. Atkins & J. de Paula, *Physical Chemistry*, ch. 3–5;
  - OpenStax *Chemistry 2e*, ch. 16;
  - the brief in [assets/references/](assets/references/).
