"""Part 3's recurring props, every one driven by ``utils.conduct_models`` (``cm``).

3D (projected ``Stage`` bodies, no ThreeDScene):

* ``glass_stage`` — a glass of liquid with two plate electrodes and its
  contents drawn as jiggling particles: ultrapure water, salt water, sugar
  water (scenes 01, 11).
* ``salt_stage`` — a rock-salt crystal whose surface ions leave one by one,
  each gathering a shell of oriented water molecules (scene 02).
* ``column_stage`` — a box of electrolyte between two end plates whose length
  and end area are knobs (scenes 07, 08).
* ``litre_stage`` — a litre cube, ten centimetres a side, that subdivides into
  a thousand cubic centimetres (scene 10).
* ``probe_stage`` — a beaker with a two-plate conductivity probe (scene 09).

2D instruments: ``LogDial`` (01), ``water_glyph`` (02, 05, 06), ``SwarmPanel``
(03, 04), ``RaceLane`` (05), ``RelayChain`` (06), ``PolarPanel`` (09),
``LogLadder`` (09), ``IonWindow`` (10), ``DilutionTank`` (11, 01),
``PopulationGrid`` (12, 15), ``DilutionPlot`` (13), ``ion_tile``/``TileRow`` (14),
``level_bar`` (01, 11, 16).
"""

from __future__ import annotations

import math

from manim_scenes.echem_props import *
from manim_scenes.echem_props import _Digits, _poly
from manim_scenes.stage3d import Body, _value, _vec

# ----------------------------------------------------------------------------
# Small 2D pieces
# ----------------------------------------------------------------------------


def ion_badge(sign: int, radius: float = 0.17, color: str | None = None, mark: bool = True) -> VGroup:
    """A flat ion: green with '+' or purple with '−' (glyph drawn as lines, never text)."""
    c = color or (cfg.CATION if sign > 0 else cfg.ANION)
    body = bead(ORIGIN, c, radius)
    group = VGroup(body)
    if mark:
        w = radius * 0.95
        bar = Line(LEFT * w / 2, RIGHT * w / 2, stroke_color=cfg.BG, stroke_width=max(2.0, 14 * radius))
        group.add(bar)
        if sign > 0:
            group.add(Line(UP * w / 2, DOWN * w / 2, stroke_color=cfg.BG, stroke_width=max(2.0, 14 * radius)))
    for m in group.get_family():
        m._is_decorative = True
    return group


def set_alpha(mob: Mobject, a: float) -> Mobject:
    """Scale every part's own fill and stroke opacity by ``a`` (shaded beads keep their shading)."""
    for m in mob.family_members_with_points():
        if not hasattr(m, "_base_alpha"):
            m._base_alpha = (m.fill_rgbas[:, 3].copy(), m.stroke_rgbas[:, 3].copy())
        f, s = m._base_alpha
        if len(m.fill_rgbas) == len(f):
            m.fill_rgbas[:, 3] = f * a
        if len(m.stroke_rgbas) == len(s):
            m.stroke_rgbas[:, 3] = s * a
    return mob


def water_glyph(at=ORIGIN, angle: float = 0.0, scale: float = 1.0, alpha: float = 1.0) -> VGroup:
    """A flat water molecule: sky oxygen, two white hydrogens at 104.5°; ``angle`` is where the oxygen faces."""
    o = Circle(radius=0.15 * scale, stroke_width=0, fill_color=cfg.WATER_O, fill_opacity=alpha)
    hs = VGroup()
    for side in (-1, 1):
        d = rotate_vector(RIGHT, angle + math.pi + side * math.radians(52.25))
        hs.add(Circle(radius=0.085 * scale, stroke_width=0, fill_color=cfg.WATER_H,
                      fill_opacity=alpha).move_to(d * 0.2 * scale))
    group = VGroup(hs, o).move_to(at)
    group.oxygen, group.hydrogens = o, hs
    for m in group.get_family():
        m._is_decorative = True
    return group


def sugar_glyph(at=ORIGIN, scale: float = 1.0) -> VGroup:
    """Sucrose, schematic: two linked rings in slate — whole and neutral."""
    a = RegularPolygon(6, radius=0.2 * scale, stroke_color=cfg.NEUTRAL, stroke_width=3, fill_color=cfg.NEUTRAL,
                       fill_opacity=0.55)
    b = RegularPolygon(5, radius=0.18 * scale, stroke_color=cfg.NEUTRAL, stroke_width=3, fill_color=cfg.NEUTRAL,
                       fill_opacity=0.55).shift(RIGHT * 0.42 * scale + DOWN * 0.06 * scale)
    link = Line(a.get_right(), b.get_left(), stroke_color=cfg.NEUTRAL, stroke_width=3)
    group = VGroup(a, link, b).move_to(at)
    for m in group.get_family():
        m._is_decorative = True
    return group


def level_bar(value: Callable[[], float], top: float, *, at=ORIGIN, height: float = 2.6, width: float = 0.62,
              color: str = cfg.CONDUCT, symbol: str | None = None) -> VGroup:
    """``bar_meter`` with a TeX symbol underneath."""
    return bar_meter(value, top, at=at, height=height, width=width, color=color, label=symbol, label_color=color)


class LogDial(VGroup):
    """A semicircular meter: the needle sits at ``frac()`` (0 … 1, a log scale in the model)."""

    def __init__(self, frac: Callable[[], float], *, at=ORIGIN, radius: float = 1.05, label: str = "current") -> None:
        super().__init__()
        c = np.asarray(at, dtype=float)
        self.frac, self.centre, self.r = frac, c, radius
        face = AnnularSector(inner_radius=radius * 0.62, outer_radius=radius, angle=PI, start_angle=0,
                             fill_color=cfg.PANEL_2, fill_opacity=0.95, stroke_color=cfg.MUTED, stroke_width=2).move_arc_center_to(c)
        scale = VGroup()
        for k in range(11):
            a = PI * (1 - k / 10)
            d = np.array([math.cos(a), math.sin(a), 0])
            scale.add(Line(c + d * radius * 0.86, c + d * radius * 0.97, stroke_color=cfg.MUTED,
                           stroke_width=3 if k % 5 == 0 else 1.6))
        lo_arc = Arc(radius=radius * 0.8, start_angle=PI, angle=-PI * 0.33, arc_center=c, stroke_color=cfg.MUTED,
                     stroke_width=5, stroke_opacity=0.6)
        hi_arc = Arc(radius=radius * 0.8, start_angle=PI * 0.33, angle=-PI * 0.33, arc_center=c,
                     stroke_color=cfg.CONDUCT, stroke_width=5, stroke_opacity=0.8)
        self.needle = Line(c, c + UP * radius * 0.9, stroke_color=cfg.WHITE, stroke_width=6)
        hub = Dot(c, radius=0.08, color=cfg.WHITE)
        head = txt(label, cfg.FONT["tiny"], cfg.MUTED).next_to(c, DOWN, buff=0.18)
        width, height = radius * 2.75, radius + .68
        base = RoundedRectangle(width=width, height=height, corner_radius=.13,
                                fill_color="#283644", fill_opacity=1, stroke_color="#546D81",
                                stroke_width=2).move_to(c + UP * (radius / 2 - .18))
        bezel = RoundedRectangle(width=width - .16, height=height - .16, corner_radius=.11,
                                 fill_color="#152735", fill_opacity=1, stroke_color="#394F60",
                                 stroke_width=1.5).move_to(base).shift(UP * .045)
        self.add(base, bezel, face, scale, lo_arc, hi_arc, self.needle, hub, head)
        self.head = head
        self.needle.add_updater(lambda m: self.refresh())
        self.refresh()

    def refresh(self) -> None:
        a = PI * (1 - float(np.clip(self.frac(), 0, 1)))
        tip = self.centre + np.array([math.cos(a), math.sin(a), 0]) * self.r * 0.9
        self.needle.put_start_and_end_on(self.centre, tip)


