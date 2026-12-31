"""The lesson's recurring props, every one driven by ``utils.thermo_models``.

* ``Cylinder`` — the hero: a projected 3D glass cylinder with a steel piston,
  a live seeded gas (``GasCloud``) whose molecules are coloured by speed and
  temperature, and optional pump rod, load blocks, a heap of sand, an
  insulating jacket, a hot plate and the glowing system boundary. Its two
  knobs are the piston height (``volume`` in litres through ``height_of``)
  and the temperature.
* ``Thermometer`` — a 2D thermometer reading the same temperature knob.
* ``AccountTank`` — the energy account: a gold tank whose level is U.
* ``PVGraph`` — a pressure–volume graph (bar, litres) with isotherms,
  staircases of external pressure and the shaded work areas.
* ``vacuum_box`` — the rigid insulated box for free expansion, its partition
  lifting out and the gas spreading into the vacuum.
* ``mountain_stage`` — the hill with the two hikers' trails (scene 09).
* ``Dumbbells`` — tumbling, vibrating diatomic molecules (scene 04).
"""

from __future__ import annotations

from manim_scenes.common import *
from manim_scenes.stage3d import Body, _value, _vec

# ----------------------------------------------------------------------------
# Geometry of the hero cylinder (world units; y is up, z toward the viewer)
# ----------------------------------------------------------------------------

CYL_R = 1.25          # inner radius of the glass
FLOOR = -1.75         # world y of the cylinder floor
GLASS_TOP = 2.05      # world y of the glass rim
PISTON_T = 0.26       # piston thickness
LITRE = 1.1           # world height per litre of gas (so 1 L → 1.1, 3 L → 3.3)


def height_of(litres: float) -> float:
    """World y of the piston's underside for a gas volume in litres."""
    return FLOOR + LITRE * litres


def litres_at(height: float) -> float:
    return (height - FLOOR) / LITRE


