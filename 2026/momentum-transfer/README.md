# Momentum Transfer — The Hidden Physics of Fluid Flow

*Transport Phenomena · Part 01* — a collaboration between **Data Alchemist**
(the physics, visualised) and **eduX** (the same
ideas in process simulators such as Aspen HYSYS and DWSIM). It is a visual-first
lesson for chemical-engineering students (first and second year), their
teachers and anyone curious about why pumps work as hard as they do. It runs
**20:31** in 19 scenes, with 2,676 narrated words at about 130 words per minute.

**Central question:** *a pump pushes a thick liquid through 100 m of 10 cm pipe.
Halve the diameter at the same flow rate: how much harder must it push?* The
answer, sixteen times (16 kPa → 256 kPa), is stated in scene 01 and explained
in scene 15 (15:24–16:53), about 75 % of the way through. The film builds the
explanation from molecules up: momentum, viscosity as momentum transfer,
Newton's law, no slip, the parabola, the Reynolds number and the force balance
that turns wall stress into pressure drop. Scene 16 then shows why turbulent
pipes are different (≈ 28× smooth, ≈ 33× commercial steel, from Colebrook), and
scene 17 shows that heat and mass follow the same pattern. That is the bridge
to Part 02, heat transfer.

The 19 scenes are grouped into the brief's ten YouTube chapters:

1. **The engineering mystery** (01) A 3D pump cutaway leads into the two-pipe comparison and the 16 kPa → 256 kPa reveal.
2. **Theory meets practice** (02) Data Alchemist and eduX logos, a pipe cutaway and flowsheet, and a spoken invitation to subscribe for Heat Transfer.
3. **Understanding momentum** (03) p = mv; carried by a river (convective) or traded between two trains with sandbags (molecular).
4. **The origin of viscosity** (04–05) A 3D water and honey race down matching ramps; molecules crossing a gas shear layer; liquid tugs; hot water vs hot air.
5. **Newton's law of viscosity** (06–08) The sliding plate soaks down, τ = F/A, τ = μ du/dy (10 N worked example), ν = μ/ρ and the 1 cm water-vs-honey race, non-Newtonian curves.
6. **Flow inside a pipe** (09–10) No slip, the cylinder balance (τ ∝ r), the parabola, the 3D dye bullet, average = half the maximum.
7. **Flow regimes and the Reynolds number** (11–13) Reynolds' dye, two clocks → Re = ρUD/μ (500 vs 100 000), eddies and the flatter 1/7 profile.
8. **The physics of pressure drop** (14) 3D end-face pressure and wall drag, 16 kPa ↔ 4 Pa, viscous heating (+0.008 °C).
9. **The engineering mystery solved** (15–16) 4 × 2 × 2 = 16, Hagen–Poiseuille, the Re challenge; Darcy–Weisbach and the computed Moody chart.
10. **The unity of transport phenomena** (17–19) Newton, Fourier and Fick in plain language, the eduX tutorial hand-off and the heat transfer teaser.

No calculus is needed to follow the main story. Every idea runs
*predict → watch → name*: the picture moves first, and the formula arrives as its
name.

| File | What it is |
|---|---|
| [concept_summary.md](concept_summary.md) | Teaching guide: the story students follow, presentation rules, checks, what was omitted |
| [animation_plan.md](animation_plan.md) | Scene-by-scene visual plan with film timestamps (generated from the scene docstrings) |
| [narration_script.md](narration_script.md) | Full timestamped narration, clean prose (generated) |
| [narration_script_tagged.md](narration_script_tagged.md) | The same narration with sparse ElevenLabs v3/v4 delivery tags (generated) |
| [narration_cues.md](narration_cues.md) | Per-scene timing plan: word count, estimated speech, visual pause per beat (generated) |
| [youtube_package.md](youtube_package.md) | Titles, description with chapters, tags, thumbnail, pinned comment, collaboration links |
| [assets/references/scene_review.md](assets/references/scene_review.md) | Dated review of all 19 scenes |
| [assets/references/Momentum_Transfer_Episode_Plan.pdf](assets/references/Momentum_Transfer_Episode_Plan.pdf) | The brief |

## What the brief asked for, and what became of it

The brief (*Momentum Transfer Episode Plan*) asks for an 18–19 minute episode
in ten chapters, with the half-size-pipe mystery, the derivations of the
laminar profile and the Hagen–Poiseuille law, the Reynolds number, the
Darcy–Weisbach equation and the analogy with heat and mass transfer. The
lesson keeps its chapters, its mystery and every result it names. It
re-expresses the maths so that it stays within the channel's light-maths budget:

