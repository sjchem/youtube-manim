# The Hidden Energy Map — Enthalpy, Calorimetry and Hess's Law

*Visual Chemistry* · Thermodynamics · Part 2 · Data Alchemist. A visual lesson
on the **applications of the first law** for Class 11 students (NCERT
Chemistry, Unit 5, *Thermodynamics*, §5.2–5.5), first-year college students
and their teachers. It runs **18:32** in 16 scenes, follows
[Part 1](../thermodynamics-1/) and keeps its chemistry sign convention,
**ΔU = q + w**.

**Central question:** *how do you measure the heat of a reaction you can't run
cleanly?* Graphite burning to carbon monoxide always makes some CO₂, so no
thermometer can read that reaction alone. The answer arrives in this order:

- **01:11–04:30 (scenes 02–04).** A reaction under the open air must make
  room for itself. The heat it gives out at constant pressure has a name,
  enthalpy: q_p = ΔH. ΔH and ΔU differ by the push on the air, ΔH = ΔU + Δn_g RT.
- **04:30–07:57 (scenes 05–07).** A thermometer reads chemistry. A
  calorimeter turns 1.5 K into 12 kJ. A rigid bomb gives ΔU, and an open cup
  gives ΔH.
- **10:06 (scene 10).** Hess's law. A lift and a detour both end three floors
  up, so ΔH depends only on the start and the end.
- **11:02–12:16 (scene 11, ≈ 63 %).** The puzzle is solved:
  −393.5 − (−283.0) = **−110.5 kJ/mol** for C(graphite) + ½O₂ → CO, a
  reaction we never ran cleanly.
- After that, the map is extended:
  - formation enthalpies give it a sea level (12);
  - bonds explain why fuels release energy (13);
  - the Born–Haber cycle finds a lattice enthalpy no one can measure (14).

The 16 scenes are grouped into the brief's 11 YouTube chapters:

1. **A reaction you can't run cleanly** (01) A 3D graphite flame makes a CO + CO₂ mixture. Two measurable burns, and the energy building teased.
2. **A reaction needs room: enthalpy** (02–03) A reaction makes gas under a free piston, and 30 → 60 molecules lift it 1 → 2 L. q_p = ΔU + pΔV, so H = U + pV and q_p = ΔH. Trap: "enthalpy is stored heat".
3. **Why ΔH and ΔU can differ** (04) −100 kJ heat, −5 kJ work → ΔU = −105 kJ. Δn_g = 2 at 298 K gives 2RT ≈ 5 kJ, so ΔH = ΔU + Δn_g RT.
4. **Reading chemical energy with a thermometer** (05–06) A 3D coffee-cup calorimeter goes 25.0 → 26.5 °C: q_rxn = −q_cal = −12 kJ. Then q = mcΔT: the same 4.18 kJ warms water by 1 K and iron by 9.3 K.
5. **Two calorimeters, two measurements** (07) A 3D bomb (q_V = ΔU) and a cup (q_p = ΔH). CO burns: −281.8 vs −283.0 kJ, because the air pushes in on a shrinking gas.
6. **Heating without a temperature rise** (08–09) A computed heating curve for water, with a molecule box: 6.01 and 40.79 kJ/mol. H₂O(l) and H₂O(g) are 44 kJ apart. C_p − C_v = R.
7. **Hess's law: the energy staircase** (10–11) The 3D building, then the carbon map with values. The central question is answered.
8. **Standard enthalpy of formation** (12) Sea level. Elements at zero, diamond +1.9. ΔH° = Σ products − Σ reactants. Methane −890.3; reversed and doubled.
9. **Breaking bonds costs energy** (13) The H–H valley (436 kJ/mol). H₂ + Cl₂ → 2HCl: 679 in, 864 out, ≈ −185 kJ (an estimate; measured −184.6).
10. **The Born–Haber cycle for salt** (14) A 3D NaCl crystal flies apart and reassembles beside the ladder +108.4, +121, +496, −348.6. The lattice is inferred: −788 kJ. Mind the sign.
11. **Your turn, and what the map can't tell us** (15–16) The challenge: 2CO₂ → 2CO + O₂ = +566.0 kJ. Recap; melting ice and stable diamond show that ΔH alone can't give direction. Entropy and Gibbs energy are next.

