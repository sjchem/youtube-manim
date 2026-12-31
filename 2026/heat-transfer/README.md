# Heat Transfer — How Heat Really Moves

*Transport Phenomena · Part 02* — the second collaboration between **Data
Alchemist** (the physics, visualised) and **eduX** (the same ideas in equipment
design and process simulators such as Aspen HYSYS and DWSIM). It is a
visual-first lesson for chemical-engineering students (first and second year),
their teachers and anyone who has wondered why blowing on coffee works. It runs
**20:40** in 21 scenes, with 2,668 narrated words at about 129 words per minute.

**Central question:** *how can a 1 mm layer of deposit dramatically reduce an
industrial heat exchanger's performance?* Scene 01 shows the effect: U falls
from 484 to 142 W/(m²·K), a 71 % loss, in this illustrative example. Scene 16
(15:15–16:16) explains it, about 74 % of the way through. The film builds the
explanation from molecules up: heat vs temperature, molecules and lattices passing
energy, Fourier's law, diffusivity, the still film at a surface, Newton's law of
cooling, the two boundary layers, the Prandtl and Nusselt numbers, and thermal
resistances in series. The answer: a deposit with k = 0.2 W/(m·K), 75 times
worse than steel, adds 5 units of resistance to a wall that had only 2.07. Scene 17
then lets the viewer fix the exchanger (copper 143, double h 152, clean 484).
Scenes 18–19 take the idea into exchanger design: Q̇ = UAFΔT_lm, a 3.4× area
penalty, and the h-versus-pressure-drop balance. Scene 20 joins heat to momentum
(Episode 1) and mass (Episode 3).

The 21 scenes are grouped into the brief's ten YouTube chapters:

1. **The engineering mystery** (01): a 3D shell-and-tube exchanger fouls by 1 mm; U bars 484 → 142, −71 %.
2. **Theory meets practice** (02): Data Alchemist and eduX cards, the Episode 1 recap, three pillars with heat framed "Episode 2".
3. **Understanding heat** (03–05): a hot cup vs a big warm bath; a seeded toy gas and a lattice with free electrons; conduction, convection, radiation at a campfire.
4. **Fourier's law** (06–08): steel vs wood spoons (48 °C vs 20 °C after 10 min), q'' = −k dT/dy, 30 000 vs 300 W/m², the k ladder, thermal diffusivity with the bucket analogy.
5. **Conduction and convection** (09–10): blowing on coffee thins the still film from 2.6 to 0.65 mm; q'' = h(T_s − T_∞), 600 → 2 400 W/m²; h is not a property; h ranges.
6. **Boundary layers, Prandtl and Nusselt numbers** (11–13): computed Blasius and Pohlhausen layers; the momentum-vs-heat race (2.64× deeper in water); four fluids; Nu = 40 and the 0.6 mm effective film.
7. **Thermal resistance** (14–15): circuit ↔ heat analogy, R = L/k and 1/h, series addition, the hose bottleneck; the clean wall 1 + 0.07 + 1 = 2.07 → U ≈ 484.
8. **The mystery solved** (16–17): the deposit's 5 units, U 142, 71 % of the temperature drop across 1 mm; the three-fix challenge and kettle limescale.
9. **Heat exchanger engineering** (18–19): the 3D exchanger, counterflow profiles and LMTD ≈ 40 K, 967 kW, 3.4× area when fouled, four levers; baffles and the h ×1.7 / ΔP ×3.4 / power ×6.7 trade; eduX.
10. **The grand connection** (20–21): the story retold, Newton / Fourier / Fick, a dye drop for Episode 3 (mass transfer), the closing card.

No calculus is needed to follow the main story. Every idea runs
*predict → watch → name*: the picture moves first, and the formula arrives as its
name.

| File | What it is |
|---|---|
| [concept_summary.md](concept_summary.md) | Teaching guide: the story students follow, presentation rules, checks, what was omitted |
| [animation_plan.md](animation_plan.md) | Scene-by-scene visual plan with film timestamps (generated from the scene docstrings) |
| [narration_script.md](narration_script.md) | Full timestamped narration, clean prose (generated) |
| [narration_script_tagged.md](narration_script_tagged.md) | The same narration with sparse ElevenLabs delivery tags (generated) |
| [narration_cues.md](narration_cues.md) | Per-scene timing plan: word count, estimated speech, visual pause per beat (generated) |
| [youtube_package.md](youtube_package.md) | Titles, description with chapters, tags, thumbnail, pinned comment, collaboration links |
| [assets/references/scene_review.md](assets/references/scene_review.md) | Dated review of all 21 scenes |
| [assets/references/Heat_Transfer_Episode_Plan.pdf](assets/references/Heat_Transfer_Episode_Plan.pdf) | The brief |

