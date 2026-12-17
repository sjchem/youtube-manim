"""Props for the lesson: graphs, the complex plane, chains of clocks, the fan,
the speaker, detail switches and the camera ring.

Every graph maps data to the screen through one function, ``Graph.p(t, y)``,
and every clock picture through ``Plane.p(z)``, so
``utils.visual_contract_audit`` can check a drawing (a frozen clock, a traced
path, a partial sum) against ``utils.fourier_models`` without rendering.

Colour = quantity (see ``config.py``): the pattern white; clocks by speed
(1× indigo, 2× cyan, 3× gold, 5× coral); the turning camera teal; averages and
survivors green; angles rose; mismatches and overshoots red.
"""

from __future__ import annotations

import os

from manim_scenes.common import *
from manim_scenes.stage3d import _LiveMixin, Param
from utils.fourier_data import fixed, frac_tex


# ----------------------------------------------------------------------------
# A function graph (t across, value up)
# ----------------------------------------------------------------------------


class Graph:
    """Axes for y = f(t): ``origin`` is where (0, 0) sits on screen; units are screen units per 1."""

    def __init__(self, origin=ORIGIN, x_unit: float = 1.0, y_unit: float = 1.0, x_range=(0, 1), y_range=(-1, 1), *,
                 x_label: str = "t", y_label: str = "", x_ticks: Sequence[float] = (), y_ticks: Sequence[float] = (),
                 grid: bool = False, tick_size: int = 30, label_color: str = cfg.MUTED, axis_color: str = cfg.MUTED,
                 tick_tex: dict | None = None, y_tick_tex: dict | None = None, arrows: bool = True) -> None:
        self.origin = np.array(origin, dtype=float)
        self.xu, self.yu = float(x_unit), float(y_unit)
        self.x_range, self.y_range = tuple(x_range), tuple(y_range)
        x0, x1 = self.x_range
        y0, y1 = self.y_range
        self.grid = VGroup()
        if grid:
            for y in np.arange(np.ceil(y0 * 2) / 2, y1 + 1e-9, 0.5):
                if abs(y) > 1e-9:
                    self.grid.add(Line(self.p(x0, y), self.p(x1, y), stroke_color=cfg.GRID, stroke_width=1.3,
                                       stroke_opacity=0.4))
        if arrows:
            self.x_axis = Arrow(self.p(x0, 0), self.p(x1, 0) + RIGHT * 0.35, buff=0, stroke_color=axis_color,
                                stroke_width=3.2, tip_length=0.22, max_tip_length_to_length_ratio=0.05)
        else:
            self.x_axis = Line(self.p(x0, 0), self.p(x1, 0), stroke_color=axis_color, stroke_width=3.2)
        self.y_axis = Line(self.p(x0, y0), self.p(x0, y1), stroke_color=axis_color, stroke_width=3.2)
        self.axes = VGroup(self.x_axis, self.y_axis)
        self.names = VGroup()
        if x_label:
            self.names.add(eq(x_label, cfg.FONT["small"], label_color).next_to(self.x_axis.get_end(), DOWN, buff=0.14)
                           .align_to(self.x_axis.get_end(), RIGHT))
        if y_label:
            self.names.add(eq(y_label, cfg.FONT["small"], label_color).next_to(self.y_axis.get_end(), UP, buff=0.12))
        self.ticks = VGroup()
        tick_tex = tick_tex or {}
        y_tick_tex = y_tick_tex or {}
        for x in x_ticks:
            mark = Line(self.p(x, 0) + DOWN * 0.08, self.p(x, 0) + UP * 0.08, stroke_color=cfg.MUTED, stroke_width=3)
            label = tick_tex.get(x, fixed(x, 0 if float(x).is_integer() else 2))
            self.ticks.add(mark, eq(label, tick_size / MATH_SCALE, cfg.MUTED).next_to(mark, DOWN, buff=0.1))
        for y in y_ticks:
            mark = Line(self.p(x0, y) + LEFT * 0.08, self.p(x0, y) + RIGHT * 0.08, stroke_color=cfg.MUTED, stroke_width=3)
            label = y_tick_tex.get(y, fixed(y, 0 if float(y).is_integer() else 1))
            self.ticks.add(mark, eq(label, tick_size / MATH_SCALE, cfg.MUTED).next_to(mark, LEFT, buff=0.1))
        self.group = VGroup(self.grid, self.axes, self.names, self.ticks)

    # --- geometry ---------------------------------------------------------------------------------------------------
    def p(self, x: float, y: float = 0.0) -> np.ndarray:
        return self.origin + np.array([x * self.xu, y * self.yu, 0.0])

    def xy(self, point) -> tuple[float, float]:
        d = np.asarray(point, dtype=float) - self.origin
        return float(d[0] / self.xu), float(d[1] / self.yu)

    # --- drawing ----------------------------------------------------------------------------------------------------
    def path(self, f: Callable, x0: float, x1: float, samples: int = 400) -> VMobject:
        xs = np.linspace(x0, x1, max(int(samples), 2))
        ys = np.asarray(f(xs), dtype=float)
        pts = np.column_stack([self.origin[0] + xs * self.xu, self.origin[1] + ys * self.yu, np.zeros_like(xs)])
        return VMobject(fill_opacity=0).set_points_as_corners(pts)

    def curve(self, f: Callable, x0: float, x1: float, color: str, width: float = 6, *, samples: int = 400,
              glow: bool = True, opacity: float = 1.0) -> VGroup:
        core = self.path(f, x0, x1, samples).set_stroke(color, width=width, opacity=opacity)
        group = VGroup()
        if glow:
            group.add(core.copy().set_stroke(color, width=width * 3.0, opacity=0.13 * opacity))
        group.add(core)
        group.core = core
        return group

    def trace(self, f: Callable, upto: Callable[[], float], color: str, width: float = 6, *, start: float | None = None,
              samples_per_unit: int = 400, glow: bool = True) -> VGroup:
        """A curve drawn from ``start`` up to ``upto()``: rebuilt every frame from the model (never accumulated)."""
        x_start = self.x_range[0] if start is None else start

        def make():
            x1 = float(np.clip(upto(), x_start, self.x_range[1]))
            n = max(int((x1 - x_start) * samples_per_unit), 2)
            if x1 - x_start < 1e-6:
                return VGroup(VMobject())
            return self.curve(f, x_start, x1, color, width, samples=n, glow=glow)
        return live(VGroup(), make)

    def area(self, f: Callable, x0: float, x1: float, pos: str = cfg.GREEN, neg: str = cfg.RED, opacity: float = 0.45,
             samples: int = 600) -> VGroup:
        """Shade between y = f(t) and the axis: ``pos`` above, ``neg`` below (one polygon per lobe)."""
        xs = np.linspace(x0, x1, samples)
        ys = np.asarray(f(xs), dtype=float)
        group = VGroup()
        run_x, run_y = [xs[0]], [ys[0]]
        for k in range(1, len(xs)):
            if np.sign(ys[k]) != np.sign(run_y[-1]) and abs(ys[k]) > 1e-12 and abs(run_y[-1]) > 1e-12:
                group.add(self._lobe(run_x, run_y, pos, neg, opacity))
                run_x, run_y = [xs[k - 1]], [ys[k - 1]]
            run_x.append(xs[k])
            run_y.append(ys[k])
        group.add(self._lobe(run_x, run_y, pos, neg, opacity))
        return group

    def _lobe(self, xs, ys, pos, neg, opacity) -> VMobject:
        sign = np.sign(np.mean(ys)) or 1
        pts = [self.p(xs[0], 0)] + [self.p(x, y) for x, y in zip(xs, ys)] + [self.p(xs[-1], 0)]
        return Polygon(*pts, stroke_width=0, fill_color=pos if sign > 0 else neg, fill_opacity=opacity)

    def hline(self, y: float, color: str = cfg.MUTED, width: float = 3, opacity: float = 0.8, dashed: bool = True,
              x0: float | None = None, x1: float | None = None) -> VMobject:
        a = self.p(self.x_range[0] if x0 is None else x0, y)
        b = self.p(self.x_range[1] if x1 is None else x1, y)
        if dashed:
            return dashed_path(a, b, color, width, opacity)
        return Line(a, b, stroke_color=color, stroke_width=width, stroke_opacity=opacity)


