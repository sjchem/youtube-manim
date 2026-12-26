"""Props for the lesson: the coordinate plane, live drawings, point clouds,
slope triangles, right-angle marks, and the little actors (a fly, a taxi, a
drone, two friends, a robot, a seismic station).

Every plane maps model → screen through one function, ``Plane.p(x, y)``, so
``utils.visual_contract_audit`` can check a drawing (a line's slope, a
tangent's right angle, a tile's place) against ``utils.coord_models`` without
rendering.

Colour = quantity (see ``config.py``): lines and across-amounts blue, up-amounts
green, circles, radii and results gold, crossing points magenta, the shortest
distance and second lines orange, angles periwinkle, traps red.
"""

from __future__ import annotations

from manim_scenes.common import *
from manim_scenes.stage3d import _LiveMixin, Param
from utils.coord_data import fixed, number_tex, point_tex, signed_tex

DEG = np.pi / 180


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


def ghost(scene: Scene, *builds: Callable[[], Mobject]) -> list[LiveDraw] | LiveDraw:
    """Add live drawings to the scene, invisible; bring them in with ``fade_to(1)``."""
    made = [LiveDraw(b, alpha=0.0) for b in builds]
    scene.add(*made)
    return made[0] if len(made) == 1 else made


def stop(*mobs: Mobject) -> None:
    """Clear updaters on a live object (it stays as last drawn) before FadeOut / clear()."""
    for mob in mobs:
        for member in mob.get_family():
            member.clear_updaters()


def early(fraction: float = 0.25):
    """A rate function that finishes in the first ``fraction`` of a longer play."""
    return lambda a: smooth(min(a / fraction, 1.0))


def late(fraction: float = 0.25):
    """A rate function that waits, then runs in the last ``fraction`` of a longer play."""
    return lambda a: smooth(max((a - 1 + fraction) / fraction, 0.0))


# ----------------------------------------------------------------------------
# Many small dots as one shape
# ----------------------------------------------------------------------------

_UNIT_CIRCLE = Circle(radius=1.0, num_components=5).points.copy()


def dots(points: np.ndarray, color: str, radius: float = 0.05, opacity: float = 1.0) -> VMobject:
    """Every point as a small disc, drawn as one filled mobject (screen coordinates, (n, 2) or (n, 3))."""
    mob = VMobject(stroke_width=0, fill_color=color, fill_opacity=opacity)
    pts = np.asarray(points, dtype=float)
    if len(pts) == 0:
        return mob
    if pts.shape[1] == 2:
        pts = np.column_stack([pts, np.zeros(len(pts))])
    mob.points = (pts[:, None, :] + radius * _UNIT_CIRCLE[None, :, :]).reshape(-1, 3)
    return mob


def glowing_dots(points: np.ndarray, color: str, radius: float = 0.06, opacity: float = 1.0) -> VGroup:
    return VGroup(dots(points, color, radius * 2.6, 0.13 * opacity), dots(points, mu.mix(color, cfg.WHITE, 0.3), radius, opacity))


# ----------------------------------------------------------------------------
# The coordinate plane
# ----------------------------------------------------------------------------


