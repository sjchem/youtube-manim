"""Project-wide settings for *Taylor Series — The Formula That Predicts the Future*.

A Class 11–12 and first-year college lesson in the *Visualized Mathematics*
master-class series (after complex numbers): what one instant of motion
knows, building a curve by matching derivatives, the geometry of factorials,
Maclaurin and Taylor series of eˣ, sin and cos, the radius of convergence
set by hidden complex singularities, smooth-but-not-analytic functions,
thermal expansion and how AI optimizers learn.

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

PROJECT_TITLE = "Taylor Series"
VIDEO_SUBTITLE = "The Formula That Predicts the Future"
PROJECT_PART = "Visualized Mathematics — Master Class"
PROJECT_SLUG = "taylor-series"
SERIES_LABEL = "Visualized Mathematics"
EPISODE_LABEL = "Master Class"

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

# Colour = quantity, fixed for the whole lesson:
#   white   #F4FAFF -> the true function: the real orbit, the real curve
#   teal            -> layer 0: value, position (and P0)
#   gold            -> layer 1: slope, velocity (and P1, the tangent); a boxed result
#   orange          -> layer 2: bend, acceleration (and P2, the parabola)
#   purple          -> layer 3: jerk, the third derivative (and P3)
#   green           -> a higher-order approximation P_N; a valid check
#   cyan            -> the anchor instant a (where everything is known); the real axis
#   rose            -> factorials and orderings (the pieces of a square or cube)
#   red             -> a miss, a wall, a pole, a trap
#   coral           -> energy (the bond's potential well)
#   periwinkle      -> atoms
#   blue            -> the loss landscape
#   muted           -> scaffolding: grid, guide lines, ticks
# The prediction of order N takes the colour of its newest layer, so P1 is
# always the gold tangent and P2 the orange parabola, from the orbit to Newton.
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

TRUE = WHITE
LAYER = (TEAL, GOLD, ORANGE, PURPLE)
APPROX = GREEN
ANCHOR = CYAN
FACT = ROSE
MISS = RED
ATOM = PERIWINKLE
LOSS = BLUE
REAL = CYAN
IMAG = PURPLE
ZVEC = GOLD
WVEC = ORANGE
OUT = GREEN
ANGLE = ROSE
UNIT = WHITE
RESULT = GOLD
BALANCED = GREEN
WARNING = RED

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
ICE = "#BFE7FF"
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

# YouTube chapter markers: (first scene, title) — the brief's nine chapters.
YOUTUBE_CHAPTERS: list[tuple[str, str]] = [
    ("01", "Can mathematics predict the future?"),
    ("04", "How to build a curve from nothing"),
    ("07", "The hidden geometry of factorials"),
    ("10", "The universal language of functions"),
    ("13", "The invisible wall of mathematics"),
    ("17", "From vibrating atoms to artificial intelligence"),
    ("21", "How much of reality can we predict?"),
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

SEED = 20261213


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
