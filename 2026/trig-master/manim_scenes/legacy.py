"""The published course's drawing helpers, re-timed by narration beats.

The seventeen scenes of the two published *Visual Trigonometry* videos keep
their animation code. What changed is *when* things happen. In the published
cut, one pace factor stretched a whole chapter to fit its voice clip, so the
picture only met the voice at the chapter boundaries. In the master class each
scene is split into blocks by ``mark(scene, i)`` calls, one per narration beat
in ``narration.py``:

* ``mark(scene, i)`` holds until beat ``i`` begins (and refuses to run late);
* every ``paced_play`` / ``narration_wait`` inside the block is scaled so the
  block's authored motion fills exactly its beat's window.

The authored length of each block (its ``run_time`` values at pace 1) is
measured once without rendering by ``python -m utils.legacy_measure`` and
stored in ``utils/legacy_blocks.json`` with a hash of the scene file. A stale
or missing entry is re-measured automatically the next time the scene runs.

Plays are never slowed by more than ``PLAY_CAP``; any extra window time goes
to the block's ``narration_wait`` holds (a gentle "breathing" pulse of the
focus object), so long explanations do not turn the motion into slow motion.
"""

from __future__ import annotations

import hashlib
import inspect
import json
import os
import subprocess
import sys
from collections.abc import Sequence
from pathlib import Path

import numpy as np
from manim import *

import config as cfg
import manim_scenes.common as common
from narration import SCRIPT

MEASURE_ENV = "TRIG_LEGACY_MEASURE"
BLOCKS_FILE = cfg.PROJECT_ROOT / "utils" / "legacy_blocks.json"
PLAY_CAP = 2.2      # a play may run at most this many times its authored length
MIN_FACTOR = 0.55   # below this a block would rush; the measurer warns


def measuring() -> bool:
    return os.environ.get(MEASURE_ENV) == "1"


def file_hash(path: str | Path) -> str:
    return hashlib.sha1(Path(path).read_bytes()).hexdigest()[:16]


def load_blocks() -> dict:
    if BLOCKS_FILE.is_file():
        return json.loads(BLOCKS_FILE.read_text())
    return {}


class _Clock:
    """Per-scene block bookkeeping."""

    def __init__(self, key: str, started: float, path: str) -> None:
        self.key = key
        self.started = started
        self.path = path
        self.block = -1
        self.plays_left = 0.0
        self.waits_left = 0.0
        self.record: list[list[float]] = []
        self.blocks: list[list[float]] = []
        self.factors: list[tuple[float, float]] = []


def _ensure_blocks(key: str, path: str) -> list[list[float]]:
    digest = file_hash(path)
    entry = load_blocks().get(key)
    if not entry or entry.get("sha") != digest:
        subprocess.run([sys.executable, "-m", "utils.legacy_measure", key], cwd=cfg.PROJECT_ROOT, check=True,
                       env={**os.environ, MEASURE_ENV: "0"})
        entry = load_blocks().get(key)
        if not entry or entry.get("sha") != digest:
            raise RuntimeError(f"Scene {key}: legacy block measurement failed")
    blocks = entry["blocks"]
    beats = len(SCRIPT[key])
    if len(blocks) != beats:
        raise ValueError(f"Scene {key}: {len(blocks)} mark() blocks but {beats} narration beats")
    return blocks


def begin_scene(scene: Scene, scene_key: str) -> float:
    """Theme, background and voiceover (shared with new scenes); start block 0."""
    started, _ = common.start(scene, scene_key)
    path = inspect.stack()[1].filename
    clock = _Clock(scene_key, started, path)
    if not measuring():
        clock.blocks = _ensure_blocks(scene_key, path)
    scene._legacy = clock
    mark(scene, 0)
    return started


def mark(scene: Scene, index: int) -> None:
    """Narration beat ``index`` starts here."""
    clock: _Clock = scene._legacy
    if index != clock.block + 1:
        raise ValueError(f"Scene {clock.key}: mark({index}) after block {clock.block}")
    if measuring():
        clock.block = index
        clock.record.append([0.0, 0.0])
        return
    if index > 0:
        _fill(scene)
        common.beat(scene, clock.started, index)
    clock.block = index
    clock.plays_left, clock.waits_left = clock.blocks[index]
    window = common.beat_time(scene, index + 1) - common.beat_time(scene, index)
    total = clock.plays_left + clock.waits_left
    clock.factors.append((window, total))


