"""Higgs-film props: the field sheet, the Mexican hat, particles, the collider and its data.

Everything is computed from ``utils.physics_models``:

* ``HiggsSea`` — the film's hero. A live violet wireframe sheet (a picture of the
  Higgs field's value across a patch of space) floating at a nonzero height
  above a dashed "zero" plane. Ripples (``moving_packet``, ``ring_ripple``) run
  across it: a Higgs boson is always drawn as one of these ripples. The sheet is
  an analogy for a field value, never a material surface (narration says so).
* ``hat_surface`` — the Mexican hat V = (r² − 1)² (or any member of the
  bowl-to-hat family ``pm.landscape``, or the schematic warm potential
  ``pm.warm_hat``) as a polar wireframe whose valley glows.
* ``token`` — a particle: a polished bead with its symbol, coloured by kind.
* ``lhc_ring`` — the 27 km ring under a ground grid with counter-rotating
  proton bunches and its four experiments.
* ``detector_view`` and ``track_path`` — a transverse slice of a detector, with
  charged tracks computed from p_T / (0.3 B) in a 3.8 T field.
* ``MassHistogram`` — the simulated diphoton spectrum (``pm.histogram_events``)
  filling up as data arrive, with the expected background curve.
* 2D figures: ``person``, ``astronaut``, ``beam_balance``, ``proton_view``,
  ``atom_view``, ``timeline``, ``pencil`` (on a stage), spin arrows, book cover.
"""

from __future__ import annotations

from manim_scenes.common import *  # noqa: F401,F403
from manim_scenes.celestial import TexturedGlobe, globe_sprite  # noqa: F401
from manim_scenes.stage3d import Body, _LiveMixin, _segments_as_points  # noqa: F401
from manim_scenes.collider_geometry import ColliderBunches, ColliderDetector, ColliderTube

# ----------------------------------------------------------------------------
# Small shared pieces
# ----------------------------------------------------------------------------


def _circle_points(centres: np.ndarray, radii: np.ndarray, template: np.ndarray) -> np.ndarray:
    if len(centres) == 0:
        return np.zeros((0, 3))
    pts = template[None, :, :] * radii[:, None, None] + centres[:, None, :]
    pts[:, :, 2] = 0
    return pts.reshape(-1, 3)


def _template(components: int = 6) -> np.ndarray:
    return Circle(radius=1, num_components=components).points.copy()


_TEMPLATE = _template(6)


def retire(scene: Scene, *live: Mobject) -> None:
    """Stop and remove live objects (after their presence has been faded to zero)."""
    for mob in live:
        if mob is None:
            continue
        for member in mob.get_family():
            member.clear_updaters()
        scene.remove(mob)


def schematic(text: str = "schematic", at=None, color: str = cfg.MUTED) -> Text:
    """The small flag that marks a picture as an analogy or a sketch."""
    flag = txt(text, cfg.FONT["tiny"], color)
    if at is not None:
        flag.move_to(at)
    return flag


class Starfield(_LiveMixin, VGroup):
    """Faint twinkling stars over the whole frame; ``drift`` slides the sky sideways."""

    def __init__(self, count: int = 190, *, seed: int = cfg.SEED, drift: float = 0.0, presence: float = 1.0,
                 width: float = 19.0, height: float = 11.0) -> None:
        super().__init__()
        rng = np.random.default_rng(seed)
        self.base = np.column_stack([rng.uniform(-width / 2, width / 2, count),
                                     rng.uniform(-height / 2, height / 2, count), np.zeros(count)])
        self.size = 0.012 + 0.03 * rng.power(3.0, count)
        self.phase = rng.uniform(0, 2 * np.pi, count)
        self.sky_w, self.sky_h, self.drift = width, height, drift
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
        size = self.size * (0.8 + 0.2 * np.sin(1.7 * self.clock + self.phase)) * self.presence
        keep = size > 0.004
        self.core.points = _circle_points(pos[keep], size[keep], _TEMPLATE)
        self.glow.points = _circle_points(pos[keep], size[keep] * 2.4, _TEMPLATE)
        self.core.set_fill(opacity=0.85 * min(self.presence, 1))
        self.glow.set_fill(opacity=0.07 * min(self.presence, 1))
        return self


# ----------------------------------------------------------------------------
# Particles
# ----------------------------------------------------------------------------

PARTICLES: dict[str, tuple[str, str]] = {
    "e": (r"e^-", cfg.LEPTON), "mu": (r"\mu", cfg.LEPTON), "tau": (r"\tau", cfg.LEPTON),
    "nu": (r"\nu", cfg.LEPTON),
    "u": ("u", cfg.QUARK), "d": ("d", cfg.QUARK), "t": ("t", cfg.QUARK), "b": ("b", cfg.QUARK),
    "p": ("p", cfg.MATTER), "n": ("n", cfg.MATTER),
    "gamma": (r"\gamma", cfg.LIGHT), "g": ("g", cfg.STRONG),
    "W": ("W", cfg.WEAK), "Wp": ("W^+", cfg.WEAK), "Wm": ("W^-", cfg.WEAK), "Z": ("Z", cfg.WEAK),
    "H": ("H", cfg.HIGGS),
}


def token(kind: str, radius: float = 0.42, glow: float = 0.55, symbol: str | None = None,
          color: str | None = None) -> VGroup:
    """A particle: a polished bead carrying its symbol (colour = kind, see config)."""
    sym, base = PARTICLES.get(kind, (kind, cfg.WHITE))
    color = color or base
    ball = bead(ORIGIN, color, radius, glow=glow)
    ink = cfg.BG if mu.luminance(color) > 0.42 else cfg.WHITE
    label = MathTex(symbol or sym, color=ink, font_size=48)
    label.scale(min(1.05 * radius / max(label.height, 1e-6), 1.25 * radius / max(label.width, 1e-6)))
    label.move_to(ORIGIN + UP * 0.02 * radius)
    for member in label.get_family():
        member._is_decorative = True
    group = VGroup(ball, label)
    group.ball, group.label, group.bead_radius, group.tint = ball, label, radius, color
    return group


