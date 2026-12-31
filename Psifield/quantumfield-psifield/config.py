"""Project-wide settings for *What Is a Quantum Field Made Of?* (PsiField documentary).

A general-audience documentary for PsiField (youtube.com/@PsiFieldPhysics).
Central question: keep asking what an apple is made of, and you reach quantum
fields. What are *they* made of? Answer (scene 17): as far as anyone knows,
nothing smaller; "made of" stops there. Scenes 18-19 then show why physicists
keep looking anyway.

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

from themes.psifield import (PSIFIELD_BACKGROUND, PSIFIELD_CYAN, PSIFIELD_CYAN_BRIGHT, PSIFIELD_GOLD,  # noqa: E402
                             PSIFIELD_INK_2, PSIFIELD_TAGLINE, PSIFIELD_WHITE, apply_psifield_theme,
                             psifield_backdrop)

import narration  # noqa: E402

PROJECT_TITLE = "What Is a Quantum Field Made Of?"
VIDEO_SUBTITLE = "One question, all the way down"
PROJECT_PART = "PsiField documentary"
PROJECT_SLUG = "quantumfield-psifield"
CENTRAL_QUESTION = "Everything is made of something. What is a quantum field made of?"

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

# A true 16-by-9 logical canvas, not only a 16:9 pixel aspect ratio.
manim_config.frame_width = FRAME_WIDTH
manim_config.frame_height = FRAME_HEIGHT

# PsiField palette. A colour always carries the same meaning across the film:
#   electron blue  -> the electron field and its ripples (electrons)
#   light yellow   -> the electromagnetic field, light, photons
#   teal           -> the magnetic part of the electromagnetic field
#   rose           -> quark fields, protons
#   orange         -> the gluon field and heat (energy that is not a ripple of light)
#   purple         -> the Higgs field, the model field of empty space, speculative ideas
#   coral          -> antimatter (the positron)
#   apple red      -> the apple (a thing, not a meaning)
#   gold           -> brand accents: rules, nodes, Psi notes
#   white          -> the main equation or central object; titles; hottest part of a ripple
#   green          -> a confirmed answer; red -> a misconception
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
E_FIELD = PHOTON
B_FIELD = TEAL
QUARK = ROSE
GLUON = ORANGE
HIGGS = PURPLE
POSITRON = CORAL
NEUTRON = "#9FB0C4"
STATE = CYAN
ENERGY = GOLD
RESULT = GREEN
VALID = GREEN
WARNING = RED
ANGLE = ROSE

# Materials of the 3D props (not meanings: just things).
APPLE = "#E23B45"
LEAF = "#5FBF6A"
STEM = "#9A6B43"
STEEL = "#8FA6B8"
MAGNET_N = "#E4574F"
MAGNET_S = "#4E86E0"
COLD = "#4FA3FF"
WARM = "#FF8A3D"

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
    ("01", "What is an apple made of?"),
    ("03", "What is a field?"),
    ("06", "Ripples that come in lumps"),
    ("09", "Why matter feels solid"),
    ("11", "Particle families, one universe"),
    ("15", "The restless vacuum"),
    ("17", "What is a field made of?"),
    ("20", "Back to the apple"),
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

SEED = 20261224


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
