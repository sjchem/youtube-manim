"""Check that the drawn props obey the chemistry they illustrate (Part 5).

Without rendering, this builds the lesson's props from ``manim_scenes.battery_props``,
steps their live updaters and confirms:

* the lithium-ion hero (scenes 01, 02, 05, 13): at full charge every lithium sits in
  the graphite, at zero charge in the positive host; the ions that have arrived are
  ``SHUTTLE.moved``; every electron is on the outside wire, which runs from the copper
  foil (graphite side) to the aluminium foil (host side); the electrons' phase is the
  model's ``electrons_passed`` (one per ion); they run graphite → host on discharge and
  back on charge;
* the corrosion cross-section (01, 12): electrons travel *inside the metal* from the
  anode toward the cathode; Fe²⁺ and OH⁻ are in the water film; rust flakes = completed
  events; each departed atom leaves its site empty (the pit);
* the water-tower analogy (02): work drawn = drop × drained; the water left is
  volume − drained; a bigger drop lifts the tank by UNIT_H per unit;
* the dry cell (03): zinc is the outer layer of the zinc–carbon cell and the core of the
  alkaline one, with the model's radii; the drawn rings never overlap;
* the lead–acid compartment (04): acid and water tokens shown = ``LEAD.acid/water``;
  the sulfate coat grows on both plate kinds with the events; electrons ride the top
  wire from − to + while ``done`` rises; six 2 V cells make the 12 V box;
* the ageing particle (07): SEI thickness = ``AGEING.sei(N)`` × unit; grey tokens =
  ``AGEING.trapped(N)``, sitting in the shell; live tokens stay inside the particle;
* the load curves (09): the heavy-load curve lies below the light one everywhere and
  reaches the cut-off sooner; its energy out is smaller;
* the PEM cell (10): per pair 2 H₂, 4 H⁺, 4 e⁻, 1 O₂ and 2 H₂O, from ``FUEL``; H⁺ cross
  the membrane; e⁻ never enter it — they go up the anode, round the wire, into the cathode;
* the drop (13): the anode band is the centre, the cathode bands the rim (``DROP``);
  more drawn O₂ per width at the rim; electrons move outward inside the iron, Fe²⁺
  outward and OH⁻ inward through the water; the Evans plate's blue centre, rust ring
  and pink rim have the model's radii;
* the hull (15): the zinc blocks shrink with wear; Zn²⁺ leave into the sea below
  the hull; electrons stay inside the blocks heading for the steel;
* every reaction drawn with ``reaction()`` (03, 04, 05, 10, 12): one term per model
  tuple, each the model's species, coefficient and charge.

    python -m utils.visual_contract_audit            # the contracts
    python -m utils.visual_contract_audit --negative # each deliberately broken prop must be caught
"""

from __future__ import annotations

import math
import sys
from types import SimpleNamespace

import numpy as np


def _helpers():
    failures: list[str] = []
    count = [0]

    def check(ok: bool, message: str) -> None:
        count[0] += 1
        if not ok:
            failures.append(message)

    return failures, count, check


def near(a: float, b: float, tol: float = 1e-6) -> bool:
    return abs(float(a) - float(b)) <= tol * max(1.0, abs(float(b)))


def seg_dist(p: np.ndarray, a: np.ndarray, b: np.ndarray) -> float:
    ab = b - a
    t = 0.0 if not ab.any() else float(np.clip(np.dot(p - a, ab) / np.dot(ab, ab), 0, 1))
    return float(np.linalg.norm(p - (a + t * ab)))


def poly_dist(p: np.ndarray, poly: np.ndarray) -> float:
    return min(seg_dist(p, poly[i], poly[i + 1]) for i in range(len(poly) - 1))


def arc_s(path, p: np.ndarray, samples: int = 2001) -> float:
    """Arc-length fraction of the point of ``path`` nearest to ``p``."""
    s = np.linspace(0, 1, samples)
    q = path.at(s)
    return float(s[np.argmin(np.linalg.norm(q - p, axis=1))])