**Kept as short worked examples:** p = mv; τ = F/A; Newton's law
τ = μ du/dy with 0.1 Pa·s, 0.4 m/s, 2 mm, 0.5 m² → 200 s⁻¹, 20 Pa, 10 N; the
transport sign τ_yx = −μ du/dy, with a note on the mechanics sign convention;
ν = μ/ρ; Re = ρUD/μ = UD/ν read as a ratio of two times (500 and 100 000);
the 2300/4000 limits (as approximate); ΔP πR² = τ_w 2πRL → ΔP = 4Lτ_w/D
(16 kPa ↔ 4 Pa); Hagen–Poiseuille ΔP = 128μLQ/(πD⁴); Darcy–Weisbach;
P = QΔP (63 W → 1 kW); Newton, Fourier and Fick side by side.

**Converted into actions or numerical experiments:**
- integrating the velocity profile → a force balance on a growing cylinder
  (ends ∝ r², side ∝ r → τ ∝ r), then "a slope that grows steadily is a
  parabola";
- u_max = 2u_avg → a 3D dye disc stretching into a paraboloid that fills half
  its cylinder (checked numerically);
- the 2⁴ = 16 derivation → three visible factors, ×4 speed, ×2 thinner layer,
  ×2 geometry;
- ΔP = 8fρLQ²/(π²D⁵) → one line, "∝ 1/D⁵: ×32 if f stayed constant";
- the turbulent factor → a numerical experiment with the Colebrook equation on
  a computed Moody chart (≈ 28× smooth, ≈ 33× steel);
- τ_yx = −ν d(ρu)/dy → said aloud as "momentum diffusivity" and shown as the
  spreading race, not written as a formula;
- the molecular origin of viscosity → a seeded toy gas whose crossers are
  counted on screen.

**Cut, as the brief's own scope allows:** Bernoulli's equation, compressible
flow, the full Navier–Stokes equations, boundary-layer theory, pump curves and
efficiency, the Colebrook equation written out, and the kinetic-theory formula
for gas viscosity.

**Runtime** is 20:31. This includes visual holds for predictions, the 3D shots
and the Moody chart. The PDF outlines an editorial target of 18–19 minutes.

## Why Manim Community Edition, not ManimGL

The channel's shared Oceanic theme (`../../themes`) is written for Manim CE, and
every audit in `utils/` drives CE scenes without rendering. ManimGL exists only
in the `youtube` env for older experiments. For depth, the lesson uses the
projected `stage3d.Stage` (the pump in Scene 1, the dye paraboloid in Scene 10 and pipe forces in Scene 14). Cairo
draws ThreeDScene surfaces as faceted meshes, and fixed-in-frame captions
misbehave. No Manim plugins are needed. Pipes, plates, tracers, gauges, graphs
and the Moody chart are drawn by `manim_scenes/flow_props.py` from
`utils/momentum_models.py`.

## Setup

```bash
# from the repository root (one level up)
pyenv activate youtube            # or any Python 3.10+ env with Manim CE 0.19–0.22
pip install -r momentum-transfer/requirements.txt
cd 2026/momentum-transfer
```

System requirements (ffmpeg, LaTeX with dvisvgm, cairo/pango and the Lato font)
are listed at the top of [requirements.txt](requirements.txt). `config.py` adds
the repository root to `sys.path`, so `themes/` imports work from this
sub-folder.

## Commands

```bash
python main.py list                 # all 19 scenes with film timestamps and lengths
python main.py chapters             # the 10 YouTube chapter markers
python main.py preview 10           # fast 480p15 preview of one scene
python main.py scene 10             # one scene at 1080p30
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
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_02_collaboration.py Scene02Collaboration
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_03_momentum.py Scene03Momentum
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_04_honey.py Scene04Honey
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_05_molecules.py Scene05Molecules
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_06_plate.py Scene06Plate
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_07_newton.py Scene07Newton
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_08_diffusivity.py Scene08Diffusivity
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_09_no_slip.py Scene09NoSlip
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_10_parabola.py Scene10Parabola
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_11_reynolds_dye.py Scene11ReynoldsDye
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_12_reynolds_number.py Scene12ReynoldsNumber
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_13_eddies.py Scene13Eddies
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_14_pressure_drop.py Scene14PressureDrop
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_15_mystery.py Scene15Mystery
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_16_turbulent.py Scene16Turbulent
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_17_unity.py Scene17Unity
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_18_synthesis.py Scene18Synthesis
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_19_subscribe.py Scene19Subscribe
```