def concentric(u: np.ndarray, w: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Shirley–Chiu map of the square [0, 1]² onto the unit disc (area-preserving, continuous)."""
    a, b = 2 * u - 1, 2 * w - 1
    r = np.where(np.abs(a) > np.abs(b), a, b)
    safe_a = np.where(np.abs(a) < 1e-12, 1e-12, a)
    safe_b = np.where(np.abs(b) < 1e-12, 1e-12, b)
    phi = np.where(np.abs(a) > np.abs(b), (np.pi / 4) * (b / safe_a), (np.pi / 2) - (np.pi / 4) * (a / safe_b))
    return r * np.cos(phi), r * np.sin(phi)


# ----------------------------------------------------------------------------
# The gas: speed-binned shaded dots whose colour follows the temperature
# ----------------------------------------------------------------------------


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


#: Colour factors of the slow, middle and fast thirds of the molecules.
BIN_TEMPS = (0.80, 1.0, 1.2)


class GasCloud:
    """A ``GasSim`` drawn on a stage: three speed bins, each a ``LiveDots`` body.

    ``mapper`` takes the simulation's (n, 3) positions to world points;
    ``bounds()`` returns the simulation box (lo, hi) for this frame;
    ``temperature()`` scales every speed by sqrt(T / T0) and sets the colours."""

    def __init__(self, stage: Stage, sim: pm.GasSim, temperature: Callable[[], float], *,
                 mapper: Callable[[np.ndarray], np.ndarray] | None = None,
                 bounds: Callable[[], tuple] | None = None, radius: float = 0.075, rate: float = 1.0) -> None:
        self.stage, self.sim, self.temperature = stage, sim, temperature
        self.mapper = mapper or (lambda p: p)
        self.bounds = bounds or (lambda: (sim.lo, sim.hi))
        self.rate = rate
        self.running = True
        self.world = self.mapper(sim.pos)
        self.bins = self._bins()
        self.bodies = []
        for k, factor in enumerate(BIN_TEMPS):
            dots = LiveDots(lambda k=k: self.world[self.bins == k],
                            lambda f=factor: cfg.temp_color(self.temperature() * f), radius=radius)
            self.bodies.append(dots)
        stage.add_body(*self.bodies)
        # Project the new gas positions in the same frame as the moving walls.
        stage.add_updater(lambda m, dt: self.step(dt), index=0)

    def _bins(self) -> np.ndarray:
        speeds = np.linalg.norm(self.sim.vel, axis=1) / self.sim.speed
        slow, fast = pm.SPEED_BINS
        return np.where(speeds < slow, 0, np.where(speeds < fast, 1, 2))

    def step(self, dt: float) -> None:
        if not self.running or not getattr(self.stage, "_live", True):
            return
        lo, hi = self.bounds()
        self.sim.step(dt * self.rate, lo, hi, pm.kinetic_scale(self.temperature()))
        self.world = self.mapper(self.sim.pos)

    def fade(self, value: float, **kwargs) -> list:
        return [self.stage.fade(b, value, **kwargs) for b in self.bodies]


# ----------------------------------------------------------------------------
# The hero cylinder
# ----------------------------------------------------------------------------


def _strip(r: float, a: float, b: float, y0, y1):
    return lambda: [[r * np.cos(a), _value(y0), r * np.sin(a)], [r * np.cos(b), _value(y0), r * np.sin(b)],
                    [r * np.cos(b), _value(y1), r * np.sin(b)], [r * np.cos(a), _value(y1), r * np.sin(a)]]


def _ring(r: float, y, samples: int = 64):
    a = np.linspace(0, 2 * np.pi, samples + 1)
    return lambda: np.column_stack([r * np.cos(a), np.full_like(a, float(_value(y))), r * np.sin(a)])


def silhouette(stage: Stage, side: int, r: float, y: float) -> np.ndarray:
    """World point on a vertical cylinder's outline, as the current camera sees it."""
    view = stage.rotation().T @ np.array([0.0, 0.0, 1.0])
    d = np.array([view[0], 0.0, view[2]])
    d = d / max(np.linalg.norm(d), 1e-9)
    radial = side * np.array([-d[2], 0.0, d[0]])
    return np.array([radial[0] * r, y, radial[2] * r])


class Cylinder:
    """The glass cylinder, its piston and its gas on ``stage`` (see the module docstring).

    Knobs: ``self.h`` (piston underside, world y) and ``self.temp`` (kelvin).
    Optional parts start hidden (presence 0) and are faded in by the scene:
    ``rod`` + ``handle`` (the pump), ``loads`` (blocks on the piston),
    ``sand`` (grains; ``self.grains`` knob = how many remain), ``jacket``
    (insulation), ``plate`` (hot reservoir), ``boundary`` (system outline)."""

    def __init__(self, stage: Stage, *, litres: float = 2.0, temperature: float = pm.START.t, n: int = 90,
                 seed: int = 1, piston: bool = True, loads: int = 0, sand: int = 0, pump: bool = False,
                 jacket: bool = False, plate: bool = False, boundary: bool = False, glass_top: float = GLASS_TOP,
                 rate: float = 0.55, radius: float = 0.085) -> None:
        self.stage = stage
        self.h = Knob(height_of(litres))
        self.temp = Knob(temperature)
        self.top = glass_top
        r = CYL_R
        angles = np.linspace(0, 2 * np.pi, 25)
        self.glass = [Face(_strip(r, a, b, FLOOR, glass_top), cfg.GLASS, opacity=0.075, edge_opacity=0.0)
                      for a, b in zip(angles[:-1], angles[1:])]
        self.edges = [Segment(lambda s=s: silhouette(stage, s, r, FLOOR), lambda s=s: silhouette(stage, s, r, glass_top),
                              cfg.GLASS, 3.0, 0.55) for s in (-1, 1)]
        self.rims = [Hoop([0, y, 0], r, mu.mix(cfg.GLASS, cfg.WHITE, 0.2), axis=(0, 1, 0), width=5, stripes=0)
                     for y in (FLOOR, glass_top)]
        self.base = Drum([0, FLOOR - 0.12, 0], r * 1.16, 0.12, "#3B5568", axis=(0, 1, 0), sectors=2,
                         stripe="#4E6B80")
        bodies: list = [*self.glass, *self.edges, self.base, *self.rims]
        self.piston = None
        if piston:
            self.piston = Drum(lambda: [0, self.h() + PISTON_T / 2, 0], r * 0.985, PISTON_T / 2, cfg.STEEL,
                               axis=(0, 1, 0), sectors=2, stripe="#B9CCDA")
            self.piston.bias = 0.4
            bodies.append(self.piston)
        # pump: a rod and a T handle
        self.rod = self.handle = None
        if pump:
            self.rod = Drum(lambda: [0, self.h() + PISTON_T + 0.9, 0], 0.09, 0.9, "#9DB2C2", axis=(0, 1, 0),
                            sectors=2)
            self.handle = Block(lambda: [0, self.h() + PISTON_T + 1.9, 0], (2.0, 0.24, 0.3), "#E3A15B")
            self.rod.bias = self.handle.bias = 0.5
            bodies += [self.rod, self.handle]
        # loads stacked on the piston
        self.loads = []
        for k in range(loads):
            block = Block(lambda k=k: [0, self.h() + PISTON_T + 0.22 + 0.46 * k, 0], (1.5 - 0.18 * k, 0.42, 1.05),
                          cfg.LOAD, edge=mu.mix(cfg.LOAD, cfg.WHITE, 0.3))
            block.bias = 0.6 + 0.01 * k
            self.loads.append(block)
        bodies += self.loads
        # sand: a seeded mound of grains on the piston
        self.grains = Knob(float(sand))
        self.sand = None
        if sand:
            rng = np.random.default_rng(cfg.SEED + 31)
            u = rng.uniform(0, 1, (sand, 2))
            dx, dz = concentric(u[:, 0], u[:, 1])
            rad = np.hypot(dx, dz)
            mound = np.column_stack([dx * r * 0.82, (1 - rad ** 1.6) * 0.62 * rng.uniform(0.15, 1.0, sand),
                                     dz * r * 0.82])
            # highest grains are removed first
            order = np.argsort(-mound[:, 1])
            mound = mound[order[::-1]]

            def grains():
                k = int(np.clip(round(self.grains()), 0, sand))
                return mound[:k] + np.array([0.0, self.h() + PISTON_T + 0.03, 0.0])

            self.sand = Dots(grains, cfg.SAND, radius=0.05)
            self.sand.bias = 0.55
            bodies.append(self.sand)
        # insulating jacket
        self.jacket = [Face(_strip(r + 0.16, a, b, FLOOR - 0.02, glass_top), cfg.INSULATION, opacity=0.34,
                            edge_opacity=0.0) for a, b in zip(angles[:-1], angles[1:])]
        self.jacket_rims = [Hoop([0, y, 0], r + 0.16, cfg.INSULATION, axis=(0, 1, 0), width=9, stripes=0)
                            for y in (FLOOR - 0.02, glass_top)]
        for part in (*self.jacket, *self.jacket_rims):
            part.presence = 1.0 if jacket else 0.0
        bodies += [*self.jacket, *self.jacket_rims]
        # hot plate: the thermal reservoir under the floor
        self.plate = Drum([0, FLOOR - 0.36, 0], r * 1.5, 0.12, cfg.HOT, axis=(0, 1, 0), sectors=2, stripe="#FF8A65")
        self.plate_glow = Disc([0, FLOOR - 0.22, 0], r * 1.9, cfg.HOT, opacity=0.35, soft=True)
        self.plate.presence = self.plate_glow.presence = 1.0 if plate else 0.0
        bodies += [self.plate_glow, self.plate]
        # the gas
        sim = pm.GasSim(n, [0, 0, 0], [1, 1, 1], seed=cfg.SEED + seed, speed=1.0)
        margin = 0.1

        def mapper(p: np.ndarray) -> np.ndarray:
            x, z = concentric(p[:, 0], p[:, 2])
            bottom, top = FLOOR + margin, self.h() - margin
            return np.column_stack([x * (r - margin * 1.6), bottom + p[:, 1] * (top - bottom), z * (r - margin * 1.6)])

        stage.add_body(*bodies)
        self.gas = GasCloud(stage, sim, self.temp, mapper=mapper, rate=rate, radius=radius)
        # the system boundary hugging the gas
        self.boundary = [Curve(_ring(r * 0.995, FLOOR + 0.01), cfg.BOUNDARY, width=4),
                         Curve(_ring(r * 0.995, lambda: self.h() - 0.01), cfg.BOUNDARY, width=4)]
        self.boundary += [Curve(lambda s=s: np.array([silhouette(stage, s, r * 0.995, FLOOR),
                                                      silhouette(stage, s, r * 0.995, self.h())]),
                                cfg.BOUNDARY, width=4) for s in (-1, 1)]
        for part in self.boundary:
            part.presence = 1.0 if boundary else 0.0
            part.bias = 0.45
        stage.add_body(*self.boundary)

    # ------------------------------------------------------------------------------------------------

    @property
    def litres(self) -> float:
        return litres_at(self.h())

    def to_litres(self, litres: float, **kwargs) -> Param:
        return self.h.to(self.stage, height_of(litres), **kwargs)

    def to_temp(self, kelvin: float, **kwargs) -> Param:
        return self.temp.to(self.stage, kelvin, **kwargs)

    def piston_top(self) -> np.ndarray:
        return np.array([0.0, self.h() + PISTON_T, 0.0])

    def fade(self, parts, value: float, **kwargs) -> list:
        return [self.stage.fade(p, value, **kwargs) for p in parts]

    def couple(self, kelvin_of_litres: Callable[[float], float]) -> Callable:
        """Let the model set the temperature from the volume every frame (e.g. the pump stroke)."""
        def follow(_m, dt):
            self.temp.value = float(kelvin_of_litres(self.litres))
        # Update temperature before the gas step and projection.
        self.stage.add_updater(follow, index=0)
        return follow

    def gas_centre(self) -> np.ndarray:
        return np.array([0.0, (FLOOR + self.h()) / 2, 0.0])


def cylinder_stage(at=ORIGIN, *, zoom: float = 1.0, yaw: float = 0.35, pitch: float = 0.32, distance: float = 16,
                   **kwargs) -> tuple[Stage, Cylinder]:
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=distance)
    return stage, Cylinder(stage, **kwargs)


