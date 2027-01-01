"""The one visual grammar the whole film speaks (PsiField look).

* the wave is cyan where it points up or down, and violet where it points sideways (the i direction);
* chance, landed dots and sunlight are gold; the push between protons is red; protons are orange;
* everything that glows is drawn by ``manim_scenes.light`` as added light with bloom.

Text is rare: a short chip at most, one at a time. The narration carries the
words; the picture carries the story. Scene files compose these pieces and the
props in ``manim_scenes.wave_props``, and choreograph them against the beats in
``narration.py``; a scene never types a number the model supplies.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
from types import SimpleNamespace

import numpy as np
from manim import *

import config as cfg
from manim_scenes.stage3d import (Ball, Block, Curve, Disc, Dots, Drum, Face, GlowDots, Grid, Halo, Hoop, Mesh, Param,
                                  Rod, Segment, Solid, Stage, Tag, Tube, Vector, _LiveMixin, _polished_parts, prism)
from narration import PACE, SCRIPT
from utils import math_utils as mu
from utils import physics_models as pm

# Manim CE 0.22's bezier_remap passes int32 split factors to
# _get_subdivision_matrix, whose n³ terms overflow once one curve is split into
# more than ~1290 pieces (a live 1400-sample curve primed from an empty group).
# The overflowed matrix would be cached and reused, so hand it Python ints.
import manim.utils.bezier as _bezier  # noqa: E402

if not getattr(_bezier._get_subdivision_matrix, "_python_ints", False):
    _ce_subdivision_matrix = _bezier._get_subdivision_matrix

    def _subdivision_matrix_python_ints(n_points: int, n_divisions: int):
        return _ce_subdivision_matrix(int(n_points), int(n_divisions))

    _subdivision_matrix_python_ints._python_ints = True
    _bezier._get_subdivision_matrix = _subdivision_matrix_python_ints
from utils import wave_data as rd
from utils.render_helpers import fit_inside, fit_to_safe_frame, fit_width


# ----------------------------------------------------------------------------
# Scene lifecycle
# ----------------------------------------------------------------------------


def _leaf_animations(animations):
    # Matching transforms own temporary glyph groups and remove them as a unit.
    # Adding their leaves separately strands visible copies after cleanup.
    from manim.animation.transform_matching_parts import TransformMatchingAbstractBase

    for animation in animations:
        if isinstance(animation, AnimationGroup) and not isinstance(animation, TransformMatchingAbstractBase):
            yield from _leaf_animations(animation.animations)
        else:
            yield animation


def prepare_scene(scene: Scene) -> None:
    """Teach the scene two things it needs for live stages.

    1. AnimationGroup / LaggedStart normally add a *second*, top-level copy of
       their members to the scene; look through groups to the leaf animations
       instead, so nothing is drawn twice.
    2. Cairo freezes a flattened list of moving mobjects when a play starts.
       A stage re-sorts its children by depth every frame, so whenever a stage
       is on screen the scene renders its top-level mobjects each frame and
       the camera walks the current draw tree.
    """
    if getattr(scene, "_prepared_for_stages", False):
        return
    add_from = scene.add_mobjects_from_animations
    moving = scene.get_moving_mobjects
    scene.add_mobjects_from_animations = lambda animations: add_from(list(_leaf_animations(animations)))
    scene.get_moving_mobjects = lambda *animations: moving(*_leaf_animations(animations))
    partition = scene.get_moving_and_static_mobjects
    add = scene.add

    def add_with_title_clock(*mobjects):
        for root in mobjects:
            for member in root.get_family():
                if getattr(member, "_is_scene_heading", False) and member._title_started is None:
                    member._title_started = float(scene.time)
                    member.add_updater(lambda mob, dt: mob.update_title(float(scene.time)))
        return add(*mobjects)

    scene.add = add_with_title_clock

    def live_partition(animations):
        if any(getattr(member, "_live_draw_order", False) for member in scene.mobjects):
            return list(scene.mobjects), []
        return partition(animations)

    scene.get_moving_and_static_mobjects = live_partition
    scene._prepared_for_stages = True


def start(scene: Scene, key: str, title: str | None = None) -> tuple[float, VGroup | None]:
    """Theme the scene, add the quiet background, and show the scene heading."""
    prepare_scene(scene)
    cfg.apply_project_theme(scene)
    scene._project_scene_key = key
    add_background(scene)
    started = float(scene.time)
    from utils.voiceover import attach_voiceover

    attach_voiceover(scene, key)
    head = None
    if title:
        head = heading(title)
        scene.play(FadeIn(head, shift=DOWN * 0.18), run_time=0.6)
    return started, head


def narration_wait(scene: Scene, seconds: float = 1.0) -> None:
    """Hold the composition; live stages keep moving."""
    scene.wait(max(seconds, 0.0))


# How late a cue may arrive before a chapter is refused. The still-frame tools
# (storyboard, layout audit) run at 5 fps, where per-play frame rounding piles
# up; they raise this limit, and timing is enforced by utils.timing_audit.
CUE_TOLERANCE = 0.14
# Animations squeezed by ``play_in`` to fit a beat are recorded here, so the
# timing audit can name any beat whose motion had to be compressed hard.
SQUEEZED: list[tuple[str, int, float, float]] = []


def cue(scene: Scene, started_at: float, seconds: float) -> None:
    """Hold until a named second inside the chapter, and refuse to run past it."""
    import manim_scenes.common as common

    remaining = seconds - (float(scene.time) - started_at)
    key = getattr(scene, "_project_scene_key", "unknown")
    if remaining < -common.CUE_TOLERANCE:
        raise ValueError(f"Scene {key} cue {seconds}s overrun by {-remaining:.2f}s")
    fps = float(scene.camera.frame_rate)
    if remaining > 0.5 / fps:
        # Never ask Manim for less than one frame (it would round up and warn).
        narration_wait(scene, max(remaining, 1.001 / fps))


def beat_time(scene: Scene, index: int) -> float:
    """Start of beat ``index`` (or the closing fade when ``index`` is past the last beat)."""
    key = scene._project_scene_key
    beats = SCRIPT[key]
    if index < len(beats):
        return beats[index][0]
    return cfg.SCENE_DURATIONS[key] - cfg.TIMING["transition"]


def beat(scene: Scene, started_at: float, index: int) -> None:
    """Hold until narration beat ``index`` of this chapter begins."""
    cue(scene, started_at, beat_time(scene, index))


def time_left(scene: Scene, started_at: float, upto: int) -> float:
    """Seconds left before beat ``upto`` begins."""
    return beat_time(scene, upto) - (float(scene.time) - started_at)


def play_in(scene: Scene, started_at: float, upto: int, *animations, run_time: float = 1.0, **kwargs) -> None:
    """Play, but finish before beat ``upto``: the run time shrinks to fit if it must."""
    left = time_left(scene, started_at, upto) - 0.04
    fps = float(scene.camera.frame_rate)
    fitted = max(min(run_time, left), 2.0 / fps)
    if fitted < run_time * 0.7 and run_time - fitted > 0.3:
        SQUEEZED.append((getattr(scene, "_project_scene_key", "?"), upto, run_time, fitted))
    scene.play(*animations, run_time=fitted, **kwargs)


def fill_to(scene: Scene, started_at: float, upto: int, *animations, **kwargs) -> None:
    """One slow move that lasts exactly until beat ``upto``: the picture never stands still."""
    left = time_left(scene, started_at, upto) - 0.04
    fps = float(scene.camera.frame_rate)
    if left > 2.0 / fps:
        scene.play(*animations, run_time=left, **kwargs)


def finish(scene: Scene, started_at: float, stage: Stage | None = None, drift: float = 0.22,
           fill: Callable[[float], Sequence[Animation]] | None = None) -> None:
    """Close the scene without a frozen frame: a slow camera drift (``stage``)
    and/or ``fill(seconds)`` animations run over the last seconds, then
    everything fades on the configured frame boundary."""
    key = scene._project_scene_key
    end = cfg.SCENE_DURATIONS[key] - cfg.TIMING["transition"]
    left = end - (float(scene.time) - started_at) - 0.05
    anims = list(fill(left)) if fill is not None and left > 0.4 else []
    if stage is not None and left > 0.4:
        anims += stage.turn(yaw=stage.yaw + float(np.clip(drift * left / 4, -0.24, 0.24)), rate_func=smooth)
    if anims:
        scene.play(*anims, run_time=left)
    end_scene(scene, started_at, cfg.SCENE_DURATIONS[key])


def end_scene(scene: Scene, started_at: float, target_seconds: float) -> None:
    """Finish on the configured frame boundary and fade everything out."""
    fps = float(scene.camera.frame_rate)
    fade_frames = round(cfg.TIMING["transition"] * fps)
    elapsed_frames = round((float(scene.time) - started_at) * fps)
    target_frames = round(target_seconds * fps)
    remaining_frames = target_frames - elapsed_frames - fade_frames
    key = getattr(scene, "_project_scene_key", "unknown")
    if remaining_frames < 0:
        raise ValueError(f"Scene {key} exceeds its target by {-remaining_frames / fps:.2f}s; retime its beats.")
    if remaining_frames > 0:
        narration_wait(scene, remaining_frames / fps)
    visible = [mob for mob in scene.mobjects if not getattr(mob, "_is_project_background", False)]
    for mob in visible:
        for member in mob.get_family():
            member.clear_updaters()
    if visible:
        scene.play(FadeOut(*visible), run_time=fade_frames / fps)
        scene.remove(*visible)
    else:
        scene.wait(fade_frames / fps)


def clear(scene: Scene, *keep: Mobject, run_time: float = 0.8, others: Sequence[Animation] = ()) -> None:
    """Fade out everything on screen except the background and ``keep``; stop their updaters first."""
    gone = [m for m in scene.mobjects if not getattr(m, "_is_project_background", False) and m not in keep]
    for mob in gone:
        for member in mob.get_family():
            member.clear_updaters()
    if gone:
        scene.play(*[FadeOut(m) for m in gone], *others, run_time=run_time)
        scene.remove(*gone)
    elif others:
        scene.play(*others, run_time=run_time)


def add_background(scene: Scene, drift: bool = False) -> VGroup:
    """The PsiField backdrop shared by every scene (reused inside FullVideo).

    Ink ground, cyan wave strands at the edges, a faint grid, gold orbit
    nodes. Static unless ``drift`` (title and closing cards)."""
    for mob in scene.mobjects:
        if getattr(mob, "_is_project_background", False):
            return mob
    from themes.psifield import drift_psifield_backdrop

    layer = cfg.psifield_backdrop()
    if drift:
        drift_psifield_backdrop(layer)
    decorative(layer)
    layer._is_project_background = True
    layer.set_z_index(-10)
    scene.add(layer)
    return layer


def drift_background(scene: Scene, on: bool) -> None:
    """Start or stop the drifting strands. Stop them while a full-frame picture hides them: they cost time."""
    from themes.psifield import drift_psifield_backdrop

    layer = add_background(scene)
    layer.strands.clear_updaters()
    if on:
        drift_psifield_backdrop(layer)


def show(scene: Scene, stage: Stage, run_time: float = 1.0, *others: Animation) -> None:
    """Bring a stage in by fading its own presence (never FadeIn a live stage)."""
    stage.presence = 0.0
    stage.refresh()
    scene.add(stage)
    scene.play(stage.fade(stage, 1.0), *others, run_time=run_time)


def hide(scene: Scene, stage: Stage, run_time: float = 0.8, *others: Animation) -> None:
    scene.play(stage.fade(stage, 0.0), *others, run_time=run_time)
    for member in stage.get_family():
        member.clear_updaters()
    scene.remove(stage)


class Knob:
    """A plain number that animations can tween and updaters can read."""

    def __init__(self, value: float) -> None:
        self.value = float(value)

    def to(self, holder: Mobject, value: float, **kwargs) -> Param:
        return Param(holder, lambda: self.value, lambda v: setattr(self, "value", v), value, **kwargs)

    def __call__(self) -> float:
        return self.value


def set_attr(holder: Mobject, obj, name: str, value: float, **kwargs) -> Param:
    """Tween ``obj.name`` (any attribute a live object reads every frame)."""
    return Param(holder, lambda: getattr(obj, name), lambda v: setattr(obj, name, v), value, **kwargs)


# ----------------------------------------------------------------------------
# Type
# ----------------------------------------------------------------------------


def txt(body: str, size: int | None = None, color: str = cfg.WHITE, weight=BOLD, font: str | None = None) -> Text:
    """Bold text with a dark outline, so it stays crisp over any glow."""
    kwargs = {"font": font} if font else {}
    result = Text(body, font_size=size or cfg.FONT["body"], color=color, weight=weight, **kwargs)
    result.set_stroke(cfg.BG, width=0.75, opacity=0.85, background=True)
    return result


# Computer Modern sets visibly smaller than Lato at the same nominal size.
MATH_SCALE = 1.35


def eq(latex: str | Sequence[str], size: int | None = None, color: str = cfg.WHITE, **kwargs) -> MathTex:
    """An equation with the same dark outline as the captions, sized like text."""
    parts = [latex] if isinstance(latex, str) else list(latex)
    result = MathTex(*parts, font_size=(size or cfg.FONT["section"]) * MATH_SCALE, color=color, **kwargs)
    result.set_stroke(cfg.BG, width=0.65, opacity=0.85, background=True)
    return result


def paint(tex: MathTex, colors: dict[int, str]) -> MathTex:
    """Colour parts of a multi-part MathTex by index."""
    for index, color in colors.items():
        tex[index].set_color(color)
    return tex


def decorative(mob: Mobject) -> Mobject:
    """Mark a glow or shadow copy so the layout audit does not read it as text."""
    for member in mob.get_family():
        member._is_decorative = True
    return mob


class IntroHeading(_LiveMixin, VGroup):
    """A scene heading that fades without extending any narration cue."""

    def __init__(self, *parts: Mobject) -> None:
        super().__init__(*parts)
        self._is_scene_heading = True
        self._title_started = None
        self._title_alpha = None
        self._title_parts = self.family_members_with_points()
        self._title_base = [(part.fill_rgbas[:, 3].copy(), part.stroke_rgbas[:, 3].copy(),
                             part.background_stroke_rgbas[:, 3].copy()) for part in self._title_parts]

    def update_title(self, now: float) -> None:
        if not self._live:
            return
        elapsed = now - self._title_started
        progress = np.clip((elapsed - cfg.TIMING["title_hold"]) / cfg.TIMING["title_fade"], 0, 1)
        alpha = 1.0 - smooth(float(progress))
        if alpha == self._title_alpha:
            return
        for part, (fill, stroke, outline) in zip(self._title_parts, self._title_base):
            part.fill_rgbas[:, 3] = fill * alpha
            part.stroke_rgbas[:, 3] = stroke * alpha
            part.background_stroke_rgbas[:, 3] = outline * alpha
        self._title_alpha = alpha


def heading(title: str, color: str = cfg.GOLD, size: int = 50) -> VGroup:
    """Gold scene title with shadow and glow, held three seconds then faded."""
    main = txt(title, size, color)
    fit_width(main, 13.6)
    shadow = main.copy().set_color(cfg.BG).set_opacity(0.85).shift(RIGHT * 0.05 + DOWN * 0.05)
    shadow.set_stroke(width=0)
    decorative(shadow)
    glow = main.copy().set_fill(opacity=0).set_stroke(color, width=12, opacity=0.14)
    decorative(glow)
    group = IntroHeading(shadow, glow, main)
    group.move_to(UP * 3.68)
    group.main = main
    return group


def caption(body: str, color: str = cfg.WHITE, size: int | None = None, y: float = -3.72) -> Text:
    """A short bottom caption, on a phone-readable size."""
    line = txt(body, size or cfg.FONT["body"], color)
    fit_width(line, 13.4)
    return line.move_to(UP * y)


def swap(scene: Scene, old: Mobject | None, new: Mobject | None, run_time: float = 0.7) -> Mobject | None:
    """Fade one caption out completely before the next fades in (no ghosted words)."""
    anims = []
    if old is not None:
        anims.append(FadeOut(old, rate_func=lambda a: smooth(min(a / 0.45, 1.0))))
    if new is not None:
        anims.append(FadeIn(new, rate_func=lambda a: smooth(max((a - 0.55) / 0.45, 0.0))))
    if anims:
        scene.play(*anims, run_time=run_time)
    if old is not None:
        scene.remove(old)
    return new


def fade_through(old: Mobject, new: Mobject) -> AnimationGroup:
    """Old fully out before the new one comes in, as one animation."""
    return AnimationGroup(FadeOut(old, rate_func=lambda a: smooth(min(a / 0.45, 1.0))),
                          FadeIn(new, rate_func=lambda a: smooth(max((a - 0.55) / 0.45, 0.0))))


def chip(body: str, color: str = cfg.CYAN, size: int | None = None, fill: str = cfg.PANEL) -> VGroup:
    """A rounded pill with a label."""
    label = txt(body, size or cfg.FONT["small"], color)
    pill = RoundedRectangle(width=label.width + 0.6, height=label.height + 0.36, corner_radius=0.22,
                            stroke_color=color, stroke_width=3, fill_color=fill, fill_opacity=0.92)
    group = VGroup(pill, label.move_to(pill))
    group.pill, group.label = pill, label
    return group


def eq_chip(latex: str | Sequence[str], color: str = cfg.WHITE, size: int | None = None,
            stroke: str | None = None) -> VGroup:
    """A rounded pill holding an equation."""
    label = eq(latex, size or cfg.FONT["body"], color)
    pill = RoundedRectangle(width=label.width + 0.7, height=label.height + 0.4, corner_radius=0.22,
                            stroke_color=stroke or color, stroke_width=3, fill_color=cfg.PANEL, fill_opacity=0.92)
    group = VGroup(pill, label.move_to(pill))
    group.pill, group.label = pill, label
    return group


def panel(width: float, height: float, color: str = cfg.MUTED, opacity: float = 0.82) -> RoundedRectangle:
    return RoundedRectangle(width=width, height=height, corner_radius=0.22, stroke_color=color, stroke_width=2,
                            stroke_opacity=0.6, fill_color=cfg.PANEL, fill_opacity=opacity)


def on_panel(mob: Mobject, color: str = cfg.MUTED, pad: float = 0.35, opacity: float = 0.82) -> VGroup:
    """Put a block of equations on a rounded panel sized to fit it."""
    back = panel(mob.width + 2 * pad, mob.height + 2 * pad, color, opacity).move_to(mob)
    group = VGroup(back, mob)
    group.back, group.body = back, mob
    return group


def glow_frame(mob: Mobject, color: str = cfg.GOLD, buff: float = 0.14, width: float = 4) -> VGroup:
    """A glowing rounded outline around anything — the film's 'look here'."""
    w, h = mob.width + 2 * buff, mob.height + 2 * buff
    group = VGroup()
    for spread, opacity in ((14, 0.10), (8, 0.18), (width, 1.0)):
        group.add(RoundedRectangle(width=w, height=h, corner_radius=min(0.2, h / 3), stroke_color=color,
                                   stroke_width=spread, stroke_opacity=opacity, fill_opacity=0))
    return group.move_to(mob)


