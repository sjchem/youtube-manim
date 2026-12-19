"""Props for the lesson: graphs, live redrawn curves, width brackets, the
squeeze pair (a packet above its spectrum), spectrum bars, the electron, the
three suspects, a cricket ball, a speaker and the synthesized sounds.

Every graph maps data to the screen through one function, ``Graph.p(x, y)``,
so ``utils.visual_contract_audit`` can check a drawing (a packet's width, a
bracket's ends, a bar's height) against ``utils.uncertainty_models`` without
rendering.

Colour = quantity (see ``config.py``): ψ white; position and Δx teal;
momentum, wavenumber, Δp and Δk gold; |ψ|² and detections purple; component
waves by wavenumber (indigo → sky → amber → salmon); angles cyan; light
orange; results and the ħ/2 floor green; traps red.
"""

from __future__ import annotations

import os

from manim_scenes.common import *
from manim_scenes.stage3d import _LiveMixin, Param
from utils.uncertainty_data import fixed, sci_tex


# ----------------------------------------------------------------------------
# A function graph (x across, value up)
# ----------------------------------------------------------------------------


class Graph:
    """Axes for y = f(x): ``origin`` is where (0, 0) sits on screen; units are screen units per 1."""

    def __init__(self, origin=ORIGIN, x_unit: float = 1.0, y_unit: float = 1.0, x_range=(0, 1), y_range=(-1, 1), *,
                 x_label: str = "x", y_label: str = "", x_ticks: Sequence[float] = (), y_ticks: Sequence[float] = (),
                 tick_size: int = 30, label_color: str = cfg.MUTED, axis_color: str = cfg.MUTED,
                 tick_tex: dict | None = None, arrows: bool = True, y_axis: bool = True, axis_at: float = 0.0) -> None:
        self.origin = np.array(origin, dtype=float)
        self.xu, self.yu = float(x_unit), float(y_unit)
        self.x_range, self.y_range = tuple(x_range), tuple(y_range)
        x0, x1 = self.x_range
        y0, y1 = self.y_range
        if arrows:
            self.x_axis = Arrow(self.p(x0, axis_at), self.p(x1, axis_at) + RIGHT * 0.35, buff=0, stroke_color=axis_color,
                                stroke_width=3.2, tip_length=0.22, max_tip_length_to_length_ratio=0.05)
        else:
            self.x_axis = Line(self.p(x0, axis_at), self.p(x1, axis_at), stroke_color=axis_color, stroke_width=3.2)
        self.axes = VGroup(self.x_axis)
        if y_axis:
            self.y_axis = Line(self.p(x0, y0), self.p(x0, y1), stroke_color=axis_color, stroke_width=3.2)
            self.axes.add(self.y_axis)
        self.names = VGroup()
        if x_label:
            self.names.add(eq(x_label, cfg.FONT["small"], label_color).next_to(self.x_axis.get_end(), DOWN, buff=0.14)
                           .align_to(self.x_axis.get_end(), RIGHT))
        if y_label and y_axis:
            self.names.add(eq(y_label, cfg.FONT["small"], label_color).next_to(self.y_axis.get_end(), UP, buff=0.12))
        self.ticks = VGroup()
        tick_tex = tick_tex or {}
        for x in x_ticks:
            mark = Line(self.p(x, axis_at) + DOWN * 0.08, self.p(x, axis_at) + UP * 0.08, stroke_color=cfg.MUTED,
                        stroke_width=3)
            label = tick_tex.get(x, fixed(x, 0 if float(x).is_integer() else 1))
            self.ticks.add(mark, eq(label, tick_size / MATH_SCALE, cfg.MUTED).next_to(mark, DOWN, buff=0.1))
        self.group = VGroup(self.axes, self.names, self.ticks)

    # --- geometry ---------------------------------------------------------------------------------------------------
    def p(self, x: float, y: float = 0.0) -> np.ndarray:
        return self.origin + np.array([x * self.xu, y * self.yu, 0.0])

    def xy(self, point) -> tuple[float, float]:
        d = np.asarray(point, dtype=float) - self.origin
        return float(d[0] / self.xu), float(d[1] / self.yu)

    # --- drawing ----------------------------------------------------------------------------------------------------
    def path(self, f: Callable, x0: float | None = None, x1: float | None = None, samples: int = 400) -> VMobject:
        x0 = self.x_range[0] if x0 is None else x0
        x1 = self.x_range[1] if x1 is None else x1
        xs = np.linspace(x0, x1, max(int(samples), 2))
        ys = np.asarray(f(xs), dtype=float) * np.ones_like(xs)
        pts = np.column_stack([self.origin[0] + xs * self.xu, self.origin[1] + ys * self.yu, np.zeros_like(xs)])
        return VMobject(fill_opacity=0).set_points_as_corners(pts)

    def curve(self, f: Callable, color: str, width: float = 5, *, x0: float | None = None, x1: float | None = None,
              samples: int = 400, glow: bool = True, opacity: float = 1.0) -> VGroup:
        core = self.path(f, x0, x1, samples).set_stroke(color, width=width, opacity=opacity)
        group = VGroup()
        if glow:
            group.add(core.copy().set_stroke(color, width=width * 3.0, opacity=0.13 * opacity))
        group.add(core)
        group.core = core
        return group

    def fill(self, f: Callable, color: str, opacity: float = 0.35, *, x0: float | None = None, x1: float | None = None,
             samples: int = 300, base: float = 0.0) -> VMobject:
        """The area between y = f(x) and y = base, as one filled polygon."""
        x0 = self.x_range[0] if x0 is None else x0
        x1 = self.x_range[1] if x1 is None else x1
        xs = np.linspace(x0, x1, samples)
        ys = np.asarray(f(xs), dtype=float) * np.ones_like(xs)
        pts = [self.p(x0, base)] + [self.p(x, y) for x, y in zip(xs, ys)] + [self.p(x1, base)]
        return Polygon(*pts, stroke_width=0, fill_color=color, fill_opacity=opacity)

    def hline(self, y: float, color: str = cfg.MUTED, width: float = 3, opacity: float = 0.8, dashed: bool = True,
              x0: float | None = None, x1: float | None = None) -> VMobject:
        a = self.p(self.x_range[0] if x0 is None else x0, y)
        b = self.p(self.x_range[1] if x1 is None else x1, y)
        if dashed:
            return dashed_path(a, b, color, width, opacity)
        return Line(a, b, stroke_color=color, stroke_width=width, stroke_opacity=opacity)

    def vline(self, x: float, y0: float, y1: float, color: str = cfg.MUTED, width: float = 3, opacity: float = 0.8,
              dashed: bool = True) -> VMobject:
        if dashed:
            return dashed_path(self.p(x, y0), self.p(x, y1), color, width, opacity)
        return Line(self.p(x, y0), self.p(x, y1), stroke_color=color, stroke_width=width, stroke_opacity=opacity)


