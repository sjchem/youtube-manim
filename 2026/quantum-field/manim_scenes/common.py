"""The one visual grammar the whole film speaks.

Every idea is drawn the same way from the first minute to the last, so the
closing synthesis reads as a conclusion rather than a new picture:

* a **field** is a live wireframe ``Mesh`` sheet on a turning 3D ``Stage``
  (``field_sheet``); an **excitation** — a particle — is a glowing travelling
  ripple on that sheet (``packet``). The sheet is always an analogy for the
  mathematics, never a literal fabric, and the narration says so;
* the **electron** and matter fields are blue, **light** (the photon and the
  electric field) gold, the **magnetic field** and the **gluon** field teal,
  **antimatter** rose, **quarks** apricot, the **Higgs** magenta, **energy**
  coral, and quantum **operators, infinities and abstraction** purple;
* a confirmed result is gold in a glowing box or green; a misconception, a
  contradiction or an infinite prediction red;
* a quantum **ladder** of levels (``ladder``) is the same object for the
  oscillator, a cavity mode and the creation operator;
* every scientist appears as the same framed ``portrait`` with a gold year
  chip.

Scene files compose these pieces and choreograph them against the beats in
``narration.py``; nothing in a scene file should invent a second way to draw
one of these ideas, or type a number that ``utils.physics_models`` supplies.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
from types import SimpleNamespace

import numpy as np
from manim import *

import config as cfg
from manim_scenes.stage3d import (Ball, Block, Curve, Disc, Dots, Drum, Face, GlowDots, Grid, Halo, Hoop, Mesh, Param,
                                  Rod, Segment, Solid, Stage, Tag, Tube, Vector, _LiveMixin, _polished_parts, prism)
from narration import SEGMENT_SCRIPT as SCRIPT, TITLES, SEGMENT_DURATIONS
from scene_structure import GROUPS
from utils import qft_data as qd
from utils import math_utils as mu
from utils import physics_models as pm
from utils.render_helpers import fit_inside, fit_to_safe_frame, fit_width

# ----------------------------------------------------------------------------
# Scene lifecycle
# ----------------------------------------------------------------------------


# ----------------------------------------------------------------------------
# Scene lifecycle
# ----------------------------------------------------------------------------


def _leaf_animations(animations):
    for animation in animations:
        if isinstance(animation, AnimationGroup):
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
    plain_wait = scene.wait

    def wait(duration: float = 1.0, *args, **kwargs):
        # A computed hold can round to zero; Manim refuses zero-length waits.
        if duration > 1e-6:
            return plain_wait(duration, *args, **kwargs)
        return None

    scene.wait = wait
    scene._prepared_for_stages = True


def start(scene: Scene, key: str, title: str | None = None) -> tuple[float, VGroup | None]:
    """Start directly on the visual; narration supplies the scene introduction.

    Keep the legacy ``title`` argument for authored segments, but never add
    recurring headings. Beat cues still use the original narration clock.
    """
    prepare_scene(scene)
    cfg.apply_project_theme(scene, bubbles=False)
    scene._project_scene_key = key
    add_background(scene)
    started = float(scene.time)
    scene._segment_started = started
    from utils.voiceover import attach_voiceover

    group = getattr(scene, "_active_group", None)
    first = getattr(scene, "_group_part", 0) == 0
    if group and first:
        attach_voiceover(scene, group)
    return started, None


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
    if remaining > 1e-6:
        narration_wait(scene, remaining)


def segment_duration(scene: Scene) -> float:
    """Reconcile the final shot with its public scene's exact frame boundary."""
    key = scene._project_scene_key
    group = getattr(scene, "_active_group", None)
    if group and key == GROUPS[group]["segments"][-1]:
        return scene._group_started + cfg.SCENE_DURATIONS[group] - scene._segment_started
    return SEGMENT_DURATIONS[key]


def beat_time(scene: Scene, index: int) -> float:
    """Start of beat ``index`` (or the closing fade when ``index`` is past the last beat)."""
    key = scene._project_scene_key
    beats = SCRIPT[key]
    if index < len(beats):
        return beats[index][0]
    return segment_duration(scene) - cfg.TIMING["transition"]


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


