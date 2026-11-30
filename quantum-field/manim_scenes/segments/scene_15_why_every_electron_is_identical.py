"""Scene 15 — why every electron is identical. On the left a glowing hand
holds an electron; on the right a seeded spiral galaxy holds another. Three
property rows build between them — rest mass, charge, spin — each value
appearing on both sides (from the model) joined by a green "=". Then a 3D
electron sheet carries both electrons as identical ripples: one field fixes
their properties, while their states (momentum, spin direction, position)
differ. Finally the ripples carry labels "1" and "2"; they swap places and
the swapped picture is exactly the same — no hidden labels.
"""

from manim_scenes.common import *


class Scene15WhyEveryElectronIsIdentical(Scene):
    def construct(self) -> None:
        play_scene(self)


def galaxy(seed: int) -> VGroup:
    rng = np.random.default_rng(seed)
    pts = []
    for arm in range(2):
        r = rng.uniform(0.1, 1.6, 260)
        theta = 2.4 * r + arm * np.pi + rng.normal(0, 0.25, r.size)
        pts.append(np.column_stack([r * np.cos(theta), 0.55 * r * np.sin(theta)]))
    pts = np.vstack(pts)
    dots = VGroup(*[Dot([x, y, 0], radius=0.022, color=mu.mix(cfg.PURPLE, cfg.WHITE, rng.uniform(0, 0.6))) for x, y in pts])
    core = VGroup(halo(0.6, cfg.GOLD, layers=6, peak_opacity=0.25), Circle(radius=0.12, stroke_width=0, fill_color=cfg.WHITE,
                                                                          fill_opacity=0.9))
    return VGroup(dots, core).rotate(0.3)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "15", "Why every electron is identical")
    hand = hand_shape(2.6).move_to(LEFT * 5.3 + UP * 0.6)
    gal = galaxy(cfg.SEED + 15).move_to(RIGHT * 5.3 + UP * 0.6)
    e_left = glow_dot(hand.get_center(), cfg.ELECTRON, 0.14)
    e_right = glow_dot(gal.get_center() + RIGHT * 0.7 + UP * 0.1, cfg.ELECTRON, 0.14)
    names = VGroup(txt("from your hand", cfg.FONT["small"], cfg.MUTED).next_to(hand, DOWN, buff=0.3),
                   txt("from a distant galaxy", cfg.FONT["small"], cfg.MUTED).next_to(gal, DOWN, buff=0.3))
    scene.play(Create(hand), FadeIn(gal, lag_ratio=0.01), run_time=1.6)
    scene.play(FadeIn(e_left, scale=0.4), FadeIn(e_right, scale=0.4), FadeIn(names), run_time=0.8)

    # --- 1-3. Identical properties ----------------------------------------------------------------------------------------------
    rows = [
        (r"m_e", rf"{qd.sci_tex(pm.M_E, 3)}\ \mathrm{{kg}}"),
        (r"q_e", rf"-{qd.sci_tex(pm.E_CHARGE, 3)}\ \mathrm{{C}}"),
        (r"s", r"\tfrac{1}{2}"),
    ]
    built = VGroup()
    for k, (symbol, value) in enumerate(rows):
        beat(scene, t, k + 1)
        y = 2.0 - 1.25 * k
        row = VGroup(eq(symbol, cfg.FONT["section"], cfg.ELECTRON),
                     eq(value, cfg.FONT["body"], cfg.WHITE), eq("=", cfg.FONT["section"], cfg.VALID),
                     eq(value, cfg.FONT["body"], cfg.WHITE)).arrange(RIGHT, buff=0.55)
        fit_width(row, 8.4)
        row.move_to([0.0, y - 0.6, 0])
        scene.play(FadeIn(row[0]), FadeIn(row[1], shift=RIGHT * 0.2), FadeIn(row[3], shift=LEFT * 0.2), run_time=0.9)
        scene.play(FadeIn(row[2], scale=1.5), run_time=0.5)
        built.add(row)

    # --- 4. One field fixes them ------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(hand, gal, e_left, e_right, names, built)), run_time=0.6)
    clock, swap_t = Knob(0.0), Knob(0.0)
    stage = Stage((0.0, -0.5, 0.0), zoom=1.0, yaw=-0.3, pitch=0.42, sway=0.03)
    pos_a = lambda: -3.0 + 6.0 * swap_t.value  # noqa: E731
    pos_b = lambda: 3.0 - 6.0 * swap_t.value  # noqa: E731
    z_a = lambda: 0.9 * np.sin(np.pi * swap_t.value)  # noqa: E731
    field_sheet(stage, lambda x, z: calm(x, z, clock.value) + packet(x, z, pos_a(), 0.85, z0=z_a(), phase=3 * clock.value)
                + packet(x, z, pos_b(), 0.85, z0=-z_a(), phase=3 * clock.value), cfg.ELECTRON)
    drive(stage, clock, 1.0)
    show(scene, stage, 0.9)
    same = chip('identical intrinsic properties', cfg.VALID, cfg.FONT["body"]).move_to(UP * 3.0)
    scene.play(FadeIn(same), run_time=0.8)
    differ = VGroup(chip("momentum", cfg.CYAN, cfg.FONT["small"]), chip("spin direction", cfg.CYAN, cfg.FONT["small"]),
                    chip("position", cfg.CYAN, cfg.FONT["small"])).arrange(RIGHT, buff=0.35)
    differ_tag = txt("states can differ:", cfg.FONT["small"], cfg.MUTED)
    differ_row = VGroup(differ_tag, differ).arrange(RIGHT, buff=0.4).move_to(DOWN * 3.1)
    play_in(scene, t, 5, LaggedStart(FadeIn(differ_tag), *[FadeIn(c) for c in differ], lag_ratio=0.4), run_time=2.0)

    # --- 5. Swap them: nothing changes ------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    one, two = Tag(txt("1", cfg.FONT["section"], cfg.WHITE), lambda: (pos_a(), 1.3, z_a())), \
        Tag(txt("2", cfg.FONT["section"], cfg.WHITE), lambda: (pos_b(), 1.3, -z_a()))
    hidden(one, two)
    stage.add_overlay(one, two)
    scene.play(FadeOut(differ_row), FadeOut(same), stage.fade(one, 1.0), stage.fade(two, 1.0), run_time=0.6)
    scene.play(swap_t.to(stage, 1.0), run_time=2.4)
    nothing = boxed(txt('exchange symmetry', cfg.FONT["body"], cfg.WHITE), cfg.VALID).move_to(UP * 3.0)
    scene.play(stage.fade(one, 0.0), stage.fade(two, 0.0), FadeIn(nothing), run_time=0.8)
    finish(scene, t, stage)
