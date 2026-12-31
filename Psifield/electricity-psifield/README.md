# What Is Electricity, Really?

*What actually travels when you flip a switch.* A **PsiField** documentary
([@PsiFieldPhysics](https://www.youtube.com/@PsiFieldPhysics)) for anyone
curious, with no science background needed. Students and teachers get real
names, real numbers and one famous equation on top. It runs **15:07** in
16 scenes (2,025 words, about 134 words per minute), in Manim Community
Edition with a projected 3D engine.

**Central question:** *when you flip a light switch, what actually travels to
the bulb?* Most people picture electrons rushing down the wire. The film
follows one electron and finds it crawls slower than a snail, so it cannot be
the answer. The answer lands at **10:02–11:16 (scene 12, about 70 %)**: the
energy travels through the electric and magnetic fields in the space around
the wires. Charges in and on the wires help shape those fields.

## What you will see

The hero is a **living 3D circuit** (battery, switch, copper loop and a glass
bulb with a coiled filament). It opens the film in the dark, returns whenever
the story comes back to the switch, and closes the film with all three layers
on it.

| Chapter | Starts | Scenes | What happens | Takeaway for students |
|---|---|---|---|---|
| The light-switch mystery | 00:00 | 01–02 | Click, the bulb blooms; a dive into the copper to one marked electron that barely moves; the question | The usual "water in a pipe" picture is the thing to test |
| A spark of history | 01:04 | 03–04 | A 3D amber bead lifts straw; lightning; Franklin's + and −; Volta's pile; Thomson's 3D tube bends a beam | Electron found 1897, about 1836 times lighter than a proton |
| The snail in the wire | 03:03 | 05–06 | A counting gate on a wire; a snail beats an electron; marbles in a tube (analogy); the push races round the loop | Drift ≈ 0.07 mm/s, signal ≈ 200,000 km/s |
| Inside the copper | 05:02 | 07–10 | A billion-times zoom into a 3D copper crystal; electron waves; the Fermi sphere tilts; energy floors for metal, diamond, silicon; a wave through a shaking lattice | Pauli forces 1,600 km/s; band gaps 5.5 and 1.1 eV; resistance is scattering |
| Where the energy really goes | 09:10 | 11–13 | Surface charge and field rings; a two-wire close-up shows three directions; gold paths lead from the battery into the bulb | Energy flows in the fields (Poynting 1884) |
| Colder and deeper | 12:13 | 14–15 | A cooling lattice; Onnes's resistance drop; a 3D ring current; an MRI magnet; quantum field sheets and photons | Mercury 4.2 K (1911); QED to one part in a billion |
| Back to the switch | 14:11 | 16 | The opening circuit again, with electrons, fields and energy layered on it; closing card | Slow crowd, fast messenger, river of energy |

On-screen text is kept to short chips, a few tracked labels and seven
portraits. The energy chapter shows field directions with three arrows.
**E = hf** appears in scene 15 after viewers have seen the photon illustration.

| File | What it is |
|---|---|
| [concept_summary.md](concept_summary.md) | The story, presentation rules and what was cut |
| [animation_plan.md](animation_plan.md) | Scene-by-scene visual plan with film times (generated from scene docstrings) |
| [narration_script.md](narration_script.md) | Timestamped narration, clean prose (generated) |
| [narration_script_tagged.md](narration_script_tagged.md) | Same narration with sparse delivery tags for a cloned voice (generated) |
| [narration_cues.md](narration_cues.md) | Per-beat timing plan (generated) |
| [youtube_package.md](youtube_package.md) | Titles, thumbnail, description, chapters, tags, pinned comment |
| [assets/references/science_notes.md](assets/references/science_notes.md) | Every number and claim, with its model and source |
| [assets/images/README.md](assets/images/README.md) | Portrait credits (public domain) |

## Why Manim CE, and the 3D approach

The film uses Manim Community Edition 0.22 because the channel's shared theme
(`../../themes/psifield.py`) is written for CE. ManimGL was not used.

`ThreeDScene` was also not used. Its camera fights fixed-in-frame text, and its
surfaces are slow. Instead, `manim_scenes/stage3d.py` projects 3D bodies
(balls, halos, drums, hoops, tubes, glowing point clouds, meshes) onto an
ordinary 2D scene, painter-sorted by depth, with a camera that turns, zooms and
glides. Live objects (electrons, energy specks, field arrows) are driven by
clocks (`Knob` + `drive`), so they keep moving during camera moves.

No plugins are needed. `manim-physics` and `manim-chemistry` were considered and
not used: the circuit, the fields and the crystals are computed from
`utils/physics_models.py` in `manim_scenes/electric_props.py`.

## Setup

```bash
# system: ffmpeg, a LaTeX distribution with dvisvgm, cairo/pango headers, the Lato font
pip install -r requirements.txt      # or use the repo's `youtube` pyenv env
cd Psifield/electricity-psifield
python main.py list                  # scenes, lengths and film times
python main.py chapters              # YouTube chapter markers
```

## Rendering

Run the commands below from `electricity-psifield/`.

### Render all 16 scenes as separate clips

#### 480p preview (854 × 480, 15 fps)

```bash
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_01_switch.py Scene01Switch
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_02_psifield.py Scene02PsiField
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_03_amber.py Scene03Amber
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_04_electron.py Scene04Electron
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_05_snail.py Scene05Snail
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_06_instant.py Scene06Instant
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_07_copper.py Scene07Copper
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_08_crowd.py Scene08Crowd
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_09_materials.py Scene09Materials
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_10_heat.py Scene10Heat
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_11_field.py Scene11Field
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_12_energy.py Scene12Energy
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_13_bulb.py Scene13Bulb
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_14_cold.py Scene14Cold
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_15_quantum.py Scene15Quantum
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_16_synthesis.py Scene16Synthesis
```

#### 2K master (2560 × 1440, 30 fps)

```bash
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_01_switch.py Scene01Switch
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_02_psifield.py Scene02PsiField
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_03_amber.py Scene03Amber
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_04_electron.py Scene04Electron
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_05_snail.py Scene05Snail
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_06_instant.py Scene06Instant
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_07_copper.py Scene07Copper
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_08_crowd.py Scene08Crowd
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_09_materials.py Scene09Materials
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_10_heat.py Scene10Heat
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_11_field.py Scene11Field
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_12_energy.py Scene12Energy
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_13_bulb.py Scene13Bulb
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_14_cold.py Scene14Cold
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_15_quantum.py Scene15Quantum
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_16_synthesis.py Scene16Synthesis
```

Both batches follow the film's scene order. Look for each scene's MP4 under
`media/videos/<scene_module>/480p15/` or
`media/videos/<scene_module>/1440p30/`.

### Render the whole film as one MP4

```bash
python main.py preview full          # 480p15
python main.py render                # 1080p30
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/full_video.py FullVideo
```

The combined file is `FullVideo.mp4` under `media/videos/full_video/` in
the folder for the selected resolution and frame rate.

### Render an individual scene

```bash
python main.py preview 12            # one scene, 480p15
python main.py scene 12              # one scene, 1080p30
```

## Narration and recording

The narration in `narration.py` is the timing source. Each beat is
`(spoken text, hold weight)` and lasts `words / 2.75 + weight × 0.56` seconds.
Scene lengths and beat starts are derived from it, and every scene lands on
its derived length to the frame.

1. `python main.py export --beats` writes the scripts, plain text per scene in
   `assets/narration/`, tagged text per scene in
   `assets/narration/elevenlabs/`, per-beat files in `assets/narration/beats/`
   and `assets/narration/cue_sheet.json`.
2. Record (or generate) one clip per scene and save it as
   `assets/audio/scene_NN.wav`.
3. `python main.py audio-check` compares the clip lengths with the scene
   lengths. Retime with `HOLD_SCALE` if the voice runs long.

## Checks

```bash
python main.py check          # maths, models, spoken numbers, narration, timing at 15/30 fps,
                              # full film, motion-sampled safe-area layout
python -m utils.storyboard 12 --every 2 && python -m utils.contact_sheet scene_12 --cols 5 --width 360
python -m compileall -q .
```

`python -m utils.electricity_data` rebuilds every spoken number phrase (32 of
them, written as words) from the models and checks it appears in that scene's
narration. It also checks 20 claims, such as the drift being slower than a
snail and the transistor date.

## Models, simplifications and omissions

These are stated honestly so that a teacher knows what is exact and what is
a picture:

- **Numbers are model values, rounded as spoken.** The drift speed is for 1 mm²
  copper at 1 A with n = 8.5 × 10²⁸ m⁻³ (7.3 × 10⁻⁵ m/s; 3.8 h per metre). The
  Fermi speed is from the free-electron model (1.57 × 10⁶ m/s). The mean free
  path is from the Drude model (about 39 nm, more than a hundred atoms).
  "Six billion billion" is 6.24 × 10¹⁸ electrons per second.
- **The circuit is not to scale.** Electrons are drawn as blue dots, a
  schematic of the free electrons. The AC rocking (0.25 µm) is drawn
  magnified, and the Fermi-sphere shift is labelled "shift exaggerated".
- **The field pictures are schematic.** The colored arrows show the local
  directions between two wires. The gold paths show energy moving from the
  battery toward the bulb. Their shapes are drawn for the explanation.
- **The bulb close-up** shows gold arrows pointing sideways into the
  filament. At its rated power, a 100 W bulb takes in 100 joules each second.
- **The analogies are labelled.** Marbles in a tube, the stadium and the
  rails are introduced in narration as analogies or pictures, and the
  rails carry an on-screen "analogy" chip.
- **The R(T) curve is "shape only".** It is a smoothed step at mercury's
  4.15 K, not Onnes's data.
- **The electron "wave"** is a picture of a spreading wave packet, not a
  solved Bloch state.
- **Pairing** (scene 14) is shown as dots closing up in pairs. Cooper pairs
  are really spread over hundreds of nanometres.
- **Quantum fields** are drawn as two mesh sheets with ripples. "A current is
  not a stream of photons" is said explicitly.
- **Thales and amber.** "About two and a half thousand years ago" uses the
  traditional attribution to Thales (about 600 BCE).

**Omitted** (from the earlier 39:32 cut of this topic): Ohm's law and
circuits, Ørsted and Faraday, electromagnetic induction and generators,
displacement current and light as an EM wave, Drude's model by name, band
structure E(k), the Meissner effect, BCS theory by name, Feynman diagrams,
and semiconductor p–n junctions. Each could be its own episode.

## Not done yet

- The full film has not been rendered. Each scene has passed its timing and
  layout audits and has been checked in storyboard stills.
- The narration has not been recorded, so audio sync is untested
  (`main.py audio-check`).
- Nothing has been committed.
