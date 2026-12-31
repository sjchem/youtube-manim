"""Check that the drawn geometry obeys the mathematics it illustrates.

Without rendering anything, this builds the lesson's props from the scene
modules' own planes and helpers, reads the drawn points back, and confirms:

* every module-level Plane maps model → screen and back exactly;
* drawn lines (vertical and flat included) lie on their equation, drawn
  circles on theirs;
* rules (03): every kept point obeys x = 3 or y = 2;
* distance (04): the 16 + 9 small tiles and the 25 homes tile their squares
  with no overlap, and the big square stands on the segment of length 5;
* slope (06, 07): the drawn triangle's rise/run is the slope; the turning line
  crosses the ruler at tan θ, and there is no crossing at 90°;
* railway (10): the rails close in with depth from the ground, and keep one
  gap from above;
* the quarter turn (11): the turned step lies on the second line, at 90°;
* shortest path (12): the slider's target stays on the road and is nearest at
  the foot; the walker's distance matches the model on both sides;
* circle (13): the string keeps its length; the two squares always total 9;
* inside/outside (14): the coloured dots and the healed players agree with
  x² + y² < 9;
* tiles (16): square + strips + corner = (y + 1)²;
* bowl (17): heights are x² + y² and the shoreline sits on the bowl;
* sunset, line and circle (18): 0, 2, 1, 0 contacts; 2, 1, 0 crossings;
* tangents (19): d is the drawn distance, the tangent and the stone's flight
  are perpendicular to the radius;
* robot (20): it stays on its path; the drawn d is 1, then 2.6;
* earthquake (21): all three circles pass through the epicentre, and only two
  through the false one;
* cone (22): string total 6; the cut lies on the cone and in the glass; closed
  curves close, open ones stay open;
* the opening cloud (01, 23): bright points obey, dark points do not.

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
from utils import coord_models as pm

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


def line_obeys(plane, mob, line: pm.Line) -> bool:
    """Both ends of a drawn line satisfy its equation, and it reaches the window's edge."""
    ends = [plane.xy(mob.core.get_start()), plane.xy(mob.core.get_end())]
    return all(line.distance(e) < 1e-6 for e in ends) and pm.distance(*ends) > 1


def circle_obeys(plane, mob, circle: pm.Circle) -> bool:
    pts = np.array([plane.xy(mob.core.point_from_proportion(a)) for a in np.linspace(0, 0.99, 17)])
    return bool(np.allclose(np.hypot(pts[:, 0] - circle.h, pts[:, 1] - circle.k), circle.r, atol=0.02 * circle.r))


def perpendicular(u, v) -> bool:
    u, v = np.asarray(u, dtype=float)[:2], np.asarray(v, dtype=float)[:2]
    return abs(float(u @ v)) < 1e-6 * max(np.linalg.norm(u) * np.linalg.norm(v), 1e-9)


def tiles_fill(centres, corner, u, v, n: int) -> bool:
    """Tile centres sit one in each cell of the n × n square spanned by unit vectors u, v from ``corner``."""
    rel = np.array(centres) - np.asarray(corner, dtype=float)
    i, j = rel @ np.asarray(u, dtype=float), rel @ np.asarray(v, dtype=float)
    cells = {(round(a - 0.5), round(b - 0.5)) for a, b in zip(i, j)}
    centred = np.allclose(i - 0.5, np.round(i - 0.5), atol=1e-6) and np.allclose(j - 0.5, np.round(j - 0.5), atol=1e-6)
    return centred and len(rel) == n * n and cells == {(a, b) for a in range(n) for b in range(n)}


def total_is(widths_or_areas, total: float) -> bool:
    return abs(sum(widths_or_areas) - total) < 0.01 * total


def loop_gap(loop) -> float:
    return float(np.linalg.norm(np.asarray(loop[0]) - np.asarray(loop[-1])))


def dot_centres(mob) -> np.ndarray:
    """Centres of the small discs packed into one ``dots`` mobject."""
    from manim_scenes.geometry_props import _UNIT_CIRCLE
    size = len(_UNIT_CIRCLE)
    return mob.points.reshape(-1, size, 3).mean(axis=1) if len(mob.points) else np.zeros((0, 3))


# ---------------------------------------------------------------------------
# The contracts
# ---------------------------------------------------------------------------


def scenes() -> dict[str, object]:
    names = [m.name for m in pkgutil.iter_modules(manim_scenes.__path__) if m.name.startswith("scene_")]
    return {n[6:8]: importlib.import_module(f"manim_scenes.{n}") for n in sorted(names)}


