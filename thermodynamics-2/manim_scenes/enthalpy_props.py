"""The lesson's recurring props, every one driven by ``utils.enthalpy_models``.

* ``Cylinder`` — Part 1's hero: a projected 3D glass cylinder with a steel
  piston and a live seeded gas (``GasCloud``) coloured by temperature. New
  here: ``gas.count`` (how many molecules are drawn) and ``follow_count``,
  so a reaction that makes more gas lifts the piston (V ∝ n at constant p, T).
* ``EnergyMap`` — the energy building: enthalpy floors as glowing slabs on a
  stage, with ``Route``s (a drawn path and a travelling ball) and ΔH arrows.
* ``flame_stage`` — graphite burning in a little oxygen: CO and CO₂ rise out.
* ``Calorimeter`` — a coffee-cup or bomb calorimeter whose water warms.
* ``Thermometer`` — a 2D thermometer reading a knob (K or °C, decimals).
* ``HeatingPlot`` + ``PhaseBox`` — the computed heating curve of water and a
  box of molecules that melts and boils with it.
* ``MorsePlot`` — a bond's energy valley with the two atoms above it.
* ``Levels`` — 2D enthalpy ladders (water states, formation, Born–Haber).
* ``SaltCrystal`` — the NaCl lattice assembling from gaseous ions.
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
                 bounds: Callable[[], tuple] | None = None, radius: float = 0.075, rate: float = 1.0,
                 count: float | None = None) -> None:
        self.stage, self.sim, self.temperature = stage, sim, temperature
        # How many of the molecules are drawn (a reaction that makes more gas raises it).
        self.count = Knob(float(sim.n if count is None else count))
        self.mapper = mapper or (lambda p: p)
        self.bounds = bounds or (lambda: (sim.lo, sim.hi))
        self.rate = rate
        self.running = True
        self.world = self.mapper(sim.pos)
        self.bins = self._bins()
        self.bodies = []
        for k, factor in enumerate(BIN_TEMPS):
            dots = LiveDots(lambda k=k: self.shown()[self.bins[:self.n_shown()] == k],
                            lambda f=factor: cfg.temp_color(self.temperature() * f), radius=radius)
            self.bodies.append(dots)
        stage.add_body(*self.bodies)
        # Project the new gas positions in the same frame as the moving walls.
        stage.add_updater(lambda m, dt: self.step(dt), index=0)

    def n_shown(self) -> int:
        return int(np.clip(round(self.count()), 0, self.sim.n))

    def shown(self) -> np.ndarray:
        return self.world[:self.n_shown()]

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
                 rate: float = 0.55, radius: float = 0.085, count: float | None = None) -> None:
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
        self.gas = GasCloud(stage, sim, self.temp, mapper=mapper, rate=rate, radius=radius, count=count)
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

    def follow_count(self, litres_of_count: Callable[[float], float]) -> Callable:
        """Let the number of gas molecules set the piston height every frame (V ∝ n at constant p, T)."""
        def follow(_m, dt):
            self.h.value = height_of(float(litres_of_count(self.gas.count())))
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
# A thermometer that reads a knob (kelvin or °C, whole numbers or decimals)
# ----------------------------------------------------------------------------


class Thermometer(VGroup):
    """A 2D thermometer. Its column height and colour follow ``reading()``.

    ``low``/``high`` set the scale; ``unit`` and ``decimals`` the live readout
    under the bulb (``show=False`` hides it). ``tint`` maps a reading to the
    temperature colour scale (kelvin)."""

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


def celsius_tint(span: tuple[float, float], kelvin: tuple[float, float] = (250.0, 380.0)) -> Callable[[float], float]:
    """Map a small °C range onto the kelvin colour scale, so a 1.5 K rise visibly warms."""
    (a, b), (ka, kb) = span, kelvin
    return lambda c: ka + (kb - ka) * float(np.clip((c - a) / (b - a), 0, 1))


# ----------------------------------------------------------------------------
# Small 2D props
# ----------------------------------------------------------------------------


def note(text: str, color: str = cfg.MUTED, size: int | None = None) -> Text:
    """A muted honesty label: 'illustrative', 'schematic', 'slowed down'."""
    return txt(text, size or cfg.FONT["tiny"], color)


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


def chem(formula: str, size: int | None = None, color: str = cfg.WHITE) -> MathTex:
    """Upright chemistry: chem('CO_2 + 2H_2O(l)'); '->' becomes a long arrow."""
    body = formula.replace("->", r"\;\longrightarrow\;").replace("+", r"\,+\,")
    return eq(rf"\mathrm{{{body}}}", size or cfg.FONT["body"], color)


def dh_tex(value: float, decimals: int = 1, sub: str = "") -> str:
    """'\\Delta H = -110.5\\,kJ' from the model (``sub``: an optional subscript such as 'f')."""
    name = rf"\Delta_{{\mathrm{{{sub}}}}} H" if sub else r"\Delta H"
    return rf"{name}={rd.kj_tex(value, decimals)}"


# ----------------------------------------------------------------------------
# Molecules on a stage (scene 01: a carbon flame)
# ----------------------------------------------------------------------------

#: Atom drawing radii (world units) and colours.
ATOM = {"C": (0.2, cfg.ATOM_C), "O": (0.18, cfg.ATOM_O), "H": (0.12, cfg.ATOM_H), "Cl": (0.24, cfg.ATOM_CL)}
#: Linear layouts along the molecule's own axis.
SHAPES = {"CO": (("C", -0.17), ("O", 0.17)), "O₂": (("O", -0.16), ("O", 0.16)),
          "CO₂": (("O", -0.34), ("C", 0.0), ("O", 0.34))}


class Molecule:
    """A small linear molecule whose centre is a function of the stage clock; it tumbles as it moves.

    ``alpha`` (a Knob, 0..1) fades every atom; ``fade_of`` (height → 0..1) lets
    molecules appear above the flame and vanish near the top of their climb."""

    def __init__(self, stage: Stage, kind: str, centre: Callable[[float], np.ndarray], *, seed: int = 0,
                 alpha: "Knob" | None = None, fade_of: Callable[[np.ndarray], float] | None = None,
                 scale: float = 1.0) -> None:
        rng = np.random.default_rng(cfg.SEED + 400 + seed)
        self.kind, self.stage, self.centre = kind, stage, centre
        self.axis0 = mu.unit(rng.normal(size=3))
        self.turn_axis = mu.unit(rng.normal(size=3))
        self.rate = rng.uniform(0.6, 1.4)
        self.alpha = alpha or Knob(1.0)
        self.fade_of = fade_of or (lambda p: 1.0)
        self.balls, self.rods = [], []
        for element, along in SHAPES[kind]:
            radius, color = ATOM[element]
            ball = Ball(lambda along=along: self.atom(along * scale), radius * scale, color)
            self.balls.append(ball)
        for a, b in zip(self.balls, self.balls[1:]):
            rod = Rod(a, b, width=10)
            self.rods.append(rod)
        stage.add_body(*self.rods, *self.balls)
        stage.add_updater(lambda m, dt: self.refresh_alpha(), index=0)

    def now(self) -> np.ndarray:
        return np.asarray(self.centre(self.stage.clock), dtype=float)

    def atom(self, along: float) -> np.ndarray:
        axis = mu.rotation_about(self.turn_axis, self.rate * self.stage.clock) @ self.axis0
        return self.now() + axis * along

    def refresh_alpha(self) -> None:
        a = float(np.clip(self.alpha() * self.fade_of(self.now()), 0.0, 1.0))
        for part in (*self.balls, *self.rods):
            part.presence = a


def flame_stage(at=ORIGIN, *, zoom: float = 1.0, yaw: float = 0.35, pitch: float = 0.3) -> tuple[Stage, SimpleNamespace]:
    """A block of graphite with a flickering flame; oxygen drifts in, CO and CO₂ rise out (illustrative mix)."""
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=18)
    block = Block([0.0, -1.35, 0.0], (2.6, 0.7, 1.6), "#3D4650", edge="#6E7C88")
    glow = Disc(lambda: [0.0, -0.95, 0.0], lambda: 1.45 + 0.07 * np.sin(7.1 * stage.clock), cfg.FLAME, opacity=0.45,
                soft=True)
    core = Disc(lambda: [0.0, -0.78 + 0.03 * np.sin(5.3 * stage.clock), 0.0], lambda: 0.75 + 0.05 * np.sin(9.0 * stage.clock),
                cfg.HOT, opacity=0.55, soft=True, normal=(0.0, 0.0, 1.0))
    glow.bias = core.bias = 0.5
    stage.add_body(block, glow, core)
    top = 2.6
    fade = lambda p: float(np.clip((p[1] + 0.6) / 0.5, 0, 1) * np.clip((top - p[1]) / 0.7, 0, 1))  # noqa: E731
    rising, wanted, alpha = [], [], Knob(1.0)
    kinds = [kind for kind, count in pm.FLAME_MIX for _ in range(count)]
    rng = np.random.default_rng(cfg.SEED + 51)
    order = rng.permutation(len(kinds))
    for i, j in enumerate(order):
        kind = kinds[j]
        phase, x0, z0 = (i + 0.5) / len(kinds), rng.uniform(-1.0, 1.0), rng.uniform(-0.5, 0.5)
        speed = rng.uniform(0.32, 0.42)

        def centre(t, phase=phase, x0=x0, z0=z0, speed=speed):
            s = (phase + speed * t / (top + 0.6)) % 1.0
            return np.array([x0 * (0.6 + 0.6 * s) + 0.15 * np.sin(1.7 * t + 9 * phase), -0.6 + s * (top + 0.6),
                             z0 + 0.1 * np.cos(1.3 * t + 5 * phase)])

        mol = Molecule(stage, kind, centre, seed=i, alpha=alpha, fade_of=fade)
        rising.append(mol)
        wanted.append(kind == "CO")
    oxygen = []
    for k, (x0, y0) in enumerate(((-2.4, 0.4), (2.3, -0.2), (-2.1, -0.9), (2.5, 0.9))):
        def drift(t, x0=x0, y0=y0, k=k):
            s = (0.25 * k + 0.12 * t) % 1.0
            return np.array([x0 * (1 - 0.8 * s), y0 * (1 - s) - 0.6 * s, 0.4 * np.sin(t + k)])

        fade_o = lambda p: float(np.clip((abs(p[0]) - 0.7) / 0.6, 0, 1))  # noqa: E731
        oxygen.append(Molecule(stage, "O₂", drift, seed=40 + k, alpha=alpha, fade_of=fade_o))
    return stage, SimpleNamespace(block=block, glow=glow, core=core, rising=rising, wanted=wanted, oxygen=oxygen,
                                  alpha=alpha)


# ----------------------------------------------------------------------------
# The energy building: enthalpy floors on a stage
# ----------------------------------------------------------------------------


def staircase(points: Sequence[Sequence[float]], per_unit: int = 40) -> np.ndarray:
    """A dense polyline through 3D waypoints (so a progress knob draws it evenly)."""
    pts = [np.asarray(p, dtype=float) for p in points]
    out = [pts[0]]
    for a, b in zip(pts, pts[1:]):
        n = max(int(np.linalg.norm(b - a) * per_unit), 2)
        out.extend(a + (b - a) * s for s in np.linspace(0, 1, n + 1)[1:])
    return np.array(out)


class Route:
    """A path drawn by a progress knob, with a glowing ball travelling at its head."""

    def __init__(self, stage: Stage, points: np.ndarray, color: str, *, width: float = 6.0, ball: float = 0.17) -> None:
        self.points = np.asarray(points, dtype=float)
        self.progress = Knob(0.0)
        self.color = color

        def drawn():
            k = max(int(round(float(np.clip(self.progress(), 0, 1)) * (len(self.points) - 1))), 1)
            return self.points[:k + 1]

        self.curve = Curve(drawn, color, width=width)
        self.curve.bias = 3.0
        self.ball = Ball(self.head, ball, color)
        self.ball.bias = 3.2
        stage.add_body(self.curve, self.ball)

    def head(self) -> np.ndarray:
        k = int(round(float(np.clip(self.progress(), 0, 1)) * (len(self.points) - 1)))
        return self.points[k]

    def parts(self) -> list:
        return [self.curve, self.ball]


class EnergyMap:
    """Floors of enthalpy as glowing translucent slabs, stacked by value.

    ``floors`` is a list of (label TeX, value, colour); floor y is
    ``base + value × scale`` (world units, y up). ``tags`` sit on each floor's
    left edge. ``frame=True`` adds the building's corner posts."""

    def __init__(self, stage: Stage, floors: Sequence[tuple[str, float, str]], *, scale: float, base: float = 0.0,
                 half_width: float = 2.1, half_depth: float = 1.2, frame: bool = False, label_size: int | None = None,
                 tag_offset=(-0.2, 0.32, 0)) -> None:
        self.stage, self.scale, self.base = stage, scale, base
        self.half_width, self.half_depth = half_width, half_depth
        self.slabs, self.tags, self.values = [], [], []
        ys = [self.y(v) for _, v, _ in floors]
        for (label, value, color) in floors:
            y = self.y(value)
            slab = Face([[-half_width, y, -half_depth], [half_width, y, -half_depth], [half_width, y, half_depth],
                         [-half_width, y, half_depth]], color, opacity=0.16, edge_opacity=0.9)
            slab.bias = -2.0
            self.slabs.append(slab)
            self.values.append(value)
            if label:
                tag = Tag(eq(label, label_size or cfg.FONT["label"], color), [-half_width, y, half_depth],
                          offset=tag_offset)
                self.tags.append(tag)
        self.posts = []
        if frame:
            lo, hi = min(ys), max(ys)
            for sx in (-1, 1):
                for sz in (-1, 1):
                    self.posts.append(Segment([sx * half_width, lo, sz * half_depth], [sx * half_width, hi, sz * half_depth],
                                              cfg.MUTED, 2.5, 0.45))
        stage.add_body(*self.posts, *self.slabs)
        stage.add_overlay(*self.tags)

    def y(self, value: float) -> float:
        return self.base + value * self.scale

    def point(self, x: float, value: float, z: float = 0.0) -> np.ndarray:
        return np.array([x, self.y(value), z])

    def route(self, waypoints: Sequence[tuple[float, float]], color: str, z: float = 0.6, **kwargs) -> Route:
        """A route through (x, value) waypoints, drawn just in front of the floors."""
        return Route(self.stage, staircase([self.point(x, v, z) for x, v in waypoints]), color, **kwargs)

    def drop(self, x: float, a: float, b: float, color: str, z: float = 0.6) -> Vector:
        """A ΔH arrow from floor value ``a`` to ``b`` (an overlay: always readable)."""
        return Vector(self.point(x, a, z), self.point(x, b, z), color, width=0.11, tip=0.32)

    def parts(self) -> list:
        return [*self.posts, *self.slabs, *self.tags]


