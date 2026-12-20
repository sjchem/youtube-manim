"""PsiField channel theme (youtube.com/@PsiFieldPhysics).

The look comes from the channel's own art (logo and banner, December 2026):
a near-black ink ground (#0D111C, the logo's own background), bundles of
thin cyan wave strands at the frame edges, a faint blueprint grid, and gold
nodes on dashed orbits. Wordmark white, tagline cyan.

It is deliberately unlike the Data Alchemist look (Oceanic deep navy
#041A2F with bubbles): never mix the two.

Mobject defaults still come from the Oceanic Next iTerm palette, so the
shared toolkit renders as before (and the "theme whitens Circle strokes"
pitfall still applies: reset Arc defaults after applying). Only the ground
and the backdrop are PsiField's own.
"""

from __future__ import annotations

import numpy as np
import manim as m

from .base import THEMES, apply_dark_theme

# Brand palette, sampled from the logo and banner.
PSIFIELD_BACKGROUND = "#0D111C"   # ink: the logo's ground
PSIFIELD_INK_2 = "#121A28"        # raised panels, chip fills
PSIFIELD_CYAN = "#5EC8F2"         # glow cyan (Ψ outline, tagline)
PSIFIELD_CYAN_BRIGHT = "#7DE2FF"  # hottest highlights
PSIFIELD_STRAND = "#3A97C9"       # backdrop wave strands
PSIFIELD_GRID = "#1C3346"         # blueprint grid
PSIFIELD_GOLD = "#F2D085"         # nodes, inner line, Ψ notes
PSIFIELD_WHITE = "#F5FAFD"        # wordmark, titles
PSIFIELD_TAGLINE = "VISUALIZING QUANTUM & HIGH-ENERGY PHYSICS"

# Backdrop opacities: low enough that 30 pt text and dim 3D lines stay legible.
GRID_OPACITY = 0.2
STRAND_OPACITY = (0.10, 0.34)     # edge → middle strand of a bundle, at the frame edge
ACCENT_OPACITY = 0.28

# Strand bundles hug the left and right thirds; the centre stays clean.
_BUNDLES = (
    # x_from, x_to, centre_y, amplitude, wavenumber, phase
    (-8.9, -2.4, -0.4, 1.25, 1.05, 0.4),
    (2.4, 8.9, 0.45, 1.3, 0.95, 2.1),
)
_STRANDS = 13
_SAMPLES = 140


def apply_psifield_theme(scene: m.Scene) -> None:
    """Theme a scene for PsiField: Oceanic Next defaults, PsiField ink ground."""
    apply_dark_theme(scene, THEMES["oceanic_next"])
    scene.camera.background_color = PSIFIELD_BACKGROUND


def _taper(x: np.ndarray, x0: float, x1: float) -> np.ndarray:
    """1 at the outer edge of a bundle, easing to 0 toward the frame centre."""
    t = np.clip((x - x0) / (x1 - x0), 0.0, 1.0)
    if x0 > 0:          # right bundle: outer edge is x1
        t = 1.0 - t
    return np.sin(0.5 * np.pi * np.clip(1.15 - t, 0.0, 1.0)) ** 1.5


def _strand_points(bundle, i: int, phase: float) -> np.ndarray:
    x0, x1, cy, amp, k, ph = bundle
    x = np.linspace(x0, x1, _SAMPLES)
    s = i / (_STRANDS - 1) - 0.5                    # −0.5 … 0.5 across the ribbon
    envelope = _taper(x, x0, x1)
    y = cy + amp * envelope * (1.0 - 0.3 * abs(s)) * np.sin(k * x + ph + phase + 2.2 * s) + 0.9 * s * envelope
    return np.column_stack([x, y, np.zeros_like(x)])


def _strands(phase: float = 0.0) -> m.VGroup:
    group = m.VGroup()
    lo, hi = STRAND_OPACITY
    for bundle in _BUNDLES:
        for i in range(_STRANDS):
            weight = 1.0 - abs(i / (_STRANDS - 1) - 0.5) * 2.0       # inner strands brighter
            line = m.VMobject()
            line.set_points_smoothly(_strand_points(bundle, i, phase))
            peak = lo + (hi - lo) * weight
            ramp = [peak, peak, 0.6 * peak, 0.15 * peak, 0.0, 0.0]   # fades out toward the frame centre
            if bundle[0] > 0:
                ramp = ramp[::-1]
            line.set_stroke([PSIFIELD_STRAND] * len(ramp), width=1.0 + 0.6 * weight, opacity=ramp)
            # CE draws a stroke gradient along sheen_direction (default UL): run it left to right.
            line.set_sheen_direction(m.RIGHT)
            line._psifield_strand = (bundle, i)
            group.add(line)
    return group


def _grid(step: float = 1.0) -> m.VGroup:
    grid = m.VGroup()
    for x in np.arange(-8.0, 8.01, step):
        grid.add(m.Line([x, -4.6, 0], [x, 4.6, 0]))
    for y in np.arange(-4.0, 4.01, step):
        grid.add(m.Line([-8.8, y, 0], [8.8, y, 0]))
    grid.set_stroke(PSIFIELD_GRID, width=0.8, opacity=GRID_OPACITY)
    return grid


def _accents() -> m.VGroup:
    """Gold nodes on a dashed orbit (top right) and a faint cyan ring (bottom left)."""
    orbit = m.DashedVMobject(
        m.Arc(radius=2.4, start_angle=0.55 * np.pi, angle=0.62 * np.pi, arc_center=[7.9, 5.3, 0]),
        num_dashes=26, dashed_ratio=0.45,
    ).set_stroke(PSIFIELD_GOLD, width=1.4, opacity=ACCENT_OPACITY)
    ring = m.Arc(radius=0.62, start_angle=0, angle=2 * np.pi, arc_center=[-6.9, -3.9, 0])
    ring.set_stroke(PSIFIELD_CYAN, width=1.2, opacity=ACCENT_OPACITY * 0.7).set_fill(opacity=0)
    nodes = m.VGroup()
    for point in ([6.05, 4.05, 0], [-7.35, 2.95, 0], [5.4, -3.85, 0]):
        halo = m.Dot(point, radius=0.13, color=PSIFIELD_GOLD).set_opacity(0.07)
        core = m.Dot(point, radius=0.045, color=PSIFIELD_GOLD).set_opacity(0.42)
        nodes.add(m.VGroup(halo, core))
    return m.VGroup(orbit, ring, nodes)


def psifield_backdrop(grid: bool = True, strands: bool = True, accents: bool = True) -> m.VGroup:
    """The PsiField backdrop layer, sized for a 16×9 canvas with an 8 % guard band.

    Static by default (cheap, audit-stable). See drift_psifield_backdrop for motion."""
    layer = m.VGroup()
    if grid:
        layer.add(_grid())
    if strands:
        layer.strands = _strands()
        layer.add(layer.strands)
    if accents:
        layer.add(_accents())
    layer._is_psifield_backdrop = True
    return layer


def drift_psifield_backdrop(layer: m.VGroup, speed: float = 0.12) -> m.VGroup:
    """Let the strands drift slowly (phase in radians per second). Use on title and
    closing cards or long 2D holds; leave the backdrop static under busy 3D stages."""
    strands = getattr(layer, "strands", None)
    if strands is None:
        return layer
    state = {"phase": 0.0}

    def _drift(group: m.VGroup, dt: float) -> None:
        state["phase"] += speed * dt
        for line in group:
            bundle, i = line._psifield_strand
            line.set_points_smoothly(_strand_points(bundle, i, state["phase"]))

    strands.add_updater(_drift)
    return layer