# ----------------------------------------------------------------------------
# The complex plane and chains of clocks
# ----------------------------------------------------------------------------


class Plane:
    """Complex numbers → screen: ``centre`` is where 0 sits; ``unit`` screen units per model unit."""

    def __init__(self, centre=ORIGIN, unit: float = 1.0) -> None:
        self.centre = np.array(centre, dtype=float)
        self.unit = float(unit)

    def p(self, z) -> np.ndarray:
        z = complex(z)
        return self.centre + np.array([z.real * self.unit, z.imag * self.unit, 0.0])

    def ps(self, zs) -> np.ndarray:
        zs = np.asarray(zs, dtype=complex)
        return np.column_stack([self.centre[0] + zs.real * self.unit, self.centre[1] + zs.imag * self.unit,
                                np.zeros(len(zs))])

    def z(self, point) -> complex:
        d = (np.asarray(point, dtype=float) - self.centre) / self.unit
        return complex(d[0], d[1])

    def axes(self, reach: float, color: str = cfg.MUTED, opacity: float = 0.5) -> VGroup:
        return VGroup(Line(self.p(-reach), self.p(reach), stroke_color=color, stroke_width=2.5, stroke_opacity=opacity),
                      Line(self.p(-reach * 1j), self.p(reach * 1j), stroke_color=color, stroke_width=2.5,
                           stroke_opacity=opacity))

    def path(self, zs, color: str = cfg.SUM, width: float = 5, glow: bool = True, opacity: float = 1.0,
             closed: bool = False) -> VGroup:
        pts = self.ps(zs)
        if closed:
            pts = np.vstack([pts, pts[:1]])
        core = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity, fill_opacity=0)
        core.set_points_as_corners(pts)
        group = VGroup()
        if glow:
            group.add(core.copy().set_stroke(color, width=width * 3, opacity=0.13 * opacity))
        group.add(core)
        group.core = core
        return group


