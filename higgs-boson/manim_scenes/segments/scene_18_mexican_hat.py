"""Sequence 18 — a simplified map of field values. A larger, centred 3D hat turns from side-on into a clear view of its valley. The gold ball rolls from the unstable centre to one of the equivalent minima. Resting points around the valley have equal potential energy; moving still has kinetic energy. The full Higgs mechanism supplies W and Z masses. A radial wobble introduces the Higgs excitation. The hat is not physical space, and the real Higgs field has more components than this drawing.
"""

from manim_scenes.common import *
from manim_scenes.higgs import *
from manim_scenes.depth_occlusion import MeshFrontLayer


class Scene18MexicanHat(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "18")

    # --- 0. Spin the curve: a surface --------------------------------------------------------------------------------------------------
    stage, mesh = hat_stage(DOWN * 0.9, zoom=1.2, yaw=0.0, pitch=0.03, r_max=1.5, scale_y=1.7)
    r, th = Knob(0.0), Knob(0.9)
    rider = Ball(on_hat(mesh, lambda: r.value, lambda: th.value, lift=0.2), 0.2, cfg.GOLD)
    stage.add_body(rider)
    stage.add_body(MeshFrontLayer(mesh, (rider,)))
    rider.keep_in_frame = True
    hidden(rider)
    surface = txt("a simplified map of field values", cfg.FONT["label"], cfg.HIGGS).move_to(UP * 3.0)
    fit_width(surface, 13.4)
    show(scene, stage, 1.2, FadeIn(surface, shift=DOWN * 0.1))
    cue(scene, t, beat_time(scene, 0) + 5.0)
    play_in(scene, t, 1, *stage.turn(pitch=0.24, yaw=0.9), run_time=5.0, rate_func=smooth)

    # --- 1. The Mexican hat --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    name = VGroup(txt("the Mexican hat", cfg.FONT["section"], cfg.HIGGS),
                  txt("or the bottom of a wine bottle", cfg.FONT["small"], cfg.MUTED)).arrange(DOWN, buff=0.15).move_to(UP * 2.9)
    scene.play(fade_through(surface, name), run_time=1.0)
    scene.remove(surface)
    hump = Tag(txt("hump", cfg.FONT["label"], cfg.WHITE), np.array([0.0, 0.35, 0.0]), UP * 0.55)
    valley = Tag(txt("circular valley", cfg.FONT["label"], cfg.HIGGS), on_hat(mesh, lambda: 1.0, lambda: -2.2, lift=0.0),
                 LEFT * 2.6 + UP * 0.6)
    stage.add_overlay(hump, valley)
    hidden(hump, valley)
    cue(scene, t, beat_time(scene, 1) + 4.6)
    scene.play(stage.fade(hump, 1.0), run_time=0.7)
    play_in(scene, t, 2, stage.fade(valley, 1.0), *stage.turn(yaw=1.3), run_time=2.0)

    # --- 2. Balanced on top; every valley point equal -------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(stage.fade(hump, 0.0), stage.fade(valley, 0.0), stage.fade(rider, 1.0), run_time=0.8)
    paths = []
    for k in range(12):
        a = 2 * PI * k / 12
        pts = np.array([on_hat(mesh, lambda u=u: u, lambda a=a: a, lift=0.03)() for u in np.linspace(0.08, 1.0, 16)])
        curve = Curve(pts, cfg.GOLD, width=2.5, glow=False, opacity=0.6, dashed=True)
        stage.add_body(curve)
        paths.append(curve)
    hidden(*paths)
    any_way = chip("it could roll any way", cfg.GOLD, cfg.FONT["label"]).move_to(UP * 1.55)
    scene.play(*[stage.fade(c, 1.0) for c in paths], FadeIn(any_way, shift=UP * 0.1), run_time=1.2)
    cue(scene, t, beat_time(scene, 2) + 5.2)
    equal = chip("every valley point: the same energy", cfg.HIGGS, cfg.FONT["label"]).move_to(UP * 1.55)
    scene.play(fade_through(any_way, equal), run_time=0.9)
    scene.remove(any_way)
    play_in(scene, t, 3, *stage.turn(yaw=1.8), run_time=3.0)

    # --- 3. It settles somewhere: the Higgs vacuum -------------------------------------------------------------------------------------
    beat(scene, t, 3)
    path = pm.roll_path(lambda x: 4 * x**3 - 4 * x, 0.02, 0.0, 6.0, damping=0.9, gain=3.0)
    roll = Knob(0.0)
    driver = VGroup()
    driver.add_updater(lambda m: setattr(r, "value", pm.sample(path, roll.value)))
    scene.add(driver)
    scene.play(*[stage.fade(c, 0.2) for c in paths], FadeOut(equal), roll.to(driver, 0.55, rate_func=linear), run_time=3.0)
    vacuum = chip("the Higgs vacuum", cfg.HIGGS, cfg.FONT["body"]).move_to(UP * 2.9)
    scene.play(fade_through(name, vacuum), roll.to(driver, 1.0, rate_func=linear), run_time=2.4)
    scene.remove(name)
    driver.clear_updaters()
    broken = chip("symmetry spontaneously broken", cfg.GOLD, cfg.FONT["label"]).move_to(UP * 1.55)
    play_in(scene, t, 4, FadeIn(broken, shift=UP * 0.1), run_time=0.8)

    # --- 4. Around the valley: free, and taken by the W and Z ------------------------------------------------------------------------
    beat(scene, t, 4)
    r.value = 1.0
    scene.play(*[stage.fade(c, 0.0) for c in paths], FadeOut(broken), th.to(driver, th.value + 1.4, rate_func=smooth),
               run_time=2.0)
    free = chip("resting points: same potential energy", cfg.LEPTON, cfg.FONT["label"]).move_to(UP * 1.55)
    scene.play(FadeIn(free, shift=UP * 0.1), th.to(driver, th.value + 2.8, rate_func=smooth), run_time=2.6)
    carriers = VGroup(*[token(k, 0.42) for k in ("Wp", "Wm", "Z")]).arrange(DOWN, buff=0.35).move_to(RIGHT * 6.0 + DOWN * 0.4)
    ball_at = stage.screen_point(on_hat(mesh, lambda: r.value, lambda: th.value, lift=0.2)())
    hand = VGroup(*[Arrow(ball_at, c.get_left(), buff=0.3, color=cfg.WEAK, stroke_width=4, max_tip_length_to_length_ratio=0.08)
                    for c in carriers])
    scene.play(LaggedStart(*[FadeIn(c, scale=1.2) for c in carriers], lag_ratio=0.25), run_time=1.0)
    scene.play(LaggedStart(*[GrowArrow(a) for a in hand], lag_ratio=0.2), run_time=1.0)
    absorbed = chip("the full mechanism gives W and Z mass", cfg.WEAK, cfg.FONT["label"]).move_to(UP * 1.55)
    play_in(scene, t, 5, fade_through(free, absorbed), FadeOut(hand), run_time=1.2)
    scene.remove(free)

    # --- 5. Up and down the walls: the wobble is the Higgs boson ---------------------------------------------------------------------
    beat(scene, t, 5)
    rock = Knob(0.0)
    driver.add_updater(lambda m: setattr(r, "value", 1.0 + 0.28 * np.exp(-0.05 * rock.value) * np.sin(3.2 * rock.value)))
    costs = chip("up and down the walls: costs energy", cfg.HIGGS, cfg.FONT["label"]).move_to(UP * 1.55)
    scene.play(fade_through(absorbed, costs), FadeOut(carriers), rock.to(driver, 2.5, rate_func=linear), run_time=2.5)
    scene.remove(absorbed)
    boson = token("H", 0.5).move_to(RIGHT * 5.6 + UP * 0.6)
    ripple = chip("a ripple in the Higgs field itself", cfg.HIGGS, cfg.FONT["label"]).move_to(UP * 1.55)
    cue(scene, t, beat_time(scene, 5) + 5.0)
    scene.play(FadeIn(boson, scale=1.4), fade_through(costs, ripple), rock.to(driver, 4.0, rate_func=linear), run_time=1.5)
    scene.remove(costs)
    finish(scene, t, stage, drift=0.3, fill=lambda s: [rock.to(driver, 4.0 + 1.6 * s, rate_func=linear)])
    driver.clear_updaters()
