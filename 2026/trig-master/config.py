"""Project-wide settings for *Trigonometry — The Complete Master Class*.

The master class joins the two published parts of *Visual Trigonometry*
(Part 1: from triangles to waves; Part 2: from inverse functions to Euler's
formula) into one lesson, and adds the Class 11–12 chapters the two parts
skipped: radian worked examples, allied angles, the other four graphs,
principal values, general solutions, identities at work, a sin x + b cos x,
solving a triangle and beats.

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

PROJECT_TITLE = "Trigonometry — The Complete Master Class"
VIDEO_SUBTITLE = "From Triangles to Euler's Formula"
PROJECT_PART = "Visualized Mathematics — Master Class"
PROJECT_SLUG = "trigonometry-master-class"
SERIES_LABEL = "Visualized Mathematics"
EPISODE_LABEL = "Master Class"

FONT_FAMILY = "Lato"
TITLE_FONT = "Lato"

FRAME_WIDTH = 16
FRAME_HEIGHT = 9
SAFE_WIDTH = 14.2
SAFE_HEIGHT = 7.6

# A true 16-by-9 logical canvas, not only a 16:9 pixel aspect ratio.
manim_config.frame_width = FRAME_WIDTH
manim_config.frame_height = FRAME_HEIGHT

# Oceanic palette. A colour carries the same meaning for the whole lesson
# (kept from the published two-part course):
#   cyan    -> sine, the vertical coordinate y, cosecant (sine's mirror)
#   green   -> cosine, the horizontal coordinate x, secant (cosine's mirror)
#   orange  -> tangent and cotangent, slopes
#   gold    -> the angle theta, the moving point; a confirmed result (boxed)
#   white   -> hypotenuse / radius, the main equation
#   purple  -> phase, a second turn (beta), reflections and "reverse" moves
#   red     -> a trap, a wrong prediction, an undefined value
#   muted   -> scaffolding: axes, grids, guide lines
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
ORANGE = "#FF9F43"
RED = "#FF6B6B"
PURPLE = "#B69CFF"
ROSE = "#F78FB3"
GRAY = "#78909C"
PERIWINKLE = "#8FA8FF"
CORAL = "#FF7A59"
GRID = "#2C5A7A"

SIN = CYAN
COS = GREEN
TAN = ORANGE
ANGLE = GOLD
POINT = GOLD
HYP = WHITE
PHASE = PURPLE
RESULT = GOLD
BALANCED = GREEN
WARNING = RED
X_COLOR = GREEN
Y_COLOR = CYAN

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

# YouTube chapter markers: (first scene, title).
YOUTUBE_CHAPTERS: list[tuple[str, str]] = [
    ("01", "One turn writes a wave"),
    ("02", "Angles, degrees and radians"),
    ("04", "Coordinates and Pythagoras"),
    ("05", "Sine, cosine and tangent"),
    ("06", "All six trigonometric functions"),
    ("07", "Exact values: 0°, 30°, 45°, 60°, 90°"),
    ("08", "The unit circle"),
    ("09", "Signs in every quadrant and allied angles"),
    ("10", "Graphs of sine and cosine"),
    ("11", "Graphs of tan, cot, sec and cosec"),
    ("12", "Amplitude, period, phase and shift"),
    ("13", "Inverse trigonometric functions"),
    ("14", "Principal values (Class 12)"),
    ("15", "General solutions of trigonometric equations"),
    ("16", "Identities from one picture"),
    ("17", "Identities at work: sin 15°, tan 15°, sin 3x"),
    ("18", "Maximum of a sin x + b cos x"),
    ("19", "Law of sines and law of cosines"),
    ("20", "Solving a triangle step by step"),
    ("21", "Trigonometry becomes sound"),
    ("22", "Beats and sum-to-product"),
    ("23", "Fourier: waves inside waves"),
    ("24", "Euler's formula"),
    ("25", "The whole picture"),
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

SEED = 20261207


def _restore_arc_defaults() -> None:
    """Undo the theme's pinned white Arc stroke so Circle(color=...) keeps its colour."""
    from manim import AnnotationDot, Arc

    Arc.set_default()
    AnnotationDot.set_default()


def apply_project_theme(scene, bubbles: bool = False) -> None:
    """Apply the local Oceanic Next theme and optional subtle bubbles."""
    apply_oceanic_next_theme(scene)
    _restore_arc_defaults()
    from manim import Text

    Text.set_default(font=FONT_FAMILY)
    scene.camera.background_color = BG
    if bubbles:
        scene.add(oceanic_bubbles())
