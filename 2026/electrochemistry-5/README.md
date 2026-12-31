# Electrochemistry, Part 5 — From Batteries to Rust

*Visual Chemistry* · Electrochemistry · Part 5 (the series finale) · Data Alchemist.
This is a visual lesson on **batteries, fuel cells and corrosion**. It is for
Class 12 students (NCERT Chemistry Part I, Unit 2 *Electrochemistry*, §2.8
*Batteries*, §2.9 *Fuel cells*, §2.10 *Corrosion*), first-year college students
and their teachers. It runs **19:43** in 16 scenes and was built from the
14-scene brief
[Electrochemistry_Part_5_Detailed_Script.pdf](assets/references/Electrochemistry_Part_5_Detailed_Script.pdf).
Part 4 (*How Electricity Transforms Matter*) covered electrolysis and Faraday's
laws. This part closes the series, so it ends on a subscribe card and does not
tease another episode.

**Central question:** *how can the very same electron transfer power our
phones, store energy, and quietly eat away our steel?* A phone charges while
lithium ions slide into graphite. A steel bridge rusts while iron atoms leave
its surface. In both, something gives up electrons and something else takes
them. The answer comes in this order:

- **01:04–07:38 (scenes 02–06).** A battery stores chemical energy: two
  materials that want to swap electrons, kept apart.
  - A water tower shows the difference between voltage (the drop) and capacity
    (the water); ΔG = −nFE names it.
  - The zinc–carbon cell turns inside out into the alkaline cell (1.5 V; a
    D cell holds about 6× the charge of an AA).
  - In a lead–acid cell both plates become PbSO₄ (6 × 2 V = 12 V).
  - The lithium-ion shuttle (intercalation, then charging in reverse).
  - Graphite's 372 mAh/g follows from one Li per six C.
- **07:38–12:15 (scenes 07–10).**
  - Ageing: the SEI and trapped lithium, with 80 % left after 1000 cycles on a
    conceptual curve.
  - The label: 3.7 V × 3 Ah = 11.1 Wh ≈ 40 kJ.
  - Power: P = VI and V = E − Ir, so 3× the current makes 9× the heat.
  - The PEM fuel cell: 2H₂ + O₂ → 2H₂O, Part 4's electrolysis run in reverse.
- **12:15–14:19 (scenes 11–12).** Hydrogen round trip: 0.70 / 1.83, so only
  about 38 % comes back (illustrative); hydrogen is a carrier, not a source.
  Rust: Fe → Fe²⁺ + 2e⁻, the electrons run *through the metal*,
  O₂ + 2H₂O + 4e⁻ → 4OH⁻, and the product becomes porous rust.
- **The answer (scene 13, 14:19–15:53, about 73–80 % of the way in).** One drop of
  salt water on iron is a complete galvanic cell:
  - the O₂-poor centre is the anode and the O₂-rich rim the cathode;
  - the Evans indicators show it: blue centre, rust ring, pink rim.

  Side by side with the lithium-ion cell: *a battery keeps the halves apart
  and sends the electrons through a wire to do work; corrosion lets them happen
  side by side on one metal, so the energy becomes heat.* Salt makes it worse.
- **15:53–19:43 (scenes 14–16).**
  - The corrosion rate is Part 4's counting rule in reverse:
    1 µA/cm² × 1 year → 31.5 C → 9.13 mg → **11.6 µm per year**, then
    dh/dt = iM/(zFρ). A salty coast runs about 116 µm per year.
  - Protection: paint, a zinc coat (Zn −0.76 V below Fe −0.44 V), sacrificial
    hull anodes (10.7 kg of Zn per ampere-year), impressed current, and
    passivation (≥ 10.5 % Cr).
  - The final insight across all five parts.

The 16 scenes are grouped into the brief's 14 YouTube chapters:

1. **The power and destruction of matter** (01): a phone charging 20 → 100 % beside a 3D lithium-ion cell; a rusting bridge and the zoom into its iron; a split screen of work against loss; the question; the title.
2. **What does a battery actually store?** (02): electrons outside, ions inside. A tank analogy: predict what raising the tank does. Voltage is energy per charge, capacity is the amount of charge; ΔG = −nFE.
3. **Inside an ordinary battery** (03): a 3D AA cell and a TV remote. The radial zinc–carbon section and Zn → Zn²⁺ + 2e⁻ through the remote. Predict what alkaline changed: it is turned inside out. The two halves, then the boxed overall reaction. AA against D: 1.5 V each, ×6 the charge.
4. **How rechargeable batteries reverse chemistry** (04): a 3D car battery explodes into six cells. In one compartment, predict what both plates turn into: PbSO₄. Acid 12 → 4 tokens and water appears (the hydrometer). The charger runs it back. 6 × 2 V = 12 V; the anode/cathode trap and fixed +/− labels.
5. **The lithium-ion revolution** (05): grams per mole of electrons (Li ≪ Zn < Pb); the 3D graphite, separator and host; predict the direction: 12 Li⁺ cross while 12 e⁻ go round the wire; charging reverses it; LiC₆ → C₆ + Li⁺ + e⁻; "not a block of lithium metal".
6. **How much charge can a material store?** (06): the LiC₆ honeycomb and the chain 96 485 C ÷ 72.06 g ÷ 3.6 → 372 mAh/g; your turn: LiFePO₄ gives 170 mAh/g; lithium metal holds ×10 but grows dendrites; the five criteria.
7. **Why batteries grow old** (07): phone battery health; the SEI forms and protects (Li⁺ through, e⁻ blocked); 1000 cycles with 4 of 20 lithium trapped; a cracking particle; a conceptual retention curve with 80 % at 1000; shelf ageing.
8. **Voltage, capacity, energy and power** (08–09):
   - the pouch label; a clock and a coulomb counter give 3 Ah → 10 800 C → ÷F → 0.112 mol e⁻;
   - predict the energy: the area 3.7 V × 3 Ah = 11.1 Wh ≈ 40 kJ;
   - P = VI: 3.7 W for 3 h; your turn: 3 A → 11.1 W for 1 h;
   - V = E − Ir with an illustrative 0.10 Ω gives 3.6 / 3.4 V and ×9 the heat;
   - discharge curves to the 3.0 V cut-off: the heavy load gives less energy (10.7 against 9.7 Wh).
9. **A battery that continuously eats fuel** (10): a 3D PEM stack and a cutaway. H₂ → 2H⁺ + 2e⁻. Predict where the electrons go: round the motor, while H⁺ cross the membrane. O₂ + 4H⁺ + 4e⁻ → 2H₂O. Overall 2H₂ + O₂ → 2H₂O, Part 4 reversed; a bus.
10. **The hydrogen energy cycle** (11): a loop (sun → electrolyser → tank → fuel cell). Predict whether it all comes back. A voltage ladder 0.70 / 1.23 / 1.83 V; energy blocks with the same charge give ≈ 38 % back; a carrier, not a source.
11. **Why does iron rust?** (12): iron atoms under a water film. Anode Fe → Fe²⁺ + 2e⁻. Predict where the electrons go: through the metal. Cathode O₂ + 2H₂O + 4e⁻ → 4OH⁻; Fe(OH)₂ → rust; the reaction in acidic conditions as a note; a rusty nail.
12. **The invisible cell beneath a water droplet** (13–14):
    - the drop, with O₂ denser at the rim; predict where iron dissolves: the centre;
    - the 3D Evans plate;
    - a four-row checklist against a battery, then **the answer** split screen; salt and Cl⁻;
    - then the rate chain to 11.6 µm per year, dh/dt = iM/(zFρ), the coastal challenge (≈ 116 µm per year, 1 mm in under 9 years) and a pit.
