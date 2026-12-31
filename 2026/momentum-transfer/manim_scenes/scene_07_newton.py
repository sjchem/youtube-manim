"""Scene 07 — Newton's law of viscosity. Two experiments on one live plate,
one change at a time: the plate's speed doubles (the gold straight-line
profile stretches) and a green force bar doubles; then the gap halves (the
top plate drops, the profile steepens) and the bar doubles again. The name
arrives after the picture: τ ∝ du/dy, then the boxed law τ = μ du/dy
(τ orange, μ periwinkle, du/dy gold) with "Newton's law of viscosity".
Next the worked example's givens sit on the prop (``momentum_models.PLATE``):
μ = 0.1 Pa·s in the film ("100 × water"), the 2 mm gap as a teal brace,
V = 0.4 m/s on the top plate. On its own screen, three short lines:
du/dy = 0.4 m/s ÷ 2 mm = 200 s⁻¹, τ = 0.1 × 200 = 20 Pa, F = τA =
20 × 0.5 = 10 N (boxed). Then the transport reading: y up and x along the
flow, an orange arrow carrying x-momentum down the y axis, and the law
τ_yx = −μ du/dy with two notes (τ_yx: flux of x-momentum in the y
direction; minus: downhill, fast → slow). A muted chip closes: mechanics
books write τ = +μ du/dy — the same physics with another sign convention.
"""

from manim_scenes.lesson_flow import *

PL = pm.PLATE
REACH = 2.6


class Scene07Newton(Scene):
    def construct(self) -> None:
        play_scene(self)


def law_tex(sign: str = "", sub: str = "") -> MathTex:
    tex = eq([rf"\tau{sub}", "=", sign + r"\mu", r"\frac{du}{dy}"], cfg.FONT["hero"])
    return paint(tex, {0: cfg.FLUX, 2: cfg.VISC, 3: cfg.VEL})