def boxed(mob: Mobject, color: str = cfg.RESULT, buff: float = 0.22) -> VGroup:
    """A result in a glowing box (the film's \\boxed{})."""
    group = VGroup(glow_frame(mob, color, buff=buff), mob)
    group.frame, group.body = group[0], mob
    return group


def tracked(text: str, size: int, color: str = cfg.CYAN, spacing: int = 2500) -> MarkupText:
    """Tracked capitals, like the PsiField banner tagline."""
    return MarkupText(f'<span letter_spacing="{spacing}">{text.upper()}</span>', font=cfg.FONT_FAMILY,
                      weight=BOLD, font_size=size, color=color)


def title_card(big: str, small: str, color: str = cfg.WHITE) -> VGroup:
    """White wordmark-style title with a soft cyan glow, a gold rule and a tracked cyan subtitle."""
    line_one = VGroup(*[Text(part, font=cfg.TITLE_FONT, weight=BOLD, font_size=96, color=color)
                        for part in big.split("\n")]).arrange(DOWN, buff=0.14)
    glow = line_one.copy().set_fill(opacity=0).set_stroke(cfg.CYAN, width=12, opacity=0.12)
    decorative(glow)
    rule = Line(LEFT * 2.2, RIGHT * 2.2, color=cfg.GOLD, stroke_width=3).set_opacity(0.85)
    line_two = tracked(small, 36)
    title = VGroup(line_one, rule, line_two).arrange(DOWN, buff=0.32)
    glow.move_to(line_one)
    card = VGroup(glow, title)
    fit_width(card, 13.4)
    card.title, card.glow, card.rule, card.line_one, card.line_two = title, glow, rule, line_one, line_two
    return card