# ----------------------------------------------------------------------------
# 3D: a glass with two plates and its particles (scenes 01, 11)
# ----------------------------------------------------------------------------


def glass_stage(kind: str, at=ORIGIN, *, zoom: float = 1.0, yaw: float = 0.22, pitch: float = 0.26,
                radius: float = 0.95, height: float = 2.1, pairs: int = 10, seed: int = 3):
    """``kind``: "water" (one H₃O⁺/OH⁻ pair), "salt" (``pairs`` Na⁺ + Cl⁻) or "sugar" (whole neutral molecules).

    Returns the stage and a namespace: ``glass``, ``cations``/``anions``/``neutral`` (Dots), ``plates``,
    ``label(mob, point, offset)``, ``knob`` (shown fraction of particles, 0 … 1)."""
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=20)
    base = np.array([0.0, -height / 2, 0.0])
    glass = Beaker(stage, base, radius=radius, height=height, level=0.8 * height, liquid_color=cfg.GLASS)
    glass.tint = 0.06
    rng = np.random.default_rng(cfg.SEED + seed)
    plates, terminals = [], []
    for side, color in ((-1, "#9A513D"), (1, "#426379")):
        x = side * radius * .62
        plate = Block(base + [x, .64 * height, 0], (.095, .95 * height, .5),
                      cfg.STEEL, edge="#AABFCD")
        clamp = Block(base + [x, 1.105 * height, 0], (.23, .20, .58), color, edge="#91A2AB")
        post = Drum(base + [x, 1.105 * height + .14, 0], .087, .054, "#BFC6C8",
                    axis=(0, 1, 0), stripe="#8D9AA3", sectors=2)
        plates.append(plate)
        terminals.extend([clamp, post])
    stage.add_body(*plates, *terminals)
    shown = Knob(1.0)
    n = {"water": 1, "salt": pairs, "sugar": 0}[kind]
    avoid = ((-.62, 0, .20), (.62, 0, .20))
    homes_c = disc_samples(max(n, 1), rng, avoid=avoid)
    homes_a = disc_samples(max(n, 1), rng, avoid=avoid)
    ns = SimpleNamespace(stage=stage, glass=glass, plates=plates, knob=shown, kind=kind)

    def subset(homes, count, s):
        def pts():
            k = int(round(shown() * count))
            return jiggle(glass.inside(homes[:k]), stage.clock, 0.07, s) if k else np.zeros((0, 3))
        return pts

    if kind in ("water", "salt"):
        ns.cations = Dots(subset(homes_c, n, 1), cfg.CATION, radius=0.11)
        ns.anions = Dots(subset(homes_a, n, 2), cfg.ANION, radius=0.13)
        stage.add_body(ns.cations, ns.anions)
    if kind == "sugar":
        homes = disc_samples(pairs, rng, avoid=avoid)
        ns.neutral = Dots(subset(homes, pairs, 3), cfg.NEUTRAL, radius=0.15)
        stage.add_body(ns.neutral)

    def label(mob: Mobject, point, offset=ORIGIN) -> Tag:
        tag = Tag(mob, point, offset)
        tag.presence = 0.0
        stage.add_overlay(tag)
        return tag

    ns.label = label
    ns.top = base + np.array([0.0, height, 0.0])
    ns.bottom = base
    return stage, ns


# ----------------------------------------------------------------------------
# 3D: a salt crystal dissolving (scene 02)
# ----------------------------------------------------------------------------


class SaltModel:
    """Rock-salt sites, the leaving ions and where they go (screen units, schematic)."""

    def __init__(self, n=(4, 3, 3), a: float = 0.62, leaving: int = 4) -> None:
        self.a = a
        sites, signs = [], []
        nx, ny, nz = n
        for i in range(nx):
            for j in range(ny):
                for k in range(nz):
                    p = np.array([(i - (nx - 1) / 2) * a, (j - (ny - 1) / 2) * a, (k - (nz - 1) / 2) * a])
                    sites.append(p)
                    signs.append(1 if (i + j + k) % 2 == 0 else -1)
        self.sites, self.signs = np.array(sites), np.array(signs)
        top = self.sites[:, 1].max()
        on_top = [i for i in range(len(sites)) if abs(self.sites[i, 1] - top) < 1e-9]
        order = sorted(on_top, key=lambda i: -(self.sites[i, 0] + 0.45 * self.sites[i, 2]))
        self.leaving = order[:leaving]
        rng = np.random.default_rng(5)
        self.dest = []
        for m, i in enumerate(self.leaving):
            out = np.array([1.0, 0.3, 0.0]) + rng.normal(0, 0.12, 3)
            out /= np.linalg.norm(out)
            self.dest.append(self.sites[i] + out * (1.35 + 0.3 * m) + np.array([0.0, -0.25 * m, 0.5 * (m % 2 * 2 - 1)]))
        self.r = {1: 0.17, -1: 0.29}

    def event(self, u: float, m: int) -> float:
        return float(np.clip(u - m, 0.0, 1.0))

    def ion(self, u: float, m: int) -> np.ndarray:
        f = self.event(u, m)
        i = self.leaving[m]
        move = cm.ease((f - 0.35) / 0.65)
        a, b = self.sites[i], self.dest[m]
        lift = np.array([0.0, 0.35, 0.0]) * math.sin(math.pi * move)
        return a + (b - a) * move + lift

    def gather(self, u: float, m: int) -> float:
        return cm.ease(self.event(u, m) / 0.45)


SALT = SaltModel()
_SHELL_DIRS = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]], dtype=float)


def _water_parts(centre: np.ndarray, d: np.ndarray, sign: int, r_ion: float, spin: np.ndarray):
    """Bound water around an ion: oxygen toward a cation; one hydrogen toward an anion."""
    d = d / np.linalg.norm(d)
    side = np.cross(d, spin)
    side = side / (np.linalg.norm(side) + 1e-9)
    oh = 0.17
    if sign > 0:
        o = centre + d * (r_ion + 0.16)
        h1 = o + oh * (0.55 * d + 0.83 * side)
        h2 = o + oh * (0.55 * d - 0.83 * side)
    else:
        h1 = centre + d * (r_ion + 0.07)
        o = h1 + d * oh
        h2 = o + oh * (0.25 * d + 0.97 * side)
    return o, h1, h2