# ----------------------------------------------------------------------------
# Calorimeters
# ----------------------------------------------------------------------------


class LiveDisc(Disc):
    """A ``Disc`` whose colour is read every frame (a water surface that warms)."""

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


def _wall(r: float, y0: float, y1: float, color: str, opacity: float, sides: int = 24) -> list[Face]:
    angles = np.linspace(0, 2 * np.pi, sides + 1)
    return [Face(_strip(r, a, b, y0, y1), color, opacity=opacity, edge_opacity=0.0) for a, b in zip(angles[:-1], angles[1:])]


class Calorimeter:
    """A projected 3D calorimeter: ``kind='cup'`` (nested foam cups, open to the air) or
    ``kind='bomb'`` (an insulated water bucket holding a sealed steel bomb).

    ``self.temp`` (°C) colours the water through ``tint``; ``self.stir`` turns
    the stirrer; ``self.flash`` (0..1) lights the reaction inside."""

    def __init__(self, stage: Stage, kind: str = "cup", *, temperature: float = 25.0,
                 tint: Callable[[float], float] | None = None, radius: float = 1.35, height: float = 2.6) -> None:
        self.stage, self.kind = stage, kind
        self.temp = Knob(temperature)
        self.tint = tint or celsius_tint((temperature - 0.5, temperature + 2.0))
        self.stir = Knob(0.0)
        self.flash = Knob(0.0)
        r, y0, y1 = radius, -height / 2, height / 2
        self.r, self.bottom, self.top = r, y0, y1
        water_y = y1 - 0.45
        self.water_y = water_y
        bodies: list = []
        if kind == "cup":
            self.walls = _wall(r * 1.12, y0 - 0.08, y1, cfg.FOAM, 0.22) + _wall(r, y0, y1 - 0.05, cfg.FOAM, 0.16)
            self.rims = [Hoop([0, y1, 0], r * 1.12, cfg.FOAM, axis=(0, 1, 0), width=6, stripes=0),
                         Hoop([0, y1 - 0.05, 0], r, mu.mix(cfg.FOAM, cfg.WHITE, 0.3), axis=(0, 1, 0), width=4, stripes=0)]
            self.base = Drum([0, y0 - 0.1, 0], r * 1.12, 0.06, cfg.FOAM, axis=(0, 1, 0), sectors=2)
        else:
            self.walls = _wall(r * 1.18, y0 - 0.1, y1 + 0.05, cfg.INSULATION, 0.28) + _wall(r, y0, y1, cfg.GLASS, 0.1)
            self.rims = [Hoop([0, y1 + 0.05, 0], r * 1.18, cfg.INSULATION, axis=(0, 1, 0), width=7, stripes=0),
                         Hoop([0, y1, 0], r, cfg.GLASS, axis=(0, 1, 0), width=4, stripes=0)]
            self.base = Drum([0, y0 - 0.14, 0], r * 1.18, 0.08, "#3B5568", axis=(0, 1, 0), sectors=2)
        bodies += [self.base, *self.walls, *self.rims]
        water_color = lambda: cfg.temp_color(self.tint(self.temp()))  # noqa: E731
        self.water = LiveDisc([0, water_y, 0], r * 0.98, water_color, opacity=0.55,
                              stroke=mu.mix(cfg.WATER, cfg.WHITE, 0.4))
        self.water.bias = 0.3
        self.body = [LiveDisc([0, y, 0], r * 0.97, water_color, opacity=0.1) for y in np.linspace(y0 + 0.1, water_y - 0.1, 5)]
        bodies += [*self.body, self.water]
        # stirrer: a rod from above, a paddle turning in the water
        self.rod = Segment([0.55, water_y - 1.1, 0.0], [0.55, y1 + 0.9, 0.0], "#C9D6DF", 5, 0.9)
        self.paddle = Block([0.55, water_y - 1.15, 0.0], (0.62, 0.08, 0.18), "#C9D6DF",
                            heading=lambda: 4.0 * self.stir())
        bodies += [self.rod, self.paddle]
        self.bomb = self.lid = None
        if kind == "bomb":
            self.bomb = Drum([-0.25, y0 + 0.95, 0], 0.62, 0.72, cfg.METAL, axis=(0, 1, 0), sectors=2, stripe="#E6EEF4")
            self.lid = Drum([-0.25, y0 + 1.75, 0], 0.68, 0.1, "#8FA6B8", axis=(0, 1, 0), sectors=2)
            self.wires = [Segment([-0.45 + 0.4 * s, y0 + 1.85, 0], [-0.45 + 0.4 * s, y1 + 0.9, 0], cfg.CORAL, 3, 0.9)
                          for s in (0, 1)]
            self.glow = Disc([-0.25, y0 + 0.95, 0.75], lambda: 0.2 + 1.1 * self.flash(), cfg.FLAME, opacity=0.6, soft=True,
                             normal=(0, 0, 1))
            self.glow.bias = 5.0
            bodies += [self.bomb, self.lid, *self.wires, self.glow]
        else:
            # the reaction mixture: a soft glow in the solution when it reacts
            self.glow = Disc([0.0, water_y - 0.7, 0.0], lambda: 0.2 + 0.9 * self.flash(), cfg.FLAME, opacity=0.5,
                             soft=True, normal=(0, 0, 1))
            self.glow.bias = 2.0
            bodies.append(self.glow)
        self.glow.presence = 0.0
        stage.add_body(*bodies)
        self.bodies = bodies

    def to_temp(self, celsius: float, **kwargs) -> Param:
        return self.temp.to(self.stage, celsius, **kwargs)

    def heat_arrows(self, outward: bool = True, count: int = 4) -> list[Vector]:
        """Orange arrows from the reaction into the water (or the reverse)."""
        centre = np.array([-0.25, self.bottom + 0.95, 0.0]) if self.kind == "bomb" else np.array([0.0, self.water_y - 0.7, 0.0])
        out = []
        for k in range(count):
            ang = np.pi * (0.15 + 0.7 * k / max(count - 1, 1))
            d = np.array([np.cos(ang) * 1.2, 0.0, np.sin(ang) * 0.4]) if self.kind == "cup" else \
                np.array([np.cos(np.pi * k / max(count - 1, 1)) * 1.0, 0.25 * (k % 2), 0.55])
            a, b = centre + 0.35 * mu.unit(d), centre + d
            out.append(Vector(a, b, cfg.HEAT, width=0.08, tip=0.22) if outward else Vector(b, a, cfg.HEAT, width=0.08, tip=0.22))
        return out


