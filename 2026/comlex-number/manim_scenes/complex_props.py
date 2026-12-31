"""Props for the lesson: the complex plane and the things drawn on it.

Every prop maps a complex number to the screen through one function,
``ComplexPlane.p(z)``, so ``utils.visual_contract_audit`` can check a drawing
(an arrow's tip, a projection's foot, a turned house) against the model
without rendering anything.

Colour = quantity (see ``config.py``): real parts cyan, imaginary parts
purple, the number z gold, a second number w orange, an outcome green,
angles rose.
"""

from __future__ import annotations

import cmath

from manim_scenes.common import *
from utils.complex_data import ctex, deg_tex, fixed, pi_tex


def as_complex(value) -> complex:
    value = value() if callable(value) else value
    return complex(value)


class ComplexPlane:
    """An Argand plane: muted grid, cyan real axis, purple imaginary axis.

    ``unit`` is screen units per 1; ``center`` is where 0 sits on screen."""

    def __init__(self, center=ORIGIN, unit: float = 1.0, x_range=(-5, 5), y_range=(-3, 3), *, grid: bool = True,
                 ticks: Sequence[int] | None = None, i_ticks: Sequence[int] | None = None, tick_size: int = 30,
                 names: bool = True, axis_width: float = 3.4) -> None:
        self.center = np.array(center, dtype=float)
        self.unit = float(unit)
        self.x_range, self.y_range = x_range, y_range
        x0, x1 = x_range
        y0, y1 = y_range
        self.grid = VGroup()
        if grid:
            for x in range(int(np.ceil(x0)), int(np.floor(x1)) + 1):
                if x:
                    self.grid.add(Line(self.p(complex(x, y0)), self.p(complex(x, y1)), stroke_color=cfg.GRID,
                                       stroke_width=1.6, stroke_opacity=0.55))
            for y in range(int(np.ceil(y0)), int(np.floor(y1)) + 1):
                if y:
                    self.grid.add(Line(self.p(complex(x0, y)), self.p(complex(x1, y)), stroke_color=cfg.GRID,
                                       stroke_width=1.6, stroke_opacity=0.55))
        self.real_axis = Arrow(self.p(complex(x0 - 0.2, 0)), self.p(complex(x1 + 0.35, 0)), buff=0,
                               stroke_color=mu.mix(cfg.REAL, cfg.MUTED, 0.45), stroke_width=axis_width,
                               tip_length=0.22, max_tip_length_to_length_ratio=0.05)
        self.imag_axis = Arrow(self.p(complex(0, y0 - 0.2)), self.p(complex(0, y1 + 0.35)), buff=0,
                               stroke_color=mu.mix(cfg.IMAG, cfg.MUTED, 0.45), stroke_width=axis_width,
                               tip_length=0.22, max_tip_length_to_length_ratio=0.07)
        self.axes = VGroup(self.real_axis, self.imag_axis)
        self.names = VGroup()
        if names:
            re = txt("Re", cfg.FONT["small"], cfg.REAL).next_to(self.real_axis.get_end(), DOWN, buff=0.16)
            re.align_to(self.real_axis.get_end(), RIGHT)
            im = txt("Im", cfg.FONT["small"], cfg.IMAG).next_to(self.imag_axis.get_end(), LEFT, buff=0.2)
            im.align_to(self.imag_axis.get_end(), UP)
            self.names.add(re, im)
        self.ticks = VGroup()
        for x in ticks or ():
            mark = Line(self.p(x) + DOWN * 0.08, self.p(x) + UP * 0.08, stroke_color=cfg.REAL, stroke_width=3)
            self.ticks.add(mark, eq(str(x), tick_size / MATH_SCALE, cfg.REAL).next_to(mark, DOWN, buff=0.1))
        for y in i_ticks or ():
            mark = Line(self.p(1j * y) + LEFT * 0.08, self.p(1j * y) + RIGHT * 0.08, stroke_color=cfg.IMAG,
                        stroke_width=3)
            self.ticks.add(mark, eq(ctex(1j * y), tick_size / MATH_SCALE, cfg.IMAG).next_to(mark, LEFT, buff=0.1))
        self.grid.set_z_index(-1)          # a grid faded in later still sits under the axes
        self.group = VGroup(self.grid, self.axes, self.names, self.ticks)

    # --- geometry -------------------------------------------------------------------------------------------------
    def p(self, z) -> np.ndarray:
        z = as_complex(z)
        return self.center + self.unit * np.array([z.real, z.imag, 0.0])

    def z_of(self, point) -> complex:
        d = (np.asarray(point, dtype=float) - self.center) / self.unit
        return complex(d[0], d[1])

    # --- drawing --------------------------------------------------------------------------------------------------
    def arrow(self, z, color: str = cfg.ZVEC, *, tail=0, width: float = 0.09, tip_len: float = 0.3,
              live: bool = True) -> VecArrow:
        """A glowing arrow from ``tail`` (default 0) to ``z``; either may be a function."""
        return VecArrow(lambda: self.p(tail), lambda: self.p(z), color, width=width, tip_len=tip_len, live=live)

    def dot(self, z, color: str = cfg.ZVEC, radius: float = 0.1) -> VGroup:
        return glow_dot(self.p(z), color, radius)

    def live_dot(self, z, color: str = cfg.ZVEC, radius: float = 0.1) -> Mobject:
        return live(VGroup(), lambda: glow_dot(self.p(z), color, radius))

    def label(self, latex: str, z, color: str = cfg.ZVEC, direction=UR, buff: float = 0.18,
              size: int | None = None) -> MathTex:
        return eq(latex, size or cfg.FONT["label"], color).next_to(self.p(z), direction, buff=buff)

    def projections(self, z, width: float = 3.0) -> VGroup:
        """Dashed cyan drop to the real axis and purple drop to the imaginary axis (static)."""
        z = as_complex(z)
        down = dashed_path(self.p(z), self.p(z.real), cfg.REAL, width, 0.85)
        left = dashed_path(self.p(z), self.p(1j * z.imag), cfg.IMAG, width, 0.85)
        return VGroup(down, left)

    def legs(self, z, width: float = 7.0) -> VGroup:
        """Solid real leg (cyan, along Re) and imaginary leg (purple, up to z): the right triangle."""
        z = as_complex(z)
        return VGroup(Line(self.p(0), self.p(z.real), stroke_color=cfg.REAL, stroke_width=width),
                      Line(self.p(z.real), self.p(z), stroke_color=cfg.IMAG, stroke_width=width))

    def circle(self, radius: float, color: str = cfg.UNIT, width: float = 3.0, opacity: float = 0.8) -> Circle:
        return Circle(radius=radius * self.unit, stroke_color=color, stroke_width=width,
                      stroke_opacity=opacity).move_to(self.p(0))

    def polygon(self, points, color: str = cfg.ZVEC, fill: float = 0.28, width: float = 4.0) -> Polygon:
        return Polygon(*[self.p(z) for z in points], stroke_color=color, stroke_width=width, fill_color=color,
                       fill_opacity=fill)