def salt_stage(at=ORIGIN, *, zoom: float = 1.0, yaw: float = 0.62, pitch: float = 0.32, waters: int = 30):
    """The crystal, its leaving ions with gathering water shells, and a loose solvent around it.

    ``ns.u`` (0 … len(SALT.leaving)) is the event clock: event m runs over [m, m+1]."""
    S = SALT
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=16)
    u = Knob(0.0)
    leaving = set(S.leaving)
    lattice = [Ball(p, S.r[s] * 0.92, cfg.CATION if s > 0 else cfg.ANION, layers=14)
               for i, (p, s) in enumerate(zip(S.sites, S.signs)) if i not in leaving]
    bodies: list[Body] = list(lattice)
    rng = np.random.default_rng(cfg.SEED + 21)
    movers, shells = [], []
    for m, i in enumerate(S.leaving):
        sign = int(S.signs[i])
        ion = Ball(lambda m=m: S.ion(u(), m), S.r[sign] * 0.92, cfg.CATION if sign > 0 else cfg.ANION, layers=14)
        movers.append(ion)
        bodies.append(ion)
        free = S.sites[i] + rng.normal(0, 1, (6, 3)) * 0.45 + np.array([1.0, 0.05, 0.0])
        free[:, 1] = np.minimum(free[:, 1], 1.15)
        shell = []
        for k, d in enumerate(_SHELL_DIRS):
            if np.dot(d, [-1.0, -1.0, 0.0]) > 0.5:
                continue                        # the side still facing the crystal stays empty
            spin = rng.normal(0, 1, 3)
            spin /= np.linalg.norm(spin)

            def parts(m=m, d=d, sign=sign, spin=spin, free=free[k]):
                c = S.ion(u(), m)
                o_b, h1_b, h2_b = _water_parts(c, d, sign, S.r[sign], spin)
                w = S.gather(u(), m)
                wob = 0.04 * np.sin(stage.clock * 1.3 + 3 * k_of(d))
                o = free + (o_b - free) * w + wob
                return o, h1_b - o_b + o, h2_b - o_b + o

            ob = Ball(lambda p=parts: p()[0], 0.1, cfg.WATER_O, layers=10)
            hb1 = Ball(lambda p=parts: p()[1], 0.06, cfg.WATER_H, layers=8)
            hb2 = Ball(lambda p=parts: p()[2], 0.06, cfg.WATER_H, layers=8)
            ob.presence = hb1.presence = hb2.presence = 0.0
            shell += [ob, hb1, hb2]
        shells.append(shell)
        bodies += shell
    box_lo, box_hi = np.array([-2.0, -1.6, -1.3]), np.array([3.4, 2.4, 1.3])
    bath = rng.uniform(box_lo, box_hi, (waters, 3))
    keep = np.all(np.abs(bath) > np.array([1.45, 1.05, 1.05]), axis=1) | (np.abs(bath).max(axis=1) > 1.6)
    bath = bath[keep]
    solvent = Dots(lambda: jiggle(bath, stage.clock, 0.07, 4), cfg.WATER_O, radius=0.07, alpha=0.35)
    solvent.presence = 0.0
    stage.add_body(solvent, *bodies)
    ns = SimpleNamespace(stage=stage, u=u, lattice=lattice, movers=movers, shells=shells, solvent=solvent)

    def label(mob: Mobject, point, offset=ORIGIN) -> Tag:
        tag = Tag(mob, point, offset)
        tag.presence = 0.0
        stage.add_overlay(tag)
        return tag

    ns.label = label
    return stage, ns


def k_of(d: np.ndarray) -> float:
    return float(np.dot(d, [1.0, 2.0, 3.0]))


def shell_fade(stage: Stage, ns, value: float, **kwargs) -> list:
    return [stage.fade(b, value, **kwargs) for shell in ns.shells for b in shell] + [stage.fade(ns.solvent, value, **kwargs)]


# ----------------------------------------------------------------------------
# 2D: ions walking in a field (scenes 03, 04)
# ----------------------------------------------------------------------------


class SwarmPanel(VGroup):
    """A ``cm.Swarm`` drawn in a box between a + plate (left) and a − plate (right), at model time ``clock()``.

    The field points +x (left → right). ``tracer`` draws the last few seconds of ion 0's path; ``waters``
    faint water molecules jiggle in the background (decorative)."""

    def __init__(self, model: cm.Swarm, clock: Callable[[], float], *, at=ORIGIN, unit: float = 1.0,
                 tracer: Callable[[], float] | None = None, waters: int = 26, trail_seconds: float = 4.0,
                 ion_r: float = 0.17, metal: bool = False) -> None:
        super().__init__()
        self.model, self.clock, self.unit, self.unit0 = model, clock, unit, unit
        w, h = model.width * unit, model.height * unit
        self.box_w0 = w + 0.5
        self.box = RoundedRectangle(width=w + 0.5, height=h + 0.5, corner_radius=0.16, stroke_color=cfg.MUTED,
                                    stroke_width=2.5, fill_color=cfg.PANEL, fill_opacity=0.8).move_to(at)
        c = self.box.get_center()
        self.corner = c + np.array([-w / 2, -h / 2, 0])
        self.plus_plate = Rectangle(width=0.2, height=h + 0.5, stroke_width=0, fill_color=cfg.PLUS,
                                    fill_opacity=0.9).move_to(self.box.get_left() + LEFT * 0.1)
        self.minus_plate = Rectangle(width=0.2, height=h + 0.5, stroke_width=0, fill_color=cfg.MINUS,
                                     fill_opacity=0.9).move_to(self.box.get_right() + RIGHT * 0.1)
        rng = np.random.default_rng(cfg.SEED + 3)
        homes = rng.uniform([0, 0], [model.width, model.height], (waters, 2))
        angles = rng.uniform(0, 2 * np.pi, waters)
        self.water_homes, self.water_angles = homes, angles
        self.waters = VGroup(*[water_glyph(ORIGIN, a, 0.75 * unit, alpha=0.32) for a in angles])
        signs = np.asarray(model.signs)
        self.ions = VGroup(*[ion_badge(int(s), ion_r * unit) for s in signs])
        if metal:           # a metal: fixed copper atoms (cores) and yellow electrons streaming past them
            self.waters = VGroup()
            cores = VGroup(*[bead(self.corner + np.array([x, y, 0]) * unit, cfg.COPPER, 0.2 * unit)
                             for x in np.arange(0.35, model.width, 0.75) for y in np.arange(0.35, model.height, 0.62)])
            for m in cores.get_family():
                m._is_decorative = True
            self.cores = cores
            self.ions = VGroup(*[bead(ORIGIN, cfg.ELECTRON, 0.09 * unit, glow=0.5) for _ in signs])
            for m in self.ions.get_family():
                m._is_decorative = True
        self.trail = VMobject(stroke_color=cfg.GOLD, stroke_width=3.2, stroke_opacity=0.85, fill_opacity=0)
        self.tracer, self.trail_seconds = tracer, trail_seconds
        self.ring = Circle(radius=ion_r * unit * 1.9, stroke_color=cfg.GOLD, stroke_width=4, fill_opacity=0)
        self.add(self.box, self.plus_plate, self.minus_plate, self.waters)
        if metal:
            self.add(self.cores)
        self.add(self.trail, self.ions, self.ring)
        decorative(self.trail)
        decorative(self.ring)
        self.add_updater(lambda m: m.refresh())
        self.refresh()

    def screen(self, xy: np.ndarray) -> np.ndarray:
        xy = np.atleast_2d(xy)
        return self.corner + np.column_stack([xy, np.zeros(len(xy))]) * self.unit

    def refresh(self) -> None:
        # follow the box when the whole panel is moved or scaled
        self.unit = self.unit0 * self.box.width / self.box_w0
        self.corner = self.box.get_center() + np.array([-self.model.width / 2, -self.model.height / 2, 0]) * self.unit
        t = float(self.clock())
        p = self.screen(self.model.at(t))
        for ion, q in zip(self.ions, p):
            ion.move_to(q)
        wob = 0.05 * np.column_stack([np.sin(1.7 * t + np.arange(len(self.water_homes))),
                                      np.cos(1.3 * t + 2 * np.arange(len(self.water_homes)))])
        for w, q in zip(self.waters, self.screen(self.water_homes + wob)):
            w.move_to(q)
        a = float(np.clip(self.tracer(), 0, 1)) if self.tracer is not None else 0.0
        self.trail.set_stroke(opacity=0.85 * a)
        self.ring.set_stroke(opacity=a)
        if a > 0.003:
            ts = np.linspace(max(0.0, t - self.trail_seconds), t, 90)
            raw = np.array([self.model.unwrapped(x)[0] for x in ts])
            shift = raw[-1, 0] - self.model.at(t)[0, 0]
            local = raw - np.array([shift, 0.0])
            inside = (local[:, 0] >= 0) & (local[:, 0] <= self.model.width)
            first = len(local) - int(np.argmin(inside[::-1])) if not inside.all() else 0
            pts = self.screen(local[first:])
            if len(pts) > 1:
                self.trail.set_points_as_corners(pts)
            else:
                self.trail.clear_points()
            self.ring.move_to(p[0])

    def ion_point(self, i: int) -> np.ndarray:
        return self.screen(self.model.at(float(self.clock())))[i]


