# PsiField Manim production and review

## Start with the project's pipeline

For an existing film, inspect its `README.md`, `config.py`, narration source, scene map, and CLI before changing them. For a new Manim Community Edition film in this repository, use `electricity-psifield/` as a working reference. It shows how `main.py`, `narration.py`, `config.py`, `manim_scenes/`, and `utils/` fit together. Reuse relevant helpers and tests, then adapt the story, models, scene map, and dependencies to the new episode.

- Use the shared `themes/psifield.py` theme with its ink background, cyan wave strands, and gold accents. Reuse the channel's existing artwork from `electricity-psifield/assets/images/psifield_logo_round.png` when needed. Centralize channel identity and logo paths in project config when the project follows that pattern.
- Use `manim_scenes/stage3d.py` if its projected geometry suits a detector cutaway, beamline, or other spatial shot. Keep axes, captions, and equations in stable screen space. Check contrast and label legibility at phone size, including at the extremes of motion.
- Keep model quantities and source data separate from scene layout. Reuse computed values for labels and narrated quantities where practical. Note units, assumptions, and rounding. Label invented display values, magnified distances, false colors, or schematic tracks when these could be mistaken for physical measurements.
- For externally sourced event displays, images, or footage, record the original URL, creator or collaboration, credit, license or reuse terms, and material edits. Use the primary event record or figure caption to verify what is shown. If reuse terms are unclear, use an original schematic and identify it on screen.

## Keep the narration, footage, and exports aligned

- Use beat-level timing from the existing narration source. A useful cue pairs spoken text, the visible event, and any reading or reveal hold. Keep delivery cues separate from the clean script.
- Estimate timing while drafting, then measure the actual recordings when available. Spot-check internal cues in a continuous scene clip, even when its total duration fits. Retime the shot or revise the read when a visual cue and the spoken line drift.
- After changing spoken words or cue timing, regenerate the applicable scripts, cues, scene lists, and chapters. Check the downstream timestamps and identify recordings affected by the changed lines.
- In the reference film, `python main.py export --beats` refreshes narration artifacts, `python main.py list` and `python main.py chapters` show the timeline, and `python main.py audio-check` checks recordings against cue windows. Confirm that these commands exist in the target project before using them.

## Keep the README ready to render

- Keep the rest of the README intact when refreshing render instructions. State which project directory to run the commands from.
- Put two fenced Bash blocks in the render section. Use one complete `manim` command per scene on its own line, in playback order, so the entire block or any individual line can be copied. Read the actual Python paths and Manim class names from the project's scene map and confirm they exist.
- Use the episode's render presets. PsiField defaults are 480p preview at 854 × 480 and 15 fps, and a 2K master at 2560 × 1440 and 30 fps. Include the frame rate explicitly in both blocks. Keep project-specific flags such as `--disable_caching` when the normal CLI uses them. These are the first lines of the two blocks for `electricity-psifield/`.

```bash
manim -ql --fps 15 -r 854,480 --disable_caching manim_scenes/scene_01_switch.py Scene01Switch
```

```bash
manim -qh --fps 30 -r 2560,1440 --disable_caching manim_scenes/scene_01_switch.py Scene01Switch
```

- Document the output folders and include a whole-film command if the project provides an assembled scene. A batch shortcut can accompany the explicit scene commands.
- Recheck both blocks after scene additions, renames, reordering, or preset changes. Compare the number and order of commands to the scene map and validate shell syntax with `bash -n`.

## Verify at the scale of the change

- For a single scene revision, preview the scene and inspect its entrance, key reveal, hold, and transition. For a full build or review, check every chapter's opening, evidence shot, and transition, along with continuity in the assembled timeline.
- Use the project's available model, narration, timing, and layout checks. In the reference film, `python main.py check` bundles these checks. Use `python main.py preview 01` or the equivalent for a representative render. Inspect frames or a clip from the actual output, especially when an overlay and moving geometry share the screen.
- Compare spoken numbers, plotted values, units, and captions with the source or model. Check whether a viewer could mistake a reconstructed path for direct footage or an experimental limit for a discovery.
- For a YouTube package, confirm PsiField credits and handle, timestamps from the final timing source, a readable thumbnail that matches the claim in the title, and linked sources and asset credits. Carry out full renders and publishing when the user requests those deliverables.
