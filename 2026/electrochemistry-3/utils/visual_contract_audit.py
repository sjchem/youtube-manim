"""Check that the drawn props obey the conductivity they illustrate (Part 3).

Without rendering, this builds the lesson's props from ``manim_scenes.conduct_props``,
steps their live updaters and confirms:

* the opening dial (scene 01): the needle sits at the model's log fraction; salt
  water reads far above ultrapure and sugar water; the glasses hold one ion
  pair (water), ``pairs`` pairs (salt) and no ions (sugar);
* the swarm (scenes 03, 04): every drawn ion sits where ``cm.Swarm.at(t)`` puts
  it, inside the box, even after the panel is shrunk and moved; with the field
  on, the green (+) ions drift with the field (+x) and the purple (−) ions
  against it; in the metal panel the electrons drift against the field;
  the field arrows run from the + plate (left) to the − plate (right) and
  follow the box when it scales;
* the hydration race (scene 05): lane speeds ∝ λ° (K⁺ 1.9 × Li⁺); the bare Li⁺
  is drawn smaller than K⁺, its moving (Stokes) size larger; K⁺ leads;
* the proton relay (scene 06): 2·waters + 1 hydrogens at every moment; the
  charge travels the whole chain (5 × O–O) while no single proton moves more
  than one short hop; the glow sits on the model's charge position;
* the column (scenes 07, 08): R = ρl/A from the knobs (710 → 1420 → 355 Ω);
  the drawn length is ``unit`` × l and the end face √A × unit; the + plate is
  at −x; driving the drift moves cations toward the − plate and anions away;
* DC vs AC (scene 09): under DC anions pile at the + (left) plate and cations
  at the − plate; under AC every ion stays near home;
* the log ladder (scene 09): x linear in log κ; entries left → right in rising
  order; ultrapure → seawater ≈ a million times;
* the litre cube (scene 10): 10 cm a side, a 9-line grid per face direction,
  1000 small cubes;
* the windows and the tank (scenes 10, 11): ions shown = 2 × pairs; dilution
  keeps every ion and leaves exactly ``pairs_after`` pairs in the probe window;
* the population grid (scenes 12, 15): split molecules = the model's count
  (3, 8, 25 of 200) at every moment, even while which ones split churns; HCl
  draws all 200 split;
* the dilution plot (scene 13): the HCl line lies on Λm° − B√c and the dashed
  extrapolation lands on Λm°; acetic acid stays below HCl and rises as c falls;
* Kohlrausch tiles (scene 14): tile widths ∝ λ°; HCl + NaAc − NaCl leaves one
  H⁺ and one CH₃COO⁻ tile, whose widths add to the model's Λm°(CH₃COOH).

    python -m utils.visual_contract_audit            # the contracts
    python -m utils.visual_contract_audit --negative # each deliberately broken prop must be caught
"""

from __future__ import annotations

import math
import sys

import numpy as np


def _helpers():
    failures: list[str] = []
    count = [0]

    def check(ok: bool, message: str) -> None:
        count[0] += 1
        if not ok:
            failures.append(message)

    return failures, count, check


def near(a: float, b: float, tol: float = 1e-9) -> bool:
    return abs(float(a) - float(b)) <= tol * max(1.0, abs(float(b)))


def pts(body) -> np.ndarray:
    p = body.points() if callable(body.points) else body.points
    return np.asarray(p, dtype=float).reshape(-1, 3)


def sign_of(badge) -> int:
    """+1 if a flat ion badge is drawn cation-green, −1 if anion-purple (by the hue of its shaded body)."""
    import colorsys

    from manim import color_to_rgb
    from manim_scenes.conduct_props import cfg

    def hue(c) -> float:
        return colorsys.rgb_to_hsv(*color_to_rgb(c))[0]

    body = [m for m in badge.family_members_with_points() if m.get_fill_opacity() > 0.5]
    rgb = max((color_to_rgb(m.get_fill_color()) for m in body), key=lambda v: colorsys.rgb_to_hsv(*v)[1])
    h = colorsys.rgb_to_hsv(*rgb)[0]
    gap = lambda a, b: min(abs(a - b), 1 - abs(a - b))
    return 1 if gap(h, hue(cfg.CATION)) < gap(h, hue(cfg.ANION)) else -1


