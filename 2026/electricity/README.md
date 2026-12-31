# What Is Electricity, Really? — From Electrons to Quantum Fields

A visual physics documentary built around one question: **what happens inside a wire when you turn on a light?**

The reviewed edit combines **39 original sequences into 24 scenes**, preserving every topic and narration beat. It runs approximately **40:12**, with **5,688 spoken words**. History leads into charge transport, copper’s quantum states, bands and quantum statistics, material engineering, superconductivity, electromagnetic energy flow and QED.

## Start here

- [Reference-inspired animation update](assets/references/reference_animation_review.md): the new switch, glass bulb, filament and light response.
- [Animation plan](animation_plan.md): the 24 scenes, their timing and visual content.
- [Scene merge map](assets/references/scene_merge_map.md): all original sequence numbers and their new locations.
- [Scientific and visual review](assets/references/scene_review.md): corrections, model limits and sources.
- [Clean narration](narration_script.md) and [tagged narration](narration_script_tagged.md).
- [Recording cues](narration_cues.md): per-beat offsets and visual pauses.
- [Portrait credits](assets/images/README.md).

## Setup

From the repository root:

```bash
pyenv activate youtube
pip install -r electricity/requirements.txt
cd 2026/electricity
```

Reviewed with Manim Community Edition 0.22.1. Use the project requirements with ffmpeg, LaTeX/dvisvgm and the Lato font. The film uses the repository’s shared Oceanic Next theme and a projected 3D engine, with depth-sorted geometry, lit spheres, wires, fields and crystal structures. System dependencies are listed in requirements.txt.

## Review and render

```bash
python main.py list
python main.py chapters
python main.py preview 20           # Poynting energy flow, 480p/15 fps
python main.py preview all
python main.py preview full
python main.py check
python main.py export --beats
```

All commands below run from `electricity/`. A native full-quality episode render can take hours; the individual scene commands let you review and replace one scene at a time.

## Every scene at 480p, 15 fps

```bash
manim -ql --fps 15 -r 854,480 manim_scenes/scene_01_switch_paradox.py Scene01SwitchParadox
manim -ql --fps 15 -r 854,480 manim_scenes/scene_02_amber_and_current.py Scene02AmberAndCurrent
manim -ql --fps 15 -r 854,480 manim_scenes/scene_03_electrical_discoveries.py Scene03ElectricalDiscoveries
manim -ql --fps 15 -r 854,480 manim_scenes/scene_04_finding_the_electron.py Scene04FindingTheElectron
manim -ql --fps 15 -r 854,480 manim_scenes/scene_05_current_and_drift.py Scene05CurrentAndDrift
manim -ql --fps 15 -r 854,480 manim_scenes/scene_06_three_speeds_and_ac.py Scene06ThreeSpeedsAndAc
manim -ql --fps 15 -r 854,480 manim_scenes/scene_07_inside_copper.py Scene07InsideCopper
manim -ql --fps 15 -r 854,480 manim_scenes/scene_08_drude_and_the_quantum_clue.py Scene08DrudeAndTheQuantumClue
manim -ql --fps 15 -r 854,480 manim_scenes/scene_09_waves_into_bands.py Scene09WavesIntoBands
manim -ql --fps 15 -r 854,480 manim_scenes/scene_10_band_gaps.py Scene10BandGaps
manim -ql --fps 15 -r 854,480 manim_scenes/scene_11_pauli_and_fermi.py Scene11PauliAndFermi
manim -ql --fps 15 -r 854,480 manim_scenes/scene_12_states_and_current.py Scene12StatesAndCurrent
manim -ql --fps 15 -r 854,480 manim_scenes/scene_13_metal_diamond_graphite.py Scene13MetalDiamondGraphite
manim -ql --fps 15 -r 854,480 manim_scenes/scene_14_semiconductors_and_doping.py Scene14SemiconductorsAndDoping
manim -ql --fps 15 -r 854,480 manim_scenes/scene_15_the_transistor.py Scene15TheTransistor
manim -ql --fps 15 -r 854,480 manim_scenes/scene_16_resistance_and_bloch.py Scene16ResistanceAndBloch
manim -ql --fps 15 -r 854,480 manim_scenes/scene_17_scattering_and_heat.py Scene17ScatteringAndHeat
manim -ql --fps 15 -r 854,480 manim_scenes/scene_18_superconductivity.py Scene18Superconductivity
manim -ql --fps 15 -r 854,480 manim_scenes/scene_19_fields_and_switching.py Scene19FieldsAndSwitching
manim -ql --fps 15 -r 854,480 manim_scenes/scene_20_poynting_energy.py Scene20PoyntingEnergy
manim -ql --fps 15 -r 854,480 manim_scenes/scene_21_energy_into_matter.py Scene21EnergyIntoMatter
manim -ql --fps 15 -r 854,480 manim_scenes/scene_22_quantum_fields_and_qed.py Scene22QuantumFieldsAndQed
manim -ql --fps 15 -r 854,480 manim_scenes/scene_23_layers_of_electricity.py Scene23LayersOfElectricity
manim -ql --fps 15 -r 854,480 manim_scenes/scene_24_the_final_answer.py Scene24TheFinalAnswer
manim -ql --fps 15 -r 854,480 manim_scenes/full_video.py FullVideo
```

