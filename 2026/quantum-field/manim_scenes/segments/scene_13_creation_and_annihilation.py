"""Scene 13 — creation and annihilation. A purple ladder with one glowing
quantum on it. A curved "a†" arrow lifts the quantum a rung; a curved "a"
arrow lowers it. The two ladder rules write themselves, and the √(n+1)
and √n factors (computed) flash beside each move. N̂ = a†a counts: a live
counter reads the rung. From the vacuum |0⟩ two applications of a† build
|1⟩ and |2⟩. Then the big question: a classical field φ(x) is a curve of
numbers, a quantum field φ̂(x) is an operator at every point (a row of
purple hats); a smooth bump smears it into a well-defined φ̂(f). Finally two
panels: the field operators (what can be measured and excited) and the
state |Ψ⟩ (what the system is doing).
"""

from manim_scenes.common import *


class Scene13CreationAndAnnihilation(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "13", "Creation and annihilation")
    lad = ladder(5, x0=-5.6, x1=-2.6, y0=-3.2, step=1.15, color=cfg.FIELD, label_side=LEFT, label_fmt=r"|{n}\rangle")
    level = Knob(1.0)
    q = always_redraw(lambda: quantum_dot([-4.1, lad.y(0) + 1.15 * level.value, 0], cfg.FIELD, 0.17))
    scene.play(FadeIn(lad), run_time=1.0)
    scene.add(q)
    tool = txt('creation & annihilation', cfg.FONT["body"], cfg.WHITE).move_to(RIGHT * 2.6 + UP * 2.4)
    fit_width(tool, 8.6)
    play_in(scene, t, 1, FadeIn(tool), run_time=0.8)

    # --- 1. Up and down --------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    up = VGroup(CurvedArrow(LEFT * 2.2 + DOWN * 1.0, LEFT * 2.2 + UP * 0.15, angle=-1.6, color=cfg.FIELD, stroke_width=6),
                eq(r"\hat{a}^\dagger", cfg.FONT["section"], cfg.FIELD))
    up[1].next_to(up[0], RIGHT, buff=0.2)
    down = VGroup(CurvedArrow(LEFT * 0.6 + UP * 0.15, LEFT * 0.6 + DOWN * 1.0, angle=-1.6, color=cfg.CYAN, stroke_width=6),
                  eq(r"\hat{a}", cfg.FONT["section"], cfg.CYAN))
    down[1].next_to(down[0], RIGHT, buff=0.2)
    names = VGroup(txt("creation: climbs one rung", cfg.FONT["body"], cfg.FIELD),
                   txt("annihilation: steps down one", cfg.FONT["body"], cfg.CYAN)).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
    fit_width(names, 6.4)
    names.move_to(RIGHT * 3.9 + UP * 0.6)
    scene.play(FadeOut(tool), FadeIn(up), FadeIn(names[0]), level.to(q, 2.0), run_time=1.4)
    scene.play(FadeIn(down), FadeIn(names[1]), level.to(q, 1.0), run_time=1.4)

    # --- 2. The ladder rules ----------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(names), run_time=0.4)
    rules = VGroup(eq(r"\hat{a}^\dagger|n\rangle = \sqrt{n+1}\,|n+1\rangle", cfg.FONT["section"], cfg.FIELD),
                   eq(r"\hat{a}\,|n\rangle = \sqrt{n}\,|n-1\rangle", cfg.FONT["section"], cfg.CYAN)).arrange(DOWN, buff=0.6)
    fit_width(rules, 7.2)
    rules.move_to(RIGHT * 3.6 + UP * 0.8)
    scene.play(Write(rules[0]), run_time=1.6)
    scene.wait(1.0)
    for n_from in (1, 2):
        factor = eq(rf"\times\sqrt{{{n_from + 1}}}", cfg.FONT["body"], cfg.FIELD).move_to(LEFT * 3.0 + UP * (lad.y(n_from) + 0.62))
        scene.play(level.to(q, n_from + 1), FadeIn(factor), run_time=1.0)
        scene.play(FadeOut(factor), run_time=0.4)
    scene.play(Write(rules[1]), run_time=1.6)
    factor = eq(r"\times\sqrt{3}", cfg.FONT["body"], cfg.CYAN).move_to(LEFT * 3.0 + UP * (lad.y(3) - 0.5))
    scene.play(level.to(q, 2.0), FadeIn(factor), run_time=1.0)
    play_in(scene, t, 3, FadeOut(factor), run_time=0.4)

    # --- 3. The number operator ------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    number = eq(r"\hat{N} = \hat{a}^\dagger\hat{a}", cfg.FONT["title"], cfg.WHITE).move_to(RIGHT * 3.6 + DOWN * 1.6)
    counter = always_redraw(lambda: eq(rf"\hat{{N}}\ \to\ {int(round(level.value))}", cfg.FONT["section"], cfg.GOLD)
                            .move_to(RIGHT * 3.6 + DOWN * 3.0))
    scene.play(Write(number), FadeIn(counter), run_time=1.2)
    play_in(scene, t, 4, level.to(q, 3.0), run_time=1.2)

    # --- 4. Building states from the vacuum ---------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(level.to(q, 0.0), FadeOut(rules), run_time=1.0)
    vac = eq(r"|0\rangle", 96, cfg.WHITE).move_to(RIGHT * 3.6 + UP * 2.0)
    vac_tag = txt("the vacuum", cfg.FONT["body"], cfg.MUTED).next_to(vac, RIGHT, buff=0.4)
    scene.play(FadeIn(vac), FadeIn(vac_tag), run_time=0.8)
    one = eq(r"|1\rangle = \hat{a}^\dagger|0\rangle", cfg.FONT["section"], cfg.FIELD).move_to(RIGHT * 3.6 + UP * 0.6)
    scene.play(level.to(q, 1.0), Write(one), run_time=1.4)
    two = eq(r"|2\rangle \propto \hat{a}^\dagger\hat{a}^\dagger|0\rangle", cfg.FONT["section"], cfg.FIELD).move_to(RIGHT * 3.6 + DOWN * 0.6)
    scene.play(level.to(q, 2.0), Write(two), run_time=1.4)
    steps = txt('discrete quanta', cfg.FONT["body"], cfg.WHITE).move_to(RIGHT * 3.0 + UP * 3.4)
    scene.play(FadeOut(number), FadeIn(steps), run_time=0.8)

    # --- 5. What is a quantum field? ---------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    counter.clear_updaters()
    q.clear_updaters()
    scene.play(FadeOut(VGroup(lad, q, up, down, counter, vac, vac_tag, one, two, steps)), run_time=0.6)
    xs = np.linspace(-6.0, 6.0, 9)
    classical = curve_on(Axes(x_range=[-6.5, 6.5], y_range=[-1.5, 1.5], x_length=13, y_length=3).move_to(UP * 1.3),
                         lambda x: 0.8 * np.sin(0.7 * x) + 0.3 * np.cos(1.7 * x), -6.2, 6.2, cfg.CYAN)
    numbers = VGroup(*[txt(qd.fixed(0.8 * np.sin(0.7 * x) + 0.3 * np.cos(1.7 * x), 1), cfg.FONT["tiny"], cfg.CYAN)
                       .move_to([x, 1.3 + 0.8 * np.sin(0.7 * x) + 0.3 * np.cos(1.7 * x) + 0.45, 0]) for x in xs[::2]])
    c_tag = eq(r"\phi(x)", cfg.FONT["section"], cfg.CYAN).move_to(LEFT * 6.3 + UP * 0.35)
    c_note = txt('classical field: numbers', cfg.FONT["small"], cfg.CYAN).move_to(RIGHT * 2.4 + UP * 3.55)
    scene.play(Create(classical), FadeIn(c_tag), FadeIn(c_note), LaggedStart(*[FadeIn(n) for n in numbers], lag_ratio=0.2),
               run_time=1.8)
    scene.wait(1.4)
    hats = VGroup(*[eq(r"\hat{\phi}", cfg.FONT["section"], cfg.FIELD).move_to([x, -1.2, 0]) for x in xs])
    axis = Line(LEFT * 6.6 + DOWN * 1.9, RIGHT * 6.6 + DOWN * 1.9, stroke_color=cfg.MUTED, stroke_width=3)
    q_tag = txt('quantum field: operators', cfg.FONT["small"], cfg.FIELD).move_to(RIGHT * 2.4 + DOWN * 0.2)
    scene.play(Create(axis), LaggedStart(*[FadeIn(h, shift=DOWN * 0.2) for h in hats], lag_ratio=0.1), FadeIn(q_tag),
               run_time=2.0)
    scene.wait(1.6)
    bump = curve_on(Axes(x_range=[-6.5, 6.5], y_range=[0, 1], x_length=13, y_length=1.2).move_to(DOWN * 2.8),
                    lambda x: np.exp(-x * x / 1.2), -3.0, 3.0, cfg.GOLD)
    bump.scale(0.65, about_point=bump.get_center()).shift(LEFT * 3.0 + UP * 0.2)
    smear = eq(r"\hat{\phi}(f) = \int f(x)\,\hat{\phi}(x)\,dx", cfg.FONT["small"], cfg.WHITE)
    fit_width(smear, 5.8)
    smear.move_to(DOWN * 2.9 + RIGHT * 3.1)
    f_tag = eq("f", cfg.FONT["body"], cfg.GOLD).move_to(DOWN * 2.5 + LEFT * 4.3)
    scene.play(Create(bump), FadeIn(f_tag), hats[3:6].animate.set_color(cfg.GOLD), run_time=1.4)
    scene.play(Write(smear), run_time=1.4)
    play_in(scene, t, 6, Indicate(smear, color=cfg.GOLD), run_time=1.0)

    # --- 6. The field is not the state ------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(VGroup(classical, numbers, c_tag, c_note, hats, axis, q_tag, bump, smear, f_tag)), run_time=0.6)
    left = on_panel(VGroup(eq(r"\hat{\phi}(x)", 90, cfg.FIELD),
                           txt("field operator", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.4), cfg.FIELD)
    right = on_panel(VGroup(eq(r"|\Psi\rangle", 90, cfg.GOLD),
                            txt("quantum state", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.4), cfg.GOLD)
    VGroup(left, right).arrange(RIGHT, buff=1.8).scale(1.4).move_to(DOWN * 0.2)
    neq = eq(r"\neq", 110, cfg.RED).move_to(VGroup(left, right).get_center())
    scene.play(FadeIn(left, shift=RIGHT * 0.2), run_time=0.8)
    scene.play(FadeIn(neq), FadeIn(right, shift=LEFT * 0.2), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(neq, color=cfg.WHITE, scale_factor=1.15, run_time=s)])
