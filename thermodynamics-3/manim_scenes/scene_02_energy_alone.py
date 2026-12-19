"""Scene 02 — Energy alone can't decide. Recap chips from Parts 1 and 2:
ΔU = q + w (gold U, orange q, blue w) and q_p = ΔH (rose). Three quick
"downhill" pictures, one after another: a ball rolls down a slope, a fuel
flame sends heat out, two atoms snap into a bond — "lower energy?". Then the
prediction: a 3D ice cube on a plate in a warm room (25 °C thermometer),
"melting needs energy: will it melt?", a 3-2-1 countdown. Orange heat arrows
flow in and the cube melts into a puddle: "+6.01 kJ mol⁻¹ absorbed — melts
anyway". An instant cold pack: salt grains vanish into the water while a
thermometer falls (illustrative); "NH₄NO₃ dissolving: ΔH = +25.7 kJ mol⁻¹".
Last, "lower energy" faces a glowing gold "?", and a smooth blue slab of
water breaks into a grid of molecules: "count the particles".
"""

from manim_scenes.lesson_flow import *


class Scene02EnergyAlone(Scene):
    def construct(self) -> None:
        play_scene(self)


def slope_ball(at) -> VGroup:
    """A ball on a slope; ``group.s`` (0 … 1) rolls it down."""
    s = Knob(0.0)
    a, b = np.array([-1.3, 0.9, 0]) + at, np.array([1.3, -0.7, 0]) + at
    ground = Line(a, b, stroke_color=cfg.MUTED, stroke_width=5)
    normal = mu.unit(np.cross([0, 0, 1], b - a))
    if normal[1] < 0:
        normal = -normal
    ball = bead(a, cfg.BALL, 0.24)
    ball.add_updater(lambda m: m.move_to(a + (b - a) * (0.08 + 0.84 * s()) + normal * 0.25))
    group = VGroup(ground, ball)
    group.s = s
    return group


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "02", "Energy alone can't decide")

    # --- 0. recap: energy's books ----------------------------------------------------------------------------------------
    first = eq_chip([r"\Delta U", "=", "q", "+", "w"], size=cfg.FONT["section"])
    paint(first.label, {0: cfg.U_COLOR, 2: cfg.HEAT, 4: cfg.WORK})
    second = eq_chip([r"q_p", "=", r"\Delta H"], size=cfg.FONT["section"])
    paint(second.label, {0: cfg.HEAT, 2: cfg.ENTHALPY})
    tags = VGroup(note("Part 1: the first law", cfg.MUTED, cfg.FONT["small"]),
                  note("only expansion work", cfg.MUTED, cfg.FONT["small"]))
    VGroup(first, second).arrange(RIGHT, buff=1.6).move_to([0, 0.6, 0])
    tags[0].next_to(first, DOWN, buff=0.35)
    tags[1].next_to(second, DOWN, buff=0.35)
    scene.wait(1.6)
    scene.play(FadeIn(first, shift=UP * 0.1), FadeIn(tags[0]), run_time=0.8)
    scene.wait(2.2)
    scene.play(FadeIn(second, shift=UP * 0.1), FadeIn(tags[1]), run_time=0.8)
    books = txt("energy's books balance", cfg.FONT["body"], cfg.GOLD).move_to([0, -1.8, 0])
    play_in(scene, t, 1, FadeIn(books, shift=UP * 0.1), run_time=0.7)

    # --- 1. downhill in energy? ------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.5)
    slope = slope_ball(np.array([-4.6, 0.1, 0]))
    slope_name = lines("a ball", "rolls down", size=cfg.FONT["small"], buff=0.12).move_to([-4.6, -1.75, 0])
    scene.add(slope)
    scene.play(FadeIn(slope), FadeIn(slope_name), run_time=0.5)
    scene.play(slope.s.to(slope, 1.0, rate_func=rate_functions.ease_in_quad), run_time=1.5)
    flame = VGroup(*[Circle(radius=r, stroke_width=0, fill_color=c, fill_opacity=o)
                     for r, c, o in ((0.75, cfg.FLAME, 0.25), (0.5, cfg.HOT, 0.6), (0.28, cfg.GOLD, 0.95))])
    flame.stretch(1.4, 1).move_to([0, 0.25, 0])
    heat_out = VGroup(*[flow_arrow(np.array([0, 0.25, 0]) + d * 0.85, np.array([0, 0.25, 0]) + d * 1.6, cfg.HEAT)
                        for d in (LEFT, RIGHT, UP)])
    fuel_name = lines("fuel burns", "heat out", size=cfg.FONT["small"], buff=0.12).move_to([0, -1.75, 0])
    scene.play(FadeIn(flame, scale=0.6), FadeIn(fuel_name), run_time=0.6)
    scene.play(LaggedStart(*[a.arrow.grow_in() for a in heat_out], lag_ratio=0.2), run_time=0.9)
    left_atom, right_atom = bead([3.2, 0.2, 0], cfg.ATOM_H, 0.3), bead([6.0, 0.2, 0], cfg.ATOM_H, 0.3)
    bond_name = lines("atoms bond", "settle lower", size=cfg.FONT["small"], buff=0.12).move_to([4.6, -1.75, 0])
    scene.play(FadeIn(left_atom), FadeIn(right_atom), FadeIn(bond_name), run_time=0.5)
    scene.play(left_atom.animate.move_to([4.25, 0.2, 0]), right_atom.animate.move_to([4.95, 0.2, 0]),
               run_time=0.8, rate_func=rate_functions.ease_in_cubic)
    lower = result_label("always lower energy?", cfg.GOLD, cfg.FONT["section"]).move_to([0, 2.6, 0])
    play_in(scene, t, 2, FadeIn(lower, shift=DOWN * 0.1), run_time=0.7)

    # --- 2. predict: the ice cube in a warm room -----------------------------------------------------------------------
    beat(scene, t, 2)
    slope.clear_updaters()
    clear(scene, run_time=0.5)
    stage, ice = ice_stage(at=[-2.6, -0.2, 0], zoom=1.45)
    room_t = 25.0
    therm = Thermometer(lambda: room_t, at=[1.4, 0.1, 0], height=3.0, low=-20, high=40, unit="°C", label="T",
                        tint=celsius_tint((-20, 40), (240, 360)))
    show(scene, stage, 0.8, FadeIn(therm))
    ask = lines("melting needs energy", "will it melt?", color=cfg.GOLD, size=cfg.FONT["section"]).move_to([4.9, 1.3, 0])
    ask[0].set_color(cfg.WHITE)
    fit_width(ask, 5.4)
    scene.play(FadeIn(ask, shift=DOWN * 0.1), *stage.turn(yaw=0.7), run_time=0.8)
    countdown(scene, [4.9, -1.2, 0], 3)
    play_in(scene, t, 3, *stage.turn(yaw=0.75), run_time=0.5)

    # --- 3. it melts anyway -----------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    arrows = [Vector(np.array([np.cos(a), 0.2, np.sin(a)]) * 2.4 + [0, -0.4, 0],
                     np.array([np.cos(a), 0.2, np.sin(a)]) * 1.25 + [0, -0.4, 0], cfg.HEAT, width=0.09, tip=0.26)
              for a in np.linspace(0, TAU, 5, endpoint=False)]
    for v in arrows:
        v.presence = 0.0
        stage.add_overlay(v)
    scene.play(FadeOut(ask), *stage_fade(stage, arrows, 1.0), run_time=0.6)
    scene.play(ice.melt.to(stage, 1.0, rate_func=smooth), *stage.turn(yaw=1.05), run_time=5.0)
    absorbed = VGroup(eq(rf"+{fx(pm.FUSION_KJ, 2)}\ \mathrm{{kJ\,mol^{{-1}}}}", cfg.FONT["section"], cfg.HEAT),
                      txt("absorbed from the room", cfg.FONT["small"], cfg.WHITE),
                      result_label("melts anyway", cfg.GOLD, cfg.FONT["section"])).arrange(DOWN, buff=0.3)
    absorbed.move_to([4.9, 0.6, 0])
    play_in(scene, t, 4, FadeIn(absorbed, shift=UP * 0.1), *stage_fade(stage, arrows, 0.0), run_time=0.8)

    # --- 4. the instant cold pack ------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stage, 0.5, FadeOut(absorbed), FadeOut(therm))
    temp = Knob(22.0)
    pack = RoundedRectangle(width=3.6, height=2.6, corner_radius=0.5, stroke_color=cfg.GLASS, stroke_width=4,
                            fill_color=cfg.WATER, fill_opacity=0.35).move_to([-3.0, 0.0, 0])
    rng = np.random.default_rng(cfg.SEED + 2)
    grains = VGroup(*[Square(0.13, stroke_width=0, fill_color=cfg.WHITE, fill_opacity=0.95).rotate(rng.uniform(0, 1))
                      .move_to(pack.get_center() + [rng.uniform(-1.3, 1.3), rng.uniform(-0.9, -0.2), 0])
                      for _ in range(26)])
    pack_name = txt("instant cold pack", cfg.FONT["small"], cfg.WHITE).next_to(pack, DOWN, buff=0.35)
    therm2 = Thermometer(temp, at=[1.0, 0.1, 0], height=3.0, low=-5, high=30, unit="°C", label="T",
                         tint=celsius_tint((-5, 30), (230, 330)))
    scene.play(FadeIn(pack), FadeIn(grains), FadeIn(pack_name), FadeIn(therm2), run_time=0.7)
    inward = VGroup(*[flow_arrow(pack.get_center() + d * 2.7, pack.get_center() + d * 1.95, cfg.HEAT)
                      for d in (LEFT, UP)])
    scene.play(LaggedStart(*[FadeOut(g, scale=0.3) for g in grains], lag_ratio=0.06), temp.to(therm2, 3.0),
               pack.animate.set_fill(cfg.ICE, opacity=0.5), run_time=3.4)
    scene.add(*inward)
    scene.play(*[a.arrow.grow_in() for a in inward], run_time=0.6)
    salt = VGroup(chem(r"NH_4NO_3", cfg.FONT["body"], cfg.WHITE), txt("dissolving", cfg.FONT["small"], cfg.MUTED),
                  eq(rf"\Delta H=+{fx(pm.COLD_PACK_KJ, 1)}\ \mathrm{{kJ\,mol^{{-1}}}}", cfg.FONT["body"], cfg.ENTHALPY),
                  txt("still spontaneous", cfg.FONT["body"], cfg.GOLD)).arrange(DOWN, buff=0.28).move_to([4.9, 0.6, 0])
    fit_width(salt, 5.2)
    illus = note("temperature drop illustrative").move_to([1.0, -2.9, 0])
    scene.play(FadeIn(salt[:3], shift=UP * 0.1), FadeIn(illus), run_time=0.7)
    play_in(scene, t, 5, FadeIn(salt[3], shift=UP * 0.1), run_time=0.6)

    # --- 5. something else competes: count the particles ------------------------------------------------------------------
    beat(scene, t, 5)
    therm2.clear_updaters()
    clear(scene, run_time=0.5)
    energy = chip("lower energy", cfg.ENTHALPY, cfg.FONT["body"]).move_to([-2.6, 2.2, 0])
    vs = txt("vs", cfg.FONT["body"], cfg.MUTED).move_to([0, 2.2, 0])
    other = result_label("?", cfg.GOLD, cfg.FONT["hero"]).move_to([2.4, 2.2, 0])
    scene.play(FadeIn(energy), FadeIn(vs), FadeIn(other, scale=1.3), run_time=0.8)
    scene.wait(1.6)
    slab = RoundedRectangle(width=6.0, height=2.4, corner_radius=0.2, stroke_color=cfg.GLASS, stroke_width=3,
                            fill_color=cfg.WATER, fill_opacity=0.55).move_to([0, -1.0, 0])
    smooth_name = txt("smooth matter?", cfg.FONT["small"], cfg.MUTED).next_to(slab, DOWN, buff=0.3)
    scene.play(FadeIn(slab), FadeIn(smooth_name), run_time=0.7)
    scene.wait(1.0)
    dots = VGroup(*[bead([x, y, 0], cfg.WATER, 0.13) for y in np.linspace(-1.9, -0.1, 5) for x in np.linspace(-2.7, 2.7, 13)])
    count = txt("count the particles", cfg.FONT["body"], cfg.GOLD).move_to(smooth_name)
    scene.play(FadeOut(slab), FadeIn(dots, lag_ratio=0.01), fade_through(smooth_name, count), run_time=1.6)
    finish(scene, t, fill=lambda left: [Indicate(other, color=cfg.GOLD, scale_factor=1.1)])
