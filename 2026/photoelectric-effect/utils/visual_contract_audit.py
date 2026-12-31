"""Check that the drawn geometry obeys the physics it illustrates.

Without rendering anything, this builds the lesson's props, reads the drawn
points back and compares them with ``utils.photo_models``:

* the energy field (04, 10, 13): a wave lifts 81 equal columns, a photon lifts
  one; only what stands above the coral sheet is green, and it is hν − φ tall;
* the photocell (05–07): electrons stay between the plates, twice the light is
  twice the electrons, red light frees none, the needle follows the current;
* two lanes (06): the leaders of faint and bright light run side by side;
* the spectrum (07): the border stands at φ's wavelength; the speed bar is √K;
* the hill (08): electrons ride on the slope and turn at K/V; the drawn
  current starts at −V₀ whatever the brightness;
* the ruler of time (09, 17): equal steps are factors of ten;
* energy bars (11) add up; Millikan's lines (12) are parallel and start at the
  threshold;
* the avalanche and the chip (14), the dust (15), the mirror and the arcs (16),
  the electron that becomes a wave (17).

    python -m utils.visual_contract_audit            # the contracts
    python -m utils.visual_contract_audit --negative # each deliberately broken prop must be caught
"""

from __future__ import annotations

import importlib
import sys

import numpy as np
from manim import RIGHT, UP, Scene

import config as cfg
from main import SCENE_MAP
from manim_scenes import photo_props as pp
from manim_scenes.stage3d import Stage
from utils import photo_models as pm
from utils.timing_audit import TimingRenderer

failures: list[str] = []
count = 0
CS, NA, VIO, RED = pm.CAESIUM, pm.SODIUM, pm.VIOLET, pm.RED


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


def field_drawn(heights: np.ndarray, phi: float, colour: str = "#A54CFF", scale: float = 0.9):
    """(stage, body) of an energy field, placed once."""
    stage = Stage(yaw=0.5, pitch=0.36, distance=22)
    return stage, stage.add_body(pp.EnergyField(lambda: heights, phi, colour, scale=scale))


def quad_centre(mob) -> np.ndarray:
    return np.asarray(mob.points, dtype=float)[::4][:4].mean(axis=0)


def tops_are(stage, body, heights: np.ndarray, phi: float) -> bool:
    """Every drawn column ends where ``heights`` (eV) says: the coloured part at min(E, φ), the green at E."""
    shown = set(map(id, body.mob.submobjects))
    n = body.n
    for rank in range(n * n):
        i, j = divmod(rank, n)
        E = float(heights[i, j])
        lower, upper = body.lower[3 * rank + 2], body.upper[3 * rank + 2]
        if (id(lower) in shown) != (E >= 0.015) or (id(upper) in shown) != (E - phi > 1e-3):
            return False
        for mob, level in ((lower, min(E, phi)), (upper, E)):
            if id(mob) in shown and not np.allclose(quad_centre(mob), stage.screen_point(body.top(i, j, level)), atol=0.012):
                return False
    return True


def equal_decades(x) -> bool:
    steps = np.diff([x(10.0 ** d) for d in range(pm.CLOCK.lo, pm.CLOCK.hi + 1)])
    return bool(np.allclose(steps, steps[0]) and steps[0] > 0)


def slope_of(line) -> float:
    a, b = line.get_start(), line.get_end()
    return float((b[1] - a[1]) / (b[0] - a[0]))


def on_slope(points: np.ndarray, module, volts: float) -> bool:
    share = (points[:, 0] + module.HALF) / (2 * module.HALF)
    return bool(np.allclose(points[:, 1] - 0.12, volts * module.RISE * share, atol=1e-6) and share.min() > -1e-9 and share.max() < 1 + 1e-9)


def leaders(lane) -> np.ndarray:
    """Centre of the green leader of a lane (its last drawn dot)."""
    return lane.submobjects[-1].get_center()


def mirror_obeys(heading: float, incoming, outgoing) -> bool:
    """Angle in = angle out for a mirror standing along ``heading`` (seen from above)."""
    along = np.array([np.cos(heading), 0, -np.sin(heading)])
    n = np.array([along[2], 0, -along[0]])
    d = np.asarray(incoming, dtype=float)
    return bool(np.allclose(d - 2 * (d @ n) * n, outgoing, atol=1e-9))


# ---------------------------------------------------------------------------
# The contracts
# ---------------------------------------------------------------------------


