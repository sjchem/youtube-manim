"""Project-wide settings for *Coordinate Geometry, Part 2: One Cone, Four Incredible Curves*.

A Class 11 lesson (NCERT Mathematics, *Conic Sections*) in the *Visualized
Mathematics* series: four curves cut from one cone, one focus–directrix rule,
one number e, the balls that join the two pictures, the equations of the
parabola, ellipse and hyperbola, one equation for all of them, and the same
curves in dishes, orbits and sound.

Scene lengths are not typed here. They are derived from the narration
(``narration.py``): each beat lasts as long as its words take to say at the
narrator's pace, plus a stated visual hold. ``python -m utils.timing_audit``
checks that every scene lands exactly on its derived length.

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

PROJECT_TITLE = "Conic Sections"
VIDEO_SUBTITLE = "One Cone, Four Incredible Curves"
PROJECT_PART = "Coordinate Geometry · Part 2"
PROJECT_SLUG = "coordinate-geometry-2"
SERIES_LABEL = "Visualized Mathematics"
CHANNEL = "Data Alchemist"

FONT_FAMILY = "Lato"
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

# Colour = meaning, fixed for the whole lesson (the brief's conic colours, on the channel's ocean ground):
#   gold      -> a circle; a boxed result
#   cyan      -> an ellipse
#   green     -> a parabola
#   magenta   -> a hyperbola
#   orange    -> a focus, and the distance to it
#   pale blue -> the directrix, and the distance to it (always dashed when it is the line)
#   rose      -> the second focus, and the distance to it
#   blue      -> x (across) and the half-length a
#   teal      -> y (up) and the half-height b
#   periwinkle-> angles, right-angle marks
#   white     -> equations, the point P, essential labels
#   red       -> a trap
#   muted     -> scaffolding: cone, glass, grid, axes
# The knob e takes the colour of the curve it makes (conic_props.hue).
BG = "#041A2F"
PANEL = "#0A2540"
PANEL_2 = "#0D2B4A"
WHITE = "#F4FAFF"
MUTED = "#A7BCCB"
CYAN = "#42D9EB"
BLUE = "#42C6FF"
TEAL = "#4FE0C8"
GREEN = "#78D98B"
GOLD = "#F8CE59"
ORANGE = "#FF9F43"
RED = "#FF6B6B"
PURPLE = "#B79AFF"
ROSE = "#F78FB3"
GRAY = "#78909C"
PERIWINKLE = "#8FA8FF"
CORAL = "#FF7A59"
GRID = "#2C5A7A"

MAGENTA = "#E879F9"
CIRC = GOLD
ELLI = CYAN
PARA = GREEN
HYPE = MAGENTA
FOCUS = ORANGE
FOCUS2 = ROSE
DIRECTRIX = "#A9C3E8"
STEEL_BLUE = "#5F7D98"
LINE = BLUE
XC = BLUE
YC = TEAL
SPECIAL = WHITE
LINE2 = ORANGE
SHORT = ORANGE
ANGLE = PERIWINKLE
MISS = RED
RESULT = GOLD
BALANCED = GREEN
WARNING = RED
UNIT = WHITE
SKY = "#38BDF8"


# Names the shared common.py expects (physics lessons); same hues here.
POSITION = TEAL
VELOCITY = GOLD
MOMENTUM = GOLD
ACCEL = ORANGE
TANGENTIAL = BLUE
FORCE = GREEN
TORQUE = PURPLE
OMEGA = CYAN
ANG_MOMENTUM = ROSE
MASS = PERIWINKLE
INERTIA = PERIWINKLE
ENERGY = CORAL
COM_GLOW = "#FFE9A8"
Z_COLOR = PURPLE
STEEL = "#8FA6B8"
DISC_BODY = "#3E7CA6"
DISC_STRIPE = "#9FD3F2"
RING_BODY = "#E0A26A"
WOOD = "#9A6A44"
WOOD_DARK = "#5E3E27"
ICE_BLUE = "#BFE7FF"
BALL = "#FF8A5B"
SKIN = "#F2C29B"
SUIT = "#5E7CE2"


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
SCENE_DURATIONS: dict[str, float] = dict(narration.DURATIONS)

# YouTube chapter markers: (first scene, title) — the brief's ten chapters.
YOUTUBE_CHAPTERS: list[tuple[str, str]] = [
    ("01", "Four curves hiding in one cone"),
    ("02", "Slicing a cone"),
    ("05", "The hidden rule: focus, directrix, eccentricity"),
    ("07", "Dandelin's ball: why the cone knows the rule"),
    ("09", "The parabola: a perfect balance"),
    ("12", "The ellipse: two pins and a string"),
    ("16", "The hyperbola: the geometry of difference"),
    ("20", "One equation behind the whole family"),
    ("22", "Orbits and sound: conics in nature"),
    ("24", "One family of curves"),
]

RENDER: dict[str, object] = {
    "preview_quality": "l",
    "youtube_quality": "h",
    "fps": 30,
    "preview_fps": 15,
    "preview_resolution": "854,480",
    "resolution": "1920,1080",
    "master_resolution": "2560,1440",
}

SEED = 20261226


def _restore_arc_defaults() -> None:
    """Undo the theme's pinned white Arc stroke so Circle(color=...) keeps its colour."""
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
