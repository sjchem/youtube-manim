"""A small software renderer for the Moon shots. No Manim import.

* ``Moon`` holds a seeded height map (fractal hills, craters with raised rims,
  scattered rocks) and its light: a low Sun, with cast shadows.
* ``MoonCamera.render`` flies over it: for every screen column it samples the
  ground from near to far, keeps the highest line of sight, and paints the first
  ground each pixel meets. After sunset the ground is nearly dark and a thin glow
  hangs on the horizon where the Sun went down.
* ``MoonCamera.project`` puts any world point (a floating grain) in the same view.
* ``grain_picture`` lights one rough grain of dust as it tumbles.

The landscape and the grain are computed illustrations, not photographs. The glow
is drawn brighter than the one the Surveyor cameras recorded.
"""

from __future__ import annotations

from functools import lru_cache

import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates

SEED = 19680110          # Surveyor 7 landed on 10 January 1968
SIZE = 40.0              # the map repeats every SIZE world units
N = 1024
SKY = np.array([0.012, 0.016, 0.030])
SUN_WARM = np.array([1.0, 0.95, 0.86])
NIGHT = np.array([0.30, 0.36, 0.50])
GLOW = np.array([1.0, 0.93, 0.80])
SUNSET_YAW = 0.0         # the glow sits straight ahead when the camera's yaw is 0


def _fractal(n: int, slope: float, rng: np.random.Generator, low: float = 1.0) -> np.ndarray:
    """Periodic fractal noise with standard deviation 1."""
    kx, ky = np.fft.fftfreq(n) * n, np.fft.rfftfreq(n) * n
    k = np.hypot(*np.meshgrid(kx, ky, indexing="ij"))
    amp = np.where(k >= low, np.maximum(k, 1e-9) ** -slope, 0.0)
    field = np.fft.irfft2(amp * np.exp(2j * np.pi * rng.uniform(size=k.shape)), s=(n, n))
    return field / field.std()


def _craters(rng: np.random.Generator, count: int) -> np.ndarray:
    """Bowls with raised rims, many small and few large, stamped on a repeating map."""
    out = np.zeros((N, N))
    cell = SIZE / N
    for radius in 0.16 * rng.uniform(size=count) ** -0.62:
        radius = min(radius, 2.6)
        reach = int(np.ceil(1.9 * radius / cell))
        cx, cz = rng.uniform(0, N, 2)
        i = np.arange(-reach, reach + 1)
        a, b = np.meshgrid(i, i, indexing="ij")
        d = np.hypot(a, b) * cell / radius
        bowl = np.where(d < 1, 0.34 * (d ** 2 - 1), 0.0)
        rim = 0.11 * np.exp(-((d - 1.0) / 0.22) ** 2)
        ix, iz = (int(cx) + i) % N, (int(cz) + i) % N
        out[np.ix_(ix, iz)] += radius * 0.85 * (bowl + rim) * rng.uniform(0.45, 1.0)
    return out