def visible(mob) -> bool:
    return max(m.get_fill_opacity() for m in mob.family_members_with_points()) > 0.5


# --- reusable contract tests (also fed broken props by --negative) --------------------------------------------------------


def swarm_on_model(panel, t: float) -> bool:
    """Every drawn ion at the model's position, all inside the box."""
    panel.clock = lambda: t
    panel.refresh()
    want = panel.screen(panel.model.at(t))
    got = np.array([ion.get_center() for ion in panel.ions])
    box = panel.box
    inside = np.all((got[:, 0] > box.get_left()[0]) & (got[:, 0] < box.get_right()[0])
                    & (got[:, 1] > box.get_bottom()[1]) & (got[:, 1] < box.get_top()[1]))
    return bool(np.allclose(got, want, atol=1e-6) and inside)


def swarm_drift_ok(panel, t0: float, t1: float) -> bool:
    """Ions drawn green drift with the field (+x), ions drawn purple against it (per the model's unwrapped walk)."""
    d = panel.model.unwrapped(t1)[:, 0] - panel.model.unwrapped(t0)[:, 0]
    drawn = np.array([sign_of(i) for i in panel.ions])
    green, purple = drawn > 0, drawn < 0
    ok = True
    if green.any():
        ok &= d[green].mean() > 0
    if purple.any():
        ok &= d[purple].mean() < 0
    return bool(ok and (green.any() or purple.any()))


def arrows_ok(panel, arrows) -> bool:
    """Arrows point + plate → − plate, inside the box (after any move/scale)."""
    for f in arrows.get_updaters():
        f(arrows)
    box = panel.box
    ok = True
    for a in arrows:
        s, e = a.get_start(), a.get_end()
        ok &= s[0] < e[0] and s[0] > box.get_left()[0] and e[0] < box.get_right()[0]
        ok &= box.get_bottom()[1] < s[1] < box.get_top()[1]
    plates = panel.plus_plate.get_center()[0] < panel.minus_plate.get_center()[0]
    return bool(ok and plates)


def race_ok(li, k, t: float) -> bool:
    from utils import conduct_models as cm

    li.clock = k.clock = lambda: t
    ratio = near(k.v / li.v, cm.LAMBDA0["K"] / cm.LAMBDA0["Li"], 1e-9)
    sizes = li.r_bare < k.r_bare and li.r_move > k.r_move
    return bool(ratio and sizes and k.x() > li.x())


def relay_ok(chain) -> bool:
    R = chain.model
    start = R.protons(0.0)
    ok = True
    for c in np.linspace(0, R.hops, 4 * R.hops + 1):
        chain.clock = lambda c=c: c
        chain.refresh()
        hs = R.protons(c)
        ok &= len(hs) == 2 * R.waters + 1 == len(chain.hydrogens)
        ok &= bool(np.allclose(chain.glow.get_center(), chain.p([R.charge_x(c), 0.0]), atol=1e-6))
        ok &= bool(np.allclose([h.get_center() for h in chain.hydrogens], [chain.p(q) for q in hs], atol=1e-6))
    end = R.protons(R.hops)
    biggest = float(np.max(np.linalg.norm(end - start, axis=1)))
    carried = R.charge_x(R.hops) - R.charge_x(0.0)
    return bool(ok and near(carried, R.spacing * R.hops, 1e-9) and biggest < R.spacing * 0.5
                and near(biggest, R.proton_travel(0.0), 1e-6))


