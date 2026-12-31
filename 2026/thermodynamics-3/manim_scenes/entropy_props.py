"""The lesson's recurring props, every one driven by ``utils.entropy_models``.

* ``glass_stage`` — a projected 3D glass of 41 shards that falls, shatters and
  (with its time knob run backwards) reassembles: ``pm.SHATTER``.
* ``coffee_stage`` — a 3D mug whose coffee cools (colour, steam, heat arrows).
* ``ice_stage`` — a 3D ice cube on a plate that melts into a puddle.
* ``SplitBox`` — the 2D two-halved box with four named molecules (scenes 03, 06).
* ``share_bars`` — the arrangements per split, drawn against the share on the
  left (0 … 100 %), so 4, 20 and 100 molecules compare on one axis.
* ``gas_box_stage`` — the 3D box of a hundred molecules (``pm.EXPANSION``)
  with a liftable partition; its time knob plays the recorded expansion
  forward and backward (the integrator is exactly time-reversible).
* ``MiniBox`` — small 2D boxes where entropy grows: expand, warm, melt.
* ``SignedBar`` — a live bar above or below a baseline (ΔS and ΔG accounts).
* ``reservoir_stage`` — two 3D reservoirs joined by a bar; heat packets travel.
* ``crystal_stage`` — a 4 × 4 × 4 perfect crystal whose jiggle follows T.
* ``EntropyPlot`` — water's absolute entropy, S rising from 0 K with jumps.
* ``LinePlot`` — ΔG against T (scenes 12, 13).
* ``ValleyPlot`` + ``flask_stage`` — the Gibbs valley of A ⇌ B and a box of
  molecules flipping at the model's rates (scene 14).
* ``landscape_stage`` — the diamond / graphite energy landscape (scene 15).
"""

from __future__ import annotations

from manim_scenes.common import *
from manim_scenes.stage3d import Body, _value, _vec


# ----------------------------------------------------------------------------
# Small 2D helpers
# ----------------------------------------------------------------------------


def note(text: str, color: str = cfg.MUTED, size: int | None = None) -> Text:
    """A muted honesty label: 'illustrative', 'schematic', 'slowed down'."""
    return txt(text, size or cfg.FONT["tiny"], color)


def chem(formula: str, size: int | None = None, color: str = cfg.WHITE) -> MathTex:
    """Upright chemistry: chem('CO_2 + 2H_2O(l)'); '->' becomes a long arrow."""
    body = formula.replace("<=>", r"\;\rightleftharpoons\;").replace("->", r"\;\longrightarrow\;").replace("+", r"\,+\,")
    return eq(rf"\mathrm{{{body}}}", size or cfg.FONT["body"], color)


def flow_arrow(start, end, color: str, label: str | None = None, side=UP, size: int | None = None) -> VGroup:
    """A static glowing arrow with an optional TeX label beside its middle."""
    arrow = VecArrow(np.asarray(start, dtype=float), np.asarray(end, dtype=float), color, width=0.14, tip_len=0.38)
    group = VGroup(arrow)
    if label:
        tag = eq(label, size or cfg.FONT["body"], color)
        mid = (np.asarray(start, dtype=float) + np.asarray(end, dtype=float)) / 2
        tag.next_to(mid, side, buff=0.25)
        group.add(tag)
        group.tag = tag
    group.arrow = arrow
    return group


def lines(*rows: str, color: str = cfg.WHITE, size: int | None = None, buff: float = 0.2) -> VGroup:
    """Short stacked text lines (centred): never one long shrunken line."""
    return VGroup(*[txt(r, size or cfg.FONT["body"], color) for r in rows]).arrange(DOWN, buff=buff)


class Thermometer(VGroup):
    """A 2D thermometer. Its column height and colour follow ``reading()``.

    ``tint`` maps a reading to the kelvin colour scale (for a °C reading)."""

    def __init__(self, reading: Callable[[], float], at=ORIGIN, height: float = 3.0, *, low: float = 150.0,
                 high: float = 400.0, unit: str = "K", decimals: int = 0, show: bool = True, label: str = "T",
                 tint: Callable[[float], float] | None = None) -> None:
        super().__init__()
        self.reading, self.low, self.high = reading, low, high
        self.tint = tint or (lambda v: v)
        tube = RoundedRectangle(width=0.42, height=height, corner_radius=0.21, stroke_color=cfg.WHITE,
                                stroke_width=3, stroke_opacity=0.85, fill_color=cfg.PANEL, fill_opacity=0.9)
        color = cfg.temp_color(self.tint(reading()))
        bulb = Circle(radius=0.36, stroke_color=cfg.WHITE, stroke_width=3, fill_color=color,
                      fill_opacity=1).move_to(tube.get_bottom() + DOWN * 0.18)
        column = Rectangle(width=0.2, height=0.1, stroke_width=0, fill_color=color, fill_opacity=1)
        glow = Rectangle(width=0.36, height=0.1, stroke_width=0, fill_color=color, fill_opacity=0.2)
        ticks = VGroup(*[Line(LEFT * 0.12, RIGHT * 0.12, stroke_color=cfg.MUTED, stroke_width=2).move_to(
            tube.get_center() + RIGHT * 0.33 + UP * (height * (f - 0.5) * 0.85)) for f in np.linspace(0.1, 0.9, 5)])
        name = eq(label, cfg.FONT["label"], cfg.WHITE).next_to(tube, UP, buff=0.18)
        self.add(glow, tube, column, bulb, ticks, name)
        self.tube, self.column, self.bulb, self.glow_rect, self.name = tube, column, bulb, glow, name
        self.span = height - 0.3
        self.readout = None
        if show:
            number = DecimalNumber(reading(), num_decimal_places=decimals, font_size=cfg.FONT["body"] * MATH_SCALE,
                                   color=cfg.WHITE)
            number.set_stroke(cfg.BG, width=0.6, opacity=0.85, background=True)
            unit_mob = txt(unit, cfg.FONT["body"], cfg.MUTED)
            self.readout = VGroup(number, unit_mob).arrange(RIGHT, buff=0.18, aligned_edge=DOWN)
            self.readout.next_to(bulb, DOWN, buff=0.22)
            self.add(self.readout)
        self.move_to(at)
        self.refresh()
        self.add_updater(lambda m: m.refresh())

    def fraction(self, value: float) -> float:
        return float(np.clip((value - self.low) / (self.high - self.low), 0.02, 1.0))

    def refresh(self) -> None:
        t = float(self.reading())
        h = self.span * self.fraction(t)
        base = self.tube.get_bottom()[1] + 0.06
        x = self.tube.get_center()[0]
        color = cfg.temp_color(self.tint(t))
        for rect in (self.column, self.glow_rect):
            rect.stretch_to_fit_height(h)
            rect.move_to([x, base + h / 2, 0])
            rect.set_fill(color)
        self.bulb.set_fill(color)
        if self.readout is not None:
            number, unit_mob = self.readout
            number.set_value(t)
            unit_mob.next_to(number, RIGHT, buff=0.18, aligned_edge=DOWN)


