"""Part 5's recurring props, every one driven by ``utils.battery_models`` (``bm``).

3D (projected ``Stage`` bodies, no ThreeDScene):

* ``liion_stage`` — the hero: graphite sheets (−), a separator and a layered
  positive host (+), lithium ions shuttling between them (``bm.SHUTTLE``) while
  electrons run the outside wire in step, one per ion (01, 05, 16);
* ``cell_drums`` — AA and D cells as turning cylinders (03);
* ``car_battery`` — a lead–acid case that explodes into six 2 V cells (04);
* ``fuel_stack`` — a stack of fuel-cell plates with gas manifolds (10);
* ``evans_plate`` — the indicator drop seen from above: blue centre, rust ring,
  pink rim (``bm.DROP``) (13).

2D live instruments (each built around its own invisible ``anchor``; move them,
never ``.scale`` them): ``CorrosionView`` — iron under a water film, the anode
dissolving, electrons through the metal, OH⁻ at the cathode, rust where they
meet (01, 12); ``DropletView`` — the differential-aeration cell (13);
``TankAnalogy`` — drop = voltage, water = capacity (02); ``RadialCell`` — the
zinc–carbon cell turning inside out into the alkaline cell (03); ``LeadCell``
— one lead–acid compartment discharging and charging (04); ``AgeingParticle``
and ``CrackParticle`` (07); ``FuelCellView`` — the PEM cell, pair by pair
2H₂ + O₂ → 2H₂O (10); ``HullView`` — sacrificial zinc on a ship (15).
"""

from __future__ import annotations

import math

from manim_scenes.electro_props import *
from manim_scenes.echem_props import _Digits, _poly
from manim_scenes.stage3d import Body, _value, _vec


def _anchor() -> Dot:
    return Dot(ORIGIN, radius=0.001, fill_opacity=0, stroke_width=0)


def text_readout(label: str, value, unit: str, color: str = cfg.GREEN, size: int = 52) -> VGroup:
    """A big sans readout such as 'charge 64 %': Lato digits, rebuilt only when the
    rounded value changes (DecimalNumber sets in serif TeX and reads ~25 % smaller)."""
    head = txt(label, int(size * 0.72), cfg.MUTED)
    unit_mob = txt(unit, int(size * 0.8), color) if unit else Dot(radius=0.001, fill_opacity=0)
    row = VGroup(head, txt(rd.thousands(value()), size, color), unit_mob)
    row.arrange(RIGHT, buff=0.22, aligned_edge=DOWN)
    state = {"shown": int(round(value()))}

    def follow(m):
        now = int(round(value()))
        if now != state["shown"]:
            state["shown"] = now
            fresh = txt(rd.thousands(now), size, color)
            fresh.next_to(head, RIGHT, buff=0.22).align_to(head, DOWN)
            fresh.set_opacity(m[1].get_fill_opacity())
            m.submobjects[1] = fresh
            unit_mob.next_to(fresh, RIGHT, buff=0.22).align_to(head, DOWN)

    row.add_updater(follow)
    return row


def species_tex(name: str) -> str:
    """'MnO2' → MnO_{2}, 'OH-' → OH^{-}, 'Zn2+' → Zn^{2+}, 'e' → e^{-}, 'H+' → H^{+}."""
    import re

    if name == "e":
        return r"e^{-}"
    m = re.fullmatch(r"(.*?)(\d*[+-])?", name)
    body, charge = m.group(1), m.group(2) or ""
    body = re.sub(r"(?<=[A-Za-z)])(\d+)", r"_{\1}", body)
    return body + (rf"^{{{charge}}}" if charge else "")


def term_tex(term) -> str:
    coef, name = term[0], term[1]
    lead = "" if coef == 1 else (f"{coef:g}" if float(coef).is_integer() else f"{coef}")
    body = species_tex(name)
    charge = term[3] if len(term) > 3 else 0
    if charge and name != "e" and not name.endswith(("+", "-")):
        mag = "" if abs(charge) == 1 else str(abs(charge))
        body += rf"^{{{mag}{'+' if charge > 0 else '-'}}}"
    return rf"\mathrm{{{lead}{body}}}"


def scaled(side, k: float) -> tuple:
    """A model side with every coefficient multiplied by ``k`` (e.g. per molecule)."""
    return tuple((c * k, *rest) for c, *rest in side)


def reaction(left, right, size: int | None = None, color: str = cfg.WHITE, arrow: str = r"\longrightarrow") -> MathTex:
    """A reaction drawn from the model's (coef, species, atoms, charge) tuples, so the
    screen cannot disagree with ``bm``. ``.left[i]`` / ``.right[i]`` index each term."""
    parts, li, ri = [], [], []
    for k, term in enumerate(left):
        if k:
            parts.append("+")
        li.append(len(parts))
        parts.append(term_tex(term))
    parts.append(arrow)
    for k, term in enumerate(right):
        if k:
            parts.append("+")
        ri.append(len(parts))
        parts.append(term_tex(term))
    tex = eq(parts, size or cfg.FONT["body"], color)
    tex.left, tex.right = [tex[i] for i in li], [tex[i] for i in ri]
    return tex


def strike(mob: Mobject, color: str = cfg.GOLD) -> Line:
    return Line(mob.get_corner(DL) + LEFT * 0.04, mob.get_corner(UR) + RIGHT * 0.04, stroke_color=color, stroke_width=6)


def bead_train(path: "PolyPath", phase: ValueTracker, n: int = 6, color: str = cfg.ELECTRON,
               radius: float = 0.09) -> VGroup:
    """``n`` glowing beads spaced along ``path``; they advance with ``phase`` (one
    unit = one lap), so the flow direction is the sign of the phase change."""
    group = VGroup(*[bead(ORIGIN, color, radius, glow=1.0) for _ in range(n)])

    def place(m):
        pts = path.at(np.mod(np.arange(n) / n + phase.get_value(), 1.0))
        for b, p in zip(m, pts):
            b.move_to(p)

    place(group)
    group.add_updater(place)
    return group


def label_tag(stage: Stage, mob: Mobject, point, offset=ORIGIN) -> Tag:
    """A stage label that starts hidden (fade it in with ``stage.fade(tag, 1)``)."""
    tag = Tag(mob, point, offset)
    tag.presence = 0.0
    stage.add_overlay(tag)
    return tag


def chip_of(text: str, color: str, size: int | None = None) -> VGroup:
    return chip(text, color, size or cfg.FONT["small"])


# ============================================================================
# 3D: the lithium-ion shuttle
# ============================================================================

LI = SimpleNamespace(
    sheets=(-1.2, -0.6, 0.0, 0.6, 1.2),       # y of the graphite sheets and of the host slabs
    g_x=(-3.1, -0.85), h_x=(0.85, 3.1),       # x extent of each electrode
    z=(-0.95, 0.95),
    sep_x=0.0, foil=3.42, wire_y=2.55,
    g_slots=(-1.35, -1.95, -2.55), h_slots=(2.55, 1.95, 1.35),
)


def _honeycomb(y: float, x0: float, x1: float, z0: float, z1: float, a: float = 0.27) -> tuple[np.ndarray, list]:
    """Carbon atoms of one graphene sheet (zigzag rows) and its zigzag chains."""
    atoms, chains = [], []
    nz = int((z1 - z0) / (a * 1.5)) + 1
    for j in range(nz):
        z = z0 + j * a * 1.5
        chain = []
        x = x0
        k = 0
        while x <= x1 + 1e-6:
            dz = (a * 0.25 if (k + j) % 2 else -a * 0.25)
            p = [x, y, z + dz]
            atoms.append(p)
            chain.append(p)
            x += a * 0.866
            k += 1
        chains.append(np.array(chain))
    return np.array(atoms), chains