def photon_wave(a, b, color: str = cfg.LIGHT, *, cycles: float = 6, amp: float = 0.14, width: float = 5,
                phase: float = 0.0) -> VMobject:
    """A wavy photon line from a to b (Feynman-style)."""
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    d = b - a
    n = np.array([-d[1], d[0], 0.0]) / max(np.linalg.norm(d[:2]), 1e-9)
    pts = [a + d * u + n * amp * np.sin(2 * PI * cycles * u + phase) * min(1, 6 * u, 6 * (1 - u))
           for u in np.linspace(0, 1, 120)]
    return VMobject(stroke_color=color, stroke_width=width, fill_opacity=0).set_points_smoothly(pts)


def spring_line(a, b, color: str = cfg.STRONG, *, coils: int = 8, amp: float = 0.12, width: float = 4) -> VMobject:
    """A curly gluon line from a to b."""
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    d = b - a
    length = np.linalg.norm(d[:2])
    if length < 1e-6:
        return VMobject()
    t = d / length
    n = np.array([-t[1], t[0], 0.0])
    us = np.linspace(0, 1, 30 * coils)
    pts = [a + t * (u * length + amp * 0.9 * np.cos(2 * PI * coils * u) - amp * 0.9) + n * amp * np.sin(2 * PI * coils * u)
           for u in us]
    return VMobject(stroke_color=color, stroke_width=width, fill_opacity=0).set_points_smoothly(pts)


# ----------------------------------------------------------------------------
# The hero: the Higgs field sheet
# ----------------------------------------------------------------------------

LEVEL = 1.15   # world height drawn for the Higgs field's vacuum value above zero (schematic)


def moving_packet(x0: float, speed: float, t0: float, *, amp: float = 0.45, width: float = 0.7, k: float = 3.4,
                  z0: float = 0.0, fade_in: float = 0.6) -> Callable:
    """A ripple travelling along +x: one quantum drawn as a Gaussian wave packet."""
    def ripple(X: np.ndarray, Z: np.ndarray, clock: float) -> np.ndarray:
        age = clock - t0
        if age <= 0:
            return np.zeros_like(X)
        centre = x0 + speed * age
        return min(age / fade_in, 1.0) * packet(X, Z, centre, amp, k=k, width=width, z0=z0, phase=6.0 * age)
    return ripple


def ring_ripple(cx: float, cz: float, t0: float, *, amp: float = 0.55, speed: float = 2.2, width: float = 0.45,
                k: float = 4.0, decay: float = 0.25) -> Callable:
    """A circular ripple spreading from a struck point."""
    def ripple(X: np.ndarray, Z: np.ndarray, clock: float) -> np.ndarray:
        age = clock - t0
        if age <= 0:
            return np.zeros_like(X)
        r = np.sqrt((X - cx) ** 2 + (Z - cz) ** 2)
        s = speed * age
        envelope = np.exp(-((r - s) ** 2) / (2 * width**2)) / np.sqrt(1 + 0.6 * s)
        return amp * np.exp(-decay * age) * envelope * np.cos(k * (r - s)) * min(age / 0.25, 1.0)
    return ripple


def wobble(cx: float, cz: float, t0: float, *, amp: float = 0.5, width: float = 0.8, omega: float = 5.0,
           decay: float = 0.35) -> Callable:
    """A localized up-and-down oscillation of the sheet (the boson as a wobble in place)."""
    def ripple(X: np.ndarray, Z: np.ndarray, clock: float) -> np.ndarray:
        age = clock - t0
        if age <= 0:
            return np.zeros_like(X)
        bump = np.exp(-((X - cx) ** 2 + (Z - cz) ** 2) / (2 * width**2))
        return amp * np.exp(-decay * age) * np.sin(omega * age) * bump
    return ripple


class HiggsSea:
    """The field sheet on a stage: ``level`` (in units of the vacuum value) and ripples are live.

    ``sea.level`` is a Knob (1 = today's vacuum value, 0 = zero field); ``sea.clock`` runs while
    the stage is shown; append functions to ``sea.ripples`` (see ``moving_packet``)."""

    def __init__(self, stage: Stage, *, level: float = 1.0, span_x: float = 7.0, span_z: float = 3.4,
                 nx: int = 58, nz: int = 17, swell: float = 0.06, color: str = cfg.HIGGS, zero_plane: bool = True,
                 opacity: float = 0.85, centre_x: float = 0.0, width: float = 2.0) -> None:
        self.stage = stage
        self.level, self.clock, self.swell = Knob(level), Knob(0.0), Knob(swell)
        self.ripples: list[Callable] = []
        self.span_x, self.span_z, self.centre_x = span_x, span_z, centre_x
        self._wave = None

        def height(X, Z):
            wave = np.zeros_like(X)
            for ripple in self.ripples:
                wave = wave + ripple(X, Z, self.clock.value)
            self._wave = wave
            return LEVEL * self.level.value + calm(X, Z, self.clock.value, self.swell.value) + wave

        def heat(X, Z):
            if self._wave is None:
                return np.zeros_like(X)
            return np.clip(np.abs(self._wave) / 0.35, 0, 1)

        self.zero = None
        if zero_plane:
            self.zero = Grid((centre_x, 0.0, 0.0), (1, 0, 0), (0, 0, 1), (-span_x, span_x), (-span_z, span_z),
                             step=span_z / 3, major=0, color=cfg.MUTED, opacity=0.22, width=1.4)
            stage.add_body(self.zero)
        self.mesh = field_sheet(stage, height, color, span_x=span_x, span_z=span_z, nx=nx, nz=nz, heat=heat,
                                opacity=opacity, centre_x=centre_x, hot=cfg.WHITE, width=width)
        self.mesh.keep_in_frame = True
        drive(stage, self.clock, 1.0)

    def bodies(self) -> list:
        return [b for b in (self.zero, self.mesh) if b is not None]

    def height_at(self, x: float, z: float = 0.0) -> float:
        X, Z = np.array([[x]]), np.array([[z]])
        wave = sum((r(X, Z, self.clock.value) for r in self.ripples), np.zeros((1, 1)))
        return float(LEVEL * self.level.value + calm(X, Z, self.clock.value, self.swell.value)[0, 0] + wave[0, 0])

    def strike(self, cx: float = 0.0, cz: float = 0.0, delay: float = 0.0, **kwargs) -> None:
        self.ripples.append(ring_ripple(cx, cz, self.clock.value + delay, **kwargs))

    def launch(self, x0: float, speed: float = 2.0, delay: float = 0.0, **kwargs) -> None:
        self.ripples.append(moving_packet(x0, speed, self.clock.value + delay, **kwargs))