def finish(scene: Scene, started_at: float, stage: Stage | None = None, drift: float = 0.22,
           fill: Callable[[float], Sequence[Animation]] | None = None) -> None:
    """Close the scene without a frozen frame: a slow camera drift (``stage``)
    and/or ``fill(seconds)`` animations run over the last seconds, then
    everything fades on the configured frame boundary."""
    target = segment_duration(scene)
    end = target - cfg.TIMING["transition"]
    left = end - (float(scene.time) - started_at) - 0.05
    anims = list(fill(left)) if fill is not None and left > 0.4 else []
    if stage is not None and left > 0.4:
        anims += stage.turn(yaw=stage.yaw + float(np.clip(drift * left / 4, -0.24, 0.24)), rate_func=smooth)
    if anims:
        scene.play(*anims, run_time=left)
    end_scene(scene, started_at, target)


def end_scene(scene: Scene, started_at: float, target_seconds: float) -> None:
    """Finish on the configured frame boundary and fade everything out."""
    fps = float(scene.camera.frame_rate)
    fade_frames = round(cfg.TIMING["transition"] * fps)
    elapsed_frames = round((float(scene.time) - started_at) * fps)
    target_frames = round(target_seconds * fps)
    remaining_frames = target_frames - elapsed_frames - fade_frames
    key = getattr(scene, "_project_scene_key", "unknown")
    if remaining_frames < 0:
        import manim_scenes.common as common

        if common.CUE_TOLERANCE == float("inf"):
            remaining_frames = 0   # still-frame tools at 5 fps: frame rounding, not a real overrun
        else:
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


def add_background(scene: Scene) -> VGroup:
    """A faint, static Oceanic bubble layer shared by every chapter."""
    for mob in scene.mobjects:
        if getattr(mob, "_is_project_background", False):
            return mob
    bubbles = cfg.oceanic_bubbles()
    for part in bubbles.family_members_with_points():
        part.set_fill(opacity=float(part.get_fill_opacity()) * 0.35)
        part.set_stroke(opacity=float(part.get_stroke_opacity()) * 0.35)
    bubbles._is_project_background = True
    bubbles.set_z_index(-10)
    scene.add(bubbles)
    return bubbles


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


def chapter_kicker(key: str) -> str | None:
    """'CHAPTER 3' for the first scene of a YouTube chapter (the finale says so)."""
    firsts = [first for first, _ in cfg.YOUTUBE_CHAPTERS]
    if key not in firsts:
        return None
    index = firsts.index(key) + 1
    return f"CHAPTER {index}"


def heading(title: str, color: str = cfg.GOLD, size: int = 50, kicker: str | None = None) -> VGroup:
    """Gold scene title with shadow and glow, held three seconds then faded.
    A chapter's first scene carries a small cyan kicker ('CHAPTER 4') above it."""
    main = txt(title, size, color)
    fit_width(main, 13.6)
    shadow = main.copy().set_color(cfg.BG).set_opacity(0.85).shift(RIGHT * 0.05 + DOWN * 0.05)
    shadow.set_stroke(width=0)
    decorative(shadow)
    glow = main.copy().set_fill(opacity=0).set_stroke(color, width=12, opacity=0.14)
    decorative(glow)
    parts = [shadow, glow, main]
    if kicker:
        tag = txt(kicker, cfg.FONT["tiny"], cfg.CYAN)
        tag.next_to(main, UP, buff=0.14)
        rule_l = Line(LEFT * 0.9, ORIGIN, stroke_color=cfg.CYAN, stroke_width=3).next_to(tag, LEFT, buff=0.2)
        rule_r = Line(ORIGIN, RIGHT * 0.9, stroke_color=cfg.CYAN, stroke_width=3).next_to(tag, RIGHT, buff=0.2)
        parts += [rule_l, tag, rule_r]
    group = IntroHeading(*parts)
    group.move_to(UP * 3.86)
    if kicker:
        group.shift(DOWN * (group.get_top()[1] - 4.2))
    group.main = main
    return group


def caption(body: str, color: str = cfg.WHITE, size: int | None = None, y: float = -3.15) -> Text:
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
    pill.keep_in_frame = True
    group = VGroup(pill, label.move_to(pill))
    group.pill, group.label = pill, label
    return group


