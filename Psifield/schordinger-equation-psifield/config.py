"""Project-wide settings for *The Sun Shouldn't Shine* (PsiField documentary).

A general-audience documentary for PsiField (youtube.com/@PsiFieldPhysics) about
Schrödinger's equation. It opens inside a Sun that, by the physics of 1925, should
be dark. Something gets through the wall between its protons: a glowing corkscrew,
the electron's (and the proton's) wave. The film builds that wave, shows why its
equation needs an *i*, asks what is actually waving, and then uses the answer to
switch the Sun back on.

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

PROJECT_TITLE = "The Sun Shouldn't Shine"
VIDEO_SUBTITLE = "What is actually waving?"
PROJECT_PART = "PsiField documentary"
PROJECT_SLUG = "schordinger-equation-psifield"
CENTRAL_QUESTION = "Something gets through the wall that keeps the Sun dark. It is a wave. A wave of what?"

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
#   cyan           -> the wave's up-and-down part (and electrons)
#   violet         -> its sideways part: the i direction
#   gold           -> chance: where the electron may be found; landed dots; sunlight
#   red            -> the push between protons: a hill or a wall
#   orange         -> protons
#   white          -> titles, essential labels, a whole wave at its brightest
#   muted / gray   -> scaffolding: axes, glass, plates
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

WAVE = CYAN
SIDE = "#A97BFF"         # the i direction
CHANCE = "#FFC857"
WALL = "#FF5A55"
PROTON = "#FF9552"
ELECTRON = "#9BE8FF"
LAND = "#FF7A6B"
HYDROGEN_RED = "#FF3B30"
MEASURE = TEAL
ENERGY = GOLD
RESULT = GOLD
VALID = GREEN
WARNING = RED
ANGLE = SIDE
STATE = CYAN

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
    ("01", "The Sun shouldn't shine"),
    ("03", "Two things that can't exist"),
    ("05", "One line in the snow"),
    ("07", "Why is there an i?"),
    ("09", "The atom, rebuilt"),
    ("10", "What is actually waving?"),
    ("13", "Switching on the Sun"),
    ("15", "The part nobody knows"),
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

SEED = 20270101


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
