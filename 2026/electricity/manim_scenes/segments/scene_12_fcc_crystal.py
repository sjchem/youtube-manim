"""Scene 12 — the copper crystal. A face-centred cubic cell builds on a
turning 3D stage: twelve edges, eight corner atoms, then six face atoms in a
brighter copper. A gold dimension bar names the lattice constant
a = 0.3615 nm. The cell gives way to one gold atom with its twelve nearest
neighbours (a cuboctahedron, bonds drawn). Counting atoms per cube,
8 × 1/8 + 6 × 1/2 = 4, gives n = 4/a³ = 8.5×10^28 m^-3, the n used for the
drift speed (green check). A 2×2×2 block of ion cores fills with a haze of
electrons: metallic bonding. "Electron sea" is handled with care: marbles
are crossed out and a purple wave runs through the lattice. Finally 4s, 4p
and 3d chips merge: one free electron per atom is an approximation.
"""

from manim_scenes.common import *

S = 3.4    # screen units per lattice constant


class Scene12FccCrystal(Scene):
    def construct(self) -> None:
        play_scene(self)


def cube_edges(scale: float) -> list[tuple[np.ndarray, np.ndarray]]:
    corners = [np.array([x, y, z]) for x in (-0.5, 0.5) for y in (-0.5, 0.5) for z in (-0.5, 0.5)]
    edges = []
    for i, a in enumerate(corners):
        for b in corners[i + 1:]:
            if np.isclose(np.linalg.norm(a - b), 1.0):
                edges.append((a * scale, b * scale))
    return edges