Each idea runs *predict → watch → name*. There are eight countdown predictions:
- what will the piston do? (02)
- how much U did the system lose? (04)
- what energy did the calorimeter gain? (05)
- which needs more heat, the rigid box or the piston? (09)
- which trip changed your height more? (10)
- what is the missing step? (11)
- does pulling a bond apart release or cost energy? (13)
- how much does the lattice release? (14)

Scene 06 also asks "which warms more, water or iron?" and holds without a
countdown.

They are followed by a "pause and try it" challenge. The film never shows more
than three lines of algebra at once, and every formula arrives after its
picture.

| File | What it is |
|---|---|
| [concept_summary.md](concept_summary.md) | Teaching guide: the story students follow, presentation rules, checks, what was converted or cut |
| [animation_plan.md](animation_plan.md) | Scene-by-scene visual plan with film timestamps (generated from the scene docstrings) |
| [narration_script.md](narration_script.md) | Full timestamped narration, clean prose (generated) |
| [narration_script_tagged.md](narration_script_tagged.md) | The same narration with sparse ElevenLabs delivery tags (generated) |
| [narration_cues.md](narration_cues.md) | Per-scene timing plan: words, estimated speech and visual pause per beat (generated) |
| [youtube_package.md](youtube_package.md) | Titles, description with chapters, tags, thumbnail, pinned comment |
| [assets/references/scene_review.md](assets/references/scene_review.md) | Dated review of all 16 scenes |
| [assets/references/](assets/references/) | The brief, *The Hidden Energy Map of Chemical Reactions* (narration script, 11 scenes) |

## What the brief asked for, and what became of it

The brief is an 11-scene narration script. It became 16 scenes, because
several ideas each got their own picture:
- the room a reaction needs;
- the ΔH/ΔU worked example;
- q = mcΔT;
- the heating curve;
- the puzzle solved on its own screen;
- the challenge.

Every formula, derivation and example was triaged:

| Brief item | Kept / converted / cut | In the film |
|---|---|---|
| Carbon → CO puzzle | **kept, in 3D** | Scene 01: a live flame where CO and CO₂ molecules rise together (an illustrative 7 : 4 mix, labelled) |
| A reaction needs room; H = U + pV | **kept, as an action** | Scene 02: the drawn molecules go 30 → 60 and the piston follows (V ∝ n, 1 → 2 L). Scene 03: H as a U bar plus a pV block |
| q_p = ΔH and its conditions | **kept** | Scene 03: three condition chips (starts and ends at p_ext; only pV work) |
| ΔH vs ΔU: −100, −5 → −105 | **kept** | Scene 04, with two bars to scale and a countdown |
| ΔH = ΔU + Δn_g RT | **converted** | The general derivation (pV = nRT at constant T) became one example: Δn_g = 2 at 298 K → 2RT ≈ 5 kJ, then the boxed law |
| Calorimetry: C = 8 kJ/K, ΔT = 1.5 K → 12 kJ | **kept, in 3D** | Scene 05: a projected coffee-cup calorimeter with a live °C thermometer |
| q = mcΔT | **kept, with a real example** | Scene 06: 4.18 kJ into 1 kg water (+1.0 K) and 1 kg iron (+9.3 K); bars of c ∝ J g⁻¹ K⁻¹ |
| Bomb vs coffee cup | **kept, in 3D** | Scene 07: both calorimeters; CO burning gives −281.8 vs −283.0 kJ, and a shrinking gas pushed in by the air |
| Phase changes; states matter | **kept, computed** | Scene 08: the heating curve of 1 mol water from its heat capacities and the NCERT fusion/vaporisation values. Scene 09: H₂O(l)/(g) 44 kJ apart |
| C_p − C_v = R | **converted** | No derivation. 1 mol argon warmed 1 K in a locked box (12.5 J) and under a free piston (20.8 J): bars show the extra R = 8.3 J |
| Hess's law: floors analogy | **kept, in 3D** | Scene 10: a turning building, the lift and the detour |
| −393.5 − (−283.0) = −110.5 | **kept** | Scene 11: the carbon map with values, then the subtraction on its own screen |
| Standard formation enthalpy, 298.15 K, graphite 0, diamond differs | **kept** | Scene 12: mountains → sea level; elements at zero; diamond +1.9 (gap enlarged, labelled) |
| ΔH° = Σ products − Σ reactants; reverse and double | **kept, as arrows** | Scene 12: the methane stove (−890.3), then three arrows to scale (−890.3, +890.3, −1780.6) |
| Bond enthalpies, estimate | **kept, as a picture** | Scene 13: a computed H–H energy valley (schematic Morse curve, 436 kJ/mol deep); H₂ + Cl₂ beads break and re-pair; bars 679 and 864 |
| Born–Haber for NaCl; lattice signs | **kept, in 3D** | Scene 14: a rock-salt crystal flies apart and reassembles beside the ladder; the lattice −788 is inferred; formation vs dissociation signs |
| Recap; exothermic ≠ spontaneous; entropy and Gibbs next | **kept** | Scene 16: ice melting (+6.01, happens), diamond → graphite (−1.9, never seen), S + H → G teaser |
| Kirchhoff's law (ΔH changes with T) | **cut** | Out of scope for the brief's level; one fixed temperature (298.15 K) is used throughout |
| Enthalpies of combustion, solution, hydration, atomisation as separate definitions | **reduced** | Named only where used (combustion of CO and methane; atomisation in the Born–Haber ladder) |
| Mean bond enthalpy tables beyond H–H, Cl–Cl, H–Cl | **cut** | One worked example is enough to show the method and its limits |