# ----------------------------------------------------------------------------
# Live drawing with its own fade
# ----------------------------------------------------------------------------


def _scale_opacity(mob: Mobject, alpha: float) -> None:
    for m in mob.family_members_with_points():
        if isinstance(m, VMobject):
            m.fill_rgbas[:, 3] *= alpha
            m.stroke_rgbas[:, 3] *= alpha
            if len(m.background_stroke_rgbas):
                m.background_stroke_rgbas[:, 3] *= alpha


class LiveDraw(_LiveMixin, VGroup):
    """Rebuilt from ``build()`` every frame (never accumulated), with an ``alpha``
    the scene tweens via ``fade_to`` — never FadeIn a live object.

    The draw tree changes each frame, so the scene must render this object's
    current children (``_live_draw_order``)."""

    def __init__(self, build: Callable[[], Mobject], alpha: float = 1.0) -> None:
        super().__init__()
        self.build, self.alpha = build, float(alpha)
        self._live_draw_order = True
        self.refresh()
        self.add_updater(lambda m: m.refresh() if m._live else None)

    def refresh(self) -> "LiveDraw":
        if self.alpha <= 0.004:
            self.submobjects = []
            return self
        made = self.build()
        if self.alpha < 0.999:
            _scale_opacity(made, self.alpha)
        self.submobjects = [made]
        return self

    def fade_to(self, value: float, **kwargs) -> Param:
        return Param(self, lambda: self.alpha, lambda v: setattr(self, "alpha", v), value, **kwargs)