def celsius_tint(span: tuple[float, float], kelvin: tuple[float, float] = (240.0, 380.0)) -> Callable[[float], float]:
    """Map a °C range onto the kelvin colour scale."""
    (a, b), (ka, kb) = span, kelvin
    return lambda c: ka + (kb - ka) * float(np.clip((c - a) / (b - a), 0, 1))


class LiveDisc(Disc):
    """A ``Disc`` whose colour is read every frame (a coffee surface that cools)."""

    def __init__(self, centre, radius, color_fn: Callable[[], str], **kwargs) -> None:
        super().__init__(centre, radius, color_fn(), **kwargs)
        self.color_fn = color_fn
        self._shown = None

    def place(self, stage, R, visibility) -> None:
        super().place(stage, R, visibility)
        c = self.color_fn()
        if c != self._shown:
            for layer in self.layers:
                layer.set_fill(c)
            self._shown = c


class LiveDots(Dots):
    """``Dots`` whose colour is re-read every frame from ``color_fn``."""

    def __init__(self, points, color_fn: Callable[[], str], **kwargs) -> None:
        super().__init__(points, color_fn(), **kwargs)
        self.color_fn = color_fn
        self._shown_color = None

    def place(self, stage, R, visibility) -> None:
        super().place(stage, R, visibility)
        c = self.color_fn()
        if c != self._shown_color:
            for base, middle, _ in self.layers:
                base.set_fill(mu.shade(c, 0.55))
                middle.set_fill(c)
            self._shown_color = c


def box_edges(half, color: str = cfg.GLASS, width: float = 2.2, opacity: float = 0.55) -> list[Segment]:
    """The twelve edges of an axis-aligned box centred on the origin."""
    hx, hy, hz = half
    corners = np.array([[x, y, z] for x in (-hx, hx) for y in (-hy, hy) for z in (-hz, hz)])
    out = []
    for i, a in enumerate(corners):
        for b in corners[i + 1:]:
            if np.count_nonzero(np.abs(a - b) > 1e-9) == 1:
                out.append(Segment(a, b, color, width, opacity))
    return out


# ----------------------------------------------------------------------------
# Scene 01 / 16 — the glass that shatters
# ----------------------------------------------------------------------------


class _ShardCache:
    """Corners of every shard at the knob's current time, computed once per frame."""

    def __init__(self, model: pm.Shatter, time: Knob) -> None:
        self.model, self.time = model, time
        self._t, self._corners = None, None

    def corners(self, k: int) -> np.ndarray:
        t = float(self.time())
        if t != self._t:
            self._corners, self._t = self.model.corners(t), t
        return self._corners[k]


def glass_stage(at=ORIGIN, *, zoom: float = 1.0, yaw: float = 0.35, pitch: float = 0.3) -> tuple[Stage, SimpleNamespace]:
    """The falling glass on a tiled floor; ``ns.time`` (0 … ``SHATTER.total``) is the film's clock."""
    S = pm.SHATTER
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=18)
    time = Knob(0.0)
    cache = _ShardCache(S, time)
    floor = Grid([0, S.floor, 0], [1, 0, 0], [0, 0, 1], (-3.4, 3.4), (-2.2, 2.2), step=0.55, major=4,
                 color=cfg.GRID, opacity=0.55, fill=cfg.PANEL_2, fill_opacity=0.5)
    shards, rim = [], []
    for k in range(S.n):
        is_base = k == S.n - 1
        face = Face(lambda k=k: cache.corners(k), cfg.GLASS,
                    opacity=0.25 if not is_base else 0.43, edge_opacity=0.60)
        shards.append(face)
        if not is_base and k % S.rings == S.rings - 1:
            rim.append(Curve(lambda k=k: cache.corners(k)[2:4], cfg.ICE_BLUE,
                             width=3.0, glow=False, bias=0.05))
    shadow = Disc(lambda: [0.0, S.floor + 0.01, 0.0],
                  lambda: S.radius * (1.25 + 0.5 * float(np.clip(time() / max(S.t_hit, 1e-6), 0, 1))),
                  "#000814", opacity=0.45, soft=True)
    impact_time = 0.35
    def impact_progress():
        return float(np.clip((time() - S.t_hit) / impact_time, 0.0, 1.0))

    flash = Disc([0, S.floor + 0.015, 0], lambda: 0.38 + 1.25 * impact_progress(), cfg.ICE_BLUE,
                 opacity=0.36, soft=True, bias=-0.1)

    def impact(_stage):
        progress = impact_progress()
        flash.presence = np.sin(np.pi * progress) * (1 - progress)

    stage.add_body(floor, shadow, flash, *shards, *rim)
    stage.add_updater(impact, index=0, call_updater=True)
    stage.refresh()
    return stage, SimpleNamespace(time=time, shards=shards, floor=floor, shadow=shadow, model=S)