## Why Manim Community Edition, not ManimGL

ManimGL is installed in the `youtube` pyenv env. But the shared
`../../themes/oceanic_next.py`, which gives every video on the channel its look,
is written against Manim CE (`manim_themes`), and one `FullVideo` render cannot
mix engines. So the lesson is built on **Manim CE 0.22**.

The projected engine in `manim_scenes/stage3d.py` (no `ThreeDScene`) draws the
3D views:
- the graphite flame and its molecules;
- the cylinder with its gas;
- the coffee-cup and bomb calorimeters;
- the energy maps (carbon floors and the building);
- the argon cylinders;
- the rock-salt crystal.

Graphs, level diagrams, equations and captions stay in screen space for
legibility.

No Manim plugin is used. The recurring props live in
`manim_scenes/enthalpy_props.py`:
- `Cylinder` + `GasCloud`. `follow_count` lets the number of drawn molecules
  set the piston (V ∝ n).
- `Calorimeter` (`cup` or `bomb`), with temperature, stirrer and flash knobs,
  and heat arrows.
- `Thermometer`, which reads any knob in K or °C.
- `EnergyMap`: floors at base + value × scale, with `route` and `drop`.
  `Route` is a path drawn by a progress knob with a travelling ball.
- `HeatingPlot` and `PhaseBox`, both driven by the same heat knob through
  `pm.HEATING`.
- `MorsePlot`: the bond valley, with atoms drawn r apart.
- `Levels`: 2D ladders, with arrows from floor to floor.
- `SaltCrystal`: ions that assemble from a seeded gas cloud.
- `Molecule` and `flame_stage`.

## Setup

```bash
# from the repository root (one level up)
pyenv activate youtube            # or any Python 3.10+ env with Manim CE 0.19–0.22
pip install -r thermodynamics-2/requirements.txt
cd 2026/thermodynamics-2
```

System requirements are listed at the top of
[requirements.txt](requirements.txt): ffmpeg, LaTeX with dvisvgm, cairo/pango
and the Lato font. `config.py` adds the repository root to `sys.path`, so
`themes/` imports work from this sub-folder.

## Commands