13. **How chemistry protects metals** (15): paint; a scratched zinc coat on the ladder Zn −0.76 / Fe −0.44 V; zinc is eaten instead; hull anodes, 10.7 kg; impressed current; passivation (≥ 10.5 % Cr, a compact film against porous rust, a Cl⁻ nick); five strategy chips.
14. **The final scientific insight** (16): charge · energy · matter; a five-part timeline; the rule as motion (halves apart + a wire = a battery with a lit bulb; slid together on one bar = corrosion and heat); one electron → an electric car → a steel bridge; the closing line; the subscribe card.

Each idea runs *predict → watch → name*. There are thirteen countdown predictions:

| Scene | Prediction |
|---|---|
| 02 | "raise the tank, same water: what changes?" |
| 03 | "alkaline: same zinc and MnO₂ — what changed?" |
| 04 | "discharging: what do the two plates turn into?" |
| 05 | "phone running: which way do ions and electrons go?" |
| 06 | "LiFePO₄: higher or lower capacity?" (your turn) |
| 08 | "how much energy?" |
| 09 | "3 A: what power, how long?" (your turn) |
| 10 | "protons pass the membrane: what about electrons?" |
| 11 | "do we get all the energy back?" |
| 12 | "where do the electrons go?" |
| 13 | "where does the iron dissolve: rim or centre?" |
| 14 | "salty coast, 10× the current: how fast?" (your turn) |
| 15 | "zinc coat scratched: which metal corrodes?" |

| File | What it is |
|---|---|
| [concept_summary.md](concept_summary.md) | Teaching guide: the story students follow, presentation rules, checks, what was converted or cut |
| [animation_plan.md](animation_plan.md) | Scene-by-scene visual plan with film timestamps (generated from the scene docstrings) |
| [narration_script.md](narration_script.md) | Full timestamped narration, clean prose (generated) |
| [narration_script_tagged.md](narration_script_tagged.md) | The same narration with sparse ElevenLabs delivery tags (generated) |
| [narration_cues.md](narration_cues.md) | Per-scene timing plan: words, estimated speech and visual pause per beat (generated) |
| [youtube_package.md](youtube_package.md) | Titles, description with chapters, tags, thumbnail, pinned comment |
| [assets/references/scene_review.md](assets/references/scene_review.md) | Dated review of all 16 scenes |
| [assets/references/Electrochemistry_Part_5_Detailed_Script.pdf](assets/references/Electrochemistry_Part_5_Detailed_Script.pdf) | The brief (14 scenes, 19:40) |

## What the brief asked for, and what became of it

