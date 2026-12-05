"""Spacetime props: the clock lattice, spacetime diagrams, figures, and the black hole of the opening.

Everything here is computed from ``utils.physics_models``:

* ``ClockLattice`` — the film's hero: a 3D lattice of rulers whose nodes are
  clocks. Each node is coloured, and ticks, at the exact static clock rate
  √(1 − r_s/r) of its undisplaced position (cyan far away, purple deep down).
  The inward pull of the lattice lines is a schematic picture of "rulers and
  clocks disagree near mass", not an embedding; the narration and README say so.

* ``LensedHole`` — the film's black hole. A thin accretion disk seen through
  Schwarzschild light bending (Beloborodov's approximation, primary image),
  coloured by g⁴ × emissivity with Keplerian Doppler beaming, around a shadow
  of exactly the critical impact parameter (3√3/2) r_s and a thin photon ring.
  Its far side is lifted over the top of the shadow by gravity, as in real
  ray-traced images. A sketch, not a full GR ray tracer (the README says so).
* ``Starfield`` — background stars, optionally lensed by a ``LensedHole``
  with the weak-field point-lens equation (two images per star).
* ``polar_well`` — a live polar wireframe (the rubber-sheet analogy, flagged as one).
* ``FacingRing`` — a glowing ring that always faces the viewer (a photon ring
  or a horizon rim on a turning stage).
* 2D figures: ``clock_face``, ``astronaut``, ``person``, ``apple``, ``earth_globe``,
  ``elevator``, ``accelerometer``, ``light_clock_frame``, spacetime-diagram helpers.
"""

from __future__ import annotations

from manim_scenes.common import *  # noqa: F401,F403
from manim_scenes.celestial import TexturedGlobe, globe_sprite
from manim_scenes.stage3d import Body, _LiveMixin, _segments_as_points

# Hot gas, dim to bright: deep ember -> amber -> gold -> white.
HOT_RAMP = ["#4A1606", "#7A260A", "#B23A0C", "#E06416", cfg.AMBER, cfg.GOLD, "#FFE9B0", cfg.WHITE]


def _circle_points(centres: np.ndarray, radii: np.ndarray, template: np.ndarray) -> np.ndarray:
    if len(centres) == 0:
        return np.zeros((0, 3))
    pts = template[None, :, :] * radii[:, None, None] + centres[:, None, :]
    pts[:, :, 2] = 0
    return pts.reshape(-1, 3)


_TEMPLATE = Circle(radius=1.0, num_components=6).points.copy()
_UNIT12 = Circle(radius=1.0, num_components=12).points.copy()


# ----------------------------------------------------------------------------
# The hero: a lensed accretion disk around a shadow
# ----------------------------------------------------------------------------


class LensedHole(_LiveMixin, VGroup):
    """A black hole as a distant camera sees it (see the module docstring).

    Tween ``zoom`` (screen units per r_s), ``inclination`` (radians from face-on),
    ``presence`` (overall fade), ``disk`` (disk brightness, 0 hides it) or the
    position (``glide``) with Param animations: ``hole.tween("inclination", 1.2)``.
    ``speed`` sets how fast the gas orbits; ``spin_sense`` flips which side
    approaches us (and so which side is Doppler-brightened)."""

    def __init__(self, at=ORIGIN, *, scale: float = 0.42, inclination: float = 1.38, r_in: float = pm.ISCO,
                 r_out: float = 10.0, rings: int = 42, samples: int = 240, speed: float = 1.0,
                 presence: float = 1.0, disk: float = 1.0, ramp: Sequence[str] = HOT_RAMP,
                 spin_sense: float = 1.0, seed: int = cfg.SEED) -> None:
        super().__init__()
        self.anchor = Dot(np.asarray(at, dtype=float), radius=0.001, fill_opacity=0, stroke_width=0)
        # Never self.scale (Mobject.scale) or self.width (Mobject.width): name the zoom explicitly.
        self.zoom, self.inclination, self.presence, self.disk = float(scale), float(inclination), float(presence), float(disk)
        self.speed, self.spin_sense, self.clock = float(speed), float(spin_sense), 0.0
        r = np.geomspace(r_in, r_out, rings)
        # Denser sampling behind the hole (φ ≈ π/2), where lensing stretches the far side into an arc.
        u = np.linspace(-1, 1, samples + 1)
        phi = np.pi / 2 + np.pi * np.sign(u) * np.abs(u) ** 1.35
        self.R, self.PHI = np.meshgrid(r, phi, indexing="ij")
        self.dr = np.gradient(r)[:, None]
        rng = np.random.default_rng(seed)
        # Gas texture: two smooth spiral patterns plus faint per-ring flicker, all orbiting at Keplerian rates.
        self.arm_phase = 2.6 * np.log(r)[:, None] + 0.35 * rng.normal(size=(rings, 1))
        self.omega = 5.0 * pm.keplerian_omega(r)[:, None] / pm.keplerian_omega(np.array([r_in]))[0]
        self.ramp = [mu.mix(ramp[int(np.floor(x))], ramp[min(int(np.floor(x)) + 1, len(ramp) - 1)], x % 1)
                     for x in np.linspace(0, len(ramp) - 1, 26)]
        self.edges = np.geomspace(0.025, 0.82, len(self.ramp) - 1)
        self.alphas = np.linspace(0.4, 1.0, len(self.ramp))
        # Layers, back to front: a soft dark surround, the shadow, the photon ring, the disk.
        self.surround = VGroup(*[Circle(radius=1.0, stroke_width=0, fill_color=cfg.VOID, fill_opacity=0.0)
                                 for _ in range(4)])
        self.shadow = Circle(radius=1.0, stroke_width=0, fill_color=cfg.VOID, fill_opacity=1.0, num_components=12)
        self.ring_glow = VGroup(*[Circle(radius=1.0, stroke_color=c, stroke_width=w, stroke_opacity=o, fill_opacity=0,
                                         num_components=12)
                                  for c, w, o in ((cfg.GOLD, 26, 0.06), (cfg.GOLD, 12, 0.14), ("#FFE9B0", 4, 0.9),
                                                  (cfg.AMBER, 3, 0.5))])
        self.glows = [VMobject(stroke_color=c, stroke_width=1, fill_opacity=0) for c in self.ramp[-4:]]
        self.bins = [VMobject(stroke_color=c, stroke_width=1, fill_opacity=0) for c in self.ramp]
        self.add(self.anchor, self.surround, self.shadow, self.ring_glow, *self.glows, *self.bins)
        self.refresh()
        self.add_updater(lambda m, dt: m._advance(dt))

    # --- tweens -------------------------------------------------------------------------------

    def tween(self, name: str, value: float, **kwargs) -> Param:
        return Param(self, lambda: getattr(self, name), lambda v: setattr(self, name, v), value, **kwargs)

    def glide(self, point, **kwargs) -> Param:
        return Param(self, self.anchor.get_center, self.anchor.move_to, np.asarray(point, dtype=float),
                     mode="vector", **kwargs)

    def centre(self) -> np.ndarray:
        return self.anchor.get_center()

    def shadow_radius(self) -> float:
        return pm.SHADOW_RADIUS * self.zoom

    # --- per frame ----------------------------------------------------------------------------

    def _advance(self, dt: float) -> None:
        if not self._live:
            return
        self.clock += dt * self.speed
        self.refresh()

    def refresh(self) -> "LensedHole":
        c = self.anchor.get_center()
        p = float(np.clip(self.presence, 0, 1))
        s = self.zoom
        unit = _UNIT12
        for k, layer in enumerate(self.surround):
            layer.points = unit * pm.SHADOW_RADIUS * s * (1.25 + 0.35 * k) + c
            layer.set_fill(opacity=0.12 * p)
        self.shadow.points = unit * pm.SHADOW_RADIUS * s + c
        self.shadow.set_fill(opacity=p)
        for layer, (w, o, k) in zip(self.ring_glow, ((26, 0.06, 1.012), (12, 0.14, 1.012), (3.5, 0.9, 1.012),
                                                     (3.0, 0.45 * self.disk, 1.07))):
            layer.points = unit * pm.SHADOW_RADIUS * s * k + c
            layer.set_stroke(width=w * min(1.0, s / 0.42) ** 0.5, opacity=o * p)
        bright = p * self.disk
        if bright <= 0.004:
            for m in (*self.glows, *self.bins):
                m.points = np.zeros((0, 3))
            return self
        X, Y, I, _ = pm.disk_image(self.R, self.PHI, self.inclination, self.spin_sense)
        swirl = self.PHI - self.spin_sense * self.omega * self.clock
        texture = (0.76 + 0.16 * np.sin(3 * swirl + self.arm_phase)
                   + 0.08 * np.sin(7 * swirl - 1.7 * self.arm_phase + 0.8))
        B = I * texture
        B = B / max(float(np.percentile(B, 98.5)), 1e-12)
        P = np.stack([c[0] + s * X, c[1] + s * Y, np.zeros_like(X)], axis=-1)
        a, b = P[:, :-1].reshape(-1, 3), P[:, 1:].reshape(-1, 3)
        val = ((B[:, :-1] + B[:, 1:]) / 2).reshape(-1)
        width = np.repeat((self.dr * s / 0.01 * 1.5), self.PHI.shape[1] - 1, axis=1).reshape(-1)
        which = np.searchsorted(self.edges, val)
        for k, line in enumerate(self.bins):
            mask = which == k
            if mask.any():
                pair = np.empty((2 * int(mask.sum()), 3))
                pair[0::2], pair[1::2] = a[mask], b[mask]
                line.points = _segments_as_points(pair)
                line.set_stroke(width=float(np.median(width[mask])), opacity=self.alphas[k] * bright)
            else:
                line.points = np.zeros((0, 3))
        for glow, line in zip(self.glows, self.bins[-4:]):
            glow.points = line.points.copy()
            glow.set_stroke(width=line.stroke_width * 2.4, opacity=0.10 * bright)
        return self