def heat_vectors(cyl: Cylinder, count: int = 3, inward: bool = True) -> list[Vector]:
    """Orange arrows crossing the floor: heat from the plate into the gas (or out)."""
    out = []
    for k in range(count):
        x = (k - (count - 1) / 2) * 0.75
        a, b = np.array([x, FLOOR - 1.05, 0.25]), np.array([x, FLOOR + 0.45, 0.25])
        out.append(Vector(a, b, cfg.HEAT, width=0.1, tip=0.3) if inward else Vector(b, a, cfg.HEAT, width=0.1, tip=0.3))
    return out


def work_vector(cyl: Cylinder, down: bool = True, length: float = 1.2) -> Vector:
    """A blue arrow on the piston: pushed in (down) or pushing out (up)."""
    if down:
        return Vector(lambda: cyl.piston_top() + np.array([0.0, length + 0.15, 0.0]),
                      lambda: cyl.piston_top() + np.array([0.0, 0.12, 0.0]), cfg.WORK, width=0.12, tip=0.34)
    return Vector(lambda: cyl.piston_top() + np.array([0.0, 0.12, 0.0]),
                  lambda: cyl.piston_top() + np.array([0.0, length + 0.12, 0.0]), cfg.WORK, width=0.12, tip=0.34)


# ----------------------------------------------------------------------------
# A thermometer that reads a knob
# ----------------------------------------------------------------------------