_RING = np.exp(1j * np.linspace(0, TAU, 49))


class ClockChain(_LiveMixin, VGroup):
    """Clocks placed tip to tail, live.

    ``clocks`` are model ``Clock``s; ``time()`` gives t in cycles; ``camera()``
    (optional) gives the camera's turned angle in radians, so the chain is drawn
    as the turning camera sees it. ``base`` (complex) is where the first clock
    sits. With ``arrows`` each arm is a glowing arrow in its clock's colour (for
    a few clocks); otherwise the arms are one thin polyline (for many)."""

    def __init__(self, plane: Plane, clocks, time: Callable[[], float], *, camera: Callable[[], float] | None = None,
                 base: complex = 0j, colors: Sequence[str] | None = None, arrows: bool = True,
                 arm_width: float = 0.075, circle_opacity: float = 0.45, circle_width: float = 2.2,
                 arm_color: str = cfg.WHITE, tip_color: str = cfg.SUM, tip_radius: float = 0.055,
                 alpha: float = 1.0, count: int | None = None) -> None:
        super().__init__()
        self.plane, self.clocks, self.time, self.camera = plane, list(clocks), time, camera
        self.count = len(self.clocks) if count is None else count
        self.base, self.arrows, self.alpha = complex(base), arrows, float(alpha)
        self.colors = list(colors) if colors else [cfg.harmonic_color(c.n) for c in self.clocks]
        self.circle_opacity, self.arm_width = circle_opacity, arm_width
        self.circles = VMobject(stroke_color=cfg.MUTED, stroke_width=circle_width, fill_opacity=0)
        self.arm_line = VMobject(stroke_color=arm_color, stroke_width=2.6, fill_opacity=0)
        self.arm_arrows = VGroup(*[VMobject(stroke_width=0, fill_color=c, fill_opacity=1) for c in self.colors]) \
            if arrows else VGroup()
        self.ring_marks = VGroup(*[VMobject(stroke_color=c, stroke_width=circle_width, fill_opacity=0)
                                   for c in self.colors]) if arrows else VGroup()
        self.tip_dot = glow_dot(ORIGIN, tip_color, tip_radius)
        self._tip_base = [(part, part.get_fill_opacity()) for part in self.tip_dot.family_members_with_points()]
        self.add(self.circles, self.ring_marks, self.arm_line, self.arm_arrows, self.tip_dot)
        self.refresh()
        self.add_updater(lambda m: m.refresh() if m._live else None)

    # --- model ------------------------------------------------------------------------------------------------------
    def turn(self) -> complex:
        return np.exp(-1j * self.camera()) if self.camera is not None else 1.0

    def arms(self) -> list[complex]:
        t, r = self.time(), self.turn()
        return [complex(c.at(t)) * r for c in self.clocks[:self.count]]

    def joints(self) -> list[complex]:
        out = [self.base]
        for arm in self.arms():
            out.append(out[-1] + arm)
        return out

    def tip(self) -> complex:
        return self.joints()[-1]

    # --- drawing ----------------------------------------------------------------------------------------------------
    def refresh(self) -> "ClockChain":
        joints = self.joints()
        a = self.alpha
        if a <= 0.004 or not self.clocks:
            for m in (self.circles, self.arm_line, *self.arm_arrows, *self.ring_marks):
                m.points = np.zeros((0, 3))
            for part, _ in self._tip_base:
                part.set_fill(opacity=0)
            return self
        circles = []
        for k, clock in enumerate(self.clocks[:self.count]):
            r = clock.size * self.plane.unit
            if r < 0.012:
                continue
            circles.append(self.plane.ps(joints[k] + clock.size * _RING))
        self.circles.points = np.zeros((0, 3))
        for pts in circles:
            self.circles.start_new_path(pts[0])
            self.circles.add_points_as_corners(pts[1:])
        self.circles.set_stroke(opacity=self.circle_opacity * a)
        if self.arrows:
            self.arm_line.points = np.zeros((0, 3))
            for k, (arrow, ring) in enumerate(zip(self.arm_arrows, self.ring_marks)):
                if k >= self.count:
                    arrow.points = np.zeros((0, 3))
                    ring.points = np.zeros((0, 3))
                    continue
                p, q = self.plane.p(joints[k]), self.plane.p(joints[k + 1])
                outline = arrow_outline(p, q, self.arm_width, min(0.26, 0.45 * np.linalg.norm(q - p)))
                if outline is None:
                    arrow.points = np.zeros((0, 3))
                else:
                    arrow.set_points_as_corners(outline)
                arrow.set_fill(opacity=a)
                ring.set_points_as_corners(self.plane.ps(joints[k] + self.clocks[k].size * _RING))
                ring.set_stroke(opacity=0.55 * a)
            self.circles.points = np.zeros((0, 3))
        else:
            self.arm_line.set_points_as_corners(self.plane.ps(joints))
            self.arm_line.set_stroke(opacity=0.9 * a)
        self.tip_dot.move_to(self.plane.p(joints[-1]))
        for part, base in self._tip_base:
            part.set_fill(opacity=base * a)
        return self

    def fade_to(self, value: float, **kwargs):
        from manim_scenes.stage3d import Param
        return Param(self, lambda: self.alpha, lambda v: setattr(self, "alpha", v), value, **kwargs)