def eq_chip(latex: str | Sequence[str], color: str = cfg.WHITE, size: int | None = None,
            stroke: str | None = None) -> VGroup:
    """A rounded pill holding an equation."""
    label = eq(latex, size or cfg.FONT["body"], color)
    pill = RoundedRectangle(width=label.width + 0.7, height=label.height + 0.4, corner_radius=0.22,
                            stroke_color=stroke or color, stroke_width=3, fill_color=cfg.PANEL, fill_opacity=0.92)
    pill.keep_in_frame = True
    group = VGroup(pill, label.move_to(pill))
    group.pill, group.label = pill, label
    return group


def panel(width: float, height: float, color: str = cfg.MUTED, opacity: float = 0.82) -> RoundedRectangle:
    back = RoundedRectangle(width=width, height=height, corner_radius=0.22, stroke_color=color, stroke_width=2,
                            stroke_opacity=0.6, fill_color=cfg.PANEL, fill_opacity=opacity)
    back.keep_in_frame = True
    return back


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
    group.keep_in_frame = True
    return group.move_to(mob)


def boxed(mob: Mobject, color: str = cfg.RESULT, buff: float = 0.22) -> VGroup:
    """A result in a glowing box (the film's \\boxed{})."""
    group = VGroup(glow_frame(mob, color, buff=buff), mob)
    group.frame, group.body = group[0], mob
    return group


def title_card(big: str, small: str, color: str = cfg.GOLD) -> VGroup:
    """The film's title: a big warm line and a smaller cyan one, with an outline,
    an offset shadow and a soft glow."""
    line_one = Text(big, font=cfg.TITLE_FONT, weight=BOLD, font_size=96, color=color)
    line_two = Text(small, font=cfg.TITLE_FONT, weight=BOLD, font_size=50, color=cfg.CYAN)
    title = VGroup(line_one, line_two).arrange(DOWN, buff=0.3)
    fit_width(title, 13.4)
    line_one.set_stroke("#351F05", width=4, opacity=0.8, background=True)
    line_two.set_stroke("#06131B", width=3, opacity=0.8, background=True)
    shadow = title.copy().set_color(cfg.BG).set_opacity(0.9).shift(RIGHT * 0.09 + DOWN * 0.09)
    shadow.set_stroke(width=0)
    decorative(shadow)
    glow = line_one.copy().set_opacity(0.12).set_stroke(color, width=18, opacity=0.12)
    decorative(glow)
    card = VGroup(shadow, glow, title)
    card.title, card.shadow, card.glow = title, shadow, glow
    return card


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
    symbols and ``axes.ticks`` the tick numbers (decorative: read with the curve)."""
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
    decorative(ticks)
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
# Motion helpers and stage props
# ----------------------------------------------------------------------------


def turn_arrow(centre, radius: float, start: float, sweep: float, color: str = cfg.B_FIELD, width: float = 6,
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
# Props on a stage
# ----------------------------------------------------------------------------


def floor(stage: Stage, y: float = 0.0, reach: float = 6.0, step: float = 0.5, color: str = cfg.GRID,
          opacity: float = 0.3, centre=(0.0, 0.0)) -> Grid:
    grid = Grid((centre[0], y, centre[1]), (1, 0, 0), (0, 0, 1), (-reach, reach), (-reach, reach), step=step,
                major=4, color=color, opacity=opacity)
    stage.add_body(grid)
    return grid


def axis_line(stage: Stage, a, b, color: str = cfg.MUTED, opacity: float = 0.75, width: float = 3.0) -> Segment:
    line = Segment(a, b, color, width=width, opacity=opacity, dashed=True)
    stage.add_body(line)
    return line


# ----------------------------------------------------------------------------
# Numbers: always from the model, formatted the way they are spoken
# ----------------------------------------------------------------------------


def fx(value: float, decimals: int = 0) -> str:
    """On-screen number with exactly the digits the narrator says."""
    return qd.fixed(value, decimals)


def sci(value: float, digits: int = 1) -> str:
    """On-screen scientific notation matching ``qd.sci_words``: '7.3\\times10^{-5}'."""
    return qd.sci_tex(value, digits)


# ----------------------------------------------------------------------------
# Charges: electrons, ions, holes
# ----------------------------------------------------------------------------


def electron_dot(point=ORIGIN, radius: float = 0.08, color: str = cfg.ELECTRON) -> VGroup:
    """The film's electron: a small glowing blue dot."""
    return glow_dot(point, color, radius, reach=3.0)


