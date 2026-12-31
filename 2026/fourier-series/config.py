"""Project-wide settings for *Fourier Series — How Simple Waves Build a Complex World*.

A first-year college (and curious Class 12) lesson in the *Visualized
Mathematics* series, after complex numbers and Taylor series:
a sound mystery, a clock and its shadow, superposition, the frequency-lock
machine (rotating frame + averaging), orthogonality and the two Fourier
equations, the square wave and the Gibbs overshoot, drawing with clocks and
frequency layers, heat in a ring, pictures and wave packets.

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

PROJECT_TITLE = "Fourier Series"
VIDEO_SUBTITLE = "How Simple Waves Build a Complex World"
PROJECT_PART = "Visualized Mathematics"
PROJECT_SLUG = "fourier-series"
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

# Colour = quantity, fixed for the whole lesson (the brief's frequency colour system):
#   white   #F4FAFF -> the pattern itself: the sum, the sound, the rebuilt drawing
#   indigo  #818CF8 -> the 1× clock / slow (low-frequency) layer
#   cyan    #38BDF8 -> the 2× clock (absent from the sound) / lower-middle
#   gold    #FBBF24 -> the 3× clock / middle layer
#   coral   #FB7185 -> the 5× clock / fast (high-frequency) layer
#   teal            -> the rotating camera (the frame that turns)
#   green           -> the average, the survivor, a coefficient read off; a boxed result
#   rose            -> angles and phase (the starting angle)
#   red             -> a mismatch, an overshoot, a trap
#   hot / ice       -> temperature (scene 14): 100 °C ember, 0 °C ice
#   muted           -> scaffolding: axes, grids, guide lines, ticks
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

SUM = WHITE
INDIGO = "#818CF8"
SKY = "#38BDF8"
AMBER = "#FBBF24"
SALMON = "#FB7185"
H1, H2, H3, H5 = INDIGO, SKY, AMBER, SALMON
HARMONIC = {1: H1, 2: H2, 3: H3, 4: "#A3E635", 5: H5}
LOW, MIDDLE, FAST = INDIGO, AMBER, SALMON
CAMERA = TEAL
AVERAGE = GREEN
ANGLE = ROSE
MISS = RED
HOT = "#FF5A3C"
ICE = "#7FD4FF"
RESULT = GREEN
BALANCED = GREEN
WARNING = RED
UNIT = WHITE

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


def harmonic_color(n: int) -> str:
    """Colour of a clock or a harmonic by its speed |n| (the brief's ramp: indigo → cyan → gold → coral)."""
    n = abs(int(n))
    if n in HARMONIC:
        return HARMONIC[n]
    return LOW if n <= 3 else (MIDDLE if n <= 15 else FAST)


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
    ("01", "The sound mystery"),
    ("03", "Simple waves, complex patterns"),
    ("05", "The frequency lock machine"),
    ("08", "The hidden geometry"),
    ("10", "Making the impossible: square waves and Gibbs"),
    ("12", "Drawing with invisible clocks"),
    ("14", "One idea across worlds: heat, pictures, particles"),
    ("16", "The final revelation"),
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

SEED = 20261217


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