class Trail(_LiveMixin, VGroup):
    """The path the chain's tip has drawn from ``start`` to ``time()``, recomputed
    from the model every frame (``fn(t_array) -> complex array``)."""

    def __init__(self, plane: Plane, fn: Callable, time: Callable[[], float], color: str = cfg.SUM, *,
                 start: float = 0.0, window: float | None = None, width: float = 5, per_cycle: int = 900,
                 glow: bool = True, opacity: float = 1.0) -> None:
        super().__init__()
        self.plane, self.fn, self.time, self.start, self.window = plane, fn, time, start, window
        self.per_cycle, self.opacity = per_cycle, opacity
        self.core = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0)
        self.halo = VMobject(stroke_color=color, stroke_width=width * 3, fill_opacity=0) if glow else VMobject()
        self.add(self.halo, self.core)
        self.refresh()
        self.add_updater(lambda m: m.refresh() if m._live else None)

    def refresh(self) -> "Trail":
        t1 = self.time()
        t0 = self.start if self.window is None else max(self.start, t1 - self.window)
        if t1 - t0 < 1e-5:
            self.core.points = np.zeros((0, 3))
            self.halo.points = np.zeros((0, 3))
            return self
        n = max(int((t1 - t0) * self.per_cycle), 2)
        pts = self.plane.ps(self.fn(np.linspace(t0, t1, n)))
        self.core.set_points_as_corners(pts)
        self.core.set_stroke(opacity=self.opacity)
        self.halo.set_points_as_corners(pts)
        self.halo.set_stroke(opacity=0.13 * self.opacity)
        return self