def calorimeter_stage(at=ORIGIN, kind: str = "cup", *, zoom: float = 1.0, yaw: float = 0.3, pitch: float = 0.32,
                      **kwargs) -> tuple[Stage, Calorimeter]:
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=16)
    cal = Calorimeter(stage, kind, **kwargs)
    drive(stage, cal.stir, 1.0)
    return stage, cal


# ----------------------------------------------------------------------------
# Heating ice: the computed curve and a box of molecules (scene 08)
# ----------------------------------------------------------------------------


class HeatingPlot(VGroup):
    """Temperature (°C) against heat added (kJ) for ``pm.HEATING``; ``self.q`` draws it."""

    def __init__(self, at=ORIGIN, *, x_length: float = 7.6, y_length: float = 4.8) -> None:
        super().__init__()
        h = pm.HEATING
        self.model = h
        self.q = Knob(0.0)
        self.axes = plot_axes((0, 58, 10), (-30, 135, 20), x_length=x_length, y_length=y_length, at=at,
                              x_label=r"q/\mathrm{kJ}", y_label=r"T/^{\circ}\mathrm{C}", x_color=cfg.HEAT,
                              y_color=cfg.WHITE, y_ticks=(0, 100), tick_size=30)
        self.guides = VGroup(*[DashedLine(self.axes.c2p(0, t), self.axes.c2p(58, t), color=cfg.MUTED, stroke_width=2,
                                          stroke_opacity=0.35, dash_length=0.12) for t in (h.t_melt, h.t_boil)])
        # The model is piecewise linear, so its exact corners define the curve.
        self.qs = np.asarray(h.edges)
        pts = np.array([self.axes.c2p(q, h.temperature(q)) for q in self.qs])
        self.all_points = pts
        self.line = VMobject(stroke_color=cfg.WHITE, stroke_width=6, fill_opacity=0)
        self.glow = VMobject(stroke_color=cfg.HEAT, stroke_width=16, stroke_opacity=0.16, fill_opacity=0)
        self.dot = glow_dot(pts[0], cfg.HOT, 0.1)
        self.add(self.axes, self.guides, self.glow, self.line, self.dot)
        self.refresh()
        self.add_updater(lambda m: m.refresh())

    def refresh(self) -> None:
        q = float(np.clip(self.q(), 0.0, self.model.total))
        k = int(np.searchsorted(self.qs, q, side="left"))
        tip = self.axes.c2p(q, self.model.temperature(q))
        pts = np.vstack([self.all_points[:max(k, 1)], tip])
        self.line.set_points_as_corners(pts)
        self.glow.set_points_as_corners(pts)
        self.dot.move_to(tip)

    def span(self, a: float, b: float, color: str, opacity: float = 0.18) -> Rectangle:
        """A highlight band over heat values a..b (a plateau)."""
        p, q = self.axes.c2p(a, -30), self.axes.c2p(b, 135)
        return Rectangle(width=q[0] - p[0], height=q[1] - p[1], stroke_width=0, fill_color=color,
                         fill_opacity=opacity).move_to((p + q) / 2)