# ----------------------------------------------------------------------------
# Scene 01 — the cooling coffee
# ----------------------------------------------------------------------------


def coffee_stage(at=ORIGIN, *, zoom: float = 1.0, yaw: float = 0.2, pitch: float = 0.32) -> tuple[Stage, SimpleNamespace]:
    """A mug of coffee; ``ns.clock`` (film seconds of the time-lapse) drives ``pm.COFFEE``."""
    C = pm.COFFEE
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=18)
    clock = Knob(0.0)
    temp = lambda: C.temperature(clock())  # noqa: E731
    hot = lambda: float(np.clip((temp() - C.t_room) / (C.t_hot - C.t_room), 0, 1))  # noqa: E731
    table = Block([0.0, -1.55, 0.0], (5.2, 0.22, 3.0), cfg.WOOD, edge=cfg.WOOD_DARK)
    mug = Drum([0.0, -0.5, 0.0], 0.95, 0.95, cfg.MUG, axis=(0.0, 1.0, 0.0), sectors=2, stripe=cfg.MUG, rim="#FFFFFF")
    handle = Hoop([1.05, -0.45, 0.0], 0.42, cfg.MUG, axis=(0.0, 0.0, 1.0))
    surface = LiveDisc(lambda: [0.0, 0.32, 0.0], 0.86, lambda: mu.mix(cfg.COFFEE, cfg.temp_color(273.15 + temp()), 0.35),
                       opacity=1.0)
    surface.bias = 2.0
    steam = []
    for k, (x0, z0) in enumerate(((-0.35, 0.1), (0.1, -0.2), (0.4, 0.25))):
        def wisp(k=k, x0=x0, z0=z0):
            s = np.linspace(0, 1, 30)
            ph = 1.7 * stage.clock + 2.1 * k
            return np.column_stack([x0 + 0.18 * np.sin(5 * s + ph) * s, 0.45 + 2.0 * s, z0 + 0.12 * np.cos(4 * s + ph)])

        curve = Curve(wisp, cfg.WHITE, width=4, opacity=0.55)
        steam.append(curve)
    arrows = []
    for a in np.linspace(0, 2 * np.pi, 6, endpoint=False):
        d = np.array([np.cos(a), 0.0, np.sin(a)])
        arrows.append(Vector(d * 1.15 + [0, -0.3, 0], d * 2.2 + [0, -0.3, 0], cfg.HEAT, width=0.09, tip=0.26))
    stage.add_body(table, mug, handle, surface, *steam)
    stage.add_overlay(*arrows)

    def follow(_m, dt):
        h = hot()
        for curve in steam:
            curve.presence = h
        for arrow in arrows:
            arrow.presence = min(1.0, 1.6 * h) * getattr(arrow, "gate", 1.0)

    stage.add_updater(follow, index=0)
    return stage, SimpleNamespace(clock=clock, temp=temp, steam=steam, arrows=arrows, mug=mug, surface=surface)


# ----------------------------------------------------------------------------
# Scenes 02 / 12 — an ice cube melting on a plate
# ----------------------------------------------------------------------------


def ice_stage(at=ORIGIN, *, zoom: float = 1.0, yaw: float = 0.55, pitch: float = 0.38, side: float = 1.5) -> tuple[Stage, SimpleNamespace]:
    """``ns.melt`` (0 … 1) is the melted fraction: the cube shrinks, the puddle spreads."""
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=18)
    melt = Knob(0.0)
    plate_y = -0.9
    plate_base = Disc([0.0, plate_y - 0.095, 0.0], 2.06, cfg.PANEL_2, opacity=0.9, bias=-51)
    plate = Disc([0.0, plate_y, 0.0], 2.1, cfg.STEEL, opacity=0.36, stroke=cfg.ICE_BLUE, bias=-50)
    size = lambda: side * max(1 - melt(), 1e-4) ** (1 / 3)  # noqa: E731
    cube = Block(lambda: [0.0, plate_y + size() / 2 + 0.01, 0.0], (side, side, side), "#93D9F9", heading=0.4,
                 opacity=0.74, edge=cfg.ICE_BLUE)
    puddle = Disc([0.0, plate_y + 0.005, 0.0], lambda: 0.24 + 1.62 * np.sqrt(melt()), cfg.WATER,
                  opacity=0.64, soft=True, stroke="#83CCF8", bias=-40)

    def resize(_m, dt):
        s = size()
        cube.half = np.full(3, s / 2)
        cube.presence = min(1.0, (1 - melt()) / 0.04)
        puddle.presence = min(0.7, 3 * melt())

    stage.add_body(plate_base, plate, puddle, cube)
    stage.add_updater(resize, index=0, call_updater=True)
    stage.refresh()
    return stage, SimpleNamespace(melt=melt, cube=cube, puddle=puddle, plate=plate)