class Plane:
    """A square-unit coordinate plane. ``origin`` is where (0, 0) sits on screen."""

    def __init__(self, origin=ORIGIN, unit: float = 0.9, x_range=(-6, 6), y_range=(-3, 3), *, grid: bool = True,
                 x_ticks: Sequence[float] = (), y_ticks: Sequence[float] = (), names: bool = True,
                 tick_size: int = 28, y_unit: float | None = None, grid_step: float = 1.0) -> None:
        self.origin = np.array(origin, dtype=float)
        self.unit = float(unit)
        self.y_unit = float(y_unit or unit)
        self.x_range, self.y_range = tuple(x_range), tuple(y_range)
        (x0, x1), (y0, y1) = self.x_range, self.y_range
        self.grid = VGroup()
        if grid:
            for x in np.arange(np.ceil(x0 / grid_step) * grid_step, x1 + 1e-9, grid_step):
                self.grid.add(Line(self.p(x, y0), self.p(x, y1), stroke_color=cfg.GRID, stroke_width=1.8, stroke_opacity=0.5))
            for y in np.arange(np.ceil(y0 / grid_step) * grid_step, y1 + 1e-9, grid_step):
                self.grid.add(Line(self.p(x0, y), self.p(x1, y), stroke_color=cfg.GRID, stroke_width=1.8, stroke_opacity=0.5))
        self.x_axis = self._axis(self.p(x0, 0), self.p(x1, 0) + RIGHT * 0.3)
        self.y_axis = self._axis(self.p(0, y0), self.p(0, y1) + UP * 0.3)
        self.axes = VGroup(self.x_axis, self.y_axis)
        self.names = VGroup()
        if names:
            self.names.add(eq("x", cfg.FONT["label"], cfg.XC).next_to(self.x_axis.get_end(), DOWN, buff=0.14),
                           eq("y", cfg.FONT["label"], cfg.YC).next_to(self.y_axis.get_end(), LEFT, buff=0.16))
        self.ticks = VGroup()
        for x in x_ticks:
            self.ticks.add(Line(self.p(x, 0) + DOWN * 0.07, self.p(x, 0) + UP * 0.07, stroke_color=cfg.MUTED, stroke_width=3),
                           eq(number_tex(x), tick_size, cfg.MUTED).next_to(self.p(x, 0), DOWN, buff=0.16))
        for y in y_ticks:
            self.ticks.add(Line(self.p(0, y) + LEFT * 0.07, self.p(0, y) + RIGHT * 0.07, stroke_color=cfg.MUTED, stroke_width=3),
                           eq(number_tex(y), tick_size, cfg.MUTED).next_to(self.p(0, y), LEFT, buff=0.16))
        self.group = VGroup(self.grid, self.axes, self.names, self.ticks)

    @staticmethod
    def _axis(a, b) -> Arrow:
        return Arrow(a, b, buff=0, stroke_color=cfg.MUTED, stroke_width=3.4, tip_length=0.2,
                     max_tip_length_to_length_ratio=0.05)

    # --- geometry ---------------------------------------------------------------------------------------------------
    def p(self, x, y=None) -> np.ndarray:
        if y is None:
            x, y = x
        return self.origin + np.array([x * self.unit, y * self.y_unit, 0.0])

    def many(self, xy: np.ndarray) -> np.ndarray:
        xy = np.asarray(xy, dtype=float)
        return np.column_stack([self.origin[0] + xy[:, 0] * self.unit, self.origin[1] + xy[:, 1] * self.y_unit,
                                np.zeros(len(xy))])

    def xy(self, point) -> tuple[float, float]:
        d = np.asarray(point, dtype=float) - self.origin
        return float(d[0] / self.unit), float(d[1] / self.y_unit)

    @property
    def window(self) -> tuple[float, float, float, float]:
        return (*self.x_range, *self.y_range)

    # --- drawing ----------------------------------------------------------------------------------------------------
    def line(self, line: "pm.Line", color: str = cfg.LINE, width: float = 6, glow: bool = True,
             opacity: float = 1.0) -> VGroup:
        """The part of a line inside the window. ``.core`` runs from one window edge to the other."""
        ends = line.clip(*self.window)
        group = VGroup()
        if ends is None:
            group.core = VMobject()
            return group
        a, b = self.p(ends[0]), self.p(ends[1])
        if (a[0], a[1]) > (b[0], b[1]):
            a, b = b, a
        if glow:
            group.add(Line(a, b, stroke_color=color, stroke_width=width * 3.2, stroke_opacity=0.14 * opacity))
        group.core = Line(a, b, stroke_color=color, stroke_width=width, stroke_opacity=opacity)
        group.add(group.core)
        return group

    def circle(self, c: "pm.Circle", color: str = cfg.CIRC, width: float = 6, glow: bool = True, fill: float = 0.0,
               opacity: float = 1.0) -> VGroup:
        r = max(c.r * self.unit, 1e-3)
        group = VGroup()
        if fill:
            group.add(Circle(radius=r, stroke_width=0, fill_color=color, fill_opacity=fill))
        if glow:
            group.add(Circle(radius=r, stroke_color=color, stroke_width=width * 3.2, stroke_opacity=0.14 * opacity))
        group.core = Circle(radius=r, stroke_color=color, stroke_width=width, stroke_opacity=opacity)
        group.add(group.core)
        return group.move_to(self.p(c.centre))

    def seg(self, a, b, color: str = cfg.WHITE, width: float = 6, dashed: int = 0, opacity: float = 1.0) -> VMobject:
        """A straight segment between two model points; ``dashed`` = number of dashes."""
        if dashed:
            return dashed_path(self.p(a), self.p(b), color, width, opacity, count=dashed)
        return Line(self.p(a), self.p(b), stroke_color=color, stroke_width=width, stroke_opacity=opacity)

    def dot(self, point, color: str = cfg.WHITE, radius: float = 0.1) -> VGroup:
        return glow_dot(self.p(point), color, radius)

    def tag(self, point, latex: str | None = None, side=UR, color: str = cfg.WHITE, size: int | None = None,
            buff: float = 0.18) -> MathTex:
        """An address label beside a point (its coordinates unless ``latex`` is given)."""
        return eq(latex or point_tex(point), size or cfg.FONT["small"], color).next_to(self.p(point), side, buff=buff)