# ----------------------------------------------------------------------------
# Background stars (optionally lensed)
# ----------------------------------------------------------------------------


class Starfield(_LiveMixin, VGroup):
    """Faint twinkling stars over the whole frame.

    With ``lens`` (a ``LensedHole``), every star is drawn at its two point-lens
    images around the hole, with Einstein radius ``einstein`` × the shadow
    radius; images inside the shadow are hidden. ``drift`` slides the sky
    sideways (units per second) so the lensing visibly changes."""

    def __init__(self, count: int = 190, *, seed: int = cfg.SEED, lens: LensedHole | None = None,
                 einstein: float = 1.6, drift: float = 0.0, presence: float = 1.0, width: float = 19.0,
                 height: float = 11.0) -> None:
        super().__init__()
        rng = np.random.default_rng(seed)
        self.base = np.column_stack([rng.uniform(-width / 2, width / 2, count), rng.uniform(-height / 2, height / 2, count),
                                     np.zeros(count)])
        self.size = 0.012 + 0.03 * rng.power(3.0, count)
        self.phase = rng.uniform(0, 2 * np.pi, count)
        self.sky_w, self.sky_h, self.lens, self.einstein, self.drift = width, height, lens, einstein, drift
        self.presence, self.clock = float(presence), 0.0
        self.glow = VMobject(stroke_width=0, fill_color=cfg.CYAN, fill_opacity=0.12)
        self.core = VMobject(stroke_width=0, fill_color=cfg.WHITE, fill_opacity=0.85)
        self.add(self.glow, self.core)
        self.refresh()
        self.add_updater(lambda m, dt: m._advance(dt))

    def tween(self, name: str, value: float, **kwargs) -> Param:
        return Param(self, lambda: getattr(self, name), lambda v: setattr(self, name, v), value, **kwargs)

    def _advance(self, dt: float) -> None:
        if self._live:
            self.clock += dt
            self.refresh()

    def refresh(self) -> "Starfield":
        pos = self.base.copy()
        pos[:, 0] = (pos[:, 0] + self.drift * self.clock + self.sky_w / 2) % self.sky_w - self.sky_w / 2
        size = self.size * (0.8 + 0.2 * np.sin(1.7 * self.clock + self.phase))
        if self.lens is not None and self.lens.presence > 0.05:
            c = self.lens.centre()
            theta_e = self.einstein * self.lens.shadow_radius()
            rel = pos - c
            beta = np.linalg.norm(rel[:, :2], axis=1) + 1e-6
            unit = rel / beta[:, None]
            plus, minus = pm.point_lens(beta, theta_e)
            u = beta / theta_e
            mu_base = (u * u + 2) / (2 * u * np.sqrt(u * u + 4))
            mu_p, mu_m = mu_base + 0.5, mu_base - 0.5
            img = np.vstack([c + unit * plus[:, None], c + unit * minus[:, None]])
            mag = np.concatenate([np.clip(mu_p, 0, 4), np.clip(mu_m, 0, 4)])
            rad = np.concatenate([size, size]) * np.sqrt(np.maximum(mag, 0.05))
            visible = np.linalg.norm((img - c)[:, :2], axis=1) > self.lens.shadow_radius() * 1.04
            mix = self.lens.presence
            pos = np.vstack([pos * (1 - mix) + img[:len(pos)] * mix, img[len(pos):]])
            rad = np.where(visible, rad, 0.0)
            rad[len(size):] *= mix
            size = rad
        size = size * self.presence
        keep = size > 0.004
        self.core.points = _circle_points(pos[keep], size[keep], _TEMPLATE)
        self.glow.points = _circle_points(pos[keep], size[keep] * 2.4, _TEMPLATE)
        self.core.set_fill(opacity=0.85 * min(self.presence, 1))
        self.glow.set_fill(opacity=0.07 * min(self.presence, 1))
        return self


# ----------------------------------------------------------------------------
# Stage bodies: facing rings, light cones, wells, swirls
# ----------------------------------------------------------------------------


class FacingRing(Body):
    """A glowing ring around a 3D point that always faces the viewer (radius follows perspective)."""

    def __init__(self, centre, radius, color: str = cfg.GOLD, *, width: float = 4.0, glow: bool = True,
                 bias: float = 0.0) -> None:
        super().__init__()
        self.centre, self.radius, self.bias = centre, radius, bias
        self.layers = []
        spread = ((width * 6, 0.07), (width * 2.6, 0.16)) if glow else ()
        for w, o in (*spread, (width, 1.0)):
            self.layers.append((VMobject(stroke_color=color, stroke_width=w, fill_opacity=0), o))
        self.mob = VGroup(*[m for m, _ in self.layers])

    def place(self, stage: Stage, R: np.ndarray, visibility: float) -> None:
        screen, size, depth = stage.project(np.asarray(self.centre() if callable(self.centre) else self.centre,
                                                       dtype=float)[None, :], R)
        r = float(self.radius() if callable(self.radius) else self.radius) * size[0]
        self.depth_key = float(depth[0])
        pts = _TEMPLATE * r + screen[0]
        for m, o in self.layers:
            m.points = pts.copy()
            m.set_stroke(opacity=o * visibility)


def dark_sphere(stage: Stage, centre, radius: float, *, rim: str = cfg.HORIZON, glow: float = 1.0,
                ring: str | None = None) -> SimpleNamespace:
    """A black hole on a 3D stage: a void sphere, a soft horizon glow and a viewer-facing rim.

    ``ring`` adds a golden photon ring at 1.5× the radius (the photon sphere). Tween
    ``.ball.radius`` to grow or shrink it; the rim and ring follow."""
    ball = Ball(centre, radius, "#0A0F1C")
    halo = Halo(ball, rim, reach=1.8, peak=0.16 * glow)
    rim_ring = FacingRing(centre, lambda: ball.radius, rim, width=3.0, bias=1e-3)
    bodies = [halo, ball, rim_ring]
    photon = None
    if ring:
        photon = FacingRing(centre, lambda: 1.5 * ball.radius, ring, width=2.6)
        bodies.append(photon)
    stage.add_body(*bodies)
    return SimpleNamespace(ball=ball, halo=halo, rim=rim_ring, photon=photon, bodies=bodies)


def polar_well(stage: Stage, depth: Callable[[np.ndarray], np.ndarray], *, r_min: float = 0.3, r_max: float = 6.0,
               rings: int = 20, spokes: int = 48, color: str = cfg.SPACETIME, y0: float = 0.0, centre=(0.0, 0.0),
               heat_depth: float | None = None, width: float = 2.0, opacity: float = 0.8, glow: bool = True,
               geometric: bool = True, hot: str = cfg.WHITE) -> Mesh:
    """A live polar wireframe with height ``y0 + depth(r)`` (depth may read Knobs, so it can animate).

    Rings run every radius, spokes every angle; lines heat toward ``hot`` as the well deepens."""
    r = np.geomspace(r_min, r_max, rings) if geometric else np.linspace(r_min, r_max, rings)
    a = np.linspace(0, 2 * np.pi, spokes + 1)
    Rg, A = np.meshgrid(r, a, indexing="ij")
    X = centre[0] + Rg * np.cos(A)
    Z = centre[1] + Rg * np.sin(A)
    cache: dict[str, np.ndarray] = {}

    def grid() -> np.ndarray:
        H = np.asarray(depth(Rg), dtype=float)
        cache["h"] = H
        return np.stack([X, y0 + H, Z], axis=-1)

    def heat() -> np.ndarray:
        H = cache.get("h", np.zeros_like(Rg))
        scale = heat_depth or max(float(np.ptp(H)), 1e-6)
        return np.clip((H.max() - H) / scale, 0, 1) ** 1.4

    mesh = Mesh(grid, color, heat=heat, hot=hot, width=width, opacity=opacity, glow=glow)
    mesh.R = Rg
    stage.add_body(mesh)
    return mesh