def sea_stage(at=ORIGIN, *, zoom: float = 0.9, yaw: float = -0.35, pitch: float = 0.42, level: float = 1.0,
              **kwargs) -> tuple[Stage, HiggsSea]:
    if zoom > 0.8:
        kwargs.setdefault("span_x", 5.3)
        kwargs.setdefault("span_z", 2.7)
    stage = Stage(at, zoom=zoom, yaw=yaw, pitch=pitch, sway=0.04, distance=24)
    sea = HiggsSea(stage, level=level, **kwargs)
    return stage, sea


def level_marker(stage: Stage, sea: HiggsSea, x: float, z: float = 0.0, label: str = "not zero",
                 color: str = cfg.HIGGS) -> SimpleNamespace:
    """A vertical bracket from the zero plane up to the sheet, with a label pinned to its middle."""
    top = lambda: np.array([x, LEVEL * sea.level.value, z])  # noqa: E731
    bar = Curve(lambda: np.array([[x, 0.0, z], top()]), color, width=4.0)
    foot = Ball(np.array([x, 0.0, z]), 0.07, cfg.MUTED)
    head = Ball(top, 0.09, color)
    stage.add_body(bar, foot, head)
    tag = Tag(txt(label, cfg.FONT["label"], color), lambda: np.array([x, LEVEL * sea.level.value / 2, z]),
              RIGHT * 1.25)
    stage.add_overlay(tag)
    hidden(bar, foot, head, tag)
    return SimpleNamespace(bar=bar, foot=foot, head=head, tag=tag, items=(bar, foot, head, tag))


# ----------------------------------------------------------------------------
# The Mexican hat
# ----------------------------------------------------------------------------


def hat_surface(stage: Stage, shape: Callable[[np.ndarray], np.ndarray], *, r_max: float = 1.45,
                scale_xz: float = 2.3, scale_y: float = 1.5, rings: int = 16, spokes: int = 44,
                color: str = cfg.HIGGS, opacity: float = 0.8, glow_low: bool = True) -> Mesh:
    """A live polar wireframe y = scale_y · shape(r) over r ≤ r_max (r in units of the vacuum value).
    The lowest ground glows, so the valley (or the bottom of a bowl) is always visible."""
    rs = np.linspace(0.0, r_max, rings)
    th = np.linspace(0, 2 * np.pi, spokes + 1)
    R_, T_ = np.meshgrid(rs, th)
    cache: dict[str, np.ndarray] = {}

    def grid() -> np.ndarray:
        h = np.asarray(shape(R_), dtype=float)
        cache["h"] = h
        return np.stack([scale_xz * R_ * np.cos(T_), scale_y * h, scale_xz * R_ * np.sin(T_)], axis=-1)

    def heat() -> np.ndarray:
        h = cache.get("h")
        if h is None:
            return np.zeros_like(R_)
        low = h.min()
        return np.clip(1 - (h - low) / 0.35, 0, 1) if glow_low else np.zeros_like(R_)

    mesh = Mesh(grid, color, heat=heat, hot=cfg.WHITE, width=2.0, opacity=opacity, glow=True)
    mesh.shape, mesh.scale_xz, mesh.scale_y = shape, scale_xz, scale_y
    stage.add_body(mesh)
    return mesh


def on_hat(mesh: Mesh, r: Callable[[], float], theta: Callable[[], float], lift: float = 0.26) -> Callable[[], np.ndarray]:
    """A live world point on the hat's surface at polar (r, theta), offset along its normal by a ball's radius."""
    def where() -> np.ndarray:
        rr, tt = float(r()), float(theta())
        y = mesh.scale_y * float(np.asarray(mesh.shape(np.array([abs(rr)])))[0])
        # Offset along the surface normal, so the ball touches a sloping wall.
        eps = 1e-4
        slope = mesh.scale_y * float((mesh.shape(np.array([abs(rr) + eps]))
                                     - mesh.shape(np.array([max(0., abs(rr) - eps)])))[0]) / (2 * eps * mesh.scale_xz)
        slope *= np.sign(rr)
        normal = np.array([-slope * np.cos(tt), 1.0, -slope * np.sin(tt)])
        normal /= np.linalg.norm(normal)
        point = np.array([mesh.scale_xz * rr * np.cos(tt), y, mesh.scale_xz * rr * np.sin(tt)])
        return point + lift * normal
    return where