def stop(*mobs: Mobject) -> None:
    """Clear updaters on a live object (it stays as last drawn) before FadeOut / clear()."""
    for mob in mobs:
        for member in mob.get_family():
            member.clear_updaters()


# ----------------------------------------------------------------------------
# Width brackets (Δx, Δk)
# ----------------------------------------------------------------------------


def bracket(a, b, color: str, label: str | None = None, *, size: int | None = None, tick: float = 0.16,
            label_side=DOWN, buff: float = 0.16, width: float = 5) -> VGroup:
    """A horizontal span from a to b with end ticks, a soft glow and an optional label beneath."""
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    line = Line(a, b, stroke_color=color, stroke_width=width)
    glow = line.copy().set_stroke(color, width=width * 3.2, opacity=0.16)
    ends = VGroup(Line(a + UP * tick, a + DOWN * tick, stroke_color=color, stroke_width=width),
                  Line(b + UP * tick, b + DOWN * tick, stroke_color=color, stroke_width=width))
    group = VGroup(glow, line, ends)
    if label:
        tag = eq(label, size or cfg.FONT["label"], color).next_to(line, label_side, buff=buff)
        group.add(tag)
        group.tag = tag
    return group


# ----------------------------------------------------------------------------
# The squeeze pair: a packet in space above its spread of wavenumbers
# ----------------------------------------------------------------------------


class SqueezePair:
    """Two graphs that share one knob, ``sigma`` (Δx). The top shows the packet
    (ψ white inside a teal envelope, a teal Δx bracket); the bottom shows its
    wavenumber spread (a gold bell with a gold Δk bracket)."""

    def __init__(self, *, top=(0, 1.2, 0), bottom=(0, -2.3, 0), half_x: float = 6.0, x_unit: float = 1.0,
                 half_k: float = 4.0, k_unit: float = 1.45, y_unit: float = 1.15, k_height: float = 1.3, k0: float = 6.0,
                 sigma: float = 1.0, labels: bool = True, show_brackets: bool = True) -> None:
        self.knob = Knob(sigma)
        self.k0, self.half_x, self.half_k = k0, half_x, half_k
        self.top = Graph(top, x_unit=x_unit, y_unit=y_unit, x_range=(-half_x, half_x), y_range=(-1.1, 1.1),
                         x_label="x" if labels else "", y_axis=False)
        self.bottom = Graph(bottom, x_unit=k_unit, y_unit=k_height, x_range=(-half_k, half_k), y_range=(0, 1.1),
                            x_label="k" if labels else "", y_axis=False, arrows=True)
        self.show_brackets = show_brackets

    def packet(self) -> "pm.Packet":
        return pm.Packet(sigma=self.knob(), k0=self.k0)

    def wave(self) -> LiveDraw:
        def build():
            P = self.packet()
            env = VGroup(self.top.path(P.envelope, samples=260).set_stroke(cfg.X_COLOR, 3, 0.85),
                         self.top.path(lambda x: -P.envelope(x), samples=260).set_stroke(cfg.X_COLOR, 3, 0.85))
            return VGroup(env, self.top.curve(P.wave, cfg.PSI, 4, samples=900))
        return LiveDraw(build)

    def spectrum(self) -> LiveDraw:
        def build():
            P = self.packet()
            f = lambda u: P.spectrum(u + self.k0)
            return VGroup(self.bottom.fill(f, cfg.K_COLOR, 0.28), self.bottom.curve(f, cfg.K_COLOR, 4, samples=300))
        return LiveDraw(build)

    def dx_bracket(self, y: float = -1.35, label: str | None = r"\Delta x") -> LiveDraw:
        def build():
            s = self.knob()
            return bracket(self.top.p(-s, y), self.top.p(s, y), cfg.X_COLOR, label, label_side=RIGHT, buff=0.22)
        return LiveDraw(build)

    def dk_bracket(self, y: float = -0.32, label: str | None = r"\Delta k") -> LiveDraw:
        def build():
            d = 1 / (2 * self.knob())
            return bracket(self.bottom.p(-d, y), self.bottom.p(d, y), cfg.K_COLOR, label, label_side=RIGHT,
                           buff=0.22)
        return LiveDraw(build)