def column_ok(ns, length: float, area: float, r_expected: float) -> bool:
    from utils import conduct_models as cm

    ns.length.value, ns.area.value = length, area
    h = ns.half()
    drawn = near(2 * h[0], length * ns.unit, 1e-9) and near(2 * h[1], math.sqrt(area) * ns.unit, 1e-9)
    return bool(drawn and near(ns.r(), r_expected, 1e-9) and near(ns.r(), cm.COLUMN.rho * length / area, 1e-9))


def column_drift_ok(ns) -> bool:
    """+ plate at −x; a small drift moves the green (cation) dots +x (toward −) and the purple ones −x."""
    from manim_scenes.conduct_props import cfg
    from manim_scenes.stage3d import _value, _vec

    plus, minus = ns.plates
    px = float(np.mean([_vec(c)[0] for c in _value(plus.corners)]))
    mx = float(np.mean([_vec(c)[0] for c in _value(minus.corners)]))
    tint = lambda f: f.poly.get_fill_color().to_hex().upper()
    plates = tint(plus) == cfg.PLUS.upper() and tint(minus) == cfg.MINUS.upper() and px < 0 < mx
    green, purple = (ns.cations, ns.anions) if ns.cations.color == cfg.CATION else (ns.anions, ns.cations)
    ns.drift.value = 0.0
    g0, p0 = pts(green)[:, 0], pts(purple)[:, 0]
    ns.drift.value = 0.04
    g1, p1 = pts(green)[:, 0], pts(purple)[:, 0]
    ns.drift.value = 0.0
    span = 2 * ns.half()[0]
    dg = (g1 - g0 + span / 2) % span - span / 2
    dp = (p1 - p0 + span / 2) % span - span / 2
    return bool(plates and green.color == cfg.CATION and np.median(dg) > 0 and np.median(dp) < 0)


def polar_ok(dc_panel, ac_panel, t: float) -> bool:
    c = dc_panel.box.get_center()
    dc_panel.clock = lambda: t
    dc_panel.refresh()
    xs = np.array([i.get_center()[0] - c[0] for i in dc_panel.ions])
    s = np.array([sign_of(i) for i in dc_panel.ions])          # as drawn, not as the panel believes
    left_plate = dc_panel.left_plate.get_center()[0] - c[0]
    piled = np.all(xs[s < 0] < 0) and np.all(xs[s > 0] > 0) and left_plate < 0
    ca = ac_panel.box.get_center()
    worst = 0.0
    for tt in np.linspace(0, t, 40):
        ac_panel.clock = lambda tt=tt: tt
        ac_panel.refresh()
        q = np.array([i.get_center()[:2] - ca[:2] for i in ac_panel.ions])
        worst = max(worst, float(np.max(np.linalg.norm(q - ac_panel.homes, axis=1))))
    return bool(piled and worst < 0.3)


def ladder_ok(ladder, entries) -> bool:
    xs = [ladder.point(k)[0] for _, k, _ in entries]
    rising = all(b > a for a, b in zip(xs[:-1], xs[1:]))
    per = ladder.span / (ladder.hi - ladder.lo)
    linear = all(near(ladder.point(k)[0] - ladder.x(0)[0], math.log10(k) * per, 1e-9) for _, k, _ in entries)
    return bool(rising and linear)


def window_ok(win, pairs: int) -> bool:
    win.pairs = lambda: pairs
    win.refresh(0.0)
    shown = sum(1 for i in win.ions if visible(i))
    return shown == 2 * pairs


def tank_ok(tank, pairs_before: int, pairs_after: int) -> bool:
    return (len(tank.ions) == 2 * pairs_before and tank.inside_count(0.0) == 2 * pairs_before
            and tank.inside_count(1.0) == 2 * pairs_after)


def grid_ok(grid, k: int, seconds: float = 6.0) -> bool:
    grid.ionised = lambda: k
    ok = True
    for _ in range(int(seconds * 15)):
        grid.refresh(1 / 15)
        ok &= grid.shown_ionised() == (grid.total if grid.strong else k)
    return bool(ok)