def coord_tag(plane: Plane, point: Callable[[], Sequence[float]], side=UR, color: str = cfg.WHITE, decimals: int = 0,
              size: int = 40, buff: float = 0.2) -> Callable[[], VGroup]:
    """Builder of a live '(x, y)' label that follows a moving point."""
    def build() -> VGroup:
        x, y = point()
        nums = [DecimalNumber(float(np.round(v, decimals)) + 0.0, num_decimal_places=decimals, font_size=size * 1.1,
                              color=c) for v, c in ((x, cfg.XC), (y, cfg.YC))]
        parts = VGroup(eq("(", size / MATH_SCALE, color), nums[0], eq(",", size / MATH_SCALE, color), nums[1],
                       eq(")", size / MATH_SCALE, color)).arrange(RIGHT, buff=0.07)
        parts[2].align_to(parts[1], DOWN).shift(DOWN * 0.08)
        for member in parts.get_family():
            member._tile_label = True      # one label: its glyphs may sit close together
        return parts.next_to(plane.p(x, y), side, buff=buff)
    return build


# ----------------------------------------------------------------------------
# Triangles, right angles, arcs
# ----------------------------------------------------------------------------


def right_angle(corner, u, v, size: float = 0.24, color: str = cfg.ANGLE, width: float = 4) -> VMobject:
    """The small square in a right angle at a screen point, between screen directions u and v."""
    c = np.asarray(corner, dtype=float)
    a, b = mu.unit(np.append(np.asarray(u, dtype=float)[:2], 0.0)), mu.unit(np.append(np.asarray(v, dtype=float)[:2], 0.0))
    mark = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0)
    return mark.set_points_as_corners([c + a * size, c + (a + b) * size, c + b * size])


def legs(plane: Plane, a, b, width: float = 6, fill: float = 0.12) -> VGroup:
    """The slope / distance triangle from a to b: across (blue), then up (green)."""
    corner = (b[0], a[1])
    group = VGroup(Polygon(plane.p(a), plane.p(corner), plane.p(b), stroke_width=0, fill_color=cfg.WHITE, fill_opacity=fill),
                   plane.seg(a, corner, cfg.XC, width), plane.seg(corner, b, cfg.YC, width))
    group.fill, group.run, group.rise = group
    return group


def angle_arc(plane: Plane, vertex, angle: float, radius: float = 0.8, color: str = cfg.ANGLE, width: float = 6) -> VMobject:
    return Arc(radius=radius, start_angle=0, angle=max(angle, 1e-3), arc_center=plane.p(vertex), stroke_color=color,
               stroke_width=width)


def fare_axes(plane: "Plane", kms: Sequence[float], fares: Sequence[float]) -> VGroup:
    """Grid, ticks and names for a fare (rupees) against distance (kilometres) graph."""
    km, top = plane.x_range[1], plane.y_range[1]
    style = dict(stroke_color=cfg.GRID, stroke_width=1.8, stroke_opacity=0.5)
    grid = VGroup(*[Line(plane.p(x, 0), plane.p(x, top), **style) for x in range(1, int(km) + 1)],
                  *[Line(plane.p(0, y), plane.p(km, y), **style) for y in fares])
    ticks = VGroup(*[txt(str(x), 30, cfg.MUTED).next_to(plane.p(x, 0), DOWN, buff=0.16) for x in kms],
                   *[txt(str(y), 30, cfg.MUTED).next_to(plane.p(0, y), LEFT, buff=0.5) for y in fares])
    names = VGroup(txt("km", cfg.FONT["small"], cfg.XC).next_to(plane.p(km, 0), DOWN, buff=0.16).shift(RIGHT * 0.25),
                   txt("fare, ₹", cfg.FONT["small"], cfg.YC).next_to(plane.p(0, top), RIGHT, buff=0.3).shift(UP * 0.1))
    return VGroup(grid, plane.axes, ticks, names)