### Individual scenes — 1080p (1920 × 1080, 30 fps)

```bash
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_01_hook.py Scene01Hook
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_02_collaboration.py Scene02Collaboration
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_03_momentum.py Scene03Momentum
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_04_honey.py Scene04Honey
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_05_molecules.py Scene05Molecules
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_06_plate.py Scene06Plate
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_07_newton.py Scene07Newton
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_08_diffusivity.py Scene08Diffusivity
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_09_no_slip.py Scene09NoSlip
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_10_parabola.py Scene10Parabola
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_11_reynolds_dye.py Scene11ReynoldsDye
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_12_reynolds_number.py Scene12ReynoldsNumber
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_13_eddies.py Scene13Eddies
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_14_pressure_drop.py Scene14PressureDrop
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_15_mystery.py Scene15Mystery
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_16_turbulent.py Scene16Turbulent
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_17_unity.py Scene17Unity
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_18_synthesis.py Scene18Synthesis
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_19_subscribe.py Scene19Subscribe
```

### Individual scenes — 2K / 1440p (2560 × 1440, 30 fps)

```bash
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_01_hook.py Scene01Hook
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_02_collaboration.py Scene02Collaboration
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_03_momentum.py Scene03Momentum
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_04_honey.py Scene04Honey
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_05_molecules.py Scene05Molecules
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_06_plate.py Scene06Plate
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_07_newton.py Scene07Newton
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_08_diffusivity.py Scene08Diffusivity
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_09_no_slip.py Scene09NoSlip
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_10_parabola.py Scene10Parabola
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_11_reynolds_dye.py Scene11ReynoldsDye
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_12_reynolds_number.py Scene12ReynoldsNumber
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_13_eddies.py Scene13Eddies
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_14_pressure_drop.py Scene14PressureDrop
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_15_mystery.py Scene15Mystery
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_16_turbulent.py Scene16Turbulent
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_17_unity.py Scene17Unity
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_18_synthesis.py Scene18Synthesis
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_19_subscribe.py Scene19Subscribe
```
## How the project is organised

```
momentum-transfer/
├── main.py                # CLI: list, chapters, preview, scene, render, check, export, audio-check
├── config.py              # palette (colour = quantity), fonts, chapters; durations come from narration.py
├── narration.py           # the script: (spoken text, visual hold) beats → beat times and scene lengths
├── narration_delivery.py  # sparse ElevenLabs delivery tags (each anchor must occur once in its scene)
├── manim_scenes/
│   ├── common.py          # the visual grammar: lifecycle, type, arrows, chips, boxes, readouts, countdown
│   ├── lesson_flow.py     # one-panel-at-a-time helpers (words_panel, replace_panel, freeze)
│   ├── flow_props.py      # PipeView p(x, r/R), PlateView p(x, y/h), tracers, Graph, Gauge, trains, swirls, pump
│   ├── stage3d.py         # projected 3D engine (the dye paraboloid: Hoop rings, Segments, a Mesh sheet)
│   ├── scene_01_hook.py … scene_19_subscribe.py
│   └── full_video.py      # FullVideo: all 19 scenes in order, one deterministic render
├── utils/
│   ├── momentum_models.py # every fluid, pipe and worked example as a small dataclass; verify() checks them
│   ├── momentum_data.py   # every spoken number recomputed, turned into words, found in the script; claims
│   ├── visual_contract_audit.py  # drawn props obey the physics (tracers at u(r), bullet = ½ cylinder, …)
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
| gold | `#F8CE59` | velocity, momentum, a boxed result |
| orange | `#FF9F43` | momentum flux, shear stress τ, drag |
| blue | `#42C6FF` | pressure, pressure drop |
| green | `#78D98B` | balanced forces, a check that passes |
| periwinkle | `#8FA8FF` | viscosity, molecules |
| teal | `#4FE0C8` | geometry: D, R, r, L, gradients |
| cyan | `#42D9EB` | Reynolds number, laminar regime, prompts |
| purple | `#B79AFF` | eddies, turbulence |
| coral | `#FF7A59` | heat, dissipation |
| lime | `#C3E88D` | concentration, mass transfer |
| rose | `#F78FB3` | dye |
| red | `#FF6B6B` | the no-slip zero, a trap |
| water / honey / liquid | `#4FA3E0` `#E0A84F` `#3B6E8F` | the fluids themselves |

