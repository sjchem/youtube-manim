"""Project-wide settings for *Electrochemistry — How Electricity Transforms Matter* (Part 4).

A Class 12 chemistry lesson (NCERT Class 12 "Electrochemistry", 2.7:
electrolytic cells and electrolysis, quantitative aspects — Faraday's first
and second laws, products of electrolysis, with overpotential) in the *Visual
Chemistry* series: a copper coat grows on a key, and the lesson predicts its
mass from the current and the time alone.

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

PROJECT_TITLE = "Electrochemistry"
VIDEO_SUBTITLE = "How Electricity Transforms Matter"
PROJECT_PART = "Electrochemistry · Part 4"
PROJECT_SLUG = "electrochemistry-4"
SERIES_LABEL = "Visual Chemistry"
CENTRAL_QUESTION = "Two amperes for twenty minutes: how many grams of copper grow?"
NEXT_EPISODE = "Part 5 · Batteries, Fuel Cells and Corrosion"
PREVIOUS_EPISODE = "Part 3 · How Does Electricity Move Through Water?"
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

# Colour = quantity, fixed for the whole lesson (the brief's palette for particles,
# kept for all five electrochemistry episodes). Part 4 adds:
#   copper #B87333 -> copper metal and every deposited coat; silver, aluminium, sodium metals
#   pale gold-green -> chlorine gas; white -> hydrogen gas; salmon-red -> oxygen gas
#   rose           -> voltage (reversible 1.23 V, supply, operating voltage), as in Parts 1–3
#   orange         -> overpotential (the kinetic extra); coral -> the I R loss
#   gold           -> charge Q and the Faraday constant F (electrons are gold)
#   periwinkle     -> amount in moles (n_e, n_Cu); copper -> mass m
#   green          -> Faradaic efficiency's useful share; red -> charge lost to a side reaction
# Part 3 (kept):
#   green  #22C55E -> cations (Na⁺, K⁺, Li⁺, H₃O⁺), purple #A78BFA -> anions (Cl⁻, OH⁻, acetate)
#   sky    #7DD3FC -> water molecules; slate #94A3B8 -> neutral molecules (sugar, whole acid)
#   blue   #4F8EF7 -> conductance G and conductivity κ (the brief's #3B82F6, lifted for text)
#   amber  #F59E0B -> molar conductivity Λm and its limit Λm°
#   coral          -> resistance R and resistivity ρ
#   rose           -> the electric field E and the voltage V (kept from Parts 1–2)
#   teal           -> mobility u and drift speed
#   periwinkle     -> composition: degree of dissociation α and K_a
#   salmon         -> the travelling proton (the relay)
# Parts 1–2 (kept for the shared props):
#   gold  #FACC15  -> electrons, and the electrical work they carry
#   slate #94A3B8  -> zinc metal and zinc ions (ions smaller, with a water shell)
#   copper #B87333 -> copper metal (and the copper coat that grows)
#   blue  #3B82F6  -> copper(II) ions and the blue of their solution
#   purple #A78BFA -> anions in the salt bridge (nitrate)
#   green #22C55E  -> cations in the salt bridge (potassium); a confirmed boxed result
#   coral          -> oxidation (electrons lost) and the anode label
#   cyan           -> reduction (electrons gained) and the cathode label
#   rose           -> voltage, electrode potential E (kept from Part 1: the brief's amber
#                     #F59E0B is too close to the electrons' gold on screen)
#   white dashed   -> conventional current I (a bookkeeping arrow)
#   teal           -> Gibbs energy G and ΔG (as in Thermodynamics Part 3)
#   periwinkle     -> composition: the reaction quotient Q and the equilibrium constant K
#   pale steel     -> platinum and hydrogen (the reference electrode)
#   orange         -> heat
#   salmon / sky   -> + and − charge marks
#   red            -> a trap, a wrong prediction, a dead circuit
#   muted          -> scaffolding: axes, guide lines, notes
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

ELECTRON = "#FACC15"
ZINC = "#94A3B8"
ZINC_ION = "#A9B6C8"
COPPER = "#B87333"
COPPER_ION = "#3B82F6"
ANION = "#A78BFA"
CATION = "#22C55E"
SULFATE = "#C9D6DF"
WATER_O = "#7DD3FC"
WATER_H = "#EEF4F8"
OXIDATION = CORAL
REDUCTION = CYAN
VOLTAGE = ROSE
CURRENT = WHITE
GIBBS = TEAL
HEAT = ORANGE
WORK = ELECTRON
PLUS = "#FFB4A2"
MINUS = "#9AD0FF"
GLASS = "#9FD3F2"
LIQUID_ZN = "#9FB7C9"
LIQUID_CU = "#3B82F6"
WIRE = "#55687A"
BRIDGE = "#E8E2D0"
BULB = "#FFF3B0"
STEEL = "#8FA6B8"
SUPPLY = "#2B3B4C"
HOT = "#FF5A3C"
ICE = "#7FD4FF"
WARM_GAS = "#FFD08A"
SILVER = "#D8DEE6"
MAGNESIUM = "#C7CED6"
HYDROGEN = "#EEF4F8"
OXYGEN = "#FF8A8A"
RESULT = GREEN
QUOTIENT = PERIWINKLE
PLATINUM = "#C9D3DC"
ACID = "#CFE8F2"
HULL = "#5E6E7E"
IRON = "#8C6E5A"
BALANCED = GREEN
NEUTRAL = "#94A3B8"
SUGAR = NEUTRAL
CONDUCT = "#4F8EF7"
MOLAR = "#F59E0B"
RESIST = CORAL
FIELD = ROSE
MOBILITY = TEAL
ALPHA = PERIWINKLE
PROTON = "#FFB4A2"
HYDRONIUM = CATION
HYDROXIDE = ANION
SODIUM = CATION
CHLORIDE = ANION
CHLORINE = "#D9E36B"
ALUMINIUM = "#B9C4CF"
SODIUM_METAL = "#D7DCE2"
STEEL_KEY = "#7E8A94"
OVERPOT = ORANGE
OHMIC = CORAL
CHARGE = GOLD
MOLES = PERIWINKLE
MASS_C = COPPER
DENSITY = TEAL
LITHIUM = "#FB923C"            # orange: must read apart from K⁺ green in the race
POTASSIUM = CATION
CALCIUM = "#34D399"
ACETATE = "#C4B5FD"
WARNING = RED
UNIT = WHITE
ANGLE = ROSE
ENERGY = CORAL
LIQUID = LIQUID_CU
VOLUME = PURPLE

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

# YouTube chapter markers: (first scene, title) — the brief's thirteen chapters.
YOUTUBE_CHAPTERS: list[tuple[str, str]] = [
    ("01", "Turning electricity into matter"),
    ("02", "Reversing the direction of chemistry"),
    ("03", "Inside an electrolytic cell"),
    ("04", "Can we separate ordinary salt?"),
    ("05", "The hidden competition inside an electrolyte"),
    ("06", "How much energy does it take to split water?"),
    ("08", "Counting electrons"),
    ("09", "Faraday's first law"),
    ("10", "Same charge, different metals"),
    ("11", "Predicting deposited mass"),
    ("13", "How a metal surface actually grows"),
    ("14", "When reality deviates from the ideal"),
    ("15", "Electrolysis powers modern industry"),
    ("16", "The final scientific insight"),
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
