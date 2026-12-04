"""Black-hole props: the lensed hero, starfields, spacetime wells, light cones, clocks and figures.

Everything here is computed from ``utils.physics_models``:

* ``LensedHole`` — the film's black hole. A thin accretion disk seen through
  Schwarzschild light bending (Beloborodov's approximation, primary image),
  coloured by g⁴ × emissivity with Keplerian Doppler beaming, around a shadow
  of exactly the critical impact parameter (3√3/2) r_s and a thin photon ring.
  Its far side is lifted over the top of the shadow by gravity, as in real
  ray-traced images. A sketch, not a full GR ray tracer (the README says so).
* ``Starfield`` — background stars, optionally lensed by a ``LensedHole``
  with the weak-field point-lens equation (two images per star).
* ``polar_well`` — a live polar wireframe for embedding diagrams and the
  stretched-sheet analogy; ``LightCone`` — exact Eddington–Finkelstein cones.
* ``FacingRing`` — a glowing ring that always faces the viewer (a photon ring
  or a horizon rim on a turning stage).
* 2D figures: ``clock_face``, ``astronaut``, ``book_icon``, ``timeline``.
"""

from __future__ import annotations

from manim_scenes.common import *  # noqa: F401,F403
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


class LightCone(Body):
    """An exact future light cone of Schwarzschild spacetime in ingoing Eddington–Finkelstein coordinates.

    ``apex`` (3D point or function) is the event; ``r`` (in r_s, or a function) its radius.
    The cone opens upward along ``up`` (time t*) over ``size``; ``outward`` is the radial
    direction away from the hole and ``side`` the transverse one. Drawn as a translucent
    silhouette, a rim and a fan of generators."""

    def __init__(self, apex, r, *, size: float = 1.0, outward=(1.0, 0.0, 0.0), up=(0.0, 1.0, 0.0),
                 side=(0.0, 0.0, 1.0), color: str = cfg.LIGHT, fill_opacity: float = 0.16, generators: int = 10) -> None:
        super().__init__()
        self.apex, self.r, self.size = apex, r, size
        self.outward, self.up, self.side = (np.asarray(v, dtype=float) for v in (outward, up, side))
        self.fill_opacity, self.generators = fill_opacity, generators
        self.fill = VMobject(stroke_width=0, fill_color=color, fill_opacity=fill_opacity)
        self.lines = VMobject(stroke_color=color, stroke_width=2.0, stroke_opacity=0.55, fill_opacity=0)
        self.rim = VMobject(stroke_color=mu.mix(color, cfg.WHITE, 0.3), stroke_width=3.2, fill_opacity=0)
        self.mob = VGroup(self.fill, self.lines, self.rim)
        self.keep_in_frame = True

    def world(self) -> tuple[np.ndarray, np.ndarray]:
        apex = np.asarray(self.apex() if callable(self.apex) else self.apex, dtype=float)
        r = float(self.r() if callable(self.r) else self.r)
        rim = pm.ef_cone(max(r, 0.05), 48)
        pts = apex + self.size * (np.outer(rim[:, 0], self.outward) + self.up + np.outer(rim[:, 1], self.side))
        return apex, pts

    def place(self, stage: Stage, R: np.ndarray, visibility: float) -> None:
        apex, rim = self.world()
        screen, _, depth = stage.project(np.vstack([apex[None, :], rim]), R)
        self.depth_key = float(depth.mean())
        hull = mu.convex_hull_2d(screen[:, :2])
        self.fill.set_points_as_corners([np.array([x, y, 0.0]) for x, y in hull] + [np.array([*hull[0], 0.0])])
        self.fill.set_fill(opacity=self.fill_opacity * visibility)
        self.rim.set_points_as_corners([*screen[1:], screen[1]])
        self.rim.set_stroke(opacity=visibility)
        n = len(rim)
        pairs = []
        for k in np.linspace(0, n - 1, self.generators, endpoint=False).astype(int):
            pairs.extend([screen[0], screen[1 + k]])
        self.lines.points = _segments_as_points(np.array(pairs))
        self.lines.set_stroke(opacity=0.55 * visibility)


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

    def turn(m):
        a = float(angle())
        m.put_start_and_end_on(centre, centre + radius * 0.72 * np.array([np.sin(a), np.cos(a), 0.0]))

    turn(hand)
    hand.add_updater(turn)
    hub = Circle(radius=radius * 0.07, stroke_width=0, fill_color=color, fill_opacity=1).move_to(centre)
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


def book_icon(width: float = 1.2, color: str = cfg.GOLD) -> VGroup:
    """An open book: two pages with ruled lines."""
    corners = [[-1, 0.75, 0], [-0.05, 0.62, 0], [-0.05, -0.68, 0], [-1, -0.55, 0]]
    left = Polygon(*corners, stroke_color=color, stroke_width=3, fill_color=cfg.PANEL_2, fill_opacity=1)
    right = Polygon(*[[-x + 0.1, y, z] for x, y, z in corners], stroke_color=color, stroke_width=3,
                    fill_color=cfg.PANEL_2, fill_opacity=1)
    lines = VGroup()
    for k in range(5):
        y = 0.4 - 0.22 * k
        lines.add(Line([-0.85, y + 0.04, 0], [-0.2, y - 0.04, 0], stroke_color=color, stroke_width=2.5, stroke_opacity=0.8))
        lines.add(Line([0.3, y - 0.04, 0], [0.95, y + 0.04, 0], stroke_color=color, stroke_width=2.5, stroke_opacity=0.8))
    book = VGroup(left, right, lines)
    book.scale_to_fit_width(width)
    return book


def rock_icon(size: float = 0.6, color: str = cfg.GRAY, seed: int = 0) -> Polygon:
    rng = np.random.default_rng(seed)
    angles = np.sort(rng.uniform(0, 2 * np.pi, 8))
    radii = rng.uniform(0.7, 1.0, 8)
    pts = [np.array([np.cos(a) * r, np.sin(a) * r * 0.8, 0.0]) for a, r in zip(angles, radii)]
    rock = Polygon(*pts, stroke_color=mu.shade(color, 0.6), stroke_width=2, fill_color=color, fill_opacity=1)
    rock.scale_to_fit_width(size)
    return rock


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


def cone_2d(apex, r: float, height: float = 1.0, *, color: str = cfg.LIGHT, opacity: float = 0.22,
            outward=RIGHT, up=UP) -> VGroup:
    """A 2D future light cone at radius r (in r_s) in ingoing Eddington–Finkelstein coordinates.

    Its edges are the ingoing ray (dr/dt* = -1) and the outgoing ray (dr/dt* = (r - r_s)/(r + r_s))."""
    apex = np.asarray(apex, dtype=float)
    a_in, a_out = pm.ef_slopes(max(r, 0.05))
    p_in = apex + height * (a_in * np.asarray(outward) + np.asarray(up))
    p_out = apex + height * (a_out * np.asarray(outward) + np.asarray(up))
    fill = Polygon(apex, p_in, p_out, stroke_width=0, fill_color=color, fill_opacity=opacity)
    edges = VGroup(Line(apex, p_in, stroke_color=color, stroke_width=4), Line(apex, p_out, stroke_color=color, stroke_width=4))
    cap = Line(p_in, p_out, stroke_color=color, stroke_width=2, stroke_opacity=0.6)
    dot = Circle(radius=0.05, stroke_width=0, fill_color=cfg.WHITE, fill_opacity=1).move_to(apex)
    return VGroup(fill, edges, cap, dot)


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


__all__ = [name for name in dir() if not name.startswith("_")] + ["_segments_as_points"]
