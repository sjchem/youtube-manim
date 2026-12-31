"""Scene 07 — Same field, different grip. Particles hang over the violet ocean,
tied to it by glowing threads: a few for the electron, more for the muon and the
tau. A grape and a family car turn side by side in 3D: the electron and the top
quark on the same scale. The rule arrives in words and then as one line of
algebra. W and Z hold thick bundles while a photon passes free. The switch
returns, glowing, with the next question: why is it on?
"""

from manim_scenes.common import *
from manim_scenes.higgs_props import *


class Scene07Grip(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "07")
    clock = Knob(0.0)
    M = pm.MASS_MEV

    # --- 0. Same field ----------------------------------------------------------------------------------------------
    sea, ocean = ocean_stage((0.0, -2.7, 0.0), pitch=0.24, yaw=-0.12)
    drive(sea, clock, 1.0)

    def hang(x, label, color, strands, width, z=0.8, radius=0.42, up=1.95):
        where = lambda: np.array([x, ocean.rise + up + 0.05 * np.sin(1.3 * clock.value + x), z])  # noqa: E731
        ball = Ball(where, radius, color, label, layers=28)
        glow = Halo(ball, color, reach=2.3, peak=0.22)
        ties = field_threads(ocean, where, radius, strands=strands, width=width)
        hidden(ball, glow, ties)
        sea.add_body(ties, glow, ball)
        return ball, glow, ties

    # Threads grow with the logarithm of the measured coupling (a drawing, not a scale).
    grip = {k: 2.0 + 2.6 * np.log10(M[k] / M["electron"]) for k in ("electron", "muon", "tau")}
    trio = [hang(x, sym, cfg.ELECTRON, int(round(grip[k])), 1.6 + 0.45 * np.log10(M[k] / M["electron"]))
            for x, sym, k in ((-4.6, "e", "electron"), (0.0, "μ", "muon"), (4.6, "τ", "tau"))]
    show(scene, sea, 0.9)
    scene.play(LaggedStart(*[AnimationGroup(sea.fade(b, 1.0), sea.fade(g, 1.0)) for b, g, _ in trio], lag_ratio=0.25), run_time=1.6)
    scene.play(*[sea.fade(ties, 1.0) for _, _, ties in trio], run_time=1.4, rate_func=smooth)
    play_in(scene, t, 1, *sea.turn(yaw=0.02), run_time=5.0, rate_func=smooth)

    # --- 1. Two hundred times, three thousand times ----------------------------------------------------------------------
    beat(scene, t, 1)
    labels = [("electron", "1 ×"), ("muon", f"≈ {rd.nearest(M['muon'] / M['electron'], 100)} ×"),
              ("tau", f"> {1000 * int(M['tau'] / M['electron'] // 1000)} ×")]
    tags = VGroup(*[VGroup(txt(a, cfg.FONT["small"], cfg.ELECTRON), txt(b, cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.14)
                    .move_to([x, 3.05, 0]) for (a, b), x in zip(labels, (-4.75, 0.0, 4.75))])
    for k, when in enumerate((0.3, 8 / PACE, 21 / PACE)):
        cue(scene, t, beat_time(scene, 1) + when)
        scene.play(FadeIn(tags[k], shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 2, *sea.turn(yaw=0.1), run_time=3.0, rate_func=smooth)

    # --- 2. A grape and a car -------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, sea, 0.5, FadeOut(tags))
    small = Stage((-5.0, 0.0, 0.0), zoom=1.0, yaw=-0.3, pitch=0.25, sway=0.05)
    drive(small, clock, 1.0)
    grape = LitSurface(posed(sphere_grid(rows=24, cols=48) * [0.86, 1.08, 0.86], (0, 0, 0), lambda: mu.rotation_y(0.5 * clock.value), 0.30),
                       "#7BAF3F", bands=30, gloss=0.8)
    stalk = Tube(np.array([[0, 0.31, 0], [0.03, 0.42, 0], [0.10, 0.5, 0]]), "#8A6B3F", width=7)
    small.add_body(grape, stalk)
    large = Stage((2.4, -0.55, 0.0), zoom=2.05, yaw=-0.75, pitch=0.24, sway=0.04, distance=16)
    turn = Knob(0.0)
    drive(large, turn, 0.10)
    large.add_body(Disc((0, -0.32, 0), 2.1, "#05070C", soft=True, opacity=0.55, bias=-20))
    car(large, (0, 0, 0), lambda: turn.value)
    show(scene, small, 0.7)
    left_name = tracked("electron", 32, cfg.ELECTRON).move_to(LEFT * 5.0 + DOWN * 2.45)
    scene.play(FadeIn(left_name), run_time=0.5)
    cue(scene, t, beat_time(scene, 2) + 15 / PACE)
    right_name = tracked("top quark", 32, cfg.QUARK).move_to(RIGHT * 2.4 + DOWN * 2.45)
    show(scene, large, 0.8, FadeIn(right_name))
    play_in(scene, t, 3, large.zoom_to(2.2), run_time=3.4, rate_func=smooth)

    # --- 3. One line -----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(small.fade(small, 0.0), large.fade(large, 0.0), FadeOut(left_name), FadeOut(right_name), run_time=0.5)
    retire_stage(scene, small)
    retire_stage(scene, large)
    calm_sea, water = ocean_stage((0.0, -3.0, 0.0), pitch=0.24)
    words = VGroup(txt("mass", 72, cfg.WHITE), txt("=", 72, cfg.MUTED), txt("grip", 72, cfg.GOLD), txt("×", 72, cfg.MUTED),
                   txt("field", 72, cfg.HIGGS)).arrange(RIGHT, buff=0.45).move_to(UP * 2.55)
    show(scene, calm_sea, 0.7)
    scene.play(LaggedStart(*[FadeIn(w, shift=UP * 0.12) for w in words], lag_ratio=0.35), run_time=2.0)
    cue(scene, t, beat_time(scene, 3) + 13 / PACE)
    law = eq(["m", "=", "y", r"\,", r"{v \over \sqrt{2}}"], cfg.FONT["title"])
    paint(law, {2: cfg.GOLD, 4: cfg.HIGGS})
    law_box = boxed(law, cfg.GOLD, buff=0.3).move_to(UP * 0.55)
    scene.play(FadeIn(law_box, shift=UP * 0.12), run_time=0.8)
    water.strike(0.0, 1.5, amp=0.6)
    play_in(scene, t, 4, Indicate(law[2], color=cfg.WHITE, scale_factor=1.35), run_time=1.2)

    # --- 4. The heavy messengers hold on ------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(words), FadeOut(law_box), run_time=0.5)
    ocean, sea = water, calm_sea
    drive(sea, clock, 1.0)
    pair = [hang(x, sym, cfg.WEAK, 15, 3.4, radius=0.56, up=2.0) for x, sym in ((-2.2, "W"), (2.2, "Z"))]
    scene.play(*[sea.fade(b, 1.0) for trio_ in pair for b in trio_], run_time=1.4, rate_func=smooth)
    run = Knob(0.0)
    s = np.linspace(-1.1, 1.1, 80)
    env = np.exp(-(s / 0.5) ** 2)
    light = Curve(lambda: np.column_stack([-10.5 + 21 * run.value + s, ocean.rise + 3.9 + 0.5 * env * np.cos(9 * s - 7 * clock.value), 0 * s - 1.0]),
                  cfg.PHOTON, width=5)
    light.keep_in_frame = False
    sea.add_body(light)
    cue(scene, t, beat_time(scene, 4) + 10 / PACE)
    scene.play(run.to(sea, 1.0, rate_func=linear), run_time=3.2)
    light.presence = 0.0
    safe = chip("the theory survives", cfg.GREEN).move_to(UP * 3.2)
    scene.play(FadeIn(safe, shift=DOWN * 0.1), run_time=0.6)
    play_in(scene, t, 5, *sea.turn(yaw=0.12), run_time=4.0, rate_func=smooth)

    # --- 5. Why is it on? ---------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(safe), *[sea.fade(b, 0.0) for trio_ in pair for b in trio_], run_time=0.5)
    switch = toggle(Knob(1.0), width=3.4).move_to(UP * 2.1)
    scene.play(FadeIn(switch, scale=0.9), run_time=0.8)
    ask = tracked("why is it on?", 38, cfg.WHITE).move_to(UP * 0.35)
    scene.play(FadeIn(ask), run_time=0.6)
    finish(scene, t, sea, drift=0.12, fill=lambda q: [switch.animate(rate_func=there_and_back).scale(1.07)])