## What the brief asked for, and what became of it

The brief (*Episode 2 — Heat Transfer: From Molecular Motion to Heat
Exchangers*) asks for a 16:30 episode in nine chapters around the 1 mm mystery:
heat vs temperature, Fourier's law, conduction and convection, boundary layers
with the Prandtl and Nusselt numbers, thermal resistance as the main payoff,
heat-exchanger engineering and the grand connection. Its worked numbers are
h = 1000 W/(m²·K) on each side, a 1 mm steel wall (k = 15) and a 1 mm deposit
(k = 0.2), giving U = 484 → 142 (−71 %). The lesson keeps every chapter, the
mystery and every number. It follows the brief's refinements:
- the 71 % is said to be "in this example", not a universal figure;
- solids conduct through lattice vibrations, and metals also through free
  electrons;
- water's Pr is about 7, air's about 0.7;
- turbulence thins the wall film but never removes conduction across it.

**Kept as short worked examples:**
- the tea-and-bath energy comparison (×200);
- q'' = −k dT/dy with 1 mm and 2 K (30 000 vs 300 W/m²) and α = k/ρc_p
  (steel 4 × 10⁻⁶ vs wood 1 × 10⁻⁷ m²/s);
- q'' = h ΔT (600 → 2 400 W/m²);
- Pr = ν/α = μc_p/k;
- Nu = hL/k = 40, with the film k/h = 0.6 mm;
- R = L/k and R = 1/h, the clean wall sum 2.07 → U ≈ 484, and the fouled sum
  7.07 → U ≈ 142;
- the three fixes;
- Q̇ = UAFΔT_lm → 967 kW, and the 3.4× area.

**Converted into actions or numerical experiments:**
- the molecular origin of conduction → a seeded toy gas whose crossings are
  counted (186 right, 176 left, but right-movers carry more energy), then a
  jiggling lattice with free electrons;
- transient conduction → the spoon race and the campfire rod, drawn from the
  erfc solution and labelled idealised;
- the boundary-layer equations → computed Blasius (velocity) and Pohlhausen
  (thermal) layers, shown as moving parcels and two edges, never written;
- the meaning of Pr → a race between a sliding wall and a hot wall in the same
  water (√Pr = 2.64), then four fluids from liquid sodium to process oil;
- local heat transfer along a plate → heat arrows ∝ 1/√x from the computed wall
  gradient;
- 1/U = ΣR → a resistance bar built segment by segment, then the temperature
  staircase;
- the LMTD formula → computed counterflow profiles with the shaded gap and the
  boxed value "the logarithmic mean of the gap";
- the turbulent correlation → only its exponents (h ∝ v^0.8, ΔP ∝ v^1.75), shown
  as three bars.

**Cut, as the brief's own scope allows:** transient-conduction detail (Biot
number, lumped capacitance), radiation calculations, boiling and condensation
(they appear only as the top of the h range), fins, the ε-NTU method, written-out
correlations (Dittus–Boelter, Sieder–Tate), cylindrical-wall resistance
(mentioned as "small geometry corrections"), F-factor charts and TEMA
fouling-factor tables.

**Runtime** is 20:40, against the brief's editorial target of 16:30. The extra
time is visual holds: predictions, the 3D exchanger, the race, the four-fluid
morph, the staircase and the challenge. Episode 1 ran over its target for the
same reason (20:31 against 18–19 minutes). To shorten it, lower `HOLD_SCALE`
first; the beats and audits follow.

## Why Manim Community Edition, not ManimGL

The channel's shared Oceanic theme (`../../themes`) is written for Manim CE, and
every audit in `utils/` drives CE scenes without rendering. ManimGL exists only
in the `youtube` env for older experiments. For depth, the lesson uses the
projected `stage3d.Stage`: the shell-and-tube exchanger in scenes 01, 18 and 20
has lit tube drums, amber deposit sleeves and live tracers. Cairo draws
`ThreeDScene` surfaces as faceted meshes, and fixed-in-frame captions misbehave.
No Manim plugins are needed. `manim_scenes/heat_props.py` draws walls, strips,
lattices, boundary layers, resistance bars and the exchanger from
`utils/heat_models.py`.

