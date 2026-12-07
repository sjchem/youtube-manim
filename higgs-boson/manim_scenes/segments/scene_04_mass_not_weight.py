"""Sequence 04 — mass is not weight. A bowling ball, and its "heaviness"
splits into two chips: weight (amber) and mass (coral). Weight: the same ball
on a textured Earth and on the Moon, each with an amber weight arrow whose
length is computed from g (the Moon's is about one sixth). Mass: both balls
get the same coral "mass" tag while the arrows dim. Inertia: an empty and a
loaded shopping cart get the same amber push; their motion is integrated live
from a = F/m (the loaded cart is four times as massive, so it creeps).
Newton's portrait and F = m a, with m growing as a shrinks for the same F.
Far out in space an astronaut kicks a floating ball: "weight = 0" is struck
out, but the ball only drifts slowly away, and "mass is still there".
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene04MassNotWeight(Scene):
    def construct(self) -> None:
        play_scene(self)


def moon_sprite(centre, radius: float) -> Group:
    globe = TexturedGlobe((0.0, 0.0, 0.0), radius, moon=True)
    stage = Stage()
    globe.place(stage, stage.rotation(), 1.0)
    result = Group(globe.image).move_to(np.asarray(centre, dtype=float))
    result.keep_in_frame = True
    return result


def play_scene(scene: Scene) -> None:
    t = start(scene, "04")

    # --- 0. Heaviness is two things ------------------------------------------------------------------------------
    ball = bowling_ball(1.0).move_to(UP * 0.6)
    scene.play(FadeIn(ball, shift=DOWN * 0.3), run_time=1.0)
    weight_chip = chip("weight", cfg.FORCE, cfg.FONT["body"]).move_to(LEFT * 3.2 + DOWN * 1.9)
    mass_chip = chip("mass", cfg.MATTER, cfg.FONT["body"]).move_to(RIGHT * 3.2 + DOWN * 1.9)
    links = VGroup(Line(ball.get_bottom() + LEFT * 0.3, weight_chip.get_top(), stroke_color=cfg.MUTED, stroke_width=3),
                   Line(ball.get_bottom() + RIGHT * 0.3, mass_chip.get_top(), stroke_color=cfg.MUTED, stroke_width=3))
    scene.play(Create(links), run_time=0.6)
    play_in(scene, t, 1, FadeIn(weight_chip, shift=DOWN * 0.2), FadeIn(mass_chip, shift=DOWN * 0.2), run_time=1.0)

    # --- 1. Weight: Earth versus the Moon -------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(VGroup(links, mass_chip)), FadeOut(ball), weight_chip.animate.move_to(UP * 3.4), run_time=0.8)
    earth = globe_sprite(LEFT * 3.6 + DOWN * 4.6, 3.0)
    moon = moon_sprite(RIGHT * 3.6 + DOWN * 4.9, 2.6)
    earth.keep_in_frame = moon.keep_in_frame = False   # horizons: cropped by the frame on purpose
    ball_e = bowling_ball(0.55).move_to(LEFT * 3.6 + DOWN * 1.05)
    ball_m = bowling_ball(0.55).move_to(RIGHT * 3.6 + DOWN * 1.75)
    names = VGroup(txt("Earth", cfg.FONT["label"], cfg.CYAN).move_to(LEFT * 6.0 + DOWN * 2.6),
                   txt("Moon", cfg.FONT["label"], cfg.MUTED).move_to(RIGHT * 6.1 + DOWN * 2.6))
    scene.play(FadeIn(earth, shift=UP * 0.4), FadeIn(moon, shift=UP * 0.4), FadeIn(names), run_time=1.2)
    scene.play(FadeIn(ball_e, shift=DOWN * 0.2), FadeIn(ball_m, shift=DOWN * 0.2), run_time=0.8)
    long = 2.6
    short = long * pm.moon_weight_fraction()
    arrow_e = VecArrow(ball_e.get_top() + UP * long + UP * 0.1, ball_e.get_top() + UP * 0.1, cfg.FORCE, width=0.14)
    arrow_m = VecArrow(ball_m.get_top() + UP * short + UP * 0.1, ball_m.get_top() + UP * 0.1, cfg.FORCE, width=0.14)
    scene.add(arrow_e, arrow_m)
    scene.play(arrow_e.grow_in(), arrow_m.grow_in(), run_time=1.2)
    sixth = chip(f"≈ 1/{fx(1 / pm.moon_weight_fraction())} the weight", cfg.FORCE, cfg.FONT["label"])
    sixth.move_to(RIGHT * 3.6 + UP * 1.3)
    play_in(scene, t, 2, FadeIn(sixth, shift=UP * 0.15), run_time=0.8)

    # --- 2. Mass is the same on the Moon -------------------------------------------------------------------------
    beat(scene, t, 2)
    same = [chip("mass", cfg.MATTER, cfg.FONT["label"]).next_to(b, RIGHT, buff=0.35) for b in (ball_e, ball_m)]
    scene.play(arrow_e.fade_to(0.25), arrow_m.fade_to(0.25), FadeOut(sixth), run_time=0.8)
    scene.play(LaggedStart(*[FadeIn(c, shift=LEFT * 0.2) for c in same], lag_ratio=0.3), run_time=1.0)
    unchanged = txt("unchanged", cfg.FONT["body"], cfg.MATTER).move_to(UP * 1.3)
    play_in(scene, t, 3, FadeIn(unchanged, scale=1.1), weight_chip.animate.set_opacity(0.4), run_time=1.0)

    # --- 3. Push two carts ---------------------------------------------------------------------------------------
    beat(scene, t, 3)
    for a in (arrow_e, arrow_m):
        a.clear_updaters()
    scene.play(FadeOut(Group(earth, moon, ball_e, ball_m, names, arrow_e, arrow_m, *same, unchanged, weight_chip)),
               run_time=0.8)
    clock = Knob(0.0)
    push = 1.0
    masses = (1.0, 4.0)
    lanes = (UP * 1.4, DOWN * 1.5)
    carts = [cart(load=0).scale(1.5).move_to(LEFT * 3.7 + lanes[0]), cart(load=6).scale(1.5).move_to(LEFT * 3.7 + lanes[1])]
    floor_lines = VGroup(*[Line([-7.0, c.get_bottom()[1], 0], [7.0, c.get_bottom()[1], 0], stroke_color=cfg.GRID,
                                stroke_width=4) for c in carts])
    starts = [c.get_center().copy() for c in carts]

    travel = {"T": 1.0, "k": 1.0}   # set when the push starts: the empty cart ends near the right edge

    def place(i: int) -> Callable:
        def go(m):
            a = pm.acceleration(push, masses[i])
            m.move_to(starts[i] + RIGHT * travel["k"] * 0.5 * a * min(clock.value, travel["T"]) ** 2)
        return go

    tags = VGroup(txt("empty", cfg.FONT["label"], cfg.WHITE).move_to(LEFT * 5.6 + lanes[0] + UP * 1.3),
                  txt("loaded", cfg.FONT["label"], cfg.MATTER).move_to(LEFT * 5.6 + lanes[1] + UP * 1.3))
    scene.play(Create(floor_lines), FadeIn(carts[0]), FadeIn(carts[1]), FadeIn(tags), run_time=1.0)
    arrows = [VecArrow(lambda c=c: c.get_left() + LEFT * 1.0 + DOWN * 0.1, lambda c=c: c.get_left() + DOWN * 0.1 + LEFT * 0.05,
                       cfg.FORCE, width=0.13) for c in carts]
    for a in arrows:
        a.alpha = 0.0
        scene.add(a)
    scene.play(*[a.fade_to(1.0) for a in arrows], run_time=0.5)
    travel["T"] = beat_time(scene, 4) - (float(scene.time) - t) - 0.2
    travel["k"] = (5.6 - starts[0][0]) / (0.5 * pm.acceleration(push, masses[0]) * travel["T"] ** 2)
    for i, c in enumerate(carts):
        c.add_updater(place(i))
    motor = VGroup()
    scene.add(motor)
    drive(motor, clock, 1.0)
    scene.wait(2.6)
    inertia = chip("inertia: resistance to a change in motion", cfg.MATTER, cfg.FONT["label"]).move_to(DOWN * 3.2)
    fit_width(inertia, 13.4)
    play_in(scene, t, 4, FadeIn(inertia, shift=UP * 0.15), run_time=0.9)

    # --- 4. Newton: F = m a -------------------------------------------------------------------------------------
    beat(scene, t, 4)
    motor.clear_updaters()
    for c in carts:
        c.clear_updaters()
    for a in arrows:
        a.clear_updaters()
    scene.play(FadeOut(VGroup(floor_lines, *carts, *arrows, tags, inertia)), run_time=0.7)
    scene.remove(motor)
    newton = portrait("newton", "Isaac Newton", 1687, height=4.2).move_to(LEFT * 4.2 + UP * 0.2)
    law = eq(["F", "=", "m", "a"], cfg.FONT["hero"])
    paint(law, {0: cfg.FORCE, 2: cfg.MATTER, 3: cfg.LEPTON})
    law.move_to(RIGHT * 2.6 + UP * 1.0)
    words_ = VGroup(txt("force", cfg.FONT["small"], cfg.FORCE), txt("mass", cfg.FONT["small"], cfg.MATTER),
                    txt("acceleration", cfg.FONT["small"], cfg.LEPTON))
    for w, part, side in zip(words_, (law[0], law[2], law[3]), (DOWN, UP, DOWN)):
        w.next_to(part, side, buff=0.6 if side is UP else 0.35)
    words_[2].align_to(law[3], LEFT)
    scene.play(FadeIn(newton, shift=UP * 0.2), run_time=1.0)
    scene.play(Write(law), run_time=1.2)
    scene.play(LaggedStart(*[FadeIn(w, shift=UP * 0.1) for w in words_], lag_ratio=0.3), run_time=1.0)
    cue(scene, t, beat_time(scene, 4) + 6.2)
    bigger = txt("same push: bigger mass, smaller change", cfg.FONT["label"], cfg.WHITE).move_to(RIGHT * 2.6 + DOWN * 1.9)
    fit_width(bigger, 8.6)
    scene.play(FadeIn(bigger), run_time=0.7)
    squeezed = law.copy()
    squeezed[2].scale(1.45)
    squeezed[3].scale(0.6)
    squeezed.arrange(RIGHT, buff=0.22).move_to(law)
    tags_after = words_.copy()
    for w, part, side in zip(tags_after, (squeezed[0], squeezed[2], squeezed[3]), (DOWN, UP, DOWN)):
        w.next_to(part, side, buff=0.6 if side is UP else 0.35)
    tags_after[2].align_to(squeezed[3], LEFT)
    for w in (tags_after[0], tags_after[2]):
        w.set_y(squeezed.get_bottom()[1] - 0.4 - w.height / 2)
    play_in(scene, t, 5, Transform(law, squeezed), Transform(words_, tags_after), run_time=1.6)

    # --- 5. Weightless, not massless -----------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(Group(newton, law, words_, bigger)), run_time=0.7)
    stars = Starfield(presence=0.0, drift=0.04, seed=cfg.SEED + 4)
    scene.add(stars)
    spaceman = astronaut(2.4).move_to(LEFT * 2.6 + DOWN * 0.2)
    floater = bowling_ball(0.55).move_to(LEFT * 0.9 + DOWN * 0.5)
    scene.play(stars.tween("presence", 0.7), FadeIn(spaceman), FadeIn(floater), run_time=1.0)
    zero = chip("weight = 0", cfg.FORCE, cfg.FONT["label"]).move_to(UP * 2.6 + LEFT * 2.6)
    scene.play(FadeIn(zero), run_time=0.6)
    scene.play(Create(strike(zero, cfg.RED)), run_time=0.5)
    cue(scene, t, beat_time(scene, 5) + 4.6)
    kick = Knob(0.0)
    s0, f0 = spaceman.get_center().copy(), floater.get_center().copy()
    spaceman.add_updater(lambda m: m.move_to(s0 + LEFT * 0.5 * kick.value))
    floater.add_updater(lambda m: m.move_to(f0 + RIGHT * 2.2 * kick.value).rotate(0.02))
    scene.play(kick.to(floater, 1.0, rate_func=linear), run_time=2.6)
    still = chip("mass is still there", cfg.MATTER, cfg.FONT["label"]).move_to(RIGHT * 3.4 + UP * 1.6)
    scene.play(FadeIn(still, shift=UP * 0.15), run_time=0.7)
    finish(scene, t, fill=lambda s: [kick.to(floater, 1.0 + 0.5 * s / 2.6, rate_func=linear)])