| Brief item | In the film |
|---|---|
| Opening: battery and rust, controlled work against spontaneous dissolution | **Kept** (01) as a live phone/cell pair and a live corrosion zoom, then a split screen with "gives up e⁻ / takes e⁻" chips on both |
| Chemical free energy; voltage against capacity; ΔG = −nFE | **Kept** (02) as a water-tower analogy with separate "per litre" and "total" bars (labelled "illustrative units"), named by ΔG = −nFE afterwards. The brief's Nernst aside ("voltage changes with state of charge") is left to Part 2 |
| Zinc–carbon and alkaline cells; Zn → Zn²⁺ + 2e⁻; the alkaline halves and overall | **Kept** (03). The inside-out change is a morph of the radial section, and the overall reaction is built by adding the halves, with the cancelled terms struck out |
| Lead–acid halves, overall, charge/discharge, 6 × 2 V | **Kept** (04) with a live compartment: tokens, a hydrometer bar, and electrons reversing on charge. The anode/cathode naming trap is a table from Part 4's polarity rules |
| Lithium-ion intercalation, two coupled paths, LiC₆ → C₆ + Li⁺ + e⁻ | **Kept** (05) in 3D: an edge-on view so the sheets read clearly, plus flow arrows. "Not a block of lithium metal" is struck out |
| C_specific = zF/(3.6M); graphite 372 mAh/g | **Converted** (06) into a chain (96 485 C → ÷ 72.06 g → ÷ 3.6 → 372 mAh/g boxed); the general formula is not shown. The LiFePO₄ challenge (170 mAh/g) and lithium metal (×10) use the same chain |
| SEI, loss of lithium, cracking; conceptual fade | **Kept** (07): the SEI ∝ √N and trapped-token counts come from a model tuned to 80 % at 1000 cycles, labelled "conceptual curve, not measured data" |
| Q = 3 × 3600 = 10 800 C; n = Q/F = 0.112 mol; 11.1 Wh ≈ 39.96 kJ; P = VI | **Kept** (08–09). Energy is the area V × Q. The 39.96 kJ is said as "about forty" |
| V_terminal ≈ E_OCV − IR; heavy loads | **Kept** (09) as V = E − Ir, with the drop drawn, an illustrative 0.10 Ω, ×9 heat, and two discharge curves to the cut-off (no shaded "energy" under truncated axes) |
| PEM fuel cell: anode, cathode, overall; separate proton and electron paths | **Kept** (10) pair by pair (2 H₂ / 4 H⁺ / 4 e⁻ / 1 O₂ / 2 H₂O), with the per-molecule anode form first. NCERT's alkaline (KOH) fuel cell is **cut**; the film uses PEM, as the brief does |
| Hydrogen cycle: 1.23 V reversible, operating voltages, conversion losses | **Converted** (11) into a voltage ladder and two same-charge energy blocks: 0.70 / 1.83 ≈ 38 %, said "before storage and compression" and labelled illustrative |
| Rust: Fe → Fe²⁺ + 2e⁻; O₂ + 2H₂O + 4e⁻ → 4OH⁻; Fe(OH)₂; rust as a mixture | **Kept** (12). The reaction in acidic conditions (2Fe + O₂ + 4H⁺ → 2Fe²⁺ + 2H₂O) is a note |
| Droplet: differential aeration, centre anodic, edge cathodic | **Kept** (13) as a live cross-section plus a 3D Evans plate. The drop is mapped to a battery with a four-row checklist |
| dh/dt = i_corr M/(zFρ); 1 µA/cm² → ≈ 11.6 µm per year | **Kept** (14) as a chain, then the boxed line. The coastal 10× challenge and the pit caveat are added |
| Protection: paint, zinc, sacrificial anodes, impressed current, passive film | **Kept** (15), one at a time, with the potential ladder and a Faraday estimate for hull zinc (10.7 kg per A·yr) |
| Five-node recap; the final insight | **Kept** (16), with the battery/corrosion rule as one motion |
| Mercury cell, nickel–cadmium cell (NCERT §2.8) | **Cut**: both are obsolete or restricted; listed in concept_summary.md |

## Why Manim Community Edition, not ManimGL

ManimGL is installed in the `youtube` pyenv env, but the shared
`../../themes/oceanic_next.py` is written for Manim CE, and one `FullVideo` render
cannot mix engines. So the lesson runs on **Manim CE 0.22**.

The projected engine in `manim_scenes/stage3d.py` (no `ThreeDScene`) draws the
3D views:

- the lithium-ion cell: graphite sheets, separator, layered host, lithium and
  electrons (01, 02, 05, 13);
- the AA and D cells (03);
- the exploding car battery (04);
- the fuel-cell stack (10);
- the Evans indicator plate (13);
- the 1 cm² iron tile (14).

Cross-sections, plots, ladders, equations and captions stay in screen space,
where they read cleanly on a phone. No Manim plugin is used. The recurring
Part 5 props live in `manim_scenes/battery_props.py`, and every one of them is
driven by `utils/battery_models.py`:

- `liion_stage`, `cell_drums`, `car_battery`, `fuel_stack`, `evans_plate` (3D);
- `CorrosionView`, `DropletView`, `TankAnalogy`, `RadialCell`, `LeadCell`,
  `AgeingParticle`, `CrackParticle`, `FuelCellView`, `HullView`;