def sphere_mesh(stage: Stage, centre, radius, color: str, *, lat: int = 12, lon: int = 24, heat=None,
                hot: str = cfg.WHITE, width: float = 2.0, opacity: float = 0.75, squash: Callable | None = None,
                spin: Callable[[], float] | None = None) -> Mesh:
    """A wireframe sphere (or, with ``squash(theta) -> r``, any surface of revolution about the y axis)."""
    th = np.linspace(0.02, np.pi - 0.02, lat)
    ph = np.linspace(0, 2 * np.pi, lon + 1)
    TH, PH = np.meshgrid(th, ph, indexing="ij")

    def grid() -> np.ndarray:
        c = np.asarray(centre() if callable(centre) else centre, dtype=float)
        rr = squash(TH) if squash is not None else float(radius() if callable(radius) else radius)
        turn = float(spin()) if spin is not None else 0.0
        return np.stack([c[0] + rr * np.sin(TH) * np.cos(PH + turn), c[1] + rr * np.cos(TH),
                         c[2] + rr * np.sin(TH) * np.sin(PH + turn)], axis=-1)

    mesh = Mesh(grid, color, heat=heat, hot=hot, width=width, opacity=opacity)
    stage.add_body(mesh)
    return mesh


def disk_swirl(stage: Stage, clock: Knob, *, centre=(0.0, 0.0, 0.0), r_in: float = 1.0, r_out: float = 3.4,
               count: int = 420, normal=(0.0, 1.0, 0.0), seed: int = cfg.SEED, speed: float = 1.0,
               thickness: float = 0.04, inflow: float = 0.0, bands: int = 4, radius: float = 0.035) -> list[GlowDots]:
    """An accretion disk as glowing gas in Keplerian orbit (Ω ∝ r^-3/2), hottest and whitest inside.

    ``inflow`` makes every parcel creep inward and recycle at the outer edge (accretion)."""
    rng = np.random.default_rng(seed)
    u = rng.uniform(0, 1, count)
    r0 = r_in * (r_out / r_in) ** u
    a0 = rng.uniform(0, 2 * np.pi, count)
    h = rng.normal(0, thickness, count)
    frame = mu.frame_from_axis(normal)
    centre = np.asarray(centre, dtype=float)
    colors = HOT_RAMP[-bands:][::-1]
    edges = np.linspace(0, 1, bands + 1)
    bodies = []

    def positions() -> np.ndarray:
        t = clock.value
        frac = (u - inflow * t * 0.05) % 1.0 if inflow else u
        r = r_in * (r_out / r_in) ** frac
        omega = speed * (r_in / r) ** 1.5
        ang = a0 + omega * t
        local = np.column_stack([r * np.cos(ang), r * np.sin(ang), h])
        return centre + local @ frame.T, frac

    cache: dict[str, object] = {}

    def make(lo: float, hi: float) -> Callable[[], np.ndarray]:
        def pts() -> np.ndarray:
            if cache.get("t") != clock.value:
                cache["p"], cache["f"] = positions()
                cache["t"] = clock.value
            p, f = cache["p"], cache["f"]
            return p[(f >= lo) & (f < hi)]
        return pts

    for k in range(bands):
        body = GlowDots(make(edges[k], edges[k + 1]), colors[k], radius=radius * (1.15 - 0.1 * k), reach=2.6)
        bodies.append(body)
        stage.add_body(body)
    return bodies


def galaxy_points(count: int, seed: int, *, arms: int = 2, radius: float = 3.0, twist: float = 2.6) -> np.ndarray:
    """A two-armed log-spiral of stars in the x-z plane (with a central bulge)."""
    rng = np.random.default_rng(seed)
    r = radius * rng.uniform(0.05, 1.0, count) ** 0.7
    arm = rng.integers(0, arms, count)
    ang = arm * 2 * np.pi / arms + twist * np.log1p(3 * r / radius) + rng.normal(0, 0.28, count)
    y = rng.normal(0, 0.06, count) * (1 + 2 * np.exp(-r))
    return np.column_stack([r * np.cos(ang), y, r * np.sin(ang)])


def spin_y(points: np.ndarray, angle: np.ndarray | float) -> np.ndarray:
    """Rotate points about the y axis by ``angle`` (scalar or one per point: differential rotation)."""
    c, s = np.cos(angle), np.sin(angle)
    x, z = points[:, 0], points[:, 2]
    return np.column_stack([c * x + s * z, points[:, 1], -s * x + c * z])


# ----------------------------------------------------------------------------
# 2D figures
# ----------------------------------------------------------------------------


def clock_face(centre, radius: float, color: str, angle: Callable[[], float], *, label: str | None = None,
               label_color: str | None = None) -> VGroup:
    """A glowing clock whose hand points at ``angle()`` (radians, clockwise from twelve)."""
    centre = np.asarray(centre, dtype=float)
    back = Circle(radius=radius, stroke_width=0, fill_color=cfg.PANEL, fill_opacity=0.92).move_to(centre)
    glow = Circle(radius=radius, stroke_color=color, stroke_width=18, stroke_opacity=0.15, fill_opacity=0).move_to(centre)
    ring = Circle(radius=radius, stroke_color=color, stroke_width=6, fill_opacity=0).move_to(centre)
    ticks = VGroup()
    for k in range(12):
        a = 2 * np.pi * k / 12
        d = np.array([np.sin(a), np.cos(a), 0.0])
        inner = 0.78 if k % 3 == 0 else 0.86
        ticks.add(Line(centre + d * radius * inner, centre + d * radius * 0.95, stroke_color=color,
                       stroke_width=5 if k % 3 == 0 else 3))
    hand = Line(centre, centre + UP * radius * 0.72, stroke_color=cfg.WHITE, stroke_width=7)
    hub = Circle(radius=radius * 0.07, stroke_width=0, fill_color=color, fill_opacity=1).move_to(centre)

    def turn(m):
        # Follow the hub and ring, so the clock can move or scale while it ticks.
        a = float(angle())
        c, r = hub.get_center(), ring.width / 2
        m.put_start_and_end_on(c, c + r * 0.72 * np.array([np.sin(a), np.cos(a), 0.0]))

    turn(hand)
    hand.add_updater(turn)
    group = VGroup(glow, back, ring, ticks, hand, hub)
    group.keep_in_frame = True
    if label:
        tag = txt(label, cfg.FONT["small"], label_color or color).next_to(back, DOWN, buff=0.22)
        group.add(tag)
        group.tag = tag
    group.hand, group.ring = hand, ring
    return group


def astronaut(height: float = 1.6, suit: str = cfg.WHITE, visor: str = cfg.GOLD) -> VGroup:
    """A small stylised astronaut (helmet with a gold visor, suit, backpack, limbs), centred at the origin."""
    dark = mu.shade(suit, 0.62)
    pack = RoundedRectangle(width=0.56, height=0.62, corner_radius=0.1, stroke_width=0, fill_color=dark,
                            fill_opacity=1).shift(UP * 0.05 + LEFT * 0.06)
    torso = RoundedRectangle(width=0.5, height=0.62, corner_radius=0.16, stroke_color=dark, stroke_width=2,
                             fill_color=suit, fill_opacity=1).shift(UP * 0.02)
    helmet = Circle(radius=0.25, stroke_color=dark, stroke_width=2, fill_color=suit, fill_opacity=1).shift(UP * 0.52)
    face = Ellipse(width=0.32, height=0.22, stroke_width=0, fill_color=visor, fill_opacity=1).shift(UP * 0.54 + RIGHT * 0.04)
    shine = Ellipse(width=0.1, height=0.05, stroke_width=0, fill_color=cfg.WHITE, fill_opacity=0.8).shift(UP * 0.6 + LEFT * 0.03)
    arm_l = RoundedRectangle(width=0.15, height=0.5, corner_radius=0.07, stroke_color=dark, stroke_width=2, fill_color=suit,
                             fill_opacity=1).rotate(0.5).shift(LEFT * 0.33 + DOWN * 0.02)
    arm_r = arm_l.copy().rotate(-1.0).shift(RIGHT * 0.66)
    leg_l = RoundedRectangle(width=0.17, height=0.55, corner_radius=0.08, stroke_color=dark, stroke_width=2,
                             fill_color=suit, fill_opacity=1).shift(DOWN * 0.52 + LEFT * 0.12).rotate(0.1)
    leg_r = leg_l.copy().rotate(-0.2).shift(RIGHT * 0.26)
    badge = Circle(radius=0.05, stroke_width=0, fill_color=cfg.BLUE, fill_opacity=1).shift(UP * 0.12 + RIGHT * 0.1)
    figure = VGroup(pack, leg_l, leg_r, arm_l, arm_r, torso, badge, helmet, face, shine)
    figure.scale_to_fit_height(height)
    figure.move_to(ORIGIN)
    return figure


