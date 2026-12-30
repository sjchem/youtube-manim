"""Scene 13 — Your turn. A sodium surface under a bright rain of green photons.
After a countdown, 1240 / 500 = 2.48 eV: every column stops just under the sheet
at 2.75 eV, so nothing comes out. Then violet, and a second countdown: the columns
break through by 0.35 eV, so the stopping voltage is 0.35 V.
"""

from manim_scenes.photo_props import *

NA, GREEN, VIO = pm.SODIUM, pm.GREEN, pm.VIOLET
SIDE = 4.7


class Scene13YourTurn(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "13", "Your turn")
    clock = Clock(scene, 0.0)
    nm = Knob(GREEN.nm)
    hue = lambda: rgb_hex(nm())
    stage = Stage(at=[-3.2, -2.25, 0], zoom=1.3, yaw=0.5, pitch=0.28, distance=22, sway=0.06)
    grid = lambda: pm.FIELD.rain(nm(), clock(), rate=15.0, seed=6)
    field = stage.add_body(EnergyField(grid, NA.phi, hue, scale=0.8))
    rng = np.random.default_rng(cfg.SEED + 41)
    xz, off = rng.uniform(-1.9, 1.9, (22, 2)), rng.uniform(0, 1, 22)
    fall = Clock(scene)
    stage.add_body(Packets(lambda: np.column_stack([xz[:, 0], 4.3 * (1 - (fall() * 0.8 + off) % 1.0), xz[:, 1]]), [0, -1, 0], hue, length=0.6, amp=0.11))

    # --- 0. sodium and a bright green light -----------------------------------------------------------------------------------
    cue(scene, t, 1.6)
    show(scene, stage, 0.8)
    given = VGroup(txt("sodium", cfg.FONT["body"], cfg.SODIUM), txt(f"price: {fx(NA.phi, 2)} eV", cfg.FONT["body"], cfg.PRICE),
                   txt(f"green light: {fx(GREEN.nm)} nm", cfg.FONT["body"], rgb_hex(GREEN.nm))).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([SIDE, 1.9, 0])
    cue(scene, t, 3.0)
    scene.play(FadeIn(given[:2]), run_time=0.6)
    cue(scene, t, 7.0)
    scene.play(FadeIn(given[2]), run_time=0.6)
    ask = txt("Any electrons?", cfg.FONT["section"], cfg.GOLD).move_to([SIDE, -0.35, 0])
    cue(scene, t, beat_time(scene, 1) - 6.4)
    scene.play(FadeIn(ask), run_time=0.6)
    cue(scene, t, beat_time(scene, 1) - 5.3)
    countdown(scene, [SIDE, -2.0, 0], 5)

    # --- 1. too little -----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clock.rate = 1.0
    work = eq([r"{1240", r"\over", rf"{fx(GREEN.nm)}}}", "=", fx(GREEN.photon, 2), r"\ \text{eV}"], cfg.FONT["body"]).move_to([SIDE, -0.6, 0])
    work[2].set_color(rgb_hex(GREEN.nm))
    scene.play(FadeOut(ask), run_time=0.35)
    scene.play(FadeIn(work), run_time=0.6)
    less = eq([fx(GREEN.photon, 2), "<", fx(NA.phi, 2)], cfg.FONT["section"]).move_to([SIDE, -2.0, 0])
    paint(less, {0: rgb_hex(GREEN.nm), 2: cfg.PRICE})
    cue(scene, t, beat_time(scene, 1) + 4.6)
    scene.play(FadeIn(less), run_time=0.6)
    none = result_label("no electrons", cfg.RED, cfg.FONT["body"]).move_to([SIDE, -3.05, 0])
    cue(scene, t, beat_time(scene, 1) + 7.4)
    scene.play(FadeIn(none), run_time=0.6)

    # --- 2. violet --------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(work), FadeOut(less), FadeOut(none), FadeOut(given[2]), run_time=0.4)
    clock.rate, clock.t = 0.0, 0.0
    violet = txt(f"violet light: {fx(VIO.nm)} nm", cfg.FONT["body"], mu.mix(rgb_hex(VIO.nm), cfg.WHITE, 0.25)).move_to(given[2], aligned_edge=LEFT)
    scene.play(nm.to(stage, VIO.nm), FadeIn(violet), run_time=0.8)
    ask2 = eq(r"V_0 = \;?", cfg.FONT["title"], cfg.VOLTS).move_to([SIDE, -0.35, 0])
    scene.play(FadeIn(ask2), run_time=0.5)
    cue(scene, t, beat_time(scene, 3) - 5.2)
    countdown(scene, [SIDE, -2.0, 0], 5)

    # --- 3. what is left ----------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clock.rate = 1.0
    left = pm.k_max(VIO.nm, NA)
    diff = eq([fx(VIO.photon, 2), "-", fx(NA.phi, 2), "=", fx(left, 2)], cfg.FONT["body"]).move_to([SIDE, -0.6, 0])
    paint(diff, {0: mu.mix(rgb_hex(VIO.nm), cfg.WHITE, 0.25), 2: cfg.PRICE, 4: cfg.KINETIC})
    scene.play(FadeOut(ask2), run_time=0.35)
    scene.play(FadeIn(diff), run_time=0.6)
    answer = boxed(eq(rf"V_0 = {fx(left, 2)}\ \text{{V}}", cfg.FONT["section"], cfg.VOLTS), cfg.GOLD).move_to([SIDE, -2.2, 0])
    cue(scene, t, beat_time(scene, 3) + 4.0)
    scene.play(FadeIn(answer, shift=UP * 0.1), run_time=0.7)
    finish(scene, t, stage)