def world_compass(plane: Plane, reach: float, angle: Callable[[], float], color: str = cfg.MUTED) -> VMobject:
    """Faint fixed-world axes, drawn as a turning camera sees them (turned by −angle)."""
    def build():
        r = np.exp(-1j * angle())
        group = VGroup()
        for d in (1, 1j, -1, -1j):
            group.add(dashed_path(plane.p(0.18 * reach * d * r), plane.p(reach * d * r), color, 2.2, 0.35, count=9))
        return group
    return live(VGroup(), build)


class CameraRing(VGroup):
    """The turning camera's viewfinder: a teal ring with corner brackets, fixed on screen."""

    def __init__(self, centre, radius: float, color: str = cfg.CAMERA) -> None:
        super().__init__()
        ring = Circle(radius=radius, stroke_color=color, stroke_width=4, stroke_opacity=0.85).move_to(centre)
        halo_ring = Circle(radius=radius, stroke_color=color, stroke_width=14, stroke_opacity=0.12).move_to(centre)
        ticks = VGroup()
        for k in range(12):
            a = k * TAU / 12
            d = np.array([np.cos(a), np.sin(a), 0.0])
            inner = 0.93 if k % 3 else 0.88
            ticks.add(Line(np.asarray(centre) + d * radius * inner, np.asarray(centre) + d * radius,
                           stroke_color=color, stroke_width=3 if k % 3 else 5, stroke_opacity=0.8))
        self.add(halo_ring, ring, ticks)
        self.ring = ring


