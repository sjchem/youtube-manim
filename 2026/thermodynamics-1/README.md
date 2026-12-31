# Thermodynamics — How Energy Actually Moves

*Visual Chemistry* · Thermodynamics · Part 1 · Data Alchemist. A visual
introduction to the **first law of thermodynamics** for Class 11 students
(NCERT Chemistry, Unit 5, *Thermodynamics*, §5.1–5.2), first-year college
students and their teachers. It runs **16:56** in 15 scenes and uses the
chemistry sign convention **ΔU = q + w** (work done *on* the system is
positive).

**Central question:** *where does the energy go, and how do we keep score?*
The film opens with three puzzles: a bicycle pump that gets warm with no
flame, a squeezed gas that lifts a weight, and a gas that spreads into an
empty box without doing any work. The answers arrive in this order:

- **05:56 (scene 07).** The pump: an inward piston sends molecules back
  faster (3 → 5), so the energy came in as work, not heat.
- **06:21 (scene 08).** The scorekeeping rule, ΔU = q + w, with the
  textbook examples.
- **12:13 (scene 12, 72 %).** Where the work comes from. At constant
  temperature, ΔU = 0, so every joule of work out came in from the reservoir
  as heat (q = −w). With insulation and no reservoir, the gas pays from its
  own U and cools to 220 K.
- **13:34–14:17 (scene 13).** The empty box: nothing to push against, so
  w = 0, q = 0, ΔU = 0, and the temperature stays at 300 K. "A volume change
  alone never tells you the work."

The 15 scenes are grouped into the brief's 11 YouTube chapters:

1. **The pump that gets hot** (01) A 3D pump warms as it is pushed; a loaded piston lifts; a partition lifts on a vacuum; the question.
2. **First, draw a boundary** (02–03) System, surroundings and a teal boundary; open pot, closed cylinder, isolated flask; trap: insulated is not isolated.
3. **What energy is hiding inside?** (04–05) Molecules fly, spin and vibrate: internal energy U. Moving the whole cylinder leaves U unchanged. A cup and a tank at 60 °C hold different U (×1000).
4. **Heat and work move energy** (06–07) A hot plate gives q and a push gives w; the bank analogy; the pump explained molecule by molecule.
5. **The first law: ΔU = q + w** (08) Signs follow the energy; +100 J − 40 J → +60 J; an insulated push of 60 J → +60 J.
6. **The destination, not the journey** (09) Two hikers on a 3D hill: same 800 m climb, trails 1.9 km and 5.7 km; two routes with the same ΔU = +60 J.
7. **How a gas pushes the outside world** (10) Gas pressure vs external pressure; w = −p_ext ΔV; 1 → 3 L at 1 bar gives w = −200 J, the area on a pV graph.
8. **One heavy load or many grains of sand?** (11) A sudden drop gives 200 J; sand in 2, 4 and 16 steps gives 250, 285 and 317 J, rising toward the reversible ≈ 330 J.
9. **Where does the work come from?** (12) Isothermal q = −w (≈ 330 J and 200 J of heat); insulated expansion cools 300 → 220 K.
10. **Expansion without work** (13) Free expansion into a vacuum: w = q = ΔU = 0, 300 K → 300 K, set beside the insulated piston (220 K).
11. **What the first law can, and cannot, tell us** (14–15) Challenge (+150 J work in, 50 J heat out → +100 J); a cycle has ΔU = 0, so no free-energy machine; no direction without entropy; synthesis; enthalpy next.

Each idea runs *predict → watch → name*. There are seven countdown predictions:
- is an insulated cylinder isolated?
- which holds more U, the cup or the tank?
- does the molecule leave faster or slower?
- what happens to U when 100 J comes in as heat and 40 J leaves as work?
- more work, or less, with sand?
- where did the energy come from?
- did the gas do work on the vacuum?

They are followed by a "your turn" challenge. The film never shows more than
three lines of algebra at once. Every formula arrives after its picture.