def hat_stage(at=ORIGIN, *, zoom: float = 1.0, yaw: float = 0.3, pitch: float = 0.5,
              shape: Callable | None = None, **kwargs) -> tuple[Stage, Mesh]:
    stage = Stage(at, zoom=zoom, yaw=yaw, pitch=pitch, sway=0.03, distance=22)
    mesh = hat_surface(stage, shape or (lambda r: pm.hat(r) - 1.0), **kwargs)
    return stage, mesh


def landscape_curve(axes: Axes, f: Callable[[float], float], x_from: float, x_to: float,
                    color: str = cfg.HIGGS) -> VGroup:
    return curve_on(axes, f, x_from, x_to, color, width=6, samples=160)


# ----------------------------------------------------------------------------
# Everyday figures
# ----------------------------------------------------------------------------


def person(height: float = 1.6, color: str = cfg.WHITE, arms_up: float = 0.0) -> VGroup:
    """A simple standing figure (head, torso, arms, legs), centred at the origin."""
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


def astronaut(height: float = 1.6, suit: str = cfg.WHITE, visor: str = cfg.GOLD) -> VGroup:
    """A small stylised astronaut, centred at the origin."""
    dark = mu.shade(suit, 0.62)
    pack = RoundedRectangle(width=0.56, height=0.62, corner_radius=0.1, stroke_width=0, fill_color=dark,
                            fill_opacity=1).shift(UP * 0.05 + LEFT * 0.06)
    torso = RoundedRectangle(width=0.5, height=0.62, corner_radius=0.16, stroke_color=dark, stroke_width=2,
                             fill_color=suit, fill_opacity=1).shift(UP * 0.02)
    helmet = Circle(radius=0.25, stroke_color=dark, stroke_width=2, fill_color=suit, fill_opacity=1).shift(UP * 0.52)
    face = Ellipse(width=0.32, height=0.22, stroke_width=0, fill_color=visor, fill_opacity=1).shift(UP * 0.54 + RIGHT * 0.04)
    arm_l = RoundedRectangle(width=0.15, height=0.5, corner_radius=0.07, stroke_color=dark, stroke_width=2, fill_color=suit,
                             fill_opacity=1).rotate(0.5).shift(LEFT * 0.33 + DOWN * 0.02)
    arm_r = arm_l.copy().rotate(-1.0).shift(RIGHT * 0.66)
    leg_l = RoundedRectangle(width=0.17, height=0.55, corner_radius=0.08, stroke_color=dark, stroke_width=2,
                             fill_color=suit, fill_opacity=1).shift(DOWN * 0.52 + LEFT * 0.12).rotate(0.1)
    leg_r = leg_l.copy().rotate(-0.2).shift(RIGHT * 0.26)
    figure = VGroup(pack, leg_l, leg_r, arm_l, arm_r, torso, helmet, face)
    figure.scale_to_fit_height(height)
    figure.move_to(ORIGIN)
    return figure


def bowling_ball(radius: float = 0.5) -> VGroup:
    ball = bead(ORIGIN, "#3B4C8C", radius)
    holes = VGroup(*[Circle(radius=radius * 0.09, stroke_width=0, fill_color=cfg.BG, fill_opacity=0.9).move_to(p)
                     for p in (radius * np.array([0.05, 0.42, 0]), radius * np.array([0.3, 0.28, 0]),
                               radius * np.array([0.12, 0.05, 0]))])
    return VGroup(ball, holes)


def cart(color: str = cfg.STEEL, load: int = 0, width: float = 1.6) -> VGroup:
    """A side-view shopping cart; ``load`` stacks that many coral boxes inside."""
    basket = Polygon([-width / 2, 0.75, 0], [width / 2, 0.75, 0], [width / 2 - 0.18, 0.05, 0], [-width / 2 + 0.1, 0.05, 0],
                     stroke_color=color, stroke_width=5, fill_color=cfg.PANEL, fill_opacity=0.6)
    bars = VGroup(*[Line([x, 0.08, 0], [x + 0.05, 0.72, 0], stroke_color=color, stroke_width=2, stroke_opacity=0.6)
                    for x in np.linspace(-width / 2 + 0.3, width / 2 - 0.3, 5)])
    handle = Line([-width / 2, 0.75, 0], [-width / 2 - 0.35, 1.05, 0], stroke_color=color, stroke_width=5)
    wheels = VGroup(*[Circle(radius=0.13, stroke_color=color, stroke_width=4, fill_color=cfg.BG, fill_opacity=1)
                      .move_to([x, -0.13, 0]) for x in (-width / 2 + 0.25, width / 2 - 0.3)])
    boxes = VGroup()
    for k in range(load):
        row, col = divmod(k, 3)
        boxes.add(RoundedRectangle(width=0.38, height=0.32, corner_radius=0.05, stroke_color=mu.shade(cfg.CORAL, 0.6),
                                   stroke_width=2, fill_color=cfg.CORAL, fill_opacity=1)
                  .move_to([-width / 2 + 0.42 + 0.42 * col, 0.24 + 0.34 * row, 0]))
    group = VGroup(boxes, basket, bars, handle, wheels)
    group.wheels = wheels
    return group


def beam_balance(tilt: Knob, *, at=ORIGIN, span: float = 5.0, color: str = cfg.STEEL) -> VGroup:
    """A beam balance whose beam turns by ``tilt.value`` radians (positive: right pan goes down).
    ``.pan_point(side)`` gives where something on the left (-1) or right (+1) pan sits."""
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


