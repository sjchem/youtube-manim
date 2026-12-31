"""Project-wide settings for *The Electron That Left Too Early* (PsiField documentary).

A general-audience documentary for PsiField (youtube.com/@PsiFieldPhysics). It
opens on the Moon: dust that seems to float after sunset, charged by light that
knocks electrons out of the grains. The central question, why doesn't the
electron have to wait?, runs through Hertz's spark, three broken promises,
Einstein's reckless idea and Millikan's ten stubborn years. It is answered in
scene 12: light arrives in photons, and one photon pays the whole price at once.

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

PROJECT_TITLE = "The Electron That Left Too Early"
VIDEO_SUBTITLE = "What light is really made of"
PROJECT_PART = "PsiField documentary"
PROJECT_SLUG = "photoelectriceffect-psifield"
CENTRAL_QUESTION = "The faintest light can free an electron at once. Why doesn't it have to wait?"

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
#   electron cyan  -> electrons, always
#   rainbow        -> light is drawn in its own colour (red, green, violet)
#   pale violet    -> ultraviolet and faint violet light
#   coral          -> the price of leaving (the work function)
#   green          -> the energy an electron keeps: its speed
#   rose           -> the wave picture of light, and what it promises
#   orange         -> voltage: the hill that electrons climb
#   teal           -> machines and measurement: meters, detectors, data
#   gold           -> brand accents, Hertz's sparks, a result
#   warm gray      -> Moon dust and rock
#   white          -> titles, essential labels
#   red            -> a broken promise or a misconception (red *light* is always a beam)
#   muted / gray   -> scaffolding: glass, wires, axes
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

PERIWINKLE = "#8FA8FF"

ELECTRON = "#7FE3FF"
PRICE = CORAL
KINETIC = GREEN
VOLTS = ORANGE
CURRENT = TEAL
WAVE = ROSE
UV = "#C3AEFF"
MEASURE = TEAL
ENERGY = GOLD
RESULT = GOLD
VALID = GREEN
WARNING = RED
ANGLE = ROSE
STATE = CYAN

# Materials of the 3D props (not meanings: just things).
STEEL = "#8FA6B8"
ICE_BLUE = "#BFE7FF"
BRASS = "#D8AC63"
CAESIUM = "#D9BE7A"
SODIUM = "#C3CCD6"
POTASSIUM = "#A9B4D6"
LITHIUM = "#D9D3CC"
PLATINUM = "#AEB9C6"
DUST = "#E4D8C2"
ROCK = "#A39C92"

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
    ("01", "The dust that wouldn't fall"),
    ("03", "The price of leaving"),
    ("05", "What a wave would do"),
    ("06", "Three broken promises"),
    ("09", "The reckless idea"),
    ("12", "Why it didn't wait"),
    ("14", "So what is light?"),
    ("16", "The last clock"),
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

SEED = 20261230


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
