"""Scene 01 — A reaction you can't run cleanly. A projected 3D block of
graphite burns in a starved flame (``flame_stage``): oxygen molecules drift
in from both sides, and carbon monoxide (grey–coral) and carbon dioxide
(coral–grey–coral) molecules rise out of the flame together, tumbling
(``FLAME_MIX``: an illustrative mixture, labelled). Chips name the wanted
product (CO) and the unwanted one (CO₂): "a mixture". The central question
appears in gold beside the dimmed flame. Then the surprise on its own
screen: two measurable burns, C + O₂ → CO₂ and CO + ½O₂ → CO₂, a minus sign,
and the wanted C + ½O₂ → CO with a question mark. Then the energy building
(``EnergyMap``): three glowing floors (C + O₂, CO + ½O₂, CO₂) in a frame;
a rose route drops straight to CO₂ while a cyan route stops at CO first;
"same drop". Title card: The Hidden Energy Map — Enthalpy · Calorimetry ·
Hess's Law, Visual Chemistry · Thermodynamics · Part 2, Data Alchemist.
"""

from manim_scenes.lesson_flow import *

C = pm.CARBON


class Scene01Puzzle(Scene):
    def construct(self) -> None:
        play_scene(self)


def carbon_map(at, zoom: float = 1.3, yaw: float = 0.45, pitch: float = 0.3, frame: bool = True):
    """The three floors of the carbon puzzle (labels only, no values)."""
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=20)
    scale = 3.5 / -C.burn_graphite
    names = (r"\mathrm{C+O_2}", r"\mathrm{CO+\tfrac12 O_2}", r"\mathrm{CO_2}")
    floors = [(name, value, cfg.ENTHALPY) for name, (_, value) in zip(names, C.floors)]
    energy = EnergyMap(stage, floors, scale=scale, base=1.75, frame=frame, tag_offset=(-1.35, 0.0, 0))
    return stage, energy


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "01")

    # --- 0. burn carbon in a little oxygen ------------------------------------------------------------------------
    stage, flame = flame_stage(at=[-3.4, -0.5, 0], zoom=1.4, yaw=0.3, pitch=0.25)
    show(scene, stage, 1.2)
    want = VGroup(chem("C + O_2", cfg.FONT["section"]), txt("a little oxygen", cfg.FONT["small"], cfg.MUTED))
    want.arrange(DOWN, buff=0.25).move_to([4.2, 2.1, 0])
    goal = VGroup(txt("want:", cfg.FONT["body"], cfg.WHITE), chem("CO", cfg.FONT["section"], cfg.GREEN)).arrange(RIGHT, buff=0.3)
    goal.move_to([4.2, 0.4, 0])
    scene.play(FadeIn(want, shift=DOWN * 0.1), *stage.turn(yaw=0.42), run_time=1.2)
    scene.wait(1.6)
    play_in(scene, t, 1, FadeIn(goal, shift=UP * 0.1), run_time=0.7)

    # --- 1. the flame makes a mixture ---------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(want), run_time=0.35)
    scene.play(goal.animate.move_to([4.2, 2.3, 0]), run_time=0.5)
    also = VGroup(txt("also:", cfg.FONT["body"], cfg.WHITE), chem("CO_2", cfg.FONT["section"], cfg.RED)).arrange(RIGHT, buff=0.3)
    also.move_to([4.2, 1.1, 0])
    scene.play(FadeIn(also, shift=UP * 0.1), run_time=0.6)
    scene.wait(2.4)
    mix = result_label("a mixture", cfg.GOLD, cfg.FONT["title"]).move_to([4.2, -0.5, 0])
    illus = note("illustrative mixture", cfg.MUTED).move_to([4.2, -1.55, 0])
    scene.play(FadeIn(mix, shift=UP * 0.1), FadeIn(illus), run_time=0.8)
    play_in(scene, t, 2, *stage.turn(yaw=0.55, pitch=0.3), run_time=2.0)

    # --- 2. the question -----------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(goal), FadeOut(also), FadeOut(mix), FadeOut(illus), run_time=0.5)
    therm = chip("thermometer: the mixture only", cfg.MUTED, cfg.FONT["small"]).move_to([3.9, 2.4, 0])
    scene.play(FadeIn(therm, shift=DOWN * 0.1), run_time=0.6)
    scene.wait(2.6)
    scene.play(FadeOut(therm), stage.glide([-4.9, -0.9, 0]), stage.zoom_to(0.95), run_time=1.0)
    q1 = result_label("How do you measure the heat", cfg.GOLD, cfg.FONT["section"])
    q2 = result_label("of a reaction you can't run cleanly?", cfg.GOLD, cfg.FONT["section"])
    question = VGroup(q1, q2).arrange(DOWN, buff=0.3).move_to([2.6, 0.4, 0])
    fit_width(question, 9.4)
    scene.play(FadeIn(q1, shift=DOWN * 0.1), run_time=0.8)
    play_in(scene, t, 3, FadeIn(q2, shift=DOWN * 0.1), run_time=0.8)

    # --- 3. the surprise: two other reactions --------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, stage, 0.6, FadeOut(question))
    one = VGroup(chem("C + O_2 -> CO_2", cfg.FONT["section"]), check_mark(0.3)).arrange(RIGHT, buff=0.5)
    two = VGroup(chem("CO + \\tfrac12 O_2 -> CO_2", cfg.FONT["section"]), check_mark(0.3)).arrange(RIGHT, buff=0.5)
    minus = eq("-", cfg.FONT["hero"], cfg.ENTHALPY)
    rule = Line(LEFT * 3.6, RIGHT * 3.6, stroke_color=cfg.MUTED, stroke_width=3)
    target = VGroup(chem("C + \\tfrac12 O_2 -> CO", cfg.FONT["section"], cfg.GREEN), txt("?", cfg.FONT["title"], cfg.GOLD))
    target.arrange(RIGHT, buff=0.5)
    sheet = VGroup(one, two, rule, target).arrange(DOWN, buff=0.45).move_to([0.4, 0.1, 0])
    minus.next_to(two, LEFT, buff=0.6)
    measured = txt("measurable", cfg.FONT["small"], cfg.GREEN).next_to(VGroup(one, two), RIGHT, buff=0.5)
    scene.play(FadeIn(one, shift=UP * 0.1), run_time=0.6)
    scene.play(FadeIn(two, shift=UP * 0.1), FadeIn(measured), run_time=0.6)
    scene.wait(1.2)
    scene.play(FadeIn(minus, scale=1.2), Create(rule), run_time=0.6)
    play_in(scene, t, 4, FadeIn(target, shift=UP * 0.1), run_time=0.7)

    # --- 4. the energy building ------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    stage2, energy = carbon_map([-2.1, 0.15, 0])
    show(scene, stage2, 1.2)
    floors = VGroup(txt("every substance", cfg.FONT["body"], cfg.ENTHALPY),
                    txt("sits on a floor", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.2).move_to([5.0, 2.5, 0])
    scene.play(FadeIn(floors, shift=DOWN * 0.1), *stage2.turn(yaw=0.62), run_time=1.6)
    trip = VGroup(txt("every reaction", cfg.FONT["body"], cfg.GOLD),
                  txt("is a trip", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.2).move_to([5.0, 0.9, 0])
    play_in(scene, t, 5, FadeIn(trip, shift=DOWN * 0.1), run_time=0.7)

    # --- 5. two staircases, the same drop -----------------------------------------------------------------------------------
    beat(scene, t, 5)
    direct = energy.route([(-1.0, 0.0), (-1.0, C.burn_graphite)], cfg.ENTHALPY)
    via = energy.route([(0.9, 0.0), (0.9, C.missing), (1.6, C.missing), (1.6, C.burn_graphite)], cfg.CYAN)
    scene.play(direct.progress.to(stage2, 1.0, rate_func=smooth), run_time=2.4)
    scene.play(via.progress.to(stage2, 1.0, rate_func=linear), run_time=3.4)
    same = result_label("same drop", cfg.GOLD, cfg.FONT["section"]).move_to([5.0, -0.6, 0])
    play_in(scene, t, 6, FadeIn(same, shift=UP * 0.1), *stage2.turn(yaw=0.78), run_time=1.0)

    # --- 6. title card -----------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    hide(scene, stage2, 0.5, FadeOut(floors), FadeOut(trip), FadeOut(same))
    card = title_card(cfg.PROJECT_TITLE, cfg.VIDEO_SUBTITLE).move_to([0, 0.5, 0])
    series = txt(f"{cfg.SERIES_LABEL} · {cfg.PROJECT_PART}", cfg.FONT["body"], cfg.WHITE).move_to([0, -1.55, 0])
    brand = txt(cfg.CHANNEL, cfg.FONT["small"], cfg.MUTED).move_to([0, -2.4, 0])
    scene.play(FadeIn(card, scale=1.04), run_time=1.0)
    scene.play(FadeIn(series, shift=UP * 0.1), FadeIn(brand), run_time=0.7)
    finish(scene, t, fill=lambda left: [card.animate(rate_func=there_and_back).scale(1.02)])