# ----------------------------------------------------------------------------
# Scenes 03 / 06 — the two-halved box and the four named molecules
# ----------------------------------------------------------------------------

#: Slot offsets (in units of the half-box) for molecules 0..3 inside either half.
SLOTS = ((-0.22, 0.24), (0.22, 0.24), (-0.22, -0.24), (0.22, -0.24))


class SplitBox(VGroup):
    """A 2D box split by a dashed partition; molecule i sits in slot i of the left or right half.

    ``arrangement`` is a tuple of 1 (left) / 0 (right), one per molecule."""

    def __init__(self, arrangement=(1, 1, 0, 0), *, width: float = 4.4, height: float = 2.4, at=ORIGIN,
                 radius: float = 0.24, labels: bool = True, partition: bool = True) -> None:
        super().__init__()
        self.w, self.h, self.r = width, height, radius
        frame = RoundedRectangle(width=width, height=height, corner_radius=min(0.18, height / 6), stroke_color=cfg.GLASS,
                                 stroke_width=3 if width > 2 else 2, fill_color=cfg.PANEL, fill_opacity=0.55)
        self.frame = frame
        self.add(frame)
        self.wall = DashedLine(UP * height / 2, DOWN * height / 2, color=cfg.GLASS, stroke_width=2.5 if width > 2 else 1.6,
                               dash_length=0.12 if width > 2 else 0.06)
        if partition:
            self.add(self.wall)
        self.balls = VGroup()
        for i, side in enumerate(arrangement):
            ball = bead(self.slot(i, side), cfg.MOLECULE_COLORS[i], radius)
            if labels:
                num = txt(str(i + 1), max(int(radius * 120), 20), cfg.BG).move_to(ball)
                decorative(num)
                ball.add(num)
            self.balls.add(ball)
        self.add(self.balls)
        self.arrangement = tuple(arrangement)
        self.move_to(at)

    def slot(self, i: int, side: int) -> np.ndarray:
        cx = self.frame.get_center()[0] if hasattr(self, "frame") else 0.0
        cy = self.frame.get_center()[1] if hasattr(self, "frame") else 0.0
        sx = -self.w / 4 if side else self.w / 4
        dx, dy = SLOTS[i]
        return np.array([cx + sx + dx * self.w / 2, cy + dy * self.h, 0.0])

    def move(self, i: int, side: int) -> Animation:
        """Send molecule i to the given half."""
        return self.balls[i].animate.move_to(self.slot(i, side))


def share_bars(counting: pm.Counting, *, at=ORIGIN, width: float = 9.0, height: float = 3.6,
               color: str = cfg.COUNT, labels: bool = True) -> VGroup:
    """Arrangements per split against the share of molecules on the left (0 … 100 %).

    Heights are scaled to the tallest bar, so the shape (not the size) is compared."""
    n = counting.n
    peak = max(counting.ways(k) for k in range(n + 1))
    step = width / (n + 1)
    bar_w = min(step * 0.82, 1.1)
    base = Line(LEFT * width / 2, RIGHT * width / 2, stroke_color=cfg.MUTED, stroke_width=3)
    bars = VGroup()
    for k in range(n + 1):
        x = -width / 2 + step * (k + 0.5)
        h = max(height * counting.ways(k) / peak, 0.004)
        bars.add(Rectangle(width=bar_w, height=h, stroke_width=0 if n > 30 else 1.5, stroke_color=mu.shade(color, 0.6),
                           fill_color=color, fill_opacity=0.9).move_to([x, h / 2, 0]))
    group = VGroup(base, bars)
    ticks = VGroup()
    if labels:
        for share, label in ((0.0, "0 %"), (0.5, "50 %"), (1.0, "100 %")):
            x = -width / 2 + share * width
            ticks.add(Line([x, -0.08, 0], [x, 0.08, 0], stroke_color=cfg.MUTED, stroke_width=2.5),
                      txt(label, cfg.FONT["tiny"], cfg.MUTED).move_to([x, -0.38, 0]))
        group.add(ticks)
    group.move_to(at, aligned_edge=DOWN)
    group.base, group.bars, group.ticks = base, bars, ticks
    return group


# ----------------------------------------------------------------------------
# Scene 05 — a hundred molecules spread through a box
# ----------------------------------------------------------------------------