class PhaseBox(Stage):
    """A projected molecular sketch driven by the heating curve's phase fractions."""

    def __init__(self, heat: Callable[[], float], at=ORIGIN, size: float = 3.0) -> None:
        super().__init__(at=at, yaw=-0.42, pitch=0.28, distance=24)
        rng = np.random.default_rng(cfg.SEED + 88)
        self.heat = heat
        half = size / 2
        grid = np.meshgrid(np.linspace(-0.65, 0.65, 4), [-0.62, -0.29, 0.04], [-0.55, 0.0, 0.55])
        self.sites = np.column_stack([axis.ravel() for axis in grid]) * half
        self.n = len(self.sites)
        self.liquid = self.sites * [1.22, 0.65, 1.32] + [0.0, -0.24 * half, 0.0]
        self.liquid += rng.uniform(-0.07, 0.07, self.liquid.shape)
        self.phase = rng.uniform(0, TAU, self.sites.shape)
        self.melt_rank = rng.permutation(self.n)
        # In this schematic, the particles closest to the surface evaporate first.
        self.boil_rank = np.argsort(np.argsort(-self.liquid[:, 1]))
        bound = np.full(3, half - 0.14)
        self.gas = pm.GasSim(self.n, -bound, bound, seed=cfg.SEED + 89, speed=1.6)
        self.positions = self.sites.copy()

        corners = np.array([[x, y, z] for x in (-half, half) for y in (-half, half) for z in (-half, half)])
        edges = []
        for i, a in enumerate(corners):
            for b in corners[i + 1:]:
                if np.count_nonzero(a != b) == 1:
                    edges.append(Segment(a, b, cfg.GLASS, 2.0, 0.5))
        floor = Face(corners[[0, 1, 5, 4]], cfg.ICE, opacity=0.11, edge_opacity=0)
        particles = Dots(lambda: self.positions, cfg.WATER, radius=0.105)
        particles.keep_in_frame = True
        self.add_body(floor, particles, *edges)
        self.add_updater(lambda _, dt: self.step(dt), index=0)

    def weights(self) -> tuple[np.ndarray, np.ndarray]:
        h = pm.HEATING
        q = float(self.heat())
        return (np.clip(h.melted(q) * self.n - self.melt_rank, 0, 1),
                np.clip(h.boiled(q) * self.n - self.boil_rank, 0, 1))

    def step(self, dt: float) -> None:
        if not self._live:
            return
        t = self.clock + dt
        model = pm.HEATING
        temp = model.temperature(self.heat())
        jiggle = 0.025 + 0.05 * np.clip((temp - model.t0) / (model.t_melt - model.t0), 0, 1)
        solid = self.sites + jiggle * np.sin(t * np.array([8.1, 9.0, 7.3]) + self.phase)
        liquid = self.liquid + [0.15, 0.095, 0.15] * np.sin(t * np.array([1.25, 1.75, 1.39]) + self.phase)
        melt, boil = self.weights()
        if dt > 0 and np.any(boil > 0):
            self.gas.step(min(dt, 0.18))
        packed = solid + (liquid - solid) * melt[:, None]
        self.positions = packed + (self.gas.pos - packed) * boil[:, None]