```bash
python main.py list                 # all 16 scenes with film timestamps and lengths
python main.py chapters             # the 11 YouTube chapter markers
python main.py preview 11           # fast 480p15 preview of one scene
python main.py scene 11             # one scene at 1080p30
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
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_01_puzzle.py Scene01Puzzle
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_02_room.py Scene02Room
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_03_enthalpy.py Scene03Enthalpy
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_04_dh_du.py Scene04DhDu
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_05_calorimetry.py Scene05Calorimetry
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_06_mc_dt.py Scene06McDt
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_07_bomb_cup.py Scene07BombCup
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_08_ice.py Scene08Ice
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_09_states.py Scene09States
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_10_staircase.py Scene10Staircase
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_11_solved.py Scene11Solved
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_12_formation.py Scene12Formation
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_13_bonds.py Scene13Bonds
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_14_born_haber.py Scene14BornHaber
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_15_your_turn.py Scene15YourTurn
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_16_synthesis.py Scene16Synthesis
```

### Individual scenes — 1080p (1920 × 1080, 30 fps)

```bash
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_01_puzzle.py Scene01Puzzle
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_02_room.py Scene02Room
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_03_enthalpy.py Scene03Enthalpy
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_04_dh_du.py Scene04DhDu
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_05_calorimetry.py Scene05Calorimetry
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_06_mc_dt.py Scene06McDt
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_07_bomb_cup.py Scene07BombCup
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_08_ice.py Scene08Ice
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_09_states.py Scene09States
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_10_staircase.py Scene10Staircase
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_11_solved.py Scene11Solved
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_12_formation.py Scene12Formation
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_13_bonds.py Scene13Bonds
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_14_born_haber.py Scene14BornHaber
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_15_your_turn.py Scene15YourTurn
python -m manim --disable_caching -qh --fps 30 -r 1920,1080 manim_scenes/scene_16_synthesis.py Scene16Synthesis
```

### Individual scenes — 2K / 1440p (2560 × 1440, 30 fps)

```bash
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_01_puzzle.py Scene01Puzzle
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_02_room.py Scene02Room
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_03_enthalpy.py Scene03Enthalpy
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_04_dh_du.py Scene04DhDu
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_05_calorimetry.py Scene05Calorimetry
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_06_mc_dt.py Scene06McDt
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_07_bomb_cup.py Scene07BombCup
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_08_ice.py Scene08Ice
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_09_states.py Scene09States
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_10_staircase.py Scene10Staircase
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_11_solved.py Scene11Solved
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_12_formation.py Scene12Formation
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_13_bonds.py Scene13Bonds
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_14_born_haber.py Scene14BornHaber
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_15_your_turn.py Scene15YourTurn
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_16_synthesis.py Scene16Synthesis
```

## How the project is organised

```
thermodynamics-2/
├── main.py                # CLI: list, chapters, preview, scene, render, check, export, audio-check
├── config.py              # palette (colour = quantity), temp_color, fonts, chapters; durations come from narration.py
├── narration.py           # the script: (spoken text, visual hold) beats → beat times and scene lengths
├── narration_delivery.py  # sparse ElevenLabs delivery tags (each anchor must occur once in its scene)
├── manim_scenes/
│   ├── common.py          # the visual grammar: lifecycle, beats, type, arrows, chips, boxes, closing card
│   ├── lesson_flow.py     # one-panel-at-a-time helpers
│   ├── enthalpy_props.py  # Cylinder, Calorimeter, Thermometer, EnergyMap, HeatingPlot, PhaseBox, MorsePlot, Levels, SaltCrystal
│   ├── stage3d.py         # projected 3D engine for geometry, perspective and lighting
│   ├── scene_01_puzzle.py … scene_16_synthesis.py
│   └── full_video.py      # FullVideo: all 16 scenes in order, one deterministic render
├── utils/
│   ├── enthalpy_models.py # every worked example and moving picture as a small dataclass; verify() checks them
│   ├── enthalpy_data.py   # every spoken number recomputed, turned into words, found in the script
│   ├── visual_contract_audit.py  # drawn props obey the chemistry (floors ∝ kJ, routes, plateaus, ladder, lattice, …)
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
| orange | `#FF9F43` | heat q, and a **downhill** step (energy released) |
| purple | `#B79AFF` | an **uphill** step (energy supplied) |
| rose | `#F78FB3` | enthalpy H and ΔH |
| gold | `#F8CE59` | internal energy U and ΔU |
| blue | `#42C6FF` | work w |
| periwinkle | `#8FA8FF` | external pressure p_ext (the air) |
| cyan | `#42D9EB` | volume V |
| ice → warm → hot | `#7FD4FF` `#FFD08A` `#FF5A3C` | molecules, water and thermometers by temperature (`cfg.temp_color`) |
| grey / coral / white / green | `#9AA7B3` `#FF7A59` `#EEF4F8` `#7BE495` | atoms C, O, H, Cl |
| gold / green | `#F8CE59` `#7BE495` | ions Na⁺, Cl⁻ |
| green | `#78D98B` | a result, a check |
| red | `#FF6B6B` | a trap, something wrong |

