# The Sun Shouldn't Shine

A **PsiField** documentary ([@PsiFieldPhysics](https://www.youtube.com/@PsiFieldPhysics)) about Schrödinger's equation, for anyone
curious, with no science background needed. It runs **20:39** in 16 scenes (2,444 words, about 118 words per minute, with room to look),
in Manim Community Edition with its own light renderer.

**Central question:** *Something gets through the wall that should keep the Sun dark. It is a wave. A wave of what?* The answer comes at
**14:06** in scene 12. The Sun is switched on at **17:31** in scene 14.

## What you will see

The hero is **a glowing corkscrew of light**. It plots an electron's wave in 3D. One axis shows position and the other two show the
parts of the wave's value. The corkscrew meets a red wall in the first minute, and a little of it comes out on the other side.
The shot uses a computed solution of Schrödinger's equation.

| Chapter | Starts | Scenes | What happens |
|---|---|---|---|
| The Sun shouldn't shine | 00:00 | 01–02 | A dive into the Sun; protons turn back; the Sun goes dark; something gets through |
| Two things that can't exist | 01:46 | 03–04 | A hill like Everest; an atom that should collapse; de Broglie's wave |
| One line in the snow | 04:22 | 05–06 | The Alps, Christmas 1925; the equation, part by part, in plain words |
| Why is there an i? | 06:55 | 07–08 | A flat wave turns out to be the shadow of a turning one; *i* means a quarter turn |
| The atom, rebuilt | 09:45 | 09 | Hydrogen's shapes, and its exact red |
| What is actually waving? | 11:17 | 10–12 | A cloud wider than a country; one dot at a time; a footnote |
| Switching on the Sun | 15:02 | 13–14 | Through the wall; one chance in six million; the Sun blazes up |
| The part nobody knows | 18:17 | 15–16 | A cat, three answers, the *i* still argued over; morning |

Three lines of mathematics appear: the Schrödinger equation, *i* × *i* = −1, and chance = |ψ|².

| File | What it is |
|---|---|
| [concept_summary.md](concept_summary.md) | The story, how the three ideas were joined, the rules, and what was left out |
| [animation_plan.md](animation_plan.md) | Scene-by-scene visual plan (generated) |
| [narration_script.md](narration_script.md) | Narration, clean prose (generated) |
| [narration_script_tagged.md](narration_script_tagged.md) | The same narration with delivery tags for a cloned voice (generated) |
| [narration_cues.md](narration_cues.md) | Per-beat timing (generated) |
| [youtube_package.md](youtube_package.md) | Titles, thumbnail, description, chapters, tags, pinned comment |
| [assets/references/science_notes.md](assets/references/science_notes.md) | The basis of every number and claim, with links |

## Setup

```bash
pip install -r requirements.txt     # the comments there list the system packages
python main.py list                 # scenes, start times, lengths
```

The film imports the shared theme `../../themes/psifield.py`, so keep the folder inside the repository. It uses Manim CE, not ManimGL,
because that theme is CE-only. No Manim plugin is needed.

- `manim_scenes/light.py` is the light renderer. Every strand and point adds energy to a floating-point picture, bright places bloom, and a
  film curve turns energy into colour. Manim draws the text on top.
- `manim_scenes/wave_props.py` holds the props: the corkscrew, the wall, the Sun, the hill, hydrogen, the Alps.
- `manim_scenes/stage3d.py` is the projected camera that light and labels share.
- **Background:** `psi_space()` draws over the PsiField strands, grid and gold nodes. `deep()` draws over plain ink with stars, and is only
  for real space (the Sun, the Earth, a night sky). `BACKDROP_LEVEL` in `light.py` sets how bright the strands are.

## Render

Run these commands from `Psifield/schordinger-equation-psifield/`.

### Whole film (recommended)

```bash
python main.py render                        # 1080p30: three scenes at a time, then joined
python main.py render --preview              # the same at 480p15
python main.py render 7 12 --workers 2       # only some scenes, joined
```

The scenes are rendered side by side and joined without re-encoding, so the result is the same as one long render. The film lands in
`output/`. Every frame of light is computed, so a full 1080p30 render takes hours (roughly three to four on a 4-core computer, estimated from one scene). Use `--workers 2` if the computer is short of memory.

### 480p preview, one scene each (854 × 480, 15 fps)

```bash
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_01_sun.py Scene01Sun
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_02_psifield.py Scene02PsiField
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_03_hill.py Scene03Hill
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_04_atom.py Scene04Atom
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_05_alps.py Scene05Alps
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_06_equation.py Scene06Equation
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_07_why_i.py Scene07WhyI
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_08_turn.py Scene08Turn
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_09_atom_rebuilt.py Scene09AtomRebuilt
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_10_wave_of_what.py Scene10WaveOfWhat
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_11_one_dot.py Scene11OneDot
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_12_footnote.py Scene12Footnote
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_13_through.py Scene13Through
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_14_sun_on.py Scene14SunOn
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_15_open.py Scene15Open
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_16_morning.py Scene16Morning
```

### 2K master, one scene each (2560 × 1440, 30 fps)

```bash
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_01_sun.py Scene01Sun
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_02_psifield.py Scene02PsiField
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_03_hill.py Scene03Hill
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_04_atom.py Scene04Atom
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_05_alps.py Scene05Alps
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_06_equation.py Scene06Equation
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_07_why_i.py Scene07WhyI
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_08_turn.py Scene08Turn
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_09_atom_rebuilt.py Scene09AtomRebuilt
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_10_wave_of_what.py Scene10WaveOfWhat
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_11_one_dot.py Scene11OneDot
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_12_footnote.py Scene12Footnote
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_13_through.py Scene13Through
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_14_sun_on.py Scene14SunOn
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_15_open.py Scene15Open
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_16_morning.py Scene16Morning
```

### Whole film as one Manim scene

```bash
python main.py preview full
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/full_video.py FullVideo
```

Scene files appear under `media/videos/<scene_module>/480p15/` or `media/videos/<scene_module>/1440p30/`.

## Record the narration

1. `python main.py export --beats` writes clean and tagged text per scene and per beat to `assets/narration/`.
2. Record one clip per scene (or per beat) and put the clips in `assets/audio/`.
3. `python main.py audio-check` compares the recordings with the planned lengths.

Scene lengths come from the words in `narration.py`. After any edit there, export again and re-render the scenes that changed.

## Checks

`python main.py check` runs everything, up to four checks at a time. `check quick`, `check timing` and `check layout` run one group.

- `utils/physics_models.py` computes every number; `utils/wave_data.py` fails if the narration stops matching them.
- `utils/visual_contract_audit.py` reads the drawn light back and compares it with the physics. `--negative` proves that it catches props
  that are wrong on purpose.
- The timing audit runs at 15 and 30 fps and for the full film; the layout audit samples the text during motion.
- While editing, `python -m utils.scene_check 7 8 --every 2 --mid` gives timing, contact sheets and layout for several scenes at once, and
  `python -m utils.storyboard 14 --sec 66.5` photographs one second of a scene.

## Models, simplifications and omissions

**Computed from the equation**
- The corkscrew at the wall (01, 02, 13): a packet of 0.55 eV and a wall 1 eV high and 0.5 nm thick. About 11 % gets through.
- Hydrogen's shapes (02, 09): points drawn from |ψ|² of the exact solutions, coloured by the direction of ψ.
- The standing wave and its corkscrew (07); the stripes (11): dots drawn at random from the computed wave, squared.

**Pictures, not data**
- The Sun, the Alps, the red cloud, the Earth, the night walk and the core are computed illustrations. Protons are drawn enormous, and far
  fewer than there are.
- The corkscrew shows one direction of space. Its "sideways" is not a place the electron goes: it is the second part of the number.
- The leaking wave at the hill (14, 16) is a picture. Its tail is drawn far stronger than one chance in six million would look.
- The electrons flying at the wall one by one (13) are labelled schematic: nobody can follow such a path. The run "back ×4, then through"
  was picked from computer-drawn random runs because it tells the story.
- The cat (15) sleeps instead of dying.

**Simplified in the words**
- "A wave that goes flat breaks that promise" is about a real-valued wave used in Schrödinger's equation in this way. A pair of real numbers can represent the two parts
  of a complex value. Scene 15 looks at the rules real-number theories use to combine systems.
- The experiments in Italy and Japan split the beam with a charged wire, not with two slits.
- One in six million is the leak for a pair of average energy. The pairs that fuse mostly have about three times that energy.
- "It didn't borrow any energy": tunnelling keeps the energy unchanged.

**Left out:** see [concept_summary.md](concept_summary.md).
