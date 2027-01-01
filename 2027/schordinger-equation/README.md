# The Schrödinger Equation: Why Size Makes Colour

*Visualized Physics* · Data Alchemist. A visual lesson for curious viewers,
Class 12 students, first-year college students (physics and chemistry) and their
teachers. It runs **19:35** in 19 scenes.

**Central question:** *five bottles hold the same material. Why do they glow in
five colours?* Only the size of the crystals inside is different. Scene 01 asks
the viewer to guess which bottle holds the smallest ones. To answer, the lesson
builds and reads the Schrödinger equation. **Scene 12**, at **11:01**, gives the
answer: a smaller room makes the wave bend more, more bending means more energy,
and more energy means bluer light.

## The scenes

- **00:00 Same material, different colour**
  - 01: Five bottles of the same material glow in different colours; a guess about size
  - 02: Quantum dots revealed: two cadmium selenide crystals, 6.2 nm and 2.1 nm, atom by atom; an electron is lifted and falls; small fall red, big fall blue
- **02:02 An electron is a wave**
  - 03: de Broglie; electrons draw rings behind a metal film; λ = h/p; the rows of atoms in a dot
- **03:02 Bending is energy**
  - 04: A long and a short wave; circles that fit the curve; the second derivative as a turning slope
- **04:03 Building the Schrödinger equation**
  - 05: A ball on a 3D landscape; motion + landscape = total becomes the Schrödinger equation
- **05:07 How to read it**
  - 06: One wave at a total energy of 4 eV while the right floor rises from 0 to 7 eV: longer, then fading
- **06:01 What is psi? The Born rule**
  - 07: 4,000 simulated detections build the |ψ|² probability density; Max Born
- **07:01 Particle in a box**
  - 08: Shooting: the equation followed from the left wall misses, overshoots and lands at 0.38, 1.50 and 3.38 eV
  - 09: Standing waves in 3D at heights 1 : 4 : 9; E = n²h²/8mL²
- **09:14 Your turn: a one-nanometre box**
  - 10: L = 1 nm: 0.38 eV, 1.50 eV, jump 1.13 eV (1,099 nm); half the box: 1.50 eV
- **10:03 Why a cricket ball doesn't do this**
  - 11: A 150 g ball at 30 m/s: λ ≈ 1.5 × 10⁻³⁴ m; a ladder that closes into a ramp
- **11:01 The answer: size makes colour**
  - 12: A 3D glass box squeezes as the dot shrinks from 6.2 to 2.1 nm; the growing gap gives a shorter wavelength
- **12:08 Real quantum dots**
  - 13: Bulk fall 1.74 eV plus squeezing; the absorption sizing fit against the simple box
  - 14: Crystals grow in a hot flask and the glow runs from blue to red; Nobel Prize 2023; a 3D QLED light path; a cell
- **14:35 Hydrogen and its orbitals**
  - 15: The proton's pit; computed 1s, 2p and 3d clouds; the ladder −13.6/n²
  - 16: Hydrogen 3 → 2: subtract −3.40 eV from −1.51 eV, then predict the colour; red hydrogen clouds
- **16:21 Why is there an i?**
  - 17: The wave turns like a skipping rope; i is a quarter turn; two mixed steps rock at ΔE/h
- **17:33 Quantum tunnelling**
  - 18: A solved wave packet at a thin wall, 15 % comes through; a scanning needle, ×9 per 0.1 nm
- **18:36 Read the whole line**
  - 19: The equation read aloud; box, squeeze, square; the five bottles with their waves; subscribe card

## Files to read first

| File | What it is |
|---|---|
| [concept_summary.md](concept_summary.md) | Teaching guide: the story, the traps, notes for class |
| [narration_script.md](narration_script.md) | Clean narration (generated) |
| [narration_script_tagged.md](narration_script_tagged.md) | The same with sparse ElevenLabs delivery tags (generated) |
| [narration_cues.md](narration_cues.md) | Timing per beat (generated) |
| [animation_plan.md](animation_plan.md) | What is on screen in each scene (generated from the scene docstrings) |
| [youtube_package.md](youtube_package.md) | Titles, description with chapters, tags, thumbnail, pinned comment |
| [assets/references/science_notes.md](assets/references/science_notes.md) | Every model, value and source |
| [assets/references/scene_review.md](assets/references/scene_review.md) | Review of all 19 scenes |

