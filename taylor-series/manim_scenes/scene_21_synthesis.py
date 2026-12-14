"""Scene 21 — How far the present can take us (synthesis). Two pages of three rows build
up, one per beat, each with a coloured marker: the four layer chips (value,
slope, bend, …); the coefficient rule cₙ = f⁽ⁿ⁾(a)/n!, flashed gold; n! = the ways
to order n moments; sin, cos, eˣ work everywhere → the calculator; towers
make walls, smooth ≠ analytic; a cubic term grows bridges, local models
guide AI. Then the orbit returns: the planet, the faint ring and the ship
frozen at the blackout instant; the order-0…3 predictions
(``ORBIT.predict``) peel off one by one in the layer colours, then a green
high-order prediction (``SINE.orbit_order``) follows the ship round the
ring as three lines name the method: what we know, how it changes, how that
change changes. Last, the closing sentence, with "how far the present can
take us" as the glowing result.
"""

from manim_scenes.lesson_flow import *

O, Sn = pm.ORBIT, pm.SINE
VIEW = OrbitView([-3.3, -0.3, 0.0], 2.4)


class Scene21Synthesis(Scene):
    def construct(self) -> None:
        play_scene(self)


def row(content: Mobject, color: str, y: float) -> VGroup:
    marker = Dot(radius=0.13, color=color).move_to([-6.1, y, 0])
    content.next_to(marker, RIGHT, buff=0.45)
    fit_width(content, 11.6)
    content.next_to(marker, RIGHT, buff=0.45)
    return VGroup(marker, content)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "21", "How far the present can take us")
    ys = [2.0, 0.0, -2.0] * 2

    layers = VGroup(*[chip(w, c, cfg.FONT["body"]) for w, c in zip(("value", "slope", "bend", "…"), cfg.LAYER)])
    layers.arrange(RIGHT, buff=0.3)
    coeff = txt("measure a change → add a correction", cfg.FONT["body"], cfg.WHITE)
    order = VGroup(eq(r"n!", cfg.FONT["section"], cfg.FACT), txt("= ways to order n moments", cfg.FONT["body"], cfg.WHITE))
    order.arrange(RIGHT, buff=0.3)
    everywhere = VGroup(eq(r"\sin,\ \cos,\ e^x", cfg.FONT["section"], cfg.APPROX),
                        txt("curves become arithmetic", cfg.FONT["body"], cfg.WHITE)).arrange(RIGHT, buff=0.3)
    walls = VGroup(txt("series have limits", cfg.FONT["body"], cfg.MISS), txt("·", cfg.FONT["body"], cfg.MUTED),
                   txt("smooth can still surprise us", cfg.FONT["body"], cfg.WHITE)).arrange(RIGHT, buff=0.3)
    payoffs = VGroup(txt("lopsided bonds → bridges grow", cfg.FONT["body"], cfg.ENERGY), txt("·", cfg.FONT["body"], cfg.MUTED),
                     txt("local models → AI", cfg.FONT["body"], cfg.LOSS)).arrange(RIGHT, buff=0.3)
    rows = [row(m, c, y) for m, c, y in zip((layers, coeff, order, everywhere, walls, payoffs),
                                             (cfg.LAYER[0], cfg.RESULT, cfg.FACT, cfg.APPROX, cfg.MISS, cfg.ENERGY), ys)]

    # --- 0–5. the synthesis, row by row ----------------------------------------------------------------------------------------
    for k, r in enumerate(rows):
        if k:
            beat(scene, t, k)
        if k == 3:
            scene.play(FadeOut(VGroup(*rows[:3])), run_time=0.6)
        scene.play(FadeIn(r[0], scale=1.4), FadeIn(r[1], shift=RIGHT * 0.15), run_time=0.9)
        if k == 1:
            scene.play(Indicate(r[1], color=cfg.RESULT, scale_factor=1.06), run_time=0.8)
    play_in(scene, t, 6, Wait(), run_time=0.5)

    # --- 6. the spaceship again: layer by layer --------------------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.7)
    world = planet(VIEW.center, 0.5)
    ring = VIEW.ring(opacity=0.3)
    craft = ship_at(VIEW, 0.0, size=0.45)
    scene.play(FadeIn(world), Create(ring), FadeIn(craft), run_time=1.0)
    method = VGroup(txt("what we know", cfg.FONT["body"], cfg.LAYER[0]), txt("how it changes", cfg.FONT["body"], cfg.LAYER[1]),
                    txt("how that change changes", cfg.FONT["body"], cfg.LAYER[2]))
    method.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([3.6, 1.0, 0])
    ghosts = VGroup()
    for order in range(4):
        ghost = VIEW.ghost(order, color=cfg.LAYER[order], width=5)
        anims = [Create(ghost)] + ([FadeIn(method[order], shift=LEFT * 0.1)] if order < 3 else [])
        scene.play(*anims, run_time=1.0)
        scene.wait(0.35)
        ghosts.add(ghost)
    clock = ValueTracker(0.0)
    best = VIEW.live_ghost(Sn.orbit_order, clock.get_value, cfg.APPROX, 6)
    craft_live = diagram_ship(VIEW, clock.get_value, size=0.45)
    scene.remove(craft)
    scene.add(best, craft_live)
    scene.play(ghosts.animate.set_stroke(opacity=0.25), clock.animate(rate_func=linear).set_value(Sn.orbit_turn),
               run_time=3.6)
    best.clear_updaters()
    craft_live.freeze_pose()
    layer_by_layer = txt("layer by layer", cfg.FONT["section"], cfg.APPROX).next_to(method, DOWN, buff=0.6)
    play_in(scene, t, 7, FadeIn(layer_by_layer, shift=UP * 0.1), run_time=0.8)

    # --- 7. the closing sentence ------------------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    scene.play(FadeOut(VGroup(method, layer_by_layer)), run_time=0.5)
    not_all = VGroup(txt("Not unlimited knowledge", cfg.FONT["body"], cfg.WHITE),
                     txt("of the future, but", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.2)
    answer = result_label("how far the present", cfg.RESULT, cfg.FONT["section"])
    answer2 = result_label("can take us", cfg.RESULT, cfg.FONT["section"])
    words = VGroup(not_all, answer, answer2).arrange(DOWN, buff=0.45)
    fit_width(words, 6.4)
    words.move_to([3.6, 0.2, 0])
    scene.play(FadeIn(not_all, shift=UP * 0.1), run_time=0.9)
    scene.wait(1.0)
    scene.play(FadeIn(answer, shift=UP * 0.1), run_time=0.9)
    scene.play(FadeIn(answer2, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(best, color=cfg.APPROX, scale_factor=1.0)])
