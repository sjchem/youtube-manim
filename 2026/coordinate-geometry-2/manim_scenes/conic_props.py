"""The conics of Part 2: flat curves from one focus–directrix rule, and the 3D
double cone with its glass, its cut and the balls that touch both.

Everything is computed by ``utils.conic_models``. The 3D bodies share one cone
object and read live numbers (the tilt, the reveal) through functions, so a
scene tweens a ``Knob`` and the cone, the cut, the focus and the readout agree.
"""

from __future__ import annotations

from manim_scenes.lesson_flow import *
from manim_scenes.stage3d import Body, _segments_as_points, _value

HUES = {"circle": cfg.CIRC, "ellipse": cfg.ELLI, "parabola": cfg.PARA, "hyperbola": cfg.HYPE}


def hue(e: float) -> str:
    """The colour of the curve that eccentricity e makes, blending near the borders."""
    if e < 0.03:
        return cfg.CIRC
    if e < 0.18:
        return mu.mix(cfg.CIRC, cfg.ELLI, (e - 0.03) / 0.15)
    if e < 0.93:
        return cfg.ELLI
    if e < 0.99:
        return mu.mix(cfg.ELLI, cfg.PARA, (e - 0.93) / 0.06)
    if e <= 1.01:
        return cfg.PARA
    if e < 1.05:
        return mu.mix(cfg.PARA, cfg.HYPE, (e - 1.01) / 0.04)
    return cfg.HYPE


# ----------------------------------------------------------------------------
# Flat: one focus, one directrix
# ----------------------------------------------------------------------------


def focal_curve(plane: Plane, curve: "pm.Focal", color: str | None = None, width: float = 6.5, opacity: float = 1.0) -> VGroup:
    return plane.curve(curve.branches(), color or hue(curve.e), width, opacity=opacity)


def directrix_line(plane: Plane, x: float, color: str = cfg.DIRECTRIX, width: float = 5) -> VMobject:
    """The dashed directrix, from the bottom to the top of the plane's window."""
    y0, y1 = plane.y_range
    return plane.seg((x, y0), (x, y1), color, width, dashed=18)


def focus_dot(plane: Plane, p, color: str = cfg.FOCUS, radius: float = 0.13) -> VGroup:
    return plane.dot(p, color, radius)


def two_ways(plane: Plane, p, curve: "pm.Focal", ticks: bool = False, width: float = 6) -> VGroup:
    """From P to the focus (orange) and straight across to the directrix (pale), with the right angle at M."""
    m = (curve.directrix, p[1])
    group = VGroup(plane.seg(p, m, cfg.DIRECTRIX, width), plane.seg(p, curve.focus, cfg.FOCUS, width))
    toward = RIGHT if p[0] > m[0] else LEFT
    group.add(right_angle(plane.p(m), toward, UP if p[1] <= 0 else DOWN, 0.22, cfg.ANGLE, 4))
    if ticks:
        for a, b in ((p, m), (p, curve.focus)):
            group.add(tick_marks(plane.p(a), plane.p(b)))
    return group.add(plane.dot(p, cfg.WHITE, 0.12))


def tick_marks(a, b, count: int = 2, size: float = 0.17, color: str = cfg.WHITE) -> VMobject:
    """The little 'equal length' strokes in the middle of a segment."""
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    mark = VMobject(stroke_color=color, stroke_width=5, fill_opacity=0)
    n = np.linalg.norm(b - a)
    if n < 0.5:
        return mark
    d = (b - a) / n
    side = np.array([-d[1], d[0], 0.0]) * size
    for k in range(count):
        c = (a + b) / 2 + d * 0.13 * (k - (count - 1) / 2)
        mark.start_new_path(c - side)
        mark.add_line_to(c + side)
    return mark