# ----------------------------------------------------------------------------
# A bond's energy valley (scene 13)
# ----------------------------------------------------------------------------


class MorsePlot(VGroup):
    """Energy (kJ/mol) against separation (Å) for ``pm.MORSE``, with the two atoms
    drawn above the plot at the separation ``self.r`` and a dot riding the curve."""

    def __init__(self, at=ORIGIN, *, x_length: float = 7.2, y_length: float = 4.6, atoms_y: float = 2.9,
                 color: str = cfg.ATOM_H) -> None:
        super().__init__()
        m = pm.MORSE
        self.model = m
        self.r = Knob(m.r_e)
        self.axes = plot_axes((0, 3.4, 1), (-520, 260, 100), x_length=x_length, y_length=y_length, at=at,
                              x_label=r"r", y_label=r"E", x_color=cfg.WHITE, y_color=cfg.WHITE, tick_size=30)
        self.zero = DashedLine(self.axes.c2p(0, 0), self.axes.c2p(3.4, 0), color=cfg.MUTED, stroke_width=2.5,
                               stroke_opacity=0.6, dash_length=0.12)
        self.curve = curve_on(self.axes, m.energy, 0.38, 3.3, cfg.ENTHALPY, width=6, samples=200)
        self.dot = glow_dot(self.axes.c2p(m.r_e, m.energy(m.r_e)), cfg.GOLD, 0.1)
        self.atoms_y = atoms_y
        self.left = bead(ORIGIN, color, 0.3)
        self.right = bead(ORIGIN, color, 0.3)
        self.bond = Line(ORIGIN, RIGHT, stroke_color=cfg.WHITE, stroke_width=8)
        self.add(self.axes, self.zero, self.curve, self.bond, self.left, self.right, self.dot)
        self.refresh()
        self.add_updater(lambda m: m.refresh())

    def screen_r(self, r: float) -> float:
        return self.axes.c2p(r, 0)[0] - self.axes.c2p(0, 0)[0]

    def refresh(self) -> None:
        r = float(self.r())
        cx = self.axes.c2p(1.7, 0)[0]
        y = self.atoms_y
        span = self.screen_r(r)
        self.left.move_to([cx - span / 2, y, 0])
        self.right.move_to([cx + span / 2, y, 0])
        strength = float(np.clip(1 - (r - self.model.r_e) / 0.9, 0, 1))
        self.bond.put_start_and_end_on([cx - span / 2, y, 0], [cx + span / 2, y, 0])
        self.bond.set_stroke(opacity=0.85 * strength)
        self.dot.move_to(self.axes.c2p(r, self.model.energy(r)))


