# What Is a Quantum Field Really? — The Hidden Foundation of Reality

A visual documentary that follows one question from familiar matter into quantum fields, the vacuum, interactions and the limits of present-day theory. The current edit is **41:04**, with **5,780 spoken words** and **241 narration beats**.

The reviewed edit combines **39 original sequences into 24 render scenes**, retaining all **13 chapters** and every narration beat. Related animations share one scene file and one narration track. Merging reduces the number of render jobs and recording files; it retains the episode's content and does not substantially reduce total rendering time.

- [Scientific and visual review](assets/references/scene_review.md).
- [Scene merge map](assets/references/scene_merge_map.md).
- [Original documentary brief](assets/references/creative_brief.pdf).
- [Animation plan](animation_plan.md).
- [Clean narration](narration_script.md), [tagged narration](narration_script_tagged.md), and [recording cues](narration_cues.md).
- [YouTube package](youtube_package.md).

## Why Manim CE (and not ManimGL)

The brief prefers ManimGL for its 3D. ManimGL is installed only in the `youtube` pyenv environment, and the
channel's shared Oceanic theme (`themes/oceanic_next.py`, via `manim_themes`) is written against Manim CE, so a
ManimGL build would lose the house look and the single-scene full-film render. Instead, all 3D here is real 3D
geometry on a projected **`Stage`** (`manim_scenes/stage3d.py`): every body keeps true 3D coordinates and is
turned, perspective-projected and depth-sorted each frame. This keeps spheres smooth, keeps every caption a plain
2D object (avoiding CE's fixed-in-frame HUD pitfalls), and is cheap enough that almost every shot is slowly
moving. New for this film: **`Mesh`**, a live wireframe sheet whose lines heat toward white where the field is
displaced — the film's picture of a field and its excitations.

### Why no plugins

`manim-physics` (EM fields, waves), `manim-chemistry` and the others were considered. The film's specific
visuals — quantized field sheets, oscillator ladders, cavity modes, vacuum samples, light cones, Rindler
horizons, Feynman diagrams, lattices — are not provided by any of them, and the projected stage already covers
3D. Core Manim plus `numpy`/`scipy` keeps the project dependency-light and every picture tied to the model.

## Setup

```bash
# from the repository root (youtube-manim/), in the environment that has Manim CE:
pyenv shell youtube                      # or any env with: pip install -r quantum-field/requirements.txt
cd 2026/quantum-field
python main.py list                      # scene list with timestamps
python main.py chapters                  # YouTube chapter markers
```

System packages: ffmpeg, a LaTeX distribution with `dvisvgm`, cairo/pango, and the Lato and DejaVu Sans Mono
fonts (see `requirements.txt`). `config.py` and `main.py` add the repository root to `sys.path`, so the shared
`themes` package is found from inside this folder.

## Preview and render

Run commands from `quantum-field/`:

```bash
python main.py list
python main.py chapters
python main.py preview 6          # oscillators and field modes
python main.py preview all        # all 24 scenes separately
python main.py preview full
python main.py render             # full episode, 1080p30
python main.py check
python main.py export --beats
python main.py audio-check
```

Scenes start directly on the animation, with **no recurring top titles**. Short labels and essential equations support the visuals; the narration carries the explanation. Opening questions and recap prompts appear one at a time over moving 3D fields. The camera includes an 8% guard band around the authored composition. Text and panel checks use the actual render camera, with extra room above player controls. Scene 2 includes a live 3D wind-vector plane, and scene 3 compares three compact moving models of sound, water waves and light. The visual palette keeps electron/matter fields blue, photons gold, magnetic/gluon fields teal and quantum abstractions purple.

## Recording the narration

`narration.py` defines all spoken words and visual holds. `narration_delivery.py` adds sparse delivery tags without changing the words. Recording files and cue offsets follow the 24 public scenes:

- Clean text: `assets/narration/scene_01.txt` through `scene_24.txt`.
- Tagged text: `assets/narration/elevenlabs/scene_01.txt` through `scene_24.txt`.
- Optional beat recordings: `assets/audio/scene_XX/beat_001.wav`, following the exported cue sheet.
- A continuous scene recording goes in `assets/audio/scene_XX.wav` or `.mp3`.

The cue sheet names each beat's original sequence and beat number. Previous recordings for the 39-scene edit need to be mapped before reuse. Measure the recorded audio with `python main.py audio-check`; delivery tags alone do not guarantee timing.

## All scenes at 480p · 854 × 480 · 15 fps

```bash
manim -ql --fps 15 -r 854,480 manim_scenes/scene_01_reality_and_fields.py Scene01RealityAndFields
manim -ql --fps 15 -r 854,480 manim_scenes/scene_02_maps_to_fields.py Scene02MapsToFields
manim -ql --fps 15 -r 854,480 manim_scenes/scene_03_light_without_ether.py Scene03LightWithoutEther
manim -ql --fps 15 -r 854,480 manim_scenes/scene_04_energy_and_particles.py Scene04EnergyAndParticles
manim -ql --fps 15 -r 854,480 manim_scenes/scene_05_dirac_and_antimatter.py Scene05DiracAndAntimatter
manim -ql --fps 15 -r 854,480 manim_scenes/scene_06_oscillators_to_modes.py Scene06OscillatorsToModes
manim -ql --fps 15 -r 854,480 manim_scenes/scene_07_counting_quanta.py Scene07CountingQuanta
manim -ql --fps 15 -r 854,480 manim_scenes/scene_08_one_field_identical_particles.py Scene08OneFieldIdenticalParticles
manim -ql --fps 15 -r 854,480 manim_scenes/scene_09_statistics_and_detections.py Scene09StatisticsAndDetections
manim -ql --fps 15 -r 854,480 manim_scenes/scene_10_standard_model_and_symmetry.py Scene10StandardModelAndSymmetry
manim -ql --fps 15 -r 854,480 manim_scenes/scene_11_higgs_field_and_discovery.py Scene11HiggsFieldAndDiscovery
manim -ql --fps 15 -r 854,480 manim_scenes/scene_12_understanding_the_vacuum.py Scene12UnderstandingTheVacuum
manim -ql --fps 15 -r 854,480 manim_scenes/scene_13_vacuum_evidence.py Scene13VacuumEvidence
manim -ql --fps 15 -r 854,480 manim_scenes/scene_14_sampling_the_vacuum.py Scene14SamplingTheVacuum
manim -ql --fps 15 -r 854,480 manim_scenes/scene_15_entanglement.py Scene15Entanglement
manim -ql --fps 15 -r 854,480 manim_scenes/scene_16_correlations_and_causality.py Scene16CorrelationsAndCausality
manim -ql --fps 15 -r 854,480 manim_scenes/scene_17_unruh_effect.py Scene17UnruhEffect
manim -ql --fps 15 -r 854,480 manim_scenes/scene_18_horizons_and_hawking.py Scene18HorizonsAndHawking
manim -ql --fps 15 -r 854,480 manim_scenes/scene_19_interacting_fields.py Scene19InteractingFields
manim -ql --fps 15 -r 854,480 manim_scenes/scene_20_matter_and_light.py Scene20MatterAndLight
manim -ql --fps 15 -r 854,480 manim_scenes/scene_21_renormalization_and_precision.py Scene21RenormalizationAndPrecision
manim -ql --fps 15 -r 854,480 manim_scenes/scene_22_proton_mass_and_lattice.py Scene22ProtonMassAndLattice
manim -ql --fps 15 -r 854,480 manim_scenes/scene_23_open_questions.py Scene23OpenQuestions
manim -ql --fps 15 -r 854,480 manim_scenes/scene_24_what_it_means_to_exist.py Scene24WhatItMeansToExist
```

## All scenes at 2K / 1440p · 2560 × 1440 · 30 fps

```bash
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_01_reality_and_fields.py Scene01RealityAndFields
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_02_maps_to_fields.py Scene02MapsToFields
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_03_light_without_ether.py Scene03LightWithoutEther
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_04_energy_and_particles.py Scene04EnergyAndParticles
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_05_dirac_and_antimatter.py Scene05DiracAndAntimatter
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_06_oscillators_to_modes.py Scene06OscillatorsToModes
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_07_counting_quanta.py Scene07CountingQuanta
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_08_one_field_identical_particles.py Scene08OneFieldIdenticalParticles
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_09_statistics_and_detections.py Scene09StatisticsAndDetections
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_10_standard_model_and_symmetry.py Scene10StandardModelAndSymmetry
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_11_higgs_field_and_discovery.py Scene11HiggsFieldAndDiscovery
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_12_understanding_the_vacuum.py Scene12UnderstandingTheVacuum
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_13_vacuum_evidence.py Scene13VacuumEvidence
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_14_sampling_the_vacuum.py Scene14SamplingTheVacuum
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_15_entanglement.py Scene15Entanglement
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_16_correlations_and_causality.py Scene16CorrelationsAndCausality
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_17_unruh_effect.py Scene17UnruhEffect
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_18_horizons_and_hawking.py Scene18HorizonsAndHawking
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_19_interacting_fields.py Scene19InteractingFields
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_20_matter_and_light.py Scene20MatterAndLight
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_21_renormalization_and_precision.py Scene21RenormalizationAndPrecision
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_22_proton_mass_and_lattice.py Scene22ProtonMassAndLattice
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_23_open_questions.py Scene23OpenQuestions
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_24_what_it_means_to_exist.py Scene24WhatItMeansToExist
```

## Full episode

```bash
# 480p preview
manim -ql --fps 15 -r 854,480 manim_scenes/full_video.py FullVideo

# 2K / 1440p
manim -qh --fps 30 -r 2560,1440 manim_scenes/full_video.py FullVideo
```

Render output goes to `media/`; review previews and reports go to `output/review/`. Both are generated locally. Public scene files call `manim_scenes/assembly.py`, which plays the original sequences in order from `manim_scenes/segments/`.

## Models and simplifications (stated honestly)

* **Oscillator and modes** — the quantum harmonic oscillator (ħ = m = ω = 1); a chain of equal masses and springs
  with fixed ends, solved exactly for its normal modes (drives the "nudge" wave).
* **Vacuum lattice field** — a free massive scalar on a periodic 96-site chain. Its Gaussian vacuum gives the
  correlation curve G(r) (Ch. 8) and the seeded "snapshots" (Ch. 7), shown smeared over a few sites. A toy model of
  vacuum structure, not the Standard Model vacuum.
* **Double slit** — far-field cos² fringes under a sinc² envelope; detections are seeded samples.
* **Casimir** — ideal parallel perfect conductors at T = 0. **Unruh/Hawking** — textbook formulas.
* **α_s(Q)** — one-loop running with five flavours, Λ tuned so α_s(M_Z) ≈ 0.118 (shape of asymptotic freedom).
  α(M_Z) ≈ 1/128 is quoted, not computed.
* **Schematic shapes** — the Higgs "wine-bottle" potential, the false-vacuum double well, the illustrative diphoton
  spectrum (labelled on screen), the electro-optic histogram widths and the ion-simulator entanglement curve.
* **Quoted measurements** — Lamb shift 1057.8 MHz, g/2 = 1.00115965218059(13), the 2022 experiment's 195 fs / 470 fs
  (from the brief), PDG hadron and quark masses, dark-energy density ~10⁻⁹ J/m³.

Every random element (swarms, detections, vacuum samples, star fields) is seeded from `config.SEED`, so two
renders are frame-for-frame identical.
