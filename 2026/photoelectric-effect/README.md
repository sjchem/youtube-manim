# The Photoelectric Effect: The Electron That Left Too Early

*Visualized Physics* · Data Alchemist. A visual lesson for curious viewers,
Class 12 students (NCERT Physics: *Dual Nature of Radiation and Matter*),
first-year college students and their teachers. It runs **16:23** in 17 scenes.

**Central question:** *why doesn't the electron have to wait?* A bright red
beam leaves the caesium photocell's needle at zero. A much fainter violet beam
frees an electron promptly. For that faint light, a model that shares energy
evenly across the metal predicts a wait of about half a year. Scene 01 asks why.
**Scene 10**, which begins around **08:20**, shows one photon delivering enough
energy to free one electron. The second half uses that answer.

## The scenes

- **00:00 The electron that left too early**
  - 01: Bright red and faint violet on the same caesium photocell; violet frees an electron; the stopwatch compares prompt emission with the 198-day estimate
- **00:59 The price of leaving: work function**
  - 02: Atoms and a sea of electrons; one electron leaves and is pulled back; φ = 2.14 / 2.75 / 4.65 / 5.65 eV as walls
- **01:59 Hertz, Hallwachs and a strange spark**
  - 03: Hertz's mounted spark gaps and sliding glass filter; Hallwachs's glass electroscope with moving gold leaves
- **02:59 Three promises of a wave**
  - 04: A wave rolls over 81 atoms and lifts 81 equal columns toward a coral sheet; three promises
- **03:58 The experiment: brightness, colour, voltage**
  - 05: A closer look at the photocell's glass envelope, electrodes and feedthroughs, then the meter and three controls
  - 06: Brightness × 2: twice the electrons, same top speed; current against brightness
  - 07: Red × 100: nothing; the colour slides from red to violet; the border at 579 nm
  - 08: A solid ramp rises as the voltage reaches 0.96 V; I–V curves with one stopping voltage
- **07:26 Is there a time delay?**
  - 09: 1928: < 3 × 10⁻⁹ s; a logarithmic ruler of time; three broken promises
- **08:19 Einstein's answer: photons**
  - 10: Photons; E = hν; wave field against photon field; the answer; red falls short
- **09:38 Einstein's photoelectric equation**
  - 11: 3.10 − 2.14 = 0.96; K_max = hν − φ; why the largest; what each knob does
- **10:54 Millikan's straight line and Planck's constant**
  - 12: V₀ against ν for caesium and sodium: parallel lines of slope h/e
- **12:00 Your turn: a sodium problem**
  - 13: Sodium 2.75 eV: 500 nm → 2.48 eV, none; 400 nm → 0.35 V
- **12:53 Cameras, solar panels and Moon dust**
  - 14: One electron becomes 1, 3, 9, 27, 81; a night photo built photon by photon
  - 15: A solar panel lights the filament inside a glass bulb; charged dust hovers on the Moon
- **14:12 Wave or particle?**
  - 16: Twelve single photons on an optical bench; a two-slit rig and a front view of its 2,600 detector hits
- **15:14 The last clock**
  - 17: 40 attoseconds on the ruler; the opening returns with photons; subscribe card

## Files to read first

| File | What it is |
|---|---|
| [concept_summary.md](concept_summary.md) | Teaching guide: the story, the traps, notes for class |
| [narration_script.md](narration_script.md) | Clean narration (generated) |
| [narration_script_tagged.md](narration_script_tagged.md) | The same with sparse ElevenLabs delivery tags (generated) |
| [narration_cues.md](narration_cues.md) | Timing per beat (generated) |
| [animation_plan.md](animation_plan.md) | What is on screen in each scene (generated from the scene docstrings) |
| [youtube_package.md](youtube_package.md) | Titles, description with chapters, tags, thumbnail, pinned comment |
| [assets/references/scene_review.md](assets/references/scene_review.md) | Review of all 17 scenes, and the sources |

## Setup

```bash
# from the repository root (one level up)
pyenv activate youtube            # or any Python 3.10+ env with Manim CE 0.19–0.22
pip install -r photoelectric-effect/requirements.txt
cd 2026/photoelectric-effect
```

System packages are listed at the top of [requirements.txt](requirements.txt).
The film uses **Manim Community Edition**, because the channel's shared theme in
`../../themes/oceanic_next.py` is written for it; ManimGL cannot use that theme. No
plugin is needed. The 3D scenes use the projected engine in
`manim_scenes/stage3d.py`, not `ThreeDScene`.

## Commands

```bash
python main.py list                 # all scenes with film times and lengths
python main.py chapters             # YouTube chapter markers
python main.py preview 10           # fast 480p15 preview of one scene
python main.py scene 10             # one scene at 1080p30
python main.py preview full         # the whole film at preview quality
python main.py render               # the whole film at 1080p30
python main.py check                # every audit
python main.py export --beats       # regenerate scripts, cue sheets and the animation plan
python main.py audio-check          # recorded narration against scene lengths
```

Whole film in one file:

```bash
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/full_video.py FullVideo
```

Each scene at 480p15:

```bash
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_01_too_early.py Scene01TooEarly
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_02_price.py Scene02PriceOfLeaving
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_03_spark.py Scene03SparkInTheDark
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_04_promises.py Scene04ThreePromises
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_05_machine.py Scene05TheMachine
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_06_brightness.py Scene06KnobBrightness
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_07_colour.py Scene07KnobColour
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_08_hill.py Scene08TheHill
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_09_stopwatch.py Scene09TheStopwatch
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_10_lumps.py Scene10LightInLumps
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_11_equation.py Scene11EinsteinsEquation
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_12_millikan.py Scene12MillikansLine
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_13_your_turn.py Scene13YourTurn
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_14_counting.py Scene14CountingPhotons
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_15_dust.py Scene15SunAndDust
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_16_duality.py Scene16WaveOrParticle
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_17_last_clock.py Scene17TheLastClock
```