def field_arrows(panel: SwarmPanel, strength: Callable[[], float], rows=(1.15, -1.15)) -> VGroup:
    """Rose field arrows across the top and bottom of a swarm panel, fading in with ``strength``.

    They follow the panel's box when it moves or scales."""

    def place(group: VGroup) -> None:
        box = panel.box
        k = box.width / panel.box_w0
        left, right = box.get_left()[0] + 0.5 * k, box.get_right()[0] - 0.5 * k
        for arr, y in zip(group, rows):
            yy = box.get_center()[1] + y * box.height / 2.35
            arr.put_start_and_end_on(np.array([left, yy, 0]), np.array([right, yy, 0]))

    group = VGroup(*[Arrow(LEFT, RIGHT, buff=0, color=cfg.FIELD, stroke_width=5, max_tip_length_to_length_ratio=0.05)
                     for _ in rows])
    place(group)
    decorative(group)

    def update(m: VGroup) -> None:
        place(m)
        m.set_opacity(0.85 * float(np.clip(strength(), 0, 1)))

    group.add_updater(update)
    return group


# ----------------------------------------------------------------------------
# 2D: the hydration race (scene 05)
# ----------------------------------------------------------------------------


class RaceLane(VGroup):
    """An ion in a lane with its hydration shell, drifting right at a speed ∝ its λ°.

    ``ion``: "Li" or "K". ``clock()`` is race time; ``shell()`` 0 … 1 fades the waters in. Bare radius is drawn
    ∝ Shannon radius (``px_per_pm``); bound waters sit at the Stokes (moving) radius, with a slow exchange."""

    def __init__(self, ion: str, clock: Callable[[], float], *, y: float, x0: float = -5.6, speed: float = 0.25,
                 px_per_pm: float = 0.0036, shell: Callable[[], float] = lambda: 1.0, n_waters: int = 6) -> None:
        super().__init__()
        self.ion, self.clock, self.x0, self.y, self.shell = ion, clock, x0, y, shell
        self.v = speed * cm.LAMBDA0[ion] / cm.LAMBDA0["Li"]
        self.r_bare = cm.RADIUS_PM[ion] * px_per_pm
        self.r_move = cm.stokes_radius_pm(ion) * px_per_pm
        color = {"Li": cfg.LITHIUM, "Na": cfg.SODIUM}.get(ion, cfg.POTASSIUM)
        self.core = bead(ORIGIN, color, self.r_bare)
        self.halo = Circle(radius=self.r_move + 0.15, stroke_color=cfg.WATER_O, stroke_width=2.2).set_opacity(0)
        self.halo.set_stroke(opacity=0.0)
        self.tight = 1.0 if ion == "Li" else 0.35
        self.waters = VGroup(*[water_glyph(ORIGIN, 0.0, 0.95) for _ in range(n_waters)])
        self.trail = Line([x0, y, 0], [x0, y, 0], stroke_color=color, stroke_width=5, stroke_opacity=0.45)
        self.add(self.trail, self.halo, self.waters, self.core)
        decorative(self.trail)
        self.n = n_waters
        self.add_updater(lambda m: m.refresh())
        self.refresh()

    def x(self) -> float:
        t = float(self.clock())
        return self.x0 + self.v * t

    def refresh(self) -> None:
        t = float(self.clock())
        c = np.array([self.x() + 0.03 * math.sin(5.1 * t), self.y + 0.04 * math.sin(3.7 * t + 1), 0.0])
        self.core.move_to(c)
        self.trail.put_start_and_end_on(np.array([self.x0, self.y, 0]), c + LEFT * 1e-3)
        s = float(np.clip(self.shell(), 0, 1))
        for k, w in enumerate(self.waters):
            a = 2 * math.pi * k / self.n + 0.25 * t * (1 if self.ion == "Li" else 2.2)
            # loosely held waters breathe in and out (exchange); tightly held ones stay put
            loose = (1 - self.tight) * (0.5 + 0.5 * math.sin(1.6 * t + 1.9 * k))
            r = self.r_bare + 0.2 + (self.r_move - self.r_bare) * 0.6 + 0.35 * loose
            d = np.array([math.cos(a), math.sin(a), 0.0])
            w.move_to(c + d * r)
            alpha = s * (1.0 - 0.75 * loose)
            for part in w.get_family():
                if isinstance(part, Circle):
                    part.set_fill(opacity=alpha)
            # oxygen toward the cation: oxygen at the inner side
            o, hs = w.oxygen, w.hydrogens
            o.move_to(c + d * r)
            for side, h in zip((-1, 1), hs):
                hd = rotate_vector(d, side * math.radians(52.25))
                h.move_to(c + d * r + hd * 0.19)


# ----------------------------------------------------------------------------
# 2D: the proton relay (scene 06)
# ----------------------------------------------------------------------------


