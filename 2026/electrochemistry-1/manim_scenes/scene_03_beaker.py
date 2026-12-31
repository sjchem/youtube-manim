"""Scene 03 — Zinc meets copper ions.

A 3D beaker of blue copper sulfate with a zinc strip (``reaction_beaker_stage``)
stands left; on the right a close-up of one hydrated copper ion: a violet-blue Cu²⁺
with six waters, oxygen ends inward ("each wrapped in water"). The time-lapse
runs (``pm.BEAKER``, labelled illustrative): a reddish-brown copper coat creeps
over the zinc and the blue fades while the camera swings round; tags "copper
coat" and "blue fades". Zoom to atoms (``interface_stage`` mode "direct",
schematic): a zinc surface atom shrinks and drifts off into the solution while
six waters gather round it (tag Zn²⁺); right beside it a hydrated Cu²⁺ drifts
in, sheds its water, the two gold electrons hop straight across the surface
and it grows into a copper atom (tag Cu²⁺ → Cu). New screen: the two half
equations stacked, the gold 2e⁻ on each side are struck through, and the sum
writes beneath and is boxed: Zn + Cu²⁺ → Zn²⁺ + Cu. Last: a teal Gibbs slope
(``GibbsSlope``) with the reactants on the high shelf and products below; a
ball rolls down by itself; "ΔG < 0" and "spontaneous: runs by itself".
"""

from manim_scenes.lesson_flow import *


class Scene03Beaker(Scene):
    def construct(self) -> None:
        play_scene(self)


