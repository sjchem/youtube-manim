"""Props of the lesson: bottles of quantum dots, crystals drawn atom by atom,
electron clouds computed from ψ, waves with their own fill, and live drawings.

Every prop reads ``utils.sch_models``; ``utils.visual_contract_audit`` checks
the drawn geometry against the same model. Colour = quantity, see ``config.py``.

``Picture`` is a live raster image (crystals, clouds, a nebula). Set the
environment variable ``SCH_PICTURE_WIDTH`` to a small number to speed up audits.
"""

from __future__ import annotations

import os
from functools import lru_cache

from manim_scenes.common import *
from manim_scenes.stage3d import Body, Param, _LiveMixin, _circle_template, _polys_as_points, _segments_as_points, _value

BACK, TOP = -1e3, 1e3


def _rgb(colour: str) -> np.ndarray:
    return np.array(mu._hex_to_rgb(colour))


def _fill(m: VMobject, rgb, alpha: float) -> None:
    """set_fill without the colour parsing: these props repaint hundreds of shapes per frame."""
    m.fill_rgbas = np.array([[rgb[0], rgb[1], rgb[2], alpha]])


def _edge(m: VMobject, rgb, alpha: float) -> None:
    m.stroke_rgbas = np.array([[rgb[0], rgb[1], rgb[2], alpha]])



def _scale_opacity(mob: Mobject, alpha: float) -> None:
    for m in mob.family_members_with_points():
        if isinstance(m, VMobject):
            m.fill_rgbas[:, 3] *= alpha
            m.stroke_rgbas[:, 3] *= alpha
            if len(m.background_stroke_rgbas):
                m.background_stroke_rgbas[:, 3] *= alpha


class LiveDraw(_LiveMixin, VGroup):
    """Rebuilt from ``build()`` every frame, with an ``alpha`` the scene tweens
    via ``fade_to`` — never FadeIn a live object."""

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


def ghost(scene: Scene, *builds: Callable[[], Mobject]):
    """Add live drawings to the scene, invisible; bring them in with ``fade_to(1)``."""
    made = [LiveDraw(b, alpha=0.0) for b in builds]
    scene.add(*made)
    return made[0] if len(made) == 1 else made


def early(fraction: float = 0.25):
    """A rate function that finishes in the first ``fraction`` of a longer play."""
    return lambda a: smooth(min(a / fraction, 1.0))


def late(fraction: float = 0.25):
    """A rate function that waits, then runs in the last ``fraction`` of a longer play."""
    return lambda a: smooth(max((a - 1 + fraction) / fraction, 0.0))


class Clock:
    """Scene time, running at ``rate``: ``clock()`` in seconds. Hidden motor object."""

    def __init__(self, scene: Scene, rate: float = 1.0) -> None:
        self.t, self.rate = 0.0, rate
        self.motor = VMobject()
        self.motor.add_updater(self._step)
        scene.add(self.motor)

    def _step(self, mob, dt):
        self.t += self.rate * dt

    def __call__(self) -> float:
        return self.t

    def to(self, rate: float, **kwargs) -> Param:
        return Param(self.motor, lambda: self.rate, lambda v: setattr(self, "rate", v), rate, **kwargs)


_UNIT_CIRCLE = Circle(radius=1.0, num_components=5).points.copy()


def dots(points: np.ndarray, color: str, radius: float = 0.05, opacity: float = 1.0) -> VMobject:
    """Every point as a small disc, drawn as one filled mobject (screen coordinates)."""
    mob = VMobject(stroke_width=0, fill_color=color, fill_opacity=opacity)
    pts = np.asarray(points, dtype=float)
    if len(pts) == 0:
        return mob
    if pts.shape[1] == 2:
        pts = np.column_stack([pts, np.zeros(len(pts))])
    mob.points = (pts[:, None, :] + radius * _UNIT_CIRCLE[None, :, :]).reshape(-1, 3)
    return mob


def glowing_dots(points: np.ndarray, color: str, radius: float = 0.06, opacity: float = 1.0) -> VGroup:
    return VGroup(dots(points, color, radius * 2.6, 0.16 * opacity),
                  dots(points, mu.mix(color, cfg.WHITE, 0.3), radius, opacity))


def note(text: str, at=None, size: int | None = None) -> Text:
    """A muted honesty label: 'illustrative', 'slow motion', 'not to scale'."""
    label = txt(text, size or cfg.FONT["tiny"], cfg.MUTED)
    if at is not None:
        label.move_to(at)
    return label


def verdict(ok: bool, size: float = 0.26) -> Mobject:
    return check_mark(size) if ok else cross_mark(size * 0.9)


