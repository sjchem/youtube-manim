"""Check that the drawn geometry obeys the mathematics it illustrates.

Without rendering anything, this builds the lesson's props from the scene
modules' own planes and helpers, reads the drawn points back, and confirms:

* every module-level Plane maps model → screen and back exactly;
* focus and directrix (05, 06, 09, 20): drawn curves keep the drawn ratio of
  the two ways at e, and the right angle is at the directrix;
* the cone (02, 03, 07, 08, 13, 24): every drawn cut lies on the cone and on
  the glass, closed curves close, open ones stay open, two pieces only for the
  hyperbola; the balls touch the glass and the side; the 3D cone of 03 seen
  through its tip gives a point, a line and two lines;
* torch (04): the light's edge lies on the cone of light and on the wall;
* parabola (10, 11): turned pictures keep focus and directrix; reflected rays
  meet the focus with equal angles and equal total lengths; the 3D dish has
  the same mirror as the flat one;
* ellipse (12–15): string bars total 10, squashing changes heights only,
  pulses arrive together;
* hyperbola (16–19): the gold piece stays 6 (and 1), the magnifier shows the
  true gap, sticks keep their length and touch the outline;
* turned conics (21), flights (22), claps (23);
* the opening's living pictures ride on their curves (01, 24);
* one colour per curve.

    python -m utils.visual_contract_audit            # the contracts
    python -m utils.visual_contract_audit --negative # each deliberately broken prop must be caught
"""

from __future__ import annotations

import importlib
import math
import pkgutil
import sys

import numpy as np

import manim_scenes
from utils import conic_models as pm

failures: list[str] = []
count = 0


def check(ok: bool, message: str) -> None:
    global count
    count += 1
    if not ok:
        failures.append(message)


# ---------------------------------------------------------------------------
# Reusable contracts (also run on broken props by --negative)
# ---------------------------------------------------------------------------


def drawn_points(plane, core) -> np.ndarray:
    """The corner points of a drawn curve, back in model coordinates."""
    pts = np.asarray(core.points, dtype=float)[::4]
    return (pts[:, :2] - plane.origin[:2]) / np.array([plane.unit, plane.y_unit])


def ratio_is(plane, core, focus, directrix: float, e: float) -> bool:
    """Every drawn point has (distance to the focus) = e × (distance to the directrix)."""
    p = drawn_points(plane, core)
    if len(p) < 10:
        return False
    to_f, to_d = np.hypot(p[:, 0] - focus[0], p[:, 1] - focus[1]), np.abs(p[:, 0] - directrix)
    return bool(np.allclose(to_f, e * to_d, atol=0.012 * (1 + to_f)))


def on_conic(plane, core, a2: float, c2: float) -> bool:
    """Every drawn point satisfies a2·x² + c2·y² = 1."""
    p = drawn_points(plane, core)
    return len(p) > 5 and bool(np.allclose(a2 * p[:, 0] ** 2 + c2 * p[:, 1] ** 2, 1, atol=0.03))


def on_cone(points, cone) -> bool:
    p = np.asarray(points, dtype=float)
    return bool(np.allclose(p[:, 0] ** 2 + p[:, 2] ** 2, (cone.k * p[:, 1]) ** 2, atol=1e-7))


def on_glass(points, cone, tilt: float) -> bool:
    s, c = math.sin(math.radians(tilt)), math.cos(math.radians(tilt))
    p = np.asarray(points, dtype=float) - np.array([*cone.pivot, 0.0])
    return bool(np.allclose(p @ np.array([-s, c, 0.0]), 0, atol=1e-7))


def total_is(widths, total: float) -> bool:
    return abs(sum(widths) - total) < 0.01 * total


def loop_gap(loop) -> float:
    return float(np.linalg.norm(np.asarray(loop[0]) - np.asarray(loop[-1])))


def perpendicular(u, v) -> bool:
    u, v = np.asarray(u, dtype=float)[:2], np.asarray(v, dtype=float)[:2]
    return abs(float(u @ v)) < 1e-6 * max(np.linalg.norm(u) * np.linalg.norm(v), 1e-9)


def segment(line) -> np.ndarray:
    return np.asarray(line.get_end() - line.get_start(), dtype=float)


# ---------------------------------------------------------------------------
# The contracts
# ---------------------------------------------------------------------------