def charge_sign(sign: str, point=ORIGIN, size: float = 0.22, color: str | None = None) -> VGroup:
    """A bold + or - mark (rose for +, blue for -)."""
    color = color or (cfg.POSITIVE if sign == "+" else cfg.ELECTRON)
    parts = [Line(LEFT * size, RIGHT * size)]
    if sign == "+":
        parts.append(Line(DOWN * size, UP * size))
    return VGroup(*parts).set_stroke(color, width=8).move_to(point)


# ----------------------------------------------------------------------------
# Scientists and their words
# ----------------------------------------------------------------------------

PORTRAIT_FILES = {p.stem for p in cfg.IMAGES.glob("*.jpg")}


def portrait(key: str, name: str, year: int | str, height: float = 3.4, note: str | None = None) -> Group:
    """A framed portrait (public-domain image, see assets/images/README.md),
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


def quote_card(lines: Sequence[str], who: str, width: float = 8.2, color: str = cfg.WHITE) -> VGroup:
    """An exact historical sentence on a panel: italic body, gold attribution."""
    body = VGroup(*[Text(line, font=cfg.FONT_FAMILY, slant=ITALIC, font_size=cfg.FONT["small"], color=color)
                    for line in lines]).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
    for line in body:
        line.set_stroke(cfg.BG, width=0.75, opacity=0.85, background=True)
    fit_width(body, width - 0.8)
    mark = Text("“", font=cfg.FONT_FAMILY, font_size=96, color=cfg.GOLD, weight=BOLD)
    decorative(mark)
    attribution = txt("— " + who, cfg.FONT["tiny"], cfg.GOLD)
    block = VGroup(body, attribution).arrange(DOWN, buff=0.28, aligned_edge=RIGHT)
    back = panel(max(width, block.width + 0.8), block.height + 0.8, cfg.GOLD, 0.9).move_to(block)
    mark.next_to(back.get_corner(UL), DR, buff=0.06).shift(UP * 0.18)
    card = VGroup(back, block, mark)
    card.body, card.attribution = body, attribution
    return card


# ----------------------------------------------------------------------------
# Bands and levels
# ----------------------------------------------------------------------------


def level(y: float, x0: float, x1: float, color: str = cfg.MATTER, width: float = 5) -> Line:
    return Line([x0, y, 0], [x1, y, 0], stroke_color=color, stroke_width=width)


# ----------------------------------------------------------------------------
# Field marks (2D)
# ----------------------------------------------------------------------------


def field_arrow(tail, tip, color: str = cfg.E_FIELD, width: float = 0.07, tip_len: float = 0.24,
                live: bool = True) -> VecArrow:
    return VecArrow(tail, tip, color, width=width, tip_len=tip_len, live=live)


def b_loop(centre, radius: float, color: str = cfg.B_FIELD, clockwise: bool = False, width: float = 4) -> VGroup:
    """A magnetic field loop with two arrowheads showing its sense."""
    centre = np.asarray(centre, dtype=float)
    circle = Circle(radius=radius, stroke_color=color, stroke_width=width, fill_opacity=0).move_to(centre)
    heads = VGroup()
    for a in (PI / 2, 3 * PI / 2):
        p = centre + radius * np.array([np.cos(a), np.sin(a), 0.0])
        d = np.array([-np.sin(a), np.cos(a), 0.0]) * (-1 if clockwise else 1)
        side = np.array([-d[1], d[0], 0.0])
        heads.add(Polygon(p + d * 0.16, p - d * 0.1 + side * 0.12, p - d * 0.1 - side * 0.12, stroke_width=0,
                          fill_color=color, fill_opacity=1))
    return VGroup(circle, heads)


def wave_curve(f: Callable[[float], float], x0: float, x1: float, color: str, *, y0: float = 0.0, scale_y: float = 1.0,
               x_offset: float = 0.0, width: float = 5, samples: int = 200, glow: bool = True) -> VGroup:
    """A glowing curve y = y0 + scale_y f(x) between screen x0 and x1."""
    xs = np.linspace(x0, x1, samples)
    pts = [np.array([x + x_offset, y0 + scale_y * f(x), 0.0]) for x in xs]
    core = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0).set_points_smoothly(pts)
    group = VGroup()
    if glow:
        group.add(core.copy().set_stroke(color, width=width * 3.2, opacity=0.14))
    group.add(core)
    group.core = core
    return group


def log_axis(lo: int, hi: int, length: float = 12.0, at=ORIGIN, tick_every: int = 2, label_size: int = 28) -> VGroup:
    """A horizontal powers-of-ten axis from 10^lo to 10^hi; ``axis.x_of(v)`` maps a value to screen x."""
    left = np.asarray(at, dtype=float) + LEFT * length / 2
    line = Line(left, left + RIGHT * length, stroke_color=cfg.MUTED, stroke_width=3)
    ticks = VGroup()
    for p in range(lo, hi + 1):
        x = left[0] + (p - lo) / (hi - lo) * length
        major = (p - lo) % tick_every == 0
        mark = Line([x, left[1] - (0.12 if major else 0.06), 0], [x, left[1] + (0.12 if major else 0.06), 0],
                    stroke_color=cfg.MUTED, stroke_width=2.5 if major else 1.5)
        ticks.add(mark)
        if major:
            ticks.add(eq(f"10^{{{p}}}", label_size / MATH_SCALE, cfg.MUTED).next_to(mark, DOWN, buff=0.12))
    decorative(ticks)
    axis = VGroup(line, ticks)
    axis.x_of = lambda v: left[0] + (np.log10(v) - lo) / (hi - lo) * length
    axis.y = left[1]
    return axis


# ----------------------------------------------------------------------------
# Closing card
# ----------------------------------------------------------------------------


def subscribe_card() -> VGroup:
    """The channel's closing card, in the house style."""
    thank_you = txt("THANK YOU FOR WATCHING", 40, cfg.CYAN)
    subscribe = Text("SUBSCRIBE", font_size=96, color=cfg.GOLD, weight=BOLD)
    subscribe.set_stroke("#351F05", width=3, opacity=0.75, background=True)
    rule = Line(LEFT * 3.4, RIGHT * 3.4, color=cfg.CYAN, stroke_width=6)
    tagline = VGroup(txt("Stay curious.", 44, cfg.WHITE),
                     txt("Keep following the physics and mathematics.", 36, cfg.CYAN)).arrange(DOWN, buff=0.16)
    card = VGroup(thank_you, subscribe, rule, tagline).arrange(DOWN, buff=0.34).move_to(ORIGIN)
    card.set_stroke("#06131B", width=4, opacity=0.9, background=True)
    card.thank_you, card.subscribe, card.rule, card.tagline = thank_you, subscribe, rule, tagline
    return card