def gas_box_stage(at=ORIGIN, *, zoom: float = 1.0, yaw: float = 0.42, pitch: float = 0.3) -> tuple[Stage, SimpleNamespace]:
    """``ns.time`` plays ``pm.EXPANSION`` (0 … total); ``ns.wall`` (0 … 1) is the partition's presence."""
    E = pm.EXPANSION
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=22)
    time = Knob(0.0)
    hx, hy, hz = E.half
    left_tint = Face([[-hx, -hy, -hz], [0, -hy, -hz], [0, -hy, hz], [-hx, -hy, hz]], cfg.GAS, opacity=0.10,
                     edge_opacity=0.0)
    floor = Face([[-hx, -hy, -hz], [hx, -hy, -hz], [hx, -hy, hz], [-hx, -hy, hz]], cfg.GLASS, opacity=0.06,
                 edge_opacity=0.0)
    floor.bias = left_tint.bias = -100
    wall = Face([[0, -hy, -hz], [0, hy, -hz], [0, hy, hz], [0, -hy, hz]], cfg.GLASS, opacity=0.22, edge_opacity=0.9)
    gas = Dots(lambda: E.at(time()), cfg.GAS, radius=0.085)
    gas.keep_in_frame = True
    stage.add_body(floor, left_tint, *box_edges(E.half), wall, gas)
    return stage, SimpleNamespace(time=time, wall=wall, gas=gas, left_tint=left_tint, model=E)


# ----------------------------------------------------------------------------
# Scene 07 — three small boxes where entropy grows
# ----------------------------------------------------------------------------


class MiniBox(VGroup):
    """A small 2D box of molecules: ``kind`` is 'expand', 'warm' or 'melt'; ``self.knob`` (0 … 1) drives it."""

    def __init__(self, kind: str, at=ORIGIN, size: float = 3.0, n: int = 24, seed: int = 0) -> None:
        super().__init__()
        self.kind, self.size, self.knob = kind, size, Knob(0.0)
        half = size / 2
        self.frame = RoundedRectangle(width=size, height=size, corner_radius=0.16, stroke_color=cfg.GLASS,
                                      stroke_width=3, fill_color=cfg.PANEL, fill_opacity=0.6)
        self.add(self.frame)
        inner = half - 0.16
        self.sim = pm.GasSim(n, [-inner, -inner, -1], [inner, inner, 1], seed=cfg.SEED + 70 + seed, speed=1.1)
        if kind == "expand":
            self.sim.pos[:, 0] = -inner + (self.sim.pos[:, 0] + inner) * 0.45
        rng = np.random.default_rng(cfg.SEED + 90 + seed)
        side = int(round(np.sqrt(n)))
        g = np.linspace(-0.55, 0.55, side) * inner
        self.sites = np.array([[x, y - 0.25 * inner, 0.0] for y in g for x in g])[:n]
        self.phase = rng.uniform(0, TAU, (n, 2))
        self.dots = VGroup(*[Circle(radius=0.085 if kind != "melt" else 0.1, stroke_width=0,
                                    fill_color=cfg.WATER if kind == "melt" else cfg.GAS, fill_opacity=1)
                             for _ in range(n)])
        self.add(self.dots)
        self.clock = 0.0
        self.wall = DashedLine(UP * half, DOWN * half, color=cfg.GLASS, stroke_width=2.5, dash_length=0.1)
        self.wall.shift(LEFT * (half - 0.45 * size))
        if kind == "expand":
            self.add(self.wall)
        self.move_to(at)
        self.anchor = self.frame.get_center
        self.place_dots(0.0)
        self.add_updater(lambda m, dt: m.place_dots(dt))

    def place_dots(self, dt: float) -> None:
        if not getattr(self, "_live", True):
            return
        self.clock += dt
        inner = self.size / 2 - 0.16
        k = float(self.knob())
        if self.kind == "expand":
            right = -inner + (0.45 * self.size - 0.16 + (2 * inner - (0.45 * self.size - 0.16)) * k)
            self.sim.step(dt, [-inner, -inner, -1], [min(right, inner), inner, 1])
            pts = self.sim.pos
            self.wall.set_stroke(opacity=1 - k)
        elif self.kind == "warm":
            scale = 0.35 + 1.9 * k
            self.sim.step(dt, scale=scale)
            pts = self.sim.pos
            color = cfg.temp_color(230 + 150 * k)
            for d in self.dots:
                d.set_fill(color)
        else:
            self.sim.step(dt * 0.6)
            jig = 0.035 * np.sin(self.clock * np.array([9.0, 8.0]) + self.phase)
            solid = self.sites[:, :2] + jig
            liquid = self.sim.pos[:, :2] * [1.0, 0.45] + [0.0, -0.5 * inner]
            pts = solid + (liquid - solid) * k
        c = self.anchor()
        for d, p in zip(self.dots, pts):
            d.move_to(c + np.array([p[0], p[1], 0.0]))


# ----------------------------------------------------------------------------
# Scenes 08 / 09 / 11 — signed bars for entropy and Gibbs accounts
# ----------------------------------------------------------------------------


class SignedBar(VGroup):
    """A live bar from a baseline: up for positive ``value()``, down for negative.

    ``scale`` is screen units per unit of value; ``color`` may be a function of the value."""

    def __init__(self, value: Callable[[], float], scale: float, *, x: float, base: float, width: float = 1.0,
                 color: str | Callable[[float], str] = cfg.ENTROPY) -> None:
        super().__init__()
        self.value, self.scale_k, self.x, self.base, self.bar_w = value, scale, x, base, width
        self.color_fn = color if callable(color) else (lambda v, c=color: c)
        self.rect = Rectangle(width=width, height=0.01, stroke_width=2, fill_opacity=0.9)
        self.glow = Rectangle(width=width + 0.22, height=0.01, stroke_width=0, fill_opacity=0.16)
        self.add(self.glow, self.rect)
        self.refresh()
        self.add_updater(lambda m: m.refresh())

    def top(self) -> np.ndarray:
        v = float(self.value())
        return np.array([self.x, self.base + v * self.scale_k, 0.0])

    def refresh(self) -> None:
        v = float(self.value())
        h = max(abs(v) * self.scale_k, 0.01)
        y = self.base + np.sign(v) * h / 2 if v else self.base
        c = self.color_fn(v)
        for r in (self.rect, self.glow):
            r.stretch_to_fit_height(h)
            r.move_to([self.x, y, 0])
        self.rect.set_fill(c).set_stroke(mu.shade(c, 0.6))
        self.glow.set_fill(c)