def timeline(years: Sequence[int], *, x0: float = -6.4, x1: float = 6.4, y: float = -2.2,
             color: str = cfg.CYAN) -> VGroup:
    """A glowing horizontal time axis with a node and a year label at each year (evenly spaced)."""
    line = Line([x0, y, 0], [x1, y, 0], stroke_color=color, stroke_width=5)
    glow = line.copy().set_stroke(color, width=16, opacity=0.14)
    xs = np.linspace(x0 + 0.8, x1 - 0.8, len(years))
    nodes, labels = VGroup(), VGroup()
    for x, year in zip(xs, years):
        nodes.add(glow_dot([x, y, 0], cfg.GOLD, 0.1))
        labels.add(txt(str(year), cfg.FONT["small"], cfg.GOLD).next_to([x, y, 0], DOWN, buff=0.28))
    group = VGroup(glow, line, nodes, labels)
    group.nodes, group.labels, group.xs, group.line = nodes, labels, xs, line
    return group


def star_disc(centre, radius: float, *, core: str = cfg.STAR_CORE, edge: str = cfg.STAR_SURFACE, layers: int = 16,
              glow: float = 1.0) -> VGroup:
    """A 2D star: a limb-darkened disc (bright core to warm edge) inside a soft corona."""
    centre = np.asarray(centre, dtype=float)
    corona = halo(radius * 1.9, edge, layers=7, peak_opacity=0.12 * glow).move_to(centre)
    discs = VGroup(*[Circle(radius=radius * f, stroke_width=0, fill_color=mu.mix(edge, core, 1 - f ** 1.5),
                            fill_opacity=1).move_to(centre) for f in np.linspace(1.0, 0.08, layers)])
    star = VGroup(corona, discs)
    star.corona, star.discs = corona, discs
    return star


def burst_dots(centre, count: int, seed: int, *, color: str = cfg.GOLD, radius: float = 0.05) -> VGroup:
    """Dots for an explosion; each carries a unit direction ``d`` and speed factor ``v``."""
    rng = np.random.default_rng(seed)
    dots = VGroup()
    for _ in range(count):
        a = rng.uniform(0, 2 * np.pi)
        dot = Dot(centre, radius=radius * rng.uniform(0.6, 1.4), color=color)
        dot.d = np.array([np.cos(a), np.sin(a), 0.0])
        dot.v = rng.uniform(0.55, 1.0)
        dots.add(dot)
    return dots


def rocket_icon(length: float = 0.9, color: str = cfg.METAL) -> VGroup:
    """A small side-view rocket pointing +x, with a separate ``flame`` that can flicker."""
    body = Polygon([-0.5, 0.16, 0], [0.25, 0.16, 0], [0.5, 0, 0], [0.25, -0.16, 0], [-0.5, -0.16, 0],
                   stroke_color=mu.shade(color, 0.6), stroke_width=2, fill_color=color, fill_opacity=1)
    fin_t = Polygon([-0.5, 0.16, 0], [-0.32, 0.16, 0], [-0.55, 0.36, 0], stroke_width=0, fill_color=cfg.RED, fill_opacity=1)
    fin_b = fin_t.copy().flip(RIGHT)
    window = Circle(radius=0.07, stroke_width=0, fill_color=cfg.CYAN, fill_opacity=1).move_to([0.12, 0, 0])
    flame = Polygon([-0.5, 0.1, 0], [-0.95, 0, 0], [-0.5, -0.1, 0], stroke_width=0, fill_color=cfg.AMBER, fill_opacity=1)
    flame_core = Polygon([-0.5, 0.05, 0], [-0.75, 0, 0], [-0.5, -0.05, 0], stroke_width=0, fill_color=cfg.WHITE, fill_opacity=1)
    ship = VGroup(VGroup(flame, flame_core), fin_t, fin_b, body, window)
    ship.scale(length)
    ship.flame = ship[0]
    return ship


def hero(scene: Scene, at=ORIGIN, *, zoom: float = 0.55, inclination: float = 1.38, speed: float = 0.3,
         stars: bool = True, drift: float = 0.04, einstein: float = 1.6, r_out: float = 10.0,
         rings: int = 34) -> tuple[LensedHole, Starfield | None]:
    """Add the film's black hole (and its lensed starfield) invisible, ready to be faded in with ``presence``.

    A small ``r_out`` (in r_s) keeps only the inner disk: the ring-like look of an EHT-style model."""
    hole = LensedHole(at, scale=zoom, inclination=inclination, speed=speed, presence=0.0, r_out=r_out, rings=rings)
    field = None
    if stars:
        field = Starfield(lens=hole, drift=drift, presence=0.0, einstein=einstein)
        scene.add(field)
    scene.add(hole)
    return hole, field


def retire(scene: Scene, *live: Mobject) -> None:
    """Stop and remove live objects (after their presence has been faded to zero)."""
    for mob in live:
        if mob is None:
            continue
        for member in mob.get_family():
            member.clear_updaters()
        scene.remove(mob)


class Inspiral:
    """A binary that spirals together as gravitational waves carry energy away (shape of the leading-order law).

    Separation a ∝ τ^(1/4) with τ = T - t, orbital rate Ω ∝ a^(-3/2), so Ω rises sharply near the merger at T.
    ``phase(t)`` accepts arrays (it is integrated once and interpolated) for retarded-time wave patterns."""

    def __init__(self, merge_at: float = 7.0, a0: float = 1.7, omega0: float = 1.6, samples: int = 4000) -> None:
        self.T, self.a0 = merge_at, a0
        self.t = np.linspace(-60.0, merge_at + 30.0, samples)
        tau = np.clip(merge_at - self.t, 0.02, None) / merge_at
        self.a = a0 * tau ** 0.25
        omega = omega0 * (self.a / a0) ** -1.5
        omega[self.t > merge_at] = omega0 * (0.02 ** 0.25) ** -1.5
        self.omega = omega
        self.Phi = np.concatenate([[0.0], np.cumsum(0.5 * (omega[1:] + omega[:-1]) * np.diff(self.t))])
        self.Phi -= np.interp(0.0, self.t, self.Phi)

    def phase(self, t):
        return np.interp(t, self.t, self.Phi)

    def separation(self, t: float) -> float:
        return float(np.interp(t, self.t, self.a)) if t < self.T else 0.0


def scale_bar(length: float, label: str, *, at=ORIGIN, color: str = cfg.MUTED, tick: float = 0.14,
              label_size: int | None = None) -> VGroup:
    """A horizontal ruler with end ticks and a centred label beneath."""
    at = np.asarray(at, dtype=float)
    a, b = at + LEFT * length / 2, at + RIGHT * length / 2
    bar = VGroup(Line(a, b, stroke_color=color, stroke_width=4), Line(a + UP * tick, a + DOWN * tick, stroke_color=color,
                                                                       stroke_width=4),
                 Line(b + UP * tick, b + DOWN * tick, stroke_color=color, stroke_width=4))
    tag = txt(label, label_size or cfg.FONT["small"], color).next_to(bar, DOWN, buff=0.18)
    return VGroup(bar, tag)


def spiral_wave(X: np.ndarray, Z: np.ndarray, phase: Callable[[float], float], clock: float, *, speed: float = 2.4,
                amp: float = 0.35, core: float = 0.9) -> np.ndarray:
    """Quadrupole gravitational-wave pattern on a sheet: A(r) cos(2φ - 2Φ(t - r/v)), Φ the orbital phase.

    ``phase`` must accept an array of (retarded) times."""
    r = np.sqrt(X * X + Z * Z)
    ang = np.arctan2(Z, X)
    retarded = np.asarray(phase(clock - r / speed), dtype=float)
    envelope = amp * np.clip(r / core, 0, 1) / np.sqrt(1 + r)
    return envelope * np.cos(2 * ang - 2 * retarded)



# ----------------------------------------------------------------------------
# The hero: a lattice of rulers and clocks
# ----------------------------------------------------------------------------

LATTICE_RAMP = (cfg.CYAN, "#8FC4FF", "#9DB4FF", "#AAA4FF", cfg.PURPLE, "#C9B4FF")


