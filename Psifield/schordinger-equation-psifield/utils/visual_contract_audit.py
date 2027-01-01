"""Check that the drawn light obeys the physics it illustrates.

Without rendering a film, this builds the props, reads their points back and compares them with
``utils.physics_models``:

* the camera: light and pinned labels share one projection; a small preview has the energy of a big frame;
* the corkscrew: distance from the axis = |ψ|, it winds the way a wave moving right must wind, it is cyan
  where ψ points up or down and violet where it points sideways, and its shadows are its two parts;
* why there is an i (07): a flat wave has an instant of nothing, a turning one never does;
* the wall (01, 13): drawn to scale; the wave stops curling inside it and comes out smaller;
* the hill (03, 14, 16): height ∝ 1/distance; the leaking wave curls outside and only fades inside;
* the atom (09): the orbitals have their empty planes and axes, and the right number of colour bands;
* dots and waves (11, 12): dots crowd where |ψ|² is large; the golden hill is the chance itself;
* the Earth and the cloud (10), the dice (12), the cat in its box (15);
* the background: the PsiField strands show everywhere except in real space (Sun, Earth, night sky).

    python -m utils.visual_contract_audit            # the contracts
    python -m utils.visual_contract_audit --negative # each deliberately broken prop must be caught
"""

from __future__ import annotations

import re
import sys

import numpy as np
from manim import Scene

from manim_scenes import wave_props as wp
from manim_scenes.light import BACKDROP_LEVEL, INK, Canvas, Motes, Orb, Space, Strand, View, backdrop_picture, rgb
from manim_scenes.stage3d import _value
from utils import physics_models as pm

failures: list[str] = []
count = 0
X = np.linspace(-4, 4, 401)


def check(ok, message: str) -> None:
    global count
    count += 1
    if not bool(ok):
        failures.append(message)


def space(**kw) -> Space:
    return Space(Scene(), level=1.0, **kw)


class Still:
    """A clock that stands at one time."""

    def __init__(self, t: float = 0.0) -> None:
        self.t = t

    def __call__(self) -> float:
        return self.t


# ---------------------------------------------------------------------------
# Contracts (also run on broken props by --negative)
# ---------------------------------------------------------------------------


def reaches_psi(rope: wp.Corkscrew, psi, x=X) -> bool:
    p = np.asarray(_value(rope.rope.points))
    at = rope.place(x)
    radius = np.hypot(at[:, 1] - rope.centre[1], at[:, 2] - rope.centre[2])
    return len(p) == len(rope.x) and np.allclose(radius, rope.height * np.abs(psi(x)), atol=1e-6)


def winds_right(rope: wp.Corkscrew) -> bool:
    """For exp(i(kx − ωt)) the angle from 'up' toward the viewer grows along x."""
    at = rope.place(X)
    angle = np.unwrap(np.arctan2(at[:, 2], at[:, 1]))
    return bool(np.all(np.diff(angle) > 0))


def coloured_by_direction(hue) -> bool:
    c = hue(np.array([1, -1, 1j, -1j], dtype=complex))
    return np.allclose(c[:2], rgb(wp.cfg.WAVE), atol=1e-5) and np.allclose(c[2:], rgb(wp.cfg.SIDE), atol=1e-5)


def one_over_r(height, base: float, scale: float) -> bool:
    r = np.array([0.9, 1.7, 3.0, 6.0])
    return np.allclose((height(r) - base) * r, scale, atol=1e-9)


def curls_then_fades(psi, turn: float) -> bool:
    out, inside = np.linspace(2.4 * turn, 1.4 * turn, 200), np.linspace(0.6 * turn, 0.05 * turn, 200)
    curl = lambda r: abs(np.diff(np.unwrap(np.angle(psi(-r)))).sum()) / abs(r[0] - r[-1])             # noqa: E731
    size = np.abs(psi(-np.linspace(1.3 * turn, 0.05, 300)))
    return curl(inside) < 0.06 * curl(out) and bool(np.all(np.diff(size) <= 1e-6)) and size[-1] < 0.35 * size[0]


def dots_follow(dots: np.ndarray, chance) -> bool:
    edges = np.linspace(-3.4, 3.4, 61)
    hist = np.histogram(dots, edges, density=True)[0]
    return float(np.corrcoef(hist, chance((edges[1:] + edges[:-1]) / 2))[0, 1]) > 0.985