class Dial(VGroup):
    """A teal dial showing the camera speed: marks 0 … ``top``, a pointer, a readout."""

    def __init__(self, centre, top: int = 5, radius: float = 0.85, label: str = "camera") -> None:
        super().__init__()
        self.centre, self.top, self.radius = np.asarray(centre, dtype=float), top, radius
        self.value = 0.0
        back = Circle(radius=radius, stroke_color=cfg.CAMERA, stroke_width=4, fill_color=cfg.PANEL, fill_opacity=0.95)
        back.move_to(self.centre)
        marks = VGroup()
        for k in range(top + 1):
            a = self.angle_of(k)
            d = np.array([np.cos(a), np.sin(a), 0.0])
            marks.add(Line(self.centre + d * radius * 0.78, self.centre + d * radius * 0.95, stroke_color=cfg.CAMERA,
                           stroke_width=4))
            marks.add(txt(str(k), 30, cfg.MUTED).move_to(self.centre + d * radius * 1.3))
        self.pointer = VMobject(stroke_width=0, fill_color=cfg.CAMERA, fill_opacity=1)
        self.name = txt(label, cfg.FONT["small"], cfg.CAMERA).next_to(back, DOWN, buff=0.55)
        self.add(back, marks, self.pointer, self.name)
        self.set_to(0.0)

    def angle_of(self, v: float) -> float:
        return PI * (1.15 - 1.3 * v / self.top)

    def set_to(self, v: float) -> "Dial":
        self.value = float(v)
        a = self.angle_of(v)
        d = np.array([np.cos(a), np.sin(a), 0.0])
        outline = arrow_outline(self.centre, self.centre + d * self.radius * 0.72, 0.09, 0.22)
        self.pointer.set_points_as_corners(outline)
        return self

    def turn_to(self, v: float, **kwargs):
        from manim_scenes.stage3d import Param
        return Param(self, lambda: self.value, self.set_to, v, **kwargs)


# ----------------------------------------------------------------------------
# The fan (scene 05)
# ----------------------------------------------------------------------------


def fan_blades(centre, radius: float, angle: float, color: str = cfg.STEEL, opacity: float = 1.0,
               blades: int = 3) -> VGroup:
    """A three-blade fan seen face on, turned counterclockwise by ``angle`` (radians)."""
    centre = np.asarray(centre, dtype=float)
    group = VGroup()
    for k in range(blades):
        a = angle + k * TAU / blades
        upper, lower = [], []
        for s in np.linspace(0, 1, 18):
            r = radius * (0.18 + 0.80 * s)
            sweep = 0.20 * s**1.5
            width = 0.27 * np.sin(PI * (0.10 + 0.90 * s)) + 0.055
            upper.append(centre + r * np.array([np.cos(a + sweep + width), np.sin(a + sweep + width), 0]))
            lower.append(centre + r * np.array([np.cos(a + sweep - width), np.sin(a + sweep - width), 0]))
        spine = [hi * 0.42 + lo * 0.58 for hi, lo in zip(upper, lower)]
        outline = upper + lower[::-1]
        light = 0.5 + 0.5 * np.cos(a - 2.1)
        # Two faces meet along a raised ridge. The darker lip adds thickness
        # while the face-on silhouette keeps the strobe angle easy to read.
        lip = Polygon(*outline, stroke_width=0, fill_color=mu.shade(color, 0.30), fill_opacity=opacity)
        lip.shift(radius * np.array([0.025, -0.038, 0]))
        top = Polygon(*upper, *spine[::-1], stroke_width=0, fill_color=mu.mix(color, cfg.WHITE, .12 + .25 * light),
                      fill_opacity=opacity)
        bottom = Polygon(*spine, *lower[::-1], stroke_width=0, fill_color=mu.shade(color, .65 + .22 * light),
                         fill_opacity=opacity)
        edge = VMobject(stroke_color=mu.mix(color, cfg.WHITE, .35), stroke_width=1.25, stroke_opacity=.55 * opacity)
        edge.set_points_as_corners(upper)
        group.add(lip, bottom, top, edge)
    hub = VGroup(Circle(radius=radius * .205, stroke_color=mu.shade(color, .46), stroke_width=2,
                        fill_color=mu.shade(color, .53), fill_opacity=opacity, stroke_opacity=opacity).move_to(centre),
                 bead(centre, color, radius * .15).set_opacity(opacity))
    marker = Dot(centre + radius * 0.62 * np.array([np.cos(angle), np.sin(angle), 0.0]), radius=0.06 + 0.035 * radius,
                 fill_color=cfg.SALMON, fill_opacity=opacity, stroke_color=cfg.WHITE, stroke_width=2,
                 stroke_opacity=0.8 * opacity)
    group.add(hub, marker)
    return group


