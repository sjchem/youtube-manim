"""Project-wide settings for *Heat Transfer — How Heat Really Moves*.

Transport Phenomena, Part 02: the second collaboration between Data Alchemist
and eduX, for first-year chemical-engineering students (and anyone curious
about why a kettle scales up). Molecular motion → Fourier's law → convection
→ boundary layers, Prandtl and Nusselt → thermal resistance → heat exchangers.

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

PROJECT_TITLE = "Heat Transfer"
VIDEO_SUBTITLE = "How Heat Really Moves"
PROJECT_SLUG = "heat-transfer"
SERIES_LABEL = "Transport Phenomena"
EPISODE_LABEL = "Part 02"
CHANNEL = "Data Alchemist"
PARTNER = "eduX"
PROJECT_PART = f"{SERIES_LABEL} · {EPISODE_LABEL} — {CHANNEL} × {PARTNER}"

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

# Colour = quantity, fixed for the whole lesson (Episode 1's hues kept):
#   coral       -> heat: heat flux q'', heat flow Q̇, hot things (glow, arrows)
#   ice blue    -> cold things (cold fluid, cold wall); a hot→cold ramp in between
#   gold        -> velocity u and momentum (Episode 1); a boxed result
#   orange      -> temperature T and its gradient dT/dy (profiles, staircases)
#   periwinkle  -> material properties: k, α, ν, μ, molecules and atoms
#   amber       -> the deposit / fouling layer
#   teal        -> geometry: thickness, y, L, D, area
#   cyan        -> the dimensionless numbers Re, Pr, Nu; axes
#   purple      -> resistance R (thermal and electrical)
#   blue        -> pressure and pressure drop (Episode 1)
#   lime        -> concentration (Fick's law, Episode 3 teaser)
#   green       -> a valid check, a balance
#   red         -> a trap, a wrong guess
#   steel       -> metal walls and tubes; white -> the main equation; muted -> scaffolding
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

LIME = "#C3E88D"
AMBER = "#E0A84F"
LIQUID_FILL = "#3B6E8F"
HONEY_FILL = "#E0A84F"
WATER_FILL = "#4FA3E0"
WALL = "#8FA6B8"
WALL_DARK = "#4C6275"
DYE = ROSE

HOT = "#FF7A59"
COLD = "#7FC8FF"
TEMP = ORANGE
PROP = PERIWINKLE
FOUL = "#D9A05B"
RES = PURPLE
DIMLESS = CYAN
VEL = GOLD
FLUX = ORANGE
PRESSURE = BLUE
BAL = GREEN
VISC = PERIWINKLE
GEOM = TEAL
RE = CYAN
EDDY = PURPLE
HEAT = CORAL
CONC = LIME
RESULT = GOLD
BALANCED = GREEN
WARNING = RED
MISS = RED
ANCHOR = CYAN
ANGLE = ROSE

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

# YouTube chapter markers: (first scene, title) — the brief's ten chapters.
YOUTUBE_CHAPTERS: list[tuple[str, str]] = [
    ("01", "The engineering mystery"),
    ("02", "Theory meets practice"),
    ("03", "Understanding heat"),
    ("06", "Fourier's law"),
    ("09", "Conduction and convection"),
    ("11", "Boundary layers, Prandtl and Nusselt numbers"),
    ("14", "Thermal resistance"),
    ("16", "The mystery solved"),
    ("18", "Heat exchanger engineering"),
    ("20", "The grand connection"),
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

SEED = 20261216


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