def slider(name: str, value: Callable[[], float], lo: float, hi: float, color: str, at, length: float = 3.6,
           decimals: int = 1) -> Callable[[], VGroup]:
    """Builder of a live knob: a track, a bead at the value, the symbol and the number."""
    at = np.asarray(at, dtype=float)

    def build() -> VGroup:
        v = value()
        u = float(np.clip((v - lo) / (hi - lo), 0, 1))
        a, b = at + LEFT * length / 2, at + RIGHT * length / 2
        track = Line(a, b, stroke_color=cfg.MUTED, stroke_width=6, stroke_opacity=0.55)
        done = Line(a, a + (b - a) * max(u, 1e-3), stroke_color=color, stroke_width=6)
        head = eq(name, cfg.FONT["body"] / 1.0, color).next_to(track, LEFT, buff=0.35)
        number = DecimalNumber(float(np.round(v, decimals)) + 0.0, num_decimal_places=decimals, font_size=48, color=color)
        number.next_to(track, RIGHT, buff=0.35)
        return VGroup(track, done, glow_dot(a + (b - a) * u, color, 0.13), head, number)
    return build


# ----------------------------------------------------------------------------
# Little actors (drawn around the origin, then moved)
# ----------------------------------------------------------------------------


def fly(point=ORIGIN, size: float = 1.0, flap: float = 0.0) -> VGroup:
    wings = VGroup(*[Ellipse(width=0.42, height=0.2, stroke_color=cfg.WHITE, stroke_width=1.5, fill_color="#BFE7FF",
                             fill_opacity=0.55).shift(RIGHT * 0.2).rotate(s * (0.95 + 0.35 * flap), about_point=ORIGIN)
                     for s in (1, -1)])
    wings.rotate(PI, about_point=ORIGIN)
    body = Ellipse(width=0.42, height=0.2, stroke_width=0, fill_color="#33475B", fill_opacity=1)
    head = Circle(radius=0.1, stroke_width=0, fill_color="#5B7088", fill_opacity=1).shift(RIGHT * 0.24)
    eyes = VGroup(*[Dot([0.29, s * 0.055, 0], radius=0.04, color=cfg.RED) for s in (1, -1)])
    return VGroup(halo(0.42, cfg.WHITE, 4, 0.10), wings, body, head, eyes).scale(size, about_point=ORIGIN).shift(point)


def car(color: str = cfg.GOLD, size: float = 1.0, sign: bool = False) -> VGroup:
    """A small car, side view, wheels on y = 0, facing right."""
    body = RoundedRectangle(width=1.0, height=0.3, corner_radius=0.09, stroke_width=0, fill_color=color, fill_opacity=1).shift(UP * 0.27)
    cabin = Polygon([-0.32, 0.4, 0], [-0.2, 0.66, 0], [0.18, 0.66, 0], [0.34, 0.4, 0], stroke_width=0, fill_color=mu.mix(color, "#000000", 0.25),
                    fill_opacity=1)
    glass = Polygon([-0.02, 0.42, 0], [-0.02, 0.61, 0], [0.15, 0.61, 0], [0.26, 0.42, 0], stroke_width=0, fill_color="#BFE7FF", fill_opacity=0.9)
    wheels = VGroup(*[VGroup(Circle(radius=0.12, stroke_width=0, fill_color="#0B1722", fill_opacity=1),
                             Circle(radius=0.055, stroke_width=0, fill_color="#A7BCCB", fill_opacity=1)).shift([x, 0.12, 0]) for x in (-0.3, 0.3)])
    group = VGroup(body, cabin, glass, wheels)
    if sign:
        group.add(RoundedRectangle(width=0.3, height=0.13, corner_radius=0.03, stroke_width=0, fill_color=cfg.WHITE, fill_opacity=1).shift(UP * 0.73))
    return group.scale(size, about_point=ORIGIN)


