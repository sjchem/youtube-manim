"""Check that the drawn geometry obeys the physics it illustrates.

Without rendering anything, this builds the lesson's props, reads the drawn
points back and compares them with ``utils.sch_models``:

* crystals (02, 12, 14) are drawn to one scale; bottles glow in their own light;
* rings (03) lie at the fcc radii and electrons fly straight to their dots;
* the hugging circle (04) touches the wave and is four times smaller at half λ;
* the ball (05) keeps its energy; the wave (06) meets the floor it stands on;
* found electrons (07) follow |ψ|²; only E₁, 4E₁, 9E₁ land on the wall (08);
* ladders (09, 10, 11, 15, 16) have their steps at the computed energies;
* the squeezed box (12, 19) is as wide as the dot and its step climbs;
* the rope (17) turns the right way, four times faster on step two, and never
  changes its width; the needle (18) has one atom at its point.

    python -m utils.visual_contract_audit            # the contracts
    python -m utils.visual_contract_audit --negative # each deliberately broken prop must be caught
"""

from __future__ import annotations

import importlib
import sys

import numpy as np

import config as cfg
from main import SCENE_MAP
from manim_scenes import sch_props as sp
from utils import math_utils as mu
from utils import sch_models as pm

failures: list[str] = []
count = 0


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


def core(curve) -> np.ndarray:
    """The corner points of a glowing line (its last, sharp stroke)."""
    pts = np.asarray(curve[-1].points, dtype=float)
    return np.vstack([pts[0::4], pts[-1:]])


def seen_width(size: float, half: float = 4.3, px: int = 320) -> float:
    """Diameter (nm) of a drawn crystal, read from its opaque pixels."""
    a = sp.crystal_pixels(size, np.eye(3), px, half)[..., 3] > 128
    cols = np.where(a.any(axis=0))[0]
    return (cols[-1] - cols[0] + 1) * 2 * half / px


def drawn_to_scale(size: float, claimed: float) -> bool:
    return abs(seen_width(size) - 2 * sp.ATOM_R - claimed) < 0.36


def hugs(s4, lam: float, amp: float, x: float, radius: float) -> bool:
    """A circle of ``radius`` at ``x`` touches the wave and curves with it."""
    p, c, r = s4.hug(x, lam, amp, 0.0)
    xs = np.linspace(x - 0.05, x + 0.05, 21)
    pts = np.column_stack([xs, s4.shape(xs, lam, amp), 0 * xs])
    return bool(np.abs(np.linalg.norm(pts - c, axis=1) - radius).max() < 2e-3 and abs(np.linalg.norm(p - c) - radius) < 1e-6)


def lands(s8, ratio: float) -> bool:
    end = core(s8.trial(ratio)[0])[-1]
    return bool(abs(end[0] - s8.X1) < 1e-6 and abs(end[1] - s8.MIDY) < 0.03)


def steps_are(ys, energies, zero: float, unit: float) -> bool:
    return bool(np.allclose(np.asarray(ys, dtype=float), zero + unit * np.asarray(energies, dtype=float), atol=1e-6))


def turns_like(rope, n: int, seconds_angle: float) -> bool:
    """After energy × time = ``seconds_angle`` the loop has turned by −angle in the (Re, Im) plane."""
    mid = 120 // (2 * n)
    a, b = rope(n, 0.0)[mid], rope(n, seconds_angle)[mid]
    turned = np.arctan2(b[2], b[1]) - np.arctan2(a[2], a[1])
    return bool(abs((turned + seconds_angle + np.pi) % (2 * np.pi) - np.pi) < 1e-6)


def follows(positions, n: int) -> bool:
    hist = np.histogram(positions, 24, (0, 1), density=True)[0]
    return bool(np.abs(hist - pm.BOX.wave(n, (np.arange(24) + 0.5) / 24) ** 2).max() < 0.33)     # three standard deviations of 4,000 dots in 24 bins


def room_fits(group, size: float, per_nm: float) -> bool:
    """The floor line of a drawn box is as wide as the dot."""
    floor = next(m for m in group.submobjects if len(m.points) == 4 and abs(m.get_start()[1] - m.get_end()[1]) < 1e-9
                 and m.get_stroke_color().to_hex().upper() == cfg.WALL)
    return abs(abs(floor.get_end()[0] - floor.get_start()[0]) - per_nm * size) < 1e-6