def split_bar(d1: float, d2: float, full: float, at, length: float, height: float = 0.46, c1: str = cfg.FOCUS2,
              c2: str = cfg.FOCUS) -> VGroup:
    """d1 then d2 laid end to end; the gold frame is ``full`` long on the same scale."""
    x0, y = at[0] - length / 2, at[1]
    k = length / full
    a = Rectangle(width=max(d1 * k, 0.01), height=height, stroke_width=0, fill_color=c1, fill_opacity=0.95)
    b = Rectangle(width=max(d2 * k, 0.01), height=height, stroke_width=0, fill_color=c2, fill_opacity=0.95)
    a.move_to([x0 + d1 * k / 2, y, 0])
    b.move_to([x0 + (d1 + d2 / 2) * k, y, 0])
    frame = Rectangle(width=length, height=height, stroke_color=cfg.GOLD, stroke_width=5).move_to([at[0], y, 0])
    return VGroup(a, b, frame)


def e_readout(value: Callable[[], float], at, decimals: int = 2, size: int = 84, color=None) -> Callable[[], VGroup]:
    """Builder of a live 'e = 0.60' in the colour of the curve it makes, left edge fixed at ``at``."""
    def build() -> VGroup:
        v = value()
        c = color(v) if callable(color) else color or hue(v)
        head = eq("e =", int(size / MATH_SCALE), c)
        number = DecimalNumber(float(np.round(v, decimals)) + 0.0, num_decimal_places=decimals, font_size=size, color=c)
        head.move_to(np.asarray(at, dtype=float), aligned_edge=LEFT)
        number.next_to(head, RIGHT, buff=0.32)
        number.align_to(head, DOWN)
        for m in number.get_family():
            m._tile_label = True
        return VGroup(head, number)
    return build


def e_scale(value: Callable[[], float], at, length: float = 5.4, top: float = 2.0) -> Callable[[], VGroup]:
    """Builder of the e line: 0 · ellipse · 1 · hyperbola, with a bead at the value."""
    at = np.asarray(at, dtype=float)

    def build() -> VGroup:
        a = at + LEFT * length / 2
        x = lambda e: a + RIGHT * length * min(e, top) / top
        group = VGroup(Line(x(0), x(1), stroke_color=cfg.ELLI, stroke_width=9, stroke_opacity=0.75),
                       Line(x(1), x(top), stroke_color=cfg.HYPE, stroke_width=9, stroke_opacity=0.75),
                       Dot(x(0), radius=0.13, color=cfg.CIRC), Dot(x(1), radius=0.13, color=cfg.PARA),
                       eq("0", 32, cfg.CIRC).next_to(x(0), DOWN, buff=0.24), eq("1", 32, cfg.PARA).next_to(x(1), DOWN, buff=0.24))
        return group.add(glow_dot(x(value()), hue(value()), 0.19))
    return build


def curve_name(kind: str, at, size: int | None = None) -> Text:
    return txt(kind, size or cfg.FONT["title"], HUES[kind]).move_to(at)


# ----------------------------------------------------------------------------
# 3D: the cone, the glass, the cut, the balls
# ----------------------------------------------------------------------------

BACK, BALL, GLASS, CUT, FRONT, TOP = -60.0, -40.0, -20.0, -10.0, 0.0, 20.0


def _viewer_side(cone, wire, eye) -> np.ndarray:
    """Select the segments on the shell facing the eye."""
    mid = wire.mean(axis=1)
    normal = mid * np.array([1.0, -cone.k ** 2, 1.0])
    return np.einsum("ij,ij->i", normal, eye - mid) >= 0