class ClockLattice(Body):
    """A 3D lattice of rulers (lines) whose nodes are clocks.

    ``sources`` is a list of ``[centre, weight]`` (centre: a 3D point or a
    zero-argument function). For each node, the clock rate is the exact static
    Schwarzschild rate √(1 − r_s/r) at its *undisplaced* distance (r_s = ``rs`` ×
    ``mass`` × weight, summed as weak-field potentials), so colour and ticking
    are computed. The inward pull of the drawing — every node moved toward the
    mass by ``pull × r / (1 + (r/reach)²)`` — is schematic (monotone, never
    crossing the centre). Tween ``mass`` (0 = flat, 1 = full) with
    ``set_attr(stage, lattice, "mass", v)``. ``wave(P, t)`` may add a
    displacement field (gravitational waves). Nodes flash once per tick of
    their own clock (``tick`` ticks per second far away)."""

    def __init__(self, sources=None, *, counts=(7, 5, 7), spacing: float = 1.0, mass: float = 1.0,
                 pull: float = 0.42, reach: float = 1.7, rs: float = 0.62, heat_scale: float = 0.42,
                 wave: Callable | None = None, tick: float = 0.8, width: float = 2.0, opacity: float = 0.72,
                 nodes: bool = True, node_radius: float = 0.055, offset=(0.0, 0.0, 0.0), bias: float = -50.0) -> None:
        super().__init__()
        self.sources = sources if sources is not None else [[(0.0, 0.0, 0.0), 1.0]]
        self.mass, self.pull, self.reach, self.rs = float(mass), pull, reach, rs
        self.heat_scale, self.wave, self.tick, self.bias = heat_scale, wave, tick, bias
        self.opacity, self.node_radius, self.nodes_on = opacity, node_radius, nodes
        nx, ny, nz = counts
        off = np.asarray(offset, dtype=float)
        axes = [(np.arange(n) - (n - 1) / 2) * spacing for n in counts]
        X, Y, Z = np.meshgrid(*axes, indexing="ij")
        self.P0 = np.stack([X, Y, Z], axis=-1).reshape(-1, 3) + off
        index = np.arange(nx * ny * nz).reshape(nx, ny, nz)
        edges = [np.stack([index[:-1, :, :].ravel(), index[1:, :, :].ravel()], 1),
                 np.stack([index[:, :-1, :].ravel(), index[:, 1:, :].ravel()], 1),
                 np.stack([index[:, :, :-1].ravel(), index[:, :, 1:].ravel()], 1)]
        self.edges = np.concatenate(edges)
        bins = len(LATTICE_RAMP)
        self.bin_edges = np.linspace(0, 1, bins + 1)[1:-1]
        self.lines = [VMobject(stroke_color=c, stroke_width=width * (1 + 0.25 * k), fill_opacity=0)
                      for k, c in enumerate(LATTICE_RAMP)]
        self.glow = VMobject(stroke_color=cfg.PURPLE, stroke_width=width * 4.5, fill_opacity=0)
        self.dots = [VMobject(stroke_width=0, fill_color=mu.mix(c, cfg.WHITE, 0.25), fill_opacity=1)
                     for c in LATTICE_RAMP]
        self.mob = VGroup(self.glow, *self.lines, *self.dots)
        self.phase = np.random.default_rng(cfg.SEED).uniform(0, 1, len(self.P0))

    # --- computed quantities ---------------------------------------------------------------

    def centres(self) -> list[tuple[np.ndarray, float]]:
        out = []
        for centre, weight in self.sources:
            c = np.asarray(centre() if callable(centre) else centre, dtype=float)
            out.append((c, float(weight() if callable(weight) else weight)))
        return out

    def rates(self, points: np.ndarray | None = None) -> np.ndarray:
        """Clock rate at each (undisplaced) point: √(1 − Σ r_s,i / r_i), the weak-field sum of sources."""
        P = self.P0 if points is None else np.asarray(points, dtype=float)
        u = np.zeros(len(P))
        for c, w in self.centres():
            r = np.maximum(np.linalg.norm(P - c, axis=1), 1e-6)
            u += self.mass * w * self.rs / r
        return np.sqrt(np.clip(1 - u, 0.02, 1))

    def positions(self, t: float) -> np.ndarray:
        P = self.P0.copy()
        for c, w in self.centres():
            d = self.P0 - c
            r = np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6)
            P -= self.mass * w * self.pull * d / (1 + (r / self.reach) ** 2)
        if self.wave is not None:
            P += self.wave(self.P0, t)
        return P

    def place(self, stage: Stage, R: np.ndarray, visibility: float) -> None:
        t = stage.clock
        P = self.positions(t)
        screen, size, depth = stage.project(P, R)
        self.depth_key = float(depth.mean())
        heat = np.clip((1 - self.rates()) / self.heat_scale, 0, 1)
        a, b = self.edges[:, 0], self.edges[:, 1]
        h = (heat[a] + heat[b]) / 2
        which = np.searchsorted(self.bin_edges, h)
        for k, line in enumerate(self.lines):
            mask = which == k
            if mask.any():
                pair = np.empty((2 * int(mask.sum()), 3))
                pair[0::2], pair[1::2] = screen[a[mask]], screen[b[mask]]
                line.points = _segments_as_points(pair)
            else:
                line.points = np.zeros((0, 3))
            line.set_stroke(opacity=self.opacity * (0.75 + 0.25 * k / (len(self.lines) - 1)) * visibility)
        hot = which >= len(self.lines) - 2
        if hot.any():
            pair = np.empty((2 * int(hot.sum()), 3))
            pair[0::2], pair[1::2] = screen[a[hot]], screen[b[hot]]
            self.glow.points = _segments_as_points(pair)
        else:
            self.glow.points = np.zeros((0, 3))
        self.glow.set_stroke(opacity=0.10 * visibility)
        if not self.nodes_on:
            for dot in self.dots:
                dot.points = np.zeros((0, 3))
            return
        rate = self.rates()
        frac = (self.tick * rate * t + self.phase) % 1.0
        flash = np.exp(-frac * 9.0)
        radius = self.node_radius * size * (0.75 + 1.35 * flash)
        nb = np.searchsorted(self.bin_edges, heat)
        for k, dot in enumerate(self.dots):
            mask = nb == k
            dot.points = _circle_points(screen[mask], radius[mask], _TEMPLATE) if mask.any() else np.zeros((0, 3))
            dot.set_fill(opacity=0.9 * visibility)


def lattice_mass(stage: Stage, centre, radius: float, color: str = cfg.STAR_SURFACE, glow: float = 1.0) -> SimpleNamespace:
    """A glowing mass with natural sphere depth; the schematic lattice stays behind it."""
    ball = TexturedGlobe(centre, radius) if color == cfg.EARTH_BLUE else Ball(centre, radius, color)
    ball.bias = 0.0
    halo_body = Halo(ball, color, reach=2.4, layers=24, peak=0.13 * glow)
    halo_body.bias = -0.01
    stage.add_body(halo_body, ball)
    return SimpleNamespace(ball=ball, halo=halo_body, bodies=(halo_body, ball))


def orbit_ring(stage: Stage, radius: float, color: str = cfg.SPACETIME, *, width: float = 3.0,
               opacity: float = 0.8, centre=(0.0, 0.0, 0.0)) -> tuple[Curve, ...]:
    """Short 3D arcs sort independently around an opaque mass and its orbiter.

    A single closed curve has one mean depth, which incorrectly paints the
    whole orbit either behind or across a sphere as the camera turns.
    """
    c = np.asarray(centre, dtype=float)
    arcs = []
    for lo, hi in zip(np.linspace(0, 2 * np.pi, 49)[:-1], np.linspace(0, 2 * np.pi, 49)[1:]):
        a = np.linspace(lo, hi, 4)
        arc = Curve(c + np.stack([radius * np.cos(a), np.zeros_like(a), radius * np.sin(a)], axis=-1),
                    color, width=width, opacity=opacity, glow=False, bias=-0.01)
        arcs.append(arc)
    stage.add_body(*arcs)
    return tuple(arcs)


def plus_wave(amplitude: float, speed: float = 2.0, k: float = 1.3, axis: int = 2) -> Callable:
    """A plus-polarised gravitational wave travelling along ``axis`` (default z): it stretches x and
    squeezes y, then the reverse (amplitude is exaggerated for visibility)."""
    def field(P: np.ndarray, t: float) -> np.ndarray:
        phase = np.cos(k * P[:, axis] - speed * t)
        out = np.zeros_like(P)
        out[:, 0] = 0.5 * amplitude * phase * P[:, 0]
        out[:, 1] = -0.5 * amplitude * phase * P[:, 1]
        return out
    return field


# ----------------------------------------------------------------------------
# Spacetime diagrams (2D, c = 1: light at 45 degrees)
# ----------------------------------------------------------------------------