def wrap(ds: float) -> float:
    return (ds + 0.5) % 1.0 - 0.5


def alpha(mob) -> float:
    vals = [float(np.max(m.fill_rgbas[:, 3])) for m in mob.family_members_with_points() if len(m.fill_rgbas)]
    return max(vals) if vals else 0.0


def shown(group) -> list:
    return [m for m in group if alpha(m) > 0.5]


# --- reusable contract tests (also fed broken props by --negative) ---------------------------------------------------


def liion_ok(ns, set_soc, S, LI) -> bool:
    gx0, gx1 = LI.g_x
    hx0, hx1 = LI.h_x
    set_soc(1.0)
    full = ns.li_points()
    set_soc(0.0)
    empty = ns.li_points()
    ends = (np.all((full[:, 0] >= gx0 - 1e-6) & (full[:, 0] <= gx1 + 1e-6))
            and np.all((empty[:, 0] >= hx0 - 1e-6) & (empty[:, 0] <= hx1 + 1e-6)))
    poly = ns.wire.pts
    foils = poly[0][0] < LI.sep_x < poly[-1][0]
    arrived, on_wire, step = True, True, True
    for soc in (0.9, 0.62, 0.35, 0.1):
        set_soc(soc)
        li = ns.li_points()
        hosts = [p for i, p in enumerate(li) if S.progress(i, soc) >= 1.0]
        arrived &= len(hosts) == S.moved(soc) and all(hx0 - 1e-6 <= p[0] <= hx1 + 1e-6 for p in hosts)
        e = ns.e_points()
        on_wire &= all(poly_dist(p, poly) < 1e-6 for p in e)
        phase = S.electrons_passed(soc) / S.n * 1.5
        step &= near(wrap(arc_s(ns.wire, e[0]) - phase % 1.0), 0.0, 2e-3)
    set_soc(0.60)
    a = arc_s(ns.wire, ns.e_points()[0])
    set_soc(0.58)
    b = arc_s(ns.wire, ns.e_points()[0])
    set_soc(0.60)
    c = arc_s(ns.wire, ns.e_points()[0])
    direction = wrap(b - a) > 0 and wrap(c - b) < 0      # discharge → toward host; charge → back
    return bool(ends and foils and arrived and on_wire and step and direction)


def corrosion_ok(view) -> bool:
    film = view.film
    metal_top = 0.0
    taus = np.linspace(0, view.events * view.spacing + 1.2, 41)
    inside, wet, flakes, pits, toward = True, True, True, True, True
    for tau in taus:
        view.tau.set_value(float(tau))
        view.refresh()
        done = 0
        for k in range(view.events):
            st = view.state(k)
            for p in st["electrons"]:
                inside &= p[1] < metal_top - 1e-6
            for p in st["oh"]:
                wet &= 0 < p[1] < film
            if "fe" in st and st["u"] > 0.25:
                wet &= 0 < st["fe"][1] < film
            done += st["flake"]
            i, row = view.leave[k]
            pits &= (alpha(view.sites[(i, row)]) > 0.5) == st["atom"]
        flakes &= len(shown(view.flakes)) == done
    for k in range(view.events):
        xs = []
        for tau in np.linspace(k * view.spacing, k * view.spacing + 1.0, 60):
            view.tau.set_value(float(tau))
            st = view.state(k)
            if len(st["electrons"]) == 2:
                xs.append(st["electrons"][0][0])
        toward &= len(xs) > 2 and xs[-1] > xs[0] and abs(xs[-1] - view.cathode_x) < abs(xs[0] - view.cathode_x)
    return bool(inside and wet and flakes and pits and toward)