class Shell(Body):
    """Half of the cone's surface as seen from the eye: the far side or the near side.

    ``sweep`` (0..1) reveals it as the spinning line passes; ``nappes`` is (lower, upper)."""

    keep_in_frame = True

    def __init__(self, cone, near: bool, sweep=1.0, nappes: tuple[bool, bool] = (True, True), rows: int = 15,
                 cols: int = 41, strength: float = 1.0) -> None:
        super().__init__()
        self.cone, self.near, self.sweep, self.nappes, self.strength = cone, near, sweep, nappes, strength
        self.bias = FRONT if near else BACK
        lo, hi = -cone.height if nappes[0] else 0.0, cone.height if nappes[1] else 0.0
        n_rows = rows if all(nappes) else rows // 2 + 2
        y, a = np.meshgrid(np.linspace(lo, hi, n_rows), np.linspace(0, TAU, cols), indexing="ij")
        r = cone.k * np.abs(y)
        g = np.stack([r * np.cos(a), y, r * np.sin(a)], axis=-1)
        along = np.stack((g[:, :-1], g[:, 1:]), axis=2).reshape(-1, 2, 3)
        up = np.stack((g[:-1, :], g[1:, :]), axis=2).reshape(-1, 2, 3)
        self.wire = np.concatenate((along, up))
        # The part of a turn after which the spinning line has passed each wire. Its lower end is half a turn ahead.
        seen = np.where(self.wire.mean(axis=1)[:, 1] < 0, 0.5, 0.0)
        around = np.concatenate((np.stack((a[:, :-1], a[:, 1:]), axis=2).reshape(-1, 2).mean(axis=1), a[:-1, :].reshape(-1))) / TAU
        self.turn = (around + seen) % 1.0
        ring = np.linspace(0, TAU, 73)
        self.rims = [np.column_stack([cone.k * h * np.cos(ring), np.full(73, h), cone.k * h * np.sin(ring)])
                     for h, on in ((lo, nappes[0]), (hi, nappes[1])) if on]
        self.lines = VMobject(stroke_color="#8DAAC2" if near else cfg.STEEL_BLUE, stroke_width=2.3 if near else 1.6)
        self.skins = [VMobject(stroke_width=0, fill_color=cfg.STEEL_BLUE) for _ in self.rims]
        self.edges = [VMobject(stroke_color="#B9D2E6", stroke_width=3.2, fill_opacity=0) for _ in self.rims]
        self.mob = VGroup(*self.skins, self.lines, *(self.edges if near else ()))

    def place(self, stage, R, visibility) -> None:
        self.depth_key = 0.0
        eye = np.array([0.0, 0.0, stage.distance]) @ R
        sweep = float(np.clip(_value(self.sweep), 0, 1))
        near = _viewer_side(self.cone, self.wire, eye)
        keep = (near == self.near) & (self.turn < sweep)
        screen = stage.project(self.wire[keep].reshape(-1, 3), R)[0]
        self.lines.points = _segments_as_points(screen) if len(screen) else np.zeros((0, 3))
        self.lines.set_stroke(opacity=(0.72 if self.near else 0.34) * visibility * self.strength)
        for skin, edge, rim in zip(self.skins, self.edges, self.rims):
            flat = stage.project(np.vstack([rim, [(0, 0, 0)]]), R)[0]
            if not self.near:
                hull = mu.convex_hull_2d(flat[:, :2])
                pts = np.column_stack([hull, np.zeros(len(hull))])
                skin.set_points_as_corners([*pts, pts[0]])
                skin.set_fill(opacity=0.20 * visibility * self.strength * max(sweep - 0.75, 0) * 4)
            count = max(int(round(72 * sweep)) + 1, 1)
            edge.set_points_as_corners(flat[:count])
            edge.set_stroke(opacity=0.9 * visibility * self.strength)


def _behind_cone(cone, points, eye, height_range) -> np.ndarray:
    """Whether the segment from the camera to each point hits the finite cone first."""
    ray = points - eye
    form = np.array([1.0, -cone.k ** 2, 1.0])
    a = np.sum(ray * ray * form, axis=1)
    b = 2 * (ray @ (form * eye))
    c = float(eye @ (form * eye))
    discriminant = b * b - 4 * a * c
    # The second root also gives the linear solution when a ray is parallel to a generator.
    q = -0.5 * (b + np.copysign(np.sqrt(np.maximum(discriminant, 0.0)), b))
    roots = np.stack((np.divide(q, a, out=np.zeros_like(a), where=np.abs(a) > 1e-10),
                      np.divide(c, q, out=np.zeros_like(q), where=np.abs(q) > 1e-10)))
    height = eye[1] + roots * ray[:, 1]
    lo, hi = height_range
    hits = (roots > 1e-5) & (roots < 1 - 1e-5) & (height >= lo) & (height <= hi)
    return (discriminant >= 0) & hits.any(axis=0)