| File | What it is |
|---|---|
| [concept_summary.md](concept_summary.md) | Teaching guide: the story students follow, presentation rules, checks, what was converted or cut |
| [animation_plan.md](animation_plan.md) | Scene-by-scene visual plan with film timestamps (generated from the scene docstrings) |
| [narration_script.md](narration_script.md) | Full timestamped narration, clean prose (generated) |
| [narration_script_tagged.md](narration_script_tagged.md) | The same narration with sparse ElevenLabs delivery tags (generated) |
| [narration_cues.md](narration_cues.md) | Per-scene timing plan: words, estimated speech and visual pause per beat (generated) |
| [youtube_package.md](youtube_package.md) | Titles, description with chapters, tags, thumbnail, pinned comment |
| [assets/references/scene_review.md](assets/references/scene_review.md) | Dated review of all 15 scenes |
| [assets/references/](assets/references/) | The brief, *Thermodynamics Part 1* (narration script, 11 scenes) |

## What the brief asked for, and what became of it

The brief was already light on algebra. Its 11 scenes became 15, because a
few ideas were each given their own screen and picture: the system kinds,
temperature vs U, the pump explained, and the challenge. Every formula,
derivation and example was triaged:

| Brief item | Kept / converted / cut | In the film |
|---|---|---|
| Pump hook, three opening puzzles | **kept, in 3D** | Scene 01: the pump's temperature is coupled to the piston (illustrative 300 → 353 K); loaded piston; vacuum box |
| System, surroundings, boundary; open / closed / isolated | **kept** | Scenes 02–03, with a pot, a cylinder and a vacuum flask; "a perfectly isolated system is an idealisation" |
| "Insulated ≠ isolated" | **kept, as a trap** | Scene 03 countdown, a crossed-out heat arrow, and the piston still bringing work in |
| Internal energy: translation, rotation, vibration, interactions | **kept, as motion** | Scene 04: live dumbbell molecules; sliding and lifting the cylinder leave U unchanged |
| Cup vs tank at the same temperature | **kept, with numbers** | Scene 05: 0.25 L vs 250 L at 60 °C → ×1000 U; ideal gas U depends only on T (there and back) |
| Heat vs work; the bank-transfer analogy | **kept** | Scene 06 |
| Why the pump warms | **converted** | The brief's prose became a molecule hitting a still piston (3 → 3) and a moving one (3 → 5), then a warming 3D gas (07) |
| ΔU = q + w, signs, 100 / −40 / 60 and insulated 60 J | **kept** | Scene 08, on the gold account tank |
| State function; hikers; routes 100/−40 and 80/−20 | **kept, in 3D** | Scene 09: a computed hill whose trails both climb 800 m (1.9 km vs 5.7 km) |
| w = −p_ext ΔV; 1 → 3 L at 1 bar = −200 J | **kept** | Scene 10, with a live volume readout and the pV rectangle |
| Heavy load vs sand; reversible = maximum work | **converted** | A numerical experiment of 1, 2, 4 and 16 equal pressure steps (200, 250, 285, 317 J) toward ≈ 330 J (11). The formula w_rev = −nRT ln(V₂/V₁) is not shown; it is only checked in the model |
| Isothermal: where the work comes from, q = −w | **kept** | Scene 12: paired bars, ≈ 330/330 J and 200/200 J |
| Insulated expansion cools | **kept, with a computed example** | A monatomic gas against 1 bar: 1 → 2.2 L, 300 → 220 K, w = −120 J (12, 13). The 220 K figure is a model value; the brief gives no number |
| Free expansion: w = q = ΔU = 0 | **kept, as the hero** | Scene 13: the partition lifts and the gas fills three times the volume at 300 K |
| Real gases cool slightly (Joule–Thomson-like) | **reduced** | One spoken line and one small caption (13) |
| Cycle: ΔU = 0, no perpetual motion | **kept** | Scene 14: a pV loop, "something always pays" |
| Direction (entropy), enthalpy | **deferred** | Teased: entropy "later", enthalpy "next time" (15) |
| Molar heat capacities, C_p − C_v, adiabatic pV^γ | **cut** | Not in the brief's scope for Part 1; the pump's γ = 1.4 curve is used only inside the model |

## Why Manim Community Edition, not ManimGL

ManimGL is installed in the `youtube` pyenv env. But the shared
`../../themes/oceanic_next.py`, which gives every video on the channel its look,
is written against Manim CE (`manim_themes`), and one `FullVideo` render cannot
mix engines. So the lesson is built on **Manim CE 0.22**.