def fan_blur(centre, radius: float, color: str = cfg.STEEL) -> VGroup:
    """A fan turning too fast to follow: a soft disc of smeared blades."""
    rings = VGroup()
    for k in range(6):
        r = radius * (0.25 + 0.75 * (k + 1) / 6)
        rings.add(Circle(radius=r, stroke_width=0, fill_color=color, fill_opacity=0.07).move_to(centre))
    rings.add(Circle(radius=radius * 0.2, stroke_width=0, fill_color=mu.mix(color, cfg.WHITE, 0.3),
                     fill_opacity=0.9).move_to(centre))
    return rings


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
    """Add a synthesized tone (``utils.tones``) at the current moment of a real render.

    The audits drive scenes with renderers that never write video; they skip the sound."""
    path = SOUND_DIR / f"{name}.wav"
    renderer = type(getattr(scene, "renderer", None)).__name__
    if renderer not in {"CairoRenderer", "OpenGLRenderer"} or not path.is_file() or os.environ.get("FOURIER_MUTE"):
        return
    scene.add_sound(str(path), gain=gain)


def pulse(icon: VGroup, color: str | None = None) -> Animation:
    """The speaker's arcs ripple outward once."""
    return Indicate(icon.arcs, color=color or icon.arcs[0].get_stroke_color(), scale_factor=1.25)


# ----------------------------------------------------------------------------
# Detail switch (scene 13)
# ----------------------------------------------------------------------------


class Switch(VGroup):
    """A labelled on/off switch in a layer's colour."""

    def __init__(self, label: str, color: str, on: bool = True) -> None:
        super().__init__()
        self.color = color
        self.track = RoundedRectangle(width=1.1, height=0.52, corner_radius=0.26, stroke_color=color, stroke_width=3,
                                      fill_color=color, fill_opacity=0.35)
        self.knob = Circle(radius=0.2, stroke_width=0, fill_color=cfg.WHITE, fill_opacity=1)
        self.label = txt(label, cfg.FONT["small"], color).next_to(self.track, RIGHT, buff=0.25)
        self.add(self.track, self.knob, self.label)
        self.on = on
        self._place()

    def _place(self) -> None:
        side = RIGHT if self.on else LEFT
        self.knob.move_to(self.track.get_center() + side * 0.29)
        self.track.set_fill(self.color if self.on else cfg.PANEL, opacity=0.45 if self.on else 0.9)
        self.label.set_opacity(1.0 if self.on else 0.4)

    def flip(self, on: bool) -> Animation:
        target = self.copy()
        target.on = on
        target._place()
        self.on = on
        return Transform(self, target)


# ----------------------------------------------------------------------------
# Small helpers
# ----------------------------------------------------------------------------


def size_tex(value: float) -> str:
    """A clock size as an exact fraction for the screen (1, 1/3, 1/5, 0)."""
    f = rd.frac(value, 64)
    if f == 0:
        return "0"
    return frac_tex(f)


def harmonic_tag(n: int, size: int | None = None) -> VGroup:
    return eq(rf"{n}\times", size or cfg.FONT["label"], cfg.harmonic_color(n))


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


def image_from(array: np.ndarray, height: float, tint=(0.62, 0.86, 1.0), scale: int = 4) -> ImageMobject:
    """A grey picture (values 0…1) as a crisp, tinted, pixel-exact ImageMobject."""
    a = np.clip(np.asarray(array, dtype=float), 0, 1)
    big = np.kron(a, np.ones((scale, scale)))
    rgb = np.stack([big * c for c in tint] + [np.ones_like(big)], axis=-1)
    img = ImageMobject((rgb * 255).astype(np.uint8))
    img.set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"])
    img.set_height(height)
    return img