# ----------------------------------------------------------------------------
# Fields: wireframe sheets and their excitations (always an analogy)
# ----------------------------------------------------------------------------


def packet(x: np.ndarray, z: np.ndarray, centre: float, amp: float, *, k: float = 3.2, width: float = 0.9,
           z0: float = 0.0, phase: float = 0.0) -> np.ndarray:
    """A localized ripple: a Gaussian envelope times a carrier wave (one quantum, drawn as a wave packet)."""
    d = x - centre
    dz = z - z0
    return amp * np.exp(-(d * d + dz * dz) / (2 * width ** 2)) * np.cos(k * d - phase)


def calm(x: np.ndarray, z: np.ndarray, clock: float, amp: float = 0.05) -> np.ndarray:
    """A faint, slow swell so no sheet is ever frozen."""
    return amp * np.sin(1.3 * x + 1.7 * clock) * np.cos(1.1 * z - 1.1 * clock)


def field_sheet(stage: Stage, height: Callable[[np.ndarray, np.ndarray], np.ndarray], color: str, *, y0: float = 0.0,
                span_x: float = 6.4, span_z: float = 2.6, nx: int = 64, nz: int = 15, heat_scale: float = 0.6,
                width: float = 2.0, opacity: float = 0.8, glow: bool = True, centre_x: float = 0.0,
                centre_z: float = 0.0, hot: str = cfg.WHITE, heat: Callable | None = None) -> Mesh:
    """A live field sheet over x in [-span_x, span_x], z in [-span_z, span_z] at height y0 + height(x, z).

    Where the sheet is displaced the lines heat toward white, so an excitation
    glows where it is. The sheet is drawn as lines only: it is a picture of a
    field's value, never a material surface."""
    xs = np.linspace(-span_x, span_x, nx) + centre_x
    zs = np.linspace(-span_z, span_z, nz) + centre_z
    X, Z = np.meshgrid(xs, zs)
    cache: dict[str, np.ndarray] = {}

    def heights() -> np.ndarray:
        cache["h"] = np.asarray(height(X, Z), dtype=float)
        return cache["h"]

    def grid() -> np.ndarray:
        return np.stack([X, y0 + heights(), Z], axis=-1)

    def default_heat() -> np.ndarray:
        return np.abs(cache.get("h", np.zeros_like(X))) / heat_scale

    mesh = Mesh(grid, color, heat=(lambda: heat(X, Z)) if heat else default_heat, hot=hot, width=width,
                opacity=opacity, glow=glow)
    mesh.X, mesh.Z = X, Z
    stage.add_body(mesh)
    return mesh