def verdict_color(v: float) -> str:
    """A total entropy change: green if allowed (≥ 0), red if forbidden."""
    return cfg.RESULT if v >= -1e-12 else cfg.WARNING


# ----------------------------------------------------------------------------
# Scene 08 — water freezing (a box of molecules that locks into a lattice)
# ----------------------------------------------------------------------------


class FreezeBox(Stage):
    """Water molecules that settle into a lattice as ``self.frozen`` (0 … 1) rises."""

    def __init__(self, at=ORIGIN, size: float = 3.0, zoom: float = 1.0) -> None:
        super().__init__(at=at, yaw=-0.42, pitch=0.3, distance=24, zoom=zoom)
        rng = np.random.default_rng(cfg.SEED + 88)
        half = size / 2
        grid = np.meshgrid(np.linspace(-0.62, 0.62, 4), np.linspace(-0.62, 0.1, 3), np.linspace(-0.55, 0.55, 3))
        self.sites = np.column_stack([axis.ravel() for axis in grid]) * half
        self.n = len(self.sites)
        bound = np.full(3, half - 0.16)
        self.liquid = pm.GasSim(self.n, -bound, bound * [1, 0.35, 1], seed=cfg.SEED + 89, speed=0.9)
        self.phase = rng.uniform(0, TAU, self.sites.shape)
        self.order = rng.permutation(self.n)
        self.frozen = Knob(0.0)
        self.positions = self.liquid.pos.copy()
        floor = Face([[-half, -half, -half], [half, -half, -half], [half, -half, half], [-half, -half, half]],
                     cfg.ICE, opacity=0.11, edge_opacity=0)
        floor.bias = -100
        particles = Dots(lambda: self.positions, cfg.WATER, radius=0.11)
        particles.keep_in_frame = True
        self.add_body(floor, particles, *box_edges((half, half, half)))
        self.add_updater(lambda _, dt: self.step(dt), index=0)

    def step(self, dt: float) -> None:
        if not self._live:
            return
        t = self.clock + dt
        self.liquid.step(min(dt, 0.1))
        f = np.clip(self.frozen() * self.n - np.argsort(self.order), 0, 1)
        solid = self.sites + 0.03 * np.sin(t * np.array([8.1, 9.0, 7.3]) + self.phase)
        self.positions = self.liquid.pos + (solid - self.liquid.pos) * f[:, None]


# ----------------------------------------------------------------------------
# Scene 09 — two reservoirs joined by a bar
# ----------------------------------------------------------------------------


def reservoir_stage(at=ORIGIN, *, zoom: float = 1.0, yaw: float = 0.32, pitch: float = 0.3) -> tuple[Stage, SimpleNamespace]:
    """Hot (left) and cold (right) blocks; ``ns.flow`` (0 … 1) moves heat packets along the bar,
    ``ns.direction`` is +1 for hot → cold and −1 for the forbidden reverse."""
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=20)
    flow, direction, packets_on = Knob(0.0), Knob(1.0), Knob(0.0)
    hot = Block([-2.6, 0.0, 0.0], (2.0, 2.0, 2.0), cfg.temp_color(400, 200, 420), edge="#FFD3C4")
    cold = Block([2.6, 0.0, 0.0], (2.0, 2.0, 2.0), cfg.temp_color(300, 200, 420), edge="#E6F6FF")
    bar = Block([0.0, 0.0, 0.0], (3.2, 0.36, 0.36), cfg.STEEL, edge="#DDE7EE")
    packets = []
    for k in range(5):
        def where(k=k):
            s = (flow() * 2.2 + k / 5) % 1.0
            x = -1.6 + 3.2 * s if direction() > 0 else 1.6 - 3.2 * s
            return [x, 0.42 + 0.06 * np.sin(6 * s * np.pi), 0.0]

        ball = Ball(where, 0.17, cfg.HEAT)
        packets.append(ball)
    stage.add_body(hot, cold, bar, *packets)

    def gate(_m, dt):
        for ball in packets:
            ball.presence = packets_on()

    stage.add_updater(gate, index=0)
    return stage, SimpleNamespace(flow=flow, direction=direction, packets=packets, packets_on=packets_on, hot=hot,
                                  cold=cold, bar=bar)


# ----------------------------------------------------------------------------
# Scene 10 — a perfect crystal cooling toward absolute zero
# ----------------------------------------------------------------------------