def tank_ok(tank) -> bool:
    tank.drop.set_value(2.0)
    tank.volume.set_value(1.5)
    tank.drained.set_value(0.6)
    tank.refresh(0.0)
    ok = near(tank.work(), 2.0 * 0.6) and near(tank.water_height(), tank.UNIT_V * (1.5 - 0.6))
    lo = tank.tank_bottom()
    tank.drop.set_value(3.0)
    ok &= near(tank.tank_bottom() - lo, tank.UNIT_H)
    tank.drop.set_value(1.0)
    tank.volume.set_value(1.0)
    tank.drained.set_value(0.0)
    return bool(ok)


def radial_ok(cell, zc, al) -> bool:
    z0, m0 = cell.radii("zinc", 0.0), cell.radii("MnO₂", 0.0)
    z1, m1 = cell.radii("zinc", 1.0), cell.radii("MnO₂", 1.0)
    outside = z0[1] == 1.0 and z0[0] >= m0[1] - 1e-9 and zc.zinc_outside()
    core = z1[1] <= m1[0] + 1e-9 and not al.zinc_outside()
    model = (near(z0[0], zc.radius_of("paste")) and near(z1[1], al.radius_of("Zn paste"))
             and near(m0[1], zc.radius_of("MnO₂ mix")) and near(m1[1], al.radius_of("MnO₂ mix")))
    no_overlap = True
    for u in (0.0, 1.0):
        rings = sorted((cell.radii(n, u) for n, *_ in cell.specs if n != "can"), key=lambda r: r[0])
        rings = [r for r in rings if r[1] - r[0] > 1e-6]
        no_overlap &= all(a[1] <= b[0] + 1e-6 for a, b in zip(rings, rings[1:]))
    return bool(outside and core and model and no_overlap)


def lead_ok(cell, L) -> bool:
    ok = True
    poly = np.asarray(cell.wire_pts, dtype=float)
    ok &= near(poly[0][0], cell.neg_x) and near(poly[-1][0], cell.pos_x) and cell.neg_x < cell.pos_x
    ok &= [s for s in cell.signs] == [-1, 1, -1, 1, -1]
    cell.flow_alpha.set_value(1.0)
    prev = None
    for d in np.linspace(0, L.events, 9):
        cell.done.set_value(float(d))
        cell.refresh()
        ok &= len(shown(cell.acid_tokens)) == round(L.acid(d)) and len(shown(cell.water_tokens)) == round(L.water(d))
        ok &= all(near(c.get_fill_opacity(), 0.88 * d / L.events, 1e-3) for c in cell.sulfate)
        o = cell.o()
        e = [m.get_center() - o for m in cell.el]
        ok &= all(poly_dist(p, poly) < 1e-6 for p in e)
        s = arc_s(cell.path, e[0])
        if prev is not None:
            ok &= wrap(s - prev) > 0          # discharge: − terminal → load → + terminal
        prev = s
    cell.done.set_value(0.0)
    cell.flow_alpha.set_value(0.0)
    cell.refresh()
    return bool(ok)


def car_ok(ns, explode, L) -> bool:
    explode[0] = 0.0
    tight = ns.cx(1) - ns.cx(0)
    explode[0] = 1.0
    apart = ns.cx(1) - ns.cx(0)
    explode[0] = 0.0
    return bool(len(ns.cells) == L.cells and near(L.cells * L.cell_volts, L.battery_volts) and apart > tight)


def ageing_ok(part, A) -> bool:
    ok = True
    for n in (0, 50, 300, 1000):
        part.cycles.set_value(float(n))
        part.refresh()
        t = part.thickness()
        ok &= near(t, A.sei(n) * part.unit)
        dead = shown(part.dead)
        ok &= len(dead) == A.trapped(n) and len(shown(part.tokens)) == A.tokens - A.trapped(n)
        o = part.o()
        ok &= all(abs(np.linalg.norm(d.get_center() - o) - (part.R + t * 0.5)) < 1e-6 for d in dead)
        ok &= all(np.linalg.norm(k.get_center() - o) < part.R for k in shown(part.tokens))
    part.cycles.set_value(0.0)
    part.refresh()
    return bool(ok)