class Thermometer(VGroup):
    """A 2D thermometer. Its column height and colour follow ``reading()`` (kelvin).

    ``kelvin=True`` adds a live readout such as '300 K' beneath (three digits
    throughout, so the readout never changes length)."""

    LOW, HIGH = 150.0, 400.0

    def __init__(self, reading: Callable[[], float], at=ORIGIN, height: float = 3.0, kelvin: bool = False,
                 label: str = "T") -> None:
        super().__init__()
        self.reading = reading
        tube = RoundedRectangle(width=0.42, height=height, corner_radius=0.21, stroke_color=cfg.WHITE,
                                stroke_width=3, stroke_opacity=0.85, fill_color=cfg.PANEL, fill_opacity=0.9)
        bulb = Circle(radius=0.36, stroke_color=cfg.WHITE, stroke_width=3, fill_color=cfg.temp_color(reading()),
                      fill_opacity=1).move_to(tube.get_bottom() + DOWN * 0.18)
        column = Rectangle(width=0.2, height=0.1, stroke_width=0, fill_color=cfg.temp_color(reading()), fill_opacity=1)
        glow = Rectangle(width=0.36, height=0.1, stroke_width=0, fill_color=cfg.temp_color(reading()), fill_opacity=0.2)
        ticks = VGroup(*[Line(LEFT * 0.12, RIGHT * 0.12, stroke_color=cfg.MUTED, stroke_width=2).move_to(
            tube.get_center() + RIGHT * 0.33 + UP * (height * (f - 0.5) * 0.85)) for f in np.linspace(0.1, 0.9, 5)])
        name = eq(label, cfg.FONT["label"], cfg.WHITE).next_to(tube, UP, buff=0.18)
        self.add(glow, tube, column, bulb, ticks, name)
        self.tube, self.column, self.bulb, self.glow_rect, self.name = tube, column, bulb, glow, name
        self.base_y = tube.get_bottom()[1] + 0.06
        self.span = height - 0.3
        self.readout = None
        if kelvin:
            number = Integer(int(round(reading())), font_size=cfg.FONT["label"] * 1.08, color=cfg.WHITE)
            number.set_stroke(cfg.BG, width=0.6, opacity=0.85, background=True)
            unit = txt("K", cfg.FONT["small"], cfg.MUTED)
            self.readout = VGroup(number, unit).arrange(RIGHT, buff=0.22, aligned_edge=DOWN)
            self.readout.next_to(bulb, DOWN, buff=0.22)
            self.add(self.readout)
        self.move_to(at)
        self.refresh()
        self.add_updater(lambda m: m.refresh())

    def refresh(self) -> None:
        t = float(self.reading())
        f = float(np.clip((t - self.LOW) / (self.HIGH - self.LOW), 0.02, 1.0))
        h = self.span * f
        base = self.tube.get_bottom()[1] + 0.06
        x = self.tube.get_center()[0]
        color = cfg.temp_color(t)
        for rect in (self.column, self.glow_rect):
            rect.stretch_to_fit_height(h)
            rect.move_to([x, base + h / 2, 0])
            rect.set_fill(color)
        self.bulb.set_fill(color)
        if self.readout is not None:
            self.readout[0].set_value(int(round(t)))


# ----------------------------------------------------------------------------
# The energy account
# ----------------------------------------------------------------------------