class RelayChain(VGroup):
    """``cm.RELAY`` drawn at ``clock()``: oxygens, covalent O–H bonds (solid), hydrogen bonds (dashed), the
    positive charge as a green glow on the hydronium oxygen, and the hopping proton in salmon."""

    def __init__(self, clock: Callable[[], float], *, at=ORIGIN, unit: float = 1.0) -> None:
        super().__init__()
        R = cm.RELAY
        self.model, self.clock, self.unit = R, clock, unit
        span = R.spacing * R.hops
        self.origin = np.asarray(at, dtype=float) + np.array([-span / 2 * unit, 0.0, 0.0])
        self.glow = VGroup(*[Circle(radius=0.42 * unit * f, stroke_width=0, fill_color=cfg.HYDRONIUM,
                                    fill_opacity=o) for f, o in ((1.6, 0.08), (1.25, 0.14), (1.0, 0.22))])
        self.bonds = VGroup(*[Line(ORIGIN, RIGHT, stroke_color=cfg.WHITE, stroke_width=5) for _ in range(2 * R.waters + 1)])
        self.hbonds = VGroup(*[DashedLine(ORIGIN, RIGHT, stroke_color=cfg.MUTED, stroke_width=3, dash_length=0.08)
                               for _ in range(R.hops)])
        self.oxygens = VGroup(*[bead(ORIGIN, cfg.WATER_O, 0.27 * unit) for _ in range(R.waters)])
        self.hydrogens = VGroup(*[bead(ORIGIN, cfg.WATER_H, 0.14 * unit) for _ in range(2 * R.waters + 1)])
        self.plus = VGroup(Line(LEFT * 0.14, RIGHT * 0.14, stroke_width=7, color=cfg.HYDRONIUM),
                           Line(UP * 0.14, DOWN * 0.14, stroke_width=7, color=cfg.HYDRONIUM))
        self.flight = bead(ORIGIN, cfg.PROTON, 0.17 * unit, glow=1.0)
        self.add(self.glow, self.hbonds, self.bonds, self.oxygens, self.hydrogens, self.flight, self.plus)
        for m in self.get_family():
            m._is_decorative = True
        self.add_updater(lambda m: m.refresh())
        self.refresh()

    def p(self, xy) -> np.ndarray:
        return self.origin + np.array([xy[0], xy[1], 0.0]) * self.unit

    def hydrogen_points(self, clock: float) -> np.ndarray:
        return self.model.protons(clock)

    def refresh(self) -> None:
        R = self.model
        clock = float(np.clip(self.clock(), 0, R.hops))
        hs = self.hydrogen_points(clock)
        os_ = np.array([R.oxygen(k) for k in range(R.waters)])
        for o, q in zip(self.oxygens, os_):
            o.move_to(self.p(q))
        for h, q in zip(self.hydrogens, hs):
            h.move_to(self.p(q))
        hb = 0
        for b, q in zip(self.bonds, hs):
            d = np.linalg.norm(os_ - q, axis=1)
            k = int(np.argmin(d))
            if d[k] < R.oh * 1.35:
                b.put_start_and_end_on(self.p(os_[k]), self.p(q))
                b.set_stroke(opacity=1.0)
            else:
                b.put_start_and_end_on(self.p(q), self.p(q) + RIGHT * 1e-3)
                b.set_stroke(opacity=0.0)
        for k, line in enumerate(self.hbonds):
            q = hs[2 + 2 * k]                       # forward H of oxygen k
            tgt = os_[k + 1]
            src = os_[k]
            near_src = np.linalg.norm(q - src) < np.linalg.norm(q - tgt)
            a, b = (q, tgt) if near_src else (src, q)
            v = b - a
            if np.linalg.norm(v) > R.oh * 1.35:
                line.put_start_and_end_on(self.p(a + v / np.linalg.norm(v) * 0.16),
                                          self.p(b - v / np.linalg.norm(v) * 0.28))
                line.set_stroke(opacity=0.8)
            else:
                line.set_stroke(opacity=0.0)
        cx = R.charge_x(clock)
        spot = self.p([cx, 0.0])
        self.glow.move_to(spot)
        self.plus.move_to(spot + UP * 0.62 * self.unit)
        # the proton currently in flight
        k = min(int(math.floor(clock)), R.hops - 1)
        f = clock - k
        self.flight.move_to(self.p(hs[2 + 2 * k]))
        set_alpha(self.flight, float(np.clip(min(f, 1 - f) * 8, 0, 1)) if 0 < f < 1 else 0.0)

    def charge_point(self) -> np.ndarray:
        return self.p([self.model.charge_x(float(np.clip(self.clock(), 0, self.model.hops))), 0.0])


# ----------------------------------------------------------------------------
# 3D: a column of electrolyte (scenes 07, 08)
# ----------------------------------------------------------------------------