def scenes() -> dict[str, object]:
    names = sorted(m.name for m in pkgutil.iter_modules(manim_scenes.__path__) if m.name.startswith("scene_"))
    return {n[6:8]: importlib.import_module(f"manim_scenes.{n}") for n in names}


def run(mods: dict[str, object]) -> None:
    from manim_scenes import conic_props as cp
    from manim_scenes.geometry_props import Plane
    import config as cfg

    # every plane is an exact, invertible map
    for key, mod in mods.items():
        for name, plane in vars(mod).items():
            if isinstance(plane, Plane):
                for xy in ((0, 0), (1.5, -2.25), (-3, 0.75)):
                    check(np.allclose(plane.xy(plane.p(*xy)), xy), f"{key}: Plane {name} is not invertible")
                check(abs(plane.unit - plane.y_unit) < 1e-9, f"{key}: Plane {name} stretches shapes")
    check(set(mods) == {f"{i:02d}" for i in range(1, 25)}, "a scene module is missing")

    # one colour per curve
    for e, c in ((0.0, cfg.CIRC), (0.6, cfg.ELLI), (1.0, cfg.PARA), (1.4, cfg.HYPE)):
        check(cp.hue(e) == c, f"hue({e}) is the wrong curve's colour")

    # 05, 06, 20: one focus, one directrix
    for key in ("05", "06", "20"):
        plane = mods[key].P
        for e in pm.FIRE.walks:
            F = pm.FIRE.curve(e)
            mob = cp.focal_curve(plane, F)
            check(ratio_is(plane, mob.core, F.focus, F.directrix, e), f"{key}: the drawn curve breaks its rule at e = {e}")
            line = cp.directrix_line(plane, F.directrix)
            check(abs(plane.xy(line.get_start())[0] - F.directrix) < 1e-6, f"{key}: the directrix is misplaced")
            for th in (1.3, 2.2, 4.0):
                p = F.point(th)
                ways = cp.two_ways(plane, p, F)
                pm_, pf = segment(ways[0]), segment(ways[1])
                check(abs(np.linalg.norm(pf) / np.linalg.norm(pm_) - e) < 1e-6, f"{key}: the two ways have the wrong ratio at e = {e}")
                check(perpendicular(pm_, UP_), f"{key}: the way to the directrix is not straight across")
    s5 = mods["05"]
    for v in (1.2, 3.0, 5.0):
        b = s5.bars(s5.WALK.point(v))
        check(abs(b[0].width - b[1].width) < 1e-6, "05: the bars differ on the parabola")
    b = s5.bars(pm.FIRE.wander(0.3))
    check(abs(b[0].width - b[1].width) > 0.1, "05: the free stroll already keeps the rule")
    fifth = mods["05"].P
    check(max(abs(s5.WALK.point(1.15)[1]), 0) <= fifth.y_range[1], "05: the walk leaves the field")
    s6 = mods["06"]
    for e in (0.6, 1.0, 1.4):
        F = pm.FIRE.curve(e)
        lit = s6.FIELD[s6.inside(F)]
        check(all(F.ratio(p) < e for p in lit), f"06: a glowing point breaks the rule at e = {e}")
    check(pm.FIRE.curve(1.4).branches()[1][:, 0].max() > s6.P.x_range[0], "06: the second branch is outside the picture")
    f = pm.FIRE.fixed_size(0.012, s6.MID)
    pts = drawn_points(s6.P, cp.focal_curve(s6.P, f).core)
    r = np.hypot(pts[:, 0] - s6.MID, pts[:, 1])
    check(r.max() - r.min() < 0.02 and f.directrix < s6.P.x_range[0], "06: e → 0 is not a circle with the river gone")

    # 02, 03, 07, 08, 13, 24: the cone
    for cone, reach in ((pm.CONE, cp.sheet_reach), (pm.SCOOP, lambda _t: (-1.55, 1.85))):
        tilts = zip(cone.names, cone.tilts) if cone is pm.CONE else (("ellipse", cone.ellipse_tilt),)
        for kind, tilt in tilts:
            cut = cp.Cut(cone, tilt, cfg.ELLI)
            loops = cut.loops()
            check(len(loops) == (2 if kind == "hyperbola" else 1), f"cone: the {kind} has the wrong number of pieces")
            for loop, uv in zip(loops, cone.branches(tilt)):
                check(on_cone(loop, cone) and on_glass(loop, cone, tilt), f"cone: the {kind} is off the cone or the glass")
                check((loop_gap(loop) < 1e-6) == (kind in ("circle", "ellipse")), f"cone: the {kind} is open/closed wrongly")
                lo, hi = reach(tilt)
                check(uv[:, 0].min() > lo and uv[:, 0].max() < hi and np.abs(uv[:, 1]).max() < 1.95, f"cone: the {kind} leaves the glass")
            centre, rad = cone.ball(tilt)
            normal = np.array([-math.sin(math.radians(tilt)), math.cos(math.radians(tilt)), 0])
            check(abs(abs((centre - [*cone.pivot, 0]) @ normal) - rad) < 1e-9, f"cone: the ball misses the glass ({kind})")
            check(abs(centre[1] * math.sin(math.radians(cone.beta)) - rad) < 1e-9, f"cone: the ball misses the side ({kind})")
    shell = cp.Shell(pm.CONE, True)
    check(on_cone(shell.wire.reshape(-1, 3), pm.CONE), "the drawn wires are not the cone")
    s3 = mods["03"]
    check([len(s3.tip_cut(a)) for a in (0.0, pm.CONE.parabola_tilt, pm.CONE.hyperbola_tilt)] == [0, 1, 2], "03: point, line, two lines")
    for a in (pm.CONE.parabola_tilt, pm.CONE.hyperbola_tilt):
        for seg in s3.tip_cut(a):
            check(on_cone(s3.TIP.in_space(seg, a), s3.TIP), "03: a line through the tip leaves the cone")
    S, tl = pm.SCOOP, pm.SCOOP.ellipse_tilt
    s8 = mods["08"]
    for q in np.linspace(0.2, 6.0, 7):
        p = S.on_ellipse(tl, q)
        pf, pt = np.linalg.norm(p - mods["07"].F), np.linalg.norm(p - S.down_the_side(p, mods["07"].RING))
        check(abs(pf - pt) < 1e-9, "07: PF is not PT")
        m = s8.line_point(p[2])
        check(abs(m[1] - s8.RING) < 1e-9, "08: the directrix is not at the ring's level")
        check(abs(pt / np.linalg.norm(p - m) - S.e(tl)) < 1e-9, "08: the ratio of the slides is not e")
        s13 = mods["13"]
        total = np.linalg.norm(p - s13.F1) + np.linalg.norm(p - s13.F2)
        ring = np.linalg.norm(S.down_the_side(p, s13.HIGH) - S.down_the_side(p, s13.LOW))
        check(abs(total - ring) < 1e-9, "13: the string is not ring to ring")
        bar = cp.split_bar(np.linalg.norm(p - s13.F1), np.linalg.norm(p - s13.F2), ring, [0, 0, 0], 5.0)
        check(total_is([bar[0].width, bar[1].width], bar[2].width), "13: the bar does not total")

    # 04: the torch
    T = pm.TORCH
    for lean in T.leans:
        edge = T.edge(lean)
        rays = np.column_stack([edge, np.zeros(len(edge))]) - T.lamp
        cosine = rays @ T.axis(lean) / np.linalg.norm(rays, axis=1)
        check(np.allclose(cosine, math.cos(math.radians(T.half)), atol=1e-6), f"04: the light's edge is off its cone at {lean}°")

    # 09, 10: the parabola
    s9, A = mods["09"], pm.PARA
    curve = s9.P.curve(np.array([s9.on(v) for v in np.linspace(4.5, -4.5, 120)]), cfg.PARA)
    check(ratio_is(s9.P, curve.core, (A.p, 0), -A.p, 1), "09: the parabola is out of balance")
    check(abs(A.y ** 2 - A.four_p * A.x) < 1e-9 and A.to_focus == A.to_directrix, "09: (2, 4) is off the curve")
    s10 = mods["10"]
    for p in (0.45, 1.0, 3.2):
        for turned in (0.0, 0.7, math.pi / 2):
            pic = s10.picture(s10.P, p, turned)
            core = pic[1].core
            q = drawn_points(s10.P, core)
            c, s = math.cos(turned), math.sin(turned)
            back = q @ np.array([[c, -s], [s, c]])
            check(np.allclose(back[:, 1] ** 2, 4 * p * back[:, 0], atol=0.05 * (1 + p)), f"10: the turned parabola is wrong (p = {p})")
            dot = np.array(s10.P.xy(pic[2].get_center()))
            check(np.allclose(dot, (p * c, p * s), atol=1e-3), "10: the focus did not turn with the curve")
    TH = pm.THROW
    check(abs(TH.y(TH.h) - TH.k) < 1e-9 and abs(TH.y(TH.lands)) < 1e-9 and TH.y(TH.h + 1) < TH.k, "10: the throw's vertex is wrong")

    # 11: the dish
    M, s11 = pm.DISH, mods["11"]
    for y in s11.YS:
        path = s11.ray(float(y), s11.WHOLE)
        check(np.allclose(path[-1], (M.p, 0), atol=1e-9), "11: a ray misses the focus")
        check(abs(sum(np.linalg.norm(np.diff(path, axis=0), axis=1)) - s11.WHOLE) < 1e-9, "11: a path has another length")
        n = np.array([1.0, -y / (2 * M.p)])
        check(abs(n @ np.array([1.0, 0.0]) - n @ M.bounce(float(y))) < 1e-9, "11: the angles in and out differ")

    # 12, 14, 15: the ellipse
    E = pm.ELL
    for u in (0.3, 1.7, 4.4):
        bar = cp.split_bar(*E.lengths(u), E.total, [0, 0, 0], E.total * mods["12"].P.unit)
        check(total_is([bar[0].width, bar[1].width], bar[2].width), "12: the string changes length")
        check(abs(bar[2].width / mods["12"].P.unit - 2 * E.a) < 1e-9, "12: the bar is not drawn at the curve's scale")
    for b in (5.0, 4.1, 3.0):
        e = pm.Ellipse(E.a, b)
        core = mods["14"].P.curve(e.points(), cfg.ELLI).core
        check(on_conic(mods["14"].P, core, 1 / E.a ** 2, 1 / b ** 2), "14: the squashed curve breaks its equation")
    for ang in pm.ROOM.angles:
        check(np.allclose(pm.ROOM.front(ang, E.total), E.foci[1], atol=1e-9), "15: a pulse misses the friend")
        x, y = pm.ROOM.wall(ang)
        check(abs((x / E.a) ** 2 + (y / E.b) ** 2 - 1) < 1e-9, "15: a pulse turns before the wall")

    # 16–18: the hyperbola
    H, s16 = pm.HYP, mods["16"]
    for side in (1, -1):
        core = s16.P.curve(H.branch(side, s16.END), cfg.HYPE).core
        check(on_conic(s16.P, core, 1 / H.a ** 2, -1 / H.b ** 2), "16: a branch breaks its equation")
    for u in (-1.2, 0.0, 0.8):
        d1, d2 = H.lengths(u)
        check(abs(d1 - d2 - H.difference) < 1e-9, "16: the difference is not 6")
    for v in (0.2, 0.9):
        a, b = pm.FLIP.open.shares(v)
        check(abs(a - b - 1) < 1e-9, "17: the difference of the shares is not 1")
        check(total_is(pm.FLIP.closed.shares(v), 1), "17: the shares do not add up to 1")
    s18 = mods["18"]
    for u in (1.5, 2.4, 3.1):
        gold = s18.lens(u)[-2]            # the gap, drawn just under the travelling point
        check(abs(np.linalg.norm(segment(gold)) - H.gap(u) * s18.POWER) < 1e-6, "18: the magnifier shows the wrong gap")
        check(perpendicular(segment(gold), (H.a, H.b)), "18: the gap is not measured straight across")
    gaps = [H.gap(u) for u in np.linspace(0, 4, 20)]
    check(all(x > y > 0 for x, y in zip(gaps, gaps[1:])), "18: the gap does not keep shrinking above zero")

    # 19: the tower
    W = pm.TOWER
    for tw in (0.0, 60.0, W.twist):
        lo, hi = W.ends(tw)
        check(np.allclose(np.linalg.norm(hi - lo, axis=1), W.stick), "19: a stick changes length")
        mid = (lo + hi) / 2
        check(np.allclose(np.hypot(mid[:, 0], mid[:, 2]), W.waist(tw)), "19: the waist is wrong")
        for s in (0.2, 0.7):
            p = lo + s * (hi - lo)
            o = W.outline(tw, 2001)
            r = np.interp(p[0, 1], o[:, 1], o[:, 0])
            check(np.allclose(np.hypot(p[:, 0], p[:, 2]), r, atol=1e-3), "19: the sticks leave the outline")

    # 21: turned conics
    TU = pm.TURNED
    for deg in (0, 35, 90, 145):
        g = TU.start.turned(deg)
        p = drawn_points(mods["21"].P, mods["21"].P.curve(TU.points(deg), cfg.ELLI).core)
        check(np.allclose(g.a * p[:, 0] ** 2 + g.b * p[:, 0] * p[:, 1] + g.c * p[:, 1] ** 2, TU.f, atol=0.12), f"21: A, B, C do not fit the curve at {deg}°")
        check(abs(g.test - TU.start.test) < 1e-9, "21: the test changes with the turn")
    check(TU.quiz.kind == "hyperbola" and np.allclose(np.prod(TU.quiz_branch(), axis=1), 1), "21: xy = 1 is drawn wrongly")

    # 22: flights against geometry
    N = pm.CANNON
    for e, dur in ((0.0, 6.0), (0.6, 24.0), (1.0, 8.0), (1.5, 5.0)):
        fly = N.flight(e, dur, 0.01)[::40, 1:]
        r = np.hypot(fly[:, 0], fly[:, 1])
        check(np.allclose(r, (1 + e) - e * fly[:, 1], atol=1e-4), f"22: the flight at e = {e} is not its conic")
    # 23: the clap
    K, s23 = pm.CLAP, mods["23"]
    for i, j in ((0, 1), (1, 2)):
        core = s23.P.curve(K.branch(i, j), cfg.HYPE).core
        p = drawn_points(s23.P, core)
        d = [pm.distance(q, K.mics[i]) - pm.distance(q, K.mics[j]) for q in p]
        check(np.allclose(d, K.difference(i, j), atol=0.02), "23: a curve breaks the fixed difference")
        check(min(np.hypot(*(p - np.array(K.clap)).T)) < 0.15, "23: a curve misses the clap")
    check(K.far(1) < K.far(0), "23: the wrong microphone hears it first")

    # 01, 24: the living pictures ride on the drawn curves
    s1, HK = mods["01"], pm.HOOK
    drawn = s1.shapes()
    check(on_conic(s1.E, drawn["ellipse"].core, 1 / HK.orbit.a ** 2, 1 / HK.orbit.b ** 2), "01: the orbit is wrong")
    check(on_conic(s1.B, drawn["hyperbola"].core, 1 / HK.flyby.a ** 2, -1 / HK.flyby.b ** 2), "01: the flyby is wrong")
    check(on_conic(s1.O, drawn["circle"].core, 1 / HK.ring ** 2, 1 / HK.ring ** 2), "01: the ring is wrong")
    check(ratio_is(s1.D, drawn["parabola"].core, (s1.MIRROR.p, 0), -s1.MIRROR.p, 1), "01: the dish is wrong")