def psifield_logo(height: float = 2.4) -> Mobject:
    """The PsiField logo (the user's artwork). Falls back to a cyan MathTex Ψ if the file is missing."""
    if cfg.LOGO.exists():
        return ImageMobject(str(cfg.LOGO)).set_height(height)
    return eq(r"\Psi", color=cfg.CYAN).set_height(0.55 * height)


def psifield_mark(size: float = 1.0) -> Group:
    """Logo beside the channel name. A Group, not a VGroup (it holds an image)."""
    logo = psifield_logo(1.3 * size)
    name = txt(cfg.CHANNEL, int(52 * size), cfg.WHITE)
    mark = Group(logo, name).arrange(RIGHT, buff=0.2 * size)
    mark.logo, mark.name = logo, name
    return mark


def psi_note(body: str, y: float = -3.05) -> VGroup:
    """The science-layer chip: a gold Ψ, one short line, lower third."""
    psi = eq(r"\Psi", cfg.FONT["body"], cfg.GOLD)
    label = txt(body, cfg.FONT["small"], cfg.WHITE)
    row = VGroup(psi, label).arrange(RIGHT, buff=0.22)
    pill = RoundedRectangle(width=row.width + 0.7, height=row.height + 0.38, corner_radius=0.22,
                            stroke_color=cfg.GOLD, stroke_width=2, stroke_opacity=0.8,
                            fill_color=cfg.PANEL, fill_opacity=0.92)
    note = VGroup(pill, row.move_to(pill)).move_to(UP * y)
    note.pill, note.label = pill, label
    return note


