"""Sequence 10 — the happiest thought. Einstein's portrait (1907) beside his
words, "the happiest thought of my life". A closed elevator hangs in its
shaft with a person standing on the floor; a short amber arrow shows the
floor pressing up on their feet. The cable snaps: the shaft's markers stream
upward faster and faster (free fall), the floor arrow vanishes, and the
person and a released apple float together. A small Earth inset keeps its
amber pull: gravity hasn't gone anywhere. The shaft becomes deep space with
still stars; the cabin drifts. Its engine fires (a chip reads 9.81 m/s²): the
stars stream downward, the floor arrow returns, and a released apple meets
the rising floor. Beside it an Earth-bound elevator drops its apple in the
same way, with a green "=" between them. Boxed: the equivalence principle.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene10HappiestThought(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "10")

    # --- 0. Einstein, 1907 ------------------------------------------------------------------------------
    einstein = portrait("einstein", "Albert Einstein", pm.HISTORY["happiest_thought"], height=3.5)
    einstein.move_to(LEFT * 4.4 + UP * 0.4)
    quote = quote_card(["the happiest thought", "of my life"], "Albert Einstein", width=6.4).move_to(RIGHT * 2.8 + UP * 0.4)
    scene.play(FadeIn(einstein, shift=RIGHT * 0.2), run_time=1.0)
    scene.play(FadeIn(quote, shift=UP * 0.2), run_time=1.0)
    play_in(scene, t, 1, Indicate(quote, color=cfg.WHITE, scale_factor=1.02), run_time=1.6)

    # --- 1. Inside a closed elevator: the floor pushes up --------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(einstein), FadeOut(quote), run_time=0.7)
    lift = elevator(4.0, 5.0)
    lift.shift(DOWN * 0.3 - lift.cabin.get_center())
    lift.cable.put_start_and_end_on(lift.cabin.get_top(), lift.cabin.get_top() + UP * 3.0)
    floor_y = lift.floor.get_y()
    rider = person(2.4).move_to([-0.7, floor_y + 1.22, 0])
    fruit = apple(0.22).move_to([0.75, floor_y + 1.3, 0])
    push = VecArrow([-1.45, floor_y + 0.05, 0], [-1.45, floor_y + 0.95, 0], cfg.FORCE, width=0.09, tip_len=0.26)
    offset, speed = Knob(0.0), Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    shaft = streaming(offset, (-3.4, 3.4), color=cfg.GRID)
    scene.play(FadeIn(shaft), FadeIn(lift), FadeIn(rider), FadeIn(fruit), run_time=1.0)
    play_in(scene, t, 2, push.grow_in(), run_time=0.8)

    # --- 2. Free fall: you float, the apple floats ----------------------------------------------------------
    beat(scene, t, 2)
    snap = glow_dot(lift.cable.get_center(), cfg.WARNING, 0.12)
    scene.play(FadeIn(snap, scale=2.0), run_time=0.3)
    drive(motor, speed, 3.0)
    drive(motor, offset, speed)
    falling = chip("falling", cfg.CYAN, cfg.FONT["body"]).move_to(RIGHT * 5.0 + UP * 2.8)
    scene.play(FadeOut(snap), lift.cable.animate.shift(UP * 3.0).set_opacity(0), push.fade_to(0.0), FadeIn(falling),
               run_time=0.9)
    retire(scene, push)
    scene.play(rider.animate.shift(UP * 0.4).rotate(0.08), fruit.animate.shift(UP * 0.6 + LEFT * 0.1), run_time=3.0,
               rate_func=smooth)
    inset_c = LEFT * 5.4 + DOWN * 2.2
    inset_earth = earth_globe(inset_c, 0.5)
    inset_pull = VecArrow(inset_c + UP * 1.7, inset_c + UP * 0.75, cfg.FORCE, width=0.08, tip_len=0.24)
    still = txt("gravity still here", cfg.FONT["tiny"], cfg.FORCE).next_to(inset_earth, RIGHT, buff=0.3)
    scene.play(FadeIn(inset_earth), inset_pull.grow_in(), FadeIn(still), run_time=1.0)
    scene.wait(3.0)
    play_in(scene, t, 3, rider.animate.shift(UP * 0.1).rotate(-0.04), fruit.animate.shift(RIGHT * 0.1 + UP * 0.08),
            run_time=3.0)

    # --- 3. Deep space; then the engines fire ----------------------------------------------------------------
    beat(scene, t, 3)
    motor.clear_updaters()
    shaft.clear_updaters()
    retire(scene, inset_pull)
    stars_k = Knob(0.0)
    stars = streaming(stars_k, (-6.6, -5.4, -4.4, 4.4, 5.4, 6.6), spacing=1.4, dots=True, seed=3)
    space = chip("deep space", cfg.CYAN, cfg.FONT["body"]).move_to(RIGHT * 5.0 + UP * 2.8)
    scene.play(FadeOut(shaft), FadeIn(stars), FadeOut(Group(inset_earth, still)), fade_through(falling, space),
               run_time=1.0)
    scene.play(rider.animate.shift(DOWN * 0.1).rotate(-0.05), fruit.animate.shift(DOWN * 0.08), run_time=3.0)
    bottom = lift.cabin.get_bottom()
    flame = VGroup(Polygon(bottom + LEFT * 0.6, bottom + RIGHT * 0.6, bottom + DOWN * 1.1, stroke_width=0,
                           fill_color=cfg.AMBER, fill_opacity=1),
                   Polygon(bottom + LEFT * 0.28, bottom + RIGHT * 0.28, bottom + DOWN * 0.6, stroke_width=0,
                           fill_color=cfg.WHITE, fill_opacity=1))
    thrust = chip(f"{fx(pm.G_EARTH, 2)} m/s²", cfg.AMBER, cfg.FONT["body"]).move_to(RIGHT * 5.0 + UP * 2.8)
    rate = Knob(0.0)
    drive(motor, rate, -2.2)
    drive(motor, stars_k, rate)
    scene.play(GrowFromEdge(flame, UP), fade_through(space, thrust),
               rider.animate.rotate(-0.0).move_to([-0.7, floor_y + 1.22, 0]), run_time=1.0)
    push2 = VecArrow([-1.45, floor_y + 0.05, 0], [-1.45, floor_y + 0.95, 0], cfg.FORCE, width=0.09, tip_len=0.26)
    play_in(scene, t, 4, push2.grow_in(), run_time=0.8)

    # --- 4. The floor rushes up to the apple: just like Earth ------------------------------------------------
    beat(scene, t, 4)
    scene.play(fruit.animate(rate_func=rate_functions.ease_in_quad).move_to([0.75, floor_y + 0.24, 0]), run_time=1.1)
    ship_group = VGroup(lift.box, rider, fruit, flame)
    scene.play(ship_group.animate.shift(LEFT * 3.0), push2.fade_to(0.0), FadeOut(thrust), run_time=0.8)
    retire(scene, push2)
    earth_lift = elevator(4.0, 5.0)
    earth_lift.shift(RIGHT * 3.4 + DOWN * 0.3 - earth_lift.cabin.get_center())
    earth_lift.cable.put_start_and_end_on(earth_lift.cabin.get_top(), earth_lift.cabin.get_top() + UP * 3.0)
    e_floor = earth_lift.floor.get_y()
    ground = Rectangle(width=4.6, height=0.4, stroke_width=0, fill_color=cfg.EARTH_GREEN, fill_opacity=0.8).move_to(
        [3.4, earth_lift.cabin.get_bottom()[1] - 0.25, 0])
    rider2 = person(2.4).move_to([2.7, e_floor + 1.22, 0])
    fruit2 = apple(0.22).move_to([4.15, e_floor + 1.3, 0])
    scene.play(FadeIn(earth_lift), FadeIn(ground), FadeIn(rider2), FadeIn(fruit2), run_time=0.8)
    scene.play(fruit2.animate(rate_func=rate_functions.ease_in_quad).move_to([4.15, e_floor + 0.24, 0]), run_time=1.1)
    same = eq("=", 100, cfg.GREEN).move_to(RIGHT * 0.2 + DOWN * 0.1)
    labels = VGroup(txt("rocket", cfg.FONT["small"], cfg.AMBER).move_to(LEFT * 2.6 + UP * 3.1),
                    txt("on Earth", cfg.FONT["small"], cfg.EARTH_GREEN).move_to(RIGHT * 3.4 + UP * 3.1))
    play_in(scene, t, 5, FadeIn(same, scale=1.3), FadeIn(labels), run_time=0.8)

    # --- 5. The equivalence principle ------------------------------------------------------------------------
    beat(scene, t, 5)
    stars.clear_updaters()
    motor.clear_updaters()
    scene.play(FadeOut(VGroup(ship_group, earth_lift, ground, rider2, fruit2, stars, labels)), same.animate.set_opacity(0),
               run_time=0.8)
    principle = boxed(txt("the equivalence principle", cfg.FONT["section"], cfg.GOLD)).move_to(UP * 1.2)
    meaning = VGroup(txt("gravity", cfg.FONT["section"], cfg.SPACETIME), eq(r"\equiv", cfg.FONT["title"], cfg.WHITE),
                     txt("acceleration", cfg.FONT["section"], cfg.AMBER)).arrange(RIGHT, buff=0.45).move_to(DOWN * 0.6)
    local = txt("in a small enough lab", cfg.FONT["small"], cfg.MUTED).next_to(meaning, DOWN, buff=0.35)
    scene.play(FadeIn(meaning, shift=UP * 0.15), FadeIn(local), run_time=1.0)
    scene.play(FadeIn(principle, scale=1.04), run_time=1.0)
    finish(scene, t, fill=lambda s: [Indicate(principle.body, color=cfg.WHITE, scale_factor=1.02, run_time=s)])