def timeline(years: Sequence[int], *, x0: float = -6.4, x1: float = 6.4, y: float = -2.2,
             color: str = cfg.CYAN, xs: Sequence[float] | None = None) -> VGroup:
    """A glowing horizontal time axis with a node and a year label at each year."""
    line = Line([x0, y, 0], [x1, y, 0], stroke_color=color, stroke_width=5)
    glow = line.copy().set_stroke(color, width=16, opacity=0.14)
    xs = list(xs) if xs is not None else list(np.linspace(x0 + 0.8, x1 - 0.8, len(years)))
    nodes, labels = VGroup(), VGroup()
    for x, year in zip(xs, years):
        nodes.add(glow_dot([x, y, 0], cfg.GOLD, 0.1))
        labels.add(txt(str(year), cfg.FONT["small"], cfg.GOLD).next_to([x, y, 0], DOWN, buff=0.28))
    group = VGroup(glow, line, nodes, labels)
    group.nodes, group.labels, group.xs, group.line = nodes, labels, xs, line
    return group


def book_cover(title_lines: Sequence[str], author: str, year: int, *, height: float = 3.6) -> VGroup:
    """A drawn book (not a reproduction of the real cover)."""
    w = height * 0.68
    cover = RoundedRectangle(width=w, height=height, corner_radius=0.08, stroke_color=cfg.GOLD, stroke_width=3,
                             fill_color="#1B1033", fill_opacity=1)
    spine = Rectangle(width=0.16, height=height, stroke_width=0, fill_color=cfg.GOLD, fill_opacity=0.8)
    spine.next_to(cover, LEFT, buff=0)
    lines = VGroup(*[txt(t, 40, cfg.GOLD) for t in title_lines]).arrange(DOWN, buff=0.12)
    fit_width(lines, w - 0.4)
    lines.move_to(cover.get_center() + UP * height * 0.18)
    rule = Line(LEFT * (w / 2 - 0.4), RIGHT * (w / 2 - 0.4), stroke_color=cfg.GOLD, stroke_width=2).next_to(lines, DOWN, buff=0.3)
    by = txt(author, cfg.FONT["tiny"], cfg.WHITE).next_to(rule, DOWN, buff=0.25)
    fit_width(by, w - 0.4)
    when = txt(str(year), cfg.FONT["tiny"], cfg.MUTED).move_to(cover.get_bottom() + UP * 0.4)
    return VGroup(spine, cover, lines, rule, by, when)


# ----------------------------------------------------------------------------
# Matter up close
# ----------------------------------------------------------------------------


def proton_view(centre, radius: float, clock: Knob | None = None, *, seed: int = 5, quark_radius: float | None = None) -> VGroup:
    """A schematic proton: a rose strong-force cloud with two up quarks and one down quark joined by
    curly gluon lines. With a ``clock`` the quarks jiggle and the gluons follow (a picture, not a computed field)."""
    centre = np.asarray(centre, dtype=float)
    cloud = VGroup(*[Circle(radius=radius * f, stroke_width=0, fill_color=cfg.STRONG, fill_opacity=0.075)
                     for f in np.linspace(1.0, 0.3, 8)]).move_to(centre)
    rim = Circle(radius=radius, stroke_color=cfg.STRONG, stroke_width=2, stroke_opacity=0.5).move_to(centre)
    rng = np.random.default_rng(cfg.SEED + seed)
    phases = rng.uniform(0, 2 * np.pi, (3, 2))
    rq = quark_radius or radius * 0.17
    angles = (PI / 2, PI / 2 + 2 * PI / 3, PI / 2 + 4 * PI / 3)

    def spot(i: int) -> np.ndarray:
        base = rim.get_center() + radius * 0.45 * np.array([np.cos(angles[i]), np.sin(angles[i]), 0])   # follows a moving proton
        if clock is None:
            return base
        c = clock.value
        return base + radius * 0.12 * np.array([np.sin(2.3 * c + phases[i, 0]), np.cos(1.9 * c + phases[i, 1]), 0])

    quarks = VGroup(*[token(k, rq, glow=0.6) for k in ("u", "u", "d")])
    for i, q in enumerate(quarks):
        q.move_to(spot(i))
        if clock is not None:
            q.add_updater(lambda m, i=i: m.move_to(spot(i)))

    def strings_now() -> VGroup:
        g = VGroup()
        for i in range(3):
            a, b = spot(i), spot((i + 1) % 3)
            d = b - a
            n = np.linalg.norm(d)
            u = d / max(n, 1e-6)
            a2, b2 = a + u * rq * 0.95, b - u * rq * 0.95
            g.add(spring_line(a2, b2, cfg.STRONG, coils=7, amp=radius * 0.05, width=3.5))
        return g

    strings = strings_now()
    if clock is not None:
        strings.add_updater(lambda m: m.become(strings_now()))
    group = VGroup(cloud, rim, strings, quarks)
    group.cloud, group.rim, group.strings, group.quarks = cloud, rim, strings, quarks
    return group


def atom_view(centre, radius: float, *, cloud_color: str = cfg.LEPTON, nucleus_color: str = cfg.MATTER,
              nucleus: float = 0.12) -> VGroup:
    """A schematic atom: a soft electron cloud around a tiny nucleus (not to scale)."""
    centre = np.asarray(centre, dtype=float)
    cloud = halo(radius, cloud_color, layers=10, peak_opacity=0.2).move_to(centre)
    shell = Circle(radius=radius * 0.98, stroke_color=cloud_color, stroke_width=1.5, stroke_opacity=0.35).move_to(centre)
    core = bead(centre, nucleus_color, nucleus, glow=0.8)
    group = VGroup(cloud, shell, core)
    group.cloud, group.core = cloud, core
    return group


# ----------------------------------------------------------------------------
# The collider
# ----------------------------------------------------------------------------

