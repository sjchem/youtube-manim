"""Scene 05 — Building the Daniell cell. The projected 3D cell (``cell_stage``)
is assembled one piece at a time while the camera drifts: the left beaker of
pale zinc-sulfate solution with grey Zn²⁺ ions and a zinc strip ("zinc half
cell"), then the right beaker of blue copper-sulfate solution with blue Cu²⁺
ions and a copper strip ("copper half cell"). Tags name the electrode (a
metal strip) and the electrolyte (the solution with mobile ions). The wire is
drawn with an open switch and a dark bulb; the salt bridge (a U-tube with
purple nitrate and green potassium ions) drops into both solutions. "Predict:
which way will electrons flow?" with a 3-second countdown. The switch closes:
gold electrons flow along the wire from zinc to copper, a gold "e⁻" arrow
points zinc → copper, the bulb lights, and zinc ions start leaving the zinc
while copper ions plate onto the copper (``pm.RUN``). Names: "Daniell cell ·
1836" and "galvanic (voltaic) cell: spontaneous reaction → electricity",
with a small telegraph key icon.
"""

from manim_scenes.lesson_flow import *


class Scene05Daniell(Scene):
    def construct(self) -> None:
        play_scene(self)


def telegraph_icon(at) -> VGroup:
    """A Morse key: a wooden base, a brass lever and a knob."""
    base = RoundedRectangle(width=2.0, height=0.32, corner_radius=0.08, stroke_width=0, fill_color="#8A5A36",
                            fill_opacity=1)
    post = Rectangle(width=0.16, height=0.38, stroke_width=0, fill_color=cfg.GOLD, fill_opacity=1).next_to(base, UP, buff=0)
    post.shift(LEFT * 0.55)
    lever = Line(post.get_top() + LEFT * 0.2, post.get_top() + RIGHT * 1.25 + UP * 0.12, stroke_color=cfg.GOLD,
                 stroke_width=8)
    knob = Circle(radius=0.17, stroke_width=0, fill_color="#2B2B2B", fill_opacity=1).move_to(lever.get_end() + UP * 0.12)
    return VGroup(base, post, lever, knob).move_to(at)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "05", "Forcing electrons to take a detour")

    # --- 0. the zinc half cell -----------------------------------------------------------------------------------------
    stage, ns = cell_stage(at=[-0.2, -0.35, 0], zoom=1.12, yaw=0.18, pitch=0.24, bulb_height=1.48)
    for body in (ns.right.back, ns.right.front, ns.copper, ns.cu_ions, *ns.wire, ns.lever, *ns.contacts):
        body.presence = 0.0
    ns.bulb_show.value = 0.0
    ns.bridge_show.value = 0.0
    for body in (ns.left.back, ns.left.front, ns.zinc, ns.zn_ions):
        body.presence = 0.0
    show(scene, stage, 0.3)
    scene.play(*stage_fade(stage, [ns.left.back, ns.left.front], 1.0), *stage.turn(yaw=0.1), run_time=0.9)
    scene.play(stage.fade(ns.zn_ions, 1.0), stage.fade(ns.zinc, 1.0), run_time=0.9)
    zn_name = ns.label(lines("zinc", "half cell", color=cfg.ZINC, size=cfg.FONT["small"]), [ns.zn_x - CELL.radius, -0.9, 0.0],
                       LEFT * 1.0)
    play_in(scene, t, 1, stage.fade(zn_name, 1.0), run_time=0.6)

    # --- 1. the copper half cell -----------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(*stage_fade(stage, [ns.right.back, ns.right.front], 1.0), run_time=0.9)
    scene.play(stage.fade(ns.cu_ions, 1.0), stage.fade(ns.copper, 1.0), run_time=0.9)
    cu_name = ns.label(lines("copper", "half cell", color=cfg.COPPER, size=cfg.FONT["small"]), [ns.cu_x + CELL.radius, -0.9, 0.0],
                       RIGHT * 1.0)
    play_in(scene, t, 2, stage.fade(cu_name, 1.0), run_time=0.6)

    # --- 2. electrode and electrolyte ------------------------------------------------------------------------------------
    beat(scene, t, 2)
    electrode = ns.label(txt("electrode", cfg.FONT["small"], cfg.WHITE), ns.zn_top, UP * 0.4 + LEFT * 0.2)
    electrolyte = ns.label(lines("electrolyte:", "mobile ions", color=cfg.LIQUID_ZN, size=cfg.FONT["tiny"]),
                           [0.0, -0.65, 0.0])
    scene.play(stage.fade(electrode, 1.0), Flash(stage.screen_point(ns.zn_top), color=cfg.ZINC, flash_radius=0.45),
               run_time=0.8)
    scene.wait(1.6)
    play_in(scene, t, 3, stage.fade(electrolyte, 1.0), run_time=0.8)

    # --- 3. wire, bulb, salt bridge ---------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(stage.fade(electrode, 0.0), stage.fade(electrolyte, 0.0), run_time=0.4)
    ns.switch.value = 0.0
    scene.play(*stage_fade(stage, [*ns.wire, ns.lever, *ns.contacts], 1.0), *stage.turn(yaw=0.14, pitch=0.26),
               run_time=1.2)
    scene.play(ns.bulb_show.to(stage, 1.0), run_time=0.7)
    ns.lift.value = 1.0
    bridge_name = ns.label(txt("salt bridge", cfg.FONT["small"], cfg.BRIDGE), [0.0, 1.1, 0.45], UP * 0.45)
    scene.play(ns.bridge_show.to(stage, 1.0), run_time=0.5)
    play_in(scene, t, 4, ns.lift.to(stage, 0.0, rate_func=smooth), stage.fade(bridge_name, 1.0), run_time=1.3)

    # --- 4. predict the direction ------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    ask = lines("Which way will", "electrons flow?", color=cfg.GOLD, size=cfg.FONT["body"]).move_to([-4.4, 3.15, 0])
    scene.play(FadeIn(ask, shift=DOWN * 0.1), stage.fade(bridge_name, 0.0), run_time=0.7)
    countdown(scene, [6.4, 2.6, 0], 3)
    beat(scene, t, 5)

    # --- 5. close the switch: zinc → copper, the bulb lights -------------------------------------------------------------
    scene.play(FadeOut(ask), ns.switch.to(stage, 1.0, rate_func=rush_into), run_time=0.6)
    ns.rate, ns.running = 0.05, True
    scene.play(ns.current.to(stage, 1.0), run_time=0.9)
    arrow = Vector([-2.25, 2.45, -0.1], [-0.75, 2.45, -0.1], cfg.ELECTRON, width=0.1, tip=0.32)
    arrow.presence = 0.0
    stage.add_overlay(arrow)
    e_tag = ns.label(eq(r"e^-", cfg.FONT["section"], cfg.ELECTRON), [-1.5, 2.45, -0.1], UP * 0.45)
    zn_flow = ns.label(txt("Zn loses e⁻", cfg.FONT["small"], cfg.OXIDATION), [ns.zn_x, 0.9, 0], UP * 0.35 + LEFT * 2.45)
    cu_flow = ns.label(txt("Cu²⁺ gains e⁻", cfg.FONT["small"], cfg.REDUCTION), [ns.cu_x, 0.9, 0], UP * 0.35 + RIGHT * 2.45)
    scene.play(stage.fade(arrow, 1.0), stage.fade(e_tag, 1.0), stage.fade(zn_name, 0.0), stage.fade(cu_name, 0.0),
               run_time=0.8)
    scene.play(stage.fade(zn_flow, 1.0), run_time=0.6)
    scene.wait(0.6)
    play_in(scene, t, 6, stage.fade(cu_flow, 1.0), *stage.turn(yaw=0.2), run_time=0.8)

    # --- 6. the name: Daniell cell, 1836, galvanic ------------------------------------------------------------------------
    beat(scene, t, 6)
    clear_labels = squish_rate_func(smooth, 0.0, 0.26)
    reframe = squish_rate_func(smooth, 0.28, 1.0)
    scene.play(*[stage.fade(mark, 0.0, rate_func=clear_labels) for mark in (arrow, e_tag, zn_flow, cu_flow)],
               stage.glide([-2.2, -0.55, 0], rate_func=reframe),
               stage.zoom_to(0.9, rate_func=reframe), run_time=1.0)
    name = VGroup(result_label("Daniell cell", cfg.GOLD, cfg.FONT["section"]),
                  txt(str(pm.DANIELL_YEAR), cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.2).move_to([5.2, 2.2, 0])
    key = telegraph_icon([5.2, 0.55, 0])
    key_t = lines("powered the", "early telegraph", color=cfg.MUTED, size=cfg.FONT["small"]).next_to(key, DOWN, buff=0.25)
    scene.play(FadeIn(name, shift=DOWN * 0.1), run_time=0.7)
    scene.play(FadeIn(key, shift=UP * 0.1), FadeIn(key_t), run_time=0.7)
    scene.wait(1.6)
    galvanic = VGroup(txt("galvanic (voltaic) cell", cfg.FONT["body"], cfg.ELECTRON),
                      txt("spontaneous reaction → electricity", cfg.FONT["small"], cfg.WHITE)).arrange(DOWN, buff=0.2)
    galvanic.move_to([3.6, -3.05, 0])
    scene.play(FadeIn(galvanic, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, stage, drift=0.2)