def wiggle_points(a, b, *, amp: float = 0.18, waves: float = 5.0, phase: float = 0.0, normal=(0.0, 1.0, 0.0),
                  samples: int = 90, envelope: bool = True) -> np.ndarray:
    """3D points of a wavy line from a to b (a photon drawn as a little wave train)."""
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    s = np.linspace(0, 1, samples)
    n = np.asarray(normal, dtype=float)
    span = b - a
    if np.linalg.norm(span) > 1e-9:
        d = span / np.linalg.norm(span)
        n = n - d * np.dot(n, d)
        n = n / max(np.linalg.norm(n), 1e-9)
    env = np.sin(np.pi * s) ** 0.6 if envelope else np.ones_like(s)
    return a + np.outer(s, span) + np.outer(amp * env * np.sin(2 * np.pi * waves * s + phase), n)


def helix(a, b, *, radius: float = 0.22, turns: float = 9.0, samples: int = 220, phase: float = 0.0) -> np.ndarray:
    """3D points of a coil spring from a to b."""
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    frame = mu.frame_from_axis(b - a)
    s = np.linspace(0, 1, samples)
    angle = 2 * np.pi * turns * s + phase
    return a + np.outer(s, b - a) + radius * (np.outer(np.cos(angle), frame[:, 0]) + np.outer(np.sin(angle), frame[:, 1]))


# ----------------------------------------------------------------------------
# Quantum ladders and operators (2D)
# ----------------------------------------------------------------------------


def ladder(count: int, *, x0: float = -2.0, x1: float = 2.0, y0: float = -2.6, step: float = 1.0,
           color: str = cfg.FIELD, labels: bool = True, label_side=LEFT, label_fmt: str = "n={n}",
           width: float = 6) -> VGroup:
    """Evenly spaced energy rungs n = 0..count-1 starting half a step above ``y0`` (the zero-point offset).

    ``ladder.rungs[n]`` is the n-th rung, ``ladder.y(n)`` its height; ``ladder.floor`` marks zero energy."""
    rungs, tags = VGroup(), VGroup()
    y_of = lambda n: y0 + step * pm.oscillator_level(n)  # noqa: E731
    for n in range(count):
        rung = Line([x0, y_of(n), 0], [x1, y_of(n), 0], stroke_color=color, stroke_width=width)
        rungs.add(rung)
        if labels:
            tag = eq(label_fmt.format(n=n), cfg.FONT["small"], cfg.MUTED)
            tag.next_to(rung, label_side, buff=0.25)
            tags.add(tag)
    floor_line = dashed_path([x0, y0, 0], [x1, y0, 0], cfg.MUTED, width=2.5, opacity=0.6)
    group = VGroup(floor_line, rungs, tags)
    group.rungs, group.tags, group.floor, group.y = rungs, tags, floor_line, y_of
    return group


def quantum_dot(point, color: str = cfg.PHOTON, radius: float = 0.13) -> VGroup:
    """One quantum sitting on a rung: a glowing bead."""
    return glow_dot(point, color, radius=radius, reach=2.6)