Gold means U only in the energy accounts. The same gold on a Na⁺ ion means
sodium, so the two never appear on the same screen.

### Rules that keep picture, voice and model in agreement

1. **Worked values come from the model.** `utils/enthalpy_models.py` holds
   every example used by the visuals and the narration:
   - Carbon (NCERT): C → CO₂ −393.5, CO → CO₂ −283.0, so C → CO −110.5 kJ/mol.
   - Room (illustrative): 1 → 2 L at 1 bar as the gas doubles; w = −100 J.
   - ΔH vs ΔU: q_p −100, w −5 → ΔU −105 kJ; Δn_g = 2 at 298.15 K gives
     2RT = 4.96 ≈ 5 kJ.
   - Calorimeter: C = 8 kJ/K, 25.0 → 26.5 °C → q_cal 12 kJ, q_rxn −12 kJ.
   - Water and iron: 4.18 kJ into 1 kg each; c = 4.18 and 0.449 J g⁻¹ K⁻¹;
     +1.0 K and +9.31 K (ratio 9.31).
   - Bomb vs cup, CO: ΔH −283.0, Δn_g −½ → ΔU −281.76; gap 1.24 kJ;
     1½ → 1 mol gas (volume × ⅔).
   - Heating 1 mol water at 1 atm, −20 → 120 °C:
     - molar heat capacities 37.8 (ice), 75.3 (liquid) and 34.4 (steam);
     - Δ_fus H 6.01, Δ_vap H 40.79 kJ/mol (ratio 6.79).
   - Water states: Δ_f H° −285.8 (l), −241.8 (g), 44.0 apart.
   - Argon, 1 mol warmed by 1 K: C_v = 3R/2 = 12.47 J, C_p = 5R/2 = 20.79 J,
     extra R = 8.31 J.
   - Building: ground → third by lift, or via the fifth (walked 3 vs 7).
   - Formation table at 298.15 K: graphite 0, diamond +1.895, CH₄ −74.8,
     CO₂ −393.5, H₂O(l) −285.8, CO −110.5.
     - Methane combustion −890.3: reversed +890.3, doubled −1780.6.
   - Bonds: H–H 436, Cl–Cl 243, H–Cl 432 kJ/mol. HCl: cost 679, release 864,
     ≈ −185 (measured −184.6).
   - Born–Haber, NaCl:
     - steps +108.4, +121, +496, −348.6;
     - Δ_f H −411.2, so the lattice is −788.0 (dissociation +788).
   - Challenge: 2CO₂ → 2CO + O₂ = +566.0 kJ.

   `python -m utils.enthalpy_models` runs 41 model checks.
   `python -m utils.enthalpy_data` finds all 59 spoken values (in words), plus
   23 claims, in the script. It also fails on any digit in the narration.