- `reaction()` draws each equation from the model's tuples; `text_readout`,
  `bead_train`, `energy_block`, `area_under`.

The device photos (phone, bulb, car, flashlight) are plates in
`assets/images/opening/`.

## Setup

```bash
# from the repository root (one level up)
pyenv activate youtube            # or any Python 3.10+ env with Manim CE 0.19–0.22
pip install -r electrochemistry-5/requirements.txt
cd 2026/electrochemistry-5
```

System requirements are listed at the top of
[requirements.txt](requirements.txt): ffmpeg, LaTeX with dvisvgm, cairo/pango
and the Lato font. `config.py` adds the repository root to `sys.path`, so
`themes/` imports work from this sub-folder.

## Commands

```bash
python main.py list                 # all 16 scenes with film timestamps and lengths
python main.py chapters             # the 14 YouTube chapter markers
python main.py preview 13           # fast 480p15 preview of one scene
python main.py scene 13             # one scene at 1080p30
python main.py preview all          # every scene as separate previews
python main.py preview full         # the whole film at preview quality
python main.py render               # the whole film at 1080p30 (FullVideo)
python main.py check                # every audit (see Validation)
python main.py export --beats       # regenerate scripts, ElevenLabs text, cue sheets, animation plan
python main.py audio-check          # recorded narration vs scene lengths
```

### Individual scenes — 480p previews (854 × 480, 15 fps)

```bash
python -m manim --disable_caching -ql manim_scenes/scene_01_hook.py Scene01Hook
python -m manim --disable_caching -ql manim_scenes/scene_02_store.py Scene02Store
python -m manim --disable_caching -ql manim_scenes/scene_03_dry_cell.py Scene03DryCell
python -m manim --disable_caching -ql manim_scenes/scene_04_lead_acid.py Scene04LeadAcid
python -m manim --disable_caching -ql manim_scenes/scene_05_lithium.py Scene05Lithium
python -m manim --disable_caching -ql manim_scenes/scene_06_capacity.py Scene06Capacity
python -m manim --disable_caching -ql manim_scenes/scene_07_ageing.py Scene07Ageing
python -m manim --disable_caching -ql manim_scenes/scene_08_label.py Scene08Label
python -m manim --disable_caching -ql manim_scenes/scene_09_power.py Scene09Power
python -m manim --disable_caching -ql manim_scenes/scene_10_fuel_cell.py Scene10FuelCell
python -m manim --disable_caching -ql manim_scenes/scene_11_hydrogen.py Scene11Hydrogen
python -m manim --disable_caching -ql manim_scenes/scene_12_rust.py Scene12Rust
python -m manim --disable_caching -ql manim_scenes/scene_13_droplet.py Scene13Droplet
python -m manim --disable_caching -ql manim_scenes/scene_14_rate.py Scene14Rate
python -m manim --disable_caching -ql manim_scenes/scene_15_protect.py Scene15Protect
python -m manim --disable_caching -ql manim_scenes/scene_16_insight.py Scene16Insight
```

### 2K renders by scene (2560 × 1440 at 30 fps)

Run these commands from the `electrochemistry-5` directory. Each command produces a separate MP4.

