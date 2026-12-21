"""Scene 17 — Putting it all together.

Four cards build one at a time in a 2 × 2 grid, each with a tiny picture:
"redox — electrons change hands" (a grey atom handing two gold electrons to a
blue ion), "galvanic cell — separate the halves; wire for e⁻, bridge for
ions" (two beakers joined by a wire and an arch), "voltage — the push:
1.10 V; ΔG° = −nFE°" (``pm.DANIELL``), "push harder → electrolysis" (a battery
symbol and a reversed arrow). The opening returns: the warm 3D beaker
(``reaction_beaker_stage``) and the lit 3D cell (``cell_stage``) side by side,
"same reaction", "the difference is the path". Mystery: the voltmeter cell —
"Why is zinc lower than copper?" — and as a hand dilutes the zinc solution
the display climbs from 1.10 V to 1.16 V (``pm.TEASER``, a Nernst preview,
shown and not spoken), with "?" marks. Next episode card "Part 2 · Where Does
Voltage Come From?" (``cfg.NEXT_EPISODE``) with "electrode interface ·
electrode potentials · Nernst equation", then the subscribe card.
"""

from manim_scenes.lesson_flow import *


class Scene17Synthesis(Scene):
    def construct(self) -> None:
        play_scene(self)


def card(title: str, color: str, body: Mobject, icon: Mobject, at) -> VGroup:
    panel = RoundedRectangle(width=6.9, height=2.6, corner_radius=0.2, stroke_color=color, stroke_width=3,
                             fill_color=cfg.PANEL, fill_opacity=0.85)
    head = txt(title, cfg.FONT["body"], color)
    text = VGroup(head, body).arrange(DOWN, buff=0.42, aligned_edge=LEFT)
    icon.scale_to_fit_height(min(icon.height, 1.2))
    content = VGroup(icon, text).arrange(RIGHT, buff=0.45)
    assert content.width < 6.6, f"card {title!r} too wide: shorten its text"   # never shrink text below 30 pt
    group = VGroup(panel, content.move_to(panel)).move_to(at)
    return group


def redox_icon() -> VGroup:
    zn = Circle(radius=0.35, stroke_width=0, fill_color=cfg.ZINC, fill_opacity=1)
    cu = Circle(radius=0.3, stroke_width=0, fill_color=cfg.COPPER_ION, fill_opacity=1).shift(RIGHT * 1.6)
    es = VGroup(electron_badge(0.09).move_to([0.8, 0.18, 0]), electron_badge(0.09).move_to([0.8, -0.18, 0]))
    arrow = Arrow([0.4, -0.55, 0], [1.25, -0.55, 0], buff=0, color=cfg.ELECTRON, stroke_width=5,
                  max_tip_length_to_length_ratio=0.25)
    return VGroup(zn, cu, es, arrow)


def cell_icon() -> VGroup:
    beakers = VGroup(*[Rectangle(width=0.7, height=0.8, stroke_color=cfg.GLASS, stroke_width=3, fill_color=c,
                                 fill_opacity=0.45).shift(RIGHT * x) for x, c in ((-0.6, cfg.LIQUID_ZN), (0.6, cfg.LIQUID_CU))])
    wire = VMobject(stroke_color=cfg.ELECTRON, stroke_width=4).set_points_as_corners(
        [[-0.6, 0.3, 0], [-0.6, 0.85, 0], [0.6, 0.85, 0], [0.6, 0.3, 0]])
    arch = Arc(radius=0.35, start_angle=0, angle=PI, stroke_color=cfg.BRIDGE, stroke_width=8).shift(UP * 0.1)
    return VGroup(beakers, wire, arch)


def volt_icon() -> VGroup:
    box = RoundedRectangle(width=1.4, height=0.9, corner_radius=0.12, stroke_color=cfg.MUTED, stroke_width=3,
                           fill_color=cfg.PANEL_2, fill_opacity=1)
    v = txt("V", cfg.FONT["body"], cfg.VOLTAGE).move_to(box)
    return VGroup(box, v)