## Setup

```bash
# from the repository root
pyenv activate youtube            # or any Python 3.10+ env with Manim CE 0.19–0.22
pip install -r 2027/schordinger-equation/requirements.txt
cd 2027/schordinger-equation
```

System packages are listed at the top of [requirements.txt](requirements.txt).
The film uses **Manim Community Edition**, because the channel's shared theme in
[themes/oceanic_next.py](../../themes/oceanic_next.py) is written for it; ManimGL cannot use that theme. No
plugin is needed. The 3D scenes use the projected engine in
`manim_scenes/stage3d.py`, not `ThreeDScene`.

## Commands

```bash
python main.py list                 # all scenes with film times and lengths
python main.py chapters             # YouTube chapter markers
python main.py preview 12           # fast 480p15 preview of one scene
python main.py scene 12             # one scene at 1080p30
python main.py preview full         # the whole film at preview quality
python main.py render               # the whole film at 1080p30
python main.py check                # every audit, four jobs at a time
python main.py export --beats       # regenerate scripts, cue sheets and the animation plan
python main.py audio-check          # recorded narration against scene lengths
python -m utils.scene_check 12 13   # timing, layout and a contact sheet for some scenes
```

Whole film in one file:

```bash
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/full_video.py FullVideo
```

Each scene at 480p15:

```bash
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_01_bottles.py Scene01Bottles
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_02_inside.py Scene02Inside
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_03_wave.py Scene03ElectronWave
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_04_bending.py Scene04Bending
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_05_building.py Scene05Building
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_06_landscape.py Scene06Landscape
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_07_psi.py Scene07WhatIsPsi
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_08_trapped.py Scene08Trapped
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_09_ladder.py Scene09Ladder
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_10_tiny_box.py Scene10TinyBox
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_11_cricket.py Scene11CricketBall
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_12_squeeze.py Scene12Squeeze
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_13_real_dots.py Scene13RealDots
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_14_growing.py Scene14Growing
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_15_atom.py Scene15Atom
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_16_red_line.py Scene16RedLine
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_17_why_i.py Scene17WhyI
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_18_tunnel.py Scene18Tunnel
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_19_synthesis.py Scene19Synthesis
```

### 2K renders by scene (2560 × 1440 at 30 fps)

Run these from `schordinger-equation`. Each command makes a separate MP4.

```bash
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_01_bottles.py Scene01Bottles
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_02_inside.py Scene02Inside
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_03_wave.py Scene03ElectronWave
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_04_bending.py Scene04Bending
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_05_building.py Scene05Building
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_06_landscape.py Scene06Landscape
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_07_psi.py Scene07WhatIsPsi
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_08_trapped.py Scene08Trapped
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_09_ladder.py Scene09Ladder
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_10_tiny_box.py Scene10TinyBox
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_11_cricket.py Scene11CricketBall
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_12_squeeze.py Scene12Squeeze
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_13_real_dots.py Scene13RealDots
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_14_growing.py Scene14Growing
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_15_atom.py Scene15Atom
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_16_red_line.py Scene16RedLine
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_17_why_i.py Scene17WhyI
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_18_tunnel.py Scene18Tunnel
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_19_synthesis.py Scene19Synthesis
```

For 1080p30, use `-r 1920,1080` in the lines above.

## How the project is organised