class Glass(Body):
    """The flat sheet, tilted by ``tilt()`` about the cone's pivot. ``reach(tilt)`` = how far it runs down and up."""

    def __init__(self, cone, tilt, reach, wide: float = 1.9, strength: float = 1.0, *, occlusion=None) -> None:
        super().__init__()
        self.cone, self.tilt, self.reach, self.wide, self.strength, self.bias = cone, tilt, reach, wide, strength, GLASS
        self.occlusion = occlusion
        self.sheet = VMobject(stroke_color="#BFE3F5", stroke_width=2.6, fill_color="#9FD8F5")
        self.shine = VMobject(stroke_color=cfg.WHITE, stroke_width=3)
        self.clear_edge = VMobject(stroke_color="#BFE3F5", stroke_width=2.6)
        self.covered_edge = VMobject(stroke_color="#89AABF", stroke_width=1.6)
        self.mob = VGroup(self.sheet, self.covered_edge, self.clear_edge, self.shine)

    def corners(self) -> np.ndarray:
        lo, hi = self.reach(_value(self.tilt))
        w = self.wide
        return self.cone.in_space(np.array([(lo, -w), (hi, -w), (hi, w), (lo, w), (lo, -w)]), _value(self.tilt))

    def place(self, stage, R, visibility) -> None:
        self.depth_key = 0.0
        corners = self.corners()
        self.sheet.set_points_as_corners(stage.project(corners, R)[0])
        if self.occlusion is not None:
            self.sheet.set_fill(opacity=0.055 * visibility * self.strength).set_stroke(opacity=0.0)
            self._place_edges(corners, stage, R, visibility)
            return
        self.sheet.set_fill(opacity=0.13 * visibility * self.strength).set_stroke(opacity=0.75 * visibility)
        lo, hi = self.reach(_value(self.tilt))
        w, m = self.wide, hi - lo
        glint = self.cone.in_space(np.array([(hi - 0.12 * m, -0.82 * w), (hi - 0.30 * m, -0.82 * w)]), _value(self.tilt))
        self.shine.set_points_as_corners(stage.project(glint, R)[0])
        self.shine.set_stroke(opacity=0.5 * visibility)

    def _place_edges(self, corners, stage, R, visibility) -> None:
        cone, heights = self.occlusion
        eye = np.array([0.0, 0.0, stage.distance]) @ R
        # Sample only the perimeter. The shaded conic marks the interior of the slice.
        t = np.linspace(0.0, 1.0, 129)[None, :, None]
        points = corners[:-1, None, :] + (corners[1:] - corners[:-1])[:, None, :] * t
        edges = np.stack((points[:, :-1], points[:, 1:]), axis=2).reshape(-1, 2, 3)
        covered = _behind_cone(cone, edges.mean(axis=1), eye, heights)
        projected = stage.project(edges.reshape(-1, 3), R)[0].reshape(-1, 2, 3)
        self.covered_edge.points = _segments_as_points(projected[covered].reshape(-1, 3))
        self.clear_edge.points = _segments_as_points(projected[~covered].reshape(-1, 3))
        self.covered_edge.set_stroke(opacity=0.17 * visibility)
        self.clear_edge.set_stroke(opacity=0.78 * visibility)


def _section_loops(cone, tilt) -> list[np.ndarray]:
    return [cone.in_space(uv, tilt) for uv in cone.branches(tilt)]