def liion_stage(at=ORIGIN, *, soc: Callable[[], float], zoom: float = 1.0, yaw: float = 0.42, pitch: float = 0.26,
                distance: float = 24.0, load: str = "phone"):
    """The lithium-ion cell in 3D. ``soc()`` is the state of charge (1 = charged,
    every lithium in graphite). Ion i follows ``bm.SHUTTLE.progress(i, soc)``
    along graphite slot → separator → host slot; the electrons' phase is the
    model's ``electrons_passed`` (one electron round the wire per ion), so they
    run graphite → load → host on discharge and back on charge."""
    S = bm.SHUTTLE
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=distance)
    gx0, gx1 = LI.g_x
    hx0, hx1 = LI.h_x
    z0, z1 = LI.z
    sheets, carbons, chains = [], [], []
    for y in LI.sheets:
        sheets.append(Face([[gx0, y, z0], [gx1, y, z0], [gx1, y, z1], [gx0, y, z1]], cfg.GRAPHITE, opacity=0.16,
                           edge_opacity=0.35))
        atoms, rows = _honeycomb(y, gx0 + 0.08, gx1 - 0.08, z0 + 0.1, z1 - 0.1)
        carbons.append(Dots(atoms, "#A9B3C0", radius=0.055, alpha=0.95))
        chains += [Curve(r, cfg.GRAPHITE, width=2.2, glow=False, opacity=0.8) for r in rows]
    slabs, hosts = [], []
    rng = np.random.default_rng(cfg.SEED + 5)
    for y in LI.sheets:
        slabs.append(Face([[hx0, y, z0], [hx1, y, z0], [hx1, y, z1], [hx0, y, z1]], cfg.HOST, opacity=0.24,
                          edge_opacity=0.45))
        xs, zs = np.meshgrid(np.linspace(hx0 + 0.18, hx1 - 0.18, 7), np.linspace(z0 + 0.18, z1 - 0.18, 4))
        pts = np.column_stack([xs.ravel(), np.full(xs.size, y), zs.ravel()])
        hosts.append(Dots(pts + rng.normal(0, 0.01, pts.shape), cfg.HOST, radius=0.085, alpha=0.95))
    sep = Face([[LI.sep_x, -1.55, z0 - 0.1], [LI.sep_x, 1.55, z0 - 0.1], [LI.sep_x, 1.55, z1 + 0.1],
                [LI.sep_x, -1.55, z1 + 0.1]], cfg.SEPARATOR, opacity=0.13, edge_opacity=0.55)
    pores = Dots(np.array([[LI.sep_x, y, z] for y in np.linspace(-1.35, 1.35, 7) for z in np.linspace(-0.8, 0.8, 5)]),
                 "#E9E4D8", radius=0.03, alpha=0.6)
    cu = Block([-LI.foil, 0.0, 0.0], (0.1, 3.3, 2.0), "#B87333", edge="#E0A47A")
    al = Block([LI.foil, 0.0, 0.0], (0.1, 3.3, 2.0), "#C9D1D8", edge="#EEF2F5")

    # Lithium: slot k of gallery g (between sheets g and g + 1); ions leave nearest-the-separator first.
    galleries = [(a + b) / 2 for a, b in zip(LI.sheets, LI.sheets[1:])]
    g_slots = [(x, y, z) for g, y in enumerate(galleries[::-1]) for x, z in zip(LI.g_slots, (0.35, -0.3, 0.3))]
    g_slots.sort(key=lambda p: (-p[0], -p[1]))
    h_slots = [(x, y, z) for g, y in enumerate(galleries[::-1]) for x, z in zip(LI.h_slots, (-0.3, 0.3, -0.3))]
    h_slots.sort(key=lambda p: (-p[0], -p[1]))
    paths = []
    for g, h in zip(g_slots[:S.n], h_slots[:S.n]):
        g, h = np.array(g), np.array(h)
        paths.append(PolyPath([g, [gx1 + 0.05, g[1], g[2]], [LI.sep_x, (g[1] + h[1]) / 2, (g[2] + h[2]) / 2],
                               [hx0 - 0.05, h[1], h[2]], h]))

    def li_points() -> np.ndarray:
        s = float(soc())
        return np.vstack([paths[i].at(S.progress(i, s)) for i in range(S.n)])

    lithium = GlowDots(li_points, cfg.LITHIUM_ION, radius=0.12, glow=2.2)

    # The outside wire: up from the copper foil, across, down to the aluminium foil.
    wire_pts = [[-LI.foil, 1.65, 0], [-LI.foil, LI.wire_y, 0], [LI.foil, LI.wire_y, 0], [LI.foil, 1.65, 0]]
    wire = PolyPath(wire_pts)
    leads = [Segment(a, b, "#9FB3C2", width=5, opacity=0.95) for a, b in zip(wire_pts, wire_pts[1:])]
    n_e = 8

    def e_points() -> np.ndarray:
        phase = S.electrons_passed(float(soc())) / S.n * 1.5
        return wire.at(np.mod(np.arange(n_e) / n_e + phase, 1.0))

    electrons = GlowDots(e_points, cfg.ELECTRON, radius=0.075)
    stage.add_body(cu, al, *sheets, *carbons, *chains, *slabs, *hosts, sep, pores, *leads, lithium, electrons)
    ns = SimpleNamespace(stage=stage, soc=soc, paths=paths, lithium=lithium, electrons=electrons, wire=wire,
                         li_points=li_points, e_points=e_points, sheets=sheets, carbons=carbons, chains=chains,
                         slabs=slabs, hosts=hosts, separator=(sep, pores), foils=(cu, al), leads=leads,
                         label=lambda mob, point, offset=ORIGIN: label_tag(stage, mob, point, offset),
                         graphite_point=np.array([(gx0 + gx1) / 2, -1.55, z1]),
                         host_point=np.array([(hx0 + hx1) / 2, -1.55, z1]),
                         sep_point=np.array([LI.sep_x, 1.6, 0.0]), load_point=np.array([0.0, LI.wire_y, 0.0]))
    return stage, ns


# ============================================================================
# 3D: AA and D cells; the car battery; the fuel-cell stack; the Evans plate
# ============================================================================


def cell_drum(stage: Stage, base, radius: float, length: float, wrap: str, spin=0.0) -> list[Body]:
    """A dry cell standing on ``base`` (bottom centre): body, shoulder, + button."""
    b = np.asarray(base, dtype=float)
    ax = (0, 1, 0)
    parts = [
        Drum(b + [0, 0.465 * length, 0], radius * 0.99, 0.42 * length, wrap, axis=ax, stripe=wrap,
             spin=spin, rim="#4F7373"),
        Drum(b + [0, 0.031 * length, 0], radius, 0.031 * length, "#858F99", axis=ax, stripe="#858F99"),
        Drum(b + [0, 0.905 * length, 0], radius, 0.023 * length, "#A5AFB9", axis=ax, stripe="#A5AFB9"),
        Drum(b + [0, 0.941 * length, 0], radius * 0.85, 0.015 * length, "#292E36", axis=ax, stripe="#292E36"),
        Drum(b + [0, 0.974 * length, 0], radius * 0.35, 0.026 * length, "#C6D2D7", axis=ax, stripe="#C6D2D7"),
    ]
    stage.add_body(*parts)
    return parts


def cell_drums(at=ORIGIN, *, zoom: float = 1.0, yaw: float = 0.3, pitch: float = 0.22, d_cell: bool = True):
    """An AA cell (and optionally a D cell) to scale, AA_SIZE / D_SIZE from Part 2's props."""
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=22)
    aa_w, aa_h = AA_SIZE
    d_w, d_h = D_SIZE
    k = 1.6
    aa = cell_drum(stage, [-1.6 if d_cell else 0.0, -aa_h * k / 2, 0], aa_w * k / 2, aa_h * k, "#2E8B57")
    d = cell_drum(stage, [1.6, -d_h * k / 2, 0], d_w * k / 2, d_h * k, "#2E8B57") if d_cell else []
    ns = SimpleNamespace(stage=stage, aa=aa, d=d, label=lambda mob, p, o=ORIGIN: label_tag(stage, mob, p, o),
                         aa_top=np.array([-1.6 if d_cell else 0.0, aa_h * k / 2, 0]),
                         d_top=np.array([1.6, d_h * k / 2, 0]))
    return stage, ns


def car_battery(at=ORIGIN, *, explode: Callable[[], float], zoom: float = 1.0, yaw: float = 0.5, pitch: float = 0.32):
    """A lead–acid case of six cells in a row; ``explode()`` 0 → 1 pulls them apart."""
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=22)
    n = bm.LEAD.cells
    w = 0.62
    cells, vents = [], []
    case_width = n * (w + 0.06) + 0.08

    def cx(i: int) -> float:
        gap = 0.06 + 0.42 * ease(explode())
        return (i - (n - 1) / 2) * (w + gap)

    def lid_y() -> float:
        return 0.82 + 0.68 * ease(explode())

    for i in range(n):
        cells.append(Block(lambda i=i: [cx(i), 0.0, 0.0], (w, 1.5, 1.68), "#4E6174", edge="#8093A6"))
        vents.append(Drum(lambda i=i: [cx(i), 0.78, -0.15], 0.115, 0.044, "#97A2AE", axis=(0, 1, 0),
                          stripe="#97A2AE"))
    lid = Block(lambda: [0, lid_y(), 0], (case_width + 0.10, 0.16, 1.89), "#435266", edge="#9AAABC")
    shell = Block([0, -0.03, 0.03], (case_width, 1.48, 1.78), "#2A394B", edge="#6B7F92")
    foot = Block([0, -0.75, 0], (case_width + 0.11, 0.14, 1.9), "#3D4D5C", edge="#7D8B9A")
    ribs = [Block([x, -0.07, 0.92], (0.074, 1.20, 0.075), "#475C6C", edge="#586D80")
            for x in np.linspace(-case_width / 2 + 0.24, case_width / 2 - 0.24, 9)]
    posts = []
    for side, collar in ((-1, "#BB4F48"), (1, "#53616F")):
        x = side * (case_width / 2 - 0.3)
        posts.extend([Drum(lambda x=x: [x, lid_y() + 0.10, 0.50], 0.20, 0.039, collar,
                           axis=(0, 1, 0), stripe=collar),
                      Drum(lambda x=x: [x, lid_y() + 0.20, 0.50], 0.113, 0.075, "#C4CED6",
                           axis=(0, 1, 0), stripe="#C4CED6")])
    shell.bias = 2.0
    lid.bias = 2.25
    for rib in ribs:
        rib.bias = 2.0
    for terminal in posts:
        terminal.bias = 4.0

    def uncover(_mob):
        reveal = ease(1.7 * explode())
        for part in (shell, foot, *ribs):
            part.presence = 1 - reveal
        for vent in vents:
            vent.presence = reveal

    uncover(stage)
    stage.add_body(*cells, *vents, shell, foot, *ribs, lid, *posts)
    stage.add_updater(uncover, index=0)
    ns = SimpleNamespace(stage=stage, cells=cells, posts=posts, lid=lid, cx=cx,
                         label=lambda mob, p, o=ORIGIN: label_tag(stage, mob, p, o))
    return stage, ns