def _allocate(scene: Scene, authored: float, is_wait: bool) -> float:
    clock: _Clock = scene._legacy
    if measuring():
        clock.record[-1][1 if is_wait else 0] += authored
        return authored
    fps = float(scene.camera.frame_rate)
    end = common.beat_time(scene, clock.block + 1)
    remaining = end - (float(scene.time) - clock.started) - 1.0 / fps
    plays, waits = clock.plays_left, clock.waits_left
    total = plays + waits
    factor = remaining / total if total > 1e-9 else 1.0
    play_factor = wait_factor = factor
    if factor > PLAY_CAP:
        # Motion never crawls: extra time goes to the block's holds, or, if the
        # block has none, to a breathing hold before the next beat (``_fill``).
        play_factor = PLAY_CAP
        if waits > 1e-6:
            wait_factor = (remaining - PLAY_CAP * plays) / waits
    if is_wait:
        clock.waits_left = max(waits - authored, 0.0)
        seconds = authored * wait_factor
    else:
        clock.plays_left = max(plays - authored, 0.0)
        seconds = authored * play_factor
    return max(seconds, 1.05 / fps)


def paced_play(scene: Scene, *animations: Animation, **kwargs) -> None:
    kwargs["run_time"] = _allocate(scene, float(kwargs.get("run_time", 1.0)), False)
    scene.play(*animations, **kwargs)


def narration_wait(scene: Scene, seconds: float = 1.0) -> None:
    """Keep the current visual gently alive while narration continues."""
    _breathe(scene, _allocate(scene, seconds, True))


def _fill(scene: Scene) -> None:
    """Breathe through whatever is left of the current beat's window."""
    clock: _Clock = scene._legacy
    fps = float(scene.camera.frame_rate)
    left = common.beat_time(scene, clock.block + 1) - (float(scene.time) - clock.started) - 1.0 / fps
    if left > 0.4:
        _breathe(scene, left)


def _breathe(scene: Scene, duration: float) -> None:
    focus = None
    for candidate in reversed(scene.mobjects):
        if getattr(candidate, "_is_project_background", False):
            continue
        if candidate.width < 0.2 or candidate.height < 0.08:
            continue
        if candidate.get_family_updaters():
            continue
        focus = candidate
        break
    if focus is None or duration < 0.35:
        scene.wait(duration)
        return
    scene.play(focus.animate.scale(1.012), run_time=duration, rate_func=there_and_back)


def end_scene(scene: Scene, started_at: float, target_seconds: float, *, fade_background: bool = False) -> None:
    """Close on the derived frame boundary, fading everything but the background."""
    clock: _Clock = scene._legacy
    if measuring():
        scene._legacy_record = clock.record
        return
    beats = len(SCRIPT[clock.key])
    if clock.block != beats - 1:
        raise ValueError(f"Scene {clock.key}: ended in block {clock.block}, narration has {beats} beats")
    scene._legacy_factors = clock.factors
    _fill(scene)
    common.end_scene(scene, started_at, target_seconds)


# ----------------------------------------------------------------------------
# Drawing helpers of the published course (unchanged look)
# ----------------------------------------------------------------------------


def cinematic_background(show_bubbles: bool = True) -> VGroup:
    return common.cinematic_background(show_bubbles)


def add_cinematic_background(scene: Scene, show_bubbles: bool = True) -> VGroup:
    return common.add_background(scene)


def outlined_text(text: str, font_size: int, color: str = cfg.WHITE, weight=SEMIBOLD) -> Text:
    result = Text(text, font_size=font_size, color=color, weight=weight)
    result.set_stroke(cfg.BG, width=4, opacity=0.95, background=True)
    return result


def section_tag(number: str, text: str, color: str = cfg.GOLD) -> VGroup:
    """Small corner label that opens a chapter (no chapter-number badge)."""
    label = outlined_text(text.upper(), cfg.FONT["tiny"], cfg.WHITE, BOLD)
    rule = Line(ORIGIN, RIGHT * 0.72, color=cfg.CYAN, stroke_width=4)
    tag = VGroup(rule, label).arrange(RIGHT, buff=0.16)
    if tag.width > 13.6:
        tag.scale_to_fit_width(13.6)
    tag.to_corner(UL, buff=0.26)
    return tag


def title_card(title: str, subtitle: str | None = None, color: str = cfg.GOLD) -> VGroup:
    heading = outlined_text(title, cfg.FONT["title"], color, BOLD)
    rule = Line(LEFT * min(heading.width * 0.48, 5.7), RIGHT * min(heading.width * 0.48, 5.7), color=cfg.CYAN,
                stroke_width=4)
    group = VGroup(heading, rule).arrange(DOWN, buff=0.2)
    if subtitle:
        sub = outlined_text(subtitle, cfg.FONT["body"], cfg.WHITE)
        if sub.width > cfg.SAFE_WIDTH - 0.5:
            sub.scale_to_fit_width(cfg.SAFE_WIDTH - 0.5)
        group.add(sub)
        group.arrange(DOWN, buff=0.2)
    return group


def eq(latex: str, color: str = cfg.WHITE, font_size: int | None = None) -> MathTex:
    result = MathTex(latex, color=color, font_size=font_size or cfg.FONT["section"])
    result.set_stroke(cfg.BG, width=3, opacity=0.92, background=True)
    return result


