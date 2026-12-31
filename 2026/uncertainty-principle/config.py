"""Project-wide settings for *The Uncertainty Principle — The Hidden Geometry of Quantum Waves*.

A Class 11–12 / first-year college lesson in the *Visualized Mathematics*
series, the sequel to *Fourier Series*: one perfect wave, de Broglie's matter
waves, beats and wave packets, the Fourier trade-off, Heisenberg's
Δx·Δp ≥ ħ/2, the single slit, the measurement myth, everyday objects and the
two views of one quantum state.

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

PROJECT_TITLE = "The Uncertainty Principle"
VIDEO_SUBTITLE = "The Hidden Geometry of Quantum Waves"
PROJECT_PART = "Visualized Mathematics"
PROJECT_SLUG = "uncertainty-principle"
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

# Colour = quantity, fixed for the whole lesson:
#   white   #F4FAFF -> the wave itself, ψ: a sum of waves, the packet
#   teal            -> position x, Δx, the envelope (where the packet is)
#   gold            -> momentum p, wavenumber k, Δp, Δk, spectrum axes
#   purple          -> probability density |ψ|², detection dots and histograms
#   indigo → sky → amber → salmon -> component waves by wavenumber (low → high),
#                      the Fourier lesson's ramp, so spectrum bars keep their wave's colour
#   cyan            -> angles and directions (diffraction spread)
#   orange          -> light: the photon in the microscope story
#   green           -> a confirmed result (boxed), the ħ/2 floor, constructive reinforcement
#   red             -> a trap, a wrong prediction, a crossed-out suspect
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
PSI = WHITE
INDIGO = "#818CF8"
SKY = "#38BDF8"
AMBER = "#FBBF24"
SALMON = "#FB7185"
RAMP = (INDIGO, SKY, AMBER, SALMON)
X_COLOR = TEAL
P_COLOR = GOLD
K_COLOR = GOLD
PROB = PURPLE
PHOTON = ORANGE
ANGLE = CYAN
FLOOR = GREEN
MISS = RED
RESULT = GREEN
BALANCED = GREEN
WARNING = RED
UNIT = WHITE
LOW, MIDDLE, FAST = INDIGO, AMBER, SALMON


def wave_color(u: float) -> str:
    """Colour of a component wave by its place in the spectrum, u = 0 (lowest k) … 1 (highest k)."""
    from manim import interpolate_color, ManimColor
    u = min(max(float(u), 0.0), 1.0) * (len(RAMP) - 1)
    i = min(int(u), len(RAMP) - 2)
    return interpolate_color(ManimColor(RAMP[i]), ManimColor(RAMP[i + 1]), u - i).to_hex()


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
    ("01", "A secret hiding inside waves"),
    ("02", "A world built from waves"),
    ("03", "The problem with a perfect wave"),
    ("05", "Building a localized quantum wave"),
    ("08", "The unavoidable trade-off"),
    ("10", "Discovering Heisenberg's equation"),
    ("12", "Seeing uncertainty in a real experiment"),
    ("13", "Is uncertainty caused by observation?"),
    ("14", "Why don't we notice it in everyday life?"),
    ("15", "One wave, two realities"),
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

SEED = 20261218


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
