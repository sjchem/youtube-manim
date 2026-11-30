"""Scene 01 — look at your hand. A glowing holographic hand draws itself;
three chips name what it feels like (solid, weight, space). A lens settles on
the palm and the film zooms through the ladder of matter: Voronoi skin
cells with nuclei; a turning 3D DNA double helix; a 3D atom (a nucleon
cluster inside a seeded electron cloud); a 3D nucleus of protons and
neutrons; a proton with three colour-charged quarks tied by live, wriggling
gluon tubes. The whole ladder then shrinks into a row of icons ending in a
purple question mark: what are electrons and quarks made of?
"""

from manim_scenes.common import *

PROTON, NEUTRON = cfg.COPPER, cfg.STEEL


class Scene01LookAtYourHand(Scene):
    def construct(self) -> None:
        play_scene(self)


def cells_patch(seed: int) -> VGroup:
    rng = np.random.default_rng(seed)
    pts = rng.uniform([-6.2, -3.3], [6.2, 3.3], (34, 2))
    group = VGroup()
    for k, poly in enumerate(mu.voronoi_cells(pts, (-6.6, 6.6, -3.6, 3.6))):
        shrink = poly.mean(axis=0) + (poly - poly.mean(axis=0)) * 0.93
        tint = mu.mix(cfg.TEAL, cfg.BLUE, rng.uniform(0, 1))
        cell = Polygon(*[np.array([x, y, 0.0]) for x, y in shrink], stroke_color=tint, stroke_width=3,
                       fill_color=tint, fill_opacity=0.12)
        nucleus = Circle(radius=0.16, stroke_width=0, fill_color=cfg.PURPLE, fill_opacity=0.55)
        nucleus.move_to([*poly.mean(axis=0), 0])
        group.add(VGroup(cell, nucleus))
    return group


def dna_stage() -> Stage:
    stage = Stage((0.0, 0.35, 0.0), zoom=0.78, yaw=0.2, pitch=0.2, spin=0.45, sway=0.04)
    turns, height, radius = 2.2, 6.2, 1.35
    s = np.linspace(0, 1, 260)
    ang = 2 * np.pi * turns * s
    ys = -height / 2 + height * s
    for offset, color in ((0.0, cfg.CYAN), (2.3, cfg.PURPLE)):
        pts = np.column_stack([radius * np.cos(ang + offset), ys, radius * np.sin(ang + offset)])
        stage.add_body(Tube(pts, color, width=13))
    palette = (cfg.GOLD, cfg.TEAL, cfg.ROSE, cfg.GREEN)
    for k, f in enumerate(np.linspace(0.03, 0.97, 22)):
        a = 2 * np.pi * turns * f
        y = -height / 2 + height * f
        p = np.array([radius * np.cos(a), y, radius * np.sin(a)])
        q = np.array([radius * np.cos(a + 2.3), y, radius * np.sin(a + 2.3)])
        mid = (p + q) / 2
        stage.add_body(Segment(p, mid, palette[k % 4], width=6, opacity=0.9))
        stage.add_body(Segment(mid, q, palette[(k + 1) % 4], width=6, opacity=0.9))
    return stage


def atom_stage(seed: int) -> Stage:
    stage = Stage((0.0, 0.35, 0.0), zoom=0.88, yaw=0.0, pitch=0.3, spin=0.35, sway=0.03)
    rng = np.random.default_rng(seed)
    # An electron cloud: a seeded sample of an exponential (1s-like) density.
    r = rng.gamma(3.0, 0.62, 900)
    d = rng.normal(size=(900, 3))
    d /= np.linalg.norm(d, axis=1, keepdims=True)
    cloud = d * r[:, None]
    cloud = cloud[np.linalg.norm(cloud, axis=1) < 3.3]
    stage.add_body(GlowDots(cloud, cfg.ELECTRON, radius=0.03, alpha=0.55, reach=3.0))
    core = Ball((0, 0, 0), 0.16, PROTON)
    stage.add_body(core, Halo(core, cfg.GOLD, reach=3.0, peak=0.25))
    return stage


def nucleons(count: int, spread: float, seed: int) -> list[tuple[np.ndarray, str]]:
    rng = np.random.default_rng(seed)
    out = []
    golden = np.pi * (3 - np.sqrt(5))
    for i in range(count):
        y = 1 - 2 * (i + 0.5) / count
        rad = np.sqrt(1 - y * y)
        p = np.array([rad * np.cos(golden * i), y, rad * np.sin(golden * i)]) * spread * rng.uniform(0.7, 1.0)
        out.append((p, PROTON if i % 2 == 0 else NEUTRON))
    return out


def nucleus_stage(seed: int) -> Stage:
    stage = Stage((0.0, -0.3, 0.0), zoom=1.0, yaw=0.3, pitch=0.3, spin=0.3, sway=0.03)
    for p, color in nucleons(14, 1.25, seed):
        ball = Ball(p, 0.62, color, "p" if color == PROTON else "n", label_scale=0.8)
        ball.keep_in_frame = False   # the camera deliberately flies into this cluster
        stage.add_body(ball)
    return stage