def angle_arc(plane: ComplexPlane, start, end, radius: float = 0.6, color: str = cfg.ANGLE, width: float = 5,
              tip: bool = False) -> VMobject:
    """Arc about 0 from angle ``start`` to ``end`` (radians; either may be a function)."""
    def build():
        a = float(start() if callable(start) else start)
        b = float(end() if callable(end) else end)
        sweep = b - a
        if abs(sweep) < 1e-3:
            sweep = 1e-3
        if tip and abs(sweep) > 0.25:
            return turn_arrow(plane.p(0), radius, a, sweep, color, width, tip=0.22)
        return Arc(radius=radius, start_angle=a, angle=sweep, arc_center=plane.p(0), stroke_color=color,
                   stroke_width=width)
    return live(VGroup(), build)


def static_arc(plane: ComplexPlane, start: float, end: float, radius: float = 0.6, color: str = cfg.ANGLE,
               width: float = 5) -> Arc:
    return Arc(radius=radius, start_angle=start, angle=end - start, arc_center=plane.p(0), stroke_color=color,
               stroke_width=width)


def house_points(w: complex = 1) -> list[complex]:
    """The lesson's test shape, multiplied by ``w`` (walls, roof) — read by the contract audit."""
    return pm.transform(pm.HOUSE, w)