class Diagram(VGroup):
    """Axes for a spacetime diagram: space across, time up, equal units (light at 45°)."""

    def __init__(self, origin=ORIGIN, unit: float = 1.0, x_range=(-4.0, 4.0), t_range=(0.0, 5.0),
                 x_label: str = "x", t_label: str = "ct", color: str = cfg.MUTED, label_size: int | None = None,
                 grid: bool = False) -> None:
        super().__init__()
        self.origin, self.unit = np.asarray(origin, dtype=float), float(unit)
        self.x_range, self.t_range = x_range, t_range
        xa = Arrow(self.c2p(x_range[0], 0), self.c2p(x_range[1], 0), buff=0, stroke_width=4, color=color,
                   max_tip_length_to_length_ratio=0.04, tip_length=0.22)
        ta = Arrow(self.c2p(0, t_range[0]), self.c2p(0, t_range[1]), buff=0, stroke_width=4, color=color,
                   max_tip_length_to_length_ratio=0.04, tip_length=0.22)
        xl = eq(x_label, label_size or cfg.FONT["label"], color).next_to(xa.get_end(), RIGHT, buff=0.14)
        tl = eq(t_label, label_size or cfg.FONT["label"], color).next_to(ta.get_end(), UP, buff=0.12)
        self.axes = VGroup(xa, ta)
        self.labels = VGroup(xl, tl)
        if grid:
            lines = VGroup()
            for x in np.arange(np.ceil(x_range[0]), x_range[1] + 1e-9):
                if x != 0:
                    lines.add(Line(self.c2p(x, t_range[0]), self.c2p(x, t_range[1] - 0.2), stroke_color=cfg.GRID,
                                   stroke_width=1.5, stroke_opacity=0.5))
            for tt in np.arange(np.ceil(t_range[0]), t_range[1] + 1e-9):
                if tt != 0:
                    lines.add(Line(self.c2p(x_range[0], tt), self.c2p(x_range[1] - 0.2, tt), stroke_color=cfg.GRID,
                                   stroke_width=1.5, stroke_opacity=0.5))
            decorative(lines)
            self.add(lines)
        self.add(self.axes, self.labels)

    def c2p(self, x: float, t: float) -> np.ndarray:
        return self.origin + self.unit * np.array([x, t, 0.0])

    def path(self, points: Sequence, color: str, width: float = 6, glow: bool = True) -> VGroup:
        pts = [self.c2p(x, t) for x, t in points]
        core = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0).set_points_as_corners(pts)
        group = VGroup()
        if glow:
            group.add(core.copy().set_stroke(color, width=width * 3, opacity=0.15))
        group.add(core)
        group.core = core
        return group

    def light_cone(self, event=(0.0, 0.0), height: float = 3.0, color: str = cfg.LIGHT, opacity: float = 0.16,
                   past: bool = False) -> VGroup:
        x0, t0 = event
        parts = VGroup()
        for sign in ((1, -1) if past else (1,)):
            tip_l = self.c2p(x0 - height, t0 + sign * height)
            tip_r = self.c2p(x0 + height, t0 + sign * height)
            apex = self.c2p(x0, t0)
            parts.add(Polygon(apex, tip_l, tip_r, stroke_width=0, fill_color=color, fill_opacity=opacity))
            parts.add(Line(apex, tip_l, stroke_color=color, stroke_width=4), Line(apex, tip_r, stroke_color=color, stroke_width=4))
        return parts


def boosted_axes(diagram: Diagram, v: float, length: float = 4.0, color: str = cfg.TEAL) -> VGroup:
    """The moving observer's time and space axes (c = 1): t' along slope 1/v, x' along slope v."""
    t_dir = np.array([v, 1.0]) / np.hypot(v, 1.0)
    x_dir = np.array([1.0, v]) / np.hypot(1.0, v)
    t_axis = Arrow(diagram.c2p(0, 0), diagram.c2p(*(t_dir * length)), buff=0, stroke_width=4, color=color,
                   max_tip_length_to_length_ratio=0.05, tip_length=0.22)
    x_axis = Arrow(diagram.c2p(0, 0), diagram.c2p(*(x_dir * length)), buff=0, stroke_width=4, color=color,
                   max_tip_length_to_length_ratio=0.05, tip_length=0.22)
    group = VGroup(t_axis, x_axis)
    group.t_axis, group.x_axis = t_axis, x_axis
    return group


def hyperbola(diagram: Diagram, tau: float, x_span: float, color: str = cfg.GREEN, width: float = 5) -> VGroup:
    """The invariant hyperbola t² − x² = τ² (all events at proper time τ from the origin)."""
    xs = np.linspace(-x_span, x_span, 120)
    pts = [(x, np.sqrt(tau * tau + x * x)) for x in xs]
    return diagram.path(pts, color, width)


# ----------------------------------------------------------------------------
# Figures and props (2D)
# ----------------------------------------------------------------------------

APPLE = "#E8505B"     # an object's natural colour, not a semantic mark
LEAF = "#5FB85A"


def apple(radius: float = 0.3) -> VGroup:
    body = VGroup(Circle(radius=radius, stroke_width=0, fill_color=APPLE, fill_opacity=1).shift(LEFT * radius * 0.32),
                  Circle(radius=radius, stroke_width=0, fill_color=APPLE, fill_opacity=1).shift(RIGHT * radius * 0.32))
    body.stretch(0.86, 0)
    shine = Ellipse(width=radius * 0.42, height=radius * 0.26, stroke_width=0, fill_color=cfg.WHITE,
                    fill_opacity=0.55).move_to([-radius * 0.45, radius * 0.38, 0]).rotate(0.5)
    stem = Line([0, radius * 0.75, 0], [radius * 0.12, radius * 1.25, 0], stroke_color="#7A4A2A", stroke_width=5)
    leaf = Ellipse(width=radius * 0.7, height=radius * 0.3, stroke_width=0, fill_color=LEAF,
                   fill_opacity=1).move_to([radius * 0.45, radius * 1.15, 0]).rotate(0.5)
    group = VGroup(body, shine, stem, leaf)
    group.move_to(ORIGIN)
    return group


def person(height: float = 1.6, color: str = cfg.WHITE, arms_up: float = 0.0) -> VGroup:
    """A simple standing figure (head, torso, arms, legs), centred at the origin. ``arms_up`` 0..1 raises the arms."""
    s = height / 1.6
    head = Circle(radius=0.17 * s, stroke_width=0, fill_color=color, fill_opacity=1).move_to([0, 0.62 * s, 0])
    torso = RoundedRectangle(width=0.36 * s, height=0.58 * s, corner_radius=0.12 * s, stroke_width=0,
                             fill_color=color, fill_opacity=1).move_to([0, 0.13 * s, 0])
    leg_l = Line([-0.08 * s, -0.15 * s, 0], [-0.13 * s, -0.78 * s, 0], stroke_color=color, stroke_width=13 * s)
    leg_r = Line([0.08 * s, -0.15 * s, 0], [0.13 * s, -0.78 * s, 0], stroke_color=color, stroke_width=13 * s)
    lift = arms_up * 0.55
    arm_l = Line([-0.17 * s, 0.33 * s, 0], [-0.36 * s, (-0.05 + lift) * s, 0], stroke_color=color, stroke_width=11 * s)
    arm_r = Line([0.17 * s, 0.33 * s, 0], [0.36 * s, (-0.05 + lift) * s, 0], stroke_color=color, stroke_width=11 * s)
    figure = VGroup(leg_l, leg_r, arm_l, arm_r, torso, head)
    figure.move_to(ORIGIN)
    return figure


def earth_globe(centre, radius: float, *, seed: int = 3, glow: float = 1.0) -> Group:
    """NASA surface imagery on the same shaded 3D sphere used throughout the film.

    ``seed`` and ``glow`` remain accepted for earlier compositions; geography
    is now real and deterministic, and the atmospheric limb belongs to the sphere.
    """
    return globe_sprite(centre, radius, glow=glow)


# Compatibility for notebooks importing the original helper directly.
earth_disc = earth_globe


def moon_disc(centre, radius: float, seed: int = 5) -> VGroup:
    centre = np.asarray(centre, dtype=float)
    rng = np.random.default_rng(cfg.SEED + seed)
    body = Circle(radius=radius, stroke_width=0, fill_color="#C9D3DA", fill_opacity=1).move_to(centre)
    craters = VGroup(*[Circle(radius=radius * rng.uniform(0.08, 0.2), stroke_width=0, fill_color="#9AA8B2",
                              fill_opacity=0.8).move_to(centre + radius * rng.uniform(-0.55, 0.55) * RIGHT
                                                        + radius * rng.uniform(-0.55, 0.55) * UP) for _ in range(6)])
    return VGroup(halo(radius * 1.4, "#C9D3DA", layers=4, peak_opacity=0.1), body, craters)


def elevator(width: float = 3.2, height: float = 3.8, color: str = cfg.STEEL) -> VGroup:
    """A closed lift cabin (a lit box with a door seam) and a cable above it."""
    cabin = RoundedRectangle(width=width, height=height, corner_radius=0.12, stroke_color=color, stroke_width=5,
                             fill_color=cfg.PANEL_2, fill_opacity=0.92)
    floor_line = Line(cabin.get_corner(DL) + UP * 0.12 + RIGHT * 0.1, cabin.get_corner(DR) + UP * 0.12 + LEFT * 0.1,
                      stroke_color=color, stroke_width=7)
    seam = DashedLine(cabin.get_top() + DOWN * 0.15, cabin.get_bottom() + UP * 0.25, stroke_color=color,
                      stroke_width=2, stroke_opacity=0.4, dash_length=0.12)
    lamp = RoundedRectangle(width=width * 0.3, height=0.08, corner_radius=0.04, stroke_width=0, fill_color=cfg.GOLD,
                            fill_opacity=0.8).move_to(cabin.get_top() + DOWN * 0.16)
    cable = Line(cabin.get_top(), cabin.get_top() + UP * 4.0, stroke_color=cfg.MUTED, stroke_width=4)
    box = VGroup(cabin, seam, floor_line, lamp)
    group = VGroup(cable, box)
    group.cabin, group.cable, group.box, group.floor = cabin, cable, box, floor_line
    return group


