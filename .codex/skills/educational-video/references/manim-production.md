# Manim production and review

## Work with the episode's existing tools

Check the project README, entry point, renderer, theme, source of model values, narration exporter, and asset locations first. Use the episode's installed Python environment. In the YouTube Manim workflow, common entry points include `main.py`, `manim_scenes/`, `utils/`, and a shared `themes/` directory. Some episodes use a projected 3D stage in an ordinary Manim CE scene. Reuse that stage when it fits instead of changing render engines for one shot.

Keep projection and physics state separate. Set driven variables first, advance the model next, and project last. This keeps a lifting partition, moving piston, or orbit marker synchronized with the particles or trail. If using a live depth-sorted stage, remember that the rendered order can change during an animation. Freeze objects and retire updaters at the appropriate transition, and check that a combined film does not carry old props into the next scene.

## Compose for the whole motion

- Establish the camera framing before adding captions. Inspect extremes of camera tilt, object travel, scale, and parallax. Use a clearly visible front/back relationship for rings, transparent shells, orbit paths, and grids. A prop intended to sit on a surface needs contact in projection throughout the move.
- Fix a crowded shot by giving the diagram and takeaway separate regions or separating them in time. Use measured spacing between boxes or objects, then reduce type within the project's font scale if useful. Keep room for fade shifts, pulse scales, outline strokes, and label changes as digits update. Inspect mathematical glyphs and superscripts at the preview size.
- When both labels occupy the same spot, retire the first before revealing the second. Use spaced captions or short leader lines when formula terms are closer than their descriptions. Keep the formula, corner, or endpoint identifiable without the caption covering it.
- Use native vector geometry for scalable diagrams, live rigs, arrows, and plots. Use original or appropriately sourced image assets when a photograph or texture helps. Verify the look at the intended resolution and check that the shot stays readable at phone size.

## Review and render

Use existing commands if they are available in the episode. Common project checks include a storyboard contact sheet, a layout audit with mid-animation samples and safe-area bounds, a cue/timing audit at preview and final frame rates, model and visual checks, and a timing-only construction of the complete film. A layout audit can miss a label that covers a non-text prop, a layering error, or a misleading comparison, so inspect the actual composition and critical motion too.

Example commands from the episode directory. Substitute the scene module and class from the episode. The combined command assumes the project exposes `FullVideo`.

```bash
# Layout and timing checks, if the episode provides these modules
python -m utils.layout_audit 01 --motion --safe-area
python -m utils.timing_audit 01 --fps 30

# Fast scene preview
python -m manim --disable_caching -ql --fps 15 -r 854,480 manim_scenes/scene_01_hook.py Scene01Hook

# Combined 1440p and 4K renders, choose the requested resolution
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/full_video.py FullVideo
python -m manim --disable_caching -qh --fps 30 -r 3840,2160 manim_scenes/full_video.py FullVideo
```

Start a visual review with key stills and a native render of the specific motion that changed. Use short scene or animation ranges for heavy shots. Verify rendered excerpts actually decode and cover the intended action. Call storyboard evidence, a timing-only build, a silent motion excerpt, and a full narrated export by their respective names. If publishing is requested, inspect the target branch and stage only the intended episode files according to the repository's rules for source assets and generated media.

## Document per-scene renders

Add a **2K renders by scene (2560 × 1440 at 30 fps)** section to each new Manim CE lesson's README. State that the commands run from the lesson directory and produce separate MP4s. List one complete command per scene in playback order, using its actual file path and scene class. Use the user's resolution or frame rate when specified.

```bash
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_01_hook.py Scene01Hook
python -m manim --disable_caching -qh --fps 30 -r 2560,1440 manim_scenes/scene_02_example.py Scene02Example
```

Check the list against the final scene entry points. Use a separate heading for any combined-film command.