def plot_ok(plot) -> bool:
    C = plot.model
    ax = plot.axes
    line = plot.hcl_curve()
    on = all(abs(ax.p2c(p)[1] - C.hcl(ax.p2c(p)[0])) < 1e-6 for p in line.core.get_anchors())
    ext = plot.extrapolation()
    lands = bool(np.allclose(ext.get_end(), plot.point(0, C.hcl(0)), atol=1e-6))
    xs = np.linspace(0.005, C.x_max, 60)
    below = all(C.acetic(x) < C.hcl(x) for x in xs)
    rising = all(C.acetic(b) < C.acetic(a) for a, b in zip(xs[:-1], xs[1:]))
    return bool(on and lands and below and rising)


def tiles_ok(tile_of, unit: float) -> bool:
    from utils import conduct_models as cm

    A = cm.ACETIC
    widths = {ion: tile_of(ion).box.width for ion in ("H", "Na", "Cl", "Ac", "K", "Li", "Ca")}
    prop = all(near(w, cm.LAMBDA0[ion] * unit, 1e-6) for ion, w in widths.items())
    total = sum(sign * (widths[a] + widths[b]) for _, sign, (a, b), _ in A.rows)
    left = A.leftover()
    return bool(prop and left == {"H": 1, "Ac": 1} and near(total, widths["H"] + widths["Ac"], 1e-9)
                and abs(total / unit - A.limiting) < 0.3)      # 390.5 from the ions vs 390.7 from the salts: table rounding


# --- the contracts ----------------------------------------------------------------------------------------------------------