def result_label(name: str, color: str = cfg.RESULT, size: int | None = None) -> VGroup:
    """A revealed result: coloured type with a soft glow behind it."""
    label = txt(name, size or cfg.FONT["section"], color)
    glow = label.copy().set_stroke(color, width=14, opacity=0.16).set_fill(opacity=0)
    decorative(glow)
    group = VGroup(glow, label)
    group.label = label
    return group


def stacked(*lines: Mobject, buff: float = 0.3, aligned=LEFT) -> VGroup:
    return VGroup(*lines).arrange(DOWN, buff=buff, aligned_edge=aligned)


# ----------------------------------------------------------------------------
# Marks and glows
# ----------------------------------------------------------------------------


def halo(radius: float, color: str, layers: int = 6, peak_opacity: float = 0.14) -> VGroup:
    group = VGroup()
    for index in range(layers):
        frac = (index + 1) / layers
        group.add(Circle(radius=radius * (0.35 + 0.65 * frac), stroke_width=0, fill_color=color,
                         fill_opacity=peak_opacity * (1.15 - frac)))
    return group


def glow_dot(point, color: str = cfg.CYAN, radius: float = 0.09, reach: float = 3.2) -> VGroup:
    core = Circle(radius=radius, stroke_width=0, fill_color=mu.mix(color, cfg.WHITE, 0.35), fill_opacity=1)
    group = VGroup(halo(radius * reach, color, layers=5, peak_opacity=0.22), core)
    return group.move_to(point)