def squeeze_arrows(centre, gap: float, color: str = cfg.X_COLOR, inward: bool = True) -> VGroup:
    """Two short arrows pressing in on (or pulling out from) a packet."""
    c = np.asarray(centre, dtype=float)
    out = VGroup()
    for side in (-1, 1):
        a = c + RIGHT * side * (gap + 0.9)
        b = c + RIGHT * side * (gap + 0.15)
        if not inward:
            a, b = b, a
        out.add(Arrow(a, b, buff=0, stroke_color=color, stroke_width=7, tip_length=0.26,
                      max_tip_length_to_length_ratio=0.4))
    return out


# ----------------------------------------------------------------------------
# Spectrum bars
# ----------------------------------------------------------------------------


def spectrum_bars(graph: Graph, ks: Sequence[float], sizes: Sequence[float], *, k0: float, top: float,
                  height: float = 1.0, bar_width: float = 0.18) -> VGroup:
    """One bar per component wave, at k − k0 on the graph, height ∝ size, coloured by place in the band."""
    ks, sizes = np.asarray(ks, dtype=float), np.asarray(sizes, dtype=float)
    lo, hi = ks.min(), ks.max()
    group = VGroup()
    for k, s in zip(ks, sizes):
        u = 0.5 if hi - lo < 1e-9 else (k - lo) / (hi - lo)
        h = max(height * s / top, 0.02)
        base = graph.p(k - k0, 0)
        group.add(Rectangle(width=bar_width, height=h * graph.yu, stroke_width=0, fill_color=cfg.wave_color(u),
                            fill_opacity=0.92).move_to(base + UP * h * graph.yu / 2))
    return group


# ----------------------------------------------------------------------------
# Little actors
# ----------------------------------------------------------------------------


def electron(point=ORIGIN, radius: float = 0.12) -> VGroup:
    """A glowing electron: bright core, sky-blue halo."""
    return glow_dot(point, cfg.SKY, radius, reach=3.6)


def cricket_ball(point=ORIGIN, radius: float = 0.45) -> VGroup:
    """A red leather ball with a cream seam, lit like the projected spheres."""
    body = bead(ORIGIN, "#C0392B", radius)
    seam = VGroup(*[Arc(radius=radius * 0.92, start_angle=PI / 2 + 0.55, angle=PI - 1.1, stroke_color="#F3E6C8",
                        stroke_width=2.6).shift(RIGHT * d * radius * 0.08) for d in (-1, 1)])
    seam.rotate(-0.5, about_point=ORIGIN)
    stitches = VGroup()
    for k in range(7):
        a = PI / 2 + 0.6 + k * (PI - 1.2) / 6
        p = radius * 0.92 * np.array([np.cos(a), np.sin(a), 0])
        stitches.add(Line(p + LEFT * 0.04, p + RIGHT * 0.04, stroke_color="#F3E6C8", stroke_width=2))
    stitches.rotate(-0.5, about_point=ORIGIN)
    return VGroup(body, seam, stitches).move_to(point)