class AccountTank(VGroup):
    """A gold glass tank: the energy account. ``self.level`` (0..1) is the balance U.

    ``mark()`` leaves a dashed line at the current level, so a later change
    shows as the gap ΔU between the line and the new level."""

    def __init__(self, at=ORIGIN, width: float = 1.9, height: float = 3.2, level: float = 0.4) -> None:
        super().__init__()
        self.level = Knob(level)
        frame = RoundedRectangle(width=width, height=height, corner_radius=0.2, stroke_color=cfg.U_COLOR,
                                 stroke_width=4, fill_color=cfg.PANEL, fill_opacity=0.9)
        liquid = Rectangle(width=width - 0.2, height=0.1, stroke_width=0, fill_color=cfg.U_COLOR, fill_opacity=0.82)
        shine = Rectangle(width=0.14, height=0.1, stroke_width=0, fill_color=cfg.WHITE, fill_opacity=0.25)
        name = eq("U", cfg.FONT["section"], cfg.U_COLOR).next_to(frame, UP, buff=0.2)
        self.add(frame, liquid, shine, name)
        self.frame, self.liquid, self.shine, self.name = frame, liquid, shine, name
        self.inner = height - 0.2
        self.move_to(at)
        self.refresh()
        self.add_updater(lambda m: m.refresh())

    def level_y(self, level: float | None = None) -> float:
        v = self.level() if level is None else level
        return self.frame.get_bottom()[1] + 0.1 + self.inner * float(np.clip(v, 0.0, 1.0))

    def refresh(self) -> None:
        bottom = self.frame.get_bottom()[1] + 0.1
        h = max(self.level_y() - bottom, 0.02)
        cx = self.frame.get_center()[0]
        self.liquid.stretch_to_fit_height(h).move_to([cx, bottom + h / 2, 0])
        self.shine.stretch_to_fit_height(max(h - 0.2, 0.02)).move_to([cx - self.frame.width / 2 + 0.3, bottom + h / 2, 0])

    def mark(self, color: str = cfg.WHITE) -> VMobject:
        y = self.level_y()
        x0, x1 = self.frame.get_left()[0] - 0.15, self.frame.get_right()[0] + 0.15
        return dashed_path([x0, y, 0], [x1, y, 0], color, 3, 0.85, 0.09)

    def to(self, level: float, **kwargs) -> Param:
        return self.level.to(self, level, **kwargs)


def flow_arrow(start, end, color: str, label: str | None = None, side=UP) -> VGroup:
    """A static glowing arrow with an optional TeX label beside its middle."""
    arrow = VecArrow(np.asarray(start, dtype=float), np.asarray(end, dtype=float), color, width=0.14, tip_len=0.38,
                     live=False)
    group = VGroup(arrow)
    if label:
        tag = eq(label, cfg.FONT["body"], color)
        mid = (np.asarray(start) + np.asarray(end)) / 2
        tag.next_to(mid, side, buff=0.25)
        group.add(tag)
        group.tag = tag
    group.arrow = arrow
    return group


# ----------------------------------------------------------------------------
# Pressure–volume graph (bar, litres)
# ----------------------------------------------------------------------------


class PVGraph:
    """Axes for p (bar) against V (litres), with the lesson's work areas."""

    def __init__(self, at=ORIGIN, *, v_max: float = 3.6, p_max: float = 3.6, x_length: float = 6.4,
                 y_length: float = 5.0, v_ticks=(1, 2, 3), p_ticks=(1, 2, 3)) -> None:
        self.axes = plot_axes((0, v_max, 1), (0, p_max, 1), x_length=x_length, y_length=y_length, at=at,
                              x_label=r"V/\mathrm{L}", y_label=r"p/\mathrm{bar}", x_color=cfg.VOLUME,
                              y_color=cfg.PEXT, x_ticks=v_ticks, y_ticks=p_ticks, tick_size=30)

    def c2p(self, v: float, p: float) -> np.ndarray:
        return self.axes.c2p(v, p)

    def isotherm(self, iso: pm.IsothermalExpansion, color: str = cfg.WHITE, v_from: float | None = None,
                 v_to: float | None = None, width: float = 5) -> VGroup:
        a = iso.start.v * 0.9 if v_from is None else v_from
        b = iso.v2 * 1.1 if v_to is None else v_to
        return curve_on(self.axes, iso.pressure, a, b, color, width=width, samples=120)

    def staircase(self, iso: pm.IsothermalExpansion, n: int) -> list[np.ndarray]:
        """External-pressure path: drop to p_k at V_{k-1}, then expand at p_k to V_k."""
        pts = [self.c2p(iso.start.v, iso.start.p)]
        v_prev = iso.start.v
        for p, v in iso.steps(n):
            pts += [self.c2p(v_prev, p), self.c2p(v, p)]
            v_prev = v
        return pts

    def stair_area(self, iso: pm.IsothermalExpansion, n: int, color: str = cfg.WORK, opacity: float = 0.42) -> VMobject:
        pts = self.staircase(iso, n)[1:]
        poly = [*pts, self.c2p(iso.v2, 0), self.c2p(iso.start.v, 0)]
        return Polygon(*poly, stroke_width=0, fill_color=color, fill_opacity=opacity)

    def stair_line(self, iso: pm.IsothermalExpansion, n: int, color: str = cfg.PEXT, width: float = 5) -> VMobject:
        return polyline(self.staircase(iso, n), color, width)

    def curve_area(self, iso: pm.IsothermalExpansion, color: str = cfg.WORK, opacity: float = 0.3) -> VMobject:
        vs = np.linspace(iso.start.v, iso.v2, 80)
        pts = [self.c2p(v, iso.pressure(v)) for v in vs] + [self.c2p(iso.v2, 0), self.c2p(iso.start.v, 0)]
        return Polygon(*pts, stroke_width=0, fill_color=color, fill_opacity=opacity)

    def rect_area(self, p: float, v1: float, v2: float, color: str = cfg.WORK, opacity: float = 0.42) -> VMobject:
        return Polygon(self.c2p(v1, 0), self.c2p(v2, 0), self.c2p(v2, p), self.c2p(v1, p), stroke_width=0,
                       fill_color=color, fill_opacity=opacity)

    def dot(self, v: float, p: float, color: str = cfg.GOLD) -> VGroup:
        return glow_dot(self.c2p(v, p), color, radius=0.1)