def portrait(key: str, name: str, years: str = "", height: float = 3.0, at=ORIGIN, color: str = cfg.GOLD) -> Group:
    """A round public-domain photograph in a glowing ring, with the name below. A Group: it holds an image."""
    image = ImageMobject(str(cfg.PROJECT_ROOT / "assets" / "images" / f"{key}.png")).set_height(height)
    ring = VGroup(*[Circle(radius=height / 2, stroke_color=color, stroke_width=w, stroke_opacity=o)
                    for w, o in ((18, 0.12), (10, 0.2), (4, 1.0))])
    label = VGroup(txt(name, cfg.FONT["label"], cfg.WHITE))
    if years:
        label.add(txt(years, cfg.FONT["tiny"], cfg.MUTED))
    label.arrange(DOWN, buff=0.12).next_to(ring, DOWN, buff=0.25)
    return Group(image, ring, label).move_to(at)



class Packets(Body):
    """Photons: short wiggles travelling along ``way``. ``heads()`` gives an (n, 3) array."""

    SAMPLES = 30

    def __init__(self, heads, way, color, *, length: float = 0.62, waves: float = 3.0, amp: float = 0.11,
                 width: float = 4.0, bias: float = TOP) -> None:
        super().__init__()
        self.heads, self.color, self.bias, self.length = heads, color, bias, length
        self.way = mu.unit(way)
        side = np.cross(self.way, [0.0, 0.0, 1.0])
        self.side = mu.unit(side if np.linalg.norm(side) > 1e-3 else [1.0, 0.0, 0.0])
        s = np.linspace(0, 1, self.SAMPLES)
        self.shape = (-self.way[None, :] * (s * length)[:, None]
                      + self.side[None, :] * (amp * np.sin(np.pi * s) ** 1.2 * np.sin(2 * np.pi * waves * s))[:, None])
        self.layers = [VMobject(stroke_width=w, fill_opacity=0) for w in (width * 4, width * 2.1, width)]
        self.alphas = (0.12, 0.25, 1.0)
        self.mob = VGroup(*self.layers)

    def place(self, stage, R, visibility) -> None:
        heads = np.asarray(_value(self.heads), dtype=float).reshape(-1, 3)
        self.depth_key = 0.0
        if len(heads) == 0:
            for m in self.layers:
                m.points = np.zeros((0, 3))
            return
        pts = (heads[:, None, :] + self.shape[None, :, :]).reshape(-1, 3)
        screen = stage.project(pts, R)[0].reshape(len(heads), self.SAMPLES, 3)
        pair = np.stack([screen[:, :-1], screen[:, 1:]], axis=2).reshape(-1, 3)
        path = _segments_as_points(pair)
        tint = _value(self.color)
        for m, a, c in zip(self.layers, self.alphas, (tint, tint, mu.mix(tint, cfg.WHITE, 0.35))):
            m.points = path
            m.set_stroke(c, opacity=a * visibility)



class Atoms(Body):
    """Solid little spheres, sorted one by one, so a crystal looks solid. ``light()``
    returns (colour, strength 0..1, centre, reach): atoms near the centre take its colour."""

    def __init__(self, points, color: str, radius: float, *, light=None, bias: float = 0.0) -> None:
        super().__init__()
        self.points = np.asarray(points, dtype=float)
        self.radius, self.light, self.bias = float(radius), light, bias
        self.base = _rgb(color)
        self.template = _circle_template(6)
        self.cells = [VGroup(*[VMobject(stroke_width=0) for _ in range(3)]) for _ in self.points]
        self.mob = VGroup(*self.cells)

    def tints(self) -> np.ndarray:
        """Colour of every atom under the present light."""
        out = np.repeat(self.base[None, :], len(self.points), axis=0)
        if self.light is None:
            return out
        hue, strength, centre, reach = self.light()
        glow = _rgb(hue)
        w = strength * np.exp(-(((self.points - np.asarray(centre)) ** 2).sum(axis=1)) / reach ** 2)
        return out * (1 - 0.85 * w[:, None]) + glow[None, :] * (0.95 * w[:, None])

    def place(self, stage, R, visibility) -> None:
        screen, size, depth = stage.project(self.points, R)
        self.depth_key = float(depth.mean())
        tints = np.clip(self.tints(), 0, 1)
        order = np.argsort(depth)
        for i, cell in enumerate(self.cells):
            r, c, rgb = self.radius * size[i], screen[i], tints[i]
            for m, scale, shift, shade in zip(cell, (1.0, 0.76, 0.26), (0.0, 0.17, 0.4), (0.42, 0.95, None)):
                m.points = self.template * r * scale + c + np.array([-shift, shift, 0]) * r
                _fill(m, rgb * shade if shade else (1.0, 1.0, 1.0), visibility * (1 if shade else 0.55))
        self.mob.submobjects = [self.cells[i] for i in order]