# ----------------------------------------------------------------------------
# Feynman diagrams (2D): a term in a calculation, never a photograph
# ----------------------------------------------------------------------------


def fermion_line(a, b, color: str = cfg.ELECTRON, width: float = 6, arrow: bool = True) -> VGroup:
    """A straight fermion line with a mid arrow showing the charge flow."""
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    line = Line(a, b, stroke_color=color, stroke_width=width)
    group = VGroup(line.copy().set_stroke(color, width=width * 3, opacity=0.14), line)
    if arrow:
        d = mu.unit(b - a)
        side = np.array([-d[1], d[0], 0.0])
        m = (a + b) / 2 + d * 0.14
        group.add(Polygon(m + d * 0.2, m - d * 0.14 + side * 0.17, m - d * 0.14 - side * 0.17, stroke_width=0,
                          fill_color=color, fill_opacity=1))
    return group


def photon_line(a, b, color: str = cfg.PHOTON, width: float = 5, waves: float | None = None,
                amp: float = 0.14) -> VGroup:
    """A wavy photon line between two 2D points."""
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    length = float(np.linalg.norm(b - a))
    waves = waves or max(2.0, round(length / 0.42))
    d = mu.unit(b - a)
    side = np.array([-d[1], d[0], 0.0])
    s = np.linspace(0, 1, 160)
    pts = a + np.outer(s, b - a) + np.outer(amp * np.sin(2 * np.pi * waves * s), side)
    core = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0).set_points_smoothly(pts)
    return VGroup(core.copy().set_stroke(color, width=width * 3, opacity=0.14), core)


def gluon_line(a, b, color: str = cfg.GLUON, width: float = 4.5, loops: int | None = None, radius: float = 0.16) -> VGroup:
    """A curly gluon line (a chain of small loops) between two 2D points."""
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    length = float(np.linalg.norm(b - a))
    loops = loops or max(3, int(length / 0.32))
    d = mu.unit(b - a)
    side = np.array([-d[1], d[0], 0.0])
    t = np.linspace(0, 1, loops * 24)
    ang = 2 * np.pi * loops * t
    # A prolate cycloid: steady progress along the line plus a circle that loops back on itself.
    pts = a + np.outer(t, b - a) - np.outer(0.9 * radius * np.sin(ang), d) + np.outer(radius * (1 - np.cos(ang)), side)
    core = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0).set_points_smoothly(pts)
    return VGroup(core.copy().set_stroke(color, width=width * 3, opacity=0.14), core)


def vertex(point, color: str = cfg.WHITE, radius: float = 0.1) -> VGroup:
    return glow_dot(point, color, radius=radius, reach=2.4)


# ----------------------------------------------------------------------------
# Particles as tiles and beads (2D)
# ----------------------------------------------------------------------------


def tile(symbol: str, name: str, color: str, size: float = 1.85, symbol_size: int = 64) -> VGroup:
    """A Standard Model tile: a rounded square with a big symbol and a small name."""
    box = RoundedRectangle(width=size, height=size, corner_radius=0.16, stroke_color=color, stroke_width=3.5,
                           fill_color=cfg.PANEL, fill_opacity=0.92)
    sym = eq(symbol, symbol_size / MATH_SCALE, color)
    fit_inside(sym, size * 0.8, size * 0.52)
    sym.move_to(box.get_center() + UP * size * 0.1)
    label = txt(name, cfg.FONT["tiny"], cfg.WHITE)
    fit_width(label, size * 0.9)
    label.move_to(box.get_center() + DOWN * size * 0.32)
    group = VGroup(box, sym, label)
    group.box, group.symbol, group.label = box, sym, label
    for part in (sym, label):
        for member in part.get_family():
            member._tile_label = True
    return group


def spin_arrow(point, up: bool = True, color: str = cfg.ELECTRON, length: float = 0.9) -> VGroup:
    """A spin: a bead with a bold arrow up or down through it."""
    point = np.asarray(point, dtype=float)
    d = UP if up else DOWN
    arrow = Arrow(point - d * length / 2, point + d * length / 2, buff=0, stroke_width=9, color=color,
                  max_tip_length_to_length_ratio=0.38)
    return VGroup(bead(point, color, 0.2, glow=0.8), arrow)