# ----------------------------------------------------------------------------
# The vacuum box (free expansion)
# ----------------------------------------------------------------------------

BOX_HALF = np.array([3.0, 1.15, 1.15])


def _box_faces(half: np.ndarray, color: str, opacity: float, edge: float) -> list[Face]:
    hx, hy, hz = half
    c = [[sx * hx, sy * hy, sz * hz] for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
    idx = ((0, 1, 3, 2), (4, 5, 7, 6), (0, 1, 5, 4), (2, 3, 7, 6), (0, 2, 6, 4), (1, 3, 7, 5))
    return [Face([c[i] for i in face], color, opacity=opacity, edge_opacity=edge) for face in idx]


class VacuumBox:
    """Rigid insulated box, gas in the left part (``pm.FREE.gas_fraction``), vacuum beyond.

    ``self.lift`` (0..1) raises the partition out through the lid; once it has
    cleared the gas (``lift`` > 0.5) the molecules may cross."""

    def __init__(self, stage: Stage, *, n: int = 90, seed: int = 5, rate: float = 1.0) -> None:
        self.stage = stage
        half = BOX_HALF
        self.split = -half[0] + 2 * half[0] * pm.FREE.gas_fraction
        self.lift = Knob(0.0)
        self.temp = Knob(pm.START.t)
        self.walls = _box_faces(half, cfg.GLASS, 0.06, 0.55)
        self.jacket = _box_faces(half * np.array([1.0, 1.0, 1.0]) + 0.12, cfg.INSULATION, 0.12, 0.8)
        hx, hy, hz = half
        self.vacuum = Face([[self.split, -hy, -hz], [hx, -hy, -hz], [hx, hy, -hz], [self.split, hy, -hz]],
                           cfg.VACUUM, opacity=0.65, edge_opacity=0.0)
        self.vacuum.bias = -2.0

        def partition():
            dy = 2 * hy * 1.05 * float(np.clip(self.lift(), 0, 1))
            return [[self.split, -hy + dy, -hz], [self.split, hy + dy, -hz], [self.split, hy + dy, hz],
                    [self.split, -hy + dy, hz]]

        self.partition = Face(partition, cfg.STEEL, opacity=0.55, edge_opacity=0.9)
        self.partition.bias = 0.3
        stage.add_body(self.vacuum, *self.jacket, *self.walls, self.partition)
        r = 0.08
        lo = np.array([-hx + r, -hy + r, -hz + r])

        def bounds():
            x_hi = (self.split - r) if self.lift() < 0.5 else (hx - r)
            return lo, np.array([x_hi, hy - r, hz - r])

        sim = pm.GasSim(n, lo, np.array([self.split - r, hy - r, hz - r]), seed=cfg.SEED + seed, speed=1.3)
        self.gas = GasCloud(stage, sim, self.temp, bounds=bounds, rate=rate, radius=0.08)

    def right_fraction(self) -> float:
        return float((self.gas.sim.pos[:, 0] > self.split).mean())


# ----------------------------------------------------------------------------
# The hill and its two trails (scene 09)
# ----------------------------------------------------------------------------


def mountain_stage(at=ORIGIN, *, zoom: float = 0.9, yaw: float = 0.5, pitch: float = 0.5, distance: float = 22):
    """The hill as a glowing wireframe with the steep (coral) and winding (cyan) trails."""
    m = pm.MOUNTAIN
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=distance)
    xs = np.linspace(-4.8, 4.8, 29)
    X, Z = np.meshgrid(xs, xs)
    Y = m.height(X, Z)
    grid = np.stack([X, Y, Z], axis=-1)
    hill = Mesh(grid, cfg.MOUNTAIN, heat=Y / m.peak, hot=cfg.WHITE, bins=5, width=1.8, opacity=0.75)
    hill.bias = -5.0
    lift = np.array([0.0, 0.05, 0.0])
    steep, wind = m.steep() + lift, m.winding() + lift
    progress = SimpleNamespace(steep=Knob(0.0), wind=Knob(0.0))

    def upto(path, knob):
        def pts():
            k = max(int(round(float(np.clip(knob(), 0, 1)) * (len(path) - 1))), 1)
            return path[:k + 1]
        return pts

    trail_steep = Curve(upto(steep, progress.steep), cfg.CORAL, width=5)
    trail_wind = Curve(upto(wind, progress.wind), cfg.CYAN, width=5)
    guide_steep = Curve(steep, cfg.CORAL, width=2.5, glow=False, opacity=0.35, dashed=True)
    guide_wind = Curve(wind, cfg.CYAN, width=2.5, glow=False, opacity=0.35, dashed=True)

    def walker(path, knob):
        return lambda: path[int(round(float(np.clip(knob(), 0, 1)) * (len(path) - 1)))] + np.array([0, 0.14, 0])

    hiker_steep = Ball(walker(steep, progress.steep), 0.16, cfg.CORAL)
    hiker_wind = Ball(walker(wind, progress.wind), 0.16, cfg.CYAN)
    for b in (trail_steep, trail_wind, hiker_steep, hiker_wind):
        b.bias = 2.0
    stage.add_body(hill, guide_steep, guide_wind, trail_steep, trail_wind, hiker_steep, hiker_wind)
    parts = SimpleNamespace(hill=hill, trail_steep=trail_steep, trail_wind=trail_wind, guide_steep=guide_steep,
                            guide_wind=guide_wind, hiker_steep=hiker_steep, hiker_wind=hiker_wind,
                            progress=progress, summit=np.array([0.0, m.peak, 0.0]), valley=steep[0].copy())
    return stage, parts