def door_points(w: complex = 1) -> list[complex]:
    return pm.transform(pm.HOUSE_DOOR, w)


def house(plane: ComplexPlane, w=1, color: str = cfg.ZVEC) -> VGroup:
    """The house multiplied by ``w`` (a number or a function: live when it is a function)."""
    def build():
        m = as_complex(w)
        body = plane.polygon(house_points(m), color, fill=0.22, width=4)
        door = plane.polygon(door_points(m), cfg.WVEC if color == cfg.ZVEC else color, fill=0.75, width=2)
        return VGroup(body, door)
    if callable(w):
        return live(VGroup(), build)
    return build()


def mapped_grid(plane: ComplexPlane, w, reach: int = 3, color: str = cfg.MUTED, opacity: float = 0.5) -> VGroup:
    """Grid lines x = k and y = k (|k| ≤ reach) multiplied by ``w``: lines stay lines, squares stay squares."""
    def build():
        m = as_complex(w)
        group = VGroup()
        for k in range(-reach, reach + 1):
            for a, b in ((complex(k, -reach), complex(k, reach)), (complex(-reach, k), complex(reach, k))):
                group.add(Line(plane.p(m * a), plane.p(m * b), stroke_color=color, stroke_width=2,
                               stroke_opacity=opacity))
        return group
    if callable(w):
        return live(VGroup(), build)
    return build()


def turn_label(text: str, color: str = cfg.ANGLE, size: int | None = None) -> Text:
    return txt(text, size or cfg.FONT["small"], color)


def cpart_tex(z: complex, decimals: int = 0) -> list[str]:
    """['3', '+', '2i'] — a complex number as three MathTex parts so the real and imaginary parts can be painted."""
    text = ctex(z, decimals)
    if " + " in text:
        a, b = text.split(" + ")
        return [a, "+", b]
    if " - " in text:
        a, b = text.split(" - ")
        return [a, "-", b]
    return [text]


def surd_tex(x: float, frac: str = r"\tfrac") -> str:
    """Exact LaTeX for a value of the form (p/d)·√q: 1.5 → 3/2, 1.732… → √3, 2.598… → 3√3/2, 3.162… → √10."""
    import math as _m
    from fractions import Fraction as _F
    for q in (1, 2, 3, 5, 10):
        f = _F(x / _m.sqrt(q)).limit_denominator(12)
        if abs(float(f) * _m.sqrt(q) - x) < 1e-9:
            sign = "-" if f < 0 else ""
            f = abs(f)
            root = "" if q == 1 else rf"\sqrt{{{q}}}"
            top = (str(f.numerator) if (f.numerator != 1 or q == 1) else "") + root
            return sign + (top if f.denominator == 1 else rf"{frac}{{{top}}}{{{f.denominator}}}")
    raise ValueError(f"{x} is not a simple surd")


def cnum(z: complex, size: int | None = None, decimals: int = 0) -> MathTex:
    """A complex number with its real part cyan and imaginary part purple."""
    parts = cpart_tex(z, decimals)
    tex = eq(parts, size or cfg.FONT["body"], cfg.WHITE)
    if len(parts) == 3:
        paint(tex, {0: cfg.REAL, 2: cfg.IMAG})
    elif "i" in parts[0]:
        tex[0].set_color(cfg.IMAG)
    else:
        tex[0].set_color(cfg.REAL)
    return tex


__all__ = [name for name in dir() if not name.startswith("_")] + ["ctex", "deg_tex", "fixed", "pi_tex", "cmath"]