def curves_ok(P, f_lo, f_hi, e_lo, e_hi) -> bool:
    xs = np.linspace(0, min(e_lo, e_hi), 50)
    below = all(f_hi(q) < f_lo(q) for q in xs)
    return bool(below and e_hi < e_lo and near(f_hi(e_hi), P.cutoff, 1e-3) and near(f_lo(e_lo), P.cutoff, 1e-3)
                and P.energy_delivered(P.heavy) < P.energy_delivered(P.current))


def fuel_ok(view, FC, FUEL) -> bool:
    want = {"h2": FUEL.anode_l[0][0], "hp": FUEL.anode_r[0][0], "el": FUEL.anode_r[1][0], "o2": FUEL.cathode_l[0][0],
            "water": FUEL.cathode_r[0][0]}
    peak = {k: 0 for k in want}
    xa, xc = -(FC.mem + FC.cat) / 2, (FC.mem + FC.cat) / 2
    ok = True
    crossed = False
    for m in (0, 3):
        for tau in np.linspace(m * view.spacing, m * view.spacing + 1.6 * 1.3, 140):
            view.tau.set_value(float(tau))
            st = view.state(m)
            for k in want:
                peak[k] = max(peak[k], len(st[k]))
            for p in st["hp"]:
                ok &= xa - 1e-6 <= p[0] <= xc + 1e-6
                crossed |= abs(p[0]) < FC.mem
            for p in st["el"]:
                in_membrane = abs(p[0]) < FC.mem and p[1] < FC.top - 1e-6
                ok &= not in_membrane
        path = view.wire_path(view.ys[m % len(view.ys)])
        ok &= path.pts[0][0] < 0 < path.pts[-1][0]
    return bool(ok and crossed and peak == want and FUEL.balanced())


def droplet_ok(view, D) -> bool:
    a, c = D.anode_edge * view.R, D.cathode_edge * view.R
    ok = near(view.anode_band.width, 2 * a) and all(near(b.width, view.R - c) for b in view.cathode_bands)
    ok &= all(abs(b.get_center()[0] - view.o()[0]) > c for b in view.cathode_bands)
    n_a, n_c = view.oxygen_counts()
    ok &= n_c / (2 * (view.R - c)) > n_a / (2 * a)
    view.tau.set_value(0.0)
    e0 = [view.electron_local(j) for j in range(view.n_e)]
    f0 = [view.ion_local(j, "fe") for j in range(view.n_ion)]
    h0 = [view.ion_local(j, "oh") for j in range(view.n_ion)]
    view.tau.set_value(0.05)
    e1 = [view.electron_local(j) for j in range(view.n_e)]
    f1 = [view.ion_local(j, "fe") for j in range(view.n_ion)]
    h1 = [view.ion_local(j, "oh") for j in range(view.n_ion)]
    view.tau.set_value(0.0)
    ok &= all(p[1] < 0 for p in e0 + e1)
    ok &= all(p[1] > 0 for p in f0 + f1 + h0 + h1)
    # outward = |x| grows (skip the one bead that wrapped round this step)
    grow = lambda before, after: sum(abs(q[0]) > abs(p[0]) for p, q in zip(before, after)) >= len(before) - 2
    ok &= grow(e0, e1) and grow(f0, f1) and grow(h1, h0)
    return bool(ok)


def evans_ok(ns, D) -> bool:
    R = ns.radius
    return bool(near(ns.blue.radius, R * D.anode_edge) and near(ns.ring.radius, R * D.cathode_edge)
                and ns.blue.radius < ns.ring.radius < ns.pink.radius <= R)


