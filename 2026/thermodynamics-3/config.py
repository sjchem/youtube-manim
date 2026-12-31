"""Project-wide settings for *Why Nature Chooses a Direction* (Thermodynamics, Part 3).

A Class 11 chemistry lesson (NCERT "Thermodynamics": spontaneity, entropy and
the second law, the third law, Gibbs energy, ΔG and equilibrium) in the
*Visual Chemistry* series: a shattered glass and a cooling coffee obey the
first law in both directions, so something else picks the direction — the
number of ways the particles can be arranged.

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

PROJECT_TITLE = "Why Nature Chooses a Direction"
VIDEO_SUBTITLE = "Entropy · The Second & Third Laws · Gibbs Energy"
PROJECT_PART = "Thermodynamics · Part 3"
PROJECT_SLUG = "thermodynamics-3"
SERIES_LABEL = "Visual Chemistry"
CENTRAL_QUESTION = "Why does nature only run one way?"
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

# Colour = quantity, fixed for the whole lesson (Parts 1–2 keep their hues):
#   orange     -> heat q (energy crossing because of a temperature difference)
#   gold       -> internal energy U (recap only); counts of arrangements Ω, probability bars
#   rose       -> enthalpy H and ΔH
#   purple     -> entropy S, ΔS of the system, and the term TΔS
#   blue       -> ΔS of the surroundings (the room, the freezer, the air)
#   teal       -> Gibbs energy G and ΔG
#   ice → hot  -> temperature (cold ice blue, room pale, hot coral)
#   molecules  -> the four named molecules: coral, gold, cyan, green;
#                 a crowd of gas molecules is cyan; reactant A cyan, product B coral
#   glass      -> pale blue glass, walls, partitions
#   green      -> a confirmed boxed result; a total that obeys the second law
#   red        -> a trap, a forbidden change (total entropy below zero)
#   muted      -> scaffolding: axes, grids, guide lines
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
ENTHALPY = ROSE
ENTROPY = PURPLE
SURR = BLUE
GIBBS = TEAL
COUNT = GOLD
MOL_A = CYAN
MOL_B = CORAL
GAS = CYAN
LILAC = "#D9C8FF"
COFFEE = "#6B3E26"
MUG = "#E8E2D0"
DIAMOND = "#BFF3FF"
GRAPHITE = "#56606B"
MOLECULE_COLORS = (CORAL, GOLD, CYAN, GREEN)
ATOM_C = "#9AA7B3"
ATOM_O = CORAL
ATOM_H = "#EEF4F8"
ATOM_CL = "#7BE495"
ION_NA = GOLD
ION_CL = "#7BE495"
METAL = "#C9D6DF"
FOAM = "#E8E2D0"
FLAME = "#FFB347"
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

# YouTube chapter markers: (first scene, title) — the brief's eleven chapters.
YOUTUBE_CHAPTERS: list[tuple[str, str]] = [
    ("01", "The film that runs backwards"),
    ("02", "Why energy alone can't predict nature"),
    ("03", "Entropy is about probability"),
    ("06", "What entropy actually measures"),
    ("08", "The second law"),
    ("09", "Why heat flows from hot to cold"),
    ("10", "The third law: absolute zero"),
    ("11", "Gibbs energy: two tendencies"),
    ("12", "Temperature changes nature's decision"),
    ("14", "Why reactions stop changing"),
    ("15", "Possible is not fast"),
    ("16", "The three laws and the arrow of time"),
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

SEED = 20261219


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