def column_stage(at=ORIGIN, *, zoom: float = 1.0, yaw: float = -0.55, pitch: float = 0.3, unit: float = 2.2,
                 ions: int = 14):
    """A box of solution between two end plates. Knobs ``length`` (cm) and ``area`` (cm²) are model values;
    the box is ``unit`` screen units per cm long and √area·unit on each side of its end face."""
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=18)
    L, A = Knob(cm.COLUMN.length), Knob(cm.COLUMN.area)
    ns = SimpleNamespace(stage=stage, length=L, area=A, unit=unit)

    def half() -> np.ndarray:
        s = math.sqrt(A()) * unit / 2
        return np.array([L() * unit / 2, s, s])

    def corner(sx, sy, sz):
        return lambda: half() * np.array([sx, sy, sz])

    faces = []
    for axis in range(3):
        for sgn in (-1, 1):
            if axis == 0:
                continue            # the end faces are the plates
            cs = []
            for a, b in ((-1, -1), (-1, 1), (1, 1), (1, -1)):
                v = [0, 0, 0]
                v[axis] = sgn
                others = [i for i in range(3) if i != axis]
                v[others[0]], v[others[1]] = a, b
                cs.append(corner(*v))
            faces.append(Face(lambda cs=cs: [c() for c in cs], cfg.LIQUID_CU, opacity=0.1, edge_opacity=0.55))
    plates, backing = [], []
    slab, slab_faces = prism([(-.06, -1), (.06, -1), (.06, 1), (-.06, 1)], 1)
    for sgn, color in ((-1, cfg.PLUS), (1, cfg.MINUS)):
        cs = [corner(sgn, a, b) for a, b in ((-1, -1), (-1, 1), (1, 1), (1, -1))]
        plate = Face(lambda cs=cs, sgn=sgn: [c() + np.array([.124 * sgn, 0, 0]) for c in cs],
                     color, opacity=.43, edge_opacity=.85)
        plate.bias = .12
        plates.append(plate)
        def slab_vertices(sgn=sgn):
            hx, hy, hz = half()
            return slab * np.array([1, hy, hz]) + np.array([(hx + .06) * sgn, 0, 0])

        backing.append(Solid(slab_vertices, slab_faces, "#546A7A", edge="#A6BBC9"))
    rng = np.random.default_rng(cfg.SEED + 7)
    unit_pos = rng.uniform(-0.85, 0.85, (ions, 3))
    signs = np.array([1, -1] * (ions // 2))

    drift = Knob(0.0)          # drive it to make the ions drift: cations +x (toward the − plate), anions −x

    def ion_pts(sign):
        def pts():
            p = jiggle(unit_pos[signs == sign], stage.clock, 0.05, 11 if sign > 0 else 12)
            p[:, 0] = (p[:, 0] + sign * drift() + 0.92) % 1.84 - 0.92
            return np.clip(p, -0.92, 0.92) * half()
        return pts

    cations = Dots(ion_pts(1), cfg.CATION, radius=0.12)
    anions = Dots(ion_pts(-1), cfg.ANION, radius=0.14)
    stage.add_body(*faces, *backing, *plates, cations, anions)
    ns.faces, ns.plates, ns.cations, ns.anions = faces, plates, cations, anions
    ns.half, ns.drift = half, drift

    def label(mob: Mobject, point, offset=ORIGIN) -> Tag:
        tag = Tag(mob, point, offset)
        tag.presence = 0.0
        stage.add_overlay(tag)
        return tag

    ns.label = label
    ns.r = lambda: cm.COLUMN.rho * L() / A()
    return stage, ns


def length_marker(ns, color: str = cfg.WHITE) -> list:
    """A dimension line under the box along its length (two Segments + a tag point)."""
    stage = ns.stage
    seg = Segment(lambda: ns.half() * np.array([-1, -1, 1]) + np.array([0, -0.28, 0]),
                  lambda: ns.half() * np.array([1, -1, 1]) + np.array([0, -0.28, 0]), color, width=3.5, opacity=0.9)
    stage.add_body(seg)
    return [seg]


# ----------------------------------------------------------------------------
# 3D: the conductivity probe (scene 09)
# ----------------------------------------------------------------------------


def probe_stage(at=ORIGIN, *, zoom: float = 1.0, yaw: float = 0.24, pitch: float = 0.22, liquid=cfg.GLASS,
                ions: int = 12):
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=20)
    radius, height = 1.25, 2.4
    base = np.array([0.0, -height / 2 - 0.3, 0.0])
    glass = Beaker(stage, base, radius=radius, height=height, level=0.78 * height, liquid_color=liquid)
    tip_y = base[1] + 0.45
    top = np.array([0.0, height / 2 + 1.0, 0.0])
    shaft_bottom = tip_y + .96
    body = Drum([0, (top[1] + shaft_bottom) / 2, 0], .27, (top[1] - shaft_bottom) / 2,
                "#3D535D", axis=(0, 1, 0), stripe="#8BA1A9", rim="#637C89")
    collar = Drum([0, top[1] - .12, 0], .33, .14, "#688187",
                  axis=(0, 1, 0), stripe="#A2B5BE", sectors=2)
    grip = Drum([0, top[1] - .59, 0], .32, .20, "#29434D",
                axis=(0, 1, 0), stripe="#3E626E", sectors=2)
    plates = [Block([sign * .205, tip_y + .48, .035], (.073, .93, .48),
                    cfg.PLATINUM, edge="#E4EFF3") for sign in (-1, 1)]
    sensor = Drum([.39, tip_y + .72, -.045], .048, .36, "#A18F68",
                  axis=(0, 1, 0), stripe="#CDC3A2", sectors=2)
    stage.add_body(body, collar, grip, *plates, sensor)
    rng = np.random.default_rng(cfg.SEED + 9)
    homes = glass.inside(disc_samples(ions, rng, avoid=((0.0, 0.0, 0.35),)))
    shown = Knob(1.0)
    cats = Dots(lambda: jiggle(homes[: int(round(ions / 2 * shown()))], stage.clock, 0.06, 1), cfg.CATION, radius=0.1)
    ans = Dots(lambda: jiggle(homes[ions // 2: ions // 2 + int(round(ions / 2 * shown()))], stage.clock, 0.06, 2),
               cfg.ANION, radius=0.12)
    stage.add_body(cats, ans)
    ns = SimpleNamespace(stage=stage, glass=glass, body=body, plates=plates, sensor=sensor, top=top, ions=shown,
                         cations=cats, anions=ans)

    def label(mob: Mobject, point, offset=ORIGIN) -> Tag:
        tag = Tag(mob, point, offset)
        tag.presence = 0.0
        stage.add_overlay(tag)
        return tag

    ns.label = label
    return stage, ns


class PolarPanel(VGroup):
    """Two plates and a few ions: under DC (``mode='dc'``) they pile onto the plates as ``cm.POLAR.pileup``
    grows; under AC they shuffle back and forth around home. ``clock()`` is seconds since the signal began."""

    def __init__(self, mode: str, clock: Callable[[], float], *, at=ORIGIN, w: float = 4.4, h: float = 2.2,
                 pairs: int = 5) -> None:
        super().__init__()
        self.mode, self.clock = mode, clock
        self.box = RoundedRectangle(width=w, height=h, corner_radius=0.14, stroke_color=cfg.MUTED, stroke_width=2.5,
                                    fill_color=cfg.PANEL, fill_opacity=0.85).move_to(at)
        c = self.box.get_center()
        self.left_plate = Rectangle(width=0.16, height=h - 0.3, stroke_width=0, fill_color=cfg.PLATINUM,
                                    fill_opacity=0.9).move_to(c + LEFT * (w / 2 - 0.3))
        self.right_plate = self.left_plate.copy().move_to(c + RIGHT * (w / 2 - 0.3))
        rng = np.random.default_rng(cfg.SEED + 13)
        self.homes = np.column_stack([rng.uniform(-w / 2 + 0.8, w / 2 - 0.8, 2 * pairs),
                                      rng.uniform(-h / 2 + 0.35, h / 2 - 0.35, 2 * pairs)])
        self.signs = np.array([1, -1] * pairs)
        self.ions = VGroup(*[ion_badge(int(s), 0.14) for s in self.signs])
        self.w = w
        self.add(self.box, self.left_plate, self.right_plate, self.ions)
        self.add_updater(lambda m: m.refresh())
        self.refresh()

    def refresh(self) -> None:
        t = float(self.clock())
        c = self.box.get_center()
        wall = self.w / 2 - 0.55
        for ion, home, s in zip(self.ions, self.homes, self.signs):
            if self.mode == "dc":
                f = cm.POLAR.pileup(t)
                # + plate on the left: anions gather there, cations at the right (−) plate
                target_x = -wall if s < 0 else wall
                x = home[0] + (target_x - home[0]) * f
            else:
                x = home[0] + 0.28 * s * math.sin(2 * math.pi * 0.9 * t)
            ion.move_to(c + np.array([x, home[1], 0.0]))


class LogLadder(VGroup):
    """A horizontal log10 axis in µS/cm with markers from ``cm.LADDER`` (powers of ten labelled)."""

    def __init__(self, *, at=ORIGIN, span: float = 12.6, lo: int = -2, hi: int = 5) -> None:
        super().__init__()
        self.lo, self.hi, self.span = lo, hi, span
        self.origin = np.asarray(at, dtype=float)
        base = Line(self.x(lo), self.x(hi), stroke_color=cfg.MUTED, stroke_width=3)
        ticks, labels = VGroup(), VGroup()
        for p in range(lo, hi + 1):
            ticks.add(Line(self.x(p), self.x(p) + UP * 0.22, stroke_color=cfg.MUTED, stroke_width=2.5))
            if p % 2 == 0 or p == hi:
                labels.add(eq(rf"10^{{{p}}}", cfg.FONT["tiny"], cfg.MUTED).next_to(self.x(p), DOWN, buff=0.16))
        unit = txt("µS/cm", cfg.FONT["tiny"], cfg.MUTED).next_to(self.x(hi), RIGHT, buff=0.25)
        self.add(base, ticks, labels, unit)
        self.ticks, self.labels = ticks, labels

    def x(self, power: float) -> np.ndarray:
        return self.origin + np.array([-self.span / 2 + (power - self.lo) / (self.hi - self.lo) * self.span, 0, 0])

    def point(self, kappa_us: float) -> np.ndarray:
        return self.x(math.log10(kappa_us))

    def marker(self, name: str, kappa_us: float, color: str, up: bool, note_text: str | None = None) -> VGroup:
        p = self.point(kappa_us)
        dot = Dot(p, radius=0.11, color=color)
        stem = Line(p, p + (UP if up else DOWN) * 0.75, stroke_color=color, stroke_width=3)
        tag = lines(*name.split("\n"), color=color, size=cfg.FONT["small"], buff=0.08)
        tag.next_to(stem, UP if up else DOWN, buff=0.1)
        group = VGroup(stem, dot, tag)
        if note_text:
            n = note(note_text).next_to(tag, UP if up else DOWN, buff=0.08)
            group.add(n)
        return group


# ----------------------------------------------------------------------------
# 3D: a litre cube (scene 10)
# ----------------------------------------------------------------------------


def litre_stage(at=ORIGIN, *, zoom: float = 1.0, yaw: float = 0.6, pitch: float = 0.42, side: float = 3.2):
    """A cube ``side`` screen units across (= 10 cm). ``ns.split`` 0 … 1 draws the 1 cm grid on the three
    visible faces; ``ns.pop`` lifts one corner cubic centimetre out of the cube."""
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=18)
    h = side / 2
    n = cm.CUBE.side_cm
    split, pop = Knob(0.0), Knob(0.0)
    corners = {(sx, sy, sz): np.array([sx, sy, sz]) * h for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)}
    faces = []
    for axis in range(3):
        for sgn in (-1, 1):
            others = [i for i in range(3) if i != axis]
            cs = []
            for a, b in ((-1, -1), (-1, 1), (1, 1), (1, -1)):
                v = [0, 0, 0]
                v[axis], v[others[0]], v[others[1]] = sgn, a, b
                cs.append(corners[tuple(v)])
            faces.append(Face(cs, cfg.LIQUID_CU, opacity=0.12, edge_opacity=0.9))
    grid = []
    step = side / n
    for k in range(1, n):
        s = -h + k * step
        for a, b in (  # front face z = +h, top face y = +h, right face x = +h
                (np.array([s, -h, h]), np.array([s, h, h])), (np.array([-h, s, h]), np.array([h, s, h])),
                (np.array([s, h, -h]), np.array([s, h, h])), (np.array([-h, h, s]), np.array([h, h, s])),
                (np.array([h, s, -h]), np.array([h, s, h])), (np.array([h, -h, s]), np.array([h, h, s]))):
            seg = Segment(a, b, cfg.WHITE, width=1.6, opacity=0.5)
            seg.presence = 0.0
            grid.append(seg)
    c0 = np.array([h - step / 2, h - step / 2, h - step / 2])

    def small_corner(sx, sy, sz):
        return lambda: c0 + np.array([sx, sy, sz]) * step / 2 + np.array([1.0, 1.0, 0.6]) * pop() * 1.2

    small = []
    for axis in range(3):
        for sgn in (-1, 1):
            others = [i for i in range(3) if i != axis]
            cs = []
            for a, b in ((-1, -1), (-1, 1), (1, 1), (1, -1)):
                v = [0, 0, 0]
                v[axis], v[others[0]], v[others[1]] = sgn, a, b
                cs.append(small_corner(*v))
            f = Face(lambda cs=cs: [c() for c in cs], cfg.MOLAR, opacity=0.45, edge_opacity=1.0)
            f.presence = 0.0
            small.append(f)
    stage.add_body(*faces, *grid, *small)
    ns = SimpleNamespace(stage=stage, faces=faces, grid=grid, small=small, split=split, pop=pop, h=h, step=step)

    def label(mob: Mobject, point, offset=ORIGIN) -> Tag:
        tag = Tag(mob, point, offset)
        tag.presence = 0.0
        stage.add_overlay(tag)
        return tag

    ns.label = label
    ns.small_centre = lambda: c0 + np.array([1.0, 1.0, 0.6]) * pop() * 1.2
    return stage, ns


# ----------------------------------------------------------------------------
# 2D: windows of ions (scenes 10, 11)
# ----------------------------------------------------------------------------


class IonWindow(VGroup):
    """A square window with ``pairs()`` jiggling ion pairs (seeded homes, the first n shown)."""

    def __init__(self, pairs: Callable[[], float], *, at=ORIGIN, side: float = 2.6, max_pairs: int = 16,
                 seed: int = 1, color: str = cfg.MUTED) -> None:
        super().__init__()
        self.pairs, self.t = pairs, 0.0
        self.box = Square(side, stroke_color=color, stroke_width=3, fill_color=cfg.PANEL, fill_opacity=0.85).move_to(at)
        rng = np.random.default_rng(cfg.SEED + seed)
        self.homes = rng.uniform(-side / 2 + 0.25, side / 2 - 0.25, (2 * max_pairs, 2))
        self.ions = VGroup(*[ion_badge(1 if i % 2 == 0 else -1, 0.13) for i in range(2 * max_pairs)])
        self.add(self.box, self.ions)
        self.add_updater(lambda m, dt: m.refresh(dt))
        self.refresh(0.0)

    def refresh(self, dt: float) -> None:
        self.t += dt
        k = int(round(self.pairs())) * 2
        c = self.box.get_center()
        for i, (ion, h) in enumerate(zip(self.ions, self.homes)):
            wob = 0.05 * np.array([math.sin(1.9 * self.t + i), math.cos(1.4 * self.t + 2 * i)])
            ion.move_to(c + np.array([*(h + wob), 0.0]))
            set_alpha(ion, 1.0 if i < k else 0.0)


class DilutionTank(VGroup):
    """A closed amount of KCl (``cm.PARADOX.drawn_pairs`` pairs) that spreads out as ``spread()`` goes 0 → 1:
    the tank widens tenfold in area while the dashed probe window stays put. Exactly ``pairs_after`` pairs end
    inside the window. ``atmosphere()`` (0 … 1) draws each ion's cloud of opposite charge."""

    def __init__(self, spread: Callable[[], float], *, at=ORIGIN, win: float = 1.9,
                 atmosphere: Callable[[], float] = lambda: 0.0) -> None:
        super().__init__()
        P = cm.PARADOX
        self.spread, self.atm = spread, atmosphere
        self.centre = np.asarray(at, dtype=float)
        self.win = win
        n = P.drawn_pairs
        rng = np.random.default_rng(cfg.SEED + 17)
        ratio = math.sqrt(P.dilution)
        self.small = np.array([win, win]) / 2
        self.big = np.array([win * ratio * 1.55, win * ratio / 1.55]) / 2
        start = rng.uniform(-1, 1, (2 * n, 2)) * (self.small - 0.16)
        # finals: exactly pairs_after pairs inside the window, every other ion clear of it
        every = n // P.pairs_after
        lim = self.big - 0.18
        finals = []
        for i in range(n):
            inside = i % every == 0 and i // every < P.pairs_after
            while True:
                if inside:
                    q = rng.uniform(-1, 1, 2) * (self.small - 0.45)
                    off = rng.normal(0, 1, 2)
                    r = q + off / np.linalg.norm(off) * 0.32
                    if np.all(np.abs(r) < self.small - 0.15):
                        break
                else:
                    q = rng.uniform(-1, 1, 2) * lim
                    off = rng.normal(0, 1, 2)
                    r = np.clip(q + off / np.linalg.norm(off) * 0.32, -lim, lim)
                    if not np.all(np.abs(q) < self.small + 0.2) and not np.all(np.abs(r) < self.small + 0.2):
                        break
            finals += [q, r]
        self.start, self.final = start, np.array(finals)
        self.tank = Rectangle(width=win, height=win, stroke_color=cfg.GLASS, stroke_width=3, fill_color=cfg.LIQUID_CU,
                              fill_opacity=0.12).move_to(at)
        self.rear = VGroup(*[VMobject(stroke_color="#5489A4", stroke_width=1.5,
                                      stroke_opacity=.65, fill_color="#214E70", fill_opacity=.56)
                              for _ in range(2)])
        self.window = DashedVMobject(Square(win, stroke_color=cfg.GOLD, stroke_width=3), num_dashes=28).move_to(at)
        self.clouds = VGroup(*[Circle(radius=0.36, stroke_width=0, fill_color=cfg.ANION if i % 2 == 0 else cfg.CATION,
                                      fill_opacity=0.0) for i in range(2 * n)])
        self.ions = VGroup(*[ion_badge(1 if i % 2 == 0 else -1, 0.12) for i in range(2 * n)])
        decorative(self.clouds)
        self.add(self.rear, self.tank, self.clouds, self.ions, self.window)
        self.t = 0.0
        self.add_updater(lambda m, dt: m.refresh(dt))
        self.refresh(0.0)

    def positions(self, s: float) -> np.ndarray:
        s = cm.ease(s)
        return self.start + (self.final - self.start) * s

    def refresh(self, dt: float) -> None:
        self.t += dt
        s = float(np.clip(self.spread(), 0, 1))
        half = self.small + (self.big - self.small) * cm.ease(s)
        self.tank.stretch_to_fit_width(2 * half[0]).stretch_to_fit_height(2 * half[1]).move_to(self.centre)
        depth = LEFT * .26 + UP * .21
        top_left, top_right = self.tank.get_corner(UL), self.tank.get_corner(UR)
        bottom_left = self.tank.get_corner(DL)
        _poly(self.rear[0], np.array([top_left, top_right, top_right + depth, top_left + depth]))
        _poly(self.rear[1], np.array([bottom_left, top_left, top_left + depth, bottom_left + depth]))
        p = self.positions(s)
        a = float(np.clip(self.atm(), 0, 1))
        for i, (ion, cloud, q) in enumerate(zip(self.ions, self.clouds, p)):
            wob = 0.04 * np.array([math.sin(2.1 * self.t + i), math.cos(1.7 * self.t + 3 * i)])
            spot = self.centre + np.array([*(q + wob), 0.0])
            ion.move_to(spot)
            cloud.move_to(spot)
            cloud.set_fill(opacity=a * (0.30 - 0.22 * cm.ease(s)))
            cloud.set(width=0.72 + 0.5 * cm.ease(s))

    def inside_count(self, s: float = 1.0) -> int:
        p = self.positions(s)
        return int(np.sum(np.all(np.abs(p) < self.small, axis=1)))


# ----------------------------------------------------------------------------
# 2D: a population of acid molecules (scenes 12, 15)
# ----------------------------------------------------------------------------


class PopulationGrid(VGroup):
    """``total`` molecules on a grid; ``ionised()`` of them are drawn split into H₃O⁺ (green) + anion (purple).

    Which molecules are split changes slowly (``churn`` per second), but the count is always ``ionised()``:
    ions keep pairing back up while others split. ``strong=True`` draws every molecule split (HCl)."""

    def __init__(self, ionised: Callable[[], float], *, at=ORIGIN, total: int = 200, cols: int = 20,
                 gap: float = 0.3, strong: bool = False, churn: float = 0.6, seed: int = 4,
                 anion: str = cfg.ACETATE) -> None:
        super().__init__()
        self.ionised, self.total, self.strong, self.churn = ionised, total, strong, churn
        rows = math.ceil(total / cols)
        self.cells = np.array([[(c - (cols - 1) / 2) * gap, ((rows - 1) / 2 - r) * gap] for r in range(rows)
                               for c in range(cols)][:total])
        self.anchor = Dot(np.asarray(at, dtype=float), radius=0.001, fill_opacity=0.0, stroke_width=0)
        self.gap = gap
        rng = np.random.default_rng(cfg.SEED + seed)
        self.order = rng.permutation(total)
        self.phase = 0.0
        self.whole = VGroup(*[Dot(radius=gap * 0.3, color=cfg.NEUTRAL) for _ in range(total)])
        self.plus = VGroup(*[Dot(radius=gap * 0.27, color=cfg.HYDRONIUM) for _ in range(total)])
        self.minus = VGroup(*[Dot(radius=gap * 0.27, color=anion) for _ in range(total)])
        self.add(self.anchor, self.whole, self.plus, self.minus)
        for m in self.get_family():
            m._is_decorative = True
        self.add_updater(lambda m, dt: m.refresh(dt))
        self.refresh(0.0)

    def split_set(self) -> np.ndarray:
        k = self.total if self.strong else int(round(self.ionised()))
        start = int(self.phase) % self.total
        idx = np.roll(self.order, -start)[:k]
        return idx

    def refresh(self, dt: float) -> None:
        self.phase += dt * self.churn
        split = np.zeros(self.total, dtype=bool)
        split[self.split_set()] = True
        centre = self.anchor.get_center()
        for i in range(self.total):
            p = centre + np.array([*self.cells[i], 0.0])
            self.whole[i].move_to(p).set_opacity(0.0 if split[i] else 0.6)
            off = np.array([self.gap * 0.24, self.gap * 0.1, 0.0])
            self.plus[i].move_to(p - off).set_opacity(1.0 if split[i] else 0.0)
            self.minus[i].move_to(p + off).set_opacity(1.0 if split[i] else 0.0)

    def shown_ionised(self) -> int:
        return int(sum(1 for d in self.plus if d.get_fill_opacity() > 0.5))


# ----------------------------------------------------------------------------
# 2D: molar conductivity against √c (scene 13)
# ----------------------------------------------------------------------------


class DilutionPlot(VGroup):
    """Λm (S cm² mol⁻¹) against √c ((mol/L)^½) from ``cm.CURVES``: HCl's line and acetic acid's curve."""

    def __init__(self, *, at=ORIGIN, x_length: float = 8.6, y_length: float = 5.0) -> None:
        super().__init__()
        C = cm.CURVES
        self.model = C
        self.axes = plot_axes((0, C.x_max * 1.12, 0.025), (0, 470, 100), x_length=x_length, y_length=y_length, at=at,
                              x_label=r"\sqrt{c}", y_label=r"\Lambda_m", x_color=cfg.MUTED, y_color=cfg.MOLAR,
                              x_ticks=(0.05, 0.1), y_ticks=(100, 200, 300, 400))
        self.add(self.axes)

    def point(self, root_c: float, value: float) -> np.ndarray:
        return self.axes.c2p(root_c, value)

    def hcl_curve(self, x_from: float = 0.012, x_to: float | None = None) -> VGroup:
        return curve_on(self.axes, self.model.hcl, x_from, x_to or self.model.x_max, cfg.CYAN, width=6, samples=40)

    def extrapolation(self, x_from: float = 0.012) -> DashedLine:
        return DashedLine(self.point(x_from, self.model.hcl(x_from)), self.point(0, self.model.hcl(0)),
                          stroke_color=cfg.CYAN, stroke_width=5, dash_length=0.12)

    def acetic_curve(self, x_from: float = 0.0006) -> VGroup:
        return curve_on(self.axes, self.model.acetic, x_from, self.model.x_max, cfg.ORANGE, width=6, samples=260)


# ----------------------------------------------------------------------------
# 2D: Kohlrausch tiles (scene 14)
# ----------------------------------------------------------------------------

TILE_UNIT = 0.0175          # screen units per S cm² mol⁻¹
ION_NAME = {"H": "H⁺", "Na": "Na⁺", "K": "K⁺", "Cl": "Cl⁻", "Ac": "CH₃COO⁻", "Ca": "Ca²⁺", "OH": "OH⁻",
            "Li": "Li⁺"}
ION_COLOR = {"H": cfg.HYDRONIUM, "Na": cfg.SODIUM, "K": cfg.POTASSIUM, "Ca": cfg.CALCIUM, "Li": cfg.LITHIUM,
             "Cl": cfg.CHLORIDE, "Ac": cfg.ACETATE, "OH": cfg.HYDROXIDE}


ION_TEX = {"H": "H^{+}", "Na": "Na^{+}", "K": "K^{+}", "Cl": "Cl^{-}", "Ac": "CH_3COO^{-}", "Ca": "Ca^{2+}",
           "OH": "OH^{-}", "Li": "Li^{+}"}


def ion_tile(ion: str, height: float = 0.8) -> VGroup:
    """A tile whose width is the ion's limiting molar conductivity λ° (``TILE_UNIT`` per S cm²/mol)."""
    w = cm.LAMBDA0[ion] * TILE_UNIT
    color = ION_COLOR[ion]
    box = RoundedRectangle(width=w, height=height, corner_radius=0.08, stroke_color=color, stroke_width=3,
                           fill_color=color, fill_opacity=0.55)
    name = chem(ION_TEX[ion], cfg.FONT["small"], cfg.WHITE)
    if name.width > w - 0.12:
        name = chem(ION_TEX[ion], cfg.FONT["tiny"], cfg.WHITE)
    if name.width > w - 0.08:
        name.next_to(box, UP, buff=0.08)
    else:
        name.move_to(box)
    group = VGroup(box, name)
    group.box, group.name, group.ion = box, name, ion
    return group


__all__ = [name for name in dir() if not name.startswith("_")] + ["cfg", "pm", "cm", "mu", "rd", "np",
                                                                     "SimpleNamespace", "math", "_Digits"]