def fuel_stack(at=ORIGIN, *, plates: int = 9, zoom: float = 1.0, yaw: float = 0.55, pitch: float = 0.3,
               flow: Callable[[], float] = lambda: 0.0):
    """A stack of PEM cells: alternating bipolar plates and membranes between end plates,
    with hydrogen (white) and air (salmon) streams running along the manifolds."""
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=22)
    bodies = []
    pitch_x = 0.26
    x0 = -(plates - 1) / 2 * pitch_x
    for i in range(plates):
        x = x0 + i * pitch_x
        bodies.append(Block([x, 0, 0], (0.13, 2.2, 2.2), "#5E6E7E", edge="#9FB0BD"))
        if i < plates - 1:
            bodies.append(Block([x + pitch_x / 2, 0, 0], (0.06, 2.0, 2.0), "#3FAE6A", edge="#7FDDA0"))
    min_x, max_x = x0 - 0.29, -x0 + 0.29
    ends = [Block([x, 0, 0], (0.25, 2.56, 2.62), "#7F919F", edge="#BDCCD6") for x in (min_x, max_x)]
    fittings = []
    for y in (-1.12, 1.12):
        for z in (-1.12, 1.12):
            fittings.append(Drum([0, y, z], 0.042, max_x + 0.13, "#9FA9B2", axis=(1, 0, 0), stripe="#9FA9B2"))
            for x in (min_x - 0.14, max_x + 0.14):
                fittings.append(Drum([x, y, z], 0.094, 0.035, "#B1BDC8", axis=(1, 0, 0), stripe="#B1BDC8"))
    for y, color in ((0.85, cfg.HYDROGEN), (-0.85, cfg.OXYGEN)):
        fittings.extend([Block([0, y, 1.16], (2 * max_x + 0.46, 0.22, 0.22), "#345367", edge="#678896"),
                         Drum([min_x - 0.26, y, 1.16], 0.14, 0.13, "#8495A1", axis=(1, 0, 0), stripe="#8495A1"),
                         Drum([min_x - 0.4, y, 1.16], 0.119, 0.018, color, axis=(1, 0, 0), stripe=color)])
    span = 2 * max_x + 0.36

    def stream(y: float, z: float, sign: float, k: int):
        def pts():
            s = np.mod(np.arange(k) / k + 0.35 * flow() * sign, 1.0)
            x = (s - 0.5) * span * sign
            return np.column_stack([x, np.full(k, y), np.full(k, z)])
        return pts

    h2 = GlowDots(stream(0.85, 1.30, 1.0, 10), cfg.HYDROGEN, radius=0.06, glow=2.0)
    air = GlowDots(stream(-0.85, 1.30, -1.0, 10), cfg.OXYGEN, radius=0.06, glow=2.0)
    stage.add_body(*ends, *bodies, *fittings, h2, air)
    ns = SimpleNamespace(stage=stage, plates=bodies, ends=ends, h2=h2, air=air,
                         label=lambda mob, p, o=ORIGIN: label_tag(stage, mob, p, o))
    return stage, ns


def evans_plate(at=ORIGIN, *, show: Callable[[], float], zoom: float = 1.0, yaw: float = 0.35, pitch: float = 0.75):
    """A steel plate with one drop, seen from above at a tilt. ``show()`` 0 → 1 develops
    the indicators: pink rim (OH⁻, cathode), rust ring, blue centre (Fe²⁺, anode)."""
    D = bm.DROP
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=20)
    plate = Block([0, -0.12, 0], (6.4, 0.22, 4.4), cfg.IRON_METAL, edge="#C9D2DA")
    R = 1.6
    water = Disc([0, 0.021, 0], R, cfg.WATER_O, opacity=0.16, stroke="#CDEBFA", bias=0.4)
    # Faint curved reflections mark the water surface above the indicator colours.
    reflection = []
    for inner, high, width, opacity in ((0.87, 0.24, 3.2, 0.73), (0.78, 0.30, 2.0, 0.40)):
        theta = np.linspace(2.78, 4.12, 35)
        arc = np.column_stack([R * inner * np.cos(theta), np.full(len(theta), high), R * inner * np.sin(theta)])
        reflection.append(Curve(arc, "#CEEFFF", width=width, opacity=opacity, glow=False, bias=3.0))
    pink = Disc([0, 0.012, 0], R * 0.98, cfg.INDICATOR_PINK, opacity=0.0, bias=0.1)
    ring = Disc([0, 0.016, 0], R * D.cathode_edge, cfg.RUST, opacity=0.0, bias=0.2)
    blue = Disc([0, 0.02, 0], R * D.anode_edge, cfg.INDICATOR_BLUE, opacity=0.0, bias=0.3)
    stage.add_body(plate, pink, ring, blue, water, *reflection)

    def develop(_m, dt):
        s = float(np.clip(show(), 0, 1))
        pink.opacity = 0.75 * s
        ring.opacity = 0.95 * float(np.clip((s - 0.3) / 0.5, 0, 1))
        blue.opacity = 0.85 * s

    stage.add_updater(develop, index=0)
    ns = SimpleNamespace(stage=stage, plate=plate, water=water, pink=pink, ring=ring, blue=blue, radius=R,
                         label=lambda mob, p, o=ORIGIN: label_tag(stage, mob, p, o))
    return stage, ns


# ============================================================================
# 2D: iron under a water film (scenes 01 and 12)
# ============================================================================


