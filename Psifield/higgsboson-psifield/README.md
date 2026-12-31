# What Is the Higgs Boson, Really?

*The switch in empty space.* A **PsiField** documentary ([@PsiFieldPhysics](https://www.youtube.com/@PsiFieldPhysics))
for anyone curious, with no science background needed. It runs **18:46** in 16 scenes (2,503 words, about 133 words per
minute), in Manim Community Edition with a projected 3D engine.

**Central question:** *what is the Higgs boson, really, and what does it have to do with you?* The answer starts at
**14:00**, in scene 13: it is a ripple in the one field that is always on. Scene 14 answers the second half.

## What you will see

The hero is a **violet ocean** that runs to the horizon: the Higgs field. It opens the film with a person made of glowing
dust standing on it, and a switch that must never be turned off. Both return at the end.

| Chapter | Starts | Scenes | What happens | Takeaway for students |
|---|---|---|---|---|
| The switch in empty space | 00:00 | 01–02 | The switch flips, the ocean sinks, and a person's electrons stream away | Predicted in 1964, found in 2012 |
| What is mass? | 01:32 | 03–04 | Two balls and one push in deep space; a balance with a W and 86 protons | Mass is resistance to a change of motion; massless W and Z do not fit nature |
| The field that is always on | 04:09 | 05–07 | Field sheets settle to zero, one doesn't; a 3D crowd; particles tied to the ocean by threads | Field strength ≈ 246 GeV; mass = coupling × field |
| Why is it switched on? | 07:39 | 08–09 | A pencil falls; a bowl becomes the Mexican hat; the early universe cools | The lowest energy is away from zero; the switch-on was smooth |
| Hitting empty space | 10:09 | 10–12 | A fish and a wave; the 27 km ring; a detector like an onion; a bump in 3D bars | One Higgs in about 3 billion collisions; 5 sigma; 125 GeV |
| What the Higgs boson really is | 14:00 | 13–14 | The ocean rings; a bell; 70 one-kilogram blocks; an atom swells ten times | The boson is an excitation of the field; ≈ 99 % of your mass is trapped energy |
| What nobody knows yet | 16:33 | 15 | Columns of unexplained couplings; dark matter; a deeper valley | The couplings are measured, not explained; the vacuum may be metastable |
| Leave it on | 17:50 | 16 | The person on the ocean again | |

Two equations appear, each after its picture: **m = y v/√2** (scene 07) and **E = mc²** (scene 10).

| File | What it is |
|---|---|
| [concept_summary.md](concept_summary.md) | The story, the rules it follows, and what was cut |
| [animation_plan.md](animation_plan.md) | Scene-by-scene visual plan (generated) |
| [narration_script.md](narration_script.md) | Narration, clean prose (generated) |
| [narration_script_tagged.md](narration_script_tagged.md) | The same narration with delivery tags for a cloned voice (generated) |
| [narration_cues.md](narration_cues.md) | Per-beat timing (generated) |
| [youtube_package.md](youtube_package.md) | Titles, thumbnail, description with credits, chapters, tags, pinned comment |
| [assets/references/science_notes.md](assets/references/science_notes.md) | The basis of every number and claim |

## Setup

```bash
pip install -r requirements.txt     # the comments there list the system packages
python main.py list                 # scenes, start times, lengths
```

The film imports the shared theme `../../themes/psifield.py`, so keep the folder inside the repository. It uses Manim CE, not
ManimGL, because that theme is CE-only. No Manim plugin is needed: the ocean, the energy landscape and the detector are
computed surfaces, drawn by `manim_scenes/higgs_props.py`.

## Render

Run these commands from `higgsboson-psifield/`. Each line produces a separate scene MP4 in playback order.

### 480p preview (854 × 480, 15 fps)

```bash
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_01_switch.py Scene01Switch
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_02_psifield.py Scene02PsiField
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_03_mass.py Scene03Mass
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_04_theory.py Scene04Theory
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_05_always_on.py Scene05AlwaysOn
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_06_party.py Scene06Party
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_07_grip.py Scene07Grip
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_08_valley.py Scene08Valley
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_09_cooling.py Scene09Cooling
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_10_collider.py Scene10Collider
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_11_detector.py Scene11Detector
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_12_bump.py Scene12Bump
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_13_answer.py Scene13Answer
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_14_weight.py Scene14Weight
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_15_unknown.py Scene15Unknown
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_16_home.py Scene16Home
```

### 1080p master (1920 × 1080, 30 fps)

```bash
manim -qh --fps 30 -r 1920,1080 --disable_caching manim_scenes/scene_01_switch.py Scene01Switch
manim -qh --fps 30 -r 1920,1080 --disable_caching manim_scenes/scene_02_psifield.py Scene02PsiField
manim -qh --fps 30 -r 1920,1080 --disable_caching manim_scenes/scene_03_mass.py Scene03Mass
manim -qh --fps 30 -r 1920,1080 --disable_caching manim_scenes/scene_04_theory.py Scene04Theory
manim -qh --fps 30 -r 1920,1080 --disable_caching manim_scenes/scene_05_always_on.py Scene05AlwaysOn
manim -qh --fps 30 -r 1920,1080 --disable_caching manim_scenes/scene_06_party.py Scene06Party
manim -qh --fps 30 -r 1920,1080 --disable_caching manim_scenes/scene_07_grip.py Scene07Grip
manim -qh --fps 30 -r 1920,1080 --disable_caching manim_scenes/scene_08_valley.py Scene08Valley
manim -qh --fps 30 -r 1920,1080 --disable_caching manim_scenes/scene_09_cooling.py Scene09Cooling
manim -qh --fps 30 -r 1920,1080 --disable_caching manim_scenes/scene_10_collider.py Scene10Collider
manim -qh --fps 30 -r 1920,1080 --disable_caching manim_scenes/scene_11_detector.py Scene11Detector
manim -qh --fps 30 -r 1920,1080 --disable_caching manim_scenes/scene_12_bump.py Scene12Bump
manim -qh --fps 30 -r 1920,1080 --disable_caching manim_scenes/scene_13_answer.py Scene13Answer
manim -qh --fps 30 -r 1920,1080 --disable_caching manim_scenes/scene_14_weight.py Scene14Weight
manim -qh --fps 30 -r 1920,1080 --disable_caching manim_scenes/scene_15_unknown.py Scene15Unknown
manim -qh --fps 30 -r 1920,1080 --disable_caching manim_scenes/scene_16_home.py Scene16Home
```

Scene files appear under `media/videos/<scene_module>/480p15/` or `media/videos/<scene_module>/1080p30/`.

### Whole film

```bash
python main.py preview full
manim -qh --fps 30 -r 1920,1080 --disable_caching manim_scenes/full_video.py FullVideo
```

## Record the narration

1. `python main.py export --beats` writes clean and tagged text per scene and per beat to `assets/narration/`.
2. Record one clip per scene (or per beat) and put the clips in `assets/audio/`.
3. `python main.py audio-check` compares the recordings with the planned lengths.

Scene lengths come from the words in `narration.py`. After any edit there, export again and re-render the scenes that changed.

## Checks

`python main.py check` runs the maths, model, spoken-number, narration, timing (15 and 30 fps, and full film) and layout
checks, up to four at a time. `check quick`, `check timing` and `check layout` run one group. Numbers are computed in
`utils/physics_models.py`; `utils/higgs_data.py` fails if the narration stops matching them. While editing one scene,
`python -m utils.scene_check 07 --every 1` gives its timing, contact sheet and layout.

## Models, simplifications and omissions

**Pictures, not data**
- The ocean and the field sheets are 2D drawings of a field that fills 3D space. Height stands for the field's strength.
- Threads between a particle and the ocean stand for its coupling. For the electron, muon and tau their number grows with the
  logarithm of the coupling; for the W and Z they are only a sign of a strong grip.
- The bowl and the Mexican hat show the right shape, not to scale. The hat is drawn over two field directions; the real Higgs
  field has four components.
- The deeper valley (scene 15) is a sketch on a squeezed axis, and carries a "not to scale" label.
- Proton interiors, collision tracks, detector shells and the bell are schematic. Party, fish and bell are analogies.

**Computed, within a simple model**
- The bars in scene 12 are **simulated**, and labelled so on screen. The samples hold a smooth background and a signal set to
  5 sigma. They are not ATLAS or CMS data. The two random seeds were picked so that chance wiggles do not hide the bump.
- The pencil's fall, the ball's roll and the cooling landscape come from equations in the model file.
- The Higgs share of a 70 kg body uses electron masses and the light-quark masses quoted at 2 GeV.

**Simplified in the words**
- "All of them flew at the speed of light" describes the hot phase without the field. Particles in a hot plasma also pick up
  thermal effects, which the film leaves out.
- With the field off, the strong force alone would still give quarks, electrons and the W and Z some very small masses or
  mixings in the full theory. The film leaves this out: atoms would not hold together either way.
- "Atoms swell ten times" keeps the nucleus unchanged and changes only the electron's mass.
- Neutrino masses are not mentioned. Their origin is unknown.
- The lifetime quoted (about 1.6 × 10⁻²² s) is the Standard Model prediction.
- Coupling to the electron, up quark and down quark is what the theory says; it has not yet been measured directly.

**Left out:** gauge symmetry and Goldstone modes, the other ways a Higgs boson is made and decays, the Tevatron and LEP
searches, supersymmetry and the hierarchy problem, and the maths of symmetry breaking.
