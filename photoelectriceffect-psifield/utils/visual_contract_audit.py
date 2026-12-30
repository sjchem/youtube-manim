"""Check that the drawn geometry obeys the physics it illustrates.

Without rendering anything, this builds the film's props, reads the drawn points
back and compares them with ``utils.physics_models``:

* the energy field (05, 12): a wave lifts 81 equal columns, a photon lifts one; only
  what stands above the sheet is green, and it is hν − φ tall; red never gets there;
* the race (06): four times the electrons, the same leader;
* the rainbow floor (07): electrons leap only past the border, higher toward violet;
* the road of time (08): equal steps are factors of ten, signs at the right gates;
* Millikan's workshop (10): a third of a turn brings the next metal to the knife;
* the hill (11): electrons ride on the slope and turn at K/V; the five tops lie on one line;
* the two slits and the half mirror (14); the chip and the laboratory dust (15);
* the grain (01, 12, 16): a solid outline with no gaps; the ruler of time (16).

    python -m utils.visual_contract_audit            # the contracts
    python -m utils.visual_contract_audit --negative # each deliberately broken prop must be caught
"""

from __future__ import annotations

import importlib
import sys

import numpy as np
from scipy.ndimage import label

from main import SCENE_MAP
from manim_scenes import machine_props as mp
from manim_scenes import photo_props as pp
from manim_scenes.stage3d import Stage
from utils import moon_render as mr
from utils import physics_models as pm

failures: list[str] = []
count = 0
CS, VIO, RED = pm.CAESIUM, pm.VIOLET, pm.RED


def check(ok: bool, message: str) -> None:
    global count
    count += 1
    if not ok:
        failures.append(message)


def scenes() -> dict[str, object]:
    return {key[-2:]: importlib.import_module(module) for key, (module, _, _) in SCENE_MAP.items()}


# ---------------------------------------------------------------------------
# Reusable contracts (also run on broken props by --negative)
# ---------------------------------------------------------------------------


def field_drawn(heights: np.ndarray, phi: float):
    stage = Stage(yaw=0.5, pitch=0.36, distance=22)
    return stage, stage.add_body(pp.EnergyField(lambda: heights, phi, "#A54CFF"))


def shown(body, mobs) -> int:
    ids = set(map(id, body.mob.submobjects))
    return sum(id(m) in ids for m in mobs)


def tops_are(stage, body, heights: np.ndarray, phi: float) -> bool:
    """Every drawn column ends where ``heights`` (eV) says: the coloured part at min(E, φ), the green at E."""
    for rank in range(body.n ** 2):
        i, j = divmod(rank, body.n)
        E = float(heights[i, j])
        lower, upper = body.lower[3 * rank + 2], body.upper[3 * rank + 2]
        if shown(body, [lower]) != (E >= 0.015) or shown(body, [upper]) != (E - phi > 1e-3):
            return False
        for mob, level in ((lower, min(E, phi)), (upper, E)):
            if shown(body, [mob]):
                centre = np.asarray(mob.points)[::4][:4].mean(axis=0)
                if not np.allclose(centre, stage.screen_point(body.top(i, j, level)), atol=0.012):
                    return False
    return True


def on_line(points: np.ndarray, tol: float = 1e-6) -> bool:
    a, b = points[0], points[-1]
    return bool(np.allclose(points[:, 1], a[1] + (b[1] - a[1]) * (points[:, 0] - a[0]) / (b[0] - a[0]), atol=tol))


def equal_steps(values) -> bool:
    d = np.diff(values)
    return bool(np.allclose(d, d[0]) and abs(d[0]) > 0)


def on_slope(points: np.ndarray, module, volts: float) -> bool:
    share = (points[:, 0] + module.HALF) / (2 * module.HALF)
    return bool(np.allclose(points[:, 1] - 0.12, volts * module.RISE * share, atol=1e-6) and share.min() > -1e-9 and share.max() < 1 + 1e-9)


def mirror_obeys(heading: float, incoming, outgoing) -> bool:
    """Angle in = angle out for a mirror standing along ``heading`` (seen from above)."""
    along = np.array([np.cos(heading), 0, -np.sin(heading)])
    n = np.array([along[2], 0, -along[0]])
    d = np.asarray(incoming, dtype=float)
    return bool(np.allclose(d - 2 * (d @ n) * n, outgoing, atol=1e-9))