def microscope_icon(color: str = cfg.MUTED, size: float = 1.0) -> VGroup:
    tube = RoundedRectangle(width=0.32 * size, height=1.0 * size, corner_radius=0.06, stroke_color=color, stroke_width=4,
                            fill_color=cfg.PANEL, fill_opacity=1).rotate(0.45)
    eyepiece = Rectangle(width=0.22 * size, height=0.22 * size, stroke_color=color, stroke_width=4).move_to(
        tube.get_center() + np.array([-0.27, 0.52, 0]) * size).rotate(0.45)
    stage_ = Line(LEFT * 0.55 * size, RIGHT * 0.55 * size, stroke_color=color, stroke_width=5).shift(DOWN * 0.62 * size)
    arm = VMobject(stroke_color=color, stroke_width=5).set_points_as_corners(
        [np.array([0.45, -0.62, 0]) * size, np.array([0.45, 0.25, 0]) * size, np.array([0.15, 0.32, 0]) * size])
    base = Line(LEFT * 0.4 * size, RIGHT * 0.65 * size, stroke_color=color, stroke_width=7).shift(DOWN * 0.95 * size)
    post = Line(np.array([0.45, -0.62, 0]) * size, np.array([0.45, -0.95, 0]) * size, stroke_color=color, stroke_width=5)
    return VGroup(tube, eyepiece, stage_, arm, base, post)


def photon_icon(color: str = cfg.PHOTON, size: float = 1.0) -> VGroup:
    """A wiggly light ray hitting a dot that recoils."""
    xs = np.linspace(-0.9, -0.15, 60)
    wig = VMobject(stroke_color=color, stroke_width=4).set_points_smoothly(
        [np.array([x, 0.12 * np.sin(18 * x), 0]) * size for x in xs])
    dot = electron(RIGHT * 0.25 * size, 0.1 * size)
    kick = Arrow(RIGHT * 0.35 * size, np.array([0.85, 0.45, 0]) * size, buff=0, stroke_color=cfg.SKY, stroke_width=5,
                 tip_length=0.18)
    return VGroup(wig, dot, kick)


def wave_icon(color: str = cfg.PSI, size: float = 1.0) -> VGroup:
    P = pm.Packet(sigma=0.32, k0=14.0)
    xs = np.linspace(-1, 1, 200)
    line = VMobject(stroke_color=color, stroke_width=4).set_points_as_corners(
        [np.array([x, 0.5 * P.wave(x), 0]) * size for x in xs])
    env = VMobject(stroke_color=cfg.X_COLOR, stroke_width=2.5, stroke_opacity=0.8).set_points_as_corners(
        [np.array([x, 0.5 * P.envelope(x), 0]) * size for x in xs])
    return VGroup(env, line)


def suspect_cards(width: float = 3.9, height: float = 3.3, gap: float = 0.45, y: float = -0.2) -> VGroup:
    """The three suspects: clumsy instruments, looking disturbs it, nature itself."""
    names = (("clumsy", "instruments"), ("looking", "disturbs it"), ("built into", "nature itself"))
    icons = (microscope_icon(cfg.MUTED, 1.0), photon_icon(cfg.PHOTON, 1.15), wave_icon(cfg.PSI, 1.25))
    cards = VGroup()
    for (a, b), icon in zip(names, icons):
        back = panel(width, height, cfg.MUTED, 0.95)
        words = VGroup(txt(a, cfg.FONT["small"], cfg.WHITE), txt(b, cfg.FONT["small"], cfg.WHITE)).arrange(DOWN, buff=0.1)
        icon.move_to(back.get_center() + UP * 0.55)
        words.move_to(back.get_center() + DOWN * 0.95)
        card = VGroup(back, icon, words)
        card.back, card.icon, card.words = back, icon, words
        cards.add(card)
    cards.arrange(RIGHT, buff=gap).move_to([0, y, 0])
    return cards