# ----------------------------------------------------------------------------
# Level diagrams (2D): water states, formation, Born–Haber, the challenge
# ----------------------------------------------------------------------------


class Levels:
    """A 2D enthalpy ladder: ``y = y0 + value × scale`` (screen units per kJ)."""

    def __init__(self, y0: float, scale: float) -> None:
        self.y0, self.scale = y0, scale

    def y(self, value: float) -> float:
        return self.y0 + value * self.scale

    def bar(self, value: float, x0: float, x1: float, color: str, width: float = 6) -> VGroup:
        line = Line([x0, self.y(value), 0], [x1, self.y(value), 0], stroke_color=color, stroke_width=width)
        glow = line.copy().set_stroke(color, width=width * 3, opacity=0.18)
        decorative(glow)
        group = VGroup(glow, line)
        group.line = line
        return group

    def arrow(self, a: float, b: float, x: float, color: str, gap: float = 0.06) -> VecArrow:
        s = np.sign(b - a) if b != a else 1.0
        return VecArrow(np.array([x, self.y(a) + s * gap, 0.0]), np.array([x, self.y(b) - s * gap, 0.0]), color,
                        width=0.12, tip_len=0.3)


def step_color(value: float) -> str:
    """Uphill steps (energy supplied) are purple; downhill (energy released) orange."""
    return cfg.UPHILL if value > 0 else cfg.DOWNHILL