class Moon:
    """Heights and light on one repeating patch of ground."""

    def __init__(self) -> None:
        rng = np.random.default_rng(SEED)
        self.height = 0.27 * _fractal(N, 2.15, rng) + _craters(rng, 520)
        self._rocks(rng, 700)
        self.height = self.height.astype(np.float32)
        self.fine = _fractal(512, 1.55, rng).astype(np.float32)          # ground texture close to the camera
        self.sun = self._lit((0.80, 0.17, 0.57)).astype(np.float32)
        self.dusk = self._lit((0.45, 0.70, -0.55), shadows=False).astype(np.float32)

    def _rocks(self, rng: np.random.Generator, count: int) -> None:
        """Half-buried rounded stones, each a squashed dome."""
        cell = SIZE / N
        for _ in range(count):
            radius = min(0.055 * rng.uniform() ** -0.5, 0.26)
            reach = int(np.ceil(1.3 * radius / cell))
            i = np.arange(-reach, reach + 1)
            a, b = np.meshgrid(i * cell, i * cell, indexing="ij")
            turn, long = rng.uniform(0, np.pi), rng.uniform(1.0, 1.5)
            u, v = a * np.cos(turn) + b * np.sin(turn), (b * np.cos(turn) - a * np.sin(turn)) * long
            dome = np.sqrt(np.clip(1 - (u * u + v * v) / radius ** 2, 0, None)) * radius * rng.uniform(0.45, 0.85)
            ix, iz = (int(rng.integers(N)) + i) % N, (int(rng.integers(N)) + i) % N
            self.height[np.ix_(ix, iz)] += dome

    def _lit(self, sun, shadows: bool = True) -> np.ndarray:
        cell = SIZE / N
        gx = (np.roll(self.height, -1, 0) - np.roll(self.height, 1, 0)) / (2 * cell)
        gz = (np.roll(self.height, -1, 1) - np.roll(self.height, 1, 1)) / (2 * cell)
        n = np.stack([-gx, np.ones_like(gx), -gz], axis=-1)
        n /= np.linalg.norm(n, axis=-1, keepdims=True)
        s = np.asarray(sun) / np.linalg.norm(sun)
        light = np.clip(n @ s, 0, 1)
        if shadows:
            flat = np.hypot(s[0], s[2])
            top = np.full_like(self.height, -1e9)
            for k in range(1, 130):
                step = 1.35 * k
                ahead = np.roll(self.height, (-int(round(step * s[0] / flat)), -int(round(step * s[2] / flat))), (0, 1))
                top = np.maximum(top, ahead - step * cell * s[1] / flat)
            light = light * gaussian_filter((top < self.height + 0.012).astype(float), 0.8, mode="wrap")
        return light

    def sample(self, field: np.ndarray, x: np.ndarray, z: np.ndarray, size: float = SIZE) -> np.ndarray:
        """Bilinear lookup on a repeating map."""
        n = field.shape[0]
        u, v = (x / size % 1.0) * n, (z / size % 1.0) * n
        i, j = u.astype(np.int32), v.astype(np.int32)
        a, b = u - i, v - j
        i, j = i % n, j % n
        i1, j1 = (i + 1) % n, (j + 1) % n
        return ((field[i, j] * (1 - a) + field[i1, j] * a) * (1 - b) + (field[i, j1] * (1 - a) + field[i1, j1] * a) * b)

    def ground(self, x, z) -> np.ndarray:
        return self.sample(self.height, np.asarray(x, dtype=float), np.asarray(z, dtype=float))


@lru_cache(maxsize=1)
def moon() -> Moon:
    return Moon()


@lru_cache(maxsize=1)
def _stars() -> np.ndarray:
    """(angle right, angle up, brightness) of a seeded sky."""
    rng = np.random.default_rng(SEED + 1)
    return np.column_stack([rng.uniform(-1.6, 1.6, 900), rng.uniform(0.0, 0.95, 900), 0.12 + 0.88 * rng.uniform(size=900) ** 5])