## Setup

```bash
# from the repository root (one level up)
pyenv activate youtube            # or any Python 3.10+ env with Manim CE 0.19–0.22
pip install -r heat-transfer/requirements.txt
cd 2026/heat-transfer
```

System requirements (ffmpeg, LaTeX with dvisvgm, cairo/pango and the Lato font)
are listed at the top of [requirements.txt](requirements.txt). `config.py` adds
the repository root to `sys.path`, so `themes/` imports work from this
sub-folder.

## Commands

```bash
python main.py list                 # all 21 scenes with film timestamps and lengths
python main.py chapters             # the 10 YouTube chapter markers
python main.py preview 16           # fast 480p15 preview of one scene
python main.py scene 16             # one scene at 1080p30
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
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_03_tea_bath.py Scene03TeaBath
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_04_molecules.py Scene04Molecules
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_05_three_ways.py Scene05ThreeWays
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_06_spoons.py Scene06Spoons
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_07_fourier.py Scene07Fourier
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_08_diffusivity.py Scene08Diffusivity
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_09_coffee.py Scene09Coffee
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_10_newton_cooling.py Scene10NewtonCooling
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_11_boundary_layers.py Scene11BoundaryLayers
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_12_prandtl.py Scene12Prandtl
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_13_nusselt.py Scene13Nusselt
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_14_resistance.py Scene14Resistance
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_15_clean_wall.py Scene15CleanWall
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_16_mystery.py Scene16Mystery
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_17_fixes.py Scene17Fixes
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_18_exchanger.py Scene18Exchanger
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_19_balance.py Scene19Balance
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_20_synthesis.py Scene20Synthesis
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_21_subscribe.py Scene21Subscribe
```

### Individual scenes — 1080p (1920 × 1080, 30 fps)

```bash
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_01_hook.py Scene01Hook
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_02_collaboration.py Scene02Collaboration
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_03_tea_bath.py Scene03TeaBath
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_04_molecules.py Scene04Molecules
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_05_three_ways.py Scene05ThreeWays
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_06_spoons.py Scene06Spoons
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_07_fourier.py Scene07Fourier
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_08_diffusivity.py Scene08Diffusivity
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_09_coffee.py Scene09Coffee
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_10_newton_cooling.py Scene10NewtonCooling
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_11_boundary_layers.py Scene11BoundaryLayers
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_12_prandtl.py Scene12Prandtl
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_13_nusselt.py Scene13Nusselt
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_14_resistance.py Scene14Resistance
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_15_clean_wall.py Scene15CleanWall
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_16_mystery.py Scene16Mystery
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_17_fixes.py Scene17Fixes
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_18_exchanger.py Scene18Exchanger
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_19_balance.py Scene19Balance
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_20_synthesis.py Scene20Synthesis
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_21_subscribe.py Scene21Subscribe
```

### Individual scenes — 2K / 1440p (2560 × 1440, 30 fps)

```bash
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_01_hook.py Scene01Hook
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_02_collaboration.py Scene02Collaboration
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_03_tea_bath.py Scene03TeaBath
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_04_molecules.py Scene04Molecules
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_05_three_ways.py Scene05ThreeWays
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_06_spoons.py Scene06Spoons
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_07_fourier.py Scene07Fourier
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_08_diffusivity.py Scene08Diffusivity
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_09_coffee.py Scene09Coffee
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_10_newton_cooling.py Scene10NewtonCooling
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_11_boundary_layers.py Scene11BoundaryLayers
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_12_prandtl.py Scene12Prandtl
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_13_nusselt.py Scene13Nusselt
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_14_resistance.py Scene14Resistance
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_15_clean_wall.py Scene15CleanWall
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_16_mystery.py Scene16Mystery
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_17_fixes.py Scene17Fixes
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_18_exchanger.py Scene18Exchanger
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_19_balance.py Scene19Balance
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_20_synthesis.py Scene20Synthesis
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_21_subscribe.py Scene21Subscribe
```

## Organisation