def crystal_stage(at=ORIGIN, *, zoom: float = 1.0, yaw: float = 0.5, pitch: float = 0.35, n: int = 4,
                  spacing: float = 0.85) -> tuple[Stage, SimpleNamespace]:
    """An n³ lattice; ``ns.temp`` (kelvin) sets every atom's jiggle via ``pm.CRYSTAL.amplitude``."""
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=22)
    temp = Knob(pm.T_STD)
    rng = np.random.default_rng(cfg.SEED + 10)
    g = (np.arange(n) - (n - 1) / 2) * spacing
    sites = np.array([[x, y, z] for x in g for y in g for z in g])
    phase = rng.uniform(0, TAU, sites.shape)
    freq = rng.uniform(7.0, 11.0, sites.shape)

    def positions():
        a = pm.CRYSTAL.amplitude(temp())
        return sites + a * np.sin(stage.clock * freq + phase)

    atoms = LiveDots(positions, lambda: cfg.temp_color(80 + 0.9 * temp(), 60, 420), radius=0.2)
    atoms.keep_in_frame = True
    bonds = []
    for i, a in enumerate(sites):
        for j in range(i + 1, len(sites)):
            if abs(np.linalg.norm(sites[j] - a) - spacing) < 1e-6:
                bonds.append(Segment(a, sites[j], cfg.MUTED, 1.4, 0.28))
    stage.add_body(*bonds, atoms)
    return stage, SimpleNamespace(temp=temp, atoms=atoms, sites=sites, positions=positions)


class EntropyPlot(VGroup):
    """Water's absolute entropy S against T (0 … 420 K), drawn up to ``self.t``."""

    def __init__(self, at=ORIGIN, *, x_length: float = 7.4, y_length: float = 4.4) -> None:
        super().__init__()
        A = pm.ABSOLUTE
        self.model, self.t = A, Knob(0.0)
        top = A.entropy(A.t_end) * 1.08
        self.axes = plot_axes((0, A.t_end, 100), (0, top, 50), x_length=x_length, y_length=y_length, at=at,
                              x_label=r"T/\mathrm{K}", y_label="S", x_color=cfg.WHITE, y_color=cfg.ENTROPY,
                              x_ticks=(0, round(A.t_melt), round(A.t_boil)), tick_size=30)
        self.pts = A.staircase()
        self.screen = np.array([self.axes.c2p(t, s) for t, s in self.pts])
        self.line = VMobject(stroke_color=cfg.ENTROPY, stroke_width=6, fill_opacity=0)
        self.glow = VMobject(stroke_color=cfg.ENTROPY, stroke_width=18, stroke_opacity=0.16, fill_opacity=0)
        self.dot = glow_dot(self.screen[0], cfg.LILAC, 0.1)
        self.add(self.axes, self.glow, self.line, self.dot)
        self.refresh()
        self.add_updater(lambda m: m.refresh())

    def refresh(self) -> None:
        t = float(np.clip(self.t(), 0, self.model.t_end))
        k = int(np.searchsorted(self.pts[:, 0], t, side="right"))
        tip = self.axes.c2p(t, self.model.entropy(t) if k < len(self.pts) else self.pts[-1, 1])
        if k > 0 and k < len(self.pts) and self.pts[k - 1, 0] == t:
            tip = self.screen[k - 1]
        pts = np.vstack([self.screen[:max(k, 1)], tip])
        self.line.set_points_as_corners(pts)
        self.glow.set_points_as_corners(pts)
        self.dot.move_to(pts[-1])


# ----------------------------------------------------------------------------
# Scenes 12 / 13 — ΔG against temperature
# ----------------------------------------------------------------------------


class LinePlot(VGroup):
    """ΔG against T: axes with a zero line; ``line(f, color)`` draws a straight ΔG(T)."""

    def __init__(self, t_range, g_range, *, at=ORIGIN, x_length: float = 7.4, y_length: float = 4.6,
                 x_label: str = r"T", y_label: str = r"\Delta G", x_ticks=(), y_ticks=(), tick_size: int = 30) -> None:
        super().__init__()
        self.t_range, self.g_range = t_range, g_range
        self.axes = plot_axes((t_range[0], t_range[1], 10), (g_range[0], g_range[1], 100), x_length=x_length,
                              y_length=y_length, at=at, x_label=x_label, y_label=y_label, x_color=cfg.WHITE,
                              y_color=cfg.GIBBS, x_ticks=x_ticks, y_ticks=y_ticks, tick_size=tick_size)
        self.zero = DashedLine(self.axes.c2p(t_range[0], 0), self.axes.c2p(t_range[1], 0), color=cfg.WHITE,
                               stroke_width=2.5, stroke_opacity=0.7, dash_length=0.14)
        self.add(self.axes, self.zero)

    def line(self, f: Callable[[float], float], color: str = cfg.GIBBS, width: float = 6) -> VGroup:
        return curve_on(self.axes, f, self.t_range[0], self.t_range[1], color, width=width, samples=2)

    def band(self, below: bool, color: str, opacity: float = 0.1) -> Rectangle:
        """Shade the ΔG < 0 (below) or ΔG > 0 half of the plot."""
        a = self.axes.c2p(self.t_range[0], 0)
        b = self.axes.c2p(self.t_range[1], self.g_range[0] if below else self.g_range[1])
        return Rectangle(width=abs(b[0] - a[0]), height=abs(b[1] - a[1]), stroke_width=0, fill_color=color,
                         fill_opacity=opacity).move_to((a + b) / 2)


# ----------------------------------------------------------------------------
# Scene 14 — the Gibbs valley and a box of flipping molecules
# ----------------------------------------------------------------------------