# ---------------------------------------------------------------------------


def run(m: dict[str, object]) -> None:
    B = pm.BOX
    # crystals and bottles
    for d in pm.DOTS:
        check(drawn_to_scale(d.size, d.size), f"02/12: the {d.name} crystal is not drawn at {d.size:.2f} nm")
    widths = [seen_width(d.size) for d in pm.DOTS]
    check(all(np.diff(widths) > 0), "12: crystals must grow from blue to red")
    row = sp.Bottles()
    check([v.nm for v in row.vials] == [d.nm for d in pm.DOTS], "01: bottles in the wrong order")
    check(all(np.diff([row.above(k)[0] for k in range(5)]) > 0), "01: bottles from left to right")
    row.shine[4].value = 1.0
    row.stage.refresh()
    hue = row.vials[4].strips[1].fill_rgbas[0][:3]
    check(hue[0] > 2 * max(hue[1], hue[2]) * 0.9, "01: the lit red bottle is not red")
    line = m["01"].equation()
    for parts, color, name in (((0, 1, 3), cfg.BEND, "bending"), ((5,), cfg.LAND, "landscape"), ((8,), cfg.TOTAL, "total"), ((2, 6, 9), cfg.ELECTRON, "ψ")):
        check(all(g.get_fill_color().to_hex().upper() == color.upper() for k in parts for g in line[k].family_members_with_points()), f"01/19: {name} has the wrong colour")
    # rings
    s3 = m["03"]
    hits = s3.on_screen(pm.RINGS.hits(1500))
    r = np.hypot(hits[:, 1], hits[:, 2]) / s3.RING
    near = np.abs(r[:, None] - pm.RINGS.radii[None]).min(axis=1)
    check(near.max() < 6 * pm.RINGS.blur, "03: dots away from every ring")
    u = np.linspace(0, 1, 9)
    path = s3.flight(np.repeat(hits[:1], 9, axis=0), u)
    check(np.allclose(path[-1, 1:], hits[0, 1:]), "03: an electron misses its own dot")
    check(np.abs(path[path[:, 0] < s3.FILM][:, 1:]).max() < 1e-9, "03: electrons bend before the film")
    # bending
    s4 = m["04"]
    for lam in (s4.LONG, s4.SHORT):
        for x in (0.25 * lam, 0.18 * lam, 0.32 * lam):
            check(hugs(s4, lam, 0.95, x, s4.hug(x, lam, 0.95, 0)[2]), f"04: the circle does not touch at x = {x:.2f}")
        check(abs(s4.hug(0.25 * lam, lam, 0.95, 0)[2] - pm.bend_radius(0.95, lam)) < 1e-9, "04: radius at the crest")
    check(abs(s4.hug(0.25 * s4.LONG, s4.LONG, 1, 0)[2] / s4.hug(0.25 * s4.SHORT, s4.SHORT, 1, 0)[2] - 4) < 1e-9, "04: half the wave, a circle four times smaller")
    # the ball and the landscape
    grid = m["05"].land_grid()
    middle = grid[grid.shape[0] // 2]
    check(np.allclose(middle[:, 1], pm.HILLS.height(middle[:, 0])), "05: the sheet is not the landscape of the ball")
    for t in np.linspace(0.3, 6, 12):
        check(abs(float(pm.HILLS.height(pm.HILLS.at(t))) + pm.HILLS.motion(t) - pm.HILLS.total) < 5e-3, f"05: energy bar wrong at {t:.1f} s")
    s6, S = m["06"], pm.STEP
    x = np.linspace(0, S.length, 700)
    for high in (0.0, 1.5, 3.0, 7.0):
        w = s6.psi_on(high, x)
        check(abs(w[-1]) < 1e-6, f"06: ψ not zero at the right wall, floor {high}")
        top = max(p[1] for p in s6.ground(high)[2].points)
        check(abs(top - s6.sy(max(high, 0))) < 1e-6, f"06: floor drawn at the wrong height for {high} eV")
        left = s6.left_over(1.0, high, S.total)
        want = s6.UNIT * (S.total - high)
        check((len(left) == 0) if want <= 0 else abs(left[0].get_length() - want) < 1e-6, f"06: green arrow wrong for {high} eV")
    tail = s6.psi_on(7.0, x[x > S.edge])
    check(np.all(np.diff(np.abs(tail)) < 1e-9) and abs(tail[0]) > 0.05, "06: beyond the wall ψ must fade, starting above zero")
    # electrons found
    s7 = m["07"]
    at = (s7.landed(4000)[:, 0] - s7.X0) / (s7.X1 - s7.X0)
    check(follows(at, s7.N), "07: dots do not follow |ψ|²")
    check(follows(B.hits(2, 4000), 2), "19: dots do not follow |ψ|²")
    s8 = m["08"]
    for ratio in (1, 4, 9):
        check(lands(s8, ratio), f"08: {ratio} E₁ must land on the wall")
    for ratio in (0.6, 1.4, 2.5, 6.0):
        check(not lands(s8, ratio), f"08: {ratio} E₁ must miss the wall")
    # ladders
    s9 = m["09"]
    for length in (1.0, 0.86, 0.73):
        for n in (1, 2, 3):
            sheet = s9.sheet(n, length)
            level = s9.height(n, length)
            check(np.abs(sheet[:, [0, -1], 1] - level).max() < 1e-9, f"09: sheet {n} not held at the walls")
            check(abs(level - s9.UNIT * n * n / length ** 2) < 1e-9, f"09: step {n} at the wrong height for L = {length}")
            check(abs(np.ptp(sheet[..., 0]) - s9.WIDE * length) < 1e-9, f"09: sheet {n} not as wide as the box")
    s10 = m["10"]
    big, half = [s10.step(B, n, s10.X0)[0].get_y() for n in (1, 2)], s10.step(pm.HALF_BOX, 1, s10.HX)[0]
    check(steps_are(big, [B.energy(1), B.energy(2)], s10.FLOOR, s10.UNIT), "10: steps at the wrong height")
    check(abs(half.get_y() - big[1]) < 1e-9, "10: the half box's first step must be level with step two")
    check(abs(half.get_length() / s10.step(B, 1, s10.X0)[0].get_length() - 0.5) < 1e-9, "10: the half box is not half as wide")
    s11 = m["11"]
    check(abs((s11.rx(1e-6) - s11.rx(1e-9)) - (s11.rx(1e-30) - s11.rx(1e-33))) < 1e-9, "11: equal marks must be equal factors")
    check(s11.rx(pm.BALL.wavelength) < s11.rx(pm.BALL.proton) < s11.rx(1e-10) < s11.rx(0.072), "11: order of sizes")
    drawn = s11.ladder(4.0, -1, 1, 0.0, 9.4)[0].points[0::4, 1]
    check(np.allclose(drawn, pm.rungs(4.0, 9.4)), "11: rungs at the wrong height")
    # the answer
    s12 = m["12"]
    for d in pm.DOTS:
        floor = s12.plate(d.size, s12.FLOOR)
        check(abs(np.ptp(floor[:, 0]) - s12.PER_NM * d.size) < 1e-6,
              f"12: the box of the {d.name} dot has the wrong width")
        sheet = s12.sheet(d.size)
        check(np.allclose(sheet[:, [0, -1], 0], [floor[0, 0], floor[1, 0]])
              and np.allclose(sheet[:, [0, -1], 1], s12.step_y(d.size)),
              f"12: the wave of the {d.name} dot does not end at both walls")
        check(abs(s12.step_y(d.size) - s12.FLOOR - s12.PER_EV * (d.gap - pm.BULK_GAP)) < 2e-3, f"12: step of the {d.name} dot")
        check(room_fits(m["19"].small_room(d, 0, 0), d.size, 0.256), f"19: the box of the {d.name} bottle has the wrong width")
    check(all(np.diff([s12.step_y(v) for v in np.linspace(6.2, 2.1, 30)]) > 0), "12: squeezing must lift the step")
    s13 = m["13"]
    check(all(s13.gy(pm.brus(v)) > s13.gy(pm.dot_gap(v)) for v in np.linspace(2.1, 6.0, 20)), "13: the simple box must run above the measured curve")
    V, F = s13.lump()
    check(all(0 <= i < len(V) for f in F for i in f), "13: the lump has a loose face")
    s14 = m["14"]
    for size in (2.1, 3.6, 6.2):
        far = np.hypot(*(s14.feed(size, 3.3)[:, :2] - [s14.LX, s14.LY]).T)
        check(far.max() < s14.LR and far.min() > 0.6 * size / 2, f"14: loose atoms outside the lens or inside the {size} nm crystal")
    # the atom
    s15 = m["15"]
    sheet = s15.pit(1.0)
    rad = np.hypot(sheet[..., 0], sheet[..., 2])
    free = sheet[..., 1] > -s15.DEEP + 1e-6
    check(np.allclose((sheet[..., 1] * rad)[free], -1.45), "15: the pit is not −1/r")
    for n in range(1, 5):
        e = pm.HYDROGEN.energy(n)
        check(abs(s15.level(n) - s15.ZERO - s15.UNIT * e) < 1e-9, f"15: step {n} at the wrong height")
        if s15.reach(e) < 5.4:
            check(abs(-2 * pm.RYDBERG / (s15.reach(e) / s15.A0) - e) < 1e-9, f"15: step {n} does not end on the wall of the pit")
    s16 = m["16"]
    check(abs((s16.ey(3) - s16.ey(2)) / s16.UNIT - 1.89) < 0.002, "16: the fall is not 1.89 eV long")
    check(abs(s16.nx(656) - s16.R0 - (s16.R1 - s16.R0) * 256 / 300) < 1e-9, "16: 656 nm at the wrong place")
    # time
    s17 = m["17"]
    for n in (1, 2):
        for a in (0.4, 1.7, 4.0):
            check(turns_like(s17.rope, n, a), f"17: rope {n} turns the wrong way at {a}")
            p = s17.rope(n, a)
            check(np.allclose(np.hypot(p[:, 1], p[:, 2]), np.abs(np.sin(n * np.pi * s17.X))), f"17: rope {n} changes its width")
    check(abs(B.energy(2) / B.energy(1) - 4) < 1e-9, "17: step two must turn four times faster")
    s18 = m["18"]
    tip = s18.needle_atoms()
    check((tip[:, 1] == tip[:, 1].min()).sum() == 1, "18: the needle must end in one atom")
    metal = sp.slab(13, 2, 5, s18.STEP)
    check(any(np.allclose(q, [0, 0, 0]) for q in metal) and abs(s18.STEP / s18.NM - pm.NEEDLE.spacing) < 1e-12, "18: the needle does not start above an atom")
    x = np.arange(-3, 4) * pm.NEEDLE.spacing
    check(np.allclose(pm.NEEDLE.current(x), 1) and np.all(pm.NEEDLE.current(x + pm.NEEDLE.spacing / 2) < 1), "18: the current must peak above atoms")


def negative(m: dict[str, object]) -> int:
    """Each deliberately broken prop must be caught."""
    s4, s8, s12, s17 = m["04"], m["08"], m["12"], m["17"]
    crest = 0.25 * s4.LONG
    broken = {
        "a blue crystal drawn at red size": not drawn_to_scale(pm.RED.size, pm.BLUE.size),
        "a hugging circle 10 % too large": not hugs(s4, s4.LONG, 0.95, crest, 1.1 * pm.bend_radius(0.95, s4.LONG)),
        "an energy 8 % too high that lands": not lands(s8, 1.08),
        "evenly spaced steps": not steps_are([0, 1, 2], [1, 4, 9], 0, 1),
        "a box wider than its dot": abs(np.ptp(s12.plate(pm.RED.size, s12.FLOOR)[:, 0]) - s12.PER_NM * pm.BLUE.size) > 1e-6,
        "a rope that turns backwards": not turns_like(lambda n, a: s17.rope(n, -a), 1, 0.7),
        "a rope on step two that is too slow": not turns_like(lambda n, a: s17.rope(n, a / 2), 2, 0.7),
        "electrons spread evenly": not follows(np.linspace(0, 1, 4000), 3),
        "electrons from the wrong wave": not follows(pm.BOX.hits(2, 4000), 3),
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
