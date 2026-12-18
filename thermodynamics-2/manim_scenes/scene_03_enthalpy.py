"""Scene 03 — Meet enthalpy. The name arrives in rose: "enthalpy, H". Then
the picture before the symbol: a lit gold block (U, the internal energy) with a
periwinkle block that settles onto it (pV, pressure times volume); a rose brace names the whole stack H. Only then
H = U + pV, then ΔH = ΔU + pΔV on its own line, and the boxed q_p = ΔH.
Two condition chips ("starts and ends at the outside pressure", "only work:
pushing the air"). State function: a small 2D energy building where two
routes join the same two floors ("only the floors matter"). The trap: "heat
stored inside matter" struck in red, replaced by "a bookkeeping quantity".
Last, real constant-pressure examples one at a time: an open beaker fizzing
under the air (live bubbles, periwinkle air arrows), then a cooking pot and
the human body as chips.
"""

from manim_scenes.lesson_flow import *


class Scene03Enthalpy(Scene):
    def construct(self) -> None:
        play_scene(self)


def beaker(at=ORIGIN, w: float = 3.0, h: float = 3.3, seed: int = 3) -> VGroup:
    """An open glass beaker of fizzing liquid: bubbles rise and burst at the surface."""
    rng = np.random.default_rng(cfg.SEED + seed)
    glass = VMobject(stroke_color=cfg.GLASS, stroke_width=4, fill_opacity=0)
    glass.set_points_as_corners([[-w / 2 - 0.15, h / 2, 0], [-w / 2, h / 2 - 0.15, 0], [-w / 2, -h / 2, 0],
                                 [w / 2, -h / 2, 0], [w / 2, h / 2 - 0.15, 0], [w / 2 + 0.15, h / 2, 0]])
    liquid = Rectangle(width=w - 0.08, height=h * 0.72, stroke_width=0, fill_color=cfg.WATER, fill_opacity=0.45)
    liquid.move_to([0, -h / 2 + h * 0.36 + 0.02, 0])
    n = 16
    xs, phase, speed = rng.uniform(-w / 2 + 0.25, w / 2 - 0.25, n), rng.uniform(0, 1, n), rng.uniform(0.25, 0.45, n)
    bubbles = VGroup(*[Circle(radius=rng.uniform(0.05, 0.1), stroke_color=cfg.WHITE, stroke_width=2,
                              fill_color=cfg.WHITE, fill_opacity=0.15) for _ in range(n)])
    clock = [0.0]

    def rise(group, dt):
        # Positions follow the liquid wherever the beaker has been moved.
        clock[0] += dt
        cx, bottom, top = liquid.get_center()[0], liquid.get_bottom()[1] + 0.12, liquid.get_top()[1] - 0.08
        for b, x, p, v in zip(group, xs, phase, speed):
            s = (p + v * clock[0]) % 1.0
            b.move_to([cx + x + 0.06 * np.sin(6 * s + 9 * p), bottom + s * (top - bottom), 0])

    rise(bubbles, 0.0)
    bubbles.add_updater(rise)
    group = VGroup(liquid, bubbles, glass).move_to(at)
    group.glass, group.liquid, group.bubbles = glass, liquid, bubbles
    return group


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "03", "Meet enthalpy")

    # --- 0. the name ------------------------------------------------------------------------------------------------
    name = result_label("enthalpy", cfg.ENTHALPY, cfg.FONT["hero"]).move_to([0, 0.7, 0])
    symbol = eq("H", cfg.FONT["hero"] * 1.3, cfg.ENTHALPY).move_to([0, -1.2, 0])
    scene.play(FadeIn(name, scale=1.06), run_time=1.0)
    scene.wait(2.4)
    play_in(scene, t, 1, FadeIn(symbol, shift=UP * 0.1), run_time=0.7)

    # --- 1. the picture, then H = U + pV, then q_p = ΔH ----------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(name), FadeOut(symbol), run_time=0.4)
    stack = Stage(at=[-2.85, -0.3, 0], yaw=-0.28, pitch=0.25, distance=24)
    u_height, pv_height = 2.45, 1.12
    base_y = -2.02
    u_y = base_y + u_height / 2
    pv_y = base_y + u_height + pv_height / 2
    offset = Knob(0.6)
    u_bar = Block([0, u_y, 0], (2.05, u_height, 1.0), cfg.U_COLOR)
    pv = Block(lambda: [0, pv_y + offset(), 0], (2.05, pv_height, 1.0), cfg.PEXT)
    pv.presence = 0.0
    stack.add_body(u_bar, pv)
    u_lab = eq("U", cfg.FONT["title"], cfg.BG).move_to(stack.screen_point([0, u_y, 0.51]))
    pv_lab = eq("pV", cfg.FONT["section"], cfg.WHITE).move_to(stack.screen_point([0, pv_y, 0.51]))
    show(scene, stack, 0.8, FadeIn(u_lab))
    scene.play(offset.to(stack, 0.0, rate_func=smootherstep), stack.fade(pv, 1.0), run_time=0.8)
    brace = Brace(stack.world, RIGHT, buff=0.2, color=cfg.ENTHALPY)
    h_lab = eq("H", cfg.FONT["title"], cfg.ENTHALPY).next_to(brace, RIGHT, buff=0.2)
    room = txt("pressure × volume", cfg.FONT["tiny"], cfg.PEXT).next_to(pv.mob, LEFT, buff=0.22)
    scene.play(FadeIn(pv_lab), FadeIn(room), GrowFromCenter(brace), FadeIn(h_lab), run_time=0.6)
    defn = paint(eq(["H", "=", "U", "+", "pV"], cfg.FONT["title"]), {0: cfg.ENTHALPY, 2: cfg.U_COLOR, 4: cfg.PEXT})
    scene.play(FadeIn(defn.move_to([3.6, 1.2, 0]), shift=UP * 0.1), run_time=0.65)
    scene.wait(1.6)
    change = paint(eq([r"\Delta H", "=", r"\Delta U", "+", r"p\,\Delta V"], cfg.FONT["title"]),
                   {0: cfg.ENTHALPY, 2: cfg.U_COLOR, 4: cfg.PEXT}).move_to([3.6, -0.2, 0])
    fit_width(change, 6.6)
    scene.play(FadeIn(change, shift=UP * 0.1), run_time=0.7)
    scene.wait(1.4)
    result = boxed(paint(eq([r"q_p", "=", r"\Delta H"], cfg.FONT["title"]), {0: cfg.HEAT, 2: cfg.ENTHALPY}))
    result.move_to([3.6, -1.9, 0])
    play_in(scene, t, 2, FadeIn(result, scale=1.05), run_time=0.7)

    # --- 2. when that is true ------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, result, run_time=0.5)
    scene.play(result.animate.move_to([0, 2.1, 0]), run_time=0.6)
    conds = VGroup(chip("starts and ends at the outside pressure", cfg.PEXT, cfg.FONT["body"]),
                   chip("only work: pushing the air back", cfg.WORK, cfg.FONT["body"])).arrange(DOWN, buff=0.5)
    conds.move_to([0, -0.5, 0])
    fit_width(conds, 12.0)
    scene.play(FadeIn(conds[0], shift=UP * 0.1), run_time=0.6)
    scene.wait(2.4)
    play_in(scene, t, 3, FadeIn(conds[1], shift=UP * 0.1), run_time=0.6)

    # --- 3. a state function: only the floors matter ------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.5)
    floors = VGroup(*[Line([-5.8, y, 0], [-1.4, y, 0], stroke_color=cfg.ENTHALPY, stroke_width=5) for y in (1.6, -1.6)])
    names = VGroup(txt("start", cfg.FONT["small"], cfg.WHITE).next_to(floors[0], LEFT, buff=0.2),
                   txt("finish", cfg.FONT["small"], cfg.WHITE).next_to(floors[1], LEFT, buff=0.2))
    a, b = np.array([-4.8, 1.6, 0]), np.array([-2.4, -1.6, 0])
    straight = Arrow(a, b, buff=0.05, color=cfg.ENTHALPY, stroke_width=7)
    wiggle = VMobject(stroke_color=cfg.CYAN, stroke_width=6).set_points_smoothly(
        [a, [-3.0, 2.6, 0], [-1.9, 0.6, 0], [-4.0, -0.6, 0], [-3.0, -2.4, 0], b])
    scene.play(Create(floors), FadeIn(names), run_time=0.7)
    scene.play(GrowArrow(straight), Create(wiggle), run_time=1.6)
    state = VGroup(txt("state function", cfg.FONT["section"], cfg.ENTHALPY), eq(r"U,\ p,\ V\ \Rightarrow\ H", cfg.FONT["section"]),
                   txt("only the floors matter", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.35).move_to([3.6, 0.2, 0])
    fit_width(state, 6.6)
    scene.play(FadeIn(state[0], shift=UP * 0.1), FadeIn(state[1], shift=UP * 0.1), run_time=0.7)
    scene.wait(1.6)
    play_in(scene, t, 4, FadeIn(state[2], shift=UP * 0.1), run_time=0.6)

    # --- 4. the trap: enthalpy is not stored heat ----------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    wrong = chip("H = heat stored inside matter", cfg.RED, cfg.FONT["section"]).move_to([0, 1.2, 0])
    fit_width(wrong, 11.0)
    scene.play(FadeIn(wrong, shift=DOWN * 0.1), run_time=0.6)
    scene.wait(1.6)
    scene.play(Create(strike(wrong)), run_time=0.5)
    right = VGroup(txt("a bookkeeping quantity", cfg.FONT["section"], cfg.GREEN),
                   txt("that makes constant pressure easy", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.3)
    right.move_to([0, -1.2, 0])
    play_in(scene, t, 5, FadeIn(right, shift=UP * 0.1), run_time=0.7)

    # --- 5. constant pressure is everywhere ---------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    cup = beaker(at=[-3.4, -1.0, 0])
    air = VGroup(*[Arrow([x, 2.9, 0], [x, 1.1, 0], buff=0, color=cfg.PEXT, stroke_width=6) for x in (-4.5, -3.4, -2.3)])
    scene.play(FadeIn(cup), run_time=0.7)
    scene.play(LaggedStart(*[GrowArrow(a) for a in air], lag_ratio=0.2), run_time=0.8)
    places = [chip("an open beaker", cfg.WHITE, cfg.FONT["body"]), chip("a cooking pot", cfg.WHITE, cfg.FONT["body"]),
              chip("your own body", cfg.WHITE, cfg.FONT["body"])]
    for k, c in enumerate(places):
        c.move_to([3.4, 1.6 - 1.25 * k, 0])
        scene.play(FadeIn(c, shift=LEFT * 0.1), run_time=0.5)
        scene.wait(1.3)
    under = chip("all under the open air", cfg.PEXT, cfg.FONT["small"]).move_to([3.4, -2.4, 0])
    scene.play(FadeIn(under), run_time=0.5)
    finish(scene, t, fill=lambda left: [Indicate(under, color=cfg.WHITE, scale_factor=1.04)])