def accelerometer(reading: Callable[[], float], *, top: float = 12.0, radius: float = 1.05, color: str = cfg.MEASURE,
                  label: str = r"\text{m/s}^2") -> VGroup:
    """A dial reading acceleration from 0 to ``top`` (m/s²), with a live needle and a live number."""
    arc_bg = Arc(radius=radius, start_angle=PI, angle=-PI, stroke_color=cfg.GRID, stroke_width=14)
    arc = Arc(radius=radius, start_angle=PI, angle=-PI, stroke_color=color, stroke_width=5)
    ticks = VGroup()
    for k in range(7):
        a = PI - PI * k / 6
        d = np.array([np.cos(a), np.sin(a), 0])
        ticks.add(Line(d * radius * 0.8, d * radius * 0.95, stroke_color=color, stroke_width=3))
    needle = Line(ORIGIN, UP * radius * 0.85, stroke_color=cfg.WHITE, stroke_width=6)
    hub = Circle(radius=0.08, stroke_width=0, fill_color=color, fill_opacity=1)
    base = RoundedRectangle(width=radius * 2.5, height=radius * 1.75, corner_radius=0.18, stroke_color=color,
                            stroke_width=3, fill_color=cfg.PANEL, fill_opacity=0.92).shift(UP * radius * 0.3)
    group = VGroup(base, arc_bg, arc, ticks, needle, hub)
    centre_ref = hub

    def turn(m):
        value = float(np.clip(reading(), 0, top))
        a = PI - PI * value / top
        c = centre_ref.get_center()
        m.put_start_and_end_on(c, c + radius * 0.85 * np.array([np.cos(a), np.sin(a), 0]))

    turn(needle)
    needle.add_updater(turn)
    number = DecimalNumber(reading(), num_decimal_places=2, font_size=int(40 * max(radius / 1.05, 1)), color=cfg.WHITE)
    number.set_stroke(cfg.BG, width=0.6, opacity=0.85, background=True)
    unit = eq(label, 24, cfg.MUTED)

    def follow(m):
        m.set_value(max(reading(), 0.0))
        m.move_to(centre_ref.get_center() + DOWN * 0.38 * radius / 1.05 + LEFT * 0.4 * radius / 1.05)
        unit.next_to(m, RIGHT, buff=0.22)

    follow(number)
    number.add_updater(follow)
    group.add(number, unit)
    group.needle, group.number = needle, number
    group.keep_in_frame = True
    return group


def light_clock_frame(height: float = 2.0, width: float = 1.0, color: str = cfg.STEEL) -> VGroup:
    """Two mirrors facing each other, joined by thin struts (the light clock)."""
    top = RoundedRectangle(width=width, height=0.14, corner_radius=0.05, stroke_width=0, fill_color=color,
                           fill_opacity=1).move_to(UP * height / 2)
    bottom = top.copy().move_to(DOWN * height / 2)
    struts = VGroup(Line(top.get_left() + DOWN * 0.07, bottom.get_left() + UP * 0.07, stroke_color=color,
                         stroke_width=2, stroke_opacity=0.5),
                    Line(top.get_right() + DOWN * 0.07, bottom.get_right() + UP * 0.07, stroke_color=color,
                         stroke_width=2, stroke_opacity=0.5))
    group = VGroup(struts, top, bottom)
    group.top, group.bottom = top, bottom
    return group


def sphere_arc(stage: Stage, a, b, color: str, *, width: float = 6.0, samples: int = 60, lift: float = 1.01) -> Curve:
    """A great-circle arc on a sphere centred at the stage origin, drawn just above the surface."""
    curve = Curve(pm.arc(np.asarray(a, dtype=float) * lift, np.asarray(b, dtype=float) * lift, samples), color, width=width)
    curve.bias = 5.0
    stage.add_body(curve)
    return curve


def corner_mark(stage: Stage, at, b, c, color: str, *, size: float = 0.22, radius: float = 1.0) -> Curve:
    """A small angle mark at vertex ``at`` of a spherical triangle, between the arcs toward b and c."""
    at = np.asarray(at, dtype=float)
    pb = pm.arc(at, np.asarray(b, dtype=float), 200)[int(200 * size / np.pi * 2 / radius)]
    pc = pm.arc(at, np.asarray(c, dtype=float), 200)[int(200 * size / np.pi * 2 / radius)]
    curve = Curve(pm.arc(pb * 1.012, pc * 1.012, 24), color, width=4.5, glow=False)
    curve.bias = 6.0
    stage.add_body(curve)
    return curve


def map_panel(width: float = 9.0, height: float = 4.5, at=ORIGIN) -> VGroup:
    """A Mercator graticule, cropped at ±80°; straight segments are rhumb lines.

    No coastlines: the two routes are the point. The same projection is used
    for the graticule, cities, and great-circle samples.
    """
    limit = float(np.arcsinh(np.tan(np.radians(80))))

    def northing(lat):
        return float(np.arcsinh(np.tan(np.radians(np.clip(lat, -80, 80))))) / limit * height / 2
    frame = RoundedRectangle(width=width, height=height, corner_radius=0.1, stroke_color=cfg.MUTED, stroke_width=3,
                             fill_color=cfg.PANEL, fill_opacity=0.9)
    lines = VGroup()
    for lon in range(-150, 180, 30):
        x = lon / 180 * width / 2
        lines.add(Line([x, -height / 2, 0], [x, height / 2, 0], stroke_color=cfg.GRID, stroke_width=1.5))
    for lat in range(-60, 90, 30):
        y = northing(lat)
        lines.add(Line([-width / 2, y, 0], [width / 2, y, 0], stroke_color=cfg.GRID, stroke_width=1.5))
    decorative(lines)
    group = VGroup(frame, lines).move_to(at)
    centre = np.asarray(at, dtype=float)
    group.to_screen = lambda lat, lon: centre + np.array([lon / 180 * width / 2, northing(lat), 0.0])
    return group


def glow_blob(centre, width: float, height: float, color: str, *, layers: int = 8, peak: float = 0.22,
              angle: float = 0.0) -> VGroup:
    """A soft elliptical glow (a galaxy seen from afar)."""
    centre = np.asarray(centre, dtype=float)
    group = VGroup()
    for k in range(layers):
        f = 1 - k / layers
        group.add(Ellipse(width=width * f, height=height * f, stroke_width=0, fill_color=mu.mix(color, cfg.WHITE, 0.6 * (1 - f)),
                          fill_opacity=peak * (0.5 + 0.5 * (1 - f))).move_to(centre).rotate(angle))
    return group


def matrix_cells(entries: Sequence[Sequence[str]], colors: Sequence[Sequence[str]], *, cell: float = 1.25,
                 size: int | None = None, at=ORIGIN) -> VGroup:
    """A 4×4 grid of tinted cells, each holding a MathTex entry (the stress-energy tensor's anatomy)."""
    rows = len(entries)
    cols = len(entries[0])
    grid = VGroup()
    cells = [[None] * cols for _ in range(rows)]
    for i in range(rows):
        for j in range(cols):
            colour = colors[i][j]
            back = RoundedRectangle(width=cell * 0.94, height=cell * 0.94, corner_radius=0.12, stroke_color=colour,
                                    stroke_width=2.5, fill_color=colour, fill_opacity=0.14)
            label = eq(entries[i][j], size or cfg.FONT["label"], mu.mix(colour, cfg.WHITE, 0.35))
            fit_inside(label, cell * 0.8, cell * 0.7)
            item = VGroup(back, label.move_to(back))
            item.move_to(np.array([(j - (cols - 1) / 2) * cell, ((rows - 1) / 2 - i) * cell, 0.0]))
            item.back, item.label = back, label
            cells[i][j] = item
            grid.add(item)
    grid.move_to(at)
    grid.cells = cells
    return grid


def interferometer(at=ORIGIN, arm: float = 3.2, color: str = cfg.MEASURE) -> VGroup:
    """LIGO's L-shaped layout: a laser, a beam splitter, two arms with end mirrors, a detector."""
    at = np.asarray(at, dtype=float)
    splitter = Square(side_length=0.36, stroke_color=color, stroke_width=3, fill_color=cfg.PANEL, fill_opacity=1).rotate(PI / 4).move_to(at)
    arm_x = Line(at, at + RIGHT * arm, stroke_color=cfg.GOLD, stroke_width=4)
    arm_y = Line(at, at + UP * arm, stroke_color=cfg.GOLD, stroke_width=4)
    mirror_x = RoundedRectangle(width=0.16, height=0.7, corner_radius=0.05, stroke_width=0, fill_color=cfg.METAL,
                                fill_opacity=1).move_to(at + RIGHT * arm)
    mirror_y = RoundedRectangle(width=0.7, height=0.16, corner_radius=0.05, stroke_width=0, fill_color=cfg.METAL,
                                fill_opacity=1).move_to(at + UP * arm)
    group = VGroup(arm_x, arm_y, splitter, mirror_x, mirror_y)
    group.arm_x, group.arm_y, group.mirror_x, group.mirror_y, group.splitter = arm_x, arm_y, mirror_x, mirror_y, splitter
    return group