### Rules that keep picture, voice and model in agreement

1. **Worked values come from the model.** `utils/momentum_models.py` holds every
   number used by the visuals and the narration:
   - Fluids: water 1000 kg/m³, 1.0 mPa·s (20 °C, rounded from CRC values);
     honey 1400 kg/m³, 7 Pa·s (typical, 2–10 Pa·s); the process liquid
     1000 kg/m³, 0.1 Pa·s (illustrative, light-oil-like).
   - Process pipe: D = 0.1 m, L = 100 m, U = 0.5 m/s → Re = 500, ΔP = 16 kPa,
     u_max = 1 m/s, τ_w = 4 Pa, QΔP = 63 W, warming 0.008 °C (c_p = 2000 J/kg·K,
     illustrative); spreading time D²/ν = 100 s, travel time D/U = 0.2 s;
     laminar entrance length ≈ 0.05 Re D = 2.5 m, short against 100 m.
   - Half-size pipe at the same Q: U = 2 m/s, Re = 1000, ΔP = 256 kPa (×16 =
     4 × 2 × 2), QΔP ≈ 1.005 kW.
   - Trains: 12 and 4 m/s, sandbags of 6 % of a train's mass, 16 rounds → 8.52
     and 7.48 m/s, total momentum unchanged, average 8 m/s.
   - Gas shear toy model (54 molecules, seed 20261219): 174 crossings down,
     165 up; downward crossers carry 0.58, upward 0.44 of the top speed.
   - Hot water at 80 °C ≈ 0.35 × its viscosity at 20 °C (Vogel); air at 100 °C
     ≈ 1.20 × (Sutherland).
   - Sliding plate: μ = 0.1 Pa·s, V = 0.4 m/s, h = 2 mm, A = 0.5 m² → du/dy =
     200 s⁻¹, τ = 20 Pa, F = 10 N; the start-up profile is the exact series
     solution, played in slow motion (h²/ν = 0.04 s).
   - 1 cm race: h²/ν = 100 s for water, 0.02 s for honey, ratio 5000.
   - Water at 1 m/s in the same pipes: Re = 100 000 and 200 000; Colebrook
     f = 0.0180 → 0.0156 (smooth), steel ε = 0.045 mm; pressure-drop factors
     27.8 (smooth), 32 (constant f) and 32.8 (steel).
   - 1/7-power profile: mean/max = 49/60 = 0.817 (82 %), laminar 50 %.
   - Water diffusivities: ν = 1.0 × 10⁻⁶, α = 1.43 × 10⁻⁷ and D_NaCl =
     1.5 × 10⁻⁹ m²/s → Pr ≈ 7, Sc ≈ 670.

   `python -m utils.momentum_models` runs the model's `verify()` checks.
   `python -m utils.momentum_data` finds all 47 spoken values, plus 24 claims,
   in the script.
2. **The drawing obeys the physics.** `python -m utils.visual_contract_audit`
   builds the props from the scenes' own views and helpers and checks 200
   contracts without rendering. Examples:
   - tracer dots move at u(r), four times faster at the centre of the
     half-size pipe;
   - the plate arrows follow the start-up solution and end as a straight line;
   - honey's profile is straight at 0.1 s while water's middle has barely
     moved;
   - the cylinder balance gives a straight-line τ(r);
   - every profile arrow has length ∝ 1 − (r/R)²;
   - the 3D dye bullet's area-weighted mean run is half its peak;
   - laminar dye is a straight centre-line thread;
   - spread time / travel time equals Re for both pipes;
   - gauges fall downstream; the heat disc brightens outward like r²;
   - chart points sit on 64/Re and on the Colebrook curves;
   - the three transport panels draw one erfc shape.

   A deliberately broken version (a triangular profile in place of the
   parabola) makes the audit fail.
3. **Narration drives timing.**
   - Each beat's window is its words at 2.65 words/s plus a scaled visual hold
     (`HOLD_SCALE = 0.7`).
   - Scenes wait on `beat(scene, t, i)` and end with `finish()`, which keeps
     something moving to the last frame.
4. **Live objects are never `.animate`d.**
   - Arrows, profiles, tracers, dye and gauges follow `Knob`s and
     `ValueTracker`s through `live()` rebuilds or their own updaters.
   - The stage changes only through `Param` tweens (`stage.turn`, `stage.fade`,
     `stage.zoom_to`, `stage.glide`).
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
   than its window is refused rather than stretched. To retime, edit the holds
   in `narration.py` (or `HOLD_SCALE`); scene lengths and cue sheets follow.