def slab(nx: int, ny: int, nz: int, step: float, top: float = 0.0) -> np.ndarray:
    """Centres of a crystal whose top layer lies at y = ``top``."""
    x, y, z = np.meshgrid((np.arange(nx) - (nx - 1) / 2) * step, top - np.arange(ny) * step,
                          (np.arange(nz) - (nz - 1) / 2) * step, indexing="ij")
    return np.column_stack([x.ravel(), y.ravel(), z.ravel()])


def sea(count: int, half, t: float, *, speed: float = 0.9, seed: int = 7) -> np.ndarray:
    """Loose electrons wandering in a box centred at 0: straight flights folded back at the walls."""
    rng = np.random.default_rng(cfg.SEED + seed)
    half = np.asarray(half, dtype=float)
    at = rng.uniform(-1, 1, (count, 3)) * half
    v = rng.normal(size=(count, 3))
    v *= speed / np.linalg.norm(v, axis=1, keepdims=True)
    u = (at + v * t + half) % (4 * half)
    return np.where(u > 2 * half, 4 * half - u, u) - half


class GlowDots(Body):
    """Glowing points of one colour (electrons): a soft disc and a bright core each."""

    def __init__(self, points, color: str = cfg.ELECTRON, radius: float = 0.07, *, bias: float = TOP, alpha: float = 1.0) -> None:
        super().__init__()
        self.points, self.radius, self.bias, self.alpha = points, radius, bias, alpha
        self.template = _circle_template(6)
        self.soft = VMobject(stroke_width=0, fill_color=color)
        self.mid = VMobject(stroke_width=0, fill_color=color)
        self.core = VMobject(stroke_width=0, fill_color=mu.mix(color, cfg.WHITE, 0.6))
        self.mob = VGroup(self.soft, self.mid, self.core)

    def place(self, stage, R, visibility) -> None:
        pts = np.asarray(_value(self.points), dtype=float).reshape(-1, 3)
        self.depth_key = 0.0
        if len(pts) == 0:
            for m in self.mob:
                m.points = np.zeros((0, 3))
            return
        screen, size, _ = stage.project(pts, R)
        r = float(_value(self.radius)) * size
        for m, k, a in ((self.soft, 2.6, 0.2), (self.mid, 1.0, 1.0), (self.core, 0.55, 1.0)):
            m.points = (self.template[None] * (r * k)[:, None, None] + screen[:, None, :]).reshape(-1, 3)
            m.set_fill(opacity=a * self.alpha * visibility)



def live_number(value: Callable[[], float], unit: str, at, *, decimals: int = 0, color: str = cfg.WHITE, size: int = 60) -> Callable[[], VGroup]:
    """Builder of a big centred number with a unit, e.g. '198 days'."""
    at = np.asarray(at, dtype=float)
    tail = txt(unit, int(size * 0.72), color)

    def build() -> VGroup:
        num = txt(rd.fixed(float(value()), decimals), size, color)
        row = VGroup(num, tail.copy()).arrange(RIGHT, buff=0.22, aligned_edge=DOWN)
        for member in row.get_family():
            member._tile_label = True
        return row.move_to(at)
    return build




# ----------------------------------------------------------------------------
# Waves on the page
# ----------------------------------------------------------------------------


def light(nm: float) -> str:
    return pm.colour(nm)


def curve(xs, ys, color: str, width: float = 6, *, glow: float = 1.0, opacity: float = 1.0) -> VGroup:
    """A glowing line through screen points."""
    pts = np.column_stack([xs, ys, np.zeros(len(xs))])
    out = VGroup()
    if glow:
        out.add(polyline(pts, color, width * 3.4, 0.10 * glow * opacity), polyline(pts, color, width * 1.9, 0.18 * glow * opacity))
    out.add(polyline(pts, mu.mix(color, cfg.WHITE, 0.22), width, opacity))
    return out


def area(xs, ys, base: float, color: str, opacity: float = 0.25) -> VMobject:
    """The region between a line and the level ``base``."""
    pts = [[xs[0], base, 0], *np.column_stack([xs, ys, np.zeros(len(xs))]), [xs[-1], base, 0]]
    return VMobject(stroke_width=0, fill_color=color, fill_opacity=opacity).set_points_as_corners([*pts, pts[0]])


def wave(xs, ys, base: float, color: str = cfg.ELECTRON, width: float = 6, fill: float = 0.22) -> VGroup:
    """ψ drawn about the level ``base``: a filled, glowing line."""
    return VGroup(area(xs, ys, base, color, fill), curve(xs, ys, color, width))