# ----------------------------------------------------------------------------
# The salt crystal (scene 14)
# ----------------------------------------------------------------------------


class SaltCrystal:
    """A 3×3×3 block of the NaCl lattice: gold Na⁺, green Cl⁻.

    ``self.assemble`` (0..1) moves every ion from a seeded gas cloud to its
    lattice site; the gas ions jiggle while they wait."""

    def __init__(self, stage: Stage, n: int = 3, spacing: float = 1.05, spread: float = 3.2) -> None:
        rng = np.random.default_rng(cfg.SEED + 140)
        self.stage = stage
        self.sites, self.charge = pm.rock_salt(n, spacing)
        count = len(self.sites)
        self.scatter = rng.uniform(-1, 1, (count, 3)) * np.array([spread * 1.6, spread * 0.9, spread * 0.9])
        self.phase = rng.uniform(0, 2 * np.pi, (count, 3))
        self.assemble = Knob(1.0)
        self.balls = []
        for i in range(count):
            na = self.charge[i] > 0
            ball = Ball(lambda i=i: self.position(i), 0.27 if na else 0.4, cfg.ION_NA if na else cfg.ION_CL,
                        label="+" if na else "−", label_scale=0.7)
            self.balls.append(ball)
        stage.add_body(*self.balls)

    def position(self, i: int) -> np.ndarray:
        s = float(np.clip(self.assemble(), 0, 1))
        e = s * s * (3 - 2 * s)
        t = self.stage.clock
        wobble = (1 - e) * 0.25 * np.sin(1.7 * t + self.phase[i])
        return self.scatter[i] * (1 - e) + self.sites[i] * e + wobble

    def nearest_neighbour_charges(self) -> bool:
        pos = np.array([self.position(i) for i in range(len(self.sites))])
        d = np.linalg.norm(pos[:, None] - pos[None], axis=-1)
        nn = np.isclose(d, d[d > 1e-6].min(), atol=1e-6)
        return bool(np.all(self.charge[:, None] * self.charge[None] * nn <= 0))


def salt_stage(at=ORIGIN, *, zoom: float = 1.0, yaw: float = 0.6, pitch: float = 0.45, assembled: float = 1.0,
               spin: float = 0.18) -> tuple[Stage, SaltCrystal]:
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=18, spin=spin)
    crystal = SaltCrystal(stage)
    crystal.assemble.value = assembled
    return stage, crystal


__all__ = [name for name in dir() if not name.startswith("_")] + ["_value", "_vec", "Body", "_strip", "_ring"]
