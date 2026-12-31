"""Project-wide settings for *Coordinate Geometry, Part 1: How Equations Become Shapes*.

A Class 11 lesson (NCERT Mathematics, *Straight Lines* and the circle section of
*Conic Sections*) in the *Visualized Mathematics* series: an equation is a rule
that every point must pass. Addresses, loci, distance, slope, the forms of a
line, lines that meet, the shortest path, circles, hidden circles, tangents,
three circles that find an earthquake, and a cone that opens Part 2.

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

PROJECT_TITLE = "Coordinate Geometry"
VIDEO_SUBTITLE = "How Equations Become Shapes"
PROJECT_PART = "Visualized Mathematics · Part 1"
PROJECT_SLUG = "coordinate-geometry-1"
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

# Colour = quantity, fixed for the whole lesson (the brief's palette, on the channel's ocean ground):
#   blue    #42C6FF -> a line, its slope m, and every x (across) amount: run, Δx, h
#   green           -> every y (up) amount: rise, Δy, k
#   gold            -> a circle, its radius r, the distance formula's d, the intercept c, a boxed result
#   magenta         -> crossing points and special points (midpoint, tangent point, epicentre)
#   orange          -> a second line, and the shortest distance d from a point to a line
#   periwinkle      -> angles and right-angle marks
#   white           -> equations and essential labels
#   red             -> a trap, a wrong prediction, "no solution"
#   muted           -> scaffolding: grid, axes, guide lines, points that fail the rule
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
LINE = BLUE
XC = BLUE
YC = GREEN
CIRC = GOLD
SPECIAL = MAGENTA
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

# YouTube chapter markers: (first scene, title) — the brief's eleven chapters.
YOUTUBE_CHAPTERS: list[tuple[str, str]] = [
    ("01", "Every equation hides a shape"),
    ("02", "Giving space an address"),
    ("04", "Measuring space: distance and midpoint"),
    ("06", "Slope: the geometry of direction"),
    ("08", "Building the equation of a line"),
    ("10", "When lines meet"),
    ("12", "The shortest path to a line"),
    ("13", "The circle: one simple rule"),
    ("15", "Moving and decoding circles"),
    ("18", "When a line meets a circle"),
    ("20", "Robots, earthquakes and a cone"),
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

SEED = 20261225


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
