"""Project-wide settings for *What Is the Higgs Boson Really?*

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

PROJECT_TITLE = "What Is the Higgs Boson Really?"
VIDEO_SUBTITLE = "The mystery of the God particle"
PROJECT_PART = "Visualized Physics — documentary special"
PROJECT_SLUG = "higgs-boson"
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
#   purple / violet -> the Higgs field and the Higgs boson (the film's hero), the vacuum
#   cyan / blue     -> leptons (electrons, muons, tau), calm and stable states, grids
#   coral           -> quarks and ordinary matter (protons, neutrons, mass itself)
#   gold            -> light: photons, the photon field, energy released as light
#   amber           -> the weak force and its heavy carriers, W and Z
#   rose            -> the strong force: gluons and the energy that binds a proton
#   teal            -> measurement: detectors, tracks, histograms, the LHC machine
#   white           -> the main equation or the central object
#   green           -> a confirmed result, agreement with observation, a discovery
#   red / orange    -> a misconception, a broken symmetry in the equations, a warning
#   muted / gray    -> scaffolding: axes, guides, labels of secondary things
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
AMBER = "#FFB347"
ORANGE = "#FF9F43"
RED = "#FF6B6B"
PURPLE = "#B69CFF"
VIOLET = "#8A6CFF"
ROSE = "#F78FB3"
GRAY = "#78909C"
CORAL = "#FF7A59"
GRID = "#2C5A7A"
VOID = "#020812"

HIGGS = PURPLE             # the Higgs field sheet, the boson, the hat
HIGGS_DEEP = VIOLET
LEPTON = CYAN              # electron, muon, tau, neutrino
QUARK = CORAL              # quarks, protons, neutrons, matter
MATTER = CORAL
LIGHT = GOLD               # photons
WEAK = AMBER               # W and Z bosons, the weak force
STRONG = ROSE              # gluons, strong-force energy
MEASURE = TEAL             # detectors, tracks, data
ENERGY = GOLD
FORCE = AMBER              # push arrows in everyday mechanics
RESULT = GOLD
VALID = GREEN
WARNING = RED

STAR_CORE = "#FFF2C7"
STAR_SURFACE = "#FFC857"
EARTH_BLUE = "#3D8BFD"
EARTH_GREEN = "#5BBF7A"
STEEL = "#8FA6B8"
METAL = "#B8C4CC"
SKIN = "#E7B98F"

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

# The brief's fifteen chapters, aligned to public scene boundaries.
YOUTUBE_CHAPTERS = [
    ("01", "The mystery of the God particle"),
    ("02", "The day physics changed forever"),
    ("03", "What actually is mass?"),
    ("04", "The problem that puzzled physicists"),
    ("05", "An invisible field filling the universe"),
    ("07", "How particles acquire mass"),
    ("09", "Spontaneous symmetry breaking"),
    ("10", "The Mexican hat"),
    ("12", "When the universe acquired masses"),
    ("13", "What is the Higgs boson really?"),
    ("14", "The hunt at CERN"),
    ("17", "The greatest misconception"),
    ("19", "A universe without the Higgs"),
    ("20", "The mysteries the Higgs left behind"),
    ("22", "The structure of nothing"),
]
# The brief's five acts.
ACTS = [
    ("01", "Act I — The Discovery"),
    ("03", "Act II — The Scientific Mystery"),
    ("07", "Act III — The Hidden Mechanism"),
    ("14", "Act IV — The Revelation"),
    ("20", "Act V — Beyond the Higgs"),
]

RENDER: dict[str, object] = {
    "preview_quality": "l",
    "youtube_quality": "k",
    "fps": 30,
    "preview_fps": 15,
    "preview_resolution": "854,480",
    "resolution": "3840,2160",
}

SEED = 20261205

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