def streaming(knob, xs: Sequence[float], *, spacing: float = 1.3, span: float = 10.0, color: str = cfg.MUTED,
              width: float = 1.1, stroke: float = 4, dots: bool = False, seed: int = 0) -> VGroup:
    """Shaft markers (or stars) whose vertical offset follows ``knob`` (wrapping): relative motion."""
    rng = np.random.default_rng(seed)
    count = int(span / spacing) + 2
    items = VGroup()
    for x in xs:
        for k in range(count):
            if dots:
                item = Dot([x + rng.uniform(-0.6, 0.6), 0, 0], radius=rng.uniform(0.02, 0.05), color=cfg.WHITE)
            else:
                item = Line([x - width / 2, 0, 0], [x + width / 2, 0, 0], stroke_color=color, stroke_width=stroke)
            item.base_y = -span / 2 + k * spacing + (rng.uniform(0, spacing) if dots else 0)
            items.add(item)

    def place(group):
        for item in group:
            y = (item.base_y + knob.value + span / 2) % span - span / 2
            item.move_to([item.get_center()[0], y, 0])
    place(items)
    items.add_updater(place)
    return items


def film_title() -> VGroup:
    """The film's title card (two lines, so the subtitle stays readable)."""
    return title_card(cfg.PROJECT_TITLE.replace(" Curve", "\nCurve"), cfg.VIDEO_SUBTITLE)


# ----------------------------------------------------------------------------
# Chapter 9 props: boxes of gas or light, a beam balance, a proton
# ----------------------------------------------------------------------------


def gas_box(centre, width: float, height: float, count: int, speed: float, color: str, *, seed: int = 3,
            radius: float = 0.07, wall: str | None = None, wall_width: float = 5) -> VGroup:
    """A sealed box of particles that fly straight and bounce off the walls (elastic, no collisions
    between particles). ``box.speed`` sets the mean speed (screen units per second) and can be tweened
    with ``set_attr``; the particles' directions are random but fixed by ``seed``."""
    centre = np.asarray(centre, dtype=float)
    rng = np.random.default_rng(seed)
    frame = RoundedRectangle(width=width, height=height, corner_radius=0.1, stroke_color=wall or cfg.STEEL,
                             stroke_width=wall_width, fill_color=cfg.PANEL_2, fill_opacity=0.7).move_to(centre)
    half = np.array([width / 2 - radius - 0.08, height / 2 - radius - 0.08])
    pos = rng.uniform(-1, 1, (count, 2)) * half
    ang = rng.uniform(0, 2 * np.pi, count)
    vel = np.stack([np.cos(ang), np.sin(ang)], axis=1) * rng.uniform(0.6, 1.4, (count, 1))
    dots = VGroup(*[Dot(centre + [*p, 0], radius=radius, color=color) for p in pos])
    box = VGroup(frame, dots)
    box.speed = float(speed)
    box.frame, box.dots = frame, dots

    def move(group, dt):
        nonlocal pos
        pos = pos + vel * box.speed * dt
        for axis in range(2):
            # Fold the straight flight back into the box (exact mirror bounces, even for a long step).
            span = 2 * half[axis]
            y = pos[:, axis] + half[axis]
            n = np.floor(y / span)
            y = y - n * span
            odd = (n % 2) != 0
            y[odd] = span - y[odd]
            vel[odd, axis] *= -1
            pos[:, axis] = y - half[axis]
        c = frame.get_center()
        for d, p in zip(dots, pos):
            d.move_to(c + [p[0], p[1], 0])

    dots.add_updater(move)
    box.keep_in_frame = True
    return box


def beam_balance(tilt: "Knob", *, at=ORIGIN, span: float = 5.0, color: str = cfg.STEEL) -> VGroup:
    """A beam balance whose beam turns by ``tilt.value`` radians (positive: the right pan goes down).
    The pans hang straight down from the beam ends. Returns a live group; ``.pan_point(side)`` gives
    where something resting on the left (-1) or right (+1) pan sits."""
    at = np.asarray(at, dtype=float)
    post = VGroup(Line(at + DOWN * 2.2, at, stroke_color=color, stroke_width=8),
                  Polygon(at + DOWN * 2.2 + LEFT * 0.7, at + DOWN * 2.2 + RIGHT * 0.7, at + DOWN * 1.9,
                          stroke_width=0, fill_color=color, fill_opacity=1))

    def end(side: int) -> np.ndarray:
        a = tilt.value
        return at + side * (span / 2) * np.array([np.cos(a), -np.sin(a), 0.0])

    def build():
        g = VGroup(Line(end(-1), end(1), stroke_color=color, stroke_width=8), Dot(at, radius=0.1, color=cfg.WHITE))
        for side in (-1, 1):
            e = end(side)
            pan = Arc(radius=0.9, start_angle=PI + 0.35, angle=PI - 0.7, stroke_color=color, stroke_width=6)
            pan.move_to(e + DOWN * 1.35)
            g.add(Line(e, pan.get_corner(UL), stroke_color=color, stroke_width=2),
                  Line(e, pan.get_corner(UR), stroke_color=color, stroke_width=2), pan)
        return g

    beam = always_redraw(build)
    group = VGroup(post, beam)
    group.beam = beam
    group.pan_point = lambda side: end(side) + DOWN * 1.25
    group.keep_in_frame = True
    return group


def proton_view(centre, radius: float, *, seed: int = 5) -> VGroup:
    """A schematic proton: a glowing field cloud with three small quarks (two up, one down) joined by
    wavy gluon strings. A picture, not a computed field."""
    centre = np.asarray(centre, dtype=float)
    cloud = VGroup(*[Circle(radius=radius * f, stroke_width=0, fill_color=cfg.FORCE, fill_opacity=0.07)
                     for f in np.linspace(1.0, 0.35, 7)]).move_to(centre)
    spots = [centre + radius * 0.45 * np.array([np.cos(a), np.sin(a), 0]) for a in (PI / 2, PI / 2 + 2.1, PI / 2 + 4.2)]
    strings = VGroup()
    for i in range(3):
        a, b = spots[i], spots[(i + 1) % 3]
        d = b - a
        n = np.array([-d[1], d[0], 0]) / np.linalg.norm(d)
        pts = [a + d * u + n * 0.08 * np.sin(2 * PI * 6 * u) for u in np.linspace(0, 1, 80)]
        strings.add(VMobject(stroke_color=cfg.FORCE, stroke_width=3, stroke_opacity=0.8).set_points_smoothly(pts))
    quarks = VGroup(*[Dot(p, radius=radius * 0.07, color=c) for p, c in zip(spots, (cfg.CORAL, cfg.CORAL, cfg.CYAN))])
    group = VGroup(cloud, strings, quarks)
    group.cloud, group.strings, group.quarks = cloud, strings, quarks
    return group


def warped_grid(masses: Callable[[], Sequence[tuple[np.ndarray, float]]], *, centre=ORIGIN, width: float = 6.0,
                height: float = 4.0, lines: int = 13, strength: float = 0.5, reach: float = 1.2,
                color: str = cfg.GEOMETRY, opacity: float = 0.75) -> VGroup:
    """A live 2D grid drawn inside a box, each point pulled toward every (position, mass) in ``masses()`` by
    strength·m·exp(−d²/reach²) (capped, so lines never cross). A schematic picture of 'geometry that
    follows the contents', not a solution of the field equations."""
    centre = np.asarray(centre, dtype=float)

    def warp(p: np.ndarray) -> np.ndarray:
        shift = np.zeros(3)
        for q, m in masses():
            d = np.asarray(q, dtype=float) - p
            r2 = float(d @ d)
            if r2 < 1e-6:
                continue
            pull = strength * m * np.exp(-r2 / reach ** 2)
            shift += d / np.sqrt(r2) * min(pull, 0.45 * np.sqrt(r2))
        return p + shift

    def build():
        group = VGroup()
        xs = np.linspace(-width / 2, width / 2, lines)
        ys = np.linspace(-height / 2, height / 2, max(3, int(lines * height / width)))
        u = np.linspace(0, 1, 60)
        for x in xs:
            pts = [warp(centre + np.array([x, -height / 2 + height * v, 0.0])) for v in u]
            group.add(VMobject(stroke_color=color, stroke_width=2.2, stroke_opacity=opacity).set_points_smoothly(pts))
        for y in ys:
            pts = [warp(centre + np.array([-width / 2 + width * v, y, 0.0])) for v in u]
            group.add(VMobject(stroke_color=color, stroke_width=2.2, stroke_opacity=opacity).set_points_smoothly(pts))
        return group

    return always_redraw(build)


__all__ = [name for name in dir() if not name.startswith("_")] + ["_segments_as_points"]