def fair_die(faces: dict, pips: dict) -> bool:
    opposite = all(faces[7 - n] == (axis, -sign) for n, (axis, sign) in faces.items())
    return opposite and all(len(pips[n]) == n for n in range(1, 7))


# ---------------------------------------------------------------------------


def shows_backdrop(room: Space) -> bool:
    """An empty picture shows the PsiField strands at both edges, no brighter than the channel's own backdrop."""
    h, w = 180, 320
    seen = np.zeros((h, w, 4), dtype=np.uint8)
    room.picture.paint_on(seen)
    lift = seen[..., :3].astype(float) / 255 - INK
    full = (backdrop_picture(h, w) - INK) / BACKDROP_LEVEL
    edges = [lift[:, :w // 5, 2].max(), lift[:, -w // 5:, 2].max()]
    return min(edges) > 0.04 and bool((lift <= np.maximum(full, 0) + 0.012).all())


def stars_only_in_space() -> list[str]:
    """Scenes that use ``deep`` (ink and stars) for something other than the listed real-space shots."""
    allowed = {"01": {"sky", "core", "pair"}, "02": {"d"}, "04": {"both"}, "09": {"sky"}, "10": {"planet"},
               "14": {"sky", "core", "pair", "turn_", "day", "night"}, "16": {"sky", "core", "way", "dawn"}}
    wrong = []
    for path in sorted((wp.cfg.PROJECT_ROOT / "manim_scenes").glob("scene_*.py")):
        names = set(re.findall(r"(\w+) = deep\(", path.read_text(encoding="utf-8")))
        wrong += [f"{path.stem}: {name}" for name in names - allowed.get(path.stem[6:8], set())]
    return wrong


def audit() -> None:
    # the camera
    s = space(at=(0.7, -0.4, 0), zoom=1.3, yaw=0.5, pitch=0.3, sway=0.0)
    pts = np.array([[0, 0, 0], [2, 1, -1.5], [-3, 0.5, 2], [1, -2, 3.0]], dtype=float)
    view = View(s.stage, 1920, 1080)
    x, y, *_ = view(pts)
    mine = np.column_stack([(x / 1920 - 0.5) * 16 * wp.cfg.VIEW_SCALE, (0.5 - y / 1080) * 9 * wp.cfg.VIEW_SCALE])
    for i, p in enumerate(pts):
        check(np.allclose(mine[i], s.at(p)[:2], atol=1e-6), f"light and labels disagree about where {p} is")
    energy = []
    for w, h in ((480, 270), (1920, 1080)):
        canvas = Canvas(w, h)
        v = View(s.stage, w, h)
        cloud = wp.rng_of(1).normal(size=(4000, 3))
        for item in (Motes(cloud, "#FFFFFF", 20.0), Strand(cloud[:60], "#FFFFFF", 1.0), Orb(pts[:1], "#FFFFFF", 0.5)):
            item.paint(canvas, v, 1.0)
        canvas.flush()
        energy.append(canvas.light.mean())
    check(abs(energy[0] / energy[1] - 1) < 0.06, f"a preview is not as bright as the final frame: {energy}")

    # the corkscrew
    wave = lambda q: np.exp(-(np.asarray(q) / 3) ** 2) * np.exp(1j * 2.4 * np.asarray(q))                # noqa: E731
    rope = wp.Corkscrew(s, wave, -4, 4, height=1.3, centre=(0, 0.5, 0))
    check(reaches_psi(rope, wave), "the corkscrew's reach is not |ψ|")
    check(winds_right(wp.Corkscrew(s, lambda q: np.exp(2j * np.asarray(q)), -4, 4)), "the corkscrew winds the wrong way")
    check(coloured_by_direction(wp.phase_light), "the colours do not follow the direction of ψ")
    back, floor = rope.shadows(-3, -2)
    b, f = np.asarray(_value(back.points)), np.asarray(_value(floor.points))
    check(np.allclose(b[:, 1] - 0.5, 1.3 * wave(rope.x).real) and np.allclose(b[:, 2], -3), "the back shadow is not the up-and-down part")
    check(np.allclose(f[:, 2], 1.3 * wave(rope.x).imag) and np.allclose(f[:, 1], -2), "the floor shadow is not the sideways part")
    flat = wp.Corkscrew(s, wave, -4, 4, lift=0.0)
    check(np.allclose(flat.place(X)[:, 2], 0), "an ordinary wave leaves its plane")

    # why there is an i
    for turn in np.linspace(0, 1, 41):
        check(np.abs(pm.rope(np.linspace(0, 1, 101), turn)).max() > 0.99, "a turning wave vanished")
    check(np.abs(pm.rope(np.linspace(0, 1, 101), 0.25).real).max() < 1e-9, "the flat wave never vanishes")

    # the wall
    shot = wp.WallShot(s, height=2.0)
    for u in np.linspace(0, 1, 21):
        shot.u = float(u)
        check(reaches_psi(shot.rope, lambda q, u=u: pm.WALL.at(u, q * shot.UNIT)), f"the film at u = {u:.2f} is not the computed wave")
    grid = np.asarray(_value(shot.wall[1].points))
    check(np.isclose(np.ptp(grid[..., 0]) * shot.UNIT, pm.WALL.thick), "the wall is not drawn to scale")
    shot.u = 0.5
    within = np.abs(shot.psi(np.linspace(0, pm.WALL.thick / shot.UNIT, 40)))
    check(np.all(np.diff(within) < 0) and within[-1] < 0.6 * within[0], "the wave does not fade inside the wall")
    shot.u = 1.0
    left, right = np.abs(shot.psi(np.linspace(-9, -0.1, 400))).max(), np.abs(shot.psi(np.linspace(0.4, 9, 400))).max()
    check(right < 0.6 * left, "what comes through is not smaller than what goes back")
    check(pm.WALL.tries(5) == [False] * 4 + [True], "the five tries are not back ×4, then through")

    # the hill
    hill = wp.Hills(s, scale=2.0, top=4.6, base=-2.3)
    check(one_over_r(hill.height, hill.base, hill.scale), "the hill's height is not 1/distance")
    leak = wp.LeakingWave(s, Still(0.3), hill)
    check(curls_then_fades(leak.psi, leak.TURN), "the leaking wave does not stop curling and fade inside the hill")
    check(np.isclose(leak.rope.centre[1], hill.height(leak.TURN)), "the wave does not ride at the height where the ball turns back")

    # the atom
    for name, bands in (("2p1", 1), ("3d1", 1), ("3d2", 2), ("4f2", 2)):
        p, phase = pm.cloud(name)
        around = np.angle((p[:, 0] + 1j * p[:, 2]) ** bands)
        check(np.allclose(np.abs(np.exp(1j * phase)) , 1) and np.abs(np.mean(np.exp(1j * 2 * (phase - around)))) > 0.999, f"{name}: the wave does not turn {bands}× around the axis")
        off = np.hypot(p[:, 0], p[:, 2])
        check((off < 0.05 * off.max()).mean() < 0.005, f"{name}: points on the axis, where ψ = 0")
    for name in ("3d1", "4f2"):
        p, _ = pm.cloud(name)
        check((np.abs(p[:, 1]) < 0.02 * np.abs(p[:, 1]).max()).mean() < 0.004, f"{name}: points in the empty plane")

    # dots, waves and chance
    m = pm.SLITS
    check(dots_follow(m.dots(16000)[:, 0], lambda z: np.abs(m.behind(m.far, z)) ** 2), "the dots do not follow |ψ|²")
    chance = lambda q: np.exp(-np.asarray(q) ** 2)                                          # noqa: E731
    top, _ = wp.chance_rope(s, chance, -3, 3, height=2.0, centre=(0, -1, 0))
    line = np.asarray(_value(top.points))
    check(np.allclose(line[:, 1] + 1, 2 * chance(line[:, 0])), "the golden hill is not the chance")
    clock = Still()
    xs, zs = np.linspace(0, 6, 241), np.linspace(-1, 1, 5)
    k = 5.0
    sheet = wp.Ripples(s, clock, xs, zs, np.exp(1j * k * xs)[:, None] * np.ones(5), height=0.3, rate=4.0)
    crest = []
    for clock.t in (0.0, 0.1):
        p = np.asarray(_value(sheet.item.points)).reshape(241, 5, 3)[:, 2]
        crest.append(p[60:130][np.argmax(p[60:130, 1]), 0])
    check(0.04 < crest[1] - crest[0] < 0.12, f"the wave on the sheet does not run to the right: {crest}")

    # the channel backdrop
    check(shows_backdrop(wp.psi_space(Scene(), level=1.0)), "a PsiField space does not show the channel backdrop")
    check(not stars_only_in_space(), f"stars behind something that is not space: {stars_only_in_space()}")

    # Earth, dice, cat
    ball, wires = wp.globe(s, 2.0, centre=(1, 0, 0))
    check(np.allclose(np.linalg.norm(np.asarray(wires.points) - [1, 0, 0], axis=-1), 2.004, atol=1e-3) and ball.radius == 2.0, "the globe's wires leave its surface")
    check(fair_die(wp.Dice.FACES, wp.Dice.PIPS), "opposite faces of the dice do not add up to seven")
    for awake in (True, False):
        cat = wp.cat_points(awake)
        check(np.abs(cat[:, 0]).max() < 2.4 and cat[:, 1].min() > -1.5 and cat[:, 1].max() < 1.9, "the cat sticks out of its box")
    check(wp.cat_points(True)[:, 1].max() > wp.cat_points(False)[:, 1].max() + 1, "the sitting cat is not taller than the lying one")
    line = wp.equation(50)
    check(len(line) == 9 and line[0].get_color().to_hex().upper() == wp.cfg.SIDE, "the equation has lost its violet i")


def negative() -> list[str]:
    """Broken props on purpose: each must be refused."""
    s = space()
    wave = lambda q: np.exp(-(np.asarray(q) / 3) ** 2) * np.exp(1j * 2.4 * np.asarray(q))                # noqa: E731
    short = wp.Corkscrew(s, lambda q: 0.9 * wave(q), -4, 4)
    hill = wp.Hills(s, scale=2.0, base=-2.3)
    leak = wp.LeakingWave(s, Still(), hill)
    m = pm.SLITS
    swapped = lambda p: wp.phase_light(1j * np.asarray(p))                                  # noqa: E731
    return [name for name, accepted in {
        "a picture that hides the channel backdrop": shows_backdrop(wp.deep(Scene(), level=1.0, stars=0)),
        "a corkscrew drawn 10 % short": reaches_psi(short, wave),
        "a corkscrew wound the other way": winds_right(wp.Corkscrew(s, lambda q: np.exp(-2j * np.asarray(q)), -4, 4)),
        "up and sideways colours swapped": coloured_by_direction(swapped),
        "a hill that falls off too fast": one_over_r(lambda r: hill.base + hill.scale / r ** 2, hill.base, hill.scale),
        "a wave that keeps curling inside the hill": curls_then_fades(lambda q: np.abs(leak.psi(q)) * np.exp(3j * np.abs(q)), leak.TURN),
        "a wave that does not fade": curls_then_fades(lambda q: np.exp(1j * np.angle(leak.psi(q))), leak.TURN),
        "dots that follow |ψ| instead of |ψ|²": dots_follow(wp.rng_of(2).choice(np.linspace(-3.4, 3.4, 2001), 16000, p=(lambda v: v / v.sum())(m.screen(np.linspace(-3.4, 3.4, 2001)) ** 0.25)), m.screen),
        "dice with swapped faces": fair_die({**wp.Dice.FACES, 1: wp.Dice.FACES[2], 2: wp.Dice.FACES[1]}, wp.Dice.PIPS),
    }.items() if accepted]


if __name__ == "__main__":
    if "--negative" in sys.argv:
        missed = negative()
        print(f"visual_contract_audit --negative: {'every broken prop was caught' if not missed else 'MISSED ' + '; '.join(missed)}")
        raise SystemExit(1 if missed else 0)
    audit()
    missed = negative()
    print(f"visual_contract_audit: {count} contracts — {'OK' if not failures else f'{len(failures)} FAILED'}; broken props caught: {'all' if not missed else 'NOT ' + '; '.join(missed)}")
    for message in failures:
        print("  FAIL", message)
    raise SystemExit(1 if failures or missed else 0)