def run(mods: dict[str, object]) -> None:
    F = pm.FIELD
    # the energy field
    for share in (0.1, 0.33, 0.8):
        h = F.wave(share)
        stage, body = field_drawn(h, CS.phi)
        check(tops_are(stage, body, h, CS.phi), f"04: wave columns are wrong at {share}")
        check(sum(id(m) in set(map(id, body.mob.submobjects)) for m in body.lower) == 3 * 81, "04: 81 columns should be up")
    for light, metal in ((VIO, CS), (pm.GREEN, CS), (RED, CS), (VIO, NA), (pm.GREEN, NA)):
        h = F.photon(light.nm, 1.0)
        stage, body = field_drawn(h, metal.phi)
        check(tops_are(stage, body, h, metal.phi), f"10: photon column wrong for {light.name} on {metal.name}")
        shown = set(map(id, body.mob.submobjects))
        check(sum(id(m) in shown for m in body.lower) == 3, "10: a photon must lift one column only")
        green = sum(id(m) in shown for m in body.upper) == 3
        check(green == pm.frees(light.nm, metal), f"10: green piece wrong for {light.name} on {metal.name}")
        i, j = F.lucky
        tall = (body.top(i, j, light.photon) - body.top(i, j, metal.phi))[1] / body.unit_y
        check(not green or abs(tall - pm.k_max(light.nm, metal)) < 1e-9, "10: the green piece is not hν − φ")
    for nm, metal, seed, rate in ((RED.nm, CS, 1, 7.0), (pm.GREEN.nm, NA, 6, 15.0)):
        for t in np.linspace(0.4, 9, 12):
            h = F.rain(nm, t, rate=rate, seed=seed)
            stage, body = field_drawn(h, metal.phi)
            check(tops_are(stage, body, h, metal.phi) and not any(id(m) in set(map(id, body.mob.submobjects)) for m in body.upper), "10/13: weak photons must stay under the sheet")

    # the photocell
    scene = Scene(renderer=TimingRenderer())
    pp.prepare_scene(scene)
    cell = pp.Photocell(scene, nm=VIO.nm, bright=1.0)
    seen = {}
    for bright in (0.5, 1.0):
        cell.bright.value = bright
        seen[bright] = []
        for t in np.linspace(4, 14, 24):
            cell.clock.t = t
            p = cell.electron_points()
            seen[bright].append(len(p))
            check(len(p) == 0 or (np.abs(p[:, 0]).max() <= cell.GAP + 1e-9 and np.hypot(p[:, 1], p[:, 2]).max() < cell.PLATE), "05: an electron left the tube")
    check(abs(np.mean(seen[1.0]) / np.mean(seen[0.5]) - 2) < 0.2, "06: twice the light is not twice the electrons")
    top = pm.TUBE.current(0, 1.0)
    check(np.allclose([pm.TUBE.current(0, b) / top for b in (0, 0.25, 0.5, 1)], (0, 0.25, 0.5, 1)), "06: the graph is not a straight line")
    for nm in (680, RED.nm, 605, 590, 581):
        cell.nm.value = nm
        check(len(cell.electron_points()) == 0 and cell.current() == 0, f"07: electrons in {nm} nm light")
        check(cell.tint() == pm.colour(nm), "07: the beam has the wrong colour")
    for nm in (577, 525, 465, 400):
        cell.nm.value = nm
        check(cell.v0 > 0, f"07: no electrons in {nm} nm light")
    cell.nm.value, cell.volts.value = VIO.nm, -(pm.TUBE.v0 + 0.01)
    reach = [cell.electron_points()[:, 0].max() for cell.clock.t in np.linspace(5, 12, 30)]
    check(max(reach) < cell.GAP, "08: electrons cross beyond the stopping voltage")
    check(cell.current() == 0, "08: current beyond the stopping voltage")
    wire = cell.wire_path()
    check(np.allclose(wire[0], cell.stage.screen_point((cell.GAP + 0.14, 0, 0))) and np.allclose(wire[-1], cell.stage.screen_point((-cell.GAP - 0.14, 0, 0))), "05: the wire misses a plate")
    turn = [np.arctan2(*(m.submobjects[2].get_end() - m.submobjects[2].get_start())[[1, 0]]) for m in (pp.meter_face(v, [0, 0, 0]) for v in (0, 0.4, 0.8))]
    check(turn[0] > turn[1] > turn[2], "05: the needle turns the wrong way")

    # two lanes
    s6 = mods["06"]
    for u in (0.2, 0.55, 1.0):
        faint, bright = s6.lane(2.0, 7, u), s6.lane(-1.5, 28, u)
        check(abs(leaders(faint)[0] - leaders(bright)[0]) < 1e-6, "06: the leaders part")
        check(abs(leaders(faint)[0] - (-5.6 + 10.4 * u)) < 1e-6, "06: a leader is late")

    # the spectrum
    bar = pp.Spectrum([4.5, 1.9, 0], 5.4)
    for nm in (650, 579, 500, 400):
        check(abs(bar.nm_at((bar.x(nm) - (4.5 - 2.7)) / 5.4) - nm) < 1e-6, "07: spectrum map")
    check(abs(bar.border(CS.edge).get_x() - bar.x(1240 / 2.14)) < 1e-6, "07: the border is misplaced")
    check(bar.x(RED.nm) < bar.x(605) < bar.border(CS.edge).get_x() < bar.x(571) < bar.x(VIO.nm), "07: colours on the wrong side of the border")
    widths = [mods["07"]._speed_bar(v).submobjects[2].width for v in (0.25, 1.0)]
    check(abs(widths[0] / widths[1] - 0.5) < 1e-6, "07: the speed bar is not √K")
    red, orange, yellow = (np.array(pm.rgb(nm)) for nm in (RED.nm, 605, 575))
    check(red[1] < 0.25 and 0.4 < orange[1] < 0.75 and yellow[1] > 0.95, "07: red, orange and yellow look alike")

    # the hill
    s8 = mods["08"]
    clock, volts = pp.Clock(scene), pp.Knob(0.0)
    roll = s8.Roller(clock, volts)
    for v in (0.0, 0.42, 0.72, pm.TUBE.v0):
        volts.value = v
        for clock.t in (6.0, 9.5, 14.0):
            p = roll.points()
            check(len(p) > 3 and on_slope(p, s8, v), f"08: electrons off the slope at {v} V")
    axes = pp.plot_axes((-1.3, 2.3), (0, 1.15), x_length=11.0, y_length=5.0)
    heights = []
    for b in (0.5, 1.0):
        core = pp.curve_on(axes, lambda v, b=b: pm.TUBE.current(v, b), -pm.TUBE.v0, 2.15, cfg.UV, 7).core
        check(np.allclose(core.get_start(), axes.c2p(-pm.TUBE.v0, 0), atol=1e-6), "08: a curve does not start at −V₀")
        heights.append(core.get_end()[1] - axes.c2p(0, 0)[1])
    check(abs(heights[1] / heights[0] - 2) < 1e-3, "08: twice the light is not twice the current")

    # time
    ruler = pp.TimeRuler([0, 0, 0])
    C = pm.CLOCK
    check(equal_decades(ruler.x), "09: a step is not a factor of ten")
    for value in (C.wave, C.beams, C.atto):
        check(abs(ruler.flag(value, "x", cfg.GOLD).foot[0] - ruler.x(value)) < 1e-9, "09: a flag is misplaced")
    check(ruler.x(C.atto) < ruler.x(C.beams) < ruler.x(1.0) < ruler.x(C.wave), "09: flags out of order")
    gap = (ruler.x(C.wave) - ruler.x(C.beams)) / (ruler.x(10.0) - ruler.x(1.0))
    check(gap > 15, "09: 'over a million billion times' is not drawn")
    hand = pp.stopwatch([0, 0, 0], 1.6, lambda: 0.25)().submobjects[3]
    check(np.allclose(hand.get_end() / 1.216, RIGHT, atol=0.02), "01: a quarter turn should point to three o'clock")
    for i, text in enumerate(pp.PROMISES):
        card = pp.promise(i + 1, text, width=7.4)
        check(card.label.get_right()[0] < card.back.get_right()[0] - 0.05, "04: a promise leaves its card")

    # Einstein's bars and Millikan's lines
    s11 = mods["11"]
    whole, price, rest = s11.bar(0, 0, VIO.photon, "#FFFFFF"), s11.bar(0, 0, CS.phi, "#FFFFFF"), s11.bar(0, CS.phi, VIO.photon, "#FFFFFF")
    check(abs(whole.height - price.height - rest.height) < 1e-9, "11: price + rest is not the photon")
    check(abs(rest.get_bottom()[1] - price.get_top()[1]) < 1e-9 and abs(rest.get_top()[1] - whole.get_top()[1]) < 1e-9, "11: the bars do not stack")
    check(abs(rest.height / s11.UNIT - pm.TUBE.v0) < 1e-9, "11: the green bar is not as tall as the hill")
    s12 = mods["12"]
    axes = s12.make_axes()
    cs, na = (s12.line_for(axes, m, "#FFFFFF").core for m in (CS, NA))
    check(abs(slope_of(cs) - slope_of(na)) < 1e-6, "12: the lines are not parallel")
    for core, metal in ((cs, CS), (na, NA)):
        check(np.allclose(axes.p2c(core.get_start()), (metal.threshold, 0), atol=1e-6), "12: a line misses its threshold")
        for f, v in pm.MILLIKAN.points(metal):
            check(abs(v - pm.MILLIKAN.volts(f, metal)) <= pm.MILLIKAN.scatter, "12: a point is off the line")

    # counting
    s14 = mods["14"]
    A, chip = pm.CASCADE, pm.CHIP
    check([len(A.points(k + 0.4)) for k in range(A.hops)] == [A.gain ** k for k in range(A.hops)], "14: the avalanche is miscounted")
    for k, (x, y) in enumerate(A.plates):
        hit = A.landings[k + 1]
        check(np.abs(hit[:, 0] - x).max() < 0.68 and np.allclose(np.sign(hit[:, 1]), np.sign(y)), "14: electrons miss a plate")
    stage = Stage(yaw=0.42, pitch=0.62)
    for t in (1.0, 4.0, 9.0):
        wells = stage.add_body(s14.Wells(lambda t=t: chip.counts(t), 7.0))
        n = chip.counts(t).ravel()
        light = np.array([m.fill_rgbas[0, :3].sum() for m in wells.tiles])
        order = np.argsort(n)
        check(np.all(np.diff(light[order]) >= -1e-9), "14: a pixel with more electrons is darker")
        check(n.sum() == (chip.rain[2] + chip.settle < t).sum(), "14: an electron is missing")

    # dust
    s15 = mods["15"]
    g = pm.DUST.grains
    ground = s15.Ground(8.4, -4.6, 5.9, 20, 14)
    q = ground.quads.reshape(-1, 3)
    check(np.allclose(q[:, 1], s15.ground_height(q[:, 0], q[:, 2])), "15: the ground is not the ground")
    check(pm.DUST.lift(2.0, 1.0).min() > 0 and np.abs(g[:, 0]).max() < 8.4, "15: a grain is under the ground")

    # the mirror and the slits
    s16 = mods["16"]
    table = s16.Table()
    check(mirror_obeys(np.pi / 4, (1, 0, 0), (0, 0, -1)), "16: the mirror breaks the law of reflection")
    table.u.value = 1.5
    check(np.allclose(table.head(True), [s16.ARM / 2, 0, 0]) and np.allclose(table.head(False), [0, 0, -s16.ARM / 2]), "16: a photon leaves its path")
    table.u.value = 1.0
    check(np.allclose(table.head(None), 0) and np.allclose(table.head(True), 0), "16: the photon misses the mirror")
    slits = (0.65, -0.35)
    arcs = s16.ripples(0.3, slits, -4.6, 3.9, 1.0)
    for arc in arcs:
        pts = np.asarray(arc.points)[::4]
        round_ = min(np.ptp(np.hypot(pts[:, 0] + 4.6, pts[:, 1] - y)) for y in slits)
        check(round_ < 1e-3, "16: an arc is not centred on a slit")
    check(sum(pm.SPLITTER.through) == 6, "16: the tally is uneven")

    # the last picture
    s17 = mods["17"]
    dot, wave = s17.electron_wave(0, 0.0, 0.0), s17.electron_wave(0, 1.0, 0.0)
    check(dot.width < 1.4 and wave.width > 6, "17: the electron does not spread")