The projected engine in `manim_scenes/stage3d.py` (no `ThreeDScene`) draws the
3D views:
- the glass cylinder with its piston, loads, sand, insulating jacket and hot
  plate;
- the live gas;
- the pot and the vacuum flask;
- the rigid vacuum box;
- the hill with two trails;
- the spinning, vibrating molecules.

Graphs, equations and captions stay in screen space for legibility.

No Manim plugin is used. The recurring props live in
`manim_scenes/thermo_props.py`:
- `Cylinder`: knobs `h` (piston height) and `temp` (kelvin). `couple(fn)`
  lets the model set the temperature from the volume every frame.
- `GasCloud`: a seeded `GasSim` with exact wall reflection. Speeds scale as
  √(T/T₀), and three speed bins are coloured cold → hot.
- `VacuumBox`, `PVGraph` (staircases, areas) and `mountain_stage`.
- `Thermometer`, `AccountTank` (the U balance) and `Dumbbells`.

## Setup

```bash
# from the repository root (one level up)
pyenv activate youtube            # or any Python 3.10+ env with Manim CE 0.19–0.22
pip install -r thermodynamics-1/requirements.txt
cd 2026/thermodynamics-1
```

System requirements are listed at the top of
[requirements.txt](requirements.txt): ffmpeg, LaTeX with dvisvgm, cairo/pango
and the Lato font. `config.py` adds the repository root to `sys.path`, so
`themes/` imports work from this sub-folder.

## Commands

```bash
python main.py list                 # all 15 scenes with film timestamps and lengths
python main.py chapters             # the 11 YouTube chapter markers
python main.py preview 13           # fast 480p15 preview of one scene
python main.py scene 13             # one scene at 1080p30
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

Render output goes to `media/`, which git ignores. `output/` holds storyboards
and audit logs. A full high-quality render takes hours on a laptop, so preview
single scenes first.

### Individual scenes — 480p previews (854 × 480, 15 fps)

```bash
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_01_pump.py Scene01Pump
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_02_boundary.py Scene02Boundary
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_03_kinds.py Scene03Kinds
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_04_inside.py Scene04Inside
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_05_temperature.py Scene05Temperature
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_06_heat_work.py Scene06HeatWork
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_07_pump_explained.py Scene07PumpExplained
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_08_first_law.py Scene08FirstLaw
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_09_state_function.py Scene09StateFunction
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_10_pv_work.py Scene10PVWork
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_11_sand.py Scene11Sand
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_12_where_from.py Scene12WhereFrom
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_13_free_expansion.py Scene13FreeExpansion
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_14_your_turn.py Scene14YourTurn
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_15_synthesis.py Scene15Synthesis
```

### Individual scenes — 1080p (1920 × 1080, 30 fps)

```bash
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_01_pump.py Scene01Pump
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_02_boundary.py Scene02Boundary
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_03_kinds.py Scene03Kinds
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_04_inside.py Scene04Inside
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_05_temperature.py Scene05Temperature
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_06_heat_work.py Scene06HeatWork
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_07_pump_explained.py Scene07PumpExplained
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_08_first_law.py Scene08FirstLaw
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_09_state_function.py Scene09StateFunction
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_10_pv_work.py Scene10PVWork
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_11_sand.py Scene11Sand
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_12_where_from.py Scene12WhereFrom
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_13_free_expansion.py Scene13FreeExpansion
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_14_your_turn.py Scene14YourTurn
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_15_synthesis.py Scene15Synthesis
```

### Individual scenes — 2K / 1440p (2560 × 1440, 30 fps)

```bash
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_01_pump.py Scene01Pump
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_02_boundary.py Scene02Boundary
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_03_kinds.py Scene03Kinds
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_04_inside.py Scene04Inside
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_05_temperature.py Scene05Temperature
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_06_heat_work.py Scene06HeatWork
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_07_pump_explained.py Scene07PumpExplained
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_08_first_law.py Scene08FirstLaw
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_09_state_function.py Scene09StateFunction
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_10_pv_work.py Scene10PVWork
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_11_sand.py Scene11Sand
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_12_where_from.py Scene12WhereFrom
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_13_free_expansion.py Scene13FreeExpansion
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_14_your_turn.py Scene14YourTurn
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_15_synthesis.py Scene15Synthesis
```

## How the project is organised

```
thermodynamics-1/
├── main.py                # CLI: list, chapters, preview, scene, render, check, export, audio-check
├── config.py              # palette (colour = quantity), temp_color, fonts, chapters; durations come from narration.py
├── narration.py           # the script: (spoken text, visual hold) beats → beat times and scene lengths
├── narration_delivery.py  # sparse ElevenLabs delivery tags (each anchor must occur once in its scene)
├── manim_scenes/
│   ├── common.py          # the visual grammar: lifecycle, beats, type, arrows, chips, boxes, closing card
│   ├── lesson_flow.py     # one-panel-at-a-time helpers
│   ├── thermo_props.py    # Cylinder, GasCloud, VacuumBox, PVGraph, hill, Thermometer, AccountTank, Dumbbells
│   ├── stage3d.py         # projected 3D engine for geometry, perspective and lighting
│   ├── scene_01_pump.py … scene_15_synthesis.py
│   └── full_video.py      # FullVideo: all 15 scenes in order, one deterministic render
├── utils/
│   ├── thermo_models.py   # every worked example and moving picture as a small dataclass; verify() checks them
│   ├── thermo_data.py     # every spoken number recomputed, turned into words, found in the script
│   ├── visual_contract_audit.py  # drawn props obey the physics (pump warms, gas stays in, 220 K, PV areas, …)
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
| teal | `#4FE0C8` | the system boundary |
| orange | `#FF9F43` | heat, q |
| blue | `#42C6FF` | work, w |
| gold | `#F8CE59` | internal energy U and ΔU (the account tank) |
| periwinkle | `#8FA8FF` | external pressure p_ext |
| cyan | `#42D9EB` | volume V |
| ice → warm → hot | `#7FD4FF` `#FFD08A` `#FF5A3C` | molecules and thermometers by temperature (`cfg.temp_color`) |
| purple | `#B79AFF` | matter crossing (open systems) |
| bronze | `#C08A4E` | insulation |
| green | `#78D98B` | a result, a check |
| red | `#FF6B6B` | a trap, something forbidden |

