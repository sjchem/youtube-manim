"""Project-wide settings for *What Is the Higgs Boson, Really?* (PsiField documentary).

A general-audience documentary for PsiField (youtube.com/@PsiFieldPhysics),
remade from the earlier 37-minute higgs-boson film. The thread is a switch
hidden in empty space: flip it and every atom in you comes apart. The central
question, what is the Higgs boson, really?, is answered in scene 13: it is a
ripple in the one field that is always on, and the proof that the field exists.

Scene lengths are not typed here. They are derived from the narration
(``narration.py``): each beat lasts as long as its words take to say at the
narrator's pace, plus a stated visual hold. ``python -m utils.timing_audit``
checks that every scene lands exactly on its derived length.

Importing this module also makes the repository root importable, so the shared
``themes`` package works from inside this sub-folder.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

from manim import config as manim_config

PROJECT_ROOT = Path(__file__).resolve().parent
REPO_ROOT = PROJECT_ROOT.parents[1]

for _path in (str(PROJECT_ROOT), str(REPO_ROOT)):
    if _path not in sys.path:
        sys.path.insert(0, _path)

from themes.psifield import (PSIFIELD_BACKGROUND, PSIFIELD_CYAN, PSIFIELD_CYAN_BRIGHT, PSIFIELD_GOLD,  # noqa: E402
                             PSIFIELD_INK_2, PSIFIELD_TAGLINE, PSIFIELD_WHITE, apply_psifield_theme,
                             psifield_backdrop)

import narration  # noqa: E402

PROJECT_TITLE = "What Is the Higgs Boson, Really?"
VIDEO_SUBTITLE = "The switch in empty space"
PROJECT_PART = "PsiField documentary"
PROJECT_SLUG = "higgsboson-psifield"
CENTRAL_QUESTION = "What is the Higgs boson, really, and what does it have to do with you?"

CHANNEL = "PsiField"
CHANNEL_HANDLE = "@PsiFieldPhysics"
CHANNEL_URL = "https://www.youtube.com/@PsiFieldPhysics"
TAGLINE = PSIFIELD_TAGLINE

IMAGES = PROJECT_ROOT / "assets" / "images"
LOGO = IMAGES / "psifield_logo_round.png"   # the user's artwork, copied from the skill's assets/

FONT_FAMILY = "Lato"
TITLE_FONT = "Lato"

FRAME_WIDTH = 16
FRAME_HEIGHT = 9
# Show a guard band around the authored 16×9 composition, consistently at every resolution.
VIEW_SCALE = 1.08
SAFE_WIDTH = 14.2
SAFE_HEIGHT = 7.6

# Parallel audits get a private media folder (see main.run_checks).
if os.environ.get("PSIFIELD_MEDIA_DIR"):
    manim_config.media_dir = os.environ["PSIFIELD_MEDIA_DIR"]

# A true 16-by-9 logical canvas, not only a 16:9 pixel aspect ratio.
manim_config.frame_width = FRAME_WIDTH
manim_config.frame_height = FRAME_HEIGHT

# PsiField palette. A colour always carries the same meaning across the film:
#   purple         -> the Higgs field and the Higgs boson (the hero)
#   electron blue  -> electrons, muons, taus; other fields that rest at zero
#   light yellow   -> light, photons, the electric force
#   coral          -> the weak force and its messengers W and Z
#   rose           -> quarks, protons
#   orange         -> gluons and the trapped energy inside a proton; heat
#   teal           -> machines and measurement: the collider, detectors, data
#   gold           -> brand accents and the ball that marks where the field sits
#   white          -> the main equation or central object; titles; hottest part of a ripple
#   green          -> a confirmed result; red -> a misconception or a broken equation
#   muted / gray   -> scaffolding: grids, guides, neutrons
BG = PSIFIELD_BACKGROUND
PANEL = PSIFIELD_INK_2
PANEL_2 = "#17223A"
WHITE = PSIFIELD_WHITE
MUTED = "#9FB0C4"
CYAN = PSIFIELD_CYAN
BLUE = PSIFIELD_CYAN_BRIGHT
TEAL = "#4FE0C8"
GREEN = "#78D98B"
GOLD = PSIFIELD_GOLD
ORANGE = "#FF9F43"
RED = "#FF6B6B"
PURPLE = "#B69CFF"
ROSE = "#F78FB3"
GRAY = "#78909C"
CORAL = "#FF7A59"
GRID = "#24425E"

ELECTRON = "#5EC8F2"
PHOTON = "#FFD54A"
QUARK = ROSE
GLUON = ORANGE
HIGGS = PURPLE
HIGGS_DEEP = "#5B3FD6"
WEAK = CORAL
MEASURE = TEAL
NEUTRON = "#9FB0C4"
PERSON = "#BFE3FF"
STATE = CYAN
ENERGY = GOLD
RESULT = GREEN
VALID = GREEN
WARNING = RED
ANGLE = ROSE

# Materials of the 3D props (not meanings: just things).
STEEL = "#8FA6B8"
BOWLING = "#3C55B8"
WOOD = "#D8B48A"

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
    ("01", "The switch in empty space"),
    ("03", "What is mass?"),
    ("05", "The field that is always on"),
    ("08", "Why is it switched on?"),
    ("10", "Hitting empty space"),
    ("13", "What the Higgs boson really is"),
    ("15", "What nobody knows yet"),
    ("16", "Leave it on"),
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

SEED = 20261228


def _restore_arc_defaults() -> None:
    """Undo the base palette's pinned white Arc stroke so Circle(color=...) keeps its colour."""
    from manim import AnnotationDot, Arc

    Arc.set_default()
    AnnotationDot.set_default()


def apply_project_theme(scene, backdrop: bool = False) -> None:
    """Apply the PsiField theme: base mobject defaults and the ink ground."""
    # Reapply the authored canvas to the actual camera, even when a render
    # entry point or an earlier import supplied a smaller logical frame.
    manim_config.frame_width = FRAME_WIDTH
    manim_config.frame_height = FRAME_HEIGHT
    scene.camera.frame_width = FRAME_WIDTH * VIEW_SCALE
    scene.camera.frame_height = FRAME_HEIGHT * VIEW_SCALE
    scene.camera.resize_frame_shape()
    apply_psifield_theme(scene)
    _restore_arc_defaults()
    from manim import Text

    Text.set_default(font=FONT_FAMILY)
    scene.camera.background_color = BG
    if backdrop:
        scene.add(psifield_backdrop())