class MoonCamera:
    """Position, heading and light; every attribute may be tweened."""

    CURVE = 0.0022         # the Moon is small: the ground falls away, so the horizon is near

    def __init__(self, x: float = 11.0, z: float = 3.0, above: float = 1.0, yaw: float = 0.0, lift: float = -0.06,
                 focal: float = 0.95, day: float = 0.0, glow: float = 0.0, dusk: float = 1.0) -> None:
        self.x, self.z, self.above, self.yaw, self.lift = x, z, above, yaw, lift
        self.focal, self.day, self.glow, self.dusk = focal, day, glow, dusk
        self.base = None

    def eye(self) -> float:
        """Height of the lens: ``above`` a smoothed ground, so small bumps do not shake the shot."""
        m = moon()
        a = np.linspace(-1, 1, 9)
        return float(m.ground(self.x + 0.8 * np.repeat(a, 9), self.z + 0.8 * np.tile(a, 9)).mean()) + self.above

    def axes(self) -> tuple[np.ndarray, np.ndarray]:
        c, s = np.cos(self.yaw), np.sin(self.yaw)
        return np.array([s, c]), np.array([c, -s])          # forward and right, as (x, z)

    def project(self, points: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        """Screen position in half-widths (x right, y up) and depth of world points (x, y, z)."""
        p = np.asarray(points, dtype=float).reshape(-1, 3)
        fwd, right = self.axes()
        rel = p[:, [0, 2]] - [self.x, self.z]
        d = rel @ fwd
        safe = np.where(d > 0.05, d, np.nan)
        y = (p[:, 1] - self.CURVE * d ** 2 - self.eye()) / safe
        return np.column_stack([(rel @ right) / safe, y - self.lift]) * self.focal * 2 / 2, d

    def render(self, width: int, height: int) -> np.ndarray:
        """(height, width, 3) picture in 0..1."""
        m = moon()
        fwd, right = self.axes()
        s = (np.arange(width) + 0.5 - width / 2) / (width / 2) / self.focal
        steps = 360 if width < 700 else 640
        d = np.geomspace(0.22, 46.0, steps)[:, None]
        d = d.astype(np.float32)
        s = s.astype(np.float32)
        X = (self.x % SIZE) + d * (fwd[0] + right[0] * s)
        Z = (self.z % SIZE) + d * (fwd[1] + right[1] * s)
        ground = m.sample(m.height, X, Z) - self.CURVE * d ** 2
        slope = ((ground - self.eye()) / d - self.lift) * self.focal       # half-widths above the centre
        seen = np.maximum.accumulate(slope, axis=0)
        row_y = (height / 2 - (np.arange(height) + 0.5)) / (width / 2)
        hit = np.empty((height, width), dtype=np.int32)
        for c in range(width):
            hit[:, c] = np.searchsorted(seen[:, c], row_y)
        land = hit < steps
        rows, cols = np.nonzero(land)
        k = hit[rows, cols]
        x, z = X[k, cols], Z[k, cols]
        far = d[k, 0]
        grit = m.sample(m.fine, x, z, 5.0) * np.clip(1.4 - far / 9, 0.12, 1) + 0.8 * m.sample(m.fine, x, z, 0.9) * np.clip(1 - far / 2.6, 0, 1)
        tone = np.clip(1 + 0.13 * grit, 0.4, 1.7)
        lit = np.zeros((len(x), 3))
        if self.day > 0.003:
            lit += self.day * (0.035 + 1.05 * m.sample(m.sun, x, z))[:, None] * SUN_WARM
        if self.dusk > 0.003:
            lit += self.dusk * (0.05 + 0.30 * m.sample(m.dusk, x, z) ** 2.2)[:, None] * NIGHT
        if self.glow > 0.003:        # the glow brushes the far ground
            away = np.exp(-((self.yaw + np.arctan(s[cols]) - SUNSET_YAW) / 0.50) ** 2)
            lit += (self.glow * 0.34 * away * np.clip((far - 5) / 24, 0, 1) ** 1.3)[:, None] * GLOW
        out = np.empty((height, width, 3))
        out[:] = SKY
        self._sky(out, s, seen[-1], row_y)
        out[rows, cols] = lit * tone[:, None]
        return np.clip(out, 0, 1) ** 0.88

    def _sky(self, out: np.ndarray, s: np.ndarray, skyline: np.ndarray, row_y: np.ndarray) -> None:
        height, width = out.shape[:2]
        st = _stars()
        a = st[:, 0] - self.yaw
        u = np.tan(np.clip(a, -1.3, 1.3)) * self.focal
        v = (np.tan(st[:, 1]) - self.lift) * self.focal
        c = np.round((u + 1) * width / 2).astype(int)
        r = np.round(height / 2 - v * width / 2).astype(int)
        big = max(1, width // 900)
        for dr in range(-big, big + 1):
            for dc in range(-big, big + 1):
                w = np.exp(-(dr * dr + dc * dc) / (0.55 * big * big + 0.1))
                ok = (r + dr >= 0) & (r + dr < height) & (c + dc >= 0) & (c + dc < width)
                out[r[ok] + dr, c[ok] + dc] += (st[ok, 2] * w * (1 - 0.75 * self.day))[:, None] * np.array([0.9, 0.95, 1.0])
        if self.glow > 0.003:
            along = self.yaw + np.arctan(s) - SUNSET_YAW
            band = np.exp(-(along / 0.42) ** 2) * (1 + 0.16 * np.sin(23 * along + 1) + 0.10 * np.sin(61 * along))
            smooth_line = gaussian_filter(skyline, width / 160)
            up = np.clip(row_y[:, None] - np.minimum(skyline, smooth_line + 0.002)[None, :], 0, None) / self.focal
            band = band[None, :] * (1.10 * np.exp(-(up / 0.0085) ** 1.15) + 0.20 * np.exp(-up / 0.045))
            out += (self.glow * np.clip(band, 0, None))[:, :, None] * GLOW


# ---------------------------------------------------------------------------
# One grain
# ---------------------------------------------------------------------------


def _unit(field: np.ndarray) -> np.ndarray:
    return (field / field.std()).astype(np.float32)


@lru_cache(maxsize=1)
def _lumps() -> np.ndarray:
    return _unit(gaussian_filter(np.random.default_rng(SEED + 7).normal(size=(64, 64, 64)), 1.2, mode="wrap"))


COARSE = ((2.4, 0.075), (5.5, 0.034))
FINE = ((12.0, 0.013), (26.0, 0.0065), (55.0, 0.0028))


def grain_radius(n: np.ndarray, scales=COARSE + FINE, order: int = 1) -> np.ndarray:
    """Distance from the centre to the surface along unit directions ``n`` (…, 3)."""
    field = _lumps()
    out = 0.80 + 0.06 * n[..., 0] ** 2 - 0.09 * n[..., 1] ** 2 - 0.07 * n[..., 2] * n[..., 1]
    for scale, size in scales:
        at = [(n[..., k] * scale + 13.0 + 5 * k) for k in range(3)]
        out += size * map_coordinates(field, at, order=order, mode="grid-wrap")
    return out


MAP = (900, 1801)
GRIT = ((2.4, 0.075), (5.5, 0.034), (12.0, 0.014), (26.0, 0.0072), (52.0, 0.0036), (95.0, 0.0017))


@lru_cache(maxsize=1)
def _grain_map() -> np.ndarray:
    """Radius and outward normal of the grain on a latitude-longitude grid, in its own frame: (4, rows, columns)."""
    lat, lon = np.meshgrid(np.linspace(0, np.pi, MAP[0]), np.linspace(-np.pi, np.pi, MAP[1]), indexing="ij")
    n = np.stack([np.sin(lat) * np.cos(lon), np.cos(lat), np.sin(lat) * np.sin(lon)], axis=-1)
    r = grain_radius(n, GRIT, order=3)
    p = r[..., None] * n
    down = np.gradient(p, axis=0)
    around = (np.roll(p[:, :-1], -1, axis=1) - np.roll(p[:, :-1], 1, axis=1)) / 2
    around = np.concatenate([around, around[:, :1]], axis=1)
    normal = np.cross(around, down)
    normal[:2], normal[-2:] = normal[2:3], normal[-3:-2]                # the poles themselves have no direction
    normal /= np.linalg.norm(normal, axis=-1, keepdims=True)
    normal *= np.sign((normal * n).sum(-1, keepdims=True))
    return np.moveaxis(np.dstack([r, normal]), -1, 0).astype(np.float32)


def grain_picture(px: int, turn: np.ndarray, key, key_colour, *, power: float = 0.8, fill: float = 0.14) -> np.ndarray:
    """RGBA picture (0..1) of the grain turned by the matrix ``turn``, lit from ``key`` (view space).

    One ray per pixel walks towards the surface until it touches it, so the outline is exact at any size.
    """
    table, turn = _grain_map(), np.asarray(turn, dtype=np.float32)
    rows, cols = np.mgrid[0:px, 0:px]
    x, y = (2 * cols.ravel() / (px - 1) - 1).astype(np.float32), (1 - 2 * rows.ravel() / (px - 1)).astype(np.float32)
    far = float(table[0].max()) + 0.01
    near = x * x + y * y < far * far
    x, y = x[near], y[near]
    z = np.sqrt(far * far - x * x - y * y)

    def look(points, size, layers):
        m = points @ turn / size[:, None]
        at = [np.arccos(np.clip(m[:, 1], -1, 1)) / np.pi * (MAP[0] - 1), (np.arctan2(m[:, 2], m[:, 0]) + np.pi) / (2 * np.pi) * (MAP[1] - 1)]
        return [map_coordinates(table[k], at, order=1, mode="nearest") for k in layers]
    miss, live = np.full(len(x), 9.0, dtype=np.float32), np.arange(len(x))
    for _ in range(110):
        p = np.column_stack([x[live], y[live], z[live]])
        size = np.linalg.norm(p, axis=1)
        gap = size - look(p, size, (0,))[0]
        miss[live] = np.minimum(miss[live], gap)
        z[live] -= 0.75 * np.maximum(gap, 0.004) * (gap > 0.0008)
        live = live[(gap > 0.0008) & (z[live] > -0.6)]
        if len(live) < 20:
            break
    p = np.column_stack([x, y, z])
    normal = np.column_stack(look(p, np.linalg.norm(p, axis=1), (1, 2, 3))) @ turn.T
    normal /= np.linalg.norm(normal, axis=1, keepdims=True)
    key = np.asarray(key, dtype=float) / np.linalg.norm(key)
    lit = np.clip(normal @ key, 0, 1)
    rim = np.clip(1 - normal[:, 2], 0, 1) ** 3
    albedo = np.array([0.80, 0.74, 0.65])
    rgb = albedo * (fill * (0.6 + 0.4 * normal[:, 1:2]) * np.array([0.7, 0.85, 1.1]) + power * lit[:, None] * np.asarray(key_colour)
                    + 0.10 * rim[:, None] * np.array([0.5, 0.75, 1.1]))
    out = np.zeros((px * px, 4))
    out[near, :3] = np.clip(rgb, 0, 1) ** 0.85
    out[near, 3] = np.clip(1.0 - (miss - 0.0008) * px / 2, 0, 1)          # the outline fades over one pixel
    return out.reshape(px, px, 4)


# ---------------------------------------------------------------------------
# The cloth of a space suit, and the dust on it
# ---------------------------------------------------------------------------

@lru_cache(maxsize=4)
def _specks(count: int) -> tuple[np.ndarray, ...]:
    rng = np.random.default_rng(SEED + 154)
    return rng.uniform(0, 1, count), rng.uniform(0, 1, count), rng.uniform(0, 1, count), rng.uniform(0, 1, count) ** 3


def cloth_picture(w: int, h: int, sway: float, dust: float, *, zoom: float = 1.0, count: int = 5200) -> np.ndarray:
    """RGB picture (0..1) of white woven cloth in low light, with a share ``dust`` (0..1) of its grey grains landed."""
    aspect = w / h
    y, x = np.mgrid[1:-1:h * 1j, -aspect:aspect:w * 1j].astype(np.float32) / zoom
    q = 0.55 * sway
    a, b = 0.82 * x + 0.57 * y, -0.57 * x + 0.82 * y
    warp = b + 0.22 * np.sin(1.7 * a + q) + 0.09 * np.sin(4.1 * a - 0.7 * q)
    height = 0.20 * np.sin(2.6 * warp + 0.4 * q) + 0.075 * np.sin(6.3 * warp - 1.3 * a + 0.8 * q) + 0.05 * np.exp(-6 * np.sin(1.9 * warp + 0.9 * a) ** 2)
    gy, gx = np.gradient(height, -2 / (h - 1) / zoom, 2 * aspect / (w - 1) / zoom)
    normal = np.stack([-1.15 * gx, -1.15 * gy, np.ones_like(gx)], axis=-1)
    normal /= np.linalg.norm(normal, axis=-1, keepdims=True)
    sun = np.array([-0.72, 0.46, 0.52]) / np.linalg.norm([-0.72, 0.46, 0.52])
    lit = np.clip((normal @ sun + 0.28) / 1.28, 0, 1) ** 1.15          # soft: cloth lets some light through
    weave = 1 + 0.05 * np.sin(150 * a) * np.sin(150 * b)
    rgb = (0.07 * np.array([0.6, 0.8, 1.15]) + 0.86 * (lit * weave)[..., None] * np.array([1.0, 0.985, 0.95]))
    seam = np.exp(-((warp - 0.52) / 0.012) ** 2) * (0.5 + 0.5 * np.sign(np.sin(60 * a)))
    rgb *= (1 - 0.45 * seam)[..., None]
    u, v, when, big = _specks(count)
    size = w / 960
    since = np.clip((dust * 1.12 - when) / 0.12, 0, 1)          # 0 still falling … 1 at rest
    on = since > 0
    px, py = ((u - 0.5) * zoom + 0.5) * w - (1 - since) * 0.05 * w, ((v - 0.5) * zoom + 0.5) * h - (1 - since) ** 2 * 0.16 * h
    cover, shade = np.zeros((h, w), dtype=np.float32), np.zeros((h, w), dtype=np.float32)
    for lo, hi, radius in ((0, 0.25, 0.7), (0.25, 0.65, 1.2), (0.65, 1.01, 2.0)):
        part = on & (big >= lo) & (big < hi)
        ix, iy = px[part].astype(int), py[part].astype(int)
        ok = (ix >= 0) & (ix < w) & (iy >= 0) & (iy < h)
        spot = np.zeros((h, w), dtype=np.float32)
        spot[iy[ok], ix[ok]] = 1
        s = max(radius * size * zoom, 0.6)
        cover = np.maximum(cover, np.clip(gaussian_filter(spot, s) * 2 * np.pi * s * s * 1.6 - 0.25, 0, 1))
        shade = np.maximum(shade, np.roll(gaussian_filter(spot, 1.6 * s) * 2 * np.pi * 2.56 * s * s, (int(2 * s), int(2 * s)), (0, 1)))
    film = 0.30 * dust * gaussian_filter(cover, 14 * size)
    rgb *= (1 - 0.45 * np.clip(shade, 0, 1) - np.clip(film, 0, 0.35))[..., None]
    grey = np.array([0.36, 0.34, 0.31]) * (0.25 + 0.9 * lit)[..., None]
    rgb = rgb * (1 - 0.92 * cover[..., None]) + grey * 0.92 * cover[..., None]
    return np.clip(rgb, 0, 1) ** 0.85


def verify() -> list[str]:
    bad = []
    cam = MoonCamera(glow=1.0)
    m = moon()
    if not (m.height.std() > 0.1 and np.isfinite(m.sun).all()):
        bad.append("height map")
    pic = cam.render(240, 135)
    if pic.shape != (135, 240, 3) or not 0 <= pic.min() <= pic.max() <= 1:
        bad.append("picture range")
    dark = MoonCamera(glow=0.0).render(240, 135)
    gain = (pic - dark).sum(axis=2).max(axis=1)
    skyline = int(np.argmax(gain))
    if not 20 < skyline < 115:
        bad.append("the glow hangs at the horizon")
    if not gain[:max(skyline - 40, 1)].max() < 0.35 * gain.max():
        bad.append("the glow is thin")
    # a point on the ground projects onto ground pixels' slope
    x, z = cam.x, cam.z + 8.0
    p, depth = cam.project([[x, m.ground(x, z), z]])
    want = ((m.ground(x, z) - cam.CURVE * 64 - cam.eye()) / 8 - cam.lift) * cam.focal
    if abs(p[0, 1] - want) > 1e-9 or abs(depth[0] - 8) > 1e-9:
        bad.append("projection agrees with the renderer")
    g = grain_picture(80, np.eye(3), [-1, 1, 1], (1, 1, 1))
    if not (g[40, 40, 3] == 1 and g[0, 0, 3] == 0):
        bad.append("a solid grain on a clear ground")
    print(f"moon_render: 6 checks — {'OK' if not bad else 'FAILED ' + '; '.join(bad)}")
    return bad


if __name__ == "__main__":
    raise SystemExit(1 if verify() else 0)