```bash
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_01_hook.py Scene01Hook
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_02_store.py Scene02Store
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_03_dry_cell.py Scene03DryCell
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_04_lead_acid.py Scene04LeadAcid
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_05_lithium.py Scene05Lithium
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_06_capacity.py Scene06Capacity
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_07_ageing.py Scene07Ageing
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_08_label.py Scene08Label
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_09_power.py Scene09Power
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_10_fuel_cell.py Scene10FuelCell
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_11_hydrogen.py Scene11Hydrogen
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_12_rust.py Scene12Rust
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_13_droplet.py Scene13Droplet
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_14_rate.py Scene14Rate
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_15_protect.py Scene15Protect
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_16_insight.py Scene16Insight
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
electrochemistry-5/
├── main.py                # CLI: list, chapters, preview, scene, render, check, export, audio-check
├── config.py              # palette (colour = quantity), fonts, chapters; durations come from narration.py
├── narration.py           # the script: (spoken text, visual hold) beats → beat times and scene lengths
├── narration_delivery.py  # sparse ElevenLabs delivery tags (each anchor must occur once in its scene)
├── manim_scenes/
│   ├── common.py          # the visual grammar: lifecycle, beats, type, arrows, chips, boxes, closing card
│   ├── lesson_flow.py     # one-panel-at-a-time helpers (show/hide stages, countdown, notes)
│   ├── battery_props.py   # Part 5 props: Li-ion stage, dry/lead/fuel cells, corrosion, drop, Evans plate, hull
│   ├── electro_props.py   # Part 4 props (PolyPath, meters, shared pieces)
│   ├── conduct_props.py, echem_props.py  # Parts 1–3 props (beads, chips, bar meters, set_alpha)
│   ├── opening_devices.py # device plates (phone, bulb, car, flashlight)
│   ├── stage3d.py         # projected 3D engine for geometry, perspective and lighting
│   ├── scene_01_hook.py … scene_16_insight.py
│   └── full_video.py      # FullVideo: all 16 scenes in order, one deterministic render
├── utils/
│   ├── battery_models.py  # every worked example and moving picture as a small dataclass; verify() checks them
│   ├── battery_data.py    # every spoken number recomputed, turned into words, found in the script
│   ├── visual_contract_audit.py  # drawn props obey the chemistry they illustrate (+ --negative)
│   ├── echem_models.py, conduct_models.py, electrolysis_models.py  # Parts 2–4 models the shared props import
│   ├── timing_audit.py, layout_audit.py, narration_audit.py, transform_cleanup_audit.py
│   └── narration_export.py, voiceover.py, storyboard.py, contact_sheet.py, math_utils.py, render_helpers.py
└── assets/ (audio, images, narration, references, sounds, textures), media/, output/
```

### Colour = quantity

The colours follow the brief's palette and match Parts 1–4.

| Colour | Hex | Always means |
|---|---|---|
| gold | `#FACC15` | electrons (in wires and metals); charge |
| green | `#22C55E` | lithium ions, protons (H⁺) |
| purple | `#A78BFA` | anions: OH⁻, SO₄²⁻ / acid tokens, Cl⁻ |
| coral / cyan | `#FF7A59` `#42D9EB` | anodic (oxidation) / cathodic (reduction) |
| slate | `#7D899A` | graphite layers |
| copper-orange | `#C77D44` | the positive lithium host |
| blue | `#3498DB` | electrolyte, water films, sea water |
| rust | `#B45329` | corrosion products |
| amber | `#F2A65A` | Fe²⁺ ions |
| steel grey | `#9AA5B1` | iron and steel |
| zinc grey | `#94A3B8` | zinc |
| rose | `#F78FB3` | voltage |
| teal | `#4FE0C8` | energy (Wh) |
| purple | `#B79AFF` | power |
| tan | `#C8A165` | SEI |
| blue / pink | `#2F6BFF` `#FF6FB5` | Evans indicators (Fe²⁺ / OH⁻) |
| orange-red | `#FF5A3C` | heat |

### Rules that keep picture, voice and model in agreement

