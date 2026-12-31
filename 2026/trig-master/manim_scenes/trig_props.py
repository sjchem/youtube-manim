"""Props shared by the master class's new scenes.

They draw the published course's objects in its colours: a white unit
circle on muted axes, a gold moving point, cyan sine, green cosine, orange
tangent. Geometry lives in plain functions (``CircleView.p``) so
``utils.visual_contract_audit`` can check a drawing without rendering it.
"""

from __future__ import annotations

from manim_scenes.common import *
from utils.trig_data import fixed, pi_tex


def deg_tex(value: float, decimals: int = 0) -> str:
    return rf"{fixed(value, decimals)}^\circ"


class CircleView:
    """A circle of screen radius ``r`` about ``center`` with optional axes."""

    def __init__(self, center, r: float, *, reach: float = 1.3, color: str = cfg.WHITE, width: float = 5) -> None:
        self.center = np.array(center, dtype=float)
        self.r = r
        self.axes = VGroup(
            Line(self.center + LEFT * r * reach, self.center + RIGHT * r * reach, stroke_color=cfg.MUTED,
                 stroke_width=2.5),
            Line(self.center + DOWN * r * reach, self.center + UP * r * reach, stroke_color=cfg.MUTED,
                 stroke_width=2.5),
        )
        self.circle = Circle(radius=r, stroke_color=color, stroke_width=width).move_to(self.center)
        self.group = VGroup(self.axes, self.circle)

    def p(self, theta: float, scale: float = 1.0) -> np.ndarray:
        return self.center + self.r * scale * np.array([np.cos(theta), np.sin(theta), 0.0])

    def xy(self, x: float, y: float) -> np.ndarray:
        """Screen point of model coordinates (x, y) on this circle's scale."""
        return self.center + self.r * np.array([x, y, 0.0])

    def ray(self, theta_fn, color: str = cfg.WHITE, width: float = 6) -> Mobject:
        return live(VMobject(), lambda: Line(self.center, self.p(theta_fn()), stroke_color=color, stroke_width=width))

    def dot(self, theta_fn, color: str = cfg.GOLD, radius: float = 0.1) -> Mobject:
        return live(VGroup(), lambda: glow_dot(self.p(theta_fn()), color, radius))

    def arc(self, theta_fn, radius: float = 0.55, color: str = cfg.GOLD, start: float = 0.0) -> Mobject:
        def build():
            sweep = theta_fn() - start
            if abs(sweep) < 1e-3:
                sweep = 1e-3
            return Arc(radius=radius, start_angle=start, angle=sweep, arc_center=self.center, stroke_color=color,
                       stroke_width=5)
        return live(VMobject(), build)

    def projections(self, theta_fn) -> tuple[Mobject, Mobject]:
        """Green horizontal (cos) and cyan vertical (sin) legs of the triangle."""
        def cos_leg():
            q = self.p(theta_fn())
            return Line(self.center, [q[0], self.center[1], 0], stroke_color=cfg.COS, stroke_width=8)

        def sin_leg():
            q = self.p(theta_fn())
            return Line([q[0], self.center[1], 0], q, stroke_color=cfg.SIN, stroke_width=8)

        return live(VMobject(), cos_leg), live(VMobject(), sin_leg)


def trig_axes(x_range, y_range, x_length: float, y_length: float, at=ORIGIN, ticks: bool = False) -> Axes:
    """Plain muted axes in the published course's style (no tips)."""
    axes = Axes(x_range=list(x_range), y_range=list(y_range), x_length=x_length, y_length=y_length, tips=False,
                axis_config={"color": cfg.MUTED, "stroke_width": 2.4, "include_ticks": ticks})
    return axes.move_to(at)


def pi_labels(axes: Axes, fractions, size: int | None = None, y: float = 0.0, buff: float = 0.16) -> VGroup:
    """Tick labels at multiples of pi under the x axis."""
    group = VGroup()
    for f in fractions:
        x = float(f) * PI
        label = eq(pi_tex(f), size or cfg.FONT["tiny"], cfg.MUTED)
        label.next_to(axes.c2p(x, y), DOWN, buff=buff)
        group.add(label)
    # Tick labels carry information and must be included in layout checks.
    return group


def branch_curve(axes: Axes, f, x_from: float, x_to: float, color: str, width: float = 6, y_clip: float = 3.0,
                 samples: int = 160) -> VGroup:
    """A curve split into pieces where |f| exceeds ``y_clip`` (for tan, sec, csc)."""
    xs = np.linspace(x_from, x_to, samples)
    pieces = VGroup()
    run: list[np.ndarray] = []
    for x in xs:
        y = f(x)
        if np.isfinite(y) and abs(y) <= y_clip:
            run.append(axes.c2p(x, y))
        elif run:
            if len(run) > 1:
                pieces.add(VMobject(stroke_color=color, stroke_width=width).set_points_smoothly(run))
            run = []
    if len(run) > 1:
        pieces.add(VMobject(stroke_color=color, stroke_width=width).set_points_smoothly(run))
    return pieces


def asymptote(axes: Axes, x: float, y_lo: float, y_hi: float, color: str = cfg.RED) -> DashedLine:
    return DashedLine(axes.c2p(x, y_lo), axes.c2p(x, y_hi), stroke_color=color, stroke_width=2.5, dash_length=0.12,
                      stroke_opacity=0.7)


def clock_face(center, radius: float) -> VGroup:
    """A simple clock: rim, twelve ticks, numbers 12/3/6/9."""
    c = np.array(center, dtype=float)
    rim = Circle(radius=radius, stroke_color=cfg.MUTED, stroke_width=5, fill_color=cfg.PANEL, fill_opacity=0.7).move_to(c)
    ticks = VGroup()
    for k in range(12):
        a = PI / 2 - k * TAU / 12
        u = np.array([np.cos(a), np.sin(a), 0.0])
        inner = 0.84 if k % 3 == 0 else 0.9
        ticks.add(Line(c + u * radius * inner, c + u * radius * 0.98, stroke_color=cfg.MUTED, stroke_width=4))
    numbers = VGroup()
    for k, text in ((0, "12"), (3, "3"), (6, "6"), (9, "9")):
        a = PI / 2 - k * TAU / 12
        numbers.add(txt(text, cfg.FONT["tiny"], cfg.MUTED).move_to(c + 0.68 * radius * np.array([np.cos(a), np.sin(a), 0])))
    # Clock numerals are part of the explanation, so audit them with other text.
    return VGroup(rim, ticks, numbers)


__all__ = [name for name in dir() if not name.startswith("_")]