class ValleyPlot(VGroup):
    """G of an A ⇌ B mixture against its make-up ξ (0 = all A, 1 = all B); ``self.xi`` places the ball.

    G is drawn relative to a floor just below the valley bottom (only differences in G matter), so the
    make-up axis sits underneath the curve."""

    def __init__(self, at=ORIGIN, *, x_length: float = 7.0, y_length: float = 4.4, model: pm.Equilibrium | None = None) -> None:
        super().__init__()
        Q = model or pm.EQUILIBRIUM
        self.model, self.xi = Q, Knob(0.0)
        lo = min(Q.g(x) for x in np.linspace(0.001, 0.999, 999)) / 1000
        self.lo, self.floor = lo, lo * 1.12
        top = -self.floor * 1.06
        self.axes = plot_axes((0, 1, 0.5), (0, top, 1), x_length=x_length, y_length=y_length, at=at,
                              x_label=r"\text{mixture}", y_label="G", x_color=cfg.WHITE, y_color=cfg.GIBBS)
        xs = np.concatenate([np.linspace(0.0, 0.02, 40), np.linspace(0.02, 0.98, 200), np.linspace(0.98, 1.0, 40)])
        self.curve = curve_on(self.axes, self.y, 0.0, 1.0, cfg.GIBBS, samples=2)
        pts = [self.point(x) for x in xs]
        self.curve.core.set_points_as_corners(pts)
        self.curve[0].set_points_as_corners(pts)
        names = VGroup(txt("all A", cfg.FONT["tiny"], cfg.MOL_A).next_to(self.axes.c2p(0, 0), DOWN, buff=0.2),
                       txt("all B", cfg.FONT["tiny"], cfg.MOL_B).next_to(self.axes.c2p(1, 0), DOWN, buff=0.2))
        self.names = names
        self.axes.labels[0].next_to(self.axes.c2p(0.5, 0), DOWN, buff=0.25)
        self.ball = bead(self.point(0.0), cfg.GOLD, 0.17, glow=1.0)
        self.add(self.axes, self.curve, names, self.ball)
        self.add_updater(lambda m: m.ball.move_to(m.point(m.xi()) + UP * 0.17))

    def y(self, xi: float) -> float:
        return self.model.g(xi) / 1000 - self.floor

    def point(self, xi: float) -> np.ndarray:
        return self.axes.c2p(xi, self.y(xi))

    def tangent(self, xi: float, half: float = 0.12, color: str = cfg.WHITE) -> Line:
        Q = self.model
        a, b = xi - half, xi + half
        ya = self.y(xi) + Q.slope(xi) / 1000 * (a - xi)
        yb = self.y(xi) + Q.slope(xi) / 1000 * (b - xi)
        return Line(self.axes.c2p(a, ya), self.axes.c2p(b, yb), stroke_color=color, stroke_width=5)


def flask_stage(at=ORIGIN, *, zoom: float = 1.0, yaw: float = 0.4, pitch: float = 0.3) -> tuple[Stage, SimpleNamespace]:
    """A box of ``pm.FLIPS.n`` molecules wandering; ``ns.time`` picks each one's state (A cyan, B coral)."""
    F = pm.FLIPS
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=20)
    time = Knob(0.0)
    half = (1.45, 1.2, 1.2)
    sim = pm.GasSim(F.n, -np.array(half) + 0.12, np.array(half) - 0.12, seed=cfg.SEED + 140, speed=0.9)

    def move(_m, dt):
        if stage._live:
            sim.step(min(dt, 0.1))

    a_dots = Dots(lambda: sim.pos[~F.at(time())], cfg.MOL_A, radius=0.13)
    b_dots = Dots(lambda: sim.pos[F.at(time())], cfg.MOL_B, radius=0.13)
    a_dots.keep_in_frame = b_dots.keep_in_frame = True
    stage.add_body(*box_edges(half), a_dots, b_dots)
    stage.add_updater(move, index=0)
    return stage, SimpleNamespace(time=time, sim=sim, a=a_dots, b=b_dots)


# ----------------------------------------------------------------------------
# Scene 15 — the diamond / graphite landscape
# ----------------------------------------------------------------------------


def landscape_stage(at=ORIGIN, *, zoom: float = 1.0, yaw: float = 0.25, pitch: float = 0.42) -> tuple[Stage, SimpleNamespace]:
    """A schematic energy landscape (``pm.LANDSCAPE``) with a ball jiggling in the high valley."""
    L = pm.LANDSCAPE
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=22)
    xs = np.linspace(-3.6, 3.8, 46)
    zs = np.linspace(-1.5, 1.5, 13)
    grid = L.grid(xs, zs)
    lo, hi = grid[..., 1].min(), grid[..., 1].max()
    heat = (grid[..., 1] - lo) / (hi - lo)
    mesh = Mesh(grid, cfg.TEAL, heat=heat, hot=cfg.WHITE, bins=5, width=2.0, opacity=0.85)
    jiggle, climb = Knob(1.0), Knob(0.0)
    x_left, _ = L.left

    def ball_x():
        x = x_left + 0.22 * jiggle() * np.sin(2.7 * stage.clock) * np.cos(0.9 * stage.clock)
        return x + (0.0 - x) * climb()

    ball = Ball(lambda: [ball_x(), L.height(ball_x()) + 0.24, 0.0], 0.24, cfg.DIAMOND)
    halo_ = Halo(ball, cfg.DIAMOND, reach=2.4)
    stage.add_body(mesh, halo_, ball)
    return stage, SimpleNamespace(mesh=mesh, ball=ball, jiggle=jiggle, climb=climb, model=L)


__all__ = [name for name in dir() if not name.startswith("_")] + ["_value", "_vec", "Body", "_ShardCache"]