### 2K renders by scene (2560 × 1440 at 30 fps)

Run these commands from `photoelectric-effect`. Each command produces a separate MP4.

```bash
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_01_too_early.py Scene01TooEarly
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_02_price.py Scene02PriceOfLeaving
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_03_spark.py Scene03SparkInTheDark
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_04_promises.py Scene04ThreePromises
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_05_machine.py Scene05TheMachine
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_06_brightness.py Scene06KnobBrightness
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_07_colour.py Scene07KnobColour
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_08_hill.py Scene08TheHill
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_09_stopwatch.py Scene09TheStopwatch
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_10_lumps.py Scene10LightInLumps
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_11_equation.py Scene11EinsteinsEquation
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_12_millikan.py Scene12MillikansLine
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_13_your_turn.py Scene13YourTurn
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_14_counting.py Scene14CountingPhotons
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_15_dust.py Scene15SunAndDust
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_16_duality.py Scene16WaveOrParticle
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_17_last_clock.py Scene17TheLastClock
```

For 1080p30, use `-r 1920,1080` in the lines above.

## How the project is organised

```
photoelectric-effect/
├── main.py, config.py            # commands; palette, fonts, chapters
├── narration.py                  # the script as (text, hold) beats; every duration comes from here
├── narration_delivery.py         # ElevenLabs delivery tags
├── manim_scenes/
│   ├── common.py                 # lifecycle, beats, type, boxes, closing card
│   ├── photo_props.py            # photons, lit atoms, the energy field, the photocell, spectrum, ruler of time
│   ├── stage3d.py                # projected 3D engine
│   ├── scene_01_… to scene_17_…
│   └── full_video.py
└── utils/
    ├── photo_models.py           # every number, electron path and pattern, with its own checks
    ├── photo_data.py             # every spoken number, rebuilt from the model and found in the script
    ├── visual_contract_audit.py  # drawn geometry against the model
    └── timing, layout, narration, cleanup audits; export; storyboard; contact sheet; voiceover
```

| Colour | Always means |
|---|---|
| the light's own colour | light, and the energy one photon brings |
| ice blue | electrons |
| coral | the work function φ, the glass sheet, the threshold |
| green | kinetic energy, speed |
| orange | voltage, the hill, the stopping voltage |
| teal | photocurrent |
| rose | the wave picture and its promises |
| gold | a boxed result; caesium metal is a paler gold |

## Rules that keep picture, voice and model in agreement

- Scenes never type a physical value. `photo_models.py` supplies it, and
  `photo_data.py` finds the same value, in words, in the narration.
- Work functions (NCERT table): caesium 2.14, sodium 2.75, copper 4.65,
  platinum 5.65 eV. Photon energy: 1240 / wavelength in nm.
- Violet 400 nm: 3.10 eV, so 3.10 − 2.14 = **0.96 eV** and V₀ = 0.96 V.
  Red 650 nm: 1.91 eV, too little. Caesium's border: 579 nm, 5.17 × 10¹⁴ Hz (NCERT
  rounds to 5.16).
- The challenge: sodium with 500 nm gives 2.48 eV, no electrons; with 400 nm,
  V₀ = 0.35 V.
- Durations come from the narration. After an edit to `narration.py`, run
  `python main.py export --beats` and `python main.py check`.

## Recording the narration

Record one clip per scene from `assets/narration/elevenlabs/scene_XX.txt`, or one
per beat from `assets/narration/beats/`, and save them in `assets/audio/`. Then run
`python main.py audio-check`. The script has 1,800 words, about 110 per finished
minute, so there is time to look and to guess.

## Notes on accuracy

- **Half a year is an estimate.** It assumes light of 10⁻⁵ W/m², the top five
  layers of atoms sharing it equally, and 10⁻²⁰ m² per atom. This continuous energy-sharing estimate is much longer
  than the measured limit.
- **1928:** Lawrence and Beams measured a delay under 3 × 10⁻⁹ s for potassium hydride. [Physical Review](https://journals.aps.org/pr/abstract/10.1103/PhysRev.32.478)
- **2018:** Ossiander and colleagues measured emission delays of about 40 attoseconds for conduction electrons in tungsten. [Nature](https://www.nature.com/articles/s41586-018-0503-6), [review](https://arxiv.org/abs/2001.02900)
- **The effect alone does not prove photons.** A wave of light acting on quantum
  matter can explain much of it. Scene 16 says so, and shows the 1986 single-photon test.
- **Schematic on screen:** the shape of the current–voltage curves (only the
  start at −V₀ and the doubling are exact), three electrons per hit in the
  photomultiplier, twelve photons at the mirror, and slowed or enlarged motion.
- **Millikan's points** are generated from the equation with a small scatter. They
  are not his data.
- In real light, far more photons arrive than are drawn, and most free nothing.
- Camera chips and solar panels use the *internal* photoelectric effect: the
  electron is freed inside the silicon and does not leave it.
- How Moon dust lifts is still debated. The heights drawn are illustrative.
- Portraits are public domain; see `assets/images/portrait_sources.json`.
  Einstein's photo is from 1947 and Millikan's from 1923, as labelled.

**Left out:** photon momentum, the de Broglie wavelength, the Compton effect,
Lenard's experiments, and h by calculation from the slope.