def equation_card(latex: str, color: str = cfg.WHITE, font_size: int | None = None) -> VGroup:
    formula = eq(latex, color, font_size)
    box = RoundedRectangle(
        width=formula.width + 0.8,
        height=formula.height + 0.48,
        corner_radius=0.16,
        stroke_color=color,
        stroke_opacity=0.55,
        fill_color=cfg.PANEL,
        fill_opacity=0.88,
    )
    halo = box.copy().set_stroke(color, width=12, opacity=0.07)
    return VGroup(halo, box, formula)


def bottom_caption(text: str, color: str = cfg.GOLD) -> Text:
    caption = outlined_text(text, cfg.FONT["body"], color, BOLD)
    if caption.width > cfg.SAFE_WIDTH - 0.5:
        caption.scale_to_fit_width(cfg.SAFE_WIDTH - 0.5)
    return caption.to_edge(DOWN, buff=0.28)


def glow_dot(point: Sequence[float], color: str = cfg.GOLD, radius: float = 0.09) -> VGroup:
    layers = VGroup()
    for size, opacity in ((0.26, 0.05), (0.19, 0.09), (0.14, 0.15)):
        layers.add(Circle(radius=size, color=color, stroke_width=0, fill_color=color, fill_opacity=opacity).move_to(point))
    layers.add(Dot(point, radius=radius, color=color))
    return layers


def glow_line(start: Sequence[float], end: Sequence[float], color: str, width: float = 5) -> VGroup:
    return VGroup(
        Line(start, end, color=color, stroke_width=width * 3.2, stroke_opacity=0.1),
        Line(start, end, color=color, stroke_width=width),
    )


def glow_curve(curve: VMobject, color: str = cfg.CYAN) -> VGroup:
    return VGroup(curve.copy().set_stroke(color, width=18, opacity=0.1), curve)


def ferris_wheel(center: Sequence[float], radius: float = 2.0, spokes: int = 12) -> VGroup:
    center_array = np.array(center, dtype=float)
    rim = Circle(radius=radius, color=cfg.CYAN, stroke_width=5).move_to(center_array)
    hub = glow_dot(center_array, cfg.WHITE, 0.07)
    spoke_group = VGroup()
    for theta in np.linspace(0, TAU, spokes, endpoint=False):
        endpoint = center_array + radius * np.array([np.cos(theta), np.sin(theta), 0])
        spoke_group.add(Line(center_array, endpoint, color=cfg.GRAY, stroke_width=2, stroke_opacity=0.65))
    supports = VGroup(
        Line(center_array, center_array + np.array([-1.3, -3.0, 0]), color=cfg.MUTED, stroke_width=6),
        Line(center_array, center_array + np.array([1.3, -3.0, 0]), color=cfg.MUTED, stroke_width=6),
        Line(center_array + np.array([-1.65, -3.0, 0]), center_array + np.array([1.65, -3.0, 0]), color=cfg.MUTED,
             stroke_width=6),
    )
    return VGroup(supports, spoke_group, rim, hub)


def coordinate_axes(x_length: float = 6.8, y_length: float = 4.0) -> Axes:
    return Axes(
        x_range=[0, TAU + 0.25, PI / 2],
        y_range=[-1.25, 1.25, 1],
        x_length=x_length,
        y_length=y_length,
        tips=False,
        axis_config={"color": cfg.MUTED, "stroke_width": 2.4, "include_ticks": True},
    )


def quarter_turn_labels(axes: Axes) -> VGroup:
    labels = VGroup()
    for x, latex in ((0, "0"), (PI / 2, r"\frac{\pi}{2}"), (PI, r"\pi"), (3 * PI / 2, r"\frac{3\pi}{2}"), (TAU, r"2\pi")):
        item = eq(latex, cfg.MUTED, cfg.FONT["tiny"])
        item.next_to(axes.c2p(x, 0), DOWN, buff=0.14)
        labels.add(item)
    return labels


def speaker_icon(center: Sequence[float], scale: float = 1.0) -> VGroup:
    center_array = np.array(center, dtype=float)
    body = RoundedRectangle(width=1.25, height=2.5, corner_radius=0.14, color=cfg.MUTED, fill_color=cfg.PANEL,
                            fill_opacity=0.9)
    cone = Polygon([-0.25, -0.58, 0], [0.45, -1.02, 0], [0.45, 1.02, 0], [-0.25, 0.58, 0], color=cfg.CYAN,
                   fill_color=cfg.CYAN, fill_opacity=0.25)
    coil = Line([-0.42, -0.56, 0], [-0.42, 0.56, 0], color=cfg.GOLD, stroke_width=8)
    return VGroup(body, cone, coil).scale(scale).move_to(center_array)


def color_formula_parts(formula: MathTex) -> MathTex:
    """Apply the film's semantic colors to common symbols when present."""
    formula.set_color_by_tex("sin", cfg.CYAN)
    formula.set_color_by_tex("cos", cfg.GREEN)
    formula.set_color_by_tex("tan", cfg.ORANGE)
    formula.set_color_by_tex("theta", cfg.GOLD)
    return formula