# Interaction points, as angles around the ring (seen from above): the eight LHC
# "points" are evenly spaced; ATLAS is point 1, ALICE 2, CMS 5 and LHCb 8.
IP_ANGLES = {"ATLAS": -PI / 2, "ALICE": -PI / 2 - PI / 4, "CMS": PI / 2, "LHCb": -PI / 2 + PI / 4}


def lhc_ring(stage: Stage, clock: Knob, *, radius: float = 3.2, depth: float = 0.0, bunches: int = 10,
             beam_speed: float = 0.9, ground: bool = True) -> SimpleNamespace:
    """Beam pipes through hollow detectors, with local occlusion as the camera turns."""
    th = np.linspace(0, 2 * np.pi, 160, endpoint=False)
    circle = np.column_stack([radius * np.cos(th), np.full_like(th, depth), radius * np.sin(th)])
    barrels = []
    tube = ColliderTube(circle, cfg.STEEL, width=13, closed=True, detectors=barrels)
    stage.add_body(tube)
    surface = None
    if ground:
        surface = Grid((0, depth + 1.3, 0), (1, 0, 0), (0, 0, 1), (-radius * 1.5, radius * 1.5),
                       (-radius * 1.5, radius * 1.5), step=radius / 3, major=3, color=cfg.EARTH_GREEN, opacity=0.22)
        surface.bias = -1000.  # The transparent ground reference stays behind the apparatus.
        stage.add_body(surface)
    offsets = np.linspace(0, 2 * np.pi, bunches, endpoint=False)

    def beam(direction: int, dr: float):
        def points() -> np.ndarray:
            a = offsets + direction * beam_speed * clock.value
            return np.column_stack([(radius + dr) * np.cos(a), np.full(bunches, depth), (radius + dr) * np.sin(a)])
        return points

    beam_a = ColliderBunches(beam(+1, 0.06), cfg.CORAL, radius=0.07, reach=2.4, detectors=barrels)
    beam_b = ColliderBunches(beam(-1, -0.06), cfg.ROSE, radius=0.07, reach=2.4, detectors=barrels)
    stage.add_body(beam_a, beam_b)
    detectors, tags = {}, {}
    for name, angle in IP_ANGLES.items():
        big = name in ("ATLAS", "CMS")
        where = np.array([radius * np.cos(angle), depth, radius * np.sin(angle)])
        det = ColliderDetector(where, 0.42 if big else 0.28, 0.32 if big else 0.22, cfg.MEASURE if big else cfg.GRAY,
                               axis=(-np.sin(angle), 0.0, np.cos(angle)), bore_radius=0.20 if big else 0.16)
        barrels.append(det)
        stage.add_body(det)
        detectors[name] = det
        tag = Tag(txt(name, cfg.FONT["label"] if big else cfg.FONT["tiny"], cfg.MEASURE if big else cfg.MUTED),
                  where + np.array([0, 0.7 if big else 0.55, 0]))
        stage.add_overlay(tag)
        tags[name] = tag
    return SimpleNamespace(tube=tube, ground=surface, beams=(beam_a, beam_b), detectors=detectors, tags=tags,
                           radius=radius, depth=depth)


# ----------------------------------------------------------------------------
# Detectors and tracks (transverse view, schematic proportions after CMS)
# ----------------------------------------------------------------------------

DETECTOR_M = {"pipe": 0.05, "tracker": 1.15, "ecal": (1.29, 1.75), "hcal": (1.8, 2.9), "magnet": (2.95, 3.25),
              "muon": (4.0, 7.4)}


def detector_view(at=ORIGIN, scale: float = 0.46, *, labels: bool = True) -> VGroup:
    """Concentric layers of a collider detector seen down the beam: tracker, calorimeters, magnet, muon chambers."""
    at = np.asarray(at, dtype=float)
    m = DETECTOR_M

    def ring(r0: float, r1: float, color: str, opacity: float) -> VMobject:
        return Annulus(inner_radius=r0 * scale, outer_radius=r1 * scale, stroke_width=0, fill_color=color,
                       fill_opacity=opacity).move_to(at)

    tracker = VGroup(*[Circle(radius=r * scale, stroke_color=cfg.MEASURE, stroke_width=1.6, stroke_opacity=0.45).move_to(at)
                       for r in np.linspace(0.12, m["tracker"], 9)])
    ecal = ring(*m["ecal"], "#2E6F6A", 0.55)
    hcal = ring(*m["hcal"], "#2A4E6E", 0.6)
    magnet = ring(*m["magnet"], cfg.GRAY, 0.45)
    muon = VGroup()
    for k, (r0, r1) in enumerate(((4.0, 4.6), (5.1, 5.7), (6.2, 6.8))):
        for j in range(12):
            a0 = 2 * PI * j / 12 + 0.05
            muon.add(AnnularSector(inner_radius=r0 * scale, outer_radius=r1 * scale, angle=2 * PI / 12 - 0.1,
                                   start_angle=a0, arc_center=at, stroke_width=0, fill_color="#4B3F73",
                                   fill_opacity=0.7))
    pipe = Circle(radius=0.05 * scale + 0.03, stroke_color=cfg.WHITE, stroke_width=2).move_to(at)
    group = VGroup(muon, magnet, hcal, ecal, tracker, pipe)
    group.parts = SimpleNamespace(muon=muon, magnet=magnet, hcal=hcal, ecal=ecal, tracker=tracker, pipe=pipe)
    group.centre, group.unit = at, scale   # never .scale: it would shadow Mobject.scale
    group.keep_in_frame = True
    return group


def track_path(view: VGroup, pt: float, phi0: float, charge: int, length_m: float) -> np.ndarray:
    """Screen points of a charged track (computed helix in the 3.8 T field)."""
    path = pm.helix_track(pt, phi0, charge, length_m, samples=80)
    return np.column_stack([path * view.unit, np.zeros(len(path))]) + view.centre