def wall(x: float, bottom: float, top: float, side: int, color: str = cfg.WALL, thick: float = 0.32) -> VGroup:
    """A wall of the box whose inner face is at ``x``; ``side`` −1 for the left wall, +1 for the right one."""
    body = Rectangle(width=thick, height=top - bottom, stroke_width=0, fill_color=color, fill_opacity=0.30).move_to([x + side * thick / 2, (top + bottom) / 2, 0])
    glow = Line([x, bottom, 0], [x, top, 0], stroke_color=color, stroke_width=16, stroke_opacity=0.16)
    face = Line([x, bottom, 0], [x, top, 0], stroke_color=color, stroke_width=6)
    return VGroup(body, glow, face)


def photon_wave(x0: float, x1: float, y: float, nm: float, t: float, *, amp: float = 0.26, waves: float | None = None, width: float = 5) -> VGroup:
    """A packet of light between two screen positions; its waves are spaced in proportion to the wavelength."""
    s = np.linspace(0, 1, 150)
    gap = 0.42 * nm / 550
    xs = x0 + (x1 - x0) * s
    env = np.sin(np.pi * s) ** 0.8
    return curve(xs, y + amp * env * np.sin(2 * np.pi * ((xs - x0) / gap - 1.6 * t)), light(nm), width)


def soft_edge(xs, a: float, b: float, width: float) -> np.ndarray:
    """1 inside (a, b), easing to 0 at both ends without a kink."""
    u = np.clip(np.minimum(np.asarray(xs) - a, b - np.asarray(xs)) / width, 0, 1)
    return u * u * (3 - 2 * u)


def tick_label(text: str, at, color: str = cfg.WHITE, size: int | None = None) -> Text:
    return txt(text, size or cfg.FONT["small"], color).move_to(at)


class LiveFace(Body):
    """A translucent polygon whose corners (a function) may move: the walls of a shrinking box."""

    def __init__(self, corners, color: str, opacity: float = 0.14, edge: float = 0.6, width: float = 3.0) -> None:
        super().__init__()
        self.corners, self.opacity, self.edge = corners, opacity, edge
        self.shape = VMobject(stroke_color=color, stroke_width=width, fill_color=color)
        self.mob = VGroup(self.shape)

    def place(self, stage, R, visibility) -> None:
        s, _, depth = stage.project(np.asarray(_value(self.corners), dtype=float), R)
        self.depth_key = float(depth.mean())
        self.shape.set_points_as_corners([*s, s[0]])
        self.shape.set_fill(opacity=self.opacity * visibility).set_stroke(opacity=self.edge * visibility)


# ----------------------------------------------------------------------------
# Live raster pictures
# ----------------------------------------------------------------------------


def picture_px(px: int) -> int:
    return min(px, int(os.environ.get("SCH_PICTURE_WIDTH", px)))


class Picture(_LiveMixin, ImageMobject):
    """An image rebuilt by ``draw(px) -> (px, px, 4) uint8`` every frame, with an ``alpha`` that scenes tween.
    Put it in a Group, never a VGroup."""

    def __init__(self, draw: Callable[[int], np.ndarray], side, at=ORIGIN, *, px: int = 420, alpha: float = 1.0, live: bool = True) -> None:
        self.draw, self.alpha, self.px = draw, float(alpha), picture_px(px)
        self.side_of, self.spot = side, at
        self.last = None
        super().__init__(np.zeros((self.px, self.px, 4), dtype=np.uint8))
        self.refresh()
        if live:
            self.add_updater(lambda m: m.refresh() if m._live else None)

    def refresh(self) -> "Picture":
        if self.alpha > 0.004:
            self.last = self.draw(self.px)
            out = self.last.copy()
            out[..., 3] = (out[..., 3] * min(self.alpha, 1.0)).astype(np.uint8)
        else:
            out = np.zeros((self.px, self.px, 4), dtype=np.uint8)
        self.pixel_array = out
        self.orig_alpha_pixel_array = out[..., 3].copy()
        half = float(_value(self.side_of)) / 2
        c = np.asarray(_value(self.spot), dtype=float)
        self.points = c + half * np.array([[-1, 1, 0], [1, 1, 0], [-1, -1, 0], [1, -1, 0]], dtype=float)
        return self

    def fade_to(self, value: float, **kwargs) -> Param:
        return Param(self, lambda: self.alpha, lambda v: setattr(self, "alpha", v), value, **kwargs)


def picture(scene: Scene, draw, side, at=ORIGIN, *, px: int = 420, alpha: float = 0.0) -> Picture:
    made = Picture(draw, side, at, px=px, alpha=alpha)
    scene.add(made)
    return made


# --- a crystal, atom by atom ------------------------------------------------------------------------------------------