## Every scene at 2K / 1440p, 30 fps

```bash
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_01_switch_paradox.py Scene01SwitchParadox
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_02_amber_and_current.py Scene02AmberAndCurrent
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_03_electrical_discoveries.py Scene03ElectricalDiscoveries
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_04_finding_the_electron.py Scene04FindingTheElectron
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_05_current_and_drift.py Scene05CurrentAndDrift
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_06_three_speeds_and_ac.py Scene06ThreeSpeedsAndAc
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_07_inside_copper.py Scene07InsideCopper
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_08_drude_and_the_quantum_clue.py Scene08DrudeAndTheQuantumClue
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_09_waves_into_bands.py Scene09WavesIntoBands
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_10_band_gaps.py Scene10BandGaps
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_11_pauli_and_fermi.py Scene11PauliAndFermi
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_12_states_and_current.py Scene12StatesAndCurrent
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_13_metal_diamond_graphite.py Scene13MetalDiamondGraphite
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_14_semiconductors_and_doping.py Scene14SemiconductorsAndDoping
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_15_the_transistor.py Scene15TheTransistor
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_16_resistance_and_bloch.py Scene16ResistanceAndBloch
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_17_scattering_and_heat.py Scene17ScatteringAndHeat
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_18_superconductivity.py Scene18Superconductivity
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_19_fields_and_switching.py Scene19FieldsAndSwitching
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_20_poynting_energy.py Scene20PoyntingEnergy
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_21_energy_into_matter.py Scene21EnergyIntoMatter
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_22_quantum_fields_and_qed.py Scene22QuantumFieldsAndQed
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_23_layers_of_electricity.py Scene23LayersOfElectricity
manim -qh --fps 30 -r 2560,1440 manim_scenes/scene_24_the_final_answer.py Scene24TheFinalAnswer
manim -qh --fps 30 -r 2560,1440 manim_scenes/full_video.py FullVideo
```

## Narration and editing

`narration.py` holds the spoken science and derives its cue timing. It retains shot-level scripts for animation, then assembles the 24 public recording scripts. `narration_delivery.py` adds sparse performance cues without changing the spoken words. `scene_structure.py` defines the assembly; the preservation audit checks that all 39 sequences occur exactly once.

Use the newly generated `assets/narration/scene_XX.txt` or tagged `assets/narration/elevenlabs/scene_XX.txt`. Beat recordings use `assets/audio/scene_XX/beat_NNN.wav`; a complete scene recording uses `assets/audio/scene_XX.wav`. Do not reuse the old numbering without consulting the merge map. Run `python main.py audio-check` after recording; the actual voice must be measured before final synchronization.

Scene headings fade after three seconds. On-screen writing is limited mainly to short labels, quantities and equations; the narration supplies explanations. Blue means electrons, rose positive charge/current, gold electric field, teal magnetic field, coral energy flow and purple quantum abstractions.

## Validation

`python main.py check` verifies mathematical helpers, microscopic models, 57 numerical statements and 15 scientific claims, preservation of the 39 sequences, narration tags and pacing, scene timing at 15/30 fps, full-film construction and sampled layout/motion. `utils.layout_audit --motion --frames output/review/frames` also saves review stills. These checks support visual inspection; they are not a substitute for a final native render or a recorded voice-over check.

For a smaller construction check, use `python -m utils.timing_audit --fps 30 --full --range 7 12`. The range uses the new public scene numbers and checks timing and cleanup at every boundary.