def track_line(view: VGroup, pt: float, phi0: float, charge: int, length_m: float, color: str = cfg.MEASURE,
               width: float = 3.0, glow: bool = True) -> VGroup:
    pts = track_path(view, pt, phi0, charge, length_m)
    core = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0).set_points_smoothly(pts)
    g = VGroup()
    if glow:
        g.add(core.copy().set_stroke(color, width=width * 3.4, opacity=0.16))
    g.add(core)
    g.core = core
    return g


def photon_ray(view: VGroup, phi: float, color: str = cfg.LIGHT, energy: float = 1.0) -> VGroup:
    """A photon: a dashed gold line from the collision to the electromagnetic calorimeter, where it deposits a tower."""
    r0, r1 = DETECTOR_M["ecal"]
    d = np.array([np.cos(phi), np.sin(phi), 0.0])
    a, b = view.centre, view.centre + d * r0 * view.unit
    line = dashed_path(a, b, color, width=5, opacity=1.0, dash=0.1)
    glow = Line(a, b, stroke_color=color, stroke_width=14, stroke_opacity=0.14)
    depth = (r1 - r0) * view.unit * (0.5 + 0.5 * min(energy, 1.0))
    tower = Polygon(*[view.centre + (r0 * view.unit + (0 if k in (0, 3) else depth)) *
                      np.array([np.cos(phi + s), np.sin(phi + s), 0]) for k, s in enumerate((-0.07, -0.07, 0.07, 0.07))],
                    stroke_color=mu.mix(color, cfg.WHITE, 0.4), stroke_width=2, fill_color=color, fill_opacity=0.9)
    group = VGroup(glow, line, tower)
    group.line, group.tower = line, tower
    return group


def soft_tracks(view: VGroup, count: int, seed: int, *, color: str = cfg.MEASURE) -> VGroup:
    """Low-momentum debris from the rest of the collision: tracks that curl inside the tracker."""
    rng = np.random.default_rng(cfg.SEED + seed)
    g = VGroup()
    for _ in range(count):
        pt = rng.uniform(0.4, 2.5)
        phi = rng.uniform(0, 2 * np.pi)
        charge = int(rng.choice([-1, 1]))
        length = min(DETECTOR_M["tracker"] * 1.05, np.pi * pm.curvature_radius_m(pt) * 0.95)
        g.add(track_line(view, pt, phi, charge, length, cfg.MEASURE, width=2.0, glow=False).set_opacity(0.7))
    return g


# ----------------------------------------------------------------------------
# Data: the simulated diphoton spectrum
# ----------------------------------------------------------------------------


class MassHistogram(_LiveMixin, VGroup):
    """Data points with error bars over 100–160 GeV, filling as ``fraction`` grows (0..1).

    Simulated with ``pm.histogram_events`` (illustrative shapes, not experiment data);
    ``show_fit`` draws the expected background (dashed) and background + signal."""

    def __init__(self, *, at=ORIGIN, width: float = 9.0, height: float = 4.6, seed: int = 11, fraction: float = 0.0,
                 ymax: float | None = None) -> None:
        super().__init__()
        self.seed, self.fraction = seed, float(fraction)
        self.fit_alpha = 0.0
        lo, hi = pm.HIST_RANGE
        bkg, sig = pm.histogram_events(cfg.SEED + seed, 1.0)
        rng = np.random.default_rng(cfg.SEED + seed + 1)
        self.bkg, self.sig = rng.permutation(bkg), rng.permutation(sig)
        self.edges = np.arange(lo, hi + pm.HIST_BIN / 2, pm.HIST_BIN)
        centres, full = pm.histogram_counts(cfg.SEED + seed, 1.0)
        top = ymax or float(full.max()) * 1.2
        self.axes = plot_axes((lo, hi + 2, 10), (0, top, top / 4), x_length=width, y_length=height, at=at,
                              x_label=r"m_{\gamma\gamma}", y_label=r"\text{events}", x_ticks=(110, 125, 140, 155),
                              x_color=cfg.MEASURE, y_color=cfg.MEASURE)
        self.top = top
        self.data_dots = VMobject(stroke_width=0, fill_color=cfg.WHITE, fill_opacity=1)
        self.bars = VMobject(stroke_color=cfg.WHITE, stroke_width=2.5, fill_opacity=0)
        self.bkg_curve = VMobject(stroke_color=cfg.MEASURE, stroke_width=4, fill_opacity=0)
        self.sig_curve = VMobject(stroke_color=cfg.HIGGS, stroke_width=5, fill_opacity=0)
        self.add(self.axes, self.bkg_curve, self.sig_curve, self.bars, self.data_dots)
        self.refresh()
        self.add_updater(lambda m: m.refresh() if m._live else None)

    def tween(self, name: str, value: float, **kwargs) -> Param:
        return Param(self, lambda: getattr(self, name), lambda v: setattr(self, name, v), value, **kwargs)

    def counts(self) -> np.ndarray:
        f = float(np.clip(self.fraction, 0, 1))
        data = np.concatenate([self.bkg[: int(len(self.bkg) * f)], self.sig[: int(len(self.sig) * f)]])
        return np.histogram(data, self.edges)[0]

    def refresh(self) -> "MassHistogram":
        f = float(np.clip(self.fraction, 0, 1))
        counts = self.counts()
        centres = (self.edges[:-1] + self.edges[1:]) / 2
        if f <= 1e-4:
            self.data_dots.points = np.zeros((0, 3))
            self.bars.points = np.zeros((0, 3))
        else:
            pts = np.array([self.axes.c2p(m, min(c, self.top)) for m, c in zip(centres, counts)])
            self.data_dots.points = _circle_points(pts, np.full(len(pts), 0.055), _TEMPLATE)
            segs = []
            for m, c in zip(centres, counts):
                e = np.sqrt(max(c, 1))
                segs += [self.axes.c2p(m, max(c - e, 0)), self.axes.c2p(m, min(c + e, self.top))]
            self.bars.points = _segments_as_points(np.array(segs))
        ms = np.linspace(self.edges[0], self.edges[-1], 160)
        bk = pm.background_curve(ms, f)
        _, s_total = pm.histogram_totals()
        signal = f * s_total * pm.HIST_BIN * pm.normal_pdf((ms - pm.MASS_MEV["higgs"] / 1000) / pm.RESOLUTION_GEV) / pm.RESOLUTION_GEV
        if f > 1e-4:
            self.bkg_curve.set_points_as_corners([self.axes.c2p(m, min(y, self.top)) for m, y in zip(ms, bk)])
            self.sig_curve.set_points_as_corners([self.axes.c2p(m, min(y, self.top)) for m, y in zip(ms, bk + signal)])
        else:
            self.bkg_curve.points = np.zeros((0, 3))
            self.sig_curve.points = np.zeros((0, 3))
        self.bkg_curve.set_stroke(opacity=self.fit_alpha)
        self.sig_curve.set_stroke(opacity=self.fit_alpha)
        return self


