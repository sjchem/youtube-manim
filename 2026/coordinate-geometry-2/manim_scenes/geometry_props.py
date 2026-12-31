"""Props for the lesson: the coordinate plane, live drawings, point clouds,
triangles, right-angle marks, sliders, pins and a pencil. The conics and the 3D
cone are in ``manim_scenes.conic_props``.

Every plane maps model → screen through one function, ``Plane.p(x, y)``, so
``utils.visual_contract_audit`` can check a drawing against ``utils.conic_models`` without
rendering.

Colour = meaning, see ``config.py``.
"""

from __future__ import annotations

from manim_scenes.common import *
from manim_scenes.stage3d import _LiveMixin, Param
from utils.conic_data import fixed, number_tex, point_tex, signed_tex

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


def glow_path(pieces, color: str, width: float = 6.5, glow: bool = True, opacity: float = 1.0) -> VGroup:
    """Separate screen polylines drawn as one glowing curve."""
    core = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity, fill_opacity=0)
    for piece in pieces:
        if len(piece) > 1:
            core.start_new_path(np.asarray(piece[0], dtype=float))
            core.add_points_as_corners(np.asarray(piece[1:], dtype=float))
    group = VGroup()
    if glow:
        group.add(core.copy().set_stroke(color, width=width * 3.2, opacity=0.14 * opacity))
    group.add(core)
    group.core = core
    return group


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
    def curve(self, pieces, color: str = cfg.WHITE, width: float = 6.5, glow: bool = True, opacity: float = 1.0,
              clip: bool = True) -> VGroup:
        """One or more model polylines as a glowing curve, cut at the window. ``.core`` holds every piece."""
        pieces = [pieces] if isinstance(pieces, np.ndarray) else list(pieces)
        if clip:
            pieces = [part for piece in pieces for part in pm.clip_curve(piece, self.window)]
        return glow_path([self.many(piece) for piece in pieces], color, width, glow, opacity)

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


def friend(color: str, size: float = 1.0) -> VGroup:
    """A person as a head and shoulders, feet at the origin."""
    head = Circle(radius=0.15, stroke_width=0, fill_color=cfg.SKIN, fill_opacity=1).shift(UP * 0.72)
    body = RoundedRectangle(width=0.4, height=0.5, corner_radius=0.16, stroke_width=0, fill_color=color, fill_opacity=1).shift(UP * 0.3)
    return VGroup(body, head).scale(size, about_point=ORIGIN)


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