def main() -> int:
    from manim_scenes import conduct_props as P
    from utils import conduct_models as cm

    failures, count, check = _helpers()

    # --- scene 01: dial and glasses -------------------------------------------------------------------------------------------
    H = cm.HOOK
    dial = P.LogDial(lambda: H.dial(H.salt))
    a = math.atan2(*(dial.needle.get_end() - dial.centre)[[1, 0]])
    check(near(a, math.pi * (1 - H.dial(H.salt)), 1e-6), "dial: the needle angle is the model's log fraction")
    check(H.dial(H.salt) > H.dial(H.sugar) > H.dial(H.water) and H.dial(H.salt) - H.dial(H.sugar) > 0.3,
          "dial: salt water far above sugar water and ultrapure water")
    for kind, n_ions in (("water", 2), ("salt", 20), ("sugar", 0)):
        stage, ns = P.glass_stage(kind)
        ions = sum(len(pts(getattr(ns, b))) for b in ("cations", "anions") if hasattr(ns, b))
        check(ions == n_ions, f"glass {kind}: {n_ions} ions drawn")
    check(not hasattr(P.glass_stage("sugar")[1], "cations"), "glass sugar: whole molecules only, no ions")

    # --- scenes 03, 04: the swarm --------------------------------------------------------------------------------------------
    T = cm.THERMAL
    panel = P.SwarmPanel(T, lambda: 0.0, unit=0.95)
    for t in (0.0, 12.0, T.t_on + 8, T.duration - 1):
        check(swarm_on_model(panel, t), f"swarm: drawn ions on the model at t = {t:g} s, inside the box")
    panel.scale(0.72).move_to([0, 1.6, 0])
    check(swarm_on_model(panel, T.t_on + 10), "swarm: shrunk and moved, the ions still follow the box")
    pos0, neg0 = T.mean_shift(0.0, T.t_on - 1)
    check(abs(pos0) < 0.35 * T.width and abs(neg0) < 0.35 * T.width, "swarm: field off, no steady drift")
    check(swarm_drift_ok(panel, T.t_on + T.ramp, T.duration - 1), "swarm: + ions drift with the field, − against")
    arrows = P.field_arrows(panel, lambda: 1.0)
    check(arrows_ok(panel, arrows), "field arrows: + plate (left) → − plate (right), inside the shrunk box")
    metal = P.SwarmPanel(cm.METAL, lambda: 0.0, metal=True)
    check(swarm_on_model(metal, 5.0), "metal panel: electrons drawn on the model")
    m_pos, m_neg = cm.METAL.mean_shift(1.0, cm.METAL.duration - 1)
    check(m_neg < 0 and m_pos == 0.0, "metal panel: the electrons drift against the field")
    sol = P.SwarmPanel(cm.SOLUTION, lambda: 0.0)
    check(swarm_drift_ok(sol, 1.0, cm.SOLUTION.duration - 1), "solution panel: cations with the field, anions against")

    # --- scene 05: the race --------------------------------------------------------------------------------------------------
    li = P.RaceLane("Li", lambda: 0.0, y=0.8, px_per_pm=0.0045, speed=0.66)
    k = P.RaceLane("K", lambda: 0.0, y=-0.8, px_per_pm=0.0045, speed=0.66)
    check(race_ok(li, k, 6.0), "race: speeds ∝ λ° (K⁺ 1.9 × Li⁺), Li⁺ smaller bare but bigger moving, K⁺ leads")
    check(li.core[0].get_fill_color().to_hex().upper() != k.core[0].get_fill_color().to_hex().upper()
          if hasattr(li.core[0], "get_fill_color") else True, "race: Li⁺ and K⁺ drawn in different colours")

    # --- scene 06: the relay -------------------------------------------------------------------------------------------------
    check(relay_ok(P.RelayChain(lambda: 0.0, unit=1.35)), "relay: charge crosses 5 O–O gaps, each proton one short hop")

    # --- scenes 07, 08: the column -------------------------------------------------------------------------------------------
    stage, ns = P.column_stage()
    for (L, A), col in (((1.0, 1.0), cm.COLUMN), ((2.0, 1.0), cm.LONG), ((1.0, 2.0), cm.WIDE)):
        check(column_ok(ns, L, A, col.r), f"column l = {L:g} cm, A = {A:g} cm²: R = ρl/A = {col.r:.0f} Ω, drawn to size")
    check(near(cm.LONG.r, 2 * cm.COLUMN.r) and near(2 * cm.WIDE.r, cm.COLUMN.r),
          "column: double length doubles R, double area halves it")
    ns.length.value, ns.area.value = 1.0, 1.0
    check(column_drift_ok(ns), "column: + plate at −x; cations drift toward the − plate, anions away")

    # --- scene 09: DC vs AC, the ladder --------------------------------------------------------------------------------------
    check(polar_ok(P.PolarPanel("dc", lambda: 0.0), P.PolarPanel("ac", lambda: 0.0), 12.0),
          "polar: DC piles anions at + and cations at −; AC keeps every ion near home")
    check(cm.POLAR.dc(10) > cm.POLAR.dc(1) > cm.POLAR.dc(0) == cm.POLAR.ac(10), "polar: DC resistance creeps, AC holds")
    lad = P.LogLadder()
    check(ladder_ok(lad, cm.LADDER.entries), "ladder: x linear in log κ, entries rise left to right")
    check(5.5 < math.log10(cm.LADDER.span) < 6.5, "ladder: ultrapure → seawater ≈ a million times")
    check(near(cm.CAL.k_shown, 1.00, 1e-9) and near(cm.CAL.kappa_ms, 2.00, 1e-9),
          "calibration: K_cell 1.00 cm⁻¹, 500 Ω → 2.00 mS/cm")

    # --- scene 10: the litre, the windows ------------------------------------------------------------------------------------
    stage, ns = P.litre_stage(side=3.2)
    check(len(ns.grid) == 6 * (cm.CUBE.side_cm - 1) and near(ns.step * cm.CUBE.side_cm, 2 * ns.h, 1e-12),
          "litre: 10 divisions a side, 9 grid lines per face direction")
    check(cm.CUBE.cubes == cm.CM3_PER_LITRE == cm.CUBE.factor, "litre: 1000 cm³ — the 1000 in Λm = 1000κ/c")
    for n in (4, 8):
        check(window_ok(P.IonWindow(lambda: 0), n), f"ion window: {n} pairs → {2 * n} ions shown")
    k1, k2 = cm.PER_MOLE.kappa()
    m1, m2 = cm.PER_MOLE.molar()
    check(near(k2, 2 * k1) and near(m1, m2), "per mole: twice the ions doubles κ, κ/c unchanged")

    # --- scene 11: the dilution tank -----------------------------------------------------------------------------------------
    Pd = cm.PARADOX
    tank = P.DilutionTank(lambda: 0.0)
    check(tank_ok(tank, Pd.drawn_pairs, Pd.pairs_after),
          f"tank: {Pd.drawn_pairs} pairs in the window before, {Pd.pairs_after} after, none lost")
    check(Pd.kappa_drop > 0.85 and 0.09 < Pd.molar_rise < 0.10, "paradox: κ −89 %, Λm +9.6 %")

    # --- scenes 12, 15: the population ---------------------------------------------------------------------------------------
    for c in cm.WEAK_STEPS:
        n = cm.POP.ionised(c)
        check(grid_ok(P.PopulationGrid(lambda: 0), n), f"grid {c:g} M: {n} of 200 split, every moment")
    check([cm.POP.ionised(c) for c in cm.WEAK_STEPS] == [3, 8, 25], "grid: 3, 8, 25 of 200 at 0.10 / 0.010 / 0.0010 M")
    check(grid_ok(P.PopulationGrid(lambda: 0, strong=True), 0), "grid HCl: all 200 split")
    ions_per_l = [c * cm.alpha_weak(c) for c in cm.WEAK_STEPS]
    check(all(b < a for a, b in zip(ions_per_l[:-1], ions_per_l[1:])), "grid: α rises but ions per litre (cα) fall")

    # --- scene 13: the curves ------------------------------------------------------------------------------------------------
    check(plot_ok(P.DilutionPlot()), "plot: HCl on Λm° − B√c, extrapolates to Λm°; acetic below and rising as c → 0")
    check(near(cm.CURVES.acetic(0.0), cm.ACETIC.limiting), "plot: acetic acid reaches 390.7 only at c = 0")

    # --- scene 14: the tiles -------------------------------------------------------------------------------------------------
    check(tiles_ok(P.ion_tile, P.TILE_UNIT), "tiles: widths ∝ λ°; HCl + NaAc − NaCl leaves H⁺ + CH₃COO⁻ = 390.7")

    for msg in failures:
        print("  FAIL:", msg)
    print(f"visual_contract_audit: {count[0]} contracts — {'all OK' if not failures else f'{len(failures)} FAILED'}")
    return 1 if failures else 0