class Cut(Body):
    """The curve shared by the cone and the glass, computed by the model; a closed cut is filled."""

    keep_in_frame = True

    def __init__(self, cone, tilt, color, fill: float = 0.22, upper_only: bool = False, width: float = 7.5) -> None:
        super().__init__()
        self.cone, self.tilt, self.tint, self.fill, self.upper_only, self.bias = cone, tilt, color, fill, upper_only, CUT
        self.area = VMobject(stroke_width=0)
        self.glow = VMobject(stroke_width=width * 3, fill_opacity=0)
        self.core = VMobject(stroke_width=width, fill_opacity=0)
        self.mob = VGroup(self.area, self.glow, self.core)

    def loops(self) -> list[np.ndarray]:
        tilt = _value(self.tilt)
        loops = _section_loops(self.cone, tilt)
        return [p for p in loops if p[:, 1].mean() > 0] if self.upper_only else loops

    def place(self, stage, R, visibility) -> None:
        self.depth_key = 0.0
        loops, color = self.loops(), _value(self.tint)
        for mob in (self.area, self.glow, self.core):
            mob.clear_points()
        for xyz in loops:
            screen = stage.project(xyz, R)[0]
            for mob in (self.glow, self.core):
                mob.start_new_path(screen[0])
                mob.add_points_as_corners(screen[1:])
        if len(loops) == 1 and np.linalg.norm(loops[0][0] - loops[0][-1]) < 1e-3:
            self.area.set_points_as_corners(stage.project(loops[0], R)[0])
        self.area.set_fill(color, opacity=self.fill * visibility)
        self.glow.set_stroke(color, opacity=0.18 * visibility)
        self.core.set_stroke(color, opacity=visibility)


class _ShellTrace(Body):
    """One visible side of a curve on the cone, painted at the matching depth."""

    keep_in_frame = True

    def __init__(self, cone, loops, tint, *, near, width, fill=0.0, reveal=lambda: 1.0) -> None:
        super().__init__()
        self.cone, self.loops, self.tint = cone, loops, tint
        self.near, self.fill, self.reveal = near, fill, reveal
        self.bias = FRONT + 1 if near else BALL - 5
        self.area = VMobject(stroke_width=0)
        self.stroke = VMobject(stroke_width=width if near else width * 0.72, fill_opacity=0)
        self.mob = VGroup(self.area, self.stroke)

    def place(self, stage, R, visibility) -> None:
        alpha = visibility * self.reveal()
        self.area.clear_points()
        self.stroke.clear_points()
        if alpha <= 0.004:
            return
        loops = self.loops()
        if not loops:
            return
        eye = np.array([0.0, 0.0, stage.distance]) @ R
        wire = np.concatenate([np.stack((xyz[:-1], xyz[1:]), axis=1) for xyz in loops])
        keep = _viewer_side(self.cone, wire, eye) == self.near
        projected = stage.project(wire[keep].reshape(-1, 3), R)[0]
        self.stroke.points = _segments_as_points(projected)
        color = _value(self.tint)
        self.stroke.set_stroke(color=color, opacity=alpha * (1.0 if self.near else 0.58))
        if self.fill and len(loops) == 1 and np.linalg.norm(loops[0][0] - loops[0][-1]) < 1e-3:
            self.area.set_points_as_corners(stage.project(loops[0], R)[0])
            self.area.close_path()
            self.area.set_fill(color, opacity=self.fill * alpha)


def _add_shell_trace(stage, cone, loops, color, width, fill=0.0):
    near = _ShellTrace(cone, loops, color, near=True, width=width)
    far = _ShellTrace(cone, loops, color, near=False, width=width, fill=fill, reveal=lambda: near.presence)
    stage.add_body(far, near)
    return near


def dandelin_cut(stage, cone, tilt, color, fill=0.22):
    """Highlight the shared edge and show the glass inside a closed cut."""
    return _add_shell_trace(stage, cone, lambda: _section_loops(cone, _value(tilt)), color, 6.5, fill)


class TouchBall(Ball):
    """A polished ball whose centre and radius are read from the model every frame."""

    def __init__(self, where: Callable[[], tuple[np.ndarray, float]], color: str, bias: float = BALL) -> None:
        super().__init__(lambda: where()[0], 1.0, color)
        self.source, self.bias = where, bias

    def place(self, stage, R, visibility) -> None:
        self.radius = float(self.source()[1])
        super().place(stage, R, visibility)
        self.depth_key = 0.0


def on_top(body, bias: float = TOP):
    """Draw a stage body above the cone, whatever its depth."""
    body.bias = bias
    return body