def bead(point, color: str, radius: float = 0.14, glow: float = 0.0) -> VGroup:
    """A flat sphere with the same lighting as the projected 3D balls."""
    parts = _polished_parts(color, 14)
    for part in parts:
        part.scale(radius, about_point=ORIGIN)
    if glow:
        parts.insert(0, halo(radius * 2.8, color, layers=4, peak_opacity=0.2 * glow))
    return VGroup(*parts).move_to(point)


def check_mark(size: float = 0.32, color: str = cfg.GREEN) -> VMobject:
    mark = VMobject(stroke_color=color, stroke_width=9)
    mark.set_points_as_corners([LEFT * size + UP * 0.05, DOWN * size * 0.75 + LEFT * size * 0.15, RIGHT * size + UP * size])
    return mark


def cross_mark(size: float = 0.3, color: str = cfg.RED) -> VGroup:
    return VGroup(Line(UL * size, DR * size, stroke_color=color, stroke_width=10),
                  Line(UR * size, DL * size, stroke_color=color, stroke_width=10))


def strike(mob: Mobject, color: str = cfg.RED, width: float = 8) -> Line:
    """A red line through a wrong term."""
    return Line(mob.get_corner(DL) + LEFT * 0.08, mob.get_corner(UR) + RIGHT * 0.08, stroke_color=color,
                stroke_width=width)


def cancel(mob: Mobject, color: str = cfg.RED, width: float = 6) -> Line:
    """A diagonal slash through a term that cancels."""
    return Line(mob.get_corner(DL) + DL * 0.04, mob.get_corner(UR) + UR * 0.04, stroke_color=color, stroke_width=width)


def dashed_path(a, b, color: str = cfg.MUTED, width: float = 2.4, opacity: float = 0.55, dash: float = 0.13,
                count: int | None = None) -> VMobject:
    """A dashed segment. Pass a fixed ``count`` for a live (updater-rebuilt) line."""
    line = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity, fill_opacity=0)
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    count = count or max(int(float(np.linalg.norm(b - a)) / (2 * dash)), 1)
    for k in range(count):
        line.start_new_path(a + (b - a) * k / count)
        line.add_line_to(a + (b - a) * (k + 0.55) / count)
    return line


def countdown(scene: Scene, at, seconds: int = 3, color: str = cfg.GOLD) -> None:
    """A shrinking ring with 3, 2, 1 — the viewer's thinking time."""
    for k in range(seconds, 0, -1):
        digit = txt(str(k), 80, color).move_to(at)
        ring = Circle(radius=0.62, stroke_color=color, stroke_width=7, fill_opacity=0).move_to(at)
        scene.add(digit, ring)
        scene.play(Uncreate(ring), digit.animate.set_opacity(0.15), run_time=1.0, rate_func=linear)
        scene.remove(digit, ring)


def live(mob: Mobject, build: Callable[[], Mobject]) -> Mobject:
    """Rebuild ``mob`` from ``build()`` every frame, primed once so it can fade in at once."""
    mob.add_updater(lambda m: m.become(build()))
    mob.become(build())
    return mob


# ----------------------------------------------------------------------------
# 2D vectors
# ----------------------------------------------------------------------------


def arrow_outline(p: np.ndarray, q: np.ndarray, width: float, tip: float) -> list[np.ndarray] | None:
    """Polygon of a filled arrow from p to q (the same shape as a stage ``Vector``)."""
    span = q - p
    n = np.linalg.norm(span[:2])
    if n < 1e-4:
        return None
    d = span / n
    side = np.array([-d[1], d[0], 0.0])
    tip = min(tip, 0.6 * n)
    neck = q - d * tip
    return [p + side * width / 2, neck + side * width / 2, neck + side * width * 1.6, q, neck - side * width * 1.6,
            neck - side * width / 2, p - side * width / 2, p + side * width / 2]