# ----------------------------------------------------------------------------
# Tumbling, vibrating molecules (scene 04)
# ----------------------------------------------------------------------------


class Dumbbells:
    """Diatomic molecules on a stage: centres fly (a ``GasSim``), axes tumble, bonds vibrate.

    ``self.spin`` and ``self.vibe`` (0..1 knobs) switch the rotation and the
    vibration on, so each kind of motion can be shown on its own."""

    def __init__(self, stage: Stage, n: int = 7, half=(3.2, 1.5, 1.2), seed: int = 9) -> None:
        rng = np.random.default_rng(cfg.SEED + seed)
        half = np.asarray(half, dtype=float)
        self.sim = pm.GasSim(n, -half + 0.4, half - 0.4, seed=cfg.SEED + seed, speed=1.0)
        self.axes0 = np.array([mu.unit(v) for v in rng.normal(size=(n, 3))])
        self.turn_axes = np.array([mu.unit(v) for v in rng.normal(size=(n, 3))])
        self.turn_rate = rng.uniform(1.4, 2.4, n)
        self.phase = rng.uniform(0, 2 * np.pi, n)
        self.spin, self.vibe, self.move = Knob(0.0), Knob(0.0), Knob(1.0)
        self.clock = 0.0
        self.angle = np.zeros(n)
        self.stage = stage
        self.balls, self.bonds = [], []
        for i in range(n):
            a = Ball(lambda i=i: self.atom(i, +1), 0.3, cfg.CYAN)
            b = Ball(lambda i=i: self.atom(i, -1), 0.3, cfg.ROSE)
            rod = Rod(a, b, width=16)
            self.balls += [a, b]
            self.bonds.append(rod)
            stage.add_body(rod, a, b)
        # Project the new gas positions in the same frame as the moving walls.
        stage.add_updater(lambda m, dt: self.step(dt), index=0)

    def step(self, dt: float) -> None:
        if not getattr(self.stage, "_live", True):
            return
        self.clock += dt
        self.angle += self.turn_rate * self.spin() * dt
        self.sim.step(dt * self.move(), self.sim.lo, self.sim.hi)

    def atom(self, i: int, side: int) -> np.ndarray:
        axis = mu.rotation_about(self.turn_axes[i], self.angle[i]) @ self.axes0[i]
        bond = 0.42 * (1.0 + 0.28 * self.vibe() * np.sin(9.0 * self.clock + self.phase[i]))
        return self.sim.pos[i] + side * axis * bond