UP_ = np.array([0.0, 1.0, 0.0])


def negative(mods: dict[str, object]) -> int:
    """Each deliberately broken prop must be caught."""
    from manim_scenes import conic_props as cp
    import config as cfg
    P = mods["06"].P
    F, W = pm.FIRE.curve(0.6), pm.FIRE.curve(1.0)
    cone, tilt = pm.CONE, pm.CONE.ellipse_tilt
    good = cone.in_space(cone.branches(tilt)[0], tilt)
    Q = mods["16"].P
    H = pm.HYP
    broken = {
        "an ellipse with the wrong e": not ratio_is(P, cp.focal_curve(P, pm.FIRE.curve(0.65)).core, F.focus, F.directrix, 0.6),
        "a focus shifted by 0.15": not ratio_is(P, cp.focal_curve(P, F).core, (F.fx + 0.15, 0), F.directrix, 0.6),
        "a parabola called an ellipse": not ratio_is(P, cp.focal_curve(P, W).core, W.focus, W.directrix, 0.95),
        "a directrix on the wrong side": not ratio_is(P, cp.focal_curve(P, W).core, W.focus, -W.directrix, 1.0),
        "a cut lifted off the cone": not on_cone(good + [0, 0.05, 0], cone),
        "a cut off the glass": not on_glass(good + [0.05, 0, 0], cone, tilt),
        "a string bar that totals 9": not total_is([5, 4], 10),
        "a hyperbola with plus for minus": not on_conic(Q, Q.curve(H.branch(1, 1.3), cfg.HYPE).core, 1 / H.a ** 2, 1 / H.b ** 2),
        "an ellipse left open": not loop_gap(cone.branches(tilt)[0][:200]) < 1e-6,
        "a way to the directrix leaning by 2°": not perpendicular((math.cos(0.035), math.sin(0.035)), UP_),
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
    for message in failures:
        print("  FAIL", message)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