```
heat-transfer/
  config.py               titles, colours (colour = quantity), chapters, render settings
  narration.py            the script as beats (text, hold); scene lengths derive from it
  narration_delivery.py   sparse ElevenLabs delivery tags, anchored to sentence starts
  main.py                 SCENE_MAP, list / chapters / preview / scene / render / check / export
  manim_scenes/
    common.py, lesson_flow.py, stage3d.py, full_video.py   shared engine (same API as Episode 1)
    heat_props.py         walls, strips, lattices, plates, resistance bars, the 3D exchanger
    scene_01_hook.py … scene_21_subscribe.py
  utils/
    heat_models.py        every number and simulation (no Manim)
    heat_data.py          spoken numbers and claims, checked against the script
    visual_contract_audit.py, layout_audit.py, timing_audit.py, narration_audit.py, …
```

## Rules that keep picture, voice and model in agreement

1. **No number is typed in a scene.**
   - Every given and every answer lives in `utils/heat_models.py` as a small
     frozen dataclass, with its source.
   - `utils/heat_data.py` rebuilds each spoken number in words from the model
     and finds it in the narration.

   The worked values:
   - Tea and bath: 0.25 kg at 80 °C vs 150 kg at 40 °C; energy above 20 °C
     differs ×200; final ≈ 40.07 °C.
   - Toy gas (64 molecules, seed 20261220): 186 crossings right, 176 left;
     right-movers carry more energy.
   - Spoons: tea at 80 °C, fingers 5 cm up, 10 min, semi-infinite erfc →
     steel 48 °C, wood 20 °C; α ratio 39.8.
   - Slab: 1 mm, 2 K → steel 30 000, wood 300 W/m².
   - Diffusivities: steel 3.98 × 10⁻⁶, wood 1.0 × 10⁻⁷, water α = 1.44 × 10⁻⁷
     and ν = 1.0 × 10⁻⁶ m²/s → Pr ≈ 7; air Pr ≈ 0.70.
   - Coffee: h = 10 → 40, ΔT = 60 K → 600 → 2 400 W/m²; film k/h = 2.6 →
     0.65 mm.
   - Blasius f''(0) = 0.33206, δ₉₉ at η = 4.91; Pohlhausen δ_t/δ = 7.68
     (Pr 0.01), 1.148 (air), 0.500 (water), 0.081 (oil, Pr 1600).
   - Race in water: √Pr = 2.64.
   - Nusselt: water, D = 2.4 cm, h = 1000 → Nu = 40, film 0.6 mm.
   - Speed trade: doubling v → h ×1.74, ΔP ×3.36, pumping power ×6.73.
   - Clean wall: 1 + 0.067 + 1 = 2.067 m²·K/kW → U = 483.9; drops 29.0 / 1.9 /
     29.0 K.
   - Fouled wall: + 5 → 7.067 → U = 141.5 (−71 %); deposit drop 42.5 K
     (71 % of 60 K); deposit/steel = 75.
   - Fixes: copper 142.8, double cold h 152.3, clean 483.9.
   - Exchanger: 100 → 45 / 20 → 40, gaps 60 / 25, LMTD 39.98 K, 50 m² clean →
     967 kW; fouled needs ×3.42 (171 m²).

   `python -m utils.heat_models` runs the model's `verify()` checks.
   `python -m utils.heat_data` finds all 53 spoken values, plus 22 claims, in
   the script.
2. **The drawing obeys the physics.** `python -m utils.visual_contract_audit`
   builds the props from the scenes' own helpers and checks 48 contracts
   without rendering. Examples:
   - steel handles are warmer than wood at every point and both cool outward;
   - small buckets fill ahead of big ones;
   - both boundary-layer edges thicken downstream, and air's thermal edge lies
     just above the velocity edge;
   - heat arrows shrink like 1/√x;
   - the race depths stand in the ratio √Pr;
   - resistance bars are ∝ R, and the longest is the deposit;
   - the staircase falls monotonically and its drops add to 60 K;
   - the counterflow profiles end at the right temperatures, the gap stays
     open, and the LMTD lies between the end gaps;
   - the zig-zag path passes every baffle through its window.

   A deliberately broken model (swapped fixes, reversed h ranges) makes the
   audit fail.