# ----------------------------------------------------------------------------
# Small 2D props
# ----------------------------------------------------------------------------


def note(text: str, color: str = cfg.MUTED, size: int | None = None) -> Text:
    """A muted honesty label: 'illustrative', 'schematic', 'slowed down'."""
    return txt(text, size or cfg.FONT["tiny"], color)


def sign_chip(text: str, color: str) -> VGroup:
    return chip(text, color, cfg.FONT["small"])


def value_tag(latex: str, color: str, size: int | None = None) -> MathTex:
    return eq(latex, size or cfg.FONT["body"], color)


def energy_tex(value: float, name: str, step: int = 1) -> str:
    """'q = +100\\,J' with the model's value and the lesson's rounding."""
    return rf"{name}={rd.joules_tex(value, True, step)}"




# ----------------------------------------------------------------------------
# Scene 03 props: an open pot and a vacuum flask
# ----------------------------------------------------------------------------


def pot_bodies(stage: Stage, at=(0.0, 0.0, 0.0), radius: float = 1.35, half: float = 0.62, n_steam: int = 46,
               seed: int = 13) -> SimpleNamespace:
    """A steel pot of boiling water with no lid: a flame glow below, steam rising out of the top."""
    at = np.asarray(at, dtype=float)
    rng = np.random.default_rng(cfg.SEED + seed)
    pot = Drum(at, radius, half, cfg.STEEL, axis=(0, 1, 0), sectors=2, stripe="#7F95A6")
    water = Disc(at + [0, half + 0.01, 0], radius * 0.93, cfg.WATER, opacity=0.95, stroke=mu.mix(cfg.WATER, cfg.WHITE, 0.4))
    water.bias = 0.2
    rim = Hoop(at + [0, half + 0.02, 0], radius * 0.99, "#C9D6DF", axis=(0, 1, 0), width=8, stripes=0)
    rim.bias = 0.25
    flame = Disc(at + [0, -half - 0.25, 0], radius * 1.25, cfg.HOT, opacity=0.5, soft=True)
    phase = rng.uniform(0, 1, n_steam)
    ang = rng.uniform(0, 2 * np.pi, n_steam)
    rad = np.sqrt(rng.uniform(0, 1, n_steam)) * radius * 0.8

    def steam():
        s = (phase + 0.22 * stage.clock) % 1.0
        r = rad * (1 + 0.6 * s)
        a = ang + 1.3 * s
        return np.column_stack([at[0] + r * np.cos(a), at[1] + half + 0.1 + 2.6 * s, at[2] + r * np.sin(a)])

    vapour = Dots(steam, mu.mix(cfg.MATTER, cfg.WHITE, 0.35), radius=0.07, alpha=0.85)
    vapour.bias = 0.3
    bodies = [flame, pot, water, rim, vapour]
    stage.add_body(*bodies)
    return SimpleNamespace(bodies=bodies, pot=pot, water=water, steam=vapour, flame=flame,
                           top=at + [0, half, 0], bottom=at - [0, half, 0])


def flask_bodies(stage: Stage, at=(0.0, 0.0, 0.0), radius: float = 0.78, half: float = 1.55) -> SimpleNamespace:
    """A vacuum flask: a tall silver body, a dark band and a screw cap."""
    at = np.asarray(at, dtype=float)
    body = Drum(at, radius, half, "#C9D6DF", axis=(0, 1, 0), sectors=2, stripe="#E6EEF4")
    band = Drum(at + [0, -half * 0.55, 0], radius * 1.01, 0.16, "#3B5568", axis=(0, 1, 0), sectors=2)
    cap = Drum(at + [0, half + 0.28, 0], radius * 0.82, 0.28, "#2E4152", axis=(0, 1, 0), sectors=2, stripe="#4E6B80")
    band.bias, cap.bias = 0.05, 0.1
    bodies = [body, band, cap]
    stage.add_body(*bodies)
    return SimpleNamespace(bodies=bodies, top=at + [0, half + 0.56, 0], centre=at)


def table_top(width: float = 9.0, at=(0.0, -2.5, 0.0), color: str = "#3A2A1E") -> VGroup:
    """A flat 2D table edge with a soft highlight (the cylinder rests on it)."""
    top = RoundedRectangle(width=width, height=0.32, corner_radius=0.08, stroke_color=mu.mix(color, cfg.WHITE, 0.35),
                           stroke_width=2, fill_color=color, fill_opacity=1)
    shine = Line(LEFT * (width / 2 - 0.2), RIGHT * (width / 2 - 0.2), stroke_color=cfg.WHITE, stroke_width=2,
                 stroke_opacity=0.25).move_to(top.get_top() + DOWN * 0.05)
    return VGroup(top, shine).move_to(at)


__all__ = [name for name in dir() if not name.startswith("_")] + ["_value", "_vec", "Body"]