**Pacing** is 2,676 words over 20:31, about 130 words per finished minute.

- Predictions (the pipe, the plate, the race, the profile, pointier or
  flatter), the 3D bullet, the Moody chart and the Re challenge get the longest
  holds.
- Tags such as `[pause]` guide delivery but do not fix durations in v4. Measure
  the real audio and adjust the holds before the final render.

## Validation

See [the 14 December review](assets/references/scene_review.md) for the current
checks and preview evidence.

```bash
python -m compileall -q .           # syntax
python main.py check                # model, spoken numbers, visual contracts, transform cleanup, narration pace,
                                    # timing at 15 and 30 fps, FullVideo end to end, layout (mid-animation, safe area)
python -m utils.storyboard 10 --every 3 && python -m utils.contact_sheet scene_10
```

## Physics notes

* **Assumptions said aloud where they are used:** steady, fully developed,
  incompressible flow of a Newtonian liquid in a straight, horizontal, round
  pipe; laminar for Hagen–Poiseuille (scene 15 checks that Re stays below 2300
  after halving); the 2300/4000 limits are approximate and depend on
  disturbances.
* **Intuition vs proof.** The cylinder balance and "a slope that grows
  steadily is a parabola" replace the integration; the bullet's half volume is
  checked numerically, not proved on screen. The three factors 4 × 2 × 2 are a
  physical reading of 2⁴, confirmed by the boxed Hagen–Poiseuille equation.
* **Illustrative and schematic pictures are labelled on screen:** the slope
  race ("not to scale"), the gas model (a seeded toy), the plate ("slow
  motion"), the two clocks ("not to scale"), Reynolds' dye ("illustrative"), the
  eddies and the 1/7 profile ("schematic"), the non-Newtonian curves
  ("illustrative curves"), the 3D bullet ("illustrative"), the flowsheet
  ("schematic flowsheet"). The heat-disc colouring is computed from μ(du/dr)².
* **Sign convention.** The film uses the transport form τ_yx = −μ du/dy (flux
  flows from fast to slow, as in Bird, Stewart and Lightfoot); scene 07 notes
  that mechanics texts write τ = +μ du/dy for the stress on the upper surface.
* **The turbulent factors** depend on Re and roughness; ≈ 28× and ≈ 33× are
  for water at 1 m/s in the same two pipes, smooth or commercial steel
  (ε = 0.045 mm). They are a numerical experiment, not a general rule.
* **Power.** QΔP is the hydraulic power for the pipe loss alone, "before pump
  efficiency and the rest of the system are counted".
* **History:** Osborne Reynolds, *An experimental investigation of the
  circumstances which determine whether the motion of water shall be direct or
  sinuous* (Phil. Trans. R. Soc., 1883).
* **Omitted on purpose:** Bernoulli's equation, compressible flow, the full
  Navier–Stokes equations, boundary-layer theory, pump curves and efficiency,
  the Colebrook equation written out, and the kinetic-theory formula for gas
  viscosity.
* **Sources:**
  - R. B. Bird, W. E. Stewart and E. N. Lightfoot, *Transport Phenomena*, 2nd
    ed. (chapters 1–2, 5–6, 9, 17);
  - W. L. McCabe, J. C. Smith and P. Harriott, *Unit Operations of Chemical
    Engineering* (fluid flow in pipes, friction factors);
  - F. M. White, *Fluid Mechanics* (the Moody chart, Colebrook–White, the
    1/7-power profile);
  - CRC Handbook of Chemistry and Physics (properties of water);
  - the brief in [assets/references/](assets/references/Momentum_Transfer_Episode_Plan.pdf).

## Collaboration

- [Data Alchemist](https://www.youtube.com/@DataAlchemistAI)
- [eduX](https://www.youtube.com/@eduXinsight)
- [eduX companion tutorial on pipe sizing and pressure drop in Aspen HYSYS](https://www.youtube.com/watch?v=2nBuwyHhsSE)
- [eduX pump selection tutorial in DWSIM](https://www.youtube.com/watch?v=WIl1UCcld-U)
- [eduX introduction to Aspen HYSYS tutorial collection](https://www.eduxinsight.com/introduction-to-aspen-hysys/)

## Review of this edition

The [scene review](assets/references/scene_review.md) records the checks for
all 19 scenes. Timings are editorial, derived from the narration. Recorded
voice must be measured and matched before a final render.