### Rules that keep picture, voice and model in agreement

1. **Worked values come from the model.** `utils/thermo_models.py` holds every
   example used by the visuals and the narration:
   - Sign convention ΔU = q + w; 1 bar·L = 100 J.
   - Scene 08: q +100, w −40 → ΔU +60 J; insulated q 0, w +60 → ΔU +60 J.
   - Scene 09: routes 100/−40 and 80/−20 → +60 J. The Gaussian hill climbs
     800 m; the steep trail is 1.86 km and the winding one 5.66 km (×3.03).
   - Scene 05: cup 0.25 L and tank 250 L at 60 °C, a ratio of 1000.
   - Pump (illustrative): air, γ = 1.4, volume ratio 1.5, 300 → 353 K.
   - Piston hit (illustrative units): speed 3; still → 3, inward 1 → 5,
     retreating → 1.
   - Scene 10: 1 → 3 L at 1 bar: ΔV = 2 L, w = −200 J (compression check:
     w = +200 J).
   - Scenes 11–12: ideal gas at 300 K, 3 bar, 1 L → 3 L. Equal pressure steps
     give 200, 250, 285 and 317 J for 1, 2, 4 and 16 steps; reversible
     pV ln 3 = 329.6 ≈ 330 J; q = −w.
   - Insulated expansion: monatomic, against 1 bar → 2.2 L, 220 K,
     w = −120 J.
   - Free expansion: p_ext = 0 → w = q = ΔU = 0, T = 300 K, ×3 volume,
     p₂ = 1 bar.
   - Challenge: w +150, q −50 → ΔU +100 J.

   `python -m utils.thermo_models` runs 35 model checks.
   `python -m utils.thermo_data` finds all 38 spoken values (in words), plus
   17 claims, in the script.