class CorrosionView(VGroup):
    """A cross-section: iron atoms (three rows) under a water film with dissolved O₂.

    ``tau`` (a ValueTracker, in events) drives everything. Event k starts at
    ``k × spacing``: an iron atom at the anode lifts out as Fe²⁺ (amber) and drifts
    toward the meeting point; its two electrons run *through the metal* to the
    cathode; two OH⁻ (purple) form there and drift back; where they meet a rust
    flake (red-brown) settles. The vacated sites stay empty: the pit."""

    def __init__(self, tau: ValueTracker, *, at=ORIGIN, width: float = 10.0, events: int = 8,
                 spacing: float = 0.55, film: float = 1.25, r: float = 0.2) -> None:
        super().__init__()
        self.tau, self.events, self.spacing, self.r = tau, events, spacing, r
        self.anchor = _anchor()
        self.add(self.anchor)
        self.w, self.film = width, film
        gap = 2.05 * r
        self.cols = int(width / gap)
        xs = (np.arange(self.cols) - (self.cols - 1) / 2) * gap
        self.row_y = [-r - 0.02, -r - 0.02 - gap * 0.88, -r - 0.02 - 2 * gap * 0.88]
        metal_back = Rectangle(width=width + 0.3, height=3 * gap * 0.88 + 0.25, stroke_width=0,
                               fill_color=mu.shade(cfg.IRON_METAL, 0.45), fill_opacity=0.9)
        metal_back.move_to([0, (self.row_y[0] + self.row_y[2]) / 2, 0])
        water = Rectangle(width=width + 0.3, height=film, stroke_width=0, fill_color=cfg.ELECTROLYTE,
                          fill_opacity=0.22).move_to([0, film / 2, 0])
        surface = Line([-width / 2 - 0.15, film, 0], [width / 2 + 0.15, film, 0], stroke_color="#CDEBFA",
                       stroke_width=2.5, stroke_opacity=0.8)
        self.metal_back, self.water = metal_back, water
        self.add(metal_back, water, surface)
        self.anode_x, self.cathode_x = -width * 0.28, width * 0.28
        self.meet_x = 0.0
        # anode sites: top-row atoms nearest the anode centre, then the row below
        top = sorted(range(self.cols), key=lambda i: abs(xs[i] - self.anode_x))
        self.leave = [(top[k], 0) for k in range(min(events, 6))] + [(top[k], 1) for k in range(max(0, events - 6))]
        self.atoms = VGroup()
        self.sites = {}
        for row, y in enumerate(self.row_y):
            for i, x in enumerate(xs):
                b = bead([x, y, 0], cfg.IRON_METAL, r)
                self.atoms.add(b)
                self.sites[(i, row)] = b
        self.add(self.atoms)
        rng = np.random.default_rng(cfg.SEED + 12)
        self.o2_homes = np.column_stack([rng.uniform(-width / 2 + 0.4, width / 2 - 0.4, 7),
                                         rng.uniform(0.35, film - 0.25, 7), np.zeros(7)])
        self.o2 = VGroup(*[VGroup(bead(ORIGIN + LEFT * 0.09, cfg.OXYGEN, 0.09), bead(ORIGIN + RIGHT * 0.09,
                                                                                     cfg.OXYGEN, 0.09))
                           for _ in range(7)])
        self.fe = VGroup(*[bead(ORIGIN, cfg.FE_ION, r * 0.85, glow=0.4) for _ in range(events)])
        self.el = VGroup(*[bead(ORIGIN, cfg.ELECTRON, 0.09, glow=0.8) for _ in range(2 * events)])
        self.oh = VGroup(*[bead(ORIGIN, cfg.HYDROXIDE, 0.12) for _ in range(2 * events)])
        flake_rng = np.random.default_rng(cfg.SEED + 13)
        self.flakes = VGroup()
        for k in range(events):
            n = 7
            ang = np.sort(flake_rng.uniform(0, TAU, n))
            rad = flake_rng.uniform(0.12, 0.26, n)
            pts = [[math.cos(a) * q * 1.4, math.sin(a) * q, 0] for a, q in zip(ang, rad)]
            self.flakes.add(Polygon(*pts, stroke_color=mu.shade(cfg.RUST, 0.7), stroke_width=1.5,
                                    fill_color=cfg.RUST, fill_opacity=0.95))
        self.flake_spots = [np.array([self.meet_x + flake_rng.uniform(-1.3, 1.3), 0.14 + 0.1 * (k // 3), 0])
                            for k in range(events)]
        self.add(self.o2, self.flakes, self.oh, self.fe, self.el)
        self.shift(at)
        self.refresh()
        self.add_updater(lambda m: m.refresh())

    def o(self) -> np.ndarray:
        return self.anchor.get_center()

    def local(self, k: int) -> float:
        return (self.tau.get_value() - k * self.spacing)

    def site_point(self, k: int) -> np.ndarray:
        i, row = self.leave[k]
        return self.sites[(i, row)].get_center() - self.o()

    def electron_path(self, k: int, j: int) -> PolyPath:
        p = self.site_point(k)
        y = self.row_y[1] + (0.12 if j else -0.12)
        return PolyPath([p, [p[0], y, 0], [self.cathode_x - 0.3 + 0.25 * j, y, 0],
                         [self.cathode_x - 0.3 + 0.25 * j, self.row_y[0] + 0.05, 0]])

    def state(self, k: int) -> dict:
        """Where event k's pieces are (local coordinates), for the scene and the contract audit."""
        u = self.local(k)
        p = self.site_point(k)
        out = {"u": u, "atom": u <= 0}
        lift = np.array([p[0], max(p[1] + self.r * 2.6, self.r * 1.2), 0.0])   # clear of the surface, even from row 2
        meet = self.flake_spots[k] + UP * 0.35
        if 0 < u < 1.0:
            a = ease(u / 0.25) if u < 0.25 else 1.0
            b = ease((u - 0.25) / 0.75) if u > 0.25 else 0.0
            out["fe"] = p + (lift - p) * a + (meet - lift) * b
        out["electrons"] = []
        for j in range(2):
            s = (u - 0.1 - 0.06 * j) / 0.45
            if 0 < s < 1:
                out["electrons"].append(self.electron_path(k, j).at(s)[0])
        out["oh"] = []
        for j in range(2):
            s = (u - 0.55) / 0.45
            if 0 <= s < 1:
                start = np.array([self.cathode_x + (j - 0.5) * 0.5, 0.3, 0])
                out["oh"].append(start + (meet + RIGHT * (0.18 * (j - 0.5)) - start) * ease(s))
        out["flake"] = u >= 1.0
        return out

    def refresh(self) -> None:
        o = self.o()
        clock = self.tau.get_value()
        for k, (home, mol) in enumerate(zip(self.o2_homes, self.o2)):
            wob = 0.12 * np.array([math.sin(1.3 * clock + k), math.cos(1.1 * clock + 2 * k), 0])
            mol.move_to(o + home + wob)
        for k in range(self.events):
            st = self.state(k)
            i, row = self.leave[k]
            set_alpha(self.sites[(i, row)], 1.0 if st["atom"] else 0.0)
            fe = self.fe[k]
            if "fe" in st:
                fe.move_to(o + st["fe"])
                set_alpha(fe, 1.0)
            else:
                set_alpha(fe, 0.0)
            for j in range(2):
                e = self.el[2 * k + j]
                if j < len(st["electrons"]):
                    e.move_to(o + st["electrons"][j])
                    set_alpha(e, 1.0)
                else:
                    set_alpha(e, 0.0)
                h = self.oh[2 * k + j]
                if j < len(st["oh"]):
                    h.move_to(o + st["oh"][j])
                    set_alpha(h, 1.0)
                else:
                    set_alpha(h, 0.0)
            f = self.flakes[k]
            f.move_to(o + self.flake_spots[k])
            f.set_fill(opacity=0.95 if st["flake"] else 0.0).set_stroke(opacity=1.0 if st["flake"] else 0.0)

    def anode_point(self) -> np.ndarray:
        return self.o() + np.array([self.anode_x, self.row_y[0], 0])

    def cathode_point(self) -> np.ndarray:
        return self.o() + np.array([self.cathode_x, self.row_y[0], 0])


# ============================================================================
# 2D: the drop on iron (scene 13)
# ============================================================================


class DropletView(VGroup):
    """A drop of salt water on iron, in cross-section (radius ``R``, height ``H``).

    Dissolved O₂ is drawn with a density that follows ``bm.DROP.oxygen(r)``
    (more at the thin rim). ``zones`` (0 → 1) lights the anode (centre, coral) and
    the cathode (rim, cyan). ``tau`` runs the cell: electrons move outward through
    the iron, Fe²⁺ outward and OH⁻ inward through the water, and ``ring`` (0 → 1)
    grows the rust ring between the zones and deepens the pit at the centre."""

    def __init__(self, tau: ValueTracker, *, at=ORIGIN, R: float = 4.2, H: float = 1.9, n_o2: int = 34) -> None:
        super().__init__()
        D = bm.DROP
        self.tau, self.R, self.H = tau, R, H
        self.zones, self.ring = tracker(0.0), tracker(0.0)
        self.anchor = _anchor()
        self.add(self.anchor)
        metal = Rectangle(width=2 * R + 2.6, height=1.05, stroke_width=0, fill_color=cfg.IRON_METAL,
                          fill_opacity=0.95).move_to([0, -0.525, 0])
        sheen = Line([-R - 1.3, -0.04, 0], [R + 1.3, -0.04, 0], stroke_color="#D5DDE4", stroke_width=3)
        xs = np.linspace(-R, R, 80)
        dome = [[x, H * math.sqrt(max(0.0, 1 - (x / R) ** 2)) ** 0.9, 0] for x in xs]
        self.drop = Polygon(*dome, stroke_color="#CDEBFA", stroke_width=3, fill_color=cfg.ELECTROLYTE,
                            fill_opacity=0.24)
        self.add(metal, sheen, self.drop)
        self.metal = metal
        # zone glows on the metal surface
        a, c = D.anode_edge * R, D.cathode_edge * R
        self.anode_band = Rectangle(width=2 * a, height=0.14, stroke_width=0, fill_color=cfg.ANODIC,
                                    fill_opacity=0).move_to([0, -0.07, 0])
        self.cathode_bands = VGroup(*[Rectangle(width=R - c, height=0.14, stroke_width=0, fill_color=cfg.CATHODIC,
                                                fill_opacity=0).move_to([s * (c + R) / 2, -0.07, 0])
                                      for s in (-1, 1)])
        self.pit = VMobject(stroke_width=0, fill_color=cfg.BG, fill_opacity=0.0)
        self.add(self.anode_band, self.cathode_bands, self.pit)
        # rust ring deposits (two humps between the zones)
        self.rust = VGroup(*[VMobject(stroke_width=0, fill_color=cfg.RUST, fill_opacity=0.0) for _ in (-1, 1)])
        self.add(self.rust)
        rng = np.random.default_rng(cfg.SEED + 31)
        homes = []
        while len(homes) < n_o2:
            x = rng.uniform(-R * 0.96, R * 0.96)
            top = H * math.sqrt(max(0.0, 1 - (x / R) ** 2)) ** 0.9
            y = rng.uniform(0.12, max(top - 0.12, 0.13))
            if rng.uniform() < D.oxygen(x / R) and y < top - 0.08:
                homes.append([x, y, 0])
        self.o2_homes = np.array(homes)
        self.o2 = VGroup(*[VGroup(bead(LEFT * 0.075, cfg.OXYGEN, 0.075), bead(RIGHT * 0.075, cfg.OXYGEN, 0.075))
                           for _ in homes])
        self.n_e, self.n_ion = 10, 6
        self.el = VGroup(*[bead(ORIGIN, cfg.ELECTRON, 0.085, glow=0.8) for _ in range(self.n_e)])
        self.fe = VGroup(*[bead(ORIGIN, cfg.FE_ION, 0.12) for _ in range(self.n_ion)])
        self.oh = VGroup(*[bead(ORIGIN, cfg.HYDROXIDE, 0.11) for _ in range(self.n_ion)])
        self.add(self.o2, self.fe, self.oh, self.el)
        self.flow = tracker(0.0)
        self.shift(at)
        self.refresh()
        self.add_updater(lambda m: m.refresh())

    def o(self) -> np.ndarray:
        return self.anchor.get_center()

    def electron_local(self, j: int) -> np.ndarray:
        """Electron j: from under the centre out to one rim, inside the iron (y < 0)."""
        side = 1 if j % 2 else -1
        s = np.mod(j // 2 / (self.n_e // 2) + 0.18 * self.tau.get_value(), 1.0)
        x = side * (0.15 + s * (bm.DROP.cathode_edge * self.R + 0.35))
        return np.array([x, -0.42, 0])

    def ion_local(self, j: int, kind: str) -> np.ndarray:
        """Fe²⁺ leave the centre outward; OH⁻ leave the rim inward; both end in the ring."""
        D = bm.DROP
        side = 1 if j % 2 else -1
        s = np.mod(j // 2 / (self.n_ion // 2) + 0.12 * self.tau.get_value(), 1.0)
        mid = (D.anode_edge + D.cathode_edge) / 2 * self.R
        if kind == "fe":
            x = side * (0.2 + s * (mid - 0.2))
        else:
            x = side * (self.R * 0.95 - s * (self.R * 0.95 - mid))
        return np.array([x, 0.28 + 0.12 * math.sin(3 * s + j), 0])

    def refresh(self) -> None:
        o = self.o()
        D = bm.DROP
        clock = self.tau.get_value()
        for k, (home, mol) in enumerate(zip(self.o2_homes, self.o2)):
            mol.move_to(o + home + 0.05 * np.array([math.sin(1.4 * clock + k), math.cos(1.2 * clock + k), 0]))
        z = float(np.clip(self.zones.get_value(), 0, 1))
        self.anode_band.set_fill(opacity=0.85 * z)
        for b in self.cathode_bands:
            b.set_fill(opacity=0.85 * z)
        f = float(np.clip(self.flow.get_value(), 0, 1))
        for j, e in enumerate(self.el):
            e.move_to(o + self.electron_local(j))
            set_alpha(e, f)
        for j, (fe, oh) in enumerate(zip(self.fe, self.oh)):
            fe.move_to(o + self.ion_local(j, "fe"))
            oh.move_to(o + self.ion_local(j, "oh"))
            set_alpha(fe, f)
            set_alpha(oh, f)
        g = float(np.clip(self.ring.get_value(), 0, 1))
        a, c = D.anode_edge * self.R, D.cathode_edge * self.R
        for side, hump in zip((-1, 1), self.rust):
            xs = np.linspace(a, c, 24)
            h = 0.32 * g
            top = [[side * x, h * math.sin(math.pi * (x - a) / (c - a)) ** 0.7 + 0.0, 0] for x in xs]
            pts = [[side * a, 0.0, 0]] + top + [[side * c, 0.0, 0]]
            hump.set_points_as_corners([o + np.array(p) for p in pts] + [o + np.array(pts[0])])
            hump.set_fill(opacity=0.95 * min(1.0, 3 * g))
        depth = 0.32 * g
        xs = np.linspace(-a * 0.9, a * 0.9, 30)
        pit = [[x, -depth * (1 - (x / (a * 0.9)) ** 2), 0] for x in xs]
        self.pit.set_points_as_corners([o + np.array(p) for p in pit] + [o + np.array(pit[0])])
        self.pit.set_fill(color=mu.shade(cfg.IRON_METAL, 0.35), opacity=0.95 if g > 0.01 else 0.0)

    def oxygen_counts(self) -> tuple[int, int]:
        """Drawn O₂ molecules under the anode zone vs over the cathode zones."""
        D = bm.DROP
        r = np.abs(self.o2_homes[:, 0]) / self.R
        return int(np.sum(r < D.anode_edge)), int(np.sum(r > D.cathode_edge))

    def point(self, x: float, y: float = 0.0) -> np.ndarray:
        return self.o() + np.array([x, y, 0])


# ============================================================================
# 2D: the water-tower analogy (scene 02)
# ============================================================================


class TankAnalogy(VGroup):
    """A high tank above a water wheel. ``drop`` (the fall, the analogue of voltage) and
    ``volume`` (the stored water, the analogue of capacity) are ValueTrackers in
    illustrative units; ``drained`` (0 … volume) is how much has run down. The work
    done so far, ``drop × drained``, fills the teal bar; the wheel turns faster for a
    bigger drop. A picture of energy per charge vs amount of charge, not a mechanism."""

    UNIT_H = 1.55      # screen units per unit of drop
    UNIT_V = 0.95      # tank water height per unit of volume
    WORK_UNIT = 0.62   # bar height per unit of work

    def __init__(self, *, at=ORIGIN, floor: float = -2.6) -> None:
        super().__init__()
        self.drop, self.volume, self.drained = tracker(1.0), tracker(1.0), tracker(0.0)
        self.anchor = _anchor()
        self.add(self.anchor)
        self.floor = floor
        self.angle = 0.0
        basin = Rectangle(width=3.0, height=0.55, stroke_color="#CDEBFA", stroke_width=3, fill_color=cfg.ELECTROLYTE,
                          fill_opacity=0.35).move_to([0.9, floor + 0.275, 0])
        ground = Line([-3.6, floor, 0], [3.2, floor, 0], stroke_color=cfg.MUTED, stroke_width=3)
        self.tank = Rectangle(width=2.0, height=2.1, stroke_color=cfg.WHITE, stroke_width=4, fill_opacity=0)
        self.water = Rectangle(width=1.92, height=0.1, stroke_width=0, fill_color=cfg.ELECTROLYTE, fill_opacity=0.85)
        self.legs = VGroup(*[Line(ORIGIN, UP, stroke_color=cfg.MUTED, stroke_width=4) for _ in range(2)])
        self.spout = Line(ORIGIN, RIGHT, stroke_color=cfg.WHITE, stroke_width=6)
        self.stream = VGroup(*[Circle(radius=0.07, stroke_width=0, fill_color=cfg.WATER_O, fill_opacity=0.9)
                               for _ in range(10)])
        self.wheel = VGroup(Circle(radius=0.62, stroke_color=cfg.GOLD, stroke_width=4),
                            *[Line(ORIGIN, RIGHT * 0.62, stroke_color=cfg.GOLD, stroke_width=3) for _ in range(8)])
        self.wheel_c = np.array([0.9, floor + 1.25, 0])
        self.ruler = VGroup(DoubleArrow(ORIGIN, UP, buff=0, stroke_width=5, color=cfg.VOLTAGE, tip_length=0.2))
        self.add(ground, basin, self.legs, self.tank, self.water, self.spout, self.stream, self.wheel, self.ruler)
        self.shift(at)
        self.refresh(0.0)
        self.add_updater(lambda m, dt: m.refresh(dt))

    def o(self) -> np.ndarray:
        return self.anchor.get_center()

    def tank_bottom(self) -> float:
        return self.wheel_c[1] + 0.45 + self.UNIT_H * self.drop.get_value()

    def water_height(self) -> float:
        return self.UNIT_V * max(self.volume.get_value() - self.drained.get_value(), 0.0)

    def work(self) -> float:
        return self.drop.get_value() * self.drained.get_value()

    def refresh(self, dt: float) -> None:
        o = self.o()
        tb = self.tank_bottom()
        tank_h = max(self.UNIT_V * self.volume.get_value() + 0.25, 1.2)
        cx = -2.2
        self.tank.stretch_to_fit_height(tank_h).move_to(o + np.array([cx, tb + tank_h / 2, 0]))
        wh = max(self.water_height(), 0.01)
        self.water.stretch_to_fit_height(wh).move_to(o + np.array([cx, tb + wh / 2 + 0.04, 0]))
        self.water.set_fill(opacity=0.85 if self.water_height() > 0.01 else 0.0)
        for leg, dx in zip(self.legs, (-0.85, 0.85)):
            leg.put_start_and_end_on(o + np.array([cx + dx, self.floor, 0]), o + np.array([cx + dx, tb, 0]))
        spout_end = np.array([0.9, tb + 0.12, 0])
        self.spout.put_start_and_end_on(o + np.array([cx + 1.0, tb + 0.12, 0]), o + spout_end)
        running = self.drained.get_value() < self.volume.get_value() - 1e-3 and self._flowing()
        self.clock = getattr(self, "clock", 0.0) + dt
        for k, d in enumerate(self.stream):
            s = np.mod(k / len(self.stream) + 0.9 * self.clock, 1.0)
            y = spout_end[1] - s * (spout_end[1] - (self.wheel_c[1] + 0.62))
            d.move_to(o + np.array([0.9 + 0.62 * 0.0 + 0.05, y, 0]))
            d.set_fill(opacity=0.9 if running else 0.0)
        speed = 2.2 * self.drop.get_value() if running else 0.0
        self.angle -= speed * dt
        c = o + self.wheel_c
        self.wheel[0].move_to(c)
        for k, spoke in enumerate(self.wheel[1:]):
            a = self.angle + k * TAU / 8
            spoke.put_start_and_end_on(c, c + 0.62 * np.array([math.cos(a), math.sin(a), 0]))
        arrow = self.ruler[0]
        arrow.put_start_and_end_on(o + np.array([2.05, self.wheel_c[1], 0]), o + np.array([2.05, tb, 0]))

    def _flowing(self) -> bool:
        last = getattr(self, "_last_drained", None)
        now = self.drained.get_value()
        self._last_drained = now
        return last is not None and now > last + 1e-6

    def ruler_mid(self) -> np.ndarray:
        return self.o() + np.array([2.05, (self.wheel_c[1] + self.tank_bottom()) / 2, 0])

    def tank_point(self) -> np.ndarray:
        return self.o() + np.array([-2.2, self.tank_bottom(), 0])


# ============================================================================
# 2D: the dry cell turned inside out (scene 03)
# ============================================================================


class RadialCell(VGroup):
    """Radial cross-section of a cylindrical cell, radius ``R`` on screen.

    ``u`` (0 → 1) morphs the zinc–carbon layout (zinc can outside, MnO₂ mix,
    graphite rod) into the alkaline one (steel can, MnO₂ ring, separator, zinc
    core, brass collector): the zinc annulus shrinks to the core while the
    MnO₂ moves out. Radii are the model's (``bm.ZINC_CARBON``, ``bm.ALKALINE``)."""

    def __init__(self, *, at=ORIGIN, R: float = 2.1) -> None:
        super().__init__()
        self.R = R
        self.u = tracker(0.0)
        self.anchor = _anchor()
        self.add(self.anchor)
        zc, al = bm.ZINC_CARBON, bm.ALKALINE
        # (name, colour, (inner, outer) zinc–carbon, (inner, outer) alkaline)
        self.specs = [
            ("can", cfg.STEEL, (1.0, 1.0), (al.radius_of("MnO₂ mix"), 1.0)),
            ("MnO₂", cfg.MNO2, (zc.radius_of("graphite rod"), zc.radius_of("MnO₂ mix")),
             (al.radius_of("separator"), al.radius_of("MnO₂ mix"))),
            ("separator", cfg.PASTE, (zc.radius_of("MnO₂ mix"), zc.radius_of("paste")),
             (al.radius_of("Zn paste"), al.radius_of("separator"))),
            ("zinc", cfg.ZINC, (zc.radius_of("paste"), zc.radius_of("Zn can")),
             (al.radius_of("collector"), al.radius_of("Zn paste"))),
            ("rod", "#2B2F36", (0.0, zc.radius_of("graphite rod")), (0.0, 0.0)),
            ("pin", cfg.BRASS, (0.0, 0.0), (0.0, al.radius_of("collector"))),
        ]
        self.rings = VGroup(*[VMobject(stroke_color=mu.mix(c, cfg.WHITE, 0.25), stroke_width=1.5, fill_color=c,
                                       fill_opacity=1.0) for _, c, _, _ in self.specs])
        self.add(self.rings)
        self.shift(at)
        self.refresh()
        self.add_updater(lambda m: m.refresh())

    def radii(self, name: str, u: float | None = None) -> tuple[float, float]:
        u = self.u.get_value() if u is None else u
        e = ease(u)
        for n, _, a, b in self.specs:
            if n == name:
                return (a[0] + (b[0] - a[0]) * e, a[1] + (b[1] - a[1]) * e)
        raise KeyError(name)

    def refresh(self) -> None:
        c = self.anchor.get_center()
        th = np.linspace(0, TAU, 72)
        ring = np.column_stack([np.cos(th), np.sin(th), np.zeros_like(th)])
        for (name, _, _, _), mob in zip(self.specs, self.rings):
            r0, r1 = self.radii(name)
            if r1 - r0 < 1e-3:
                mob.set_points_as_corners([c, c, c])
                mob.set_fill(opacity=0).set_stroke(opacity=0)
                continue
            outer = c + ring * r1 * self.R
            mob.clear_points()
            mob.start_new_path(outer[0])
            mob.add_points_as_corners(outer[1:])
            if r0 > 1e-3:
                inner = c + ring[::-1] * r0 * self.R
                mob.start_new_path(inner[0])
                mob.add_points_as_corners(inner[1:])
            mob.set_fill(opacity=1.0).set_stroke(opacity=1.0)

    def at_radius(self, name: str, angle: float = 0.0) -> np.ndarray:
        r0, r1 = self.radii(name)
        r = (r0 + r1) / 2 * self.R
        return self.anchor.get_center() + r * np.array([math.cos(angle), math.sin(angle), 0])


# ============================================================================
# 2D: one lead–acid compartment (scene 04)
# ============================================================================


class LeadCell(VGroup):
    """A cutaway compartment: negative (lead, grey) and positive (lead dioxide, brown)
    plates alternate in sulfuric acid. ``done`` (0 … events) counts discharge events:
    each turns a slice of *both* plates to lead sulfate (off-white), removes two acid
    tokens (purple) and adds two water tokens (sky) — ``bm.LEAD.acid / water``. The
    hydrometer bar shows the acid left. Electrons in the top wire run from the
    negative terminal to the positive one while ``done`` rises (discharge, through the
    load) and back while it falls (charging)."""

    def __init__(self, done: ValueTracker, *, at=ORIGIN, w: float = 5.6, h: float = 3.2) -> None:
        super().__init__()
        L = bm.LEAD
        self.done, self.w, self.h = done, w, h
        self.anchor = _anchor()
        self.add(self.anchor)
        box = Rectangle(width=w, height=h, stroke_color="#8696A3", stroke_width=4, fill_color="#1A2430",
                        fill_opacity=0.9)
        acid = Rectangle(width=w - 0.2, height=h - 0.5, stroke_width=0, fill_color=cfg.ACID,
                         fill_opacity=0.12).move_to([0, -0.2, 0])
        self.add(box, acid)
        xs = np.linspace(-w / 2 + 0.75, w / 2 - 0.75, 5)
        self.plates, self.sulfate = VGroup(), VGroup()
        self.signs = []
        for k, x in enumerate(xs):
            neg = k % 2 == 0
            plate = Rectangle(width=0.34, height=h - 0.8, stroke_width=1.5, stroke_color=mu.mix(
                cfg.LEAD_METAL if neg else cfg.LEAD_DIOXIDE, cfg.WHITE, 0.3),
                fill_color=cfg.LEAD_METAL if neg else cfg.LEAD_DIOXIDE, fill_opacity=1).move_to([x, -0.25, 0])
            coat = Rectangle(width=0.36, height=h - 0.8, stroke_width=0, fill_color=cfg.LEAD_SULFATE,
                             fill_opacity=0).move_to(plate)
            self.plates.add(plate)
            self.sulfate.add(coat)
            self.signs.append(-1 if neg else 1)
        self.add(self.plates, self.sulfate)
        rng = np.random.default_rng(cfg.SEED + 41)
        gaps = [(a + b) / 2 for a, b in zip(xs, xs[1:])]
        spots = []
        for g in gaps:
            for y in np.linspace(-h / 2 + 0.55, h / 2 - 0.95, 6):
                spots.append([g + rng.uniform(-0.12, 0.12), y + rng.uniform(-0.06, 0.06), 0])
        rng.shuffle(spots)
        self.acid_tokens = VGroup(*[bead(p, cfg.ANION, 0.1) for p in spots[:L.acid_start]])
        self.water_tokens = VGroup(*[bead(p, cfg.WATER_O, 0.1) for p in spots[L.acid_start:L.acid_start + 2 * L.events]])
        self.add(self.acid_tokens, self.water_tokens)
        # terminals and top wire
        self.neg_x, self.pos_x = xs[0], xs[-1]
        top = h / 2
        self.wire_pts = [[self.neg_x, top, 0], [self.neg_x, top + 0.9, 0], [self.pos_x, top + 0.9, 0],
                         [self.pos_x, top, 0]]
        self.wire = polyline(self.wire_pts, "#9FB3C2", 5)
        self.path = PolyPath(self.wire_pts)
        self.add(self.wire)
        self.n_e = 7
        self.el = VGroup(*[bead(ORIGIN, cfg.ELECTRON, 0.09, glow=0.8) for _ in range(self.n_e)])
        self.add(self.el)
        self.meter = bar_meter(lambda: L.acid(self.done.get_value()), L.acid_start, at=[w / 2 + 0.85, -0.2, 0],
                               height=h - 0.6, width=0.4, color=cfg.ANION)
        self.add(self.meter)
        self.flow_alpha = tracker(0.0)
        self.shift(at)
        self.refresh()
        self.add_updater(lambda m: m.refresh())

    def o(self) -> np.ndarray:
        return self.anchor.get_center()

    def electron_s(self) -> np.ndarray:
        """Arc-length parameters along negative → positive; the phase is tied to ``done``."""
        return np.mod(np.arange(self.n_e) / self.n_e + 0.55 * self.done.get_value(), 1.0)

    def refresh(self) -> None:
        L = bm.LEAD
        o = self.o()
        d = float(np.clip(self.done.get_value(), 0, L.events))
        frac = d / L.events
        for coat in self.sulfate:
            coat.set_fill(opacity=0.88 * frac)
        n_acid = int(round(L.acid(d)))
        n_water = int(round(L.water(d)))
        for k, tok in enumerate(self.acid_tokens):
            set_alpha(tok, 1.0 if k < n_acid else 0.0)
        for k, tok in enumerate(self.water_tokens):
            set_alpha(tok, 1.0 if k < n_water else 0.0)
        a = float(np.clip(self.flow_alpha.get_value(), 0, 1))
        for e, q in zip(self.el, self.path.at(self.electron_s())):
            e.move_to(o + q)
            set_alpha(e, a)

    def counts(self) -> tuple[int, int]:
        d = float(np.clip(self.done.get_value(), 0, bm.LEAD.events))
        return int(round(bm.LEAD.acid(d))), int(round(bm.LEAD.water(d)))

    def load_point(self) -> np.ndarray:
        return self.o() + np.array([0.0, self.h / 2 + 0.9, 0])

    def plate_point(self, k: int) -> np.ndarray:
        return self.plates[k].get_center()


# ============================================================================
# 2D: ageing (scene 07)
# ============================================================================


class AgeingParticle(VGroup):
    """A graphite particle in electrolyte: layered body, an SEI shell whose thickness is
    ``bm.AGEING.sei(N)`` × ``unit``, and ``bm.AGEING.tokens`` lithium tokens — of which
    ``bm.AGEING.trapped(N)`` have moved into the shell and greyed. ``cycles`` is a
    ValueTracker."""

    def __init__(self, cycles: ValueTracker, *, at=ORIGIN, R: float = 1.7, unit: float = 0.07) -> None:
        super().__init__()
        A = bm.AGEING
        self.cycles, self.R, self.unit = cycles, R, unit
        self.form = tracker(1.0)       # 0 → 1: the first charge laying down the film
        self.anchor = _anchor()
        self.add(self.anchor)
        self.shell = VMobject(stroke_width=0, fill_color=cfg.SEI, fill_opacity=0.9)
        body = Circle(radius=R, stroke_color="#A9B3C0", stroke_width=3, fill_color=mu.shade(cfg.GRAPHITE, 0.7),
                      fill_opacity=1)
        layers = VGroup()
        for y in np.linspace(-R * 0.85, R * 0.85, 9):
            half = math.sqrt(max(R * R - y * y, 0)) * 0.94
            layers.add(Line([-half, y, 0], [half, y, 0], stroke_color="#A9B3C0", stroke_width=2, stroke_opacity=0.55))
        self.add(self.shell, body, layers)
        rng = np.random.default_rng(cfg.SEED + 71)
        homes, angles = [], []
        while len(homes) < A.tokens:
            p = rng.uniform(-R * 0.8, R * 0.8, 2)
            if np.hypot(*p) < R * 0.8 and all(np.hypot(*(p - q[:2])) > 0.36 for q in homes):
                homes.append(np.array([p[0], p[1], 0.0]))
        self.homes = homes
        # trapped tokens go to the shell nearest them, in order of distance from the surface
        self.order = sorted(range(A.tokens), key=lambda i: -np.hypot(*homes[i][:2]))
        self.tokens = VGroup(*[bead(ORIGIN, cfg.LITHIUM_ION, 0.13) for _ in homes])
        self.dead = VGroup(*[bead(ORIGIN, "#8E8A78", 0.12) for _ in homes])
        self.add(self.tokens, self.dead)
        self.shift(at)
        self.refresh()
        self.add_updater(lambda m: m.refresh())

    def o(self) -> np.ndarray:
        return self.anchor.get_center()

    def thickness(self) -> float:
        return bm.AGEING.sei(self.cycles.get_value()) * self.unit * float(np.clip(self.form.get_value(), 0, 1))

    def refresh(self) -> None:
        A = bm.AGEING
        o = self.o()
        t = self.thickness()
        th = np.linspace(0, TAU, 80)
        outer = np.column_stack([np.cos(th), np.sin(th), 0 * th]) * (self.R + t)
        self.shell.set_points_as_corners([o + p for p in outer])
        n_dead = A.trapped(self.cycles.get_value())
        trapped = set(self.order[:n_dead])
        for i, (tok, dead, home) in enumerate(zip(self.tokens, self.dead, self.homes)):
            if i in trapped:
                d = home / max(np.linalg.norm(home), 1e-6)
                dead.move_to(o + d * (self.R + t * 0.5))
                set_alpha(dead, 1.0)
                set_alpha(tok, 0.0)
            else:
                tok.move_to(o + home)
                set_alpha(tok, 1.0)
                set_alpha(dead, 0.0)

    def surface_point(self, angle: float) -> np.ndarray:
        return self.o() + (self.R + self.thickness()) * np.array([math.cos(angle), math.sin(angle), 0])


class CrackParticle(VGroup):
    """A secondary particle of many grains that swells and shrinks each cycle (``phase``);
    ``crack`` (0 → 1) draws three cracks from the surface inward, each lined with a
    fresh tan SEI edge (the new surface)."""

    def __init__(self, *, at=ORIGIN, R: float = 1.6) -> None:
        super().__init__()
        self.R = R
        self.phase, self.crack = tracker(0.0), tracker(0.0)
        self.anchor = _anchor()
        self.add(self.anchor)
        self.body = Circle(radius=R, stroke_color="#E0A47A", stroke_width=3, fill_color=cfg.HOST, fill_opacity=0.9)
        rng = np.random.default_rng(cfg.SEED + 72)
        self.grains = VGroup()
        for _ in range(16):
            p = rng.uniform(-R * 0.7, R * 0.7, 2)
            if np.hypot(*p) < R * 0.75:
                self.grains.add(Circle(radius=rng.uniform(0.22, 0.38), stroke_color=mu.shade(cfg.HOST, 0.6),
                                       stroke_width=2, fill_opacity=0).move_to([p[0], p[1], 0]))
        self.paths = []
        for ang in (0.6, 2.5, 4.3):
            pts = [np.array([math.cos(ang), math.sin(ang), 0]) * R]
            for k in range(1, 5):
                a = ang + rng.uniform(-0.35, 0.35)
                pts.append(np.array([math.cos(a), math.sin(a), 0]) * R * (1 - 0.18 * k))
            self.paths.append(np.array(pts))
        self.cracks = VGroup(*[VMobject(stroke_color=cfg.BG, stroke_width=7) for _ in self.paths])
        self.edges = VGroup(*[VMobject(stroke_color=cfg.SEI, stroke_width=2.5) for _ in self.paths])
        self.add(self.body, self.grains, self.edges, self.cracks)
        self.shift(at)
        self.refresh()
        self.add_updater(lambda m: m.refresh())

    def swell(self) -> float:
        return 1.0 + 0.06 * math.sin(TAU * self.phase.get_value())

    def refresh(self) -> None:
        o = self.anchor.get_center()
        s = self.swell()
        self.body.set_width(2 * self.R * s).move_to(o)
        f = float(np.clip(self.crack.get_value(), 0, 1))
        for path, crack, edge in zip(self.paths, self.cracks, self.edges):
            n = max(2, int(round(1 + f * (len(path) - 1))))
            pts = [o + p * s for p in path[:n]]
            if f <= 0.01:
                pts = [pts[0], pts[0] + 1e-3 * RIGHT]
            crack.set_points_as_corners(pts)
            edge.set_points_as_corners([p + 0.06 * UR for p in pts])
            crack.set_stroke(opacity=1.0 if f > 0.01 else 0.0)
            edge.set_stroke(opacity=0.95 if f > 0.01 else 0.0)


# ============================================================================
# 2D: the PEM fuel cell (scene 10)
# ============================================================================

FC = SimpleNamespace(mem=0.45, cat=0.95, chan=3.0, plate=3.3, top=1.75, wire_y=2.7, wire_x=2.35)


class FuelCellView(VGroup):
    """A PEM cell cutaway: hydrogen channel (left), anode catalyst, the proton
    membrane (green), cathode catalyst, air channel (right).

    ``tau`` runs pairs of events. Pair m (starting at ``m × spacing``) is the whole
    overall reaction: two H₂ arrive at the anode and split; four H⁺ cross the
    membrane; four e⁻ go up the anode, round the wire through the load and down
    into the cathode (never through the membrane); one O₂ arrives from the air
    side; two H₂O form at the cathode and leave."""

    def __init__(self, tau: ValueTracker, *, at=ORIGIN, pairs: int = 10, spacing: float = 0.5) -> None:
        super().__init__()
        self.tau, self.pairs, self.spacing = tau, pairs, spacing
        self.anchor = _anchor()
        self.add(self.anchor)
        h = 2 * FC.top
        chan_l = Rectangle(width=FC.chan - FC.cat, height=h, stroke_width=0, fill_color=cfg.HYDROGEN,
                           fill_opacity=0.05).move_to([-(FC.chan + FC.cat) / 2, 0, 0])
        chan_r = Rectangle(width=FC.chan - FC.cat, height=h, stroke_width=0, fill_color=cfg.OXYGEN,
                           fill_opacity=0.06).move_to([(FC.chan + FC.cat) / 2, 0, 0])
        cat_l = Rectangle(width=FC.cat - FC.mem, height=h, stroke_width=0, fill_color="#3A4048",
                          fill_opacity=1).move_to([-(FC.cat + FC.mem) / 2, 0, 0])
        cat_r = cat_l.copy().move_to([(FC.cat + FC.mem) / 2, 0, 0])
        rng = np.random.default_rng(cfg.SEED + 91)
        specks = VGroup(*[Dot([s * rng.uniform(FC.mem + 0.06, FC.cat - 0.06), rng.uniform(-FC.top + 0.1, FC.top - 0.1),
                               0], radius=0.03, color="#C9D3DC") for s in (-1, 1) for _ in range(40)])
        mem = Rectangle(width=2 * FC.mem, height=h, stroke_width=0, fill_color=cfg.CATION,
                        fill_opacity=0.22).move_to(ORIGIN)
        plates = VGroup(*[Rectangle(width=0.3, height=h + 0.3, stroke_color="#9FB0BD", stroke_width=2,
                                    fill_color="#5E6E7E", fill_opacity=1).move_to([s * (FC.plate + 0.15), 0, 0])
                          for s in (-1, 1)])
        self.wire_pts = [[-(FC.mem + FC.cat) / 2, FC.top, 0], [-(FC.mem + FC.cat) / 2, FC.wire_y, 0],
                         [(FC.mem + FC.cat) / 2, FC.wire_y, 0], [(FC.mem + FC.cat) / 2, FC.top, 0]]
        self.wire = polyline(self.wire_pts, "#9FB3C2", 5)
        self.add(chan_l, chan_r, cat_l, cat_r, specks, mem, plates, self.wire)
        self.parts = SimpleNamespace(membrane=mem, anode=cat_l, cathode=cat_r, plates=plates)
        self.ys = [1.0, -0.6, 0.35, -1.25, 1.35, -0.1, 0.75, -0.95, 0.05, 1.15, -1.4, 0.55]
        P = self.pairs
        self.h2 = VGroup(*[VGroup(bead(LEFT * 0.07, cfg.HYDROGEN, 0.08), bead(RIGHT * 0.07, cfg.HYDROGEN, 0.08))
                           for _ in range(2 * P)])
        self.hp = VGroup(*[bead(ORIGIN, cfg.PROTON_ION, 0.1) for _ in range(4 * P)])
        self.el = VGroup(*[bead(ORIGIN, cfg.ELECTRON, 0.09, glow=0.8) for _ in range(4 * P)])
        self.o2 = VGroup(*[VGroup(bead(LEFT * 0.09, cfg.OXYGEN, 0.11), bead(RIGHT * 0.09, cfg.OXYGEN, 0.11))
                           for _ in range(P)])
        self.water = VGroup(*[VGroup(bead(ORIGIN, cfg.OXYGEN, 0.11), bead(LEFT * 0.12 + UP * 0.08, cfg.HYDROGEN, 0.07),
                                     bead(RIGHT * 0.12 + UP * 0.08, cfg.HYDROGEN, 0.07)) for _ in range(2 * P)])
        self.add(self.h2, self.o2, self.water, self.hp, self.el)
        self.shift(at)
        self.refresh()
        self.add_updater(lambda m: m.refresh())

    def o(self) -> np.ndarray:
        return self.anchor.get_center()

    def pair_u(self, m: int) -> float:
        return self.tau.get_value() - m * self.spacing

    def wire_path(self, y: float) -> PolyPath:
        xa, xc = -(FC.mem + FC.cat) / 2, (FC.mem + FC.cat) / 2
        return PolyPath([[xa, y, 0], *self.wire_pts, [xc, y, 0]])

    def state(self, m: int) -> dict:
        """Local positions of pair m's pieces at the current time."""
        u = self.pair_u(m) / 1.6          # one pair takes 1.6 time units
        y = self.ys[m % len(self.ys)]
        out = {"h2": [], "hp": [], "el": [], "o2": [], "water": [], "u": u}
        xa = -(FC.mem + FC.cat) / 2
        xc = (FC.mem + FC.cat) / 2
        for j, dy in enumerate((0.18, -0.18)):
            s = u / 0.3
            if 0 <= s < 1:
                out["h2"].append(np.array([-FC.chan + 0.2 + (xa - (-FC.chan + 0.2)) * ease(s), y + dy, 0]))
        for j in range(4):
            dy = (j - 1.5) * 0.15
            s = (u - 0.3 - 0.03 * j) / 0.35
            if 0 <= s < 1:
                out["hp"].append(np.array([xa + (xc - xa) * ease(s), y + dy, 0]))
        path = self.wire_path(y)
        for j in range(4):
            s = (u - 0.3 - 0.05 * j) / 0.45
            if 0 <= s < 1:
                out["el"].append(path.at(s)[0])
        s = (u - 0.2) / 0.5
        if 0 <= s < 1:
            out["o2"].append(np.array([FC.chan - 0.2 + (xc + 0.25 - (FC.chan - 0.2)) * ease(s), y, 0]))
        for j, dy in enumerate((0.22, -0.22)):
            s = (u - 0.78) / 0.4
            if 0 <= s < 1:
                out["water"].append(np.array([xc + 0.3 + s * (FC.chan - 0.6 - xc), y + dy - 0.5 * s, 0]))
        return out

    def refresh(self) -> None:
        o = self.o()
        for m in range(self.pairs):
            st = self.state(m)
            for kind, mobs, n in (("h2", self.h2, 2), ("hp", self.hp, 4), ("el", self.el, 4), ("o2", self.o2, 1),
                                  ("water", self.water, 2)):
                for j in range(n):
                    mob = mobs[m * n + j]
                    if j < len(st[kind]):
                        mob.move_to(o + st[kind][j])
                        set_alpha(mob, 1.0)
                    else:
                        set_alpha(mob, 0.0)

    def load_point(self) -> np.ndarray:
        return self.o() + np.array([0.0, FC.wire_y, 0])

    def point(self, x: float, y: float) -> np.ndarray:
        return self.o() + np.array([x, y, 0])


# ============================================================================
# 2D: sacrificial anodes on a hull (scene 15)
# ============================================================================


class HullView(VGroup):
    """A ship hull in sea water with three zinc blocks wired to it. ``wear`` (0 → 1)
    shrinks the blocks; Zn²⁺ ions drift away from them; electrons flow from each
    block into the steel while ``flow`` is on."""

    def __init__(self, *, at=ORIGIN, w: float = 7.0) -> None:
        super().__init__()
        self.wear, self.flow, self.clock = tracker(0.0), tracker(0.0), tracker(0.0)
        self.anchor = _anchor()
        self.add(self.anchor)
        sea_left, sea_right = -w / 2 - 1.0, w / 2 + 2.6
        sea = Rectangle(width=sea_right - sea_left, height=2.65, stroke_width=0, fill_color="#1C5176",
                        fill_opacity=0.36).move_to([(sea_left + sea_right) / 2, -1.225, 0])
        profile = np.array([[-w / 2, 1.0, 0], [w / 2, 1.0, 0], [w / 2 - 0.4, -0.8, 0],
                            [w / 2 - 1.2, -1.45, 0], [-w / 2 + 1.0, -1.45, 0], [-w / 2 + 0.2, -0.6, 0]])
        depth = np.array([-0.53, 0.36, 0])
        deck = Polygon(profile[0], profile[1], profile[1] + depth, profile[0] + depth,
                       fill_color="#718294", fill_opacity=1, stroke_color="#A0B2C0", stroke_width=2)
        stern = Polygon(profile[0], profile[-1], profile[-2], profile[-2] + depth, profile[-1] + depth,
                        profile[0] + depth, fill_color="#34485B", fill_opacity=1, stroke_color="#7B91A1", stroke_width=2)
        hull = Polygon(*profile, fill_color="#536779", fill_opacity=1, stroke_color="#A6B7C4", stroke_width=2)
        wet_hull = Polygon([-w / 2 + 0.13, 0, 0], [w / 2 - 0.22, 0, 0], *profile[2:],
                           fill_color="#28516D", fill_opacity=0.85, stroke_color="#527A91", stroke_width=1)
        bridge = Polygon([-1.60, 1.17, 0], [1.0, 1.17, 0], [0.71, 1.75, 0], [-1.34, 1.75, 0],
                         fill_color="#B1BBC6", fill_opacity=1, stroke_color="#CBD7E0", stroke_width=2)
        roof = Polygon([-1.34, 1.75, 0], [0.71, 1.75, 0], np.array([0.71, 1.75, 0]) + depth * 0.50,
                       np.array([-1.34, 1.75, 0]) + depth * 0.50,
                       fill_color="#CDDBE6", fill_opacity=1, stroke_color="#DCE7EE", stroke_width=2)
        windows = VGroup(*[Rectangle(width=0.32, height=0.22, stroke_width=0, fill_color="#28485C", fill_opacity=1)
                            .move_to([x, 1.51, 0]) for x in np.linspace(-1.06, 0.50, 5)])
        line = Line([sea_left, 0, 0], [sea_right, 0, 0], stroke_color="#93CEE9", stroke_width=2.6)
        self.add(sea, stern, deck, hull, wet_hull, bridge, roof, windows, line)
        self.block_x = [-w / 2 + 1.7, -0.2, w / 2 - 2.0]
        self.blocks = VGroup(*[Rectangle(width=0.7, height=0.3, stroke_color="#D9E0E6", stroke_width=2,
                                         fill_color=cfg.ZINC, fill_opacity=1) for _ in self.block_x])
        self.add(self.blocks)
        self.zn = VGroup(*[bead(ORIGIN, cfg.ZINC_ION, 0.09) for _ in range(12)])
        self.el = VGroup(*[bead(ORIGIN, cfg.ELECTRON, 0.07, glow=0.8) for _ in range(6)])
        self.add(self.zn, self.el)
        self.shift(at)
        self.refresh(0.0)
        self.add_updater(lambda m, dt: m.refresh(dt))

    def block_size(self) -> tuple[float, float]:
        s = 1.0 - 0.75 * float(np.clip(self.wear.get_value(), 0, 1))
        return 0.7 * s, 0.3 * s

    def refresh(self, dt: float) -> None:
        o = self.anchor.get_center()
        self.clock.increment_value(dt)
        c = self.clock.get_value()
        bw, bh = self.block_size()
        for x, b in zip(self.block_x, self.blocks):
            b.stretch_to_fit_width(max(bw, 0.02)).stretch_to_fit_height(max(bh, 0.02))
            b.move_to(o + np.array([x, -1.45 - bh / 2, 0]))
        f = float(np.clip(self.flow.get_value(), 0, 1))
        for k, ion in enumerate(self.zn):
            x = self.block_x[k % 3]
            s = np.mod(k / 4 * 0.25 + 0.25 * c + 0.13 * k, 1.0)
            ion.move_to(o + np.array([x + 0.5 * math.sin(3 * s + k), -1.6 - 0.9 * s, 0]))
            set_alpha(ion, f * (1 - s))
        for k, e in enumerate(self.el):
            x = self.block_x[k % 3]
            s = np.mod(k // 3 * 0.5 + 0.6 * c, 1.0)
            e.move_to(o + np.array([x + 0.12 * (k // 3 - 0.5), -1.45 - bh * (1 - s), 0]))
            set_alpha(e, f)


# ============================================================================
# Plots: charge × voltage = energy
# ============================================================================


def energy_rect(axes: Axes, q: float, v: float, color: str = cfg.ENERGY_WH, opacity: float = 0.45) -> Polygon:
    """The rectangle under a constant voltage: area = voltage × charge (Wh when Ah × V)."""
    return Polygon(axes.c2p(0, 0), axes.c2p(q, 0), axes.c2p(q, v), axes.c2p(0, v), stroke_color=color,
                   stroke_width=3, fill_color=color, fill_opacity=opacity)


def area_under(axes: Axes, f: Callable[[float], float], q_end: float, color: str, opacity: float = 0.35,
               samples: int = 80) -> Polygon:
    """Area under a discharge curve from 0 to ``q_end``: the energy delivered."""
    qs = np.linspace(0, q_end, samples)
    pts = [axes.c2p(0, 0)] + [axes.c2p(q, f(q)) for q in qs] + [axes.c2p(q_end, 0)]
    return Polygon(*pts, stroke_width=0, fill_color=color, fill_opacity=opacity)


def energy_block(volts: float, charge: float, *, unit: float = 1.0, color: str = cfg.ENERGY_WH) -> VGroup:
    """A free-standing rectangle: height ∝ volts, width ∝ charge (scenes 08, 11)."""
    rect = Rectangle(width=charge * unit, height=volts * unit, stroke_color=color, stroke_width=3,
                     fill_color=color, fill_opacity=0.45)
    group = VGroup(rect)
    group.rect = rect
    return group


__all__ = [name for name in dir() if not name.startswith("_")] + ["cfg", "pm", "cm", "em", "bm", "mu", "rd", "np",
                                                                     "SimpleNamespace", "math", "_Digits"]