# ----------------------------------------------------------------------------
# Sound: a speaker icon and the synthesized tones
# ----------------------------------------------------------------------------


def speaker(color: str = cfg.WHITE, size: float = 0.5) -> VGroup:
    """A small loudspeaker with two sound arcs."""
    box = Rectangle(width=0.32 * size, height=0.5 * size, stroke_width=0, fill_color=color, fill_opacity=1)
    cone = Polygon([0.16 * size, 0.25 * size, 0], [0.62 * size, 0.62 * size, 0], [0.62 * size, -0.62 * size, 0],
                   [0.16 * size, -0.25 * size, 0], stroke_width=0, fill_color=color, fill_opacity=1)
    box.move_to([0, 0, 0])
    arcs = VGroup(*[Arc(radius=r * size, start_angle=-0.7, angle=1.4, stroke_color=color, stroke_width=5,
                        arc_center=[0.62 * size, 0, 0]) for r in (0.35, 0.65)])
    icon = VGroup(box, cone, arcs)
    icon.arcs = arcs
    return icon


SOUND_DIR = cfg.PROJECT_ROOT / "assets" / "sounds"


def play_tone(scene: Scene, name: str, gain: float = -8.0) -> None:
    """Add a synthesized sound (``utils.tones``) at the current moment of a real render.

    The audits drive scenes with renderers that never write video; they skip the sound."""
    path = SOUND_DIR / f"{name}.wav"
    renderer = type(getattr(scene, "renderer", None)).__name__
    if renderer not in {"CairoRenderer", "OpenGLRenderer"} or not path.is_file() or os.environ.get("LESSON_MUTE"):
        return
    scene.add_sound(str(path), gain=gain)


def pulse(icon: VGroup, color: str | None = None, **kwargs) -> Animation:
    """The speaker's arcs ripple outward once."""
    return Indicate(icon.arcs, color=color or icon.arcs[0].get_stroke_color(), scale_factor=1.25, **kwargs)


def early(fraction: float = 0.25):
    """A rate function that finishes in the first ``fraction`` of a longer play."""
    return lambda a: smooth(min(a / fraction, 1.0))


# ----------------------------------------------------------------------------
# Small helpers
# ----------------------------------------------------------------------------


def note(text: str, at=None, size: int | None = None) -> Text:
    """A muted honesty label: 'illustrative', 'slow motion', 'schematic'."""
    label = txt(text, size or cfg.FONT["tiny"], cfg.MUTED)
    if at is not None:
        label.move_to(at)
    return label


def faint(mob: Mobject, opacity: float = 0.3) -> Mobject:
    """Stroke-only fade (set_opacity would fill open curves)."""
    for m in mob.family_members_with_points():
        m.set_stroke(opacity=opacity * (m.get_stroke_opacity() or 1))
        if m.get_fill_opacity():
            m.set_fill(opacity=opacity * m.get_fill_opacity())
    return mob


def histogram_bars(graph: Graph, counts: Sequence[int], edges: Sequence[float], color: str, *, top: float,
                   opacity: float = 0.75, gap: float = 0.06) -> VGroup:
    """Histogram columns on a graph: column height = count / top (graph units)."""
    group = VGroup()
    for c, a, b in zip(counts, edges[:-1], edges[1:]):
        h = c / top
        if h <= 0:
            group.add(VMobject())
            continue
        w = (b - a) * graph.xu - gap
        group.add(Rectangle(width=w, height=h * graph.yu, stroke_color=color, stroke_width=1.5, fill_color=color,
                            fill_opacity=opacity).move_to(graph.p((a + b) / 2, h / 2)))
    return group


__all__ = [name for name in dir() if not name.startswith("_")] + ["cfg", "pm", "mu", "rd", "np", "SimpleNamespace"]