class VecArrow(_LiveMixin, VGroup):
    """A glowing filled arrow whose tail and tip may be points or live functions.

    ``grow`` (0..1) draws it out of its tail; tween it with ``grow_in`` rather
    than GrowArrow, so a live arrow is never copied by a Transform."""

    def __init__(self, tail, tip, color: str, *, width: float = 0.1, tip_len: float = 0.32, glow: bool = True,
                 grow: float = 1.0, live: bool = True) -> None:
        super().__init__()
        self.tail_src, self.tip_src = tail, tip
        # Never self.width: that is Mobject's bounding-box width, and setting it rescales.
        self.thickness, self.tip_len, self.grow, self.alpha = width, tip_len, float(grow), 1.0
        self.halo = VMobject(stroke_width=0, fill_color=color, fill_opacity=0.18 if glow else 0)
        self.body = VMobject(stroke_color=mu.shade(color, 0.55), stroke_width=1.5, fill_color=color, fill_opacity=1)
        self.glow = glow
        self.add(self.halo, self.body)
        self.refresh()
        if live:
            self.add_updater(lambda m: m.refresh() if m._live else None)

    def tail(self) -> np.ndarray:
        return np.asarray(self.tail_src() if callable(self.tail_src) else self.tail_src, dtype=float)

    def tip(self) -> np.ndarray:
        return np.asarray(self.tip_src() if callable(self.tip_src) else self.tip_src, dtype=float)

    def head(self) -> np.ndarray:
        p = self.tail()
        return p + (self.tip() - p) * self.grow

    def refresh(self) -> "VecArrow":
        p, q = self.tail(), self.head()
        outline = arrow_outline(p, q, self.thickness, self.tip_len)
        if outline is None or self.alpha <= 0.004:
            self.body.points = np.zeros((0, 3))
            self.halo.points = np.zeros((0, 3))
            return self
        self.body.set_points_as_corners(outline)
        self.halo.set_points_as_corners(arrow_outline(p, q, self.thickness * 1.8, self.tip_len * 1.08))
        self.body.set_fill(opacity=self.alpha).set_stroke(opacity=self.alpha)
        self.halo.set_fill(opacity=(0.10 if self.glow else 0) * self.alpha)
        return self

    def grow_in(self, **kwargs) -> Param:
        self.grow = 0.0
        self.refresh()
        return Param(self, lambda: self.grow, lambda v: setattr(self, "grow", v), 1.0, **kwargs)

    def fade_to(self, value: float, **kwargs) -> Param:
        return Param(self, lambda: self.alpha, lambda v: setattr(self, "alpha", v), value, **kwargs)


def label_at(mob: Mobject, arrow: VecArrow, side=UP, buff: float = 0.18, along: float = 0.55) -> Mobject:
    """Place a label beside the middle of an arrow, on the given side of its direction."""
    p, q = arrow.tail(), arrow.tip()
    d = q - p
    n = np.linalg.norm(d[:2])
    normal = np.array([-d[1], d[0], 0.0]) / n if n > 1e-6 else UP
    if np.dot(normal, side) < 0:
        normal = -normal
    point = p + d * along + normal * (buff + 0.5 * max(mob.width * abs(normal[0]), mob.height * abs(normal[1])))
    return mob.move_to(point)



def readout(label: str, value: Callable[[], float], decimals: int, unit: str, color: str = cfg.WHITE,
            size: int = 44, label_color: str | None = None) -> VGroup:
    """A live line such as 'V = 2.00 L': an equation label, a DecimalNumber, a unit."""
    head = eq(label, int(size / MATH_SCALE * 1.05), label_color or color)
    number = DecimalNumber(value(), num_decimal_places=decimals, font_size=size * 1.08, color=color)
    number.set_stroke(cfg.BG, width=0.6, opacity=0.85, background=True)
    unit_mob = txt(unit, int(size * 0.72), cfg.MUTED)
    row = VGroup(head, number, unit_mob)

    def follow(m):
        number.set_value(value())
        number.next_to(head, RIGHT, buff=0.2)
        unit_mob.next_to(number, RIGHT, buff=0.2, aligned_edge=DOWN)

    row.arrange(RIGHT, buff=0.2, aligned_edge=DOWN)
    row.add_updater(follow)
    row.number = number
    return row

# ----------------------------------------------------------------------------
# Plots
# ----------------------------------------------------------------------------


def plot_axes(x_range, y_range, *, x_length: float, y_length: float, at=ORIGIN, x_label: str = "x",
              y_label: str = "y", x_color: str = cfg.MUTED, y_color: str = cfg.MUTED, x_ticks: Sequence = (),
              y_ticks: Sequence = (), tick_size: int = 28, label_size: int | None = None) -> Axes:
    """Axes in the film's style: thick muted lines, big coloured symbols, few ticks.

    ``axes.c2p(x, y)`` maps data to the screen; ``axes.labels`` holds the axis
    symbols and ``axes.ticks`` the tick numbers (included in layout checks)."""
    axes = Axes(x_range=list(x_range), y_range=list(y_range), x_length=x_length, y_length=y_length,
                axis_config={"stroke_color": cfg.MUTED, "stroke_width": 3.2, "include_ticks": False,
                             "tip_width": 0.22, "tip_height": 0.22},
                tips=True)
    axes.move_to(at)
    # Labels sit beyond the arrow tips, so they never meet a tick number.
    xl = eq(x_label, label_size or cfg.FONT["label"], x_color).next_to(axes.x_axis.get_end(), RIGHT, buff=0.14)
    yl = eq(y_label, label_size or cfg.FONT["label"], y_color).next_to(axes.y_axis.get_end(), UP, buff=0.12)
    axes.labels = VGroup(xl, yl)
    ticks = VGroup()
    for value in x_ticks:
        mark = Line(axes.c2p(value, y_range[0]) + DOWN * 0.08, axes.c2p(value, y_range[0]) + UP * 0.08,
                    stroke_color=cfg.MUTED, stroke_width=2.5)
        ticks.add(mark, txt(f"{value:g}", tick_size, cfg.MUTED).next_to(mark, DOWN, buff=0.1))
    for value in y_ticks:
        mark = Line(axes.c2p(x_range[0], value) + LEFT * 0.08, axes.c2p(x_range[0], value) + RIGHT * 0.08,
                    stroke_color=cfg.MUTED, stroke_width=2.5)
        ticks.add(mark, txt(f"{value:g}", tick_size, cfg.MUTED).next_to(mark, LEFT, buff=0.1))
    # Tick labels carry information and must be included in layout checks.
    axes.ticks = ticks
    axes.add(axes.labels, ticks)
    return axes