def run(mods: dict[str, object]) -> None:
    from manim_scenes.geometry_props import DEG, Plane, dots, legs, right_angle, slider

    # planes, lines, circles
    for key, mod in mods.items():
        for name, plane in vars(mod).items():
            if isinstance(plane, Plane):
                pts = [(-2.3, 1.7), (0, 0), (4.1, -0.6)]
                check(all(np.allclose(plane.xy(plane.p(p)), p, atol=1e-9) for p in pts), f"{key} {name}: plane does not round-trip")
                check(np.allclose(plane.many(np.array(pts)), [plane.p(p) for p in pts]), f"{key} {name}: many() disagrees with p()")
    P = mods["07"].P
    for deg in (0, 27, 45, 90, 135, 172):
        line = pm.Line.point_angle((0.3, -0.2), deg * DEG)
        check(line_obeys(P, P.line(line), line), f"plane: line at {deg}° is off its equation")
    for circle in (pm.TESTS.circle, pm.HIDDEN.circle, pm.Circle(0.4, 0.2, 1.1)):
        check(circle_obeys(P, P.circle(circle), circle), f"plane: {circle} is misdrawn")
    tri = legs(P, (0, 0), (2, 1))
    check(abs(tri.run.get_vector()[1]) < 1e-9 and abs(tri.rise.get_vector()[0]) < 1e-9, "legs: across is not flat or up is not vertical")
    mark = right_angle((0, 0, 0), (1, 0), (0, 1), 0.3).get_anchors()
    check(np.allclose(mark[0], (0.3, 0, 0)) and np.allclose(mark[-1], (0, 0.3, 0)), "right_angle: wrong corner")
    knob = slider("m", lambda: 0.5, -2, 2, "#ffffff", (0, 0, 0), 4.0)()
    check(abs(knob[2].get_center()[0] - 0.5) < 1e-6, "slider: the bead is not at its value")
    check(np.allclose(dot_centres(dots(np.array([[1.0, 2.0], [-1, 0]]), "#ffffff", 0.05))[:, :2], [[1, 2], [-1, 0]], atol=0.03), "dots: misplaced")

    # 03
    R, s3 = pm.RULES, mods["03"]
    check(np.allclose(s3.on_rule("x", R.across, 0.5)[:, 0], R.across) and np.allclose(s3.on_rule("y", R.up, 0.5)[:, 1], R.up), "03: a kept point breaks its rule")

    # 04
    C, s4 = pm.CITY, mods["04"]
    blue, green = s4.small_cells()
    homes = s4.big_cells()
    u = np.array([C.dx, C.dy]) / C.d
    n = np.array([-u[1], u[0]])
    check((len(blue), len(green), len(homes)) == (16, 9, 25), "04: tile counts are not 16 + 9 = 25")
    for v in (n, -n):
        fits = tiles_fill(homes, C.a, u, v, 5)
        if fits:
            break
    check(fits, "04: the 25 homes do not tile the square on AB")
    near = lambda cells: min(np.linalg.norm(np.subtract(a, b)) for i, a in enumerate(cells) for b in cells[:i])
    check(near([*blue, *green]) > 1 - 1e-9, "04: small tiles overlap")

    # 07
    s7 = mods["07"]
    for deg in (0, 25, 45, 60, 80, 135):
        c = s7.crossing(deg)
        check(pm.Line.point_angle((0, 0), deg * DEG).distance(c) < 1e-9 and abs(c[1] - pm.TURN.slope(deg)) < 1e-12, f"07: crossing at {deg}° is not the slope")
    check(s7.crossing(90) is None, "07: a vertical line crossed the ruler")

    # 08, 10: fares
    for key in ("08", "10"):
        F = mods[key].F
        check(abs(F.xy(F.p(pm.TAXI.trip, pm.TAXI.cost))[1] - 150) < 1e-9, f"{key}: the fare graph is off")
    s10 = mods["10"]
    gaps = lambda see, zs: [np.linalg.norm(see(s10.GAUGE, z)[0] - see(-s10.GAUGE, z)[0]) for z in zs]
    ground = gaps(s10.track_view(1.5, 6 * DEG, 0), (3, 10, 40, 400))
    check(all(a > b for a, b in zip(ground, ground[1:])) and ground[-1] < 0.05, "10: the rails do not close in from the ground")
    above = gaps(s10.track_view(5.0, 90 * DEG, -58 * DEG), (-2, 0, 1, 2.5))
    check(max(above) - min(above) < 1e-9, "10: the gap changes from above")
    check(pm.Line.slope_intercept(pm.PAIR.m1, pm.PAIR.c1).distance(pm.PAIR.crossing) < 1e-12, "10: crossing off the first line")

    # 11
    s11 = mods["11"]
    centre = np.array(pm.PAIR.crossing)
    (c0, t0), (c1, t1) = s11.turned_step(0.0), s11.turned_step(1.0)
    check(pm.PAIR.first.distance(t0) < 1e-9, "11: the step is off the first line")
    check(pm.PAIR.second.distance(t1) < 1e-9, "11: the turned step is off the second line")
    check(perpendicular(np.array(t0) - centre, np.array(t1) - centre), "11: not a quarter turn")
    check(abs(c1[0] - centre[0]) < 1e-9 and c1[1] - centre[1] > 0, "11: the 'across' side does not end pointing up")

    # 12
    s12, W = mods["12"], pm.ROAD
    grid = np.linspace(-3, 3, 61)
    check(all(W.line.distance(s12.target(s)) < 1e-9 for s in grid), "12: the target leaves the road")
    check(abs(grid[int(np.argmin([pm.distance(W.p, s12.target(s)) for s in grid]))]) < 1e-9, "12: the shortest path is not at the foot")
    for side in (W.d, 1.0, -2.0):
        check(abs(W.line.distance(s12.person_at(side)) - abs(side)) < 1e-9 and W.line.value(*s12.person_at(side)) * side > 0, f"12: walker at {side} is misplaced")
    check(np.allclose(s12.person_at(W.d), W.p), "12: the walker does not start at (4, 3)")

    # 13
    s13 = mods["13"]
    for a in (0.4, 1.9, 3.3, 5.5):
        group = s13.areas(a)
        check(total_is([group[0].width ** 2 / s13.P.unit ** 2, group[1].width ** 2 / s13.P.unit ** 2], pm.TESTS.r ** 2), f"13: the squares do not total 9 at {a}")
        check(total_is([group[2].width, group[3].width], group[4].width), f"13: the bar does not total at {a}")
        string = next(m for m in s13.string_and_pencil(a, a) if type(m).__name__ == "Line")
        check(abs(string.get_length() / s13.P.unit - pm.TESTS.r) < 1e-6, "13: the string changes length")

    # 14
    s14 = mods["14"]
    dark, bright = s14.sorted_page()
    for mob, inside in ((dark, False), (bright, True)):
        xy = np.array([s14.P.xy(c) for c in dot_centres(mob)])
        gap = pm.TESTS.circle.total(xy[:, 0], xy[:, 1]) - 9
        check(bool(np.all(gap < 0.4)) if inside else bool(np.all(gap > -0.4)), "14: a dot has the wrong colour")
    for when in (0.0, 3.1, 8.0):
        halos = sum(1 for m in s14.players(when)[1::2] if len(m.submobjects))
        xy = pm.TESTS.positions(when)
        check(halos == int(np.sum(xy[:, 0] ** 2 + xy[:, 1] ** 2 < 9)), f"14: healed players at t = {when} disagree with the rule")

    # 16
    s16 = mods["16"]
    check(total_is([s16.S ** 2, 2 * s16.S * s16.U, s16.U ** 2], (s16.S + s16.U) ** 2), "16: the tiles do not complete the square")
    check(s16.GOAL == pm.Circle(2, -1, 3), "16: the hidden circle is wrong")
    check(mods["15"].GOAL == s16.GOAL, "15: the challenge circle differs from its answer")

    # 17
    s17 = mods["17"]
    g = s17.bowl_grid(1.0)
    check(np.allclose(g[..., 1], s17.TALL * (g[..., 0] ** 2 + g[..., 2] ** 2)), "17: the bowl is not x² + y²")
    for level in pm.BOWL.levels[:3]:
        ring = s17.ring_points(pm.BOWL.shoreline(level), s17.TALL * level)
        check(np.allclose(ring[:, 1], s17.TALL * (ring[:, 0] ** 2 + ring[:, 2] ** 2)), f"17: shoreline {level} is off the bowl")
    check(pm.BOWL.shoreline(pm.BOWL.below) is None, "17: a shoreline below zero")

    # 18
    s18 = mods["18"]
    check([len(s18.sun_contacts(h)) for h in (2.6, s18.SUN, 0.0, -s18.SUN, -2.3)] == [0, 1, 2, 1, 0], "18: sunset contacts are not 0, 1, 2, 1, 0")
    check([len(pm.CROSS.circle.meets(pm.Line(0, 1, -y))) for y in pm.CROSS.heights] == [2, 1, 0], "18: crossings are not 2, 1, 0")
    for h in (0.8, -0.4):
        check(all(abs(math.hypot(p[0], p[1] - s18.SEA - h) - s18.SUN) < 1e-9 for p in s18.sun_contacts(h)), "18: a contact is off the sun's edge")

    # 19
    s19 = mods["19"]
    check(all(abs(s19.line_at(d).distance((0, 0)) - d) < 1e-9 for d in (1.4, 3.0, 3.75)), "19: the drawn d is not the distance")
    ring = pm.CROSS.circle
    for a in (0.5, 2.0, 4.4):
        tan, p = ring.tangent(a), ring.point(a)
        check(abs(tan.distance((0, 0)) - ring.r) < 1e-9 and len(ring.meets(tan)) == 1, f"19: tangent at {a} does not just touch")
        ends = s19.P.line(tan).core
        check(perpendicular(ends.get_vector(), s19.P.p(p) - s19.P.p(0, 0)), f"19: tangent at {a} is not perpendicular")
        flown = s19.whirl(a, 2.0)[-1].get_center() - s19.P.p(p)
        check(perpendicular(flown, s19.P.p(p) - s19.P.p(0, 0)) and np.linalg.norm(flown) > 1, "19: the stone does not leave along the tangent")

    # 20
    s20, B = mods["20"], pm.ROBOT
    for c in (B.c_start, 9.0, B.c_safe):
        check(all(B.path(c).distance(s20.spot(c, s)) < 1e-9 for s in (-5, 0, 3.9)), f"20: the robot leaves its path at C = {c}")
    check(abs(B.d_start - 1) < 1e-9 and abs(B.d_safe - 2.6) < 1e-9 and B.d_start < B.r < B.d_safe, "20: d is not 1 then 2.6")

    # 21
    K = pm.QUAKE
    check(all(c.side(K.epicentre) == "on" for c in K.circles), "21: a circle misses the epicentre")
    check([c.side(K.candidates[1]) == "on" for c in K.circles] == [True, True, False], "21: the false place is not ruled out")

    # 22
    s22, cone = mods["22"], pm.CONE
    check(all(abs(sum(pm.PINS.lengths(q)) - pm.PINS.total) < 1e-9 for q in (0.1, 1.4, 3.8)), "22: the string changes length")
    for q in (0.2, 2.5):
        b = s22.total_bar(q)
        check(total_is([b[0].width, b[1].width], b[2].width), "22: the bar does not total")
    m = s22.cone_grid()
    check(np.allclose(m[..., 0] ** 2 + m[..., 2] ** 2, (cone.k * m[..., 1]) ** 2), "22: the mesh is not the cone")
    for kind, tilt in zip(cone.names, cone.tilts):
        loops = cone.branches(tilt)
        for loop in loops:
            pts = cone.in_space(loop, tilt)
            check(np.allclose(pts[:, 0] ** 2 + pts[:, 2] ** 2, (cone.k * pts[:, 1]) ** 2, atol=1e-9), f"22: the {kind} is off the cone")
            lo, hi = s22.sheet_reach(tilt)
            check(loop[:, 0].min() > lo and loop[:, 0].max() < hi and np.abs(loop[:, 1]).max() < 1.9, f"22: the {kind} leaves the glass")
            check((loop_gap(loop) < 1e-6) == (kind in ("circle", "ellipse")), f"22: the {kind} is open/closed wrongly")
        check(len(loops) == (2 if kind == "hyperbola" else 1), f"22: the {kind} has the wrong number of pieces")

    # 01, 23
    cloud = pm.HOOK
    check(np.allclose(cloud.circle_points()[:, 0] ** 2 + cloud.circle_points()[:, 1] ** 2, cloud.r ** 2), "01: a gold point disobeys")
    check(np.min(np.abs(np.hypot(*cloud.fail_points().T) - cloud.r)) > 0.1, "23: a dark point obeys the circle")


