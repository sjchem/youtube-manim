"""Project-wide settings for *Thermodynamics — How Energy Actually Moves* (Part 1).

A Class 11 chemistry lesson (NCERT "Thermodynamics": system and surroundings,
internal energy, heat and work, the first law, expansion work, isothermal,
insulated and free expansion) in the *Visual Chemistry* series:
a warming bicycle pump, a lifting piston and a gas rushing into a vacuum
become one story told by one rule, ΔU = q + w.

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

PROJECT_TITLE = "Thermodynamics"
VIDEO_SUBTITLE = "How Energy Actually Moves"
PROJECT_PART = "Thermodynamics · Part 1"
PROJECT_SLUG = "thermodynamics-1"
SERIES_LABEL = "Visual Chemistry"
CENTRAL_QUESTION = "Where does the energy go, and how do we keep score?"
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
#   teal       -> the system boundary (a glowing dashed outline)
#   muted      -> the surroundings, scaffolding: axes, grids, guide lines
#   orange     -> heat q (energy crossing because of a temperature difference)
#   blue       -> work w (energy crossing through a moving boundary)
#   gold       -> internal energy U and its change ΔU (the account balance)
#   periwinkle -> the external pressure p_ext (weights, the atmosphere, sand)
#   cyan       -> volume V and ΔV
#   ice → hot  -> molecules coloured by speed / temperature (slow blue, fast coral)
#   purple     -> matter crossing a boundary (steam)
#   bronze     -> insulation;  coral glow -> the hot reservoir
#   green      -> a balanced account, a confirmed boxed result
#   red        -> a trap, a wrong prediction, a broken law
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

BOUNDARY = TEAL
ANGLE = ROSE
SURROUND = MUTED
HEAT = ORANGE
WORK = BLUE
U_COLOR = GOLD
PEXT = PERIWINKLE
VOLUME = CYAN
MATTER = PURPLE
INSULATION = "#C08A4E"
HOT = "#FF5A3C"
ICE = "#7FD4FF"
WARM_GAS = "#FFD08A"
VACUUM = "#020B16"
GLASS = "#9FD3F2"
SAND = "#E9C46A"
LOAD = "#5B6B7A"
WATER = "#3A8DDE"
MOUNTAIN = "#4FA88A"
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


def temp_color(t: float, cold: float = 200.0, hot: float = 380.0) -> str:
    """Colour of a temperature: ice blue (cold) → pale (room) → hot coral."""
    from manim import ManimColor, interpolate_color

    f = min(max((t - cold) / (hot - cold), 0.0), 1.0)
    if f < 0.55:
        return interpolate_color(ManimColor(ICE), ManimColor(WARM_GAS), f / 0.55).to_hex()
    return interpolate_color(ManimColor(WARM_GAS), ManimColor(HOT), (f - 0.55) / 0.45).to_hex()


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
    ("01", "The pump that gets hot"),
    ("02", "First, draw a boundary"),
    ("04", "What energy is hiding inside?"),
    ("06", "Heat and work move energy"),
    ("08", "The first law: ΔU = q + w"),
    ("09", "The destination, not the journey"),
    ("10", "How a gas pushes the outside world"),
    ("11", "One heavy load or many grains of sand?"),
    ("12", "Where does the work come from?"),
    ("13", "Expansion without work"),
    ("14", "What the first law can, and cannot, tell us"),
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