def curve_on(axes: Axes, f: Callable[[float], float], x_from: float, x_to: float, color: str, width: float = 6,
             samples: int = 120, glow: bool = True) -> VGroup:
    """A glowing curve y = f(x) on axes, as plain VMobjects (no ParametricFunction quirks)."""
    xs = np.linspace(x_from, x_to, samples)
    pts = [axes.c2p(x, f(x)) for x in xs]
    core = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0).set_points_smoothly(pts)
    group = VGroup()
    if glow:
        group.add(core.copy().set_stroke(color, width=width * 3.2, opacity=0.14))
    group.add(core)
    group.core = core
    return group


def polyline(points: Sequence, color: str, width: float = 4, opacity: float = 1.0) -> VMobject:
    return VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity,
                    fill_opacity=0).set_points_as_corners([np.asarray(p, dtype=float) for p in points])


def bar_chart(values: Sequence[float], names: Sequence[str], colors: Sequence[str], *, at=ORIGIN, width: float = 7.0,
              height: float = 3.2, top: float | None = None, value_labels: Sequence[str] | None = None,
              bar_width: float = 0.8, name_size: int = 34) -> VGroup:
    """Vertical bars on a baseline, names below, optional value labels above."""
    top = top or max(values)
    n = len(values)
    xs = np.linspace(-width / 2 + width / (2 * n), width / 2 - width / (2 * n), n)
    base = Line(LEFT * width / 2, RIGHT * width / 2, stroke_color=cfg.MUTED, stroke_width=3)
    bars, labels, tops = VGroup(), VGroup(), VGroup()
    for x, v, name, color in zip(xs, values, names, colors):
        h = max(height * v / top, 0.04)
        bar = Rectangle(width=bar_width, height=h, stroke_color=color, stroke_width=2, fill_color=color,
                        fill_opacity=0.85).move_to([x, h / 2, 0])
        bars.add(bar)
        labels.add(txt(name, name_size, cfg.WHITE).next_to([x, 0, 0], DOWN, buff=0.22))
    if value_labels:
        for bar, label, color in zip(bars, value_labels, colors):
            tops.add(txt(label, cfg.FONT["tiny"], color).next_to(bar, UP, buff=0.14))
    chart = VGroup(base, bars, labels, tops).move_to(at)
    chart.base, chart.bars, chart.names, chart.tops = base, bars, labels, tops
    return chart


def bar_meter(value: Callable[[], float], top: float, *, at=ORIGIN, height: float = 3.0, width: float = 0.7,
              color: str = cfg.ENERGY, label: str | None = None, label_color: str | None = None) -> VGroup:
    """A live vertical bar filling to ``value() / top`` of its height, with an outline."""
    frame = RoundedRectangle(width=width + 0.16, height=height + 0.16, corner_radius=0.1, stroke_color=cfg.MUTED,
                             stroke_width=2.5, stroke_opacity=0.7, fill_color=cfg.PANEL, fill_opacity=0.85).move_to(at)
    fill = Rectangle(width=width, height=0.01, stroke_width=0, fill_color=color, fill_opacity=0.95)
    glow = Rectangle(width=width + 0.2, height=0.01, stroke_width=0, fill_color=color, fill_opacity=0.18)
    bottom = frame.get_bottom()[1] + 0.08

    def fit(_m=None):
        h = max(height * float(np.clip(value() / top, 0, 1)), 0.01)
        for rect in (fill, glow):
            rect.stretch_to_fit_height(h)
            rect.move_to([frame.get_center()[0], bottom + h / 2, 0])

    fit()
    fill.add_updater(fit)
    group = VGroup(frame, glow, fill)
    if label:
        tag = eq(label, cfg.FONT["label"], label_color or color).next_to(frame, DOWN, buff=0.18)
        group.add(tag)
        group.tag = tag
    group.frame, group.fill = frame, fill
    return group


# ----------------------------------------------------------------------------
# Rotation arrows
# ----------------------------------------------------------------------------


def turn_arrow(centre, radius: float, start: float, sweep: float, color: str = cfg.ANGLE, width: float = 6,
               tip: float = 0.3) -> VGroup:
    """A curved arrow around ``centre`` (2D): counterclockwise for positive sweep."""
    centre = np.asarray(centre, dtype=float)
    arc = Arc(radius=radius, start_angle=start, angle=sweep * 0.86, arc_center=centre, stroke_color=color,
              stroke_width=width)
    end_angle = start + sweep
    q = centre + radius * np.array([np.cos(end_angle), np.sin(end_angle), 0.0])
    back = start + sweep * 0.8
    p = centre + radius * np.array([np.cos(back), np.sin(back), 0.0])
    d = mu.unit(q - p)
    side = np.array([-d[1], d[0], 0.0])
    head = Polygon(q, q - d * tip + side * tip * 0.55, q - d * tip - side * tip * 0.55, stroke_width=0,
                   fill_color=color, fill_opacity=1)
    glow = arc.copy().set_stroke(color, width=width * 3, opacity=0.15)
    return VGroup(glow, arc, head)