def hull_ok(hull) -> bool:
    sizes = []
    ok = True
    hull.flow.set_value(1.0)
    for w in (0.0, 0.5, 1.0):
        hull.wear.set_value(w)
        hull.refresh(0.13)
        bw, bh = hull.block_size()
        sizes.append(bw * bh)
        o = hull.anchor.get_center()
        bottom = o[1] - 1.45 - bh
        ok &= all(ion.get_center()[1] < o[1] - 1.45 for ion in hull.zn)          # below the hull, in the sea
        ok &= all(bottom - 1e-6 <= e.get_center()[1] <= o[1] - 1.45 + 1e-6 for e in hull.el)
    hull.flow.set_value(0.0)
    hull.wear.set_value(0.0)
    return bool(ok and sizes[0] > sizes[1] > sizes[2] > 0)


def reaction_ok(tex, left, right, term_tex) -> bool:
    if len(tex.left) != len(left) or len(tex.right) != len(right):
        return False
    return all(m.tex_string == term_tex(t) for m, t in zip(tex.left + tex.right, left + right))


# --- the contracts -------------------------------------------------------------------------------------------------


def _build():
    from manim_scenes import battery_props as P
    from utils import battery_models as bm

    soc = [1.0]
    _, li = P.liion_stage(soc=lambda: soc[0])
    explode = [0.0]
    _, car = P.car_battery(explode=lambda: explode[0])
    return P, bm, soc, li, explode, car


def main() -> int:
    P, bm, soc, li, explode, car = _build()
    failures, count, check = _helpers()
    set_soc = lambda v: soc.__setitem__(0, v)

    check(liion_ok(li, set_soc, bm.SHUTTLE, P.LI),
          "li-ion (01, 05): Li in graphite at 1, in host at 0; e⁻ on the wire, one per ion, direction flips on charge")
    check(corrosion_ok(P.CorrosionView(P.tracker(0.0), width=12.8, events=10, spacing=0.5, film=1.6, r=0.24)),
          "corrosion (12): e⁻ inside the metal toward the cathode; Fe²⁺/OH⁻ in the water; flakes = events; pits")
    check(corrosion_ok(P.CorrosionView(P.tracker(0.0), at=[1.5, -0.8, 0])),
          "corrosion (01): moved view, same contracts")
    check(tank_ok(P.TankAnalogy()), "tank (02): work = drop × drained; water = volume − drained; drop lifts the tank")
    check(radial_ok(P.RadialCell(), bm.ZINC_CARBON, bm.ALKALINE),
          "dry cell (03): zinc outside → zinc core, model radii, no overlapping rings")
    check(lead_ok(P.LeadCell(P.tracker(0.0), at=[-2.5, -0.45, 0], w=6.2, h=3.6), bm.LEAD),
          "lead–acid (04): tokens = model, sulfate ∝ events, e⁻ − → + on the wire")
    check(car_ok(car, explode, bm.LEAD), "car battery (04): six cells, 6 × 2 V = 12 V, explode pulls them apart")
    check(ageing_ok(P.AgeingParticle(P.tracker(0.0)), bm.AGEING),
          "ageing (07): SEI = sei(N) × unit; grey tokens = trapped(N), in the shell")
    ph = bm.PHONE
    f_lo = lambda q: ph.under_load(q / ph.ah, ph.current)
    f_hi = lambda q: ph.under_load(q / ph.ah, ph.heavy)
    check(curves_ok(ph, f_lo, f_hi, ph.delivered(ph.current) * ph.ah, ph.delivered(ph.heavy) * ph.ah),
          "load curves (09): heavy load lower everywhere, cut-off sooner, less energy")
    check(fuel_ok(P.FuelCellView(P.tracker(0.0), pairs=26), P.FC, bm.FUEL),
          "fuel cell (10): 2 H₂ / 4 H⁺ / 4 e⁻ / 1 O₂ / 2 H₂O per pair; H⁺ cross the membrane, e⁻ never")
    check(droplet_ok(P.DropletView(P.tracker(0.0)), bm.DROP),
          "drop (13): anode centre, cathode rim, O₂ denser at the rim; e⁻ out in the iron, Fe²⁺ out, OH⁻ in")
    _, ev = P.evans_plate(show=lambda: 1.0)
    check(evans_ok(ev, bm.DROP), "Evans plate (13): blue centre < rust ring < pink rim, model radii")
    check(hull_ok(P.HullView()), "hull (15): zinc blocks shrink; Zn²⁺ into the sea; e⁻ inside the blocks")

    reactions = {
        "Zn oxidation (03)": bm.ZN_OXIDATION,
        "alkaline − (03)": (bm.ALK.negative_l, bm.ALK.negative_r),
        "alkaline + (03)": (bm.ALK.positive_l, bm.ALK.positive_r),
        "alkaline overall (03)": (bm.ALK.overall_l, bm.ALK.overall_r),
        "lead − (04)": (bm.LEAD.negative_l, bm.LEAD.negative_r),
        "lead + (04)": (bm.LEAD.positive_l, bm.LEAD.positive_r),
        "lead overall (04)": (bm.LEAD.overall_l, bm.LEAD.overall_r),
        "graphite (05)": (bm.GRAPHITE_RXN.left, bm.GRAPHITE_RXN.right),
        "fuel anode (10)": (bm.FUEL.anode_l, bm.FUEL.anode_r),
        "fuel cathode (10)": (bm.FUEL.cathode_l, bm.FUEL.cathode_r),
        "fuel overall (10)": (bm.FUEL.overall_l, bm.FUEL.overall_r),
        "rust anode (12)": (bm.RUST.anode_l, bm.RUST.anode_r),
        "rust cathode (12)": (bm.RUST.cathode_l, bm.RUST.cathode_r),
        "Fe(OH)₂ (12)": (bm.RUST.product_l, bm.RUST.product_r),
    }
    for name, (left, right) in reactions.items():
        check(reaction_ok(P.reaction(left, right), left, right, P.term_tex), f"reaction {name}: terms = model tuples")
    half = P.scaled(bm.FUEL.anode_l, 0.5)
    check(reaction_ok(P.reaction(half, P.scaled(bm.FUEL.anode_r, 0.5)), half, P.scaled(bm.FUEL.anode_r, 0.5),
                      P.term_tex) and half[0][0] == 1, "fuel anode per molecule (10): H₂ → 2H⁺ + 2e⁻")

    for msg in failures:
        print("  FAIL:", msg)
    print(f"visual_contract_audit: {count[0]} contracts — {'all OK' if not failures else f'{len(failures)} FAILED'}")
    return 1 if failures else 0


