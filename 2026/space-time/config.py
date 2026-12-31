"""Project-wide settings for *How Does Matter Actually Curve Spacetime?*

The film keeps the channel's visual contract: a true 16-by-9 logical canvas,
the Oceanic palette in which a colour always means the same thing, and one
large phone-readable type scale.

Scene lengths are not typed here. They are derived from the narration
(``narration.py``): each beat lasts as long as its words take to say at the
narrator's pace, plus a stated visual hold, so the script and the picture can
never drift apart. ``python -m utils.timing_audit`` checks that every scene
lands exactly on its derived length.

Importing this module also makes the repository root importable, so the shared
``themes`` package works from inside this sub-folder.
"""

from __future__ import annotations

import sys
from pathlib import Path

from manim import config as manim_config

PROJECT_ROOT = Path(__file__).resolve().parent
REPO_ROOT = PROJECT_ROOT.parents[1]

for _path in (str(PROJECT_ROOT), str(REPO_ROOT)):
    if _path not in sys.path:
        sys.path.insert(0, _path)

from themes.oceanic_next import apply_oceanic_next_theme, oceanic_bubbles  # noqa: E402

import narration  # noqa: E402

PROJECT_TITLE = "How Does Matter Actually Curve Spacetime?"
VIDEO_SUBTITLE = "From Newton's gravity to Einstein's geometric universe"
PROJECT_PART = "Visualized Physics — documentary special"
PROJECT_SLUG = "space-time"
SERIES_LABEL = "Visualized Physics"

FONT_FAMILY = "Lato"  # Installed locally; open, clear letterforms at small sizes.
TITLE_FONT = "Lato"

FRAME_WIDTH = 16
FRAME_HEIGHT = 9
# Show a guard band around the authored 16×9 composition, consistently at every resolution.
VIEW_SCALE = 1.08
SAFE_WIDTH = 14.2
SAFE_HEIGHT = 7.6

# A true 16-by-9 logical canvas, not only a 16:9 pixel aspect ratio.
manim_config.frame_width = FRAME_WIDTH
manim_config.frame_height = FRAME_HEIGHT

# Oceanic palette. A colour always carries the same meaning across the film:
#   cyan / blue   -> geometry: spacetime lattices, grids, geodesics, flat rules, the far-away clock
#   white         -> the main equation or the central object
#   gold          -> light: photons, light rays, light cones, starlight
#   amber         -> Newton's picture: gravitational force arrows
#   coral         -> matter and energy: the source side of the field equations, T_{mu nu}
#   purple        -> time slowed deep in gravity, extremes (horizons, singularities), the quantum frontier
#   teal          -> measurement: rulers, accelerometers, detectors, the metric's local kit
#   green         -> a confirmed result, agreement with observation, a conservation law
#   red / orange  -> a misconception, a contradiction, a breakdown or a warning
#   muted / gray  -> scaffolding: axes, guides, labels of secondary things
BG = "#041A2F"
PANEL = "#0A2540"
PANEL_2 = "#0D2B4A"
WHITE = "#F4FAFF"
MUTED = "#A7BCCB"
CYAN = "#8ED4FF"
BLUE = "#42C6FF"
TEAL = "#4FE0C8"
GREEN = "#78D98B"
GOLD = "#FFD166"
AMBER = "#FFB347"
ORANGE = "#FF9F43"
RED = "#FF6B6B"
PURPLE = "#B69CFF"
VIOLET = "#8A6CFF"
ROSE = "#F78FB3"
GRAY = "#78909C"
CORAL = "#FF7A59"
GRID = "#2C5A7A"
VOID = "#020812"           # the shadow of a black hole: darker than the background

SPACETIME = CYAN           # lattices, grids, geodesics
GEOMETRY = CYAN            # the left side of the field equations
LIGHT = GOLD               # photons, rays, light cones
FORCE = AMBER              # Newtonian force arrows
HOT = AMBER                # glowing gas
MATTER = CORAL             # matter and energy, T_{mu nu}
ENERGY = CORAL
HORIZON = PURPLE           # horizons, singularities, the extreme
QUANTUM = PURPLE           # the quantum frontier
MEASURE = TEAL             # rulers, accelerometers, detectors
FAR_CLOCK = CYAN
NEAR_CLOCK = PURPLE        # the clock deep in gravity
RESULT = GOLD
VALID = GREEN
WARNING = RED

STAR_CORE = "#FFF2C7"
STAR_SURFACE = "#FFC857"
NEUTRON = "#BFE7FF"
EARTH_BLUE = "#3D8BFD"
EARTH_GREEN = "#5BBF7A"
STEEL = "#8FA6B8"
METAL = "#B8C4CC"
SKIN = "#E7B98F"

FONT: dict[str, int] = {
    "hero": 76,
    "title": 60,
    "section": 50,
    "body": 42,
    "label": 38,
    "small": 34,
    # 30 is the smallest authored size for anything a viewer must actually read.
    "tiny": 30,
}

TIMING: dict[str, float] = {
    "quick": 0.45,
    "normal": 0.85,
    "slow": 1.4,
    "hold": 1.0,
    "transition": narration.TRANSITION,
    "title_hold": 3.0,
    "title_fade": 0.7,
}

# Each scene lands on exactly this many seconds, derived from its narration.
#   python -m utils.timing_audit       (animation lands on time)
#   python -m utils.narration_audit    (every beat can be spoken in its window)
SCENE_DURATIONS: dict[str, float] = dict(narration.DURATIONS)

# Seven story chapters, aligned to public scene boundaries.
YOUTUBE_CHAPTERS = [
    ("01", "Why does anything fall?"),
    ("04", "Einstein's falling laboratory"),
    ("07", "Clocks reveal gravity"),
    ("11", "What curved spacetime means"),
    ("15", "How matter enters the story"),
    ("19", "Testing the geometry"),
    ("23", "What remains unknown"),
]
ACTS = list(YOUTUBE_CHAPTERS)

RENDER: dict[str, object] = {
    "preview_quality": "l",
    "youtube_quality": "k",
    "fps": 30,
    "preview_fps": 15,
    "preview_resolution": "854,480",
    "resolution": "3840,2160",
}

SEED = 20261204

IMAGES = PROJECT_ROOT / "assets" / "images"


def _restore_arc_defaults() -> None:
    """Undo the one theme adjustment that would repaint every circle white.

    ``manim_themes`` pins ``Arc.set_default(stroke_color=WHITE)``. Because
    ``Circle`` forwards its ``color=`` down to ``Arc``, the pinned stroke wins
    and ``Circle(color=BLUE)`` would render with a white outline, erasing
    colour-as-meaning, so the defaults are reset here and every stroke colour
    is stated at the point of use.
    """
    from manim import AnnotationDot, Arc

    Arc.set_default()
    AnnotationDot.set_default()


def apply_project_theme(scene, bubbles: bool = False) -> None:
    """Apply the local Oceanic Next theme and optional subtle bubbles."""
    # Reapply the authored canvas to the actual camera, even when a render
    # entry point or an earlier import supplied a smaller logical frame.
    manim_config.frame_width = FRAME_WIDTH
    manim_config.frame_height = FRAME_HEIGHT
    scene.camera.frame_width = FRAME_WIDTH * VIEW_SCALE
    scene.camera.frame_height = FRAME_HEIGHT * VIEW_SCALE
    scene.camera.resize_frame_shape()
    apply_oceanic_next_theme(scene)
    _restore_arc_defaults()
    from manim import Text

    Text.set_default(font=FONT_FAMILY)
    scene.camera.background_color = BG
    if bubbles:
        scene.add(oceanic_bubbles())