def drive(holder: Mobject, knob: "Knob", rate) -> Callable:
    """A motor: advance ``knob`` by ``rate * dt`` every frame (``rate`` may be a
    number, a function or another Knob, so a spin can itself be tweened).
    Returns the updater so it can be removed with ``holder.remove_updater``."""
    def step(mob, dt):
        if getattr(mob, "_live", True):
            knob.value += float(rate() if callable(rate) else rate) * dt
    holder.add_updater(step)
    return step


def stage_swap(stage: Stage, old, new) -> list[Param]:
    """Replace a live stage label without temporarily superimposing the two."""
    return [stage.fade(old, 0.0, rate_func=lambda a: smooth(min(a / 0.45, 1.0))),
            stage.fade(new, 1.0, rate_func=lambda a: smooth(max((a - 0.55) / 0.45, 0.0)))]


def stage_fade(stage: Stage, items, value: float, **kwargs) -> list[Param]:
    return [stage.fade(item, value, **kwargs) for item in items]


def hidden(*items):
    """Mark stage bodies / overlays invisible before they are faded in."""
    for item in items:
        item.presence = 0.0
    return items[0] if len(items) == 1 else items


# ----------------------------------------------------------------------------
# Numbers: always from the model, formatted the way they are spoken
# ----------------------------------------------------------------------------


def fx(value: float, decimals: int = 0) -> str:
    """On-screen number with exactly the digits the narrator says."""
    return rd.fixed(value, decimals)


PORTRAIT_FILES = {p.stem for p in cfg.IMAGES.glob("*.jpg")}


def portrait(key: str, name: str, year: int | str, height: float = 3.4, note: str | None = None) -> Group:
    """A framed portrait (licence and credit in assets/images/README.md),
    with the name beneath and a gold year chip on the frame. A scientist with
    no free portrait gets a drawn medallion with initials instead."""
    if key in PORTRAIT_FILES:
        picture = ImageMobject(str(cfg.IMAGES / f"{key}.jpg"))
        picture.set_resampling_algorithm(RESAMPLING_ALGORITHMS["bicubic"])
        picture.scale_to_fit_height(height)
        if picture.width > height * 0.86:
            picture.scale_to_fit_width(height * 0.86)
        inner = picture
    else:
        initials = "".join(part[0] for part in name.replace("-", " ").split() if part[0].isupper())[:3]
        disc = Circle(radius=height * 0.36, stroke_width=0, fill_color=cfg.PANEL_2, fill_opacity=1)
        ring = Circle(radius=height * 0.36, stroke_color=cfg.MUTED, stroke_width=3, fill_opacity=0)
        letters = txt(initials, int(height * 30), cfg.MUTED)
        inner = VGroup(disc, ring, letters.move_to(disc))
        inner.set(height=height * 0.8)
    frame = RoundedRectangle(width=inner.width + 0.18, height=inner.height + 0.18, corner_radius=0.12,
                             stroke_color=cfg.GOLD, stroke_width=4, fill_color=cfg.PANEL, fill_opacity=1)
    glow = RoundedRectangle(width=inner.width + 0.34, height=inner.height + 0.34, corner_radius=0.16,
                            stroke_color=cfg.GOLD, stroke_width=14, stroke_opacity=0.14, fill_opacity=0)
    inner.move_to(frame)
    glow.move_to(frame)
    label = txt(name, cfg.FONT["small"], cfg.WHITE)
    fit_width(label, max(frame.width + 1.6, 3.6))
    label.next_to(frame, DOWN, buff=0.2)
    year_chip = chip(str(year), cfg.GOLD, cfg.FONT["small"]).move_to(frame.get_corner(UR) + LEFT * 0.35 + DOWN * 0.05)
    parts = [glow, frame, inner, label, year_chip]
    if note:
        parts.append(txt(note, cfg.FONT["tiny"], cfg.MUTED).next_to(label, DOWN, buff=0.12))
    card = Group(*parts)
    card.frame, card.picture, card.label, card.year = frame, inner, label, year_chip
    return card


# ----------------------------------------------------------------------------
# Closing card
# ----------------------------------------------------------------------------


def subscribe_card() -> Group:
    """Closing card: tracked cyan thanks, white SUBSCRIBE, gold rule, logo + name, handle, tagline."""
    thank_you = tracked("Thank you for watching", 34)
    subscribe = Text("SUBSCRIBE", font=cfg.TITLE_FONT, weight=BOLD, font_size=92, color=cfg.WHITE)
    glow = subscribe.copy().set_fill(opacity=0).set_stroke(cfg.CYAN, width=12, opacity=0.12)
    decorative(glow)
    rule = Line(LEFT * 3.4, RIGHT * 3.4, color=cfg.GOLD, stroke_width=4)
    mark = psifield_mark(0.8)
    handle = txt(cfg.CHANNEL_HANDLE, 36, cfg.CYAN)
    tagline = txt("Stay curious.", 42, cfg.WHITE)
    card = Group(thank_you, VGroup(glow, subscribe), rule, mark, handle, tagline).arrange(DOWN, buff=0.28)
    card.move_to(ORIGIN)
    card.thank_you, card.subscribe, card.rule, card.mark, card.handle, card.tagline = (
        thank_you, subscribe, rule, mark, handle, tagline)
    return card


__all__ = [name for name in dir() if not name.startswith("_")] + ["cfg", "pm", "mu", "rd", "np", "SimpleNamespace"]