def cone_stage(stage, cone, tilt, reach, color, *, sweep=1.0, nappes=(True, True), wide: float = 1.9, fill: float = 0.22,
               strength: float = 1.0, depth: bool = False) -> SimpleNamespace:
    """The far shell, the glass, the cut and the near shell on one stage. Glass and cut start hidden."""
    cut = dandelin_cut(stage, cone, tilt, color, fill) if depth else Cut(cone, tilt, color, fill)
    heights = (-cone.height if nappes[0] else 0.0, cone.height if nappes[1] else 0.0)
    glass = Glass(cone, tilt, reach, wide, occlusion=(cone, heights) if depth else None)
    parts = SimpleNamespace(back=Shell(cone, False, sweep, nappes, strength=strength), glass=glass,
                            cut=cut, front=Shell(cone, True, sweep, nappes, strength=strength))
    hidden(parts.glass, parts.cut)
    stage.add_body(parts.back, parts.glass, parts.cut, parts.front)
    return parts


def sheet_reach(tilt: float) -> tuple[float, float]:
    """How far Part 1's glass runs down and up its own slope on the double cone."""
    k = tilt / pm.CONE.hyperbola_tilt
    return -2.1 - 2.0 * k, 2.75 - 1.05 * k


def flat_cut(cone, tilt: float, color: str, at, size: float = 0.85, reach=sheet_reach) -> VGroup:
    """The cut seen face-on: its true shape."""
    middle = sum(reach(tilt)) / 2
    at = np.asarray(at, dtype=float)
    return glow_path([np.column_stack([p[:, 1], p[:, 0] - middle, 0 * p[:, 0]]) * size + at for p in cone.branches(tilt)], color)


def ring_curve(stage, cone, height, color: str = cfg.GOLD, width: float = 6):
    """Draw the contact ring on the far and near walls of the cone."""
    angle = np.linspace(0, TAU, 121)

    def points():
        y = _value(height)
        return [np.column_stack([cone.k * y * np.cos(angle), np.full_like(angle, y), cone.k * y * np.sin(angle)])]

    return _add_shell_trace(stage, cone, points, color, width)


def way(a, b, color: str, width: float = 7) -> Segment:
    """A straight way between two live 3D points, drawn above the cone."""
    return on_top(Segment(a, b, color, width, 1.0))


def length_bars(rows, x0: float, scale: float, height: float = 0.44) -> VGroup:
    """Bars from one starting line: rows of (length, y, colour), all on one scale."""
    out = VGroup()
    for value, y, color in rows:
        w = max(value * scale, 0.02)
        out.add(Rectangle(width=w, height=height, stroke_width=0, fill_color=color, fill_opacity=0.95).move_to([x0 + w / 2, y, 0]))
    return out


def spot(point, color: str = cfg.WHITE, radius: float = 0.12) -> Tag:
    """A glowing point pinned to a (live) 3D position."""
    return Tag(glow_dot(ORIGIN, color, radius), point)


def named(latex: str, point, offset, color: str = cfg.WHITE, size: int | None = None) -> Tag:
    return Tag(eq(latex, size or cfg.FONT["body"], color), point, np.asarray(offset, dtype=float))


def family_row(size: float = 1.0, y: float = 0.7, xs=(-5.7, -1.95, 1.95, 5.7), names: bool = True) -> VGroup:
    """The four true cuts side by side, each at its own scale, in the family's colours."""
    row = VGroup()
    C = pm.CONE
    for kind, tilt, x in zip(C.names, C.tilts, xs):
        shape = flat_cut(C, tilt, HUES[kind], ORIGIN, 1.0)
        reach = max(shape.core.width / 2.5, shape.core.height / 3.4)
        shape = flat_cut(C, tilt, HUES[kind], ORIGIN, size / reach).move_to([x, y, 0])
        item = VGroup(shape)
        if names:
            item.add(txt(kind, cfg.FONT["body"], HUES[kind]).move_to([x, y - 2.6 * size, 0]))
        row.add(item)
    return row


__all__ = [name for name in dir() if not name.startswith("_")] + ["cfg", "pm", "mu", "rd", "np", "SimpleNamespace", "_value", "_segments_as_points"]