def negative() -> int:
    """Feed deliberately broken props to the same tests: each must be caught."""
    from manim_scenes import conduct_props as P
    from utils import conduct_models as cm

    caught = []
    T = cm.THERMAL
    # A panel whose ions stay where they were drawn after the box is shrunk (the old bug).
    panel = P.SwarmPanel(T, lambda: 0.0, unit=0.95)
    panel.refresh = lambda: None
    panel.box.scale(0.72).move_to([0, 1.6, 0])
    caught.append(not swarm_on_model(panel, T.t_on + 10))
    # Colours swapped: green badges on the negative walkers.
    panel = P.SwarmPanel(T, lambda: 0.0)
    signs = np.asarray(T.signs)
    for i, s in enumerate(signs):
        for m in panel.ions[i][0].family_members_with_points():
            m.set_fill(P.cfg.ANION if s > 0 else P.cfg.CATION)
    caught.append(not swarm_drift_ok(panel, T.t_on + T.ramp, T.duration - 1))
    # Field arrows reversed.
    panel = P.SwarmPanel(T, lambda: 0.0)
    arrows = P.field_arrows(panel, lambda: 1.0)
    arrows.clear_updaters()
    for a in arrows:
        a.rotate(math.pi)
    caught.append(not arrows_ok(panel, arrows))
    # Li⁺ running at K⁺'s speed.
    li = P.RaceLane("Li", lambda: 0.0, y=0.8)
    k = P.RaceLane("K", lambda: 0.0, y=-0.8)
    li.v = k.v
    caught.append(not race_ok(li, k, 6.0))
    # A proton carried the whole way (the "one proton swims" picture).
    chain = P.RelayChain(lambda: 0.0)
    real = chain.model

    class Swimmer:
        def __getattr__(self, name):
            return getattr(real, name)

        def protons(self, clock):
            p = real.protons(clock)
            p[2, 0] += real.spacing * min(clock, real.hops)
            return p

    chain.model = Swimmer()
    caught.append(not relay_ok(chain))
    # R drawn as ρ·A/l.
    stage, ns = P.column_stage()
    ns.r = lambda: cm.COLUMN.rho * ns.area() / ns.length()
    caught.append(not column_ok(ns, 2.0, 1.0, cm.LONG.r))
    # Cations drifting toward the + plate.
    stage, ns = P.column_stage()
    ns.cations.color, ns.anions.color = P.cfg.ANION, P.cfg.CATION    # green dots now on the anions' walk
    caught.append(not column_drift_ok(ns))
    # DC panel that pulls cations to the + plate.
    dc = P.PolarPanel("dc", lambda: 0.0)
    dc.signs = -dc.signs
    caught.append(not polar_ok(dc, P.PolarPanel("ac", lambda: 0.0), 12.0))
    # A linear (not log) ladder.
    lad = P.LogLadder()
    lad.point = lambda kappa: lad.x(kappa / 1e4)
    caught.append(not ladder_ok(lad, cm.LADDER.entries))
    # A window that shows one ion per pair.
    win = P.IonWindow(lambda: 0)
    real_refresh = win.refresh

    def half(dt, win=win):
        real_refresh(dt)
        for i, ion in enumerate(win.ions):
            if i % 2:
                for m in ion.family_members_with_points():
                    m.set_fill(opacity=0.0)

    win.refresh = half
    caught.append(not window_ok(win, 4))
    # A tank that loses ions as it spreads (inside count claims 5 pairs).
    tank = P.DilutionTank(lambda: 0.0)
    caught.append(not tank_ok(tank, cm.PARADOX.drawn_pairs, cm.PARADOX.pairs_after + 2))
    # A grid that shows α of the wrong concentration.
    grid = P.PopulationGrid(lambda: 0)
    grid.split_set = lambda: grid.order[:cm.POP.ionised(0.010)]
    caught.append(not grid_ok(grid, cm.POP.ionised(0.0010)))
    # An HCl line with the wrong slope.
    wrong = P.DilutionPlot()
    wrong.hcl_curve = lambda: P.curve_on(wrong.axes, lambda x: cm.LIMITING["HCl"] - 2 * cm.CURVES.b_hcl * x,
                                         0.012, cm.CURVES.x_max, P.cfg.CYAN, width=6, samples=40)
    caught.append(not plot_ok(wrong))
    # Tiles drawn with equal widths.
    caught.append(not tiles_ok(lambda ion: P.ion_tile("Na"), P.TILE_UNIT))
    ok = all(caught)
    print(f"visual_contract_audit --negative: {sum(caught)}/{len(caught)} broken props caught — {'OK' if ok else 'FAILED'}")
    if not ok:
        print("  missed:", [i for i, c in enumerate(caught) if not c])
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(negative() if "--negative" in sys.argv[1:] else main())