2. **The drawing obeys the chemistry.** `python -m utils.visual_contract_audit`
   builds the props and checks 81 contracts without rendering. It checks
   that:
   - the piston follows the gas (V ∝ n) and the gas stays in the glass;
   - every floor sits at value × scale;
   - both carbon routes run from C + O₂ to CO₂, and the two drops add up to the
     long one;
   - both building routes end three floors up;
   - the thermometer rises with its reading;
   - heat arrows leave or enter the reaction;
   - the heating curve never falls and is flat at exactly 0 °C and 100 °C;
   - the molecule box is all solid, all liquid and all gas at the right heats;
   - the bond valley bottoms out at r_e with depth 436;
   - every ladder arrow runs floor to floor in its sign's colour, and the
     Born–Haber ladder closes on −411.2;
   - every ion's nearest neighbours are oppositely charged.

   `--negative` deliberately breaks five props: a piston that ignores the gas,
   a route that stops on the wrong floor, a heating curve that climbs while
   melting, a step arrow drawn the wrong way, and a salt crystal with
   like-charged neighbours. The audit catches all five.
3. **Narration drives timing.**
   - Each beat's window is its words at 2.65 words/s plus a scaled visual hold
     (`HOLD_SCALE = 0.64`).
   - Scenes wait on `beat(scene, t, i)` and end with `finish()`, which keeps
     something moving to the last frame.
4. **Live objects are never `.animate`d.** These props change only through
   `Knob`/`Param` tweens and stage updaters:
   - the cylinder, calorimeters and energy maps;
   - the heating plot, molecule box and bond valley;
   - the salt crystal.

   Examples are `progress.to`, `to_temp`, `plot.q.to`, `assemble.to`,
   `stage.turn` and `stage.fade`. The piston is *driven* by the molecule count
   (`Cylinder.follow_count`), and the molecule box and the heating curve read
   the same heat knob.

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

**Pacing:** 2,353 words over 18:32, about 127 words per finished minute.

- The voice runs at 2.65 words/s (159 wpm while speaking), and the rest of the
  time is visual holds.
- The figure sits just under the channel's 130–140 wpm. The predictions, the
  3D calorimeters, the heating curve and the crystal need time to watch.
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
python -m utils.storyboard 11 --every 3 && python -m utils.contact_sheet scene_11
```

## Science notes

* **Sign convention.** Chemistry (IUPAC/NCERT): ΔU = q + w, where w is the
  work done *on* the system. A negative ΔH means energy is released
  (exothermic).
* **q_p = ΔH** holds when the reaction starts and ends at the external
  pressure and the only work is pV work. The film says so on screen (scene 03)
  before using it.
* **ΔH = ΔU + Δn_g RT** assumes ideal gases at constant temperature. Solids
  and liquids are ignored because their volume change is tiny (scene 04 says
  so).
* **Illustrative values are labelled on screen or in the narration:**
  - the flame's CO : CO₂ mix;
  - the drawn molecule counts (each stands for many);
  - the calorimeter constant (8 kJ/K);
  - the warming and piston rise of the argon cylinders ("exaggerated");
  - the diamond gap ("gap enlarged");
  - the bond valley (a schematic Morse curve; zero-point energy and the
    enthalpy/energy distinction are ignored in the picture).
* **Bond enthalpies are averages**, so the HCl result (−185) is an estimate.
  The measured value (−184.6) is shown beside it.
* **The Born–Haber cycle** is a route chosen because each step can be
  measured. Salt does not form this way. Lattice *formation* (ions → crystal)
  is −788; lattice *dissociation* (crystal → ions) is +788. Many textbooks,
  NCERT among them, quote the dissociation value as "lattice enthalpy".
* **Omitted on purpose:**
  - Kirchhoff's law (temperature dependence of ΔH);
  - separate definitions of every named enthalpy (solution, hydration,
    neutralisation, …);
  - mean bond-enthalpy tables;
  - the derivation of C_p − C_v = R (shown as a bar experiment instead);
  - entropy and Gibbs energy (next episode).
* **Sources:**
  - NCERT Chemistry Part I, Class 11, Unit 5 *Thermodynamics*, for the
    combustion, formation, phase-change, bond and Born–Haber values;
  - NIST Chemistry WebBook, for the diamond formation enthalpy and the molar
    heat capacities of water;
  - P. Atkins & J. de Paula, *Physical Chemistry*, ch. 2;
  - OpenStax *Chemistry 2e*, ch. 5 and 9;
  - the brief in [assets/references/](assets/references/).