def negative(mods: dict[str, object]) -> int:
    """Each deliberately broken prop must be caught."""
    F, s8, s11 = pm.FIELD, mods["08"], mods["11"]
    good = F.photon(VIO.nm, 1.0)
    stage, body = field_drawn(good, CS.phi)
    two = good.copy()
    two[0, 0] = VIO.photon
    x = np.linspace(0, 1, 9)
    ride = s8.slope_point(x, 0.0, 0.7) + [0, 0.12, 0]
    axes = mods["12"].make_axes()
    line = mods["12"].line_for(axes, CS, "#FFFFFF").core
    steep = pp.curve_on(axes, lambda f: 1.1 * (pm.MILLIKAN.volts(f, NA)), NA.threshold, 8.3, "#FFFFFF", 5).core
    ruler = pp.TimeRuler([0, 0, 0])
    lane = mods["06"].lane
    broken = {
        "a second column paid by one photon": not tops_are(stage, body, two, CS.phi),
        "a column 0.1 eV too tall": not tops_are(stage, body, good + (good > 0) * 0.1, CS.phi),
        "a sheet at sodium's price": not tops_are(stage, body, good, NA.phi),
        "electrons floating above the hill": not on_slope(ride + [0, 0.1, 0], s8, 0.7),
        "electrons on a hill of the wrong height": not on_slope(ride, s8, 0.8),
        "a line with a different slope": not abs(slope_of(line) - slope_of(steep)) < 1e-6,
        "a ruler with equal seconds": not equal_decades(lambda s: s),
        "a leader that runs faster in bright light": not abs(leaders(lane(0, 7, 0.5))[0] - leaders(lane(0, 28, 0.55))[0]) < 1e-6,
        "a mirror turned by 5°": not mirror_obeys(np.pi / 4 + 0.087, (1, 0, 0), (0, 0, -1)),
        "a price bar cut too low": not abs(s11.bar(0, 0, 3.1, "#FFFFFF").height - s11.bar(0, 0, 2.0, "#FFFFFF").height - s11.bar(0, 2.14, 3.1, "#FFFFFF").height) < 1e-9,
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