def fcc_cell(stage: Stage) -> tuple[list, list, list]:
    """Edges, corner atoms and face atoms of one FCC cube on ``stage``."""
    edges = [Segment(a, b, cfg.MUTED, width=3, opacity=0.7) for a, b in cube_edges(S)]
    pts = (pm.fcc_points(1) - 0.5) * S
    is_corner = np.all(np.isclose(np.abs(pts), S / 2), axis=1)
    corners = [Ball(p, 0.36, cfg.ION, layers=24) for p in pts[is_corner]]
    faces = [Ball(p, 0.36, mu.mix(cfg.ION, cfg.GOLD, 0.45), layers=24) for p in pts[~is_corner]]
    stage.add_body(*edges, *corners, *faces)
    return edges, corners, faces


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "12", "The copper crystal")
    stage = Stage((0.0, 0.15, 0.0), zoom=0.95, yaw=0.55, pitch=0.42, sway=0.02, spin=0.12)
    edges, corners, faces = fcc_cell(stage)
    hidden(*edges, *corners, *faces)
    scene.add(stage)
    scene.play(LaggedStart(*[stage.fade(e, 1.0) for e in edges], lag_ratio=0.08, suspend_mobject_updating=False), run_time=1.4)
    scene.play(LaggedStart(*[stage.fade(c, 1.0) for c in corners], lag_ratio=0.1, suspend_mobject_updating=False), run_time=1.4)
    corner_lab = txt("corners", cfg.FONT["body"], cfg.ION).move_to(LEFT * 5.2 + UP * 1.0)
    face_lab = txt("face centers", cfg.FONT["body"], mu.mix(cfg.ION, cfg.GOLD, 0.45)).move_to(LEFT * 5.2 + DOWN * 0.0)
    scene.play(FadeIn(corner_lab), run_time=0.5)
    scene.play(LaggedStart(*[stage.fade(f, 1.0) for f in faces], lag_ratio=0.12, suspend_mobject_updating=False), FadeIn(face_lab), run_time=1.4)
    fcc = txt("face-centered cubic", cfg.FONT["section"], cfg.WHITE).move_to(DOWN * 3.3)
    scene.play(FadeIn(fcc), run_time=0.6)

    # --- 2. The lattice constant ----------------------------------------------------------------------------------
    beat(scene, t, 1)
    a0, a1 = np.array([-S / 2, -S / 2, S / 2 + 0.45]), np.array([S / 2, -S / 2, S / 2 + 0.45])
    dim = Segment(a0, a1, cfg.GOLD, width=5, opacity=1.0)
    dim_tag = eq(rf"a = {fx(pm.CU.lattice_a * 1e9, 4)}\ \text{{nm}}", cfg.FONT["section"], cfg.GOLD).move_to(DOWN * 3.3)
    hidden(dim)
    stage.add_body(dim)
    scene.play(stage.fade(dim, 1.0), fade_through(fcc, dim_tag), FadeOut(corner_lab), FadeOut(face_lab), run_time=0.9)

    # --- 3. Twelve nearest neighbours -------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, stage, 0.5, FadeOut(dim_tag))
    nstage = Stage((0.0, 0.1, 0.0), zoom=1.02, yaw=0.4, pitch=0.35, sway=0.02, spin=0.25)
    centre = Ball(ORIGIN, 0.42, cfg.GOLD, layers=24)
    neighbours = [Ball(p * S, 0.38, cfg.ION, layers=20) for p in pm.fcc_neighbours()]
    bonds = [Rod(centre, n, width=10) for n in neighbours]
    nstage.add_body(centre, *neighbours, *bonds)
    show(scene, nstage, 0.6)
    twelve = result_label(f"{pm.count_nearest(3)} nearest neighbors", cfg.GOLD, cfg.FONT["section"]).move_to(DOWN * 3.3)
    scene.play(FadeIn(twelve), run_time=0.6)

    # --- 4. Four atoms per cube -> n ------------------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, nstage, 0.5, FadeOut(twelve))
    cell = Stage((-4.0, -0.2, 0.0), zoom=0.72, yaw=0.55, pitch=0.42, sway=0.02, spin=0.12)
    fcc_cell(cell)
    show(scene, cell, 0.6)
    count = eq([r"8\times\tfrac18", "+", r"6\times\tfrac12", "=", "4"], cfg.FONT["section"], cfg.WHITE)
    count[0].set_color(cfg.ION)
    count[2].set_color(mu.mix(cfg.ION, cfg.GOLD, 0.45))
    count[4].set_color(cfg.GOLD)
    count.move_to(RIGHT * 2.8 + UP * 2.0)
    scene.play(Write(count), run_time=1.6)
    per = txt("atoms per cube", cfg.FONT["small"], cfg.MUTED).next_to(count, DOWN, buff=0.25)
    scene.play(FadeIn(per), run_time=0.5)
    n_eq = eq(rf"n = \frac{{4}}{{a^3}} \approx {sci(pm.CU.n_from_lattice, 1)}\ \text{{m}}^{{-3}}", cfg.FONT["section"],
              cfg.ELECTRON).move_to(RIGHT * 2.8 + DOWN * 0.4)
    fit_width(n_eq, 7.6)
    scene.play(Write(n_eq), run_time=1.6)
    check = VGroup(check_mark(0.3), txt("the same n as the drift speed", cfg.FONT["small"], cfg.VALID)).arrange(RIGHT, buff=0.3)
    check.move_to(RIGHT * 2.8 + DOWN * 2.0)
    scene.play(FadeIn(check, shift=UP * 0.1), run_time=0.7)

    # --- 5. Ion cores in a haze of electrons: metallic bonding ----------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, cell, 0.5, FadeOut(VGroup(count, per, n_eq, check)))
    bstage = Stage((0.0, -0.1, 0.0), zoom=1.0, yaw=0.5, pitch=0.35, sway=0.02, spin=0.1)
    block = pm.fcc_points(2)
    block = (block - 1.0) * 2.0
    ions = [Ball(p, 0.26, cfg.ION, label="+", layers=14) for p in block]
    clock = Knob(0.0)
    rng = np.random.default_rng(cfg.SEED + 12)
    haze = rng.uniform(-2.1, 2.1, (160, 3))
    freq = rng.uniform(1.5, 3.5, (160, 3))
    phase = rng.random((160, 3)) * 2 * PI
    electrons = GlowDots(lambda: haze + 0.25 * np.sin(freq * clock.value + phase), cfg.ELECTRON, radius=0.045)
    electrons.bias = 2.0
    bstage.add_body(*ions, electrons)
    drive(bstage, clock, 1.0)
    show(scene, bstage, 0.8)
    metallic = caption("ion cores + delocalized electrons", cfg.WHITE)
    scene.play(FadeIn(metallic), run_time=0.7)

    # --- 6. "Electron sea", with care -------------------------------------------------------------------------------------
    beat(scene, t, 5)
    sea = chip("“electron sea”", cfg.MUTED, cfg.FONT["body"]).move_to(LEFT * 5.0 + UP * 2.9)
    marbles = VGroup(*[bead(RIGHT * 2.6 + UP * 2.9 + RIGHT * 0.62 * k, cfg.ELECTRON, 0.24) for k in range(4)])
    strike_line = strike(marbles)
    scene.play(FadeIn(sea), FadeIn(marbles), run_time=0.7)
    scene.play(Create(strike_line), run_time=0.5)
    hide(scene, bstage, 0.6, FadeOut(metallic))
    phase_w = Knob(0.0)
    lattice = lattice_2d(12, 5, 1.0, at=DOWN * 0.2, radius=0.2)
    lattice.set_opacity(0.55)
    wave = live(VGroup(), lambda: wave_curve(lambda x: np.cos(1.3 * x - phase_w.value) * np.exp(-((x) / 4.2) ** 2), -6, 6,
                                             cfg.QUANTUM, y0=-0.2, scale_y=1.6, width=6))
    drive(wave, phase_w, 2.0)
    scene.play(FadeIn(lattice), FadeIn(wave), run_time=0.9)
    quantum = caption("quantum objects, described by wavefunctions", cfg.QUANTUM)
    scene.play(FadeIn(quantum), run_time=0.6)

    # --- 7. 4s, 4p, 3d: an approximation ------------------------------------------------------------------------------------
    beat(scene, t, 6)
    mix = VGroup(chip("4s", cfg.GOLD, cfg.FONT["section"]), chip("4p", cfg.STATE, cfg.FONT["section"]),
                 chip("3d", cfg.ELECTRON, cfg.FONT["section"])).arrange(RIGHT, buff=0.7).move_to(UP * 2.9)
    scene.play(FadeOut(VGroup(sea, marbles, strike_line)), LaggedStart(*[FadeIn(m, shift=DOWN * 0.1) for m in mix], lag_ratio=0.3),
               run_time=1.0)
    scene.play(mix.animate.arrange(RIGHT, buff=0.15).move_to(UP * 2.9), run_time=0.9)
    approx = caption("one electron per atom: approximation", cfg.MUTED)
    scene.play(fade_through(quantum, approx), run_time=0.8)
    finish(scene, t, fill=lambda s: [mix.animate.scale(1.05)])
