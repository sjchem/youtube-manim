"""Scene 19 — why fast electrons carry no current. "Symmetry." A 2D slice of
the Fermi sea: velocity arrows on the Fermi circle come in matched opposite
pairs, flashing two at a time; then all of them slide head to tail into a
closed loop: ⟨v⟩ = 0. On a 3D stage the Fermi sphere shifts slightly when a
gold field appears; the sliver of newly occupied states on one side glows
gold, the states vacated on the other fade, and a small green net-velocity
arrow appears. v_F / v_d ≈ 2×10^10 puts the shift in scale.
"""

from manim_scenes.common import *

from manim_scenes.segments.scene_18_fermi_sea import R, STEP, k_stage, wire_sphere

N_ARROWS = 16


class Scene19NoCurrent(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "19", "Why fast electrons carry no current")
    word = result_label("symmetry", cfg.STATE, cfg.FONT["hero"]).move_to(UP * 0.3)
    scene.play(FadeIn(word, scale=1.1), run_time=0.8)

    # --- 2. Opposite pairs --------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    centre = LEFT * 2.6 + DOWN * 0.2
    radius = 2.4
    pts = pm.fermi_sphere_points(5.0, 1.0)
    disc = pts[np.isclose(pts[:, 2], 0)][:, :2] * radius / 5.0
    sea = VGroup(*[electron_dot(centre + [x, y, 0], 0.06) for x, y in disc])
    ring = Circle(radius=radius, stroke_color=cfg.GOLD, stroke_width=4).move_to(centre)
    angles = np.linspace(0, 2 * PI, N_ARROWS, endpoint=False) + 0.2
    arrows = VGroup(*[field_arrow(centre + radius * np.array([np.cos(a), np.sin(a), 0]),
                                  centre + (radius + 1.1) * np.array([np.cos(a), np.sin(a), 0]), cfg.STATE, width=0.06,
                                  tip_len=0.22) for a in angles])
    scene.play(FadeOut(word), FadeIn(sea), Create(ring), run_time=0.9)
    scene.play(LaggedStart(*[FadeIn(a) for a in arrows], lag_ratio=0.05), run_time=1.0)
    for k in (0, 3, 6):
        scene.play(Indicate(arrows[k], color=cfg.WHITE), Indicate(arrows[k + N_ARROWS // 2], color=cfg.WHITE), run_time=0.7)
    pairs = txt("every velocity has its opposite", cfg.FONT["body"], cfg.STATE).move_to(RIGHT * 3.6 + UP * 2.4)
    fit_width(pairs, 6.4)
    scene.play(FadeIn(pairs), run_time=0.6)

    # --- 3. Head to tail: zero -------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    loop_c = RIGHT * 3.6 + DOWN * 0.4
    step = 0.55
    head_pt = loop_c + np.array([0.0, -1.4, 0.0])
    targets = []
    for k, a in enumerate(angles):
        d = np.array([np.cos(a + PI / 2), np.sin(a + PI / 2), 0.0]) * step
        targets.append(Arrow(head_pt, head_pt + d, buff=0, color=cfg.STATE, stroke_width=6, max_tip_length_to_length_ratio=0.3))
        head_pt = head_pt + d
    VGroup(*targets).move_to(loop_c)
    moves = [ReplacementTransform(arrows[k], targets[k]) for k in range(N_ARROWS)]
    scene.play(*moves, run_time=2.0)
    zero = eq(r"\langle \vec v\,\rangle = 0", cfg.FONT["title"], cfg.VALID).move_to(RIGHT * 3.6 + DOWN * 2.9)
    scene.play(Write(zero), run_time=0.9)

    # --- 4. A field shifts the whole sphere (3D) --------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.5)
    stage, grid = k_stage(scene, at=(-1.9, -0.2, 0.0), zoom=0.95)
    stage.spin = 0.06
    base = pm.fermi_sphere_points(R, STEP)
    shift = Knob(0.0)
    inside = lambda p: np.linalg.norm(p, axis=1) <= R + 1e-9  # noqa: E731
    old = GlowDots(lambda: base + [shift.value, 0, 0], cfg.ELECTRON, radius=0.05, reach=2.4,
                   alpha=lambda: inside(base + [shift.value, 0, 0]).astype(float))
    new = GlowDots(lambda: base + [shift.value, 0, 0], cfg.GOLD, radius=0.06, reach=2.8,
                   alpha=lambda: (~inside(base + [shift.value, 0, 0])).astype(float))
    left = GlowDots(base, cfg.RED, radius=0.04, reach=2.0,
                    alpha=lambda: (~inside(base - [shift.value, 0, 0])).astype(float) * 0.5)
    outline = wire_sphere(R, cfg.MUTED, rings=3, opacity=0.5)
    stage.add_body(*outline, old, new, left)
    show(scene, stage, 0.8)
    field = field_arrow(RIGHT * 6.4 + UP * 2.7, RIGHT * 3.9 + UP * 2.7, cfg.E_FIELD, width=0.1, tip_len=0.35)
    e_lab = eq(r"\vec E", cfg.FONT["section"], cfg.E_FIELD).next_to(field, UP, buff=0.2)
    scene.play(field.grow_in(), FadeIn(e_lab), run_time=0.7)
    scene.play(shift.to(stage, 0.55, rate_func=smooth), run_time=2.4)
    slight = txt("the whole sphere shifts, very slightly", cfg.FONT["body"], cfg.WHITE).move_to(DOWN * 3.35)
    scene.play(FadeIn(slight), run_time=0.6)

    # --- 5. A tiny imbalance: the current -------------------------------------------------------------------------------
    beat(scene, t, 4)
    net = Vector(np.array([0.0, 0, 0]), np.array([1.6, 0, 0]), cfg.VALID, width=0.12, tip=0.36)
    net_tag = eq(r"\langle \vec v\,\rangle \neq 0", cfg.FONT["section"], cfg.VALID).move_to(RIGHT * 5.1 + UP * 1.1)
    hidden(net)
    stage.add_overlay(net)
    scene.play(stage.fade(net, 1.0), FadeIn(net_tag), run_time=0.8)
    current = txt("that imbalance is the current", cfg.FONT["body"], cfg.VALID)
    scene.play(fade_through(slight, current.move_to(DOWN * 3.35)), run_time=0.8)

    # --- 6. How small? --------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    ratio = eq(rf"\frac{{v_F}}{{v_d}} \approx {sci(pm.fermi_to_drift(), 0)}", cfg.FONT["section"], cfg.WHITE).move_to(RIGHT * 5.1 + DOWN * 0.6)
    exagg = chip("shift exaggerated", cfg.MUTED).next_to(ratio, DOWN, buff=0.45)
    scene.play(Write(ratio), run_time=1.2)
    scene.play(FadeIn(exagg), run_time=0.5)

    # --- 7. Huge speeds, tiny imbalance ----------------------------------------------------------------------------------
    beat(scene, t, 6)
    final = caption("huge speeds · a tiny imbalance", cfg.WHITE)
    scene.play(fade_through(current, final), run_time=0.8)
    finish(scene, t, stage)