2. **The drawing obeys the physics.** `python -m utils.visual_contract_audit`
   builds the props and checks 76 contracts without rendering. It checks
   that:
   - the pump only warms as it is pushed, landing on the model's 353 K;
   - the scene 07 bead touches the moving face and leaves at 3 or 5;
   - the gas never leaves its cylinder while the piston moves;
   - free expansion moves most molecules across without changing any speed;
   - the insulated piston cools steadily to 220 K;
   - every pV staircase encloses exactly the model's joules, with corners on
     the isotherm;
   - heat and work arrows cross the right boundary in the right direction;
   - both hikers share valley, summit and the 800 m climb;
   - the U tank fills in proportion to its balance, and the thermometer
     rises with T.

   `--negative` deliberately breaks five props: a pump that cools, a bounce
   with half the speed gain, gas mapped outside the glass, a partition that
   never lifts, and an upper staircase. The audit catches all five.
3. **Narration drives timing.**
   - Each beat's window is its words at 2.65 words/s plus a scaled visual hold
     (`HOLD_SCALE = 0.72`).
   - Scenes wait on `beat(scene, t, i)` and end with `finish()`, which keeps
     something moving to the last frame.
4. **Live objects are never `.animate`d.** The cylinder, gas, box, hill and
   tank change only through `Knob`/`Param` tweens (`to_litres`, `to_temp`,
   `lift.to`, `stage.turn`, `stage.fade`) and stage updaters. Temperatures
   that follow the volume are *coupled* to the model (`Cylinder.couple`), not
   keyframed.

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

**Pacing:** 2,036 words over 16:56, about 120 words per finished minute.

- This is below the channel's usual 130–140 wpm on purpose. The brief runs
  about 19–20 minutes at its own pace. The visual-first holds need time to
  watch the 3D pump, the live gas, the sand staircase, the vacuum box filling
  and the hill.
- Tags such as `[pause]` guide delivery but do not fix durations in v4.
  Measure the real audio and adjust the holds before the final render.

## Validation

See [the 18 December review](assets/references/scene_review.md) for the
current checks and preview evidence.

```bash
python -m compileall -q .           # syntax
python main.py check                # model, spoken numbers, visual contracts, transform cleanup, narration pace,
                                    # timing at 15 and 30 fps, FullVideo end to end, layout (mid-animation, safe area)
python -m utils.visual_contract_audit --negative   # the audit must catch five broken props
python -m utils.storyboard 13 --every 3 && python -m utils.contact_sheet scene_13
```

## Science notes

* **Sign convention.** Chemistry (IUPAC/NCERT): ΔU = q + w, where w is the
  work done *on* the system. Physics texts often write ΔU = Q − W with W done
  *by* the system. Both say the same thing; only the bookkeeping sign
  differs. The film uses one convention throughout and never mixes them.
* **Ideal gas.** Scenes 05 and 11–13 assume an ideal gas, so U depends only on
  T. The narration says so where it is used, and scene 13 adds that real
  gases change temperature slightly.
* **Illustrative values are labelled on screen:**
  - the pump's 300 → 353 K (a quick adiabatic squeeze of air; a real pump
    warms less);
  - the piston-hit speeds (illustrative units);
  - the blocks and sand as extra outside pressure ("schematic");
  - the hill (a computed Gaussian, not a real mountain).
* **Equal pressure steps.** The sand experiment removes equal pressure
  steps, and each step expands isothermally to the new external pressure. So
  every staircase corner sits on the isotherm, and the total work climbs
  toward the reversible limit nRT ln(V₂/V₁) = pV ln 3 ≈ 330 J. That formula
  is checked in the model, not derived on screen.
* **The 220 K example** is a monatomic ideal gas (U = 3/2 nRT) expanding
  irreversibly against a steady 1 bar until its pressure is 1 bar. From the
  energy balance, V₂ = 2.2 L and T₂ = 220 K.
* **Omitted on purpose:**
  - heat capacities and C_p − C_v;
  - the reversible adiabatic law pV^γ = constant;
  - the derivation of w_rev = −nRT ln(V₂/V₁) by integration;
  - the Joule–Thomson effect in detail;
  - enthalpy (next episode);
  - entropy and the second law (later).
* **Sources:**
  - NCERT Chemistry Part I, Class 11, Unit 5 *Thermodynamics*;
  - P. Atkins & J. de Paula, *Physical Chemistry*, ch. 2;
  - OpenStax *Chemistry 2e*, ch. 5 and 16;
  - the brief in [assets/references/](assets/references/).