# ----------------------------------------------------------------------------
# Spins (the magnet), the pencil, title
# ----------------------------------------------------------------------------


def spin_field(rows: int, cols: int, *, at=ORIGIN, spacing: float = 0.78, seed: int = 21, length: float = 0.55,
               color: str = cfg.LEPTON) -> SimpleNamespace:
    """A grid of little magnets (arrows). ``order`` (0..1) relaxes them from random angles to one shared,
    seeded direction, nucleating from a seed point outward (schematic picture of a cooling magnet)."""
    rng = np.random.default_rng(cfg.SEED + seed)
    at = np.asarray(at, dtype=float)
    xs = (np.arange(cols) - (cols - 1) / 2) * spacing
    ys = (np.arange(rows) - (rows - 1) / 2) * spacing
    centres = np.array([[x, y, 0.0] for y in ys for x in xs]) + at
    start = rng.uniform(-np.pi, np.pi, len(centres))
    final = float(rng.uniform(-np.pi, np.pi))
    nucleus = centres[rng.integers(len(centres))]
    dist = np.linalg.norm(centres - nucleus, axis=1)
    delay = 0.6 * dist / max(dist.max(), 1e-6)
    holder = SimpleNamespace(order=Knob(0.0), jitter=Knob(1.0), clock=Knob(0.0), final=final, centres=centres)
    phases = rng.uniform(0, 2 * np.pi, len(centres))

    def angles() -> np.ndarray:
        s = np.clip((holder.order.value - delay) / 0.4, 0, 1)
        s = s * s * (3 - 2 * s)
        diff = (final - start + np.pi) % (2 * np.pi) - np.pi
        base = start + s * diff
        shake = holder.jitter.value * 0.35 * np.sin(3.1 * holder.clock.value + phases) * (1 - s)
        return base + shake

    def build() -> VGroup:
        g = VGroup()
        for c, a in zip(centres, angles()):
            d = np.array([np.cos(a), np.sin(a), 0.0]) * length / 2
            outline = arrow_outline(c - d, c + d, 0.09, 0.2)
            g.add(Polygon(*outline[:-1], stroke_width=0, fill_color=color, fill_opacity=0.95))
        return g

    arrows = VGroup()
    arrows.become(build())
    arrows.add_updater(lambda m: m.become(build()))
    drive(arrows, holder.clock, 1.0)
    holder.arrows = arrows
    return holder


def pencil_body(stage: Stage, tilt: Callable[[], float], azimuth: Callable[[], float], *, length: float = 2.6,
                color: str = cfg.GOLD) -> SimpleNamespace:
    """A pencil standing on its tip at the origin of a stage, tilted by ``tilt`` toward ``azimuth``."""
    def axis() -> np.ndarray:
        t, a = float(tilt()), float(azimuth())
        return np.array([np.sin(t) * np.cos(a), np.cos(t), np.sin(t) * np.sin(a)])

    def lift() -> np.ndarray:
        return np.array([0.0, 0.08 * np.sin(float(tilt())), 0.0])

    shaft = Tube(lambda: np.array([lift() + axis() * length * 0.18, lift() + axis() * length]), color, width=20)
    tip = Tube(lambda: np.array([lift(), lift() + axis() * length * 0.18]), "#D8B48A", width=11)
    lead = Ball(lambda: lift(), 0.06, "#333A44")
    eraser = Ball(lambda: lift() + axis() * length * 1.02, 0.13, cfg.ROSE)
    shadow = Curve(lambda: np.array([[0, 0.002, 0], [axis()[0] * length, 0.002, axis()[2] * length]]),
                   cfg.BG, width=10, glow=False, opacity=0.6)
    stage.add_body(shadow, shaft, tip, lead, eraser)
    for b in (shaft, tip, lead, eraser):
        b.keep_in_frame = True
    return SimpleNamespace(shaft=shaft, tip=tip, lead=lead, eraser=eraser, shadow=shadow,
                           items=(shadow, shaft, tip, lead, eraser), axis=axis)


def film_title() -> VGroup:
    return title_card(cfg.PROJECT_TITLE, cfg.VIDEO_SUBTITLE)


def god_quote_mark(mob: Mobject) -> VGroup:
    return VGroup(txt("“", 60, cfg.GOLD).next_to(mob, LEFT, buff=0.06), txt("”", 60, cfg.GOLD).next_to(mob, RIGHT, buff=0.06))


__all__ = [name for name in dir() if not name.startswith("__")]