def live_plate(center, speed: Knob, gap: Knob, width: float = 6.2, height: float = 2.6) -> VGroup:
    center = np.asarray(center, dtype=float)

    def build():
        h = height * gap()
        base = center + DOWN * height / 2
        g = VGroup(Rectangle(width=width, height=h, stroke_width=0, fill_color=cfg.LIQUID_FILL, fill_opacity=0.4)
                   .move_to(base + UP * h / 2),
                   Rectangle(width=width + 0.3, height=0.18, stroke_width=0, fill_color=cfg.WALL_DARK, fill_opacity=1)
                   .move_to(base + DOWN * 0.09),
                   Rectangle(width=width + 0.3, height=0.18, stroke_width=0, fill_color=cfg.WALL, fill_opacity=1)
                   .move_to(base + UP * (h + 0.09)))
        x0 = center[0] - width / 2 + 0.4
        for eta in np.linspace(0.15, 1.0, 6):
            length = REACH * speed() * eta
            y = base[1] + h * eta - (0.08 if eta == 1.0 else 0)
            g.add(Arrow([x0, y, 0], [x0 + length, y, 0], buff=0, color=cfg.VEL, stroke_width=6,
                        max_tip_length_to_length_ratio=0.25, tip_length=0.2))
        return g
    return live(VGroup(), build)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "07", "Newton's law of viscosity")
    speed, gap = Knob(1.0), Knob(1.0)
    holder = VMobject()
    scene.add(holder)

    # --- 0. double the speed, halve the gap ---------------------------------------------------------------------------------
    plate = live_plate([-2.6, 0.4, 0], speed, gap)
    meter = bar_meter(lambda: speed() / gap(), 4.0, at=[4.6, 0.2, 0], height=3.6, width=0.9, color=cfg.BAL)
    f_label = txt("force", cfg.FONT["body"], cfg.BAL).next_to(meter, DOWN, buff=0.25)
    scene.add(plate)
    scene.play(FadeIn(meter), FadeIn(f_label), run_time=0.8)
    step1 = txt("2 × speed  →  2 × force", cfg.FONT["body"], cfg.WHITE).move_to([-1.2, -2.9, 0])
    scene.play(speed.to(holder, 2.0), run_time=1.8)
    scene.play(FadeIn(step1, shift=UP * 0.1), run_time=0.6)
    scene.wait(1.2)
    step2 = txt("½ gap  →  2 × force again", cfg.FONT["body"], cfg.WHITE).move_to([-1.2, -2.9, 0])
    scene.play(FadeOut(step1), run_time=0.35)
    scene.play(gap.to(holder, 0.5), run_time=1.8)
    play_in(scene, t, 1, FadeIn(step2, shift=UP * 0.1), run_time=0.6)

    # --- 1. the name: τ = μ du/dy -------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    plate.clear_updaters()
    clear(scene, run_time=0.6)
    prop = eq([r"\tau", r"\propto", r"\frac{du}{dy}"], cfg.FONT["hero"])
    paint(prop, {0: cfg.FLUX, 2: cfg.VEL}).move_to([0, 1.0, 0])
    scene.play(FadeIn(prop, shift=UP * 0.1), run_time=0.9)
    scene.wait(1.6)
    law = boxed(law_tex()).move_to([0, 1.0, 0])
    scene.play(FadeOut(prop), run_time=0.35)
    scene.play(FadeIn(law, scale=1.05), run_time=0.9)
    mu_tag = txt("μ: viscosity", cfg.FONT["body"], cfg.VISC).move_to([0, -0.9, 0])
    name = result_label("Newton's law of viscosity", cfg.RESULT, cfg.FONT["section"]).move_to([0, -2.4, 0])
    scene.play(FadeIn(mu_tag, shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 2, FadeIn(name, shift=UP * 0.1), run_time=0.8)

    # --- 2. the worked example's givens, on the plate -----------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.6)
    view = PlateView([-1.6, 0.5, 0], 8.0, 2.6)
    film, bottom, top = view.film(), view.bottom(), view.top()
    profile = VGroup(*[VecArrow(view.p(0.12, e), view.p(0.12, e) + RIGHT * 4.6 * e, cfg.VEL, width=0.06, tip_len=0.2,
                                glow=False, live=False) for e in np.linspace(0.2, 0.95, 5)])
    scene.play(FadeIn(VGroup(film, bottom, top)), FadeIn(profile), run_time=1.0)
    mu_given = given(rf"\mu = {fx(PL.fluid.mu, 1)}\ \mathrm{{Pa\,s}}", cfg.VISC).move_to(view.p(0.78, 0.5))
    water = txt(f"{fx(PL.fluid.mu / pm.WATER.mu)} × water", cfg.FONT["small"], cfg.VISC).next_to(mu_given, DOWN, buff=0.2)
    brace = BraceBetweenPoints(view.p(1, 0) + RIGHT * 0.25, view.p(1, 1) + RIGHT * 0.25, RIGHT, color=cfg.GEOM)
    h_given = eq(rf"h = {fx(PL.gap_mm)}\ \mathrm{{mm}}", cfg.FONT["label"], cfg.GEOM).next_to(brace, RIGHT, buff=0.15)
    v_arrow = VecArrow(top.get_top() + UP * 0.35 + LEFT * 1.2, top.get_top() + UP * 0.35 + RIGHT * 0.9, cfg.VEL,
                       width=0.1, live=False)
    v_given = eq(rf"V = {fx(PL.speed, 1)}\ \mathrm{{m/s}}", cfg.FONT["label"], cfg.VEL).next_to(v_arrow, RIGHT, buff=0.25)
    scene.play(FadeIn(mu_given), FadeIn(water), run_time=0.8)
    scene.wait(1.2)
    scene.play(GrowFromCenter(brace), FadeIn(h_given), run_time=0.8)
    scene.wait(1.0)
    play_in(scene, t, 3, FadeIn(v_arrow, shift=RIGHT * 0.2), FadeIn(v_given), run_time=0.8)

    # --- 3. the calculation, on its own screen ----------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.6)
    lines = VGroup(
        eq([r"\frac{du}{dy}", "=", rf"\frac{{{fx(PL.speed, 1)}\ \mathrm{{m/s}}}}{{{fx(PL.gap_mm)}\ \mathrm{{mm}}}}", "=",
            rf"{fx(PL.gradient)}\ \mathrm{{s^{{-1}}}}"], cfg.FONT["section"]),
        eq([r"\tau", "=", rf"{fx(PL.fluid.mu, 1)}", r"\times", rf"{fx(PL.gradient)}", "=", rf"{fx(PL.stress)}\ \mathrm{{Pa}}"],
           cfg.FONT["section"]),
        eq([r"F", "=", r"\tau A", "=", rf"{fx(PL.stress)} \times {fx(PL.area, 1)}\ \mathrm{{m^2}}", "=",
            rf"{fx(PL.force)}\ \mathrm{{N}}"], cfg.FONT["section"]),
    )
    paint(lines[0], {0: cfg.VEL, 4: cfg.VEL})
    paint(lines[1], {0: cfg.FLUX, 2: cfg.VISC, 6: cfg.FLUX})
    paint(lines[2], {0: cfg.BAL, 6: cfg.BAL})
    lines.arrange(DOWN, buff=0.6, aligned_edge=LEFT).move_to([0, 0.2, 0])
    fit_width(lines, 13.0)
    for line in lines:
        scene.play(FadeIn(line, shift=UP * 0.1), run_time=0.8)
        scene.wait(2.6)
    answer = glow_frame(lines[2][6], cfg.RESULT, buff=0.14)
    play_in(scene, t, 4, Create(answer), run_time=0.8)

    # --- 4. read it as a flow: τ_yx = −μ du/dy ---------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.6)
    view = PlateView([-3.5, 0.2, 0], 5.0, 3.2)
    scene.play(FadeIn(VGroup(view.film(), view.bottom(), view.top())), run_time=0.7)
    prof = VGroup(*[VecArrow(view.p(0.1, e), view.p(0.1, e) + RIGHT * 3.4 * e, cfg.VEL, width=0.06, tip_len=0.2,
                             glow=False, live=False) for e in np.linspace(0.2, 0.95, 5)])
    axes = VGroup(Arrow(view.p(0, 0) + LEFT * 0.6, view.p(0, 1) + LEFT * 0.6, buff=0, color=cfg.GEOM, stroke_width=5),
                  Arrow(view.p(0, 0) + DOWN * 0.55, view.p(0.4, 0) + DOWN * 0.55, buff=0, color=cfg.VEL, stroke_width=5))
    ax_y = eq("y", cfg.FONT["label"], cfg.GEOM).next_to(axes[0], LEFT, buff=0.12)
    ax_x = eq("x", cfg.FONT["label"], cfg.VEL).next_to(axes[1], DOWN, buff=0.1)
    scene.play(FadeIn(prof), FadeIn(axes), FadeIn(ax_y), FadeIn(ax_x), run_time=0.8)
    down = VecArrow(view.p(0.78, 0.92), view.p(0.78, 0.1), cfg.FLUX, width=0.14, tip_len=0.36, live=False)
    scene.play(FadeIn(down, shift=DOWN * 0.3), run_time=0.8)
    flux_law = boxed(law_tex("-", "_{yx}"), cfg.FLUX).move_to([3.3, 1.5, 0])
    scene.play(FadeIn(flux_law, scale=1.05), run_time=0.9)
    notes = VGroup(
        VGroup(eq(r"\tau_{yx}", cfg.FONT["body"], cfg.FLUX), txt("flux of x-momentum in y", cfg.FONT["small"])),
        VGroup(eq("-", cfg.FONT["body"], cfg.FLUX), txt("downhill: fast → slow", cfg.FONT["small"])),
    )
    for row in notes:
        row.arrange(RIGHT, buff=0.3)
    notes.arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to([3.3, -0.8, 0])
    scene.play(FadeIn(notes[0], shift=UP * 0.1), run_time=0.7)
    scene.wait(2.2)
    play_in(scene, t, 5, FadeIn(notes[1], shift=UP * 0.1), run_time=0.7)

    # --- 5. the other sign convention ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    other = chip("mechanics books: τ = +μ du/dy · same physics, other sign convention", cfg.MUTED, cfg.FONT["small"])
    fit_width(other, 13.4)
    other.move_to([0, -3.1, 0])
    scene.play(FadeIn(other, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(flux_law.body[0], color=cfg.FLUX, scale_factor=1.1)])