def negative() -> int:
    """Feed deliberately broken props to the same tests: each must be caught."""
    P, bm, soc, li, explode, car = _build()
    set_soc = lambda v: soc.__setitem__(0, v)
    caught = []

    # Li-ion: electrons lifted off the wire; electrons running backwards; ions starting in the host.
    off = SimpleNamespace(**vars(li))
    off.e_points = lambda: li.e_points() + np.array([0.0, 0.3, 0.0])
    caught.append(not liion_ok(off, set_soc, bm.SHUTTLE, P.LI))
    back = SimpleNamespace(**vars(li))
    back.e_points = lambda: li.wire.at(np.mod(np.arange(8) / 8 - bm.SHUTTLE.electrons_passed(soc[0]) / 12 * 1.5, 1))
    caught.append(not liion_ok(back, set_soc, bm.SHUTTLE, P.LI))
    swapped = SimpleNamespace(**vars(li))
    swapped.li_points = lambda: li.li_points() * np.array([-1.0, 1.0, 1.0])
    caught.append(not liion_ok(swapped, set_soc, bm.SHUTTLE, P.LI))

    # Corrosion: electrons through the water instead of the metal.
    class WetElectrons(P.CorrosionView):
        def electron_path(self, k, j):
            p = self.site_point(k)
            return P.PolyPath([p, [p[0], 0.5, 0], [self.cathode_x, 0.5, 0], [self.cathode_x, 0.1, 0]])

    caught.append(not corrosion_ok(WetElectrons(P.tracker(0.0))))

    # Tank: work drawn as drop + drained.
    tank = P.TankAnalogy()
    tank.work = lambda: tank.drop.get_value() + tank.drained.get_value()
    caught.append(not tank_ok(tank))

    # Dry cell: the alkaline zinc left outside.
    cell = P.RadialCell()
    cell.specs = [(n, c, a, a if n == "zinc" else b) for n, c, a, b in cell.specs]
    caught.append(not radial_ok(cell, bm.ZINC_CARBON, bm.ALKALINE))

    # Lead–acid: one acid token too many left after discharge.
    lead = P.LeadCell(P.tracker(0.0))
    real = lead.refresh

    def refresh_extra():
        real()
        if lead.done.get_value() > 0.5:
            P.set_alpha(lead.acid_tokens[-1], 1.0)

    lead.refresh = refresh_extra
    caught.append(not lead_ok(lead, bm.LEAD))

    # Car battery: five cells.
    five = SimpleNamespace(**vars(car))
    five.cells = car.cells[:5]
    caught.append(not car_ok(five, explode, bm.LEAD))

    # Ageing: a shell twice as thick as the model.
    part = P.AgeingParticle(P.tracker(0.0))
    thick = part.thickness
    part.thickness = lambda: 2 * thick()
    caught.append(not ageing_ok(part, bm.AGEING))

    # Load curves: the heavy curve drawn above the light one.
    ph = bm.PHONE
    f_lo = lambda q: ph.under_load(q / ph.ah, ph.current)
    f_hi = lambda q: ph.under_load(q / ph.ah, ph.heavy) + 0.5
    caught.append(not curves_ok(ph, f_lo, f_hi, ph.delivered(ph.current) * ph.ah, ph.delivered(ph.heavy) * ph.ah))

    # Fuel cell: electrons taking the short cut through the membrane.
    class LeakyMembrane(P.FuelCellView):
        def wire_path(self, y):
            xa, xc = -(P.FC.mem + P.FC.cat) / 2, (P.FC.mem + P.FC.cat) / 2
            return P.PolyPath([[xa, y, 0], [xc, y, 0]])

    caught.append(not fuel_ok(LeakyMembrane(P.tracker(0.0)), P.FC, bm.FUEL))

    # Fuel cell: three protons per pair.
    class ThreeProtons(P.FuelCellView):
        def state(self, m):
            st = super().state(m)
            st["hp"] = st["hp"][:3]
            return st

    caught.append(not fuel_ok(ThreeProtons(P.tracker(0.0)), P.FC, bm.FUEL))

    # Drop: electrons flowing inward (rim → centre).
    class Inward(P.DropletView):
        def electron_local(self, j):
            p = super().electron_local(j)
            return np.array([np.sign(p[0]) * (self.R * 0.9 - abs(p[0])), p[1], 0])

    caught.append(not droplet_ok(Inward(P.tracker(0.0)), bm.DROP))

    # Evans plate: blue and pink swapped.
    _, ev = P.evans_plate(show=lambda: 1.0)
    ev.blue.radius, ev.pink.radius = ev.pink.radius, ev.blue.radius
    caught.append(not evans_ok(ev, bm.DROP))

    # Hull: blocks that never wear.
    hull = P.HullView()
    hull.block_size = lambda: (0.7, 0.3)
    caught.append(not hull_ok(hull))

    # Reaction: the rust cathode drawn with 2 e⁻.
    left, right = bm.RUST.cathode_l, bm.RUST.cathode_r
    wrong = left[:2] + ((2, "e", {}, -1),)
    caught.append(not reaction_ok(P.reaction(wrong, right), left, right, P.term_tex))

    ok = all(caught)
    misses = [i for i, c in enumerate(caught) if not c]
    if misses:
        print("  MISSED broken props:", misses)
    print(f"visual_contract_audit --negative: {sum(caught)}/{len(caught)} broken props caught — {'OK' if ok else 'FAILED'}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(negative() if "--negative" in sys.argv[1:] else main())