def proton_stage(clock: "Knob") -> Stage:
    stage = Stage((0.0, -0.3, 0.0), zoom=1.25, yaw=0.0, pitch=0.25, spin=0.25, sway=0.03)
    corners = [np.array([2.0 * np.cos(a), 2.0 * np.sin(a) * 0.9, 0.6 * np.sin(2 * a)])
               for a in (np.pi / 2, np.pi / 2 + 2 * np.pi / 3, np.pi / 2 + 4 * np.pi / 3)]
    quarks = []
    for p, color, name in zip(corners, (cfg.COLOR_R, cfg.COLOR_G, cfg.COLOR_B), ("u", "u", "d")):
        ball = Ball(lambda p=p: p * (1 + 0.04 * np.sin(2.3 * clock.value + p[0])), 0.55, color, name)
        quarks.append(ball)
        stage.add_body(Halo(ball, color, reach=2.4, peak=0.18), ball)
    for i in range(3):
        a, b = quarks[i], quarks[(i + 1) % 3]
        stage.add_body(Tube(lambda a=a, b=b, i=i: helix(a.where(), b.where(), radius=0.16, turns=7,
                                                        phase=4 * clock.value + i, samples=160),
                            cfg.GLUON, width=7, opacity=0.95))
    return stage


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "01", "Look at your hand")

    # --- 0. A hand ---------------------------------------------------------------------------------------------------
    hand = hand_shape(4.8).move_to(DOWN * 0.35)
    glow = hand.copy().set_fill(opacity=0).set_stroke(cfg.CYAN, width=20, opacity=0.12)
    scene.play(Create(hand, run_time=2.2), FadeIn(glow, run_time=2.2))
    feels = VGroup(chip("solid", cfg.CYAN, cfg.FONT["body"]), chip("weight", cfg.CYAN, cfg.FONT["body"]),
                   chip("takes up space", cfg.CYAN, cfg.FONT["body"])).arrange(DOWN, buff=0.4)
    feels.move_to(RIGHT * 4.9 + DOWN * 0.3)
    play_in(scene, t, 1, LaggedStart(*[FadeIn(c, shift=LEFT * 0.2) for c in feels], lag_ratio=0.5), run_time=2.2)

    # --- 1. Everything is made of things ----------------------------------------------------------------------------
    beat(scene, t, 1)
    things = VGroup(chip("a chair", cfg.MUTED, cfg.FONT["body"]), chip("a screen", cfg.MUTED, cfg.FONT["body"]),
                    chip("the air", cfg.MUTED, cfg.FONT["body"])).arrange(DOWN, buff=0.4).move_to(LEFT * 5.0 + DOWN * 0.3)
    scene.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.2) for c in things], lag_ratio=0.6), run_time=3.0)
    scene.play(hand.animate.set_fill(opacity=0.22), glow.animate.set_stroke(opacity=0.22), run_time=1.5)

    # --- 2. Zoom in ------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    lens = zoom_ring(hand.get_center() + DOWN * 0.4, 0.45)
    scene.play(FadeOut(feels), FadeOut(things), FadeIn(lens, scale=1.6), run_time=1.0)
    scene.play(lens.animate.scale(22), hand.animate.scale(4.0, about_point=lens.get_center()).set_opacity(0),
               glow.animate.scale(4.0, about_point=lens.get_center()).set_opacity(0), run_time=1.6, rate_func=rush_into)
    scene.remove(hand, glow, lens)

    # --- 3. Cells, then DNA ----------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    # Reserve the lower strip for captions, clear of the player controls.
    cells = cells_patch(cfg.SEED).scale(0.82).shift(UP * 0.4)
    scene.play(LaggedStart(*[FadeIn(c, scale=0.9) for c in cells], lag_ratio=0.04), run_time=1.6)
    tag = caption("cells", cfg.TEAL, y=-3.0)
    scene.play(FadeIn(tag), run_time=0.5)
    scene.wait(0.6)
    target = min(cells, key=lambda c: np.linalg.norm(c.get_center()))
    scene.play(cells.animate.scale(3.2, about_point=target.get_center()).set_opacity(0), FadeOut(tag), run_time=1.1)
    scene.remove(cells)
    dna = dna_stage()
    show(scene, dna, 1.0)
    tag = caption("molecules · DNA", cfg.CYAN, y=-3.0)
    scene.play(FadeIn(tag), run_time=0.5)

    # --- 4. Atoms --------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, dna, 0.7, FadeOut(tag))
    atom = atom_stage(cfg.SEED + 1)
    show(scene, atom, 1.0)
    tag = VGroup(txt("nucleus", cfg.FONT["body"], cfg.GOLD), txt("·", cfg.FONT["body"], cfg.MUTED),
                 txt("electron cloud", cfg.FONT["body"], cfg.ELECTRON)).arrange(RIGHT, buff=0.3).move_to(DOWN * 3.0)
    scene.play(FadeIn(tag), atom.zoom_to(0.95), run_time=2.2)

    # --- 5. Nucleus, then a proton ---------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(atom.zoom_to(6.0, rate_func=rush_into), FadeOut(tag), run_time=0.8)
    hide(scene, atom, 0.3)
    nucleus = nucleus_stage(cfg.SEED + 2)
    show(scene, nucleus, 0.8)
    tag = VGroup(txt("protons", cfg.FONT["body"], PROTON), txt("·", cfg.FONT["body"], cfg.MUTED),
                 txt("neutrons", cfg.FONT["body"], NEUTRON)).arrange(RIGHT, buff=0.3).move_to(DOWN * 3.0)
    scene.play(FadeIn(tag), run_time=0.6)
    scene.wait(0.8)
    clock = Knob(0.0)
    proton = proton_stage(clock)
    drive(proton, clock, 1.0)
    scene.play(nucleus.zoom_to(3.0, rate_func=rush_into), FadeOut(tag), run_time=0.7)
    hide(scene, nucleus, 0.3)
    show(scene, proton, 0.8)
    tag = VGroup(txt("quarks", cfg.FONT["body"], cfg.QUARK), txt("·", cfg.FONT["body"], cfg.MUTED),
                 txt("gluons", cfg.FONT["body"], cfg.GLUON)).arrange(RIGHT, buff=0.3).move_to(DOWN * 3.0)
    play_in(scene, t, 6, FadeIn(tag), run_time=0.6)

    # --- 6. The ladder of smaller pieces, and the question ---------------------------------------------------------------
    beat(scene, t, 6)
    hide(scene, proton, 0.8, FadeOut(tag))
    icons = VGroup(
        hand_shape(1.1),
        VGroup(*[RegularPolygon(6, radius=0.3, stroke_color=cfg.TEAL, stroke_width=3, fill_color=cfg.TEAL,
                                fill_opacity=0.15).shift(v) for v in (LEFT * 0.27, RIGHT * 0.27, UP * 0.47)]),
        VGroup(wave_curve(lambda x: 0.35 * np.sin(5 * x), -0.5, 0.5, cfg.CYAN, width=4),
               wave_curve(lambda x: -0.35 * np.sin(5 * x), -0.5, 0.5, cfg.PURPLE, width=4)).rotate(PI / 2),
        VGroup(Circle(radius=0.5, stroke_color=cfg.ELECTRON, stroke_width=3, fill_color=cfg.ELECTRON, fill_opacity=0.12),
               bead(ORIGIN, cfg.GOLD, 0.11)),
        VGroup(*[bead(0.2 * np.array([np.cos(a), np.sin(a), 0]), PROTON if k % 2 else NEUTRON, 0.17)
                 for k, a in enumerate(np.linspace(0, 2 * np.pi, 6, endpoint=False))]),
        VGroup(*[bead(0.3 * np.array([np.cos(a), np.sin(a), 0]), c, 0.17)
                 for a, c in zip((PI / 2, PI / 2 + 2 * PI / 3, PI / 2 + 4 * PI / 3),
                                 (cfg.COLOR_R, cfg.COLOR_G, cfg.COLOR_B))]),
        txt("?", 80, cfg.PURPLE),
    )
    names = ["hand", "cell", "DNA", "atom", "nucleus", "proton", ""]
    row = VGroup()
    for icon, name in zip(icons, names):
        icon.scale_to_fit_height(min(icon.height, 1.1))
        label = txt(name, cfg.FONT["tiny"], cfg.MUTED) if name else VectorizedPoint()
        row.add(VGroup(icon, label.next_to(icon, DOWN, buff=0.25)))
    for item in row:
        item[1].move_to([item[0].get_center()[0], -0.95, 0])
    row.arrange(RIGHT, buff=0.62).move_to(UP * 0.9)
    for item in row:
        item[1].set_y(row.get_bottom()[1] + 0.2)
    arrows = VGroup(*[Arrow(row[i][0].get_right(), row[i + 1][0].get_left(), buff=0.1, stroke_width=4, color=cfg.MUTED,
                            max_tip_length_to_length_ratio=0.3) for i in range(len(row) - 1)])
    scene.play(LaggedStart(*[FadeIn(item, shift=UP * 0.15) for item in row], lag_ratio=0.18),
               LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.18), run_time=3.2)
    question = VGroup(txt("What are", cfg.FONT["section"], cfg.WHITE),
                      txt("electrons", cfg.FONT["section"], cfg.ELECTRON),
                      txt("and", cfg.FONT["section"], cfg.WHITE),
                      txt("quarks", cfg.FONT["section"], cfg.QUARK),
                      txt("made of?", cfg.FONT["section"], cfg.WHITE)).arrange(RIGHT, buff=0.24)
    fit_width(question, 13.4)
    question.move_to(DOWN * 2.4)
    scene.play(FadeIn(question, shift=UP * 0.2), run_time=1.0)
    finish(scene, t, fill=lambda s: [Indicate(row[-1], color=cfg.PURPLE, scale_factor=1.25, run_time=s)])