1. **Worked values come from the model.** `utils/battery_models.py` holds
   every example the visuals and the narration use:
   - F = 96 485 C/mol; 1 mAh = 3.6 C; a year = 31 536 000 s.
   - Grams per mole of electrons: Li 6.94, Zn 32.7, Pb 103.6.
   - The water tower: drop ×2 → work per litre ×2; water ×2 → total ×2.
   - Dry cells: the zinc–carbon and alkaline layer radii; Zn → Zn²⁺ + 2e⁻; the
     alkaline halves (2 e⁻ each) and their sum. AA against D: 1.5 V, ×6
     charge (illustrative capacities).
   - Lead–acid: the halves and overall balanced by atom and charge counts;
     12 acid tokens → 4 after 4 events; 6 × 2 V = 12 V.
   - The shuttle: 12 Li⁺, one electron per ion; LiC₆ → C₆ + Li⁺ + e⁻.
   - Capacity: 6 × 12.01 = 72.06 g; 96 485 ÷ 72.06 ÷ 3.6 ≈ 372 mAh/g;
     LiFePO₄ (157.76 g/mol) ≈ 170 mAh/g; lithium metal ≈ 3860 mAh/g (×10).
   - Ageing (conceptual): q(N) = 1 − a√N − bN with q(1000) = 0.80; SEI ∝ √N;
     4 of 20 tokens trapped at 1000 cycles.
   - The phone cell: 3.7 V, 3000 mAh → 3 Ah → 10 800 C → 0.112 mol e⁻ →
     11.1 Wh ≈ 40 kJ. 1 A → 3.7 W for 3 h; 3 A → 11.1 W for 1 h. Illustrative
     0.10 Ω gives 3.6 / 3.4 V and ×9 heat; cut-off 3.0 V gives 10.7 against
     9.7 Wh.
   - The PEM cell: 2H₂ → 4H⁺ + 4e⁻; O₂ + 4H⁺ + 4e⁻ → 2H₂O; overall is Part 4's
     water splitting reversed. The hydrogen loop: 1.23 V reversible, 1.83 V
     electrolyser (Part 4), 0.70 V fuel cell (illustrative) → ≈ 38 %.
   - Rust: Fe → Fe²⁺ + 2e⁻; O₂ + 2H₂O + 4e⁻ → 4OH⁻; Fe²⁺ + 2OH⁻ → Fe(OH)₂;
     2 Fe per O₂. The drop: anode r < 0.42 R, cathode r > 0.74 R, O₂ profile
     0.2 + 0.8 r⁴ (illustrative).
   - Corrosion rate: 1 µA/cm² for a year → 31.5 C → 9.13 mg Fe → 11.6 µm/yr;
     10 µA/cm² → 116 µm/yr, 1 mm in 8.6 years (uniform loss).
   - Protection: E° Zn −0.76, Fe −0.44 V; 1 A for a year eats 10.7 kg Zn;
     stainless ≥ 10.5 % Cr.

   `python -m utils.battery_models` runs 50 model checks. `python -m
   utils.battery_data` finds all 48 spoken values (in words) and 22 claims in
   the script, and fails on any digit in the narration.
2. **The drawing obeys the science.** `python -m utils.visual_contract_audit`
   builds the props, steps their updaters and checks 28 contracts without
   rendering:
   - the lithium-ion cell: every Li in graphite at full charge and in the host
     when empty; arrivals = `SHUTTLE.moved`; electrons on the wire, one per
     ion, graphite → host on discharge and back on charge;
   - corrosion: electrons inside the metal, heading for the cathode; Fe²⁺ and
     OH⁻ in the water; flakes = completed events; each pit = a departed atom;
   - the tank: work = drop × drained; the dry cell: zinc outside → zinc core,
     at the model's radii;
   - lead–acid: tokens = the model, sulfate ∝ events, electrons − → +; the car
     battery has six cells;
   - ageing: SEI = sei(N) × unit, trapped tokens in the shell; load curves: the
     heavy one is lower everywhere and stops sooner;
   - the PEM cell: per pair 2 / 4 / 4 / 1 / 2; H⁺ cross the membrane; e⁻ never
     do;
   - the drop: anode centre, cathode rim, O₂ denser at the rim; e⁻ outward in
     the iron, Fe²⁺ outward and OH⁻ inward in the water; the Evans plate radii;
   - the hull: blocks shrink, Zn²⁺ go into the sea, e⁻ stay in the blocks;
   - every `reaction()` term (15 reactions) equals the model's tuple.

   `--negative` breaks 16 props, and the audit catches all 16.
