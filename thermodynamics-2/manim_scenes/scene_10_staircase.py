"""Scene 10 — Hess's law: the energy staircase. A projected 3D building:
six translucent floors (ground to fifth, ``BUILDING``) inside corner posts,
turning slowly. "Start" on the ground floor, "finish" on the third. The lift
(cyan) rises straight up three floors; the detour (gold) climbs to the fifth
and walks down two. Predict which changed your height more — a 2-second
ring. Both: +3 (chips, from ``BUILDING.change``), though one walked 3 floors
and the other 7 (``BUILDING.walked``). "Height depends only on start and
finish" → "enthalpy is a state function: ΔH depends only on the endpoints".
On a clean screen: Hess's law, "a reaction = a sum of steps → ΔH = the sum
of their ΔH", with ΔH = ΔH₁ + ΔH₂ + ⋯ boxed in rose.
"""

from manim_scenes.lesson_flow import *

B = pm.BUILDING
NAMES = ("ground", "1st", "2nd", "3rd", "4th", "5th")


class Scene10Staircase(Scene):
    def construct(self) -> None:
        play_scene(self)


def building(at):
    stage = Stage(at=at, zoom=1.05, yaw=0.5, pitch=0.28, distance=20, spin=0.04)
    floors = []
    for k in range(B.floors):
        color = cfg.GREEN if k == B.start else cfg.GOLD if k == B.finish else cfg.MUTED
        floors.append((rf"\text{{{NAMES[k]}}}", float(k), color))
    energy = EnergyMap(stage, floors, scale=0.88, base=-2.1, half_width=2.0, half_depth=1.2, frame=True,
                       tag_offset=(-0.95, 0.0, 0))
    return stage, energy


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "10", "Hess's law: the energy staircase")

    # --- 0. a reaction we can't measure ------------------------------------------------------------------------------------
    q = VGroup(txt("a reaction we", cfg.FONT["section"], cfg.WHITE),
               txt("can't measure directly?", cfg.FONT["section"], cfg.GOLD)).arrange(DOWN, buff=0.3).move_to([0, 0.4, 0])
    scene.play(FadeIn(q, shift=UP * 0.1), run_time=0.8)
    scene.wait(3.4)
    scene.play(FadeOut(q), run_time=0.4)
    stage, energy = building([-2.1, 0.1, 0])
    show(scene, stage, 1.2)
    play_in(scene, t, 1, *stage.turn(yaw=0.58), run_time=0.8)

    # --- 1. start → finish: the lift -------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    lift = energy.route([(-0.7, B.lift[0]), (-0.7, B.lift[1])], cfg.CYAN)
    lift_tag = chip("lift", cfg.CYAN, cfg.FONT["body"]).move_to([4.6, 2.4, 0])
    scene.play(FadeIn(lift_tag), lift.progress.to(stage, 1.0, rate_func=smooth), run_time=2.4)
    play_in(scene, t, 2, Wait(), run_time=0.3)

    # --- 2. the detour; predict ----------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    pts = [(0.6, B.detour[0]), (0.6, B.detour[1]), (1.3, B.detour[1]), (1.3, B.detour[2])]
    detour = energy.route(pts, cfg.GOLD)
    detour_tag = chip("detour", cfg.GOLD, cfg.FONT["body"]).move_to([4.6, 1.2, 0])
    scene.play(FadeIn(detour_tag), detour.progress.to(stage, 1.0, rate_func=linear), run_time=3.2)
    which = VGroup(txt("which changed", cfg.FONT["body"], cfg.WHITE),
                   txt("your height more?", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.2).move_to([4.6, -0.2, 0])
    scene.play(FadeIn(which, shift=UP * 0.1), run_time=0.5)
    countdown(scene, [4.6, -1.5, 0], 2)

    # --- 3. neither: both +3 -------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(which), run_time=0.35)
    up = [eq(rf"+{B.change(r)}", cfg.FONT["title"], c).next_to(tag, RIGHT, buff=0.4)
          for r, c, tag in ((B.lift, cfg.CYAN, lift_tag), (B.detour, cfg.GOLD, detour_tag))]
    scene.play(*[FadeIn(u, shift=LEFT * 0.1) for u in up], run_time=0.7)
    walked = VGroup(txt("walked", cfg.FONT["body"], cfg.MUTED),
                    eq(rf"{B.walked(B.lift)}\ \text{{vs}}\ {B.walked(B.detour)}", cfg.FONT["section"], cfg.WHITE))
    walked.arrange(RIGHT, buff=0.35).move_to([4.6, -0.2, 0])
    scene.play(FadeIn(walked, shift=UP * 0.1), run_time=0.6)
    scene.wait(1.0)
    only = VGroup(txt("height: only start", cfg.FONT["body"], cfg.GREEN), txt("and finish", cfg.FONT["body"], cfg.GREEN))
    only.arrange(DOWN, buff=0.2).move_to([4.6, -1.8, 0])
    play_in(scene, t, 4, FadeIn(only, shift=UP * 0.1), run_time=0.6)

    # --- 4. enthalpy is a state function ---------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(walked), FadeOut(only), FadeOut(lift_tag), FadeOut(detour_tag), *[FadeOut(u) for u in up], run_time=0.4)
    state = VGroup(txt("enthalpy:", cfg.FONT["body"], cfg.ENTHALPY), txt("a state function", cfg.FONT["section"], cfg.ENTHALPY))
    state.arrange(DOWN, buff=0.25).move_to([4.6, 1.6, 0])
    scene.play(FadeIn(state, shift=UP * 0.1), *stage.turn(yaw=0.72), run_time=1.0)
    scene.wait(1.0)
    ends = VGroup(eq(r"\Delta H", cfg.FONT["title"], cfg.ENTHALPY), txt("depends only on the", cfg.FONT["body"], cfg.WHITE),
                  txt("start and end states", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.2).move_to([4.6, -1.0, 0])
    scene.play(FadeIn(ends, shift=UP * 0.1), run_time=0.7)
    scene.wait(1.6)
    never = txt("never on the route", cfg.FONT["body"], cfg.GOLD).move_to([4.6, -2.9, 0])
    play_in(scene, t, 5, FadeIn(never, shift=UP * 0.1), run_time=0.6)

    # --- 5. Hess's law ---------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, stage, 0.5, FadeOut(state), FadeOut(ends), FadeOut(never))
    name = result_label("Hess's law", cfg.ENTHALPY, cfg.FONT["title"]).move_to([0, 2.5, 0])
    scene.play(FadeIn(name, shift=DOWN * 0.1), run_time=0.6)
    words_ = VGroup(txt("a reaction = a sum of steps", cfg.FONT["section"], cfg.WHITE),
                    txt("its ΔH = the sum of theirs", cfg.FONT["section"], cfg.WHITE)).arrange(DOWN, buff=0.35).move_to([0, 0.7, 0])
    scene.play(FadeIn(words_[0], shift=UP * 0.1), run_time=0.6)
    scene.wait(0.8)
    scene.play(FadeIn(words_[1], shift=UP * 0.1), run_time=0.6)
    law = boxed(paint(eq([r"\Delta H", "=", r"\Delta H_1", "+", r"\Delta H_2", "+", r"\cdots"], cfg.FONT["hero"]),
                      {0: cfg.ENTHALPY, 2: cfg.ENTHALPY, 4: cfg.ENTHALPY}), cfg.ENTHALPY).move_to([0, -1.7, 0])
    scene.play(FadeIn(law, scale=1.05), run_time=0.8)
    finish(scene, t, fill=lambda left: [Indicate(law, color=cfg.WHITE, scale_factor=1.02)])