def reverse_icon() -> VGroup:
    batt = battery_symbol(ORIGIN)
    arrow = CurvedArrow(RIGHT * 0.9 + DOWN * 0.5, LEFT * 0.9 + DOWN * 0.5, angle=-PI / 2, color=cfg.GOLD, stroke_width=5)
    return VGroup(batt, arrow)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "17", "Putting it all together")
    D, T = pm.DANIELL, pm.TEASER

    # --- 0–3. four cards ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    c1 = card("redox", cfg.ELECTRON, lines("electrons", "change hands", color=cfg.WHITE, size=cfg.FONT["small"]), redox_icon(), [-3.6, 1.5, 0])
    scene.play(FadeIn(c1, shift=UP * 0.12), run_time=0.8)
    beat(scene, t, 2)
    c2 = card("galvanic cell", cfg.GIBBS, lines("wire for e⁻,", "bridge for ions", color=cfg.WHITE, size=cfg.FONT["small"]), cell_icon(), [3.6, 1.5, 0])
    scene.play(FadeIn(c2, shift=UP * 0.12), run_time=0.8)
    beat(scene, t, 3)
    volt_body = VGroup(txt(f"the push: {rd.volts(D.e_cell)}", cfg.FONT["small"], cfg.WHITE),
                       eq(r"\Delta G^\circ = -nFE^\circ", cfg.FONT["small"], cfg.GIBBS)).arrange(DOWN, buff=0.15,
                                                                                            aligned_edge=LEFT)
    c3 = card("voltage", cfg.VOLTAGE, volt_body, volt_icon(), [-3.6, -1.4, 0])
    scene.play(FadeIn(c3, shift=UP * 0.12), run_time=0.8)
    scene.wait(1.6)
    c4 = card("electrolysis", cfg.GOLD, lines("push harder:", "it runs backward", color=cfg.WHITE, size=cfg.FONT["small"]), reverse_icon(), [3.6, -1.4, 0])
    scene.play(FadeIn(c4, shift=UP * 0.12), run_time=0.8)
    beat(scene, t, 4)

    # --- 4. the opening, again: same reaction, different path -----------------------------------------------------------------
    scene.play(FadeOut(VGroup(c1, c2, c3, c4)), run_time=0.6)
    stage, bk = reaction_beaker_stage(at=[-4.4, -0.1, 0], zoom=1.15, yaw=0.4, pitch=0.26)
    bk.clock.value = 0.85
    cell, ns = cell_stage(at=[2.9, -0.25, 0], zoom=0.86, yaw=0.16, pitch=0.24, bulb_height=1.48)
    ns.current.value = 1.0
    show(scene, stage, 0.7)
    show(scene, cell, 0.7)
    warm = txt("warms a beaker", cfg.FONT["small"], cfg.HEAT).move_to([-4.4, -2.75, 0])
    lit = txt("lights a bulb", cfg.FONT["small"], cfg.ELECTRON).move_to([2.9, -2.75, 0])
    scene.play(FadeIn(warm), FadeIn(lit), run_time=0.6)
    path = result_label("the difference is the path", cfg.GOLD, cfg.FONT["section"]).move_to([0, 3.23, 0])
    play_in(scene, t, 5, FadeIn(path, shift=DOWN * 0.1), run_time=0.8)

    # --- 5. the mystery: why is zinc lower? the reading changes -------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, stage, 0.5, FadeOut(VGroup(warm, lit, path)))
    scene.play(cell.glide([0.0, -0.45, 0]), cell.zoom_to(1.0), ns.bulb_show.to(cell, 0.0), ns.current.to(cell, 0.0),
               run_time=1.0)
    reading = ValueTracker(D.e_cell)
    face = ns.centre + np.array([0.0, 0.0, 0.16])
    def meter_reading():
        digits = txt(rd.volts(reading.get_value()), cfg.FONT["small"], cfg.VOLTAGE)
        fit_width(digits, 1.08)
        return digits.move_to(cell.screen_point(face))

    display = always_redraw(meter_reading)
    scene.play(cell.fade(ns.meter, 1.0), FadeIn(display), run_time=0.7)
    why = lines("Why is zinc lower", "than copper?", color=cfg.GOLD, size=cfg.FONT["body"]).move_to([-4.9, 2.6, 0])
    scene.play(FadeIn(why, shift=DOWN * 0.1), run_time=0.6)
    dilute = lines("dilute the", "zinc solution…", color=cfg.ZINC_ION, size=cfg.FONT["small"]).move_to([-5.4, -0.9, 0])
    scene.play(FadeIn(dilute), run_time=0.5)
    scene.play(reading.animate.set_value(T.e), run_time=2.0)
    marks = VGroup(*[txt("?", cfg.FONT["title"], cfg.GOLD).move_to(p) for p in ([4.6, 2.4, 0], [5.6, 1.4, 0], [4.9, 0.4, 0])])
    preview = note("a preview of Part 2", cfg.MUTED).move_to([5.4, -2.9, 0])
    scene.play(LaggedStart(*[FadeIn(m, scale=1.4) for m in marks], lag_ratio=0.25), FadeIn(preview), run_time=1.0)
    beat(scene, t, 6)

    # --- 6. next episode, subscribe --------------------------------------------------------------------------------------------
    display.clear_updaters()
    hide(scene, cell, 0.6, FadeOut(VGroup(why, dilute, marks, preview, display)))
    nxt = VGroup(txt("next", cfg.FONT["small"], cfg.MUTED),
                 result_label(cfg.NEXT_EPISODE, cfg.GOLD, cfg.FONT["section"]),
                 txt("electrode interface · electrode potentials · Nernst equation", cfg.FONT["small"], cfg.CYAN))
    nxt.arrange(DOWN, buff=0.3).move_to([0, 0.4, 0])
    fit_width(nxt, 13.0)
    scene.play(FadeIn(nxt, shift=UP * 0.12), run_time=0.9)
    scene.wait(2.6)
    sub = subscribe_card().scale(0.9).move_to([0, 0.2, 0])
    scene.play(FadeOut(nxt), run_time=0.5)
    scene.play(FadeIn(sub, scale=1.04), run_time=0.9)
    finish(scene, t, fill=lambda left: [sub.subscribe.animate(rate_func=there_and_back).scale(1.04)])
