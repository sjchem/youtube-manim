"""Scene 01 — A spaceship in the dark. Stars, a lit planet and a faint orbit
ring; a larger, shaded 3D spacecraft with a silver hull, glass canopy,
swept wings and twin blue engines banks around the orbit, leaving a short
trail. Its nose follows the orbit tangent. A red
"SENSORS OFFLINE" chip flashes and the sky, the planet and the ring fade to
black: only the ship, frozen at the blackout instant (the orbit's t = 0
point, as in ``taylor_models.ORBIT``), stays bright. Four reading chips
stack up beside it in the layer colours (where it was, how fast, how the
velocity was changing, how that change was changing). The screen clears for
the central question, "How much of the future is hidden inside a single
instant?". A small complex plane with an arrow making a quarter turn recalls
the complex-numbers master class, then the title card, then a five-step
road map (motion → curves → calculator → bridges → AI).
"""

from manim_scenes.lesson_flow import *
from manim_scenes.hero_ship import HeroShip

O = pm.ORBIT
VIEW = OrbitView([0.0, -0.25, 0.0], 2.45)


class Scene01Hook(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "01")
    clock = ValueTracker(-4.2)
    stars = star_field()
    world = planet(VIEW.center, 0.62)
    ring = VIEW.ring(opacity=0.35)
    craft = HeroShip(VIEW, clock.get_value)
    trail = live(VMobject(), lambda: VMobject(stroke_color=cfg.TRUE, stroke_width=4, stroke_opacity=0.45).set_points_as_corners(
        [VIEW.at(s) for s in np.linspace(clock.get_value() - 0.9, clock.get_value(), 30)]))

    # --- 0. the ship circles; the sensors die --------------------------------------------------------------------------
    scene.play(FadeIn(stars), FadeIn(world), Create(ring), run_time=1.4)
    scene.add(trail, craft)
    scene.play(clock.animate(rate_func=linear).set_value(-0.9), run_time=4.6)
    scene.play(clock.animate(rate_func=lambda a: smooth(a)).set_value(0.0), run_time=1.6)
    craft.freeze_pose()
    trail.clear_updaters()
    alarm = chip("SENSORS OFFLINE", cfg.MISS, cfg.FONT["body"]).move_to([0, 3.0, 0])
    dark = Rectangle(width=17.8, height=10.2, stroke_width=0, fill_color="#01060C", fill_opacity=0)
    scene.add(dark)
    scene.bring_to_front(craft)
    play_in(scene, t, 1, dark.animate.set_fill(opacity=0.88), FadeOut(trail), FadeIn(alarm, scale=1.1), run_time=1.4)

    # --- 1. four readings from the last instant ------------------------------------------------------------------------
    beat(scene, t, 1)
    instant = glow_dot(VIEW.at(0), cfg.ANCHOR, 0.08).set_z_index(-1)
    scene.play(FadeOut(alarm), FadeIn(instant), run_time=0.6)
    readings = ["where you were", "how fast you were moving", "how velocity was changing",
                "how that change was changing"]
    chips = VGroup(*[chip(text, color, cfg.FONT["label"]) for text, color in zip(readings, cfg.LAYER)])
    chips.arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to([-3.2, 0.2, 0])
    for c in chips:
        play_in(scene, t, 2, FadeIn(c, shift=RIGHT * 0.15), run_time=0.9)
        scene.wait(0.75)

    # --- 2. the central question ---------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.7)
    question = VGroup(txt("How much of the future", cfg.FONT["title"], cfg.WHITE),
                      txt("is hidden inside", cfg.FONT["title"], cfg.WHITE),
                      txt("a single instant?", cfg.FONT["title"], cfg.ANCHOR)).arrange(DOWN, buff=0.3)
    question.move_to([0, 0.3, 0])
    for line in question:
        scene.play(FadeIn(line, shift=UP * 0.12), run_time=0.8)
    play_in(scene, t, 3, Indicate(question[2], color=cfg.ANCHOR, scale_factor=1.04), run_time=1.2)

    # --- 3. the bridge from complex numbers, then the title -------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(question), run_time=0.6)
    c = np.array([0.0, 0.3, 0.0])
    axes = VGroup(Line(c + LEFT * 2.2, c + RIGHT * 2.2, stroke_color=mu.mix(cfg.REAL, cfg.MUTED, 0.45), stroke_width=3),
                  Line(c + DOWN * 2.0, c + UP * 2.0, stroke_color=mu.mix(cfg.IMAG, cfg.MUTED, 0.45), stroke_width=3))
    turn = ValueTracker(0.45)
    arrow = VecArrow(c, lambda: c + 1.7 * np.array([np.cos(turn.get_value()), np.sin(turn.get_value()), 0]), cfg.ZVEC)
    recall = txt("last time: complex numbers", cfg.FONT["small"], cfg.MUTED).move_to([0, -2.5, 0])
    scene.play(FadeIn(axes), FadeIn(recall), run_time=0.7)
    scene.add(arrow)
    scene.play(arrow.grow_in(), run_time=0.6)
    scene.play(turn.animate.set_value(0.45 + PI / 2), run_time=1.6)
    arrow.clear_updaters()
    scene.play(FadeOut(VGroup(axes, arrow, recall)), run_time=0.6)
    card = title_card(cfg.PROJECT_TITLE, cfg.VIDEO_SUBTITLE).move_to([0, 0.6, 0])
    play_in(scene, t, 4, FadeIn(card, scale=1.04), run_time=1.3)

    # --- 4. the road map -----------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    steps = ["motion", "curves", "calculator", "bridges", "AI"]
    colors = [cfg.LAYER[0], cfg.LAYER[1], cfg.APPROX, cfg.ENERGY, cfg.LOSS]
    road = VGroup()
    for k, (name, color) in enumerate(zip(steps, colors)):
        road.add(chip(name, color, cfg.FONT["small"]))
        if k < len(steps) - 1:
            road.add(txt("→", cfg.FONT["small"], cfg.MUTED))
    road.arrange(RIGHT, buff=0.22)
    fit_width(road, 13.6)
    road.move_to([0, -2.3, 0])
    scene.play(card.animate.shift(UP * 0.5), run_time=0.6)
    scene.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.1) for m in road], lag_ratio=0.3), run_time=2.6)
    finish(scene, t, fill=lambda s: [Indicate(road[0], color=cfg.LAYER[0], scale_factor=1.1)])