_LIGHT_DIR = np.array([-0.45, 0.6, 0.66])
ATOM_R = 0.165                      # nm, drawn radius of an atom


@lru_cache(maxsize=64)
def _stamp(r: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(alpha, brightness, glint) of a lit sphere of pixel radius ``r``."""
    y, x = np.mgrid[-r - 1:r + 2, -r - 1:r + 2].astype(float)
    d = np.hypot(x, y) / max(r, 1)
    alpha = np.clip((1.0 - d) * r + 0.5, 0, 1)
    z = np.sqrt(np.clip(1 - d * d, 0, 1))
    lam = np.clip((x * _LIGHT_DIR[0] - y * _LIGHT_DIR[1]) / max(r, 1) + z * _LIGHT_DIR[2], 0, 1)
    return alpha, 0.24 + 0.86 * lam, 0.75 * lam ** 14


def crystal_pixels(size: float, turn: np.ndarray, px: int, half: float, *, glow: str | None = None, shine: float = 0.0) -> np.ndarray:
    """A round CdSe crystal of diameter ``size`` nm seen after rotation ``turn``; the picture spans ±``half`` nm."""
    pts, kind = pm.lattice(round(size, 2))
    far = np.linalg.norm(pts, axis=1)
    view = pts @ turn.T
    keep = (far > size / 2 - 0.62) & (view[:, 2] > -0.35)
    view, kind = view[keep], kind[keep]
    order = np.argsort(view[:, 2])
    unit = px / (2 * half)
    r = max(int(round(ATOM_R * unit)), 1)
    alpha, bright, glint = _stamp(r)
    rgb = np.array([_rgb(cfg.CADMIUM), _rgb(cfg.SELENIUM)])
    if glow is not None and shine > 0:
        rgb = rgb * (1 - 0.62 * shine) + _rgb(glow) * 0.62 * shine
    canvas = np.zeros((px, px, 3))
    cover = np.zeros((px, px))
    w = 2 * r + 3
    deep = 0.45 + 0.55 * np.clip((view[:, 2] + 0.35) / (size / 2 + 0.35), 0, 1)
    cols = np.rint(px / 2 + view[:, 0] * unit).astype(int) - r - 1
    rows = np.rint(px / 2 - view[:, 1] * unit).astype(int) - r - 1
    for i in order:
        a, b = rows[i], cols[i]
        if a < 0 or b < 0 or a + w > px or b + w > px:
            continue
        lit = rgb[kind[i]] * deep[i]
        cell = canvas[a:a + w, b:b + w]
        cell += alpha[..., None] * (np.minimum(lit * bright[..., None] + glint[..., None] * deep[i], 1) - cell)
        c = cover[a:a + w, b:b + w]
        c += alpha * (1 - c)
    if glow is not None and shine > 0:
        yy, xx = np.mgrid[0:px, 0:px]
        d = np.hypot(xx - px / 2, yy - px / 2) / unit / (size / 2)
        soft = 0.62 * shine * np.exp(-np.clip(d - 0.92, 0, None) * 2.6) * np.clip((half / (size / 2) - d) * 2.2, 0, 1)
        halo_part = soft * (1 - cover)
        total = cover + halo_part
        canvas = (canvas + _rgb(glow) * halo_part[..., None]) / np.maximum(total, 1e-6)[..., None]
        cover = total
    else:
        canvas = canvas / np.maximum(cover, 1e-6)[..., None]
    return (np.clip(np.dstack([canvas, cover]), 0, 1) * 255).astype(np.uint8)


# --- electron clouds -------------------------------------------------------------------------------------------------


def cloud_pixels(psi: Callable, turn: np.ndarray, px: int, half: float, *, plus: str = cfg.ELECTRON, minus: str = cfg.CHANCE,
                 gain: float = 1.0, depth: int = 44) -> np.ndarray:
    """|ψ|² seen through its whole depth. ``psi(x, y, z)`` is sampled along each line of sight; places where ψ > 0
    take the colour ``plus``, places where ψ < 0 the colour ``minus``; dense places turn white. ``gain`` = 1 makes the
    densest line of sight almost opaque."""
    s = (np.arange(px) + 0.5) / px * 2 - 1
    zs = np.linspace(-1, 1, depth)
    X, Y, Z = np.meshgrid(s * half, -s * half, zs * half, indexing="xy")
    back = turn                                  # world = view · R (R orthogonal)
    x, y, z = (back[0, k] * X + back[1, k] * Y + back[2, k] * Z for k in range(3))
    values = psi(x, y, z)
    dens = values * values
    up = np.where(values > 0, dens, 0).sum(axis=2)
    down = dens.sum(axis=2) - up
    total = up + down
    top = np.quantile(total, 0.997) + 1e-12
    opaque = 1 - np.exp(-3.0 * gain * total / top)
    share = up / np.maximum(total, 1e-12)
    rgb = _rgb(plus) * share[..., None] + _rgb(minus) * (1 - share[..., None])
    hot = np.clip(total / top - 0.45, 0, 1)[..., None] * 0.75
    rgb = rgb * (1 - hot) + hot
    return (np.clip(np.dstack([rgb, opaque]), 0, 1) * 255).astype(np.uint8)


def glow_pixels(color: str, px: int, power: float = 2.4, peak: float = 0.8) -> np.ndarray:
    """A soft round glow that reaches zero at the edge of the picture."""
    yy, xx = np.mgrid[0:px, 0:px]
    d = np.hypot(xx - (px - 1) / 2, yy - (px - 1) / 2) / (px / 2)
    a = peak * np.clip(1 - d, 0, 1) ** power
    return (np.dstack([np.broadcast_to(_rgb(color), (px, px, 3)), a]) * 255).astype(np.uint8)


def nebula_pixels(px: int, seed: int = 3) -> np.ndarray:
    """An illustrative cloud of hydrogen: smooth random folds, coloured by the 656 nm line, with stars."""
    from scipy.ndimage import gaussian_filter, zoom

    n = 256
    rng = np.random.default_rng(cfg.SEED + seed)
    field_ = np.zeros((n, n))
    for k in (40, 20, 10, 5, 2.5):
        g = gaussian_filter(rng.normal(size=(n, n)), k, mode="wrap")
        field_ += g / g.std() * k ** 0.75
    field_ = (field_ - field_.mean()) / field_.std()
    folds = np.exp(-np.abs(gaussian_filter(rng.normal(size=(n, n)), 15, mode="wrap") * 60) * 0.9)
    y, x = np.mgrid[-1:1:n * 1j, -1:1:n * 1j]
    edge = np.clip(1.15 - np.hypot(x, y * 1.15), 0, 1) ** 0.8
    dens = np.clip(0.50 + 0.36 * field_ + 0.30 * folds, 0, 1.6) * edge
    dens = np.clip(zoom(dens, px / n, order=3), 0, 1.6)[:px, :px]
    a = 1 - np.exp(-1.7 * dens)
    red, hot = _rgb(cfg.HYDROGEN_RED), np.array([1.0, 0.82, 0.80])
    mix = np.clip(dens - 0.72, 0, 1)[..., None]
    rgb = red * (0.45 + 0.75 * np.clip(dens, 0, 1))[..., None] * (1 - mix) + hot * mix
    alpha = 0.95 * a
    stars = rng.uniform(0, 1, (90, 3))
    yy, xx = np.mgrid[0:px, 0:px]
    for sx, sy, m in stars:
        cx, cy, r = sx * px, sy * px, px * (0.0014 + 0.0035 * m ** 5)
        x0, x1, y0, y1 = (int(max(c - 7 * r - 2, 0)) for c in (cx, cx + 14 * r + 4, cy, cy + 14 * r + 4))
        d2 = (xx[y0:y1, x0:x1] - cx) ** 2 + (yy[y0:y1, x0:x1] - cy) ** 2
        g = np.exp(-d2 / (2 * r * r)) + 0.25 * np.exp(-d2 / (18 * r * r))
        g = np.clip(g, 0, 1)
        rgb[y0:y1, x0:x1] = rgb[y0:y1, x0:x1] * (1 - g[..., None]) + g[..., None]
        alpha[y0:y1, x0:x1] = np.maximum(alpha[y0:y1, x0:x1], g)
    return (np.clip(np.dstack([rgb, alpha]), 0, 1) * 255).astype(np.uint8)


@lru_cache(maxsize=4)
def microscope_pixels(size: float, px: int, half: float) -> np.ndarray:
    """A simulated electron-microscope view: columns of atoms along [110], blurred, over a grainy film."""
    from scipy.ndimage import gaussian_filter

    pts, _ = pm.lattice(round(size, 2))
    u, v = np.array([1, -1, 0]) / np.sqrt(2), np.array([0, 0, 1.0])
    a = 0.42
    flat = np.column_stack([pts @ u, pts @ v]) @ np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
    img = np.histogram2d(-flat[:, 1], flat[:, 0], bins=px, range=[[-half, half]] * 2)[0]
    img = gaussian_filter(img, 0.062 * px / (2 * half))
    img = img / np.quantile(img[img > img.max() * 0.05], 0.97)
    rng = np.random.default_rng(cfg.SEED + 5)
    grain = gaussian_filter(rng.normal(size=(px, px)), px / 170)
    grain = grain / grain.std()
    tone = np.clip(0.20 + 0.055 * grain + 0.72 * img, 0, 1)
    rgb = np.stack([tone * 0.80, tone * 0.97, tone], axis=-1)
    return (np.dstack([rgb, np.ones((px, px))]) * 255).astype(np.uint8)


# ----------------------------------------------------------------------------
# Bottles of quantum dots
# ----------------------------------------------------------------------------


class Vial(Body):
    """A glass vial of glowing liquid standing on y = 0. ``shine()`` (0..1) is how strongly the dots glow."""

    STRIPS = 16

    def __init__(self, x: float, nm, shine, *, z: float = 0.0, radius: float = 0.56, tall: float = 2.35, level: float = 1.62) -> None:
        super().__init__()
        self.x0, self.z0, self.nm, self.shine = x, z, nm, shine
        self.radius, self.tall, self.level = radius, tall, level
        a = np.linspace(0, 2 * np.pi, 40, endpoint=False)
        self.ring = np.column_stack([np.cos(a), 0 * a, np.sin(a)])
        self.puddle = [VMobject(stroke_width=0) for _ in range(5)]
        self.aura = [VMobject(stroke_width=0) for _ in range(9)]
        self.back = VMobject(stroke_width=0)
        self.strips = [VMobject(stroke_width=1.0) for _ in range(self.STRIPS)]
        self.surface = VMobject(stroke_width=2)
        self.glass = VMobject(stroke_width=3, stroke_color=cfg.ICE_BLUE, fill_color=cfg.ICE_BLUE)
        self.lip = VMobject(stroke_width=3, stroke_color=cfg.ICE_BLUE, fill_opacity=0)
        self.glints = [VMobject(stroke_width=0, fill_color=cfg.WHITE) for _ in range(2)]
        self.cap = [VMobject(stroke_width=1) for _ in range(12)]
        self.cap_top = VMobject(stroke_width=1.5, stroke_color="#3B4C61", fill_color="#5C7088")
        self.mob = VGroup(*self.puddle, *self.aura, self.back, *self.strips, self.surface, self.glass, self.lip, *self.glints, *self.cap, self.cap_top)

    def circle(self, y: float, r: float) -> np.ndarray:
        return np.array([self.x0, y, self.z0]) + r * self.ring

    def _loop(self, m: VMobject, pts: np.ndarray) -> None:
        m.set_points_as_corners([*pts, pts[0]])

    def _hull(self, stage, R, r: float, lo: float, hi: float) -> np.ndarray:
        flat = mu.convex_hull_2d(stage.project(np.vstack([self.circle(lo, r), self.circle(hi, r)]), R)[0][:, :2])
        return np.column_stack([flat, np.zeros(len(flat))])

    def _side(self, stage, R, strips, r, lo, hi, colours, visibility) -> None:
        """Visible half of a cylinder wall as vertical strips."""
        look = np.arctan2(R[2, 2], R[2, 0])                  # direction (in the xz plane) that faces the eye
        edges = np.linspace(look + np.pi / 2, look - np.pi / 2, len(strips) + 1)
        base = np.array([self.x0, 0, self.z0])
        ring = np.column_stack([np.cos(edges), 0 * edges, np.sin(edges)]) * r + base
        low, high = (stage.project(ring + [0, y, 0], R)[0] for y in (lo, hi))
        for k, m in enumerate(strips):
            m.set_points_as_corners([low[k], low[k + 1], high[k + 1], high[k], low[k]])
            _fill(m, colours[k], visibility)
            _edge(m, colours[k], visibility)

    def place(self, stage, R, visibility) -> None:
        on = float(np.clip(_value(self.shine), 0, 1))
        hue = _rgb(light(float(_value(self.nm))))
        self.depth_key = float(stage.project(np.array([[self.x0, 1.0, self.z0]]), R)[2][0])
        r = self.radius
        for k, m in enumerate(self.puddle):
            self._loop(m, stage.project(self.circle(0.0, r * (1.15 + 0.42 * k)), R)[0])
            _fill(m, hue, 0.11 * on * visibility)
        c, scale, _ = stage.project(np.array([[self.x0, 0.5 * self.level, self.z0]]), R)
        for k, m in enumerate(self.aura):
            grow = 1.0 + 0.24 * (len(self.aura) - k)
            m.points = _UNIT_CIRCLE * np.array([r * grow * 1.15, self.level * 0.5 * (0.75 + 0.42 * grow), 1]) * scale[0] + c[0]
            _fill(m, hue, 0.055 * on * visibility)
        dull = _rgb("#24425A") * 0.82 + hue * 0.18
        s = np.linspace(-1, 1, self.STRIPS)
        shade = 0.55 + 0.45 * np.sqrt(np.clip(1 - s * s, 0, 1))
        core = np.clip(1 - (s / 0.75) ** 2, 0, 1)
        lit = [np.clip((dull * (1 - on) + hue * on) * (sh * (1 - on) + (0.72 + 0.28 * sh) * on) + 0.42 * on * co * (1 - hue), 0, 1) for sh, co in zip(shade, core)]
        self._loop(self.back, self._hull(stage, R, r * 0.99, 0.05, self.level))
        _fill(self.back, lit[0], visibility)
        self._side(stage, R, self.strips, r, 0.05, self.level, lit, visibility)
        self._loop(self.surface, stage.project(self.circle(self.level, r), R)[0])
        top = np.clip(lit[self.STRIPS // 2] * 0.85 + 0.12, 0, 1)
        _fill(self.surface, top, visibility)
        _edge(self.surface, np.clip(top + 0.15, 0, 1), visibility)
        self._loop(self.glass, self._hull(stage, R, r * 1.09, 0.0, self.tall))
        self.glass.set_fill(opacity=0.07 * visibility).set_stroke(opacity=0.62 * visibility)
        self._loop(self.lip, stage.project(self.circle(self.tall, r * 1.09), R)[0])
        self.lip.set_stroke(opacity=0.4 * visibility)
        look = np.arctan2(R[2, 2], R[2, 0])
        for m, (a, b), o in zip(self.glints, ((0.98, 0.80), (-0.86, -0.92)), (0.34, 0.2)):
            lo = [np.array([self.x0 + 1.09 * r * np.cos(look + q), y, self.z0 + 1.09 * r * np.sin(look + q)]) for y in (0.18, self.tall * 0.93) for q in (a, b)]
            p = stage.project(np.array(lo), R)[0]
            m.set_points_as_corners([p[0], p[1], p[3], p[2], p[0]])
            _fill(m, (1, 1, 1), o * visibility)
        grey = _rgb("#51657D")
        t = np.linspace(-1, 1, len(self.cap))
        tones = [grey * (0.45 + 0.75 * np.sqrt(max(1 - (q + 0.3) ** 2 / 1.7, 0))) for q in t]
        self._side(stage, R, self.cap, r * 0.86, self.tall, self.tall + 0.42, tones, visibility)
        self._loop(self.cap_top, stage.project(self.circle(self.tall + 0.42, r * 0.86), R)[0])
        self.cap_top.set_fill(opacity=visibility).set_stroke(opacity=visibility)


class Bottles:
    """The five bottles on a table with an ultraviolet lamp behind them. ``lamp`` (0..1) is a Knob,
    ``shine[k]`` one Knob per bottle."""

    GAP = 1.95

    def __init__(self, at=(0, -1.5, 0), zoom: float = 1.15, yaw: float = -0.25, pitch: float = 0.17) -> None:
        self.stage = s = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=22, sway=0.05)
        self.lamp = Knob(0.0)
        self.shine = [Knob(0.0) for _ in pm.DOTS]
        self.xs = [(k - 2) * self.GAP for k in range(5)]
        table = s.add_body(Block((0, -0.13, 0), (11.6, 0.24, 3.4), "#17364F", opacity=1.0, edge="#2F5F80"))
        table.bias, table.keep_in_frame = -100, False
        holder = s.add_body(Block((0, 0.12, -1.25), (10.6, 0.22, 0.34), "#33475D"))
        holder.bias = -60
        tube = [np.array([x, 0.34, -1.2]) for x in (-5.0, 5.0)]
        self.tube_glow = s.add_body(Curve(np.array(tube), cfg.UV, width=16, bias=-50))
        self.tube_core = s.add_body(Curve(np.array(tube), "#F1EAFF", width=6, glow=False, bias=-49))
        self.vials = [s.add_body(Vial(x, d.nm, knob)) for x, d, knob in zip(self.xs, pm.DOTS, self.shine)]
        self.sync()
        inner = s._advance

        def advance(dt: float) -> None:
            self.sync()
            inner(dt)
        s._advance = advance

    def sync(self) -> None:
        v = 0.10 + 0.90 * self.lamp()
        self.tube_glow.presence, self.tube_core.presence = v, v

    def light_up(self, k: int, value: float = 1.0, **kwargs) -> Param:
        return self.shine[k].to(self.stage, value, **kwargs)

    def above(self, k: int, y: float = 3.25) -> np.ndarray:
        return self.stage.screen_point([self.xs[k], y, 0])


__all__ = [name for name in dir() if not name.startswith("_")] + ["cfg", "pm", "mu", "rd", "np", "SimpleNamespace", "_rgb", "_fill", "_edge"]