def drone(size: float = 1.0) -> VGroup:
    body = RoundedRectangle(width=0.42, height=0.2, corner_radius=0.08, stroke_width=0, fill_color="#DCE8F2", fill_opacity=1)
    arms = VGroup(Line([-0.5, 0.12, 0], [0.5, 0.12, 0], stroke_color="#8FA6B8", stroke_width=5))
    rotors = VGroup(*[Ellipse(width=0.46, height=0.09, stroke_width=0, fill_color=cfg.WHITE, fill_opacity=0.6).move_to([x, 0.2, 0]) for x in (-0.5, 0.5)])
    eye = Dot([0.1, -0.02, 0], radius=0.05, color=cfg.RED)
    return VGroup(halo(0.5, cfg.GOLD, 4, 0.12), arms, rotors, body, eye).scale(size, about_point=ORIGIN)


def friend(color: str, size: float = 1.0) -> VGroup:
    """A person as a head and shoulders, feet at the origin."""
    head = Circle(radius=0.15, stroke_width=0, fill_color=cfg.SKIN, fill_opacity=1).shift(UP * 0.72)
    body = RoundedRectangle(width=0.4, height=0.5, corner_radius=0.16, stroke_width=0, fill_color=color, fill_opacity=1).shift(UP * 0.3)
    return VGroup(body, head).scale(size, about_point=ORIGIN)


def robot_icon(size: float = 1.0) -> VGroup:
    """A round delivery robot from above, facing right."""
    base = Circle(radius=0.3, stroke_color=cfg.WHITE, stroke_width=3, fill_color="#3B6EA8", fill_opacity=1)
    face = RoundedRectangle(width=0.16, height=0.3, corner_radius=0.05, stroke_width=0, fill_color="#0B1722", fill_opacity=1).shift(RIGHT * 0.12)
    eyes = VGroup(*[Dot([0.13, y, 0], radius=0.035, color=cfg.TEAL) for y in (0.08, -0.08)])
    return VGroup(halo(0.5, cfg.LINE, 4, 0.14), base, face, eyes).scale(size, about_point=ORIGIN)


def station_icon(color: str = cfg.WHITE, size: float = 1.0) -> VGroup:
    """A seismic station: a small mast on a triangle."""
    tri = Triangle(stroke_color=color, stroke_width=4, fill_color=cfg.PANEL, fill_opacity=1).scale(0.26)
    return VGroup(tri, Dot(tri.get_center(), radius=0.06, color=color)).scale(size, about_point=ORIGIN)


def pencil(size: float = 1.0) -> VGroup:
    """A pencil whose point sits at the origin, leaning up to the right."""
    tip = Polygon(ORIGIN, [0.09, 0.24, 0], [-0.09, 0.24, 0], stroke_width=0, fill_color="#F2D5A0", fill_opacity=1)
    lead = Polygon(ORIGIN, [0.035, 0.09, 0], [-0.035, 0.09, 0], stroke_width=0, fill_color="#26323C", fill_opacity=1)
    shaft = Rectangle(width=0.18, height=0.75, stroke_width=0, fill_color=cfg.ORANGE, fill_opacity=1).move_to([0, 0.615, 0])
    ridge = Rectangle(width=0.06, height=0.75, stroke_width=0, fill_color="#FFC07A", fill_opacity=1).move_to([0, 0.615, 0])
    cap = RoundedRectangle(width=0.2, height=0.14, corner_radius=0.05, stroke_width=0, fill_color=cfg.ROSE, fill_opacity=1).move_to([0, 1.04, 0])
    return VGroup(shaft, ridge, tip, lead, cap).rotate(-0.55, about_point=ORIGIN).scale(size, about_point=ORIGIN)


def push_pin(point=ORIGIN, color: str = cfg.GOLD) -> VGroup:
    return VGroup(halo(0.34, color, 4, 0.2), Circle(radius=0.12, stroke_color=cfg.WHITE, stroke_width=2.5, fill_color=color,
                                                    fill_opacity=1)).move_to(point)


def note(text: str, at=None, size: int | None = None) -> Text:
    """A muted honesty label: 'illustrative', 'a legend', 'not to scale'."""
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


def verdict(ok: bool, size: float = 0.26) -> Mobject:
    return check_mark(size) if ok else cross_mark(size * 0.9)


__all__ = [name for name in dir() if not name.startswith("_")] + ["cfg", "pm", "mu", "rd", "np", "SimpleNamespace"]