```
schordinger-equation/
├── main.py, config.py            # commands; palette, fonts, chapters
├── narration.py                  # the script as (text, hold) beats; every duration comes from here
├── narration_delivery.py         # ElevenLabs delivery tags
├── manim_scenes/
│   ├── common.py                 # lifecycle, beats, type, boxes, closing card
│   ├── sch_props.py              # bottles, crystals atom by atom, electron clouds, waves, live drawings
│   ├── stage3d.py                # projected 3D engine
│   ├── scene_01_… to scene_19_…
│   └── full_video.py
└── utils/
    ├── sch_models.py             # every number, wave and motion, with its own checks
    ├── sch_data.py               # every spoken number, rebuilt from the model and found in the script
    ├── visual_contract_audit.py  # drawn geometry against the model
    ├── scene_check.py            # timing, layout and storyboard of many scenes in parallel
    └── timing, layout, narration, cleanup audits; export; storyboard; contact sheet; voiceover
```

| Colour | Always means |
|---|---|
| ice blue | the electron and its wave ψ |
| green | bending, energy of motion |
| orange | the landscape, potential energy |
| gold | total energy, the steps, boxed results |
| teal | the walls and the size of the box |
| rose | the square of the wave: chance |
| purple | the number i |
| the light's own colour | light |

## Rules that keep picture, voice and model in agreement

- Scenes never type a physical value. `sch_models.py` supplies it, and
  `sch_data.py` finds the same value, in words, in the narration.
- Box of 1 nm: E₁ = **0.38 eV**, E₂ = **1.50 eV**, jump **1.13 eV** (infrared).
  Box of ½ nm: E₁ = **1.50 eV**.
- Dots: 2.1 nm blue (470 nm), 2.6 nm green (520 nm), 3.7 nm yellow (575 nm),
  4.6 nm orange (600 nm), 6.2 nm red (630 nm). Bulk cadmium selenide: 1.74 eV.
- Hydrogen 3 → 2: 1.89 eV, 1240 ÷ 1.89 = **656 nm**.
- Needle lifted by 0.1 nm: current about **nine** times smaller.
- Durations come from the narration. After an edit to `narration.py`, run
  `python main.py export --beats` and `python main.py check`.

## Recording the narration

Record one clip per scene from `assets/narration/elevenlabs/scene_XX.txt`, or one
per beat from `assets/narration/beats/`, and save them in `assets/audio/`. Then run
`python main.py audio-check`. The script has 2,080 words, about 106 per finished
minute, so there is time to look and to guess.

## Notes on accuracy

- **Dot sizes** use the experimental sizing fit linking diameter to the first absorption peak.
  Real dots often glow at slightly longer wavelengths, an effect called the Stokes shift. The
  bottle colours use the absorption-based values as a visual approximation. [Yu et al., 2003](https://doi.org/10.1021/cm034081k)
- **The QLED cutaway** shows a quantum-dot LCD with a blue LED backlight. The film emits
  red and green light and passes some blue. The LCD and colour filters form the picture.
  [MIT News](https://news.mit.edu/2014/startup-quantum-dot-tv-displays-1119)
- **The box is a model.** Scene 12 uses it for the idea. Scene 13 shows where it
  fails: for the smallest dots it predicts far too large a fall.
- **The missing partner.** A lifted electron leaves a hole behind, and the hole is
  squeezed too. The narration speaks only of the electron. The "simple box" curve in
  scene 13 includes both, and their attraction.
- **Broken axis.** In scene 12 the lower part of the fall is cut (two small marks),
  so that the change can be seen. Scene 13 shows the full height.
- **Computed pictures:** orbitals, tunnelling packet, |ψ|² dots, electron rings,
  rocking chance. **Drawn illustrations:** the microscope view (simulated from the
  crystal), growth speed in the flask, the cell, the hydrogen cloud, the television
  picture. The last ones are labelled on screen where they could be mistaken for data.
- The needle of scene 18 uses a work function of 4.5 eV, a typical metal. The gap is
  not drawn to scale.
- "Three years later" in scene 03 is 1927: G. P. Thomson with thin films, and Davisson
  and Germer with a nickel crystal.
- Portraits are public domain; see `assets/images/portrait_sources.json`.

**Left out:** operators and the Hamiltonian by name, normalisation, separation of
variables, boundary conditions for the derivative, expectation values, spin, the
Pauli principle (the closing teaser), spherical harmonics, quantum numbers l and m,
the hole as a separate particle, and exact tunnelling formulas.
