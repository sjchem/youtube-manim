"""Scene 05 — The gas spreads itself. A projected 3D glass box (``gas_box_stage``)
holds a hundred cyan molecules (``pm.EXPANSION``: seeded straight-line flight
with exact wall reflection) behind a glass partition; the left floor is
tinted and a live readout counts the molecules on the left: 100. The
partition fades away; the gas spreads through the box while the readout
settles and wobbles near 50 and the camera turns. Chips: "no force pushes
it" and "just far more arrangements". Then "◀ every velocity reversed": the
recorded film plays backwards at the same speed — exactly what the
time-reversible integrator does when every velocity is flipped (checked in
``verify()``) — and the gas gathers itself back into the left half; the
partition returns. Last: "allowed — but needs perfect coordination", and
"overwhelmingly unlikely by chance: the statistical heart of entropy".
"""

from manim_scenes.lesson_flow import *

E = pm.EXPANSION


class Scene05Spread(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "05", "The gas spreads itself")

    # --- 0. a hundred molecules behind a wall ---------------------------------------------------------------------------
    stage, box = gas_box_stage(at=[-1.7, -0.35, 0], zoom=1.45, yaw=0.38, pitch=0.32)
    show(scene, stage, 1.0)
    count = readout(r"N_{\text{left}}=", lambda: E.left_count(box.time()), 0, "", cfg.GAS, size=56)
    count.move_to([5.1, 2.5, 0])
    total = txt(f"of {E.n}", cfg.FONT["small"], cfg.MUTED).move_to([5.1, 1.75, 0])
    scene.play(FadeIn(count), FadeIn(total), run_time=0.6)
    scene.play(box.time.to(stage, E.confined, rate_func=linear), *stage.turn(yaw=0.5), run_time=E.confined)
    play_in(scene, t, 1, Wait(), run_time=0.3)

    # --- 1. lift the partition -------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    lift = chip("partition removed", cfg.GLASS, cfg.FONT["small"]).move_to([5.1, 0.6, 0])
    play_in(scene, t, 2, stage.fade(box.wall, 0.0), FadeIn(lift), run_time=1.4)

    # --- 2. the gas spreads; the count settles near fifty -------------------------------------------------------------------
    beat(scene, t, 2)
    mid = E.confined + 0.5 * E.free
    scene.play(box.time.to(stage, mid, rate_func=linear), stage.fade(box.left_tint, 0.35), *stage.turn(yaw=0.72),
               FadeOut(lift), run_time=0.5 * E.free)
    near = result_label(f"≈ {E.n // 2}", cfg.GOLD, cfg.FONT["section"]).move_to([5.1, 0.6, 0])
    play_in(scene, t, 3, FadeIn(near, shift=UP * 0.1), run_time=0.6)

    # --- 3. no force, just more arrangements --------------------------------------------------------------------------------
    beat(scene, t, 3)
    no_force = lines("no force", "pushes it", color=cfg.WHITE, size=cfg.FONT["body"]).move_to([5.1, -0.8, 0])
    ways = lines("just far more", "arrangements", color=cfg.GOLD, size=cfg.FONT["body"]).move_to([5.1, -0.8, 0])
    scene.play(box.time.to(stage, E.total, rate_func=linear), *stage.turn(yaw=0.95, pitch=0.36),
               Succession(FadeIn(no_force, run_time=0.6), Wait(2.4), FadeOut(no_force, run_time=0.35),
                          FadeIn(ways, run_time=0.6)), run_time=0.5 * E.free)
    play_in(scene, t, 4, Wait(), run_time=0.2)

    # --- 4. every velocity reversed ----------------------------------------------------------------------------------------
    beat(scene, t, 4)
    back = chip("◀  every velocity reversed", cfg.GOLD, cfg.FONT["small"]).move_to([4.7, -2.9, 0])
    scene.play(FadeOut(ways), FadeOut(near), FadeIn(back), run_time=0.5)
    scene.play(box.time.to(stage, E.confined, rate_func=linear), *stage.turn(yaw=0.6, pitch=0.32), run_time=E.free)
    play_in(scene, t, 5, stage.fade(box.wall, 1.0), run_time=0.5)

    # --- 5. allowed, but never by chance ---------------------------------------------------------------------------------------
    beat(scene, t, 5)
    allowed = lines("allowed, but needs", "perfect coordination", color=cfg.WHITE, size=cfg.FONT["body"])
    allowed.move_to([4.6, 0.3, 0])
    scene.play(FadeOut(back), FadeIn(allowed, shift=UP * 0.1), run_time=0.7)
    scene.wait(3.0)
    heart = VGroup(txt("overwhelmingly unlikely", cfg.FONT["body"], cfg.GOLD),
                   result_label("the heart of entropy", cfg.ENTROPY, cfg.FONT["section"])).arrange(DOWN, buff=0.25)
    heart.move_to([4.4, -1.6, 0])
    fit_width(heart, 6.0)
    scene.play(FadeIn(heart, shift=UP * 0.1), run_time=0.8)
    count.clear_updaters()
    finish(scene, t, stage)