3. **Narration drives timing.** Each beat's window is its words at 2.65 words/s
   plus a scaled visual hold (`HOLD_SCALE = 0.56`). Scenes wait on
   `beat(scene, t, i)` and end with `finish()`, which keeps something moving to
   the last frame.
4. **Live objects are never `.animate`d.** Stages, cells, counters and
   cross-sections change only through `Knob`/`Param` tweens, trackers and
   updaters.

## Recording the narration (ElevenLabs v4, cloned voice)

1. `python main.py export --beats` writes the tagged scene files
   (`assets/narration/elevenlabs/scene_XX.txt`), the clean scene files, the
   per-beat files, `narration_cues.md` and `assets/narration/cue_sheet.json`.
2. Generate one clip per scene as `assets/audio/scene_XX.wav` (or `.mp3`), or
   record the beats separately (`assets/audio/scene_XX/beat_001.wav`, …).
3. `python main.py audio-check` compares each clip with its scene. A clip that
   is longer than its window is refused rather than stretched. To retime, edit
   the holds in `narration.py` (or `HOLD_SCALE`); the scene lengths and cue
   sheets follow.

**Pacing:** 2,519 words over 19:43, about 128 words per finished minute. The
voice runs at 2.65 words/s (159 wpm while speaking). The rest of the time is for
watching the predictions, the 3D cells, the moving electrons and the drop.
Measure the real audio and adjust the holds before the final render.

## Validation

See [the 24 December review](assets/references/scene_review.md) for the current
results.

```bash
python -m compileall -q .
python main.py check                # models, spoken numbers, visual contracts (+ --negative), transform cleanup,
                                    # narration pace, timing at 15 and 30 fps, FullVideo end to end, layout
python -m utils.storyboard 13 --every 3 && python -m utils.contact_sheet scene_13
```

## Science notes

* **Standard conditions and simplified reactions.** E° values are at 25 °C. The
  alkaline cell uses the brief's simplified ZnO/MnOOH reactions. LiC₆ is the
  idealised fully lithiated end member. Rust is "a mix of iron oxides and
  oxyhydroxides", not one formula.
* **Nominal numbers.** 1.5 V, 2 V and 3.7 V are nominal voltages. Energy =
  nominal voltage × capacity is "a nominal estimate"; scene 09's curves show
  why the real energy depends on the load.
* **Illustrative values, labelled on screen:**
  - AA/D capacities;
  - the retention curve ("conceptual curve, not measured data");
  - the 0.10 Ω, the open-circuit curve and the 3.0 V cut-off;
  - the 0.70 V fuel-cell voltage and the ≈ 38 % round trip (before storage and
    compression);
  - the corrosion currents (1 and 10 µA/cm²) and the drop's O₂ profile.
* **Schematic pictures:** the lithium-ion cell, the corrosion and drop
  cross-sections ("schematic · slowed down"); the 11.6 µm layer and the passive
  film are "drawn thicker".
* **Uniform loss.** The corrosion rate assumes even thinning; scene 14 shows
  that real pits dig far deeper.
* **Omitted on purpose:** see [concept_summary.md](concept_summary.md#omitted-on-purpose).
* **Sources:**
  - NCERT Chemistry Part I, Class 12, Unit 2 *Electrochemistry*: §2.8
    Batteries, §2.9 Fuel cells, §2.10 Corrosion;
  - OpenStax *Chemistry 2e*, §17.5 Batteries and Fuel Cells, §17.6 Corrosion;
  - U.S. Department of Energy: batteries; hydrogen and fuel cells;
  - CRC Handbook: standard electrode potentials, molar masses, iron density;
  - Evans, *The Corrosion and Oxidation of Metals* (the drop experiment);
  - the brief in [assets/references/](assets/references/).