def particle(point, color: str, symbol: str | None = None, radius: float = 0.3) -> VGroup:
    """A 2D particle bead with an optional symbol beside it."""
    group = VGroup(bead(point, color, radius, glow=0.9))
    if symbol:
        group.add(eq(symbol, cfg.FONT["label"], color).next_to(group[0], DOWN, buff=0.18))
    return group


def zoom_ring(point, radius: float, color: str = cfg.CYAN) -> VGroup:
    """The film's 'look closer' lens: a glowing ring."""
    ring = Circle(radius=radius, stroke_color=color, stroke_width=5, fill_opacity=0).move_to(point)
    glow = Circle(radius=radius, stroke_color=color, stroke_width=18, stroke_opacity=0.15, fill_opacity=0).move_to(point)
    return VGroup(glow, ring)


# ----------------------------------------------------------------------------
# Shared props: the hand and a hadron (reused from the opening to the finale)
# ----------------------------------------------------------------------------


def hand_shape(height: float = 4.6) -> VMobject:
    """A stylized open hand: palm, four fingers and a thumb, merged into one outline."""
    palm = RoundedRectangle(width=2.5, height=2.7, corner_radius=0.95)
    parts = [palm]
    for x, h, tilt in ((-0.86, 1.75, 0.10), (-0.29, 2.15, 0.03), (0.29, 2.05, -0.03), (0.84, 1.6, -0.10)):
        finger = RoundedRectangle(width=0.54, height=h, corner_radius=0.27)
        finger.move_to([x, 1.1 + h / 2 - 0.25, 0]).rotate(tilt, about_point=[x, 1.0, 0])
        parts.append(finger)
    thumb = RoundedRectangle(width=0.6, height=1.7, corner_radius=0.3).move_to([-1.3, -0.35, 0])
    thumb.rotate(0.7, about_point=[-1.0, -0.9, 0])
    parts.append(thumb)
    hand = Union(*parts)
    hand.set_fill(cfg.BLUE, opacity=0.14).set_stroke(cfg.CYAN, width=5)
    hand.scale_to_fit_height(height)
    return hand


def hadron(stage: Stage, centre, names, clock: Knob, seed: int) -> None:
    centre = np.asarray(centre, dtype=float)
    colours = (cfg.COLOR_R, cfg.COLOR_G, cfg.COLOR_B)
    balls = []
    for k, (name, colour) in enumerate(zip(names, colours)):
        a = np.pi / 2 + 2 * np.pi * k / 3
        base = np.array([1.05 * np.cos(a), 1.05 * np.sin(a), 0.35 * np.sin(2 * a)])
        ball = Ball(lambda base=base, k=k: centre + mu.rotation_y(0.5 * clock.value) @ base * (1 + 0.06 * np.sin(2.1 * clock.value + 2 * k)),
                    0.42, colour, name)
        balls.append(ball)
        stage.add_body(ball)
    for k in range(3):
        a, b = balls[k], balls[(k + 1) % 3]
        stage.add_body(Tube(lambda a=a, b=b, k=k: helix(a.where(), b.where(), radius=0.12, turns=6, samples=120,
                                                        phase=5 * clock.value + k), cfg.GLUON, width=5, opacity=0.9))
    rng = np.random.default_rng(seed)
    base = rng.normal(size=(160, 3))
    base = base / np.linalg.norm(base, axis=1, keepdims=True) * (rng.uniform(0, 1, (160, 1)) ** 0.5) * 1.7
    phase = rng.uniform(0, 2 * np.pi, 160)
    sea = GlowDots(lambda: centre + (base * (1 + 0.08 * np.sin(3 * clock.value + phase))[:, None]) @ mu.rotation_y(0.5 * clock.value).T, cfg.GLUON, radius=0.03,
                   alpha=lambda: 0.25 + 0.7 * np.clip(np.sin(2.3 * clock.value + phase), 0, 1), reach=3.0)
    stage.add_body(sea)


__all__ = [name for name in dir() if not name.startswith("_")] + ["cfg", "pm", "mu", "qd", "np", "SimpleNamespace"]