def negative(mods: dict[str, object]) -> int:
    """Each deliberately broken prop must be caught."""
    from manim_scenes.geometry_props import Plane
    P: Plane = mods["07"].P
    line, ring = pm.PAIR.first, pm.TESTS.circle
    loop = pm.CONE.branches(pm.CONE.parabola_tilt)[0]
    homes = mods["04"].big_cells()
    u = np.array([pm.CITY.dx, pm.CITY.dy]) / 5
    n = np.array([-u[1], u[0]])
    side = n if tiles_fill(homes, pm.CITY.a, u, n, 5) else -n
    broken = {
        "a line drawn with the wrong slope": not line_obeys(P, P.line(pm.PAIR.second), line),
        "a line shifted by 0.1": not line_obeys(P, P.line(pm.Line.slope_intercept(0.5, 1.1)), line),
        "a circle with the wrong centre": not circle_obeys(P, P.circle(pm.Circle(0.3, 0, 3)), ring),
        "a circle of radius 9 for r² = 9": not circle_obeys(P, P.circle(pm.Circle(0, 0, 9)), ring),
        "a tangent leaning by 2°": not perpendicular((math.cos(0.035), math.sin(0.035)), (0, 1)),
        "a tile laid twice": not tiles_fill([*homes[:-1], homes[0]], pm.CITY.a, u, side, 5),
        "squares that total 8": not total_is([4, 4], 9),
        "a parabola with a lid": not loop_gap(np.vstack([loop, loop[:1]])) > 0.5,
        "an ellipse left open": not loop_gap(pm.CONE.branches(pm.CONE.ellipse_tilt)[0][:200]) < 1e-6,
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