def solid(alpha: np.ndarray) -> bool:
    """One piece, no holes, no loose chips: the picture and its background are each connected."""
    inside = np.pad(alpha > 0.5, 1)
    return bool(label(inside, np.ones((3, 3)))[1] == 1 and label(~inside)[1] == 1)


# ---------------------------------------------------------------------------
# The contracts
# ---------------------------------------------------------------------------


def run(mods: dict[str, object]) -> None:
    F = pm.FIELD
    for share in (0.1, 0.33, 0.8, 1.0):
        h = F.wave(share)
        stage, body = field_drawn(h, CS.phi)
        check(tops_are(stage, body, h, CS.phi), f"05: wave columns are wrong at {share}")
        check(shown(body, body.lower) == 3 * 81 and shown(body, body.upper) == 0, "05: 81 equal columns, none above the sheet")
    for light in (VIO, RED):
        h = F.photon(light.nm, 1.0)
        stage, body = field_drawn(h, CS.phi)
        check(tops_are(stage, body, h, CS.phi), f"12: photon column wrong for {light.name}")
        check(shown(body, body.lower) == 3, "12: a photon must lift one column only")
        check((shown(body, body.upper) == 3) == pm.frees(light.nm), f"12: green piece wrong for {light.name}")
    i, j = F.lucky
    tall = (body.top(i, j, VIO.photon) - body.top(i, j, CS.phi))[1] / body.unit_y
    check(abs(tall - pm.k_max(VIO.nm)) < 1e-9, "12: the green piece is not hν − φ")
    for t in np.linspace(0.4, 9, 10):
        h = F.rain(RED.nm, t, rate=9.0)
        stage, body = field_drawn(h, CS.phi)
        check(tops_are(stage, body, h, CS.phi) and shown(body, body.upper) == 0, "12: red photons must stay under the sheet")

    # 12: the photon patch: nothing before the photon lands, electron only afterwards
    patch = mods["12"].PhotonPatch([0, 0, 0], 1.0)
    for u in (0.3, 0.9):
        patch.shoot.value = u
        check(len(patch.falling()) == 1 and not patch.heights().any() and len(patch.electron()) == 0, "12: the electron must wait for its photon")
    patch.shoot.value = 1.3
    check(np.count_nonzero(patch.heights()) == 1 and abs(patch.heights().max() - VIO.photon) < 1e-9 and len(patch.electron()) == 1, "12: one photon pays one electron")

    # 06: the race
    s6, u = mods["06"], pp.Knob(0.0)
    few, many = s6.Runners(12, 1.0, u), s6.Runners(48, -1.0, u)
    for v in (0.2, 0.6, 1.0):
        u.value = v
        check(abs(few.first()[0, 0] - many.first()[0, 0]) < 1e-9, "06: the leaders must tie")
        check(few.crowd()[:, 0].max() <= few.first()[0, 0] + 1e-9 and many.crowd()[:, 0].max() <= many.first()[0, 0] + 1e-9, "06: nobody overtakes the leader")
    check(abs(few.first()[0, 0] - s6.END) < 1e-9, "06: the leader ends at the line")

    # 07: the rainbow floor
    R = pm.RAINBOW
    check(abs(float(R.nm(R.border)) - CS.edge) < 1e-9, "07: the border is not at the threshold wavelength")
    peak = np.zeros(4)
    for t in np.linspace(4, 14, 60):
        x, _, y = R.leaps(t)
        check(x.min() >= R.border and y.min() >= 0, "07: an electron leapt on the silent side")
        for k in range(4):
            on = (x >= R.border + (1 - R.border) * k / 4) & (x < R.border + (1 - R.border) * (k + 1) / 4)
            peak[k] = max(peak[k], y[on].max(initial=0))
    check(bool(np.all(np.diff(peak) > 0)), "07: the further past the border, the higher they must fly")
    check(peak[-1] <= R.rise * pm.k_max(R.short) + 1e-9, "07: an electron flew higher than its energy allows")

    # 08: the road
    s8 = mods["08"]
    check(equal_steps([pm.ROAD.gate(pm.ROAD.start / 10 ** k) for k in range(16)]), "08: gates must be factors of ten")
    for (g, name), sec in zip(pm.ROAD.signs, (pm.ROAD.start, 86400, 3600, 1, 1e-3, 1e-6, pm.CLOCK.beams)):
        check(abs(pm.ROAD.time(g) / sec - 1) < 1e-9, f"08: the sign '{name}' stands at the wrong gate")
    road = s8.TimeRoad(lambda: 0.0, pp.Knob(2.0))
    p, depth = road.project([[-s8.WIDE, 0, z * s8.STEP] for z in (3, 5, 9, 14)])
    check(on_line(p) and bool(np.all(np.diff(np.abs(p[:, 0])) < 0)), "08: the edge of the road must be straight and narrow with distance")

    # 10: the workshop
    shop = mp.Workshop(lambda: 0.0)
    for k in range(3):
        shop.turn.value = float(k)
        check(np.allclose(shop.way(k), [1, 0, 0]), f"10: metal {k} does not face the knife")
        check(np.allclose(shop.frame(k).T @ shop.frame(k), np.eye(3)) and np.allclose(shop.frame(k)[:, 2], shop.way(k)), "10: a metal block is skewed")
        a = shop.spin()
        check(np.allclose([np.cos(a + 2 * np.pi * k / 3), np.sin(a + 2 * np.pi * k / 3)], shop.way(k)[:2]), "10: wheel and metals must turn together")

    # 11: the hill and the straight line
    s11 = mods["11"]
    now, volts = pp.Knob(0.0), pp.Knob(0.4)
    roller = s11.Roller(lambda: now(), volts)
    for v in (0.3, 0.5, pm.TUBE.v0):
        volts.value, highest = v, 0.0
        reach = min(float(roller.k.max()) / v, 1.0)
        for t in np.linspace(3, 60, 240):
            now.value = t
            q = roller.points()
            if len(q):
                check(on_slope(q, s11, v), f"11: electrons leave the slope at {v:.2f} V")
                highest = max(highest, ((q[:, 0] + s11.HALF) / (2 * s11.HALF)).max())
        check(highest > 0.98 * reach and reach > 0.93, f"11: the fastest must come to the top at {v:.2f} V ({highest:.3f} of {reach:.3f})")
    volts.value, highest = pm.TUBE.v0 * 1.25, 0.0
    for t in np.linspace(3, 60, 120):
        now.value = t
        q = roller.points()
        highest = max(highest, ((q[:, 0] + s11.HALF) / (2 * s11.HALF)).max()) if len(q) else highest
    check(highest <= 1 / 1.25 + 1e-6, "11: above V₀ everybody must turn back, the fastest at K/V")
    H = pm.HILLS
    tops = np.column_stack([s11.row_x(H.frequencies), H.heights])
    check(on_line(tops), "11: the five tops must lie on one line")
    check(bool(np.all(np.diff(tops[:, 0]) > 0) and np.all(np.diff(tops[:, 1]) > 0)), "11: hills must grow toward violet")
    slope = (tops[-1, 1] - tops[0, 1]) / (H.frequencies[-1] - H.frequencies[0]) / 1e14
    check(abs(slope / pm.H_EV - 1) < 1e-3, "11: the slope must be Planck's constant")
    foot = s11.row_x(CS.threshold)
    check(on_line(np.vstack([[foot, 0.0], tops]), 2e-3), "11: the line must start at the threshold")

    # 14: slits and half mirror
    s14 = mods["14"]
    paraxial = s14.LAM * (s14.Z_WALL - s14.Z_SCR) / s14.GAP
    check(abs(paraxial - 2 * s14.WIDE / (2 * pm.SLITS.fringes)) < 1e-9 or abs(paraxial - s14.WIDE / pm.SLITS.fringes) < 1e-9, "14: ripples and stripes must have the same spacing")
    x = pm.SLITS.dots[:, 0]
    bright = np.abs(x * pm.SLITS.fringes - np.round(x * pm.SLITS.fringes)) < 0.25
    check(bright.mean() > 0.75, "14: the dots must gather in stripes")
    first = pm.SLITS.dots[:6, 0]
    check(len(set(np.round(first * pm.SLITS.fringes))) >= 3, "14: the first dots must look scattered")
    check(mirror_obeys(np.pi / 4, (1, 0, 0), (0, 0, -1)), "14: angle in must equal angle out")
    table = s14.Table()
    for through in (True, False):
        table.through, table.u.value = through, 1.97
        lit = table.flash()
        target = table.stage.screen_point(table.AHEAD if through else table.BACK_)
        check(len(lit) > 0 and np.allclose(lit.get_center(), target, atol=1e-6), "14: only the detector that is hit may flash")
        table.u.value = 1.4
        check(len(table.flash()) == 0, "14: no flash before the photon arrives")

    # 15: the chip and the dust
    chip = pm.CHIP
    for t in np.linspace(0, chip.begin + chip.span + 1, 12):
        done = (chip.rain[2] + chip.settle < t).sum()
        check(chip.counts(t).sum() == done, "15: one photon, one electron")
    full = chip.counts(1e9)
    check(full[chip.picture == 1].mean() > 6 * max(full[chip.picture < 1].mean(), 0.01), "15: the heart must stand out")
    heights = np.array([pm.JUMP.at(t, 1.0)[:, 1] for t in np.linspace(0, 6, 60)])
    check(3.0 < heights.max() <= pm.JUMP.top_cm and heights.min() >= 0, "15: dust must stay within the drawn centimetres")
    check(not pm.JUMP.at(2.0, 0.0)[:, 1].any(), "15: no light, no hopping")

    # the grain, at several turns and sizes
    for px, a in ((90, 0.0), (140, 1.1), (140, 2.6), (200, 4.4)):
        turn = pp.mu.rotation_about(pp.mu.unit([0.25, 1.0, 0.1]), a)
        check(solid(mr.grain_picture(px, turn, (-1, 0.9, 0.55), (0.7, 0.6, 1.0))[..., 3]), f"grain: torn outline at {px} px, turn {a}")

    # 16: the ruler
    ruler = pp.TimeRuler()
    check(equal_steps([ruler.x(10.0 ** d) for d in range(pm.CLOCK.lo, pm.CLOCK.hi + 1)]), "16: equal steps must be factors of ten")
    pin = ruler.flag(pm.CLOCK.atto, "x", "#FFFFFF")
    check(abs(pin.foot[0] - ruler.x(4e-17)) < 1e-9, "16: forty attoseconds is pinned at the wrong place")


