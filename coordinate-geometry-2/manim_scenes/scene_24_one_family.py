"""Scene 24 — One family. The double cone returns, slowly turning, and one sheet
of glass swings through all four cuts while its colour and the live e change.
The glass outline fades behind the cone wall during the turn.
Three columns sum up the lesson: slice it (four curves on a cone), walk it
(PF = e · PM) and write it (one equation). The four living strangers of the
opening come back, now each with its value of e. They give way to the final
line, "Different shapes, one geometry", and the channel's closing card.
"""

from manim_scenes.conic_props import *
from manim_scenes.scene_01_strangers import AT, comet_view, dish_view, orbit_view, pond_view, shapes

C = pm.CONE
G = pm.FIRE


class Scene24OneFamily(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "24", "One family")

    # --- 0. one cone, one sheet ---------------------------------------------------------------------------------------------------
    stage = Stage(at=[-1.9, -0.35, 0], zoom=1.2, yaw=0.3, pitch=0.32, distance=26, spin=0.05)
    tilt = Knob(0.0)
    e = lambda: C.e(tilt())
    parts = cone_stage(stage, C, tilt, sheet_reach, lambda: hue(e()), depth=True)
    parts.glass.presence = parts.cut.presence = 1.0
    show(scene, stage, 0.9)
    number = ghost(scene, e_readout(e, [3.3, 1.0, 0], size=100))
    name = ghost(scene, lambda: curve_name(C.kind(tilt()) if abs(tilt() - C.parabola_tilt) > 0.6 else "parabola", [4.9, -0.6, 0]))
    scene.play(number.fade_to(1.0), name.fade_to(1.0), run_time=0.5)
    cue(scene, t, 3.4)
    left = time_left(scene, t, 1)
    for target, share in ((C.ellipse_tilt, 0.26), (C.parabola_tilt, 0.28), (C.hyperbola_tilt, 0.26)):
        scene.play(tilt.to(stage, target, rate_func=smooth), run_time=share * left)
        scene.wait(0.04 * left)

    # --- 1. slice, walk, write ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, stage, 0.5, number.fade_to(0.0), name.fade_to(0.0))
    xs = (-5.1, 0.0, 5.1)
    heads = [txt(w, cfg.FONT["section"], cfg.GOLD).move_to([x, 2.9, 0]) for w, x in zip(("slice it", "walk it", "write it"), xs)]
    foot = [txt(w, cfg.FONT["body"], cfg.WHITE).move_to([x, -2.7, 0]) for w, x in zip(("four curves", "one rule", "one equation"), xs)]
    mini = Stage(at=[xs[0], 0.0, 0], zoom=0.76, yaw=0.5, pitch=0.3, distance=26, spin=0.12)
    mini.add_body(Shell(C, False), *[Cut(C, a, HUES[k], 0.0, width=5) for k, a in zip(C.names, C.tilts)], Shell(C, True))
    field = Plane([-0.75, 0.0, 0], 0.5, (-3.0, 4.4), (-2.9, 3.4), grid=False, names=False)
    F = G.curve(G.walks[0])
    s = Knob(1.0)
    walk = ghost(scene, lambda: VGroup(directrix_line(field, F.directrix), focal_curve(field, F, width=5), two_ways(field, F.point(s()), F, width=5), focus_dot(field, F.focus)))
    rule = eq(["PF", "=", "e", r"\cdot", "PM"], cfg.FONT["section"])
    paint(rule, {0: cfg.FOCUS, 2: cfg.GOLD, 4: cfg.DIRECTRIX}).move_to([xs[1], -1.98, 0])
    law = VGroup(paint(eq(["(1-e^2)", "x^2 + y^2"], cfg.FONT["section"]), {0: cfg.GOLD}),
                 eq(r"-\,2e^2d\,x - e^2d^2 = 0", cfg.FONT["section"], cfg.MUTED)).arrange(DOWN, buff=0.35)
    fit_width(law, 4.4).move_to([xs[2], 0.0, 0])
    show(scene, mini, 0.6, FadeIn(heads[0]), FadeIn(foot[0]))
    cue(scene, t, beat_time(scene, 1) + 3.2)
    scene.play(walk.fade_to(1.0), FadeIn(heads[1]), FadeIn(foot[1]), FadeIn(rule), run_time=0.7)
    cue(scene, t, beat_time(scene, 1) + 6.2)
    scene.play(FadeIn(heads[2]), FadeIn(foot[2]), FadeIn(law), s.to(walk, 1.8, rate_func=linear), run_time=0.7)
    play_in(scene, t, 2, s.to(walk, 1.8 + TAU, rate_func=smooth), run_time=time_left(scene, t, 2) - 0.2)

    # --- 2. the four strangers, named ------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.5)
    clock = ValueTracker(0.0)
    clock.add_updater(lambda m, dt: m.increment_value(dt))
    scene.add(clock)
    curves = shapes()
    views = {k: ghost(scene, lambda v=v: v(clock.get_value() + 3.4)) for k, v in (("ellipse", orbit_view), ("parabola", dish_view), ("hyperbola", comet_view), ("circle", pond_view))}
    scene.play(*[v.fade_to(1.0) for v in views.values()], *[FadeIn(c) for c in curves.values()], run_time=0.8)
    spots = {"circle": (AT["circle"][0] - 2.9, AT["circle"][1]), "ellipse": (AT["ellipse"][0] + 0.45, AT["ellipse"][1]),
             "parabola": (AT["parabola"][0] - 3.2, AT["parabola"][1]), "hyperbola": (AT["hyperbola"][0] + 2.3, AT["hyperbola"][1])}
    values = {}
    for kind, when in (("circle", 3.0), ("ellipse", 5.2), ("parabola", 6.6), ("hyperbola", 8.4)):
        text = pm.TABLE.e[pm.TABLE.names.index(kind)]
        values[kind] = eq(text, cfg.FONT["section"], HUES[kind]).move_to([*spots[kind], 0])
        cue(scene, t, beat_time(scene, 2) + when)
        scene.play(FadeIn(values[kind], scale=1.15), curves[kind].core.animate(rate_func=there_and_back).set_stroke(width=14), run_time=0.9)

    # --- 3. one geometry -----------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    line = VGroup(txt("different shapes", cfg.FONT["title"], cfg.WHITE), txt("one geometry", cfg.FONT["title"], cfg.GOLD)).arrange(DOWN, buff=0.22)
    scene.play(*[FadeOut(v) for v in values.values()], *[v.fade_to(0.0) for v in views.values()],
               *[FadeOut(c) for c in curves.values()], run_time=0.5)
    stop(*views.values())
    scene.remove(clock, *views.values())
    scene.play(FadeIn(line, shift=UP * 0.12), run_time=0.8)

    # --- 4. thank you ----------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    end = subscribe_card().move_to([0, 0.35, 0])
    channel = txt(cfg.CHANNEL, cfg.FONT["body"], cfg.MUTED).next_to(end, DOWN, buff=0.45)
    scene.play(FadeIn(end, shift=UP * 0.1), run_time=0.9)
    scene.play(FadeIn(channel), run_time=0.4)
    finish(scene, t, fill=lambda rest: [Indicate(end.subscribe, color=cfg.WHITE, scale_factor=1.05)])
