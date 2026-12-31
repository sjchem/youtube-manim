"""Project-wide settings for *What Is a Quantum Field Really?*

The film keeps the channel's visual contract: a true 16-by-9 logical canvas,
the Oceanic palette in which a colour always means the same thing, and one
large phone-readable type scale.

Scene lengths are not typed here. They are derived from the narration
(``narration.py``): each beat lasts as long as its words take to say at the
narrator's pace, plus a stated visual hold, so the script and the picture can
never drift apart. ``python -m utils.timing_audit`` checks that every scene
lands exactly on its derived length.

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

PROJECT_TITLE = "What Is a Quantum Field Really?"
VIDEO_SUBTITLE = "The Hidden Foundation of Reality"
PROJECT_PART = "Visualized Physics — documentary special"
PROJECT_SLUG = "quantum-field"
SERIES_LABEL = "Visualized Physics"

FONT_FAMILY = "Lato"  # Installed locally; open, clear letterforms at small sizes.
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

# Oceanic palette. A colour always carries the same meaning across the film:
#   purple        -> quantum fields, operators, abstraction, infinity and limits
#   blue / cyan   -> the electron and matter fields; normal, stable motion
#   gold          -> light: the photon and the electromagnetic (electric) field
#   teal          -> the magnetic field B (Chapter 2) and the gluon field
#   rose          -> antimatter: the positron
#   apricot       -> quarks;  magenta -> the Higgs field
#   coral         -> energy
#   green         -> a confirmed result, a conservation law, agreement with experiment
#   red / orange  -> a misconception, a contradiction, a failed or infinite prediction
#   white         -> the main equation or central object
#   muted / gray  -> scaffolding: grids, axes, guides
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
CORAL = "#FF7A59"
GRID = "#2C5A7A"
APRICOT = "#F2A36B"
MAGENTA = "#E58CF0"

FIELD = PURPLE           # a quantum field in general; operators; abstraction
INFINITY = PURPLE
ELECTRON = BLUE
MATTER = CYAN
PHOTON = GOLD
E_FIELD = GOLD
B_FIELD = TEAL
GLUON = TEAL
POSITRON = ROSE
QUARK = APRICOT
HIGGS = MAGENTA
ENERGY = CORAL
RESULT = GOLD
VALID = GREEN
WARNING = RED

# Colour charge (inside hadrons only) and materials of the 3D props.
COLOR_R, COLOR_G, COLOR_B = "#FF6B6B", "#78D98B", "#5AA9FF"
STEEL = "#8FA6B8"
GLASS = "#BFE7FF"
COPPER = "#D9895B"
SKIN = "#E7B98F"
METAL = "#B8C4CC"
CRYSTAL = "#9FD8FF"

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
#   python -m utils.timing_audit       (animation lands on time)
#   python -m utils.narration_audit    (every beat can be spoken in its window)
SCENE_DURATIONS: dict[str, float] = dict(narration.DURATIONS)

# The brief's thirteen chapters, as YouTube chapter markers: (first scene, title).
YOUTUBE_CHAPTERS: list[tuple[str, str]] = [('01', 'What is reality made of?'),
 ('02', 'The birth of field theory'),
 ('04', 'Why quantum mechanics was not enough'),
 ('06', 'When fields become quantum'),
 ('08', 'Particles are excitations of fields'),
 ('10', 'The invisible architecture of the universe'),
 ('12', 'Why empty space is not empty'),
 ('15', 'The entangled quantum vacuum'),
 ('17', 'Are particles observer-dependent?'),
 ('19', 'How quantum fields interact'),
 ('21', 'Taming infinity'),
 ('22', 'Simulating quantum reality and the origin of mass'),
 ('23', 'Is there something beneath quantum fields?')]

RENDER: dict[str, object] = {
    "preview_quality": "l",
    "youtube_quality": "h",
    "fps": 30,
    "preview_fps": 15,
    "preview_resolution": "854,480",
    "resolution": "1920,1080",
}

SEED = 20261129

IMAGES = PROJECT_ROOT / "assets" / "images"


def _restore_arc_defaults() -> None:
    """Undo the one theme adjustment that would repaint every circle white.

    ``manim_themes`` pins ``Arc.set_default(stroke_color=WHITE)``. Because
    ``Circle`` forwards its ``color=`` down to ``Arc``, the pinned stroke wins
    and ``Circle(color=BLUE)`` would render with a white outline, erasing
    colour-as-meaning, so the defaults are reset here and every stroke colour
    is stated at the point of use.
    """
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