3. **Narration drives timing.**
   - Each beat's window is its words at 2.65 words/s plus a scaled visual hold
     (`HOLD_SCALE = 0.65`).
   - Scenes wait on `beat(scene, t, i)` and end with `finish()`, which keeps
     something moving to the last frame.
4. **Live objects are never `.animate`d.**
   - Arrows, strips, lattices, parcels, readouts and the exchanger follow
     `Knob`s through `live()` rebuilds or their own updaters.
   - The stage changes only through `Param` tweens (`stage.turn`,
     `stage.zoom_to`, `stage.glide`).
   - Updaters are cleared before anything fades.

## Recording the narration (ElevenLabs, cloned voice)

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

**Pacing** is 2,668 words over 20:40, about 129 words per finished minute.

- Predictions get the longest holds: which holds more energy, which spoon
  burns, which reaches further, thicker or thinner, where the total lands, which
  resistance controls, what else rises. So do the 3D exchanger, the four-fluid
  morph and the fix-it challenge.
- Tags such as `[pause]` guide delivery but do not fix durations. Measure the
  real audio and adjust the holds before the final render.

## Validation

See [the 16 December review](assets/references/scene_review.md) for the
current checks and preview evidence.

```bash
python -m compileall -q .           # syntax
python main.py check                # model, spoken numbers, visual contracts, transform cleanup, narration pace,
                                    # timing at 15 and 30 fps, FullVideo end to end, layout (mid-animation, safe area)
python -m utils.storyboard 16 --every 3 && python -m utils.contact_sheet scene_16
```

## Physics notes

* **Assumptions said aloud where they are used:**
  - one-dimensional steady conduction with constant properties;
  - a thin plane wall, so equal areas on both sides (scene 15 says real tubes
    need small geometry corrections);
  - the same illustrative film coefficient, h = 1000 W/(m²·K), on both sides;
  - a laminar flat plate for the boundary layers;
  - turbulent smooth-tube exponents for the speed trade;
  - pure counterflow (F = 1) in scene 18.
* **Intuition vs proof.**
  - The still film (k/h thick) is a model for the region where conduction
    carries the heat, not a literal stagnant sheet.
  - The bucket chain is labelled an analogy.
  - The gas is a seeded toy, not kinetic theory.
* **Illustrative and schematic pictures are labelled on screen.** These are the
  exchanger's deposit thickness, the toy gas, the lattice jiggle, the idealised
  spoons (side losses ignored), the magnified coffee film, the boundary-layer
  scale, the clipped sodium layer, the wall stacks (schematic widths; the
  resistance bars are to scale), the shell cutaway and the kettle elements.
* **The deposit's k = 0.2 W/(m·K)** is the brief's illustrative value. Real
  deposits range from about 0.1 (oily or biological films) to about 2
  (dense scale). The 71 % belongs to this example, not to fouling in general.
* **Sign convention.** Fourier's law is written q''_y = −k dT/dy, with the
  minus sign explained on screen: heat flows down the temperature gradient.
* **Omitted on purpose:** transient-conduction detail, radiation calculations,
  boiling and condensation, fins, ε-NTU, written-out correlations,
  cylindrical-wall resistance, F-factor charts and fouling-factor tables.
* **Sources:**
  - T. L. Bergman, A. S. Lavine, F. P. Incropera and D. P. DeWitt,
    *Fundamentals of Heat and Mass Transfer* (Table 1.1 h ranges; chapters 1–3,
    6–7, 11);
  - R. B. Bird, W. E. Stewart and E. N. Lightfoot, *Transport Phenomena*, 2nd
    ed. (chapters 9–10, 14);
  - H. Schlichting and K. Gersten, *Boundary-Layer Theory* (Blasius,
    Pohlhausen);
  - W. L. McCabe, J. C. Smith and P. Harriott, *Unit Operations of Chemical
    Engineering* (heat exchangers, LMTD, fouling);
  - the brief in [assets/references/](assets/references/Heat_Transfer_Episode_Plan.pdf).

## Collaboration

- [Data Alchemist](https://www.youtube.com/@DataAlchemistAI)
- [eduX](https://www.youtube.com/@eduXinsight)
- [Episode 1 — Momentum Transfer](../momentum-transfer/README.md)

## Review of this edition

The [scene review](assets/references/scene_review.md) records the checks for
all 21 scenes. Timings are editorial, derived from the narration. Recorded
voice must be measured and matched before a final render.