def hydrated_icon(at) -> VGroup:
    """A copper ion surrounded by six waters with the oxygen ends pointing in."""
    radius, reach = 0.62, 1.24
    ion = bead(ORIGIN, "#6554BD", radius, glow=0.4)
    charge = ion_tex("Cu", "2+", cfg.WHITE, cfg.FONT["body"]).scale_to_fit_width(1.48 * radius)
    charge.move_to(ion)
    waters = VGroup()
    for k in range(6):
        ang = k * TAU / 6 + PI / 6
        d = np.array([np.cos(ang), np.sin(ang), 0.0])
        o = d * reach
        side = np.array([-d[1], d[0], 0.0])
        h1 = o + 0.3 * d + 0.22 * side
        h2 = o + 0.3 * d - 0.22 * side
        waters.add(VGroup(Line(o, h1, stroke_color=cfg.WATER_H, stroke_width=3),
                          Line(o, h2, stroke_color=cfg.WATER_H, stroke_width=3),
                          Circle(radius=0.17, stroke_width=0, fill_color=cfg.WATER_O, fill_opacity=1).move_to(o),
                          Circle(radius=0.1, stroke_width=0, fill_color=cfg.WATER_H, fill_opacity=1).move_to(h1),
                          Circle(radius=0.1, stroke_width=0, fill_color=cfg.WATER_H, fill_opacity=1).move_to(h2)))
    group = VGroup(ion, charge, waters).move_to(at)
    group.ion, group.charge, group.waters = ion, charge, waters
    return group


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "03", "Zinc meets copper ions")

    # --- 0. zinc into copper sulfate; one hydrated Cu²⁺ ---------------------------------------------------------------------------
    stage, bk = reaction_beaker_stage(at=[-2.4, -0.1, 0], zoom=1.5, yaw=0.3, pitch=0.26)
    show(scene, stage, 0.8)
    zn_t = Tag(txt("zinc", cfg.FONT["small"], cfg.ZINC), [0.0, 1.65, 0], UP * 0.35)
    cu_t = Tag(lines("copper sulfate", "solution", color=cfg.COPPER_ION, size=cfg.FONT["small"]), [-1.25, -0.9, 0],
               LEFT * 1.6)
    stage.add_overlay(zn_t, cu_t)
    hidden(zn_t, cu_t)
    scene.play(stage.fade(zn_t, 1.0), stage.fade(cu_t, 1.0), run_time=0.7)
    icon = hydrated_icon([3.6, 0.7, 0])
    icon_t = lines("one copper ion,", "wrapped in water", color=cfg.PERIWINKLE, size=cfg.FONT["small"])
    icon_t.next_to(icon, DOWN, buff=0.35)
    scene.play(FadeIn(icon.ion, scale=0.6), FadeIn(icon.charge, scale=0.6), run_time=0.6)
    scene.play(LaggedStart(*[FadeIn(w, shift=-0.25 * (w[2].get_center() - icon.ion.get_center()))
                             for w in icon.waters], lag_ratio=0.12), FadeIn(icon_t), run_time=1.4)
    play_in(scene, t, 1, Rotate(icon.waters, PI / 6, about_point=icon.ion.get_center()), run_time=1.6)

    # --- 1. the time-lapse: copper coat, blue fades --------------------------------------------------------------------------------
    beat(scene, t, 1)
    lapse = note("time-lapse · illustrative").move_to([4.6, -3.12, 0])
    scene.play(FadeOut(VGroup(icon, icon_t)), stage.fade(cu_t, 0.0), FadeIn(lapse),
               stage.fade(zn_t, 0.0), stage.glide([-0.6, -0.2, 0]),
               run_time=0.7)
    coat_t = Tag(txt("copper coat", cfg.FONT["small"], cfg.COPPER), ORIGIN, RIGHT * 4.25 + UP * 0.5)
    blue_t = Tag(txt("blue fades", cfg.FONT["small"], cfg.COPPER_ION), ORIGIN, LEFT * 3.25 + DOWN * 0.55)
    stage.add_overlay(coat_t, blue_t)
    hidden(coat_t, blue_t)
    scene.play(bk.clock.to(stage, 0.45, rate_func=linear), *stage.turn(yaw=0.55), run_time=3.2)
    scene.play(bk.clock.to(stage, 1.0, rate_func=linear), stage.fade(coat_t, 1.0), stage.fade(blue_t, 1.0),
               *stage.turn(yaw=0.75), run_time=3.6)
    beat(scene, t, 2)

    # --- 2. zoom to the atoms: a zinc atom leaves as Zn²⁺ ------------------------------------------------------------------------
    hide(scene, stage, 0.6, FadeOut(lapse))
    istage, it = interface_stage("Zn", "direct", at=[-0.3, 0.45, 0], zoom=1.85, yaw=0.45, pitch=0.2)
    metal_t = it.label(txt("zinc metal", cfg.FONT["small"], cfg.ZINC), [-0.9, 1.55, 0], UP * 0.4)
    sol_t = it.label(txt("solution", cfg.FONT["small"], cfg.LIQUID_ZN), [1.7, 1.55, 0], UP * 0.4)
    sch = note("schematic · atoms not to scale").move_to([4.3, -2.75, 0])
    show(scene, istage, 0.8, FadeIn(sch))
    scene.play(istage.fade(metal_t, 1.0), istage.fade(sol_t, 1.0), run_time=0.5)
    zn_ion_t = it.label(ion_tex("Zn", "2+", cfg.ZINC_ION, cfg.FONT["body"]), it.ion.where, UP * 0.75 + RIGHT * 0.55)
    scene.play(it.u.to(istage, 0.42, rate_func=linear), *istage.turn(yaw=0.6), run_time=3.4)
    play_in(scene, t, 3, istage.fade(zn_ion_t, 1.0), run_time=0.5)

    # --- 3. Cu²⁺ lands beside it: two electrons hop straight across ---------------------------------------------------------------
    beat(scene, t, 3)
    cu_ion_t = it.label(ion_tex("Cu", "2+", cfg.COPPER_ION, cfg.FONT["body"]), it.cu_ion.where, DOWN * 0.7 + RIGHT * 0.75)
    scene.play(istage.fade(cu_ion_t, 1.0), run_time=0.4)
    scene.play(it.u.to(istage, 0.72, rate_func=linear), run_time=3.0)
    cu_t2 = it.label(ion_tex("Cu", "", cfg.COPPER, cfg.FONT["body"]), it.cu_ion.where, DOWN * 0.7 + RIGHT * 0.75)
    hop = note("2 e⁻ hop straight across", cfg.ELECTRON).move_to([4.3, -2.1, 0])
    scene.play(it.u.to(istage, 1.0, rate_func=linear), *stage_swap(istage, cu_ion_t, cu_t2), FadeIn(hop), run_time=2.2)
    beat(scene, t, 4)

    # --- 4. add the half equations: the electrons cancel -------------------------------------------------------------------------
    hide(scene, istage, 0.5, FadeOut(sch), FadeOut(hop))
    ox = half_equation([r"\mathrm{Zn}"], [r"\mathrm{Zn^{2+}}", "+", r"2e^-"], 4)
    red = half_equation([r"\mathrm{Cu^{2+}}", "+", r"2e^-"], [r"\mathrm{Cu}"], 2)
    total = half_equation([r"\mathrm{Zn}", "+", r"\mathrm{Cu^{2+}}"], [r"\mathrm{Zn^{2+}}", "+", r"\mathrm{Cu}"], None)
    ox.move_to([0, 1.7, 0])
    red.move_to([0, 0.6, 0])
    ox.shift(RIGHT * (-0.8 - ox[1].get_x()))          # arrows line up in one column
    red.shift(RIGHT * (-0.8 - red[3].get_x()))
    rule = Line([-4.8, 0.0, 0], [3.0, 0.0, 0], stroke_color=cfg.MUTED, stroke_width=3)
    total.move_to([0, -0.85, 0])
    total.shift(RIGHT * (-0.8 - total[3].get_x()))
    ox_tag = txt("oxidation", cfg.FONT["small"], cfg.OXIDATION).next_to(ox, RIGHT, buff=0.5)
    red_tag = txt("reduction", cfg.FONT["small"], cfg.REDUCTION).next_to(red, RIGHT, buff=0.5)
    VGroup(ox_tag, red_tag).set_x(max(ox_tag.get_x(), red_tag.get_x()))
    scene.play(Write(ox), FadeIn(ox_tag), run_time=0.9)
    scene.play(Write(red), FadeIn(red_tag), run_time=0.9)
    scene.play(Create(rule), run_time=0.5)
    strikes = VGroup(*[Line(m.get_corner(DL) + LEFT * 0.08, m.get_corner(UR) + RIGHT * 0.08, stroke_color=cfg.VOLTAGE,
                            stroke_width=6) for m in (ox[4], red[2])])
    scene.play(Create(strikes), ox[4].animate.set_opacity(0.35), red[2].animate.set_opacity(0.35), run_time=0.9)
    cancel = note("electrons cancel: 2 lost = 2 gained", cfg.ELECTRON).move_to([0, 2.75, 0])
    scene.play(FadeIn(cancel), run_time=0.5)
    scene.play(Write(total), run_time=1.2)
    frame = boxed(total, cfg.RESULT)
    play_in(scene, t, 5, Create(frame), run_time=0.7)

    # --- 5. it runs by itself: Gibbs energy goes down ------------------------------------------------------------------------------
    beat(scene, t, 5)
    algebra = VGroup(ox, red, rule, strikes, ox_tag, red_tag, cancel)
    scene.play(FadeOut(algebra), run_time=0.4)
    scene.play(VGroup(total, frame).animate.scale(0.78).move_to([0, 2.65, 0]), run_time=0.6)
    slope = GibbsSlope(pm.DANIELL.dg, at=[0.0, -0.6, 0], width=7.4, unit=0.0135, steps=1)
    hi = lines("Zn + Cu²⁺", color=cfg.WHITE, size=cfg.FONT["small"]).next_to(slope.point(0.08), UP, buff=0.45)
    lo = lines("Zn²⁺ + Cu", color=cfg.WHITE, size=cfg.FONT["small"]).next_to(slope.point(0.92), UP, buff=0.45)
    g_axis = txt("Gibbs energy", cfg.FONT["small"], cfg.GIBBS).rotate(PI / 2).next_to(slope, LEFT, buff=0.35)
    clock = ValueTracker(0.03)
    ball = always_redraw(lambda: bead(slope.ball_at(clock.get_value()), cfg.GOLD, 0.24, glow=0.6))
    scene.play(FadeIn(slope), FadeIn(hi), FadeIn(lo), FadeIn(g_axis), FadeIn(ball), run_time=0.8)
    scene.play(clock.animate(rate_func=rush_into).set_value(0.95), run_time=2.0)
    drop = slope.brace_drop(x_off=0.5)
    dg = eq(r"\Delta G < 0", cfg.FONT["body"], cfg.GIBBS).next_to(drop, RIGHT, buff=0.25)
    spont = chip("spontaneous: runs by itself", cfg.GIBBS, cfg.FONT["small"]).move_to([2.6, 1.0, 0])
    scene.play(GrowArrow(drop), FadeIn(dg), run_time=0.7)
    scene.play(FadeIn(spont, shift=UP * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda left: [Indicate(dg, color=cfg.GIBBS, scale_factor=1.1)])
