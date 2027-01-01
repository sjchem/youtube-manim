"""Project-wide settings for *The Schrödinger Equation: Why Size Makes Colour*.

A lesson for Class 11–12 and first-year college in the *Visualized Physics*
series: five bottles of one material glow in five colours, and one equation
explains why. It builds the Schrödinger equation from "bending is energy",
reads it on a landscape, traps the wave in a box, squeezes the box, and then
uses the same line for the atom, for time and for tunnelling.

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

PROJECT_TITLE = "The Schrödinger Equation"
VIDEO_SUBTITLE = "Why Size Makes Colour"
PROJECT_PART = "Quantum Mechanics"
PROJECT_SLUG = "schordinger-equation"
SERIES_LABEL = "Visualized Physics"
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

# Colour = quantity, fixed for the whole lesson:
#   its own colour -> light (sch_models.colour)
#   ice blue  -> the electron and its wave ψ
#   green     -> bending: energy of motion
#   orange    -> the landscape: potential energy, floors and walls it cannot climb
#   gold      -> total energy, the allowed steps; a boxed result
#   rose      -> |ψ|², the chance of finding the electron
#   teal      -> the box and its length L
#   purple    -> i, the second direction in which the wave turns
#   red       -> a trap, a miss (red *light* is always a glow or a wave)
#   white     -> equations, essential labels
#   muted     -> scaffolding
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

ELECTRON = "#8FE3FF"
BEND = GREEN
LAND = ORANGE
TOTAL = GOLD
CHANCE = ROSE
WALL = TEAL
TURN = PURPLE
CADMIUM = "#C9D3DE"
SELENIUM = "#E09A4F"
UV = "#A98BFF"
HYDROGEN_RED = "#FF5A5A"
RESULT = GOLD
ANGLE = PERIWINKLE
WARNING = RED
XC = BLUE
YC = TEAL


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

# YouTube chapter markers: (first scene, title).
YOUTUBE_CHAPTERS: list[tuple[str, str]] = [
    ("01", "Same material, different colour"),
    ("03", "An electron is a wave"),
    ("04", "Bending is energy"),
    ("05", "Building the Schrödinger equation"),
    ("06", "How to read it"),
    ("07", "What is psi? The Born rule"),
    ("08", "Particle in a box"),
    ("10", "Your turn: a one-nanometre box"),
    ("11", "Why a cricket ball doesn't do this"),
    ("12", "The answer: size makes colour"),
    ("13", "Real quantum dots"),
    ("15", "Hydrogen and its orbitals"),
    ("17", "Why is there an i?"),
    ("18", "Quantum tunnelling"),
    ("19", "Read the whole line"),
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

SEED = 20261231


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