def negative(mods: dict[str, object]) -> int:
    """Each contract must fail on a prop that is wrong on purpose."""
    s11, good = mods["11"], pm.FIELD.photon(VIO.nm, 1.0)
    stage, body = field_drawn(good, CS.phi)
    roller = s11.Roller(lambda: 8.0, pp.Knob(0.5))
    ride, H = roller.points(), pm.HILLS
    tops = np.column_stack([s11.row_x(H.frequencies), H.heights])
    bent = tops + [[0, 0], [0, 0], [0, 0.03], [0, 0], [0, 0]]
    ring = np.pad(np.zeros((6, 6)), 6, constant_values=1.0)
    broken = {
        "a column 0.1 eV too tall": not tops_are(stage, body, good + (good > 0) * 0.1, CS.phi),
        "a sheet at the wrong price": not tops_are(stage, body, good, CS.phi + 0.2),
        "electrons floating above the hill": not on_slope(ride + [0, 0.1, 0], s11, 0.5),
        "electrons on a hill of the wrong height": not on_slope(ride, s11, 0.6),
        "one hill off the line": not on_line(bent),
        "a ruler with equal seconds": not equal_steps([10.0 ** d for d in range(-3, 4)]),
        "a mirror turned by 5°": not mirror_obeys(np.pi / 4 + 0.087, (1, 0, 0), (0, 0, -1)),
        "a grain with a hole": not solid(ring),
    }
    missed = [name for name, caught in broken.items() if not caught]
    print(f"visual_contract_audit --negative: {len(broken) - len(missed)}/{len(broken)} broken props caught")
    for name in missed:
        print("  MISSED:", name)
    return 1 if missed else 0


def main() -> int:
    mods = scenes()
    if "--negative" in sys.argv:
        return negative(mods)
    run(mods)
    print(f"visual_contract_audit: {count} contracts — {'OK' if not failures else f'{len(failures)} FAILED'}")
    for message in sorted(set(failures)):
        print("  FAIL", message)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
