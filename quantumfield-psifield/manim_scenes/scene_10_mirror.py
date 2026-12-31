"""Scene 10 — Mirror ripples. Dirac's portrait beside the electron field, where a
blue ripple rises with a coral twin that dips when it rises. A 3D cloud
chamber: droplets condense along a coral track that curls the "wrong" way next
to an ordinary blue one (Anderson, 1932). The twins ride the same sheet, meet,
vanish, and two packets of gamma light fly apart. The apple glows from inside
as one potassium atom spits out a positron. Last, sheet after coloured sheet
opens: how many fields are there?
"""

from manim_scenes.common import *
from manim_scenes.field_props import *


class Scene10Mirror(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "10")

    # --- 0. A twin in the equation --------------------------------------------------------------------------------------------
    clock, twin, gap, alive = Knob(0.0), Knob(0.0), Knob(2.0), Knob(1.0)
    stage = Stage((2.3, -0.5, 0.0), zoom=0.8, yaw=-0.35, pitch=0.4, sway=0.03, distance=28)
    drive(stage, clock, 1.0)

    def height(X, Z):
        c = clock.value
        return (calm(X, Z, c, 0.03) + alive.value * packet(X, Z, -gap.value, 0.85, k=2.8, width=0.7, phase=2.6 * c)
                - alive.value * twin.value * packet(X, Z, gap.value, 0.85, k=-2.8, width=0.7, phase=2.6 * c))

    field_sheet(stage, height, cfg.ELECTRON, span_x=5.6, span_z=2.5, nx=68, nz=21)
    coral = ripple_patch(stage, lambda: (gap.value, 0.0), height, cfg.POSITRON)
    face = portrait("dirac", "Paul Dirac", "1928", height=3.6).move_to(LEFT * 5.4 + UP * 0.3)
    show(scene, stage, 0.9, FadeIn(face, shift=RIGHT * 0.15))
    cue(scene, t, 11 / PACE)
    scene.play(twin.to(stage, 1.0), run_time=1.6)
    play_in(scene, t, 1, *stage.turn(yaw=-0.1), run_time=4.0)

    # --- 1. Anderson's cloud chamber ----------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(stage.fade(stage, 0.0), FadeOut(face), run_time=0.6)
    chamber = Stage((0.0, 0.0, 0.0), zoom=1.2, yaw=-0.4, pitch=0.3, sway=0.04, distance=22)
    drive(chamber, clock, 1.0)
    chamber.add_body(Drum((0, 0, -0.5), 2.75, 0.3, "#182338", sectors=2, stripe="#182338", rim=cfg.CYAN, opacity=0.8))
    rng = np.random.default_rng(cfg.SEED + 11)
    fog = rng.uniform(-1, 1, (260, 3))
    fog = fog[np.hypot(fog[:, 0], fog[:, 1]) < 1] * [2.6, 2.6, 0.3]
    chamber.add_body(GlowDots(lambda: fog + 0.05 * np.sin(clock.value + fog[:, ::-1] * 5), cfg.GRAY, radius=0.015, reach=2.0, alpha=0.5))
    grow = [Knob(0.0), Knob(0.0)]
    names = []
    for knob, sign, color in ((grow[0], 1, cfg.ELECTRON), (grow[1], -1, cfg.POSITRON)):
        s = np.linspace(0, 1, 90)
        bend = 1.15
        x = sign * (2.3 * (1 - np.cos(bend * s)) + 0.15)
        y = -2.4 + 4.6 * np.sin(bend * s) / np.sin(bend)
        track = np.column_stack([x, y, 0 * s]) + rng.normal(0, 0.025, (90, 3))
        # the crossing point of the two tracks is the foot of the chamber
        drops = GlowDots(lambda tr=track, k=knob: tr[:max(1, int(90 * k.value))], color, radius=0.05, reach=2.8,
                         alpha=lambda k=knob: float(k.value > 0.01))
        drops.bias = 5
        chamber.add_body(drops)
        names.append(txt("electron" if sign > 0 else "positron", cfg.FONT["small"], color).move_to([sign * 5.2, 2.0, 0]))
    show(scene, chamber, 0.8)
    scene.play(grow[0].to(chamber, 1.0), FadeIn(names[0]), run_time=1.6, rate_func=linear)
    scene.play(grow[1].to(chamber, 1.0), FadeIn(names[1]), run_time=1.6, rate_func=linear)
    year = chip(f"Carl Anderson, {pm.HISTORY['anderson']}", cfg.WHITE).move_to(DOWN * 3.55)
    scene.play(FadeIn(year), run_time=0.6)
    play_in(scene, t, 2, *chamber.turn(yaw=0.1), run_time=4.6)

    # --- 2. Same field, other ripple -------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, chamber, 0.6, *[FadeOut(m) for m in (*names, year)])
    stage.anchor.move_to((0.0, -0.5, 0.0))
    stage.zoom, stage.yaw = 1.15, -0.3
    gap.value = 3.4
    scene.play(stage.fade(stage, 1.0), run_time=0.8)
    play_in(scene, t, 3, *stage.turn(yaw=-0.05, pitch=0.45), gap.to(stage, 2.9), run_time=5.8)

    # --- 3. They meet -------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    fly, flash = Knob(0.0), Knob(0.0)
    s = np.linspace(-1.1, 1.1, 80)
    rays = []
    for sign in (1, -1):
        d = mu.unit([sign * 1.0, 0.42 * sign, 0.0])

        def ray(d=d, sign=sign):
            c = d * 5.6 * fly.value + [0, 0.4, 0]
            wave = 0.42 * np.exp(-(s / 0.5) ** 2) * np.cos(12 * s - 6 * clock.value)
            return c + np.outer(s, d) + np.outer(wave, [-d[1], d[0], 0])
        rays.append(Curve(ray, cfg.PHOTON, width=6))
    burst = GlowDots(np.array([[0.0, 0.4, 0.0]]), cfg.PHOTON, radius=0.35, reach=5.0, alpha=lambda: flash.value)
    hidden(*rays)
    for r in (*rays, burst):
        r.bias = 20
    stage.add_body(*rays, burst)
    scene.play(gap.to(stage, 0.15), run_time=2.2, rate_func=rate_functions.ease_in_quad)
    scene.play(alive.to(stage, 0.0), flash.to(stage, 1.0), stage.fade(coral, 0.0), run_time=0.3)
    scene.play(flash.to(stage, 0.0), *[stage.fade(r, 1.0) for r in rays], fly.to(stage, 0.45), run_time=1.0, rate_func=linear)
    scene.play(fly.to(stage, 0.8), run_time=1.4, rate_func=linear)
    play_in(scene, t, 4, fly.to(stage, 1.3), *[stage.fade(r, 0.0) for r in rays], run_time=1.8, rate_func=linear)

    # --- 4. Antimatter in your apple --------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stage, 0.6)
    fruit = Stage((0.0, 0.25, 0.0), zoom=1.15, yaw=-0.3, pitch=0.3, sway=0.03)
    drive(fruit, clock, 1.0)
    apple = Apple(fruit, size=1.95)
    apple.spin(0.4)
    out = Knob(0.0)
    path = np.array([0.35, 0.1, 1.0])
    heading = mu.unit([1.0, 0.35, 0.35])
    spark = Ball(lambda: path + heading * 4.6 * out.value, 0.13, cfg.POSITRON, layers=12)
    glow = Halo(spark, cfg.POSITRON, reach=5.0, peak=0.6)
    trail = Curve(lambda: np.array([path, path + heading * (4.6 * out.value + 0.01)]), cfg.POSITRON, width=3, opacity=0.7)
    for b in (spark, glow, trail):
        b.presence = 0.0
        b.bias = 12
    fruit.add_body(trail, glow, spark)
    show(scene, fruit, 0.8)
    scene.play(*[fruit.fade(b, 0.55) for b in apple.solid], apple.show_cloud(0.8), run_time=1.2)
    cue(scene, t, beat_time(scene, 4) + 12 / PACE)
    note = psi_note(f"potassium-40: about {rd.fixed(pm.apple_positrons_per_day(), 0)} positrons a day in one apple", y=-3.25)
    scene.play(FadeIn(note, shift=UP * 0.1), run_time=0.6)
    scene.play(*[fruit.fade(b, 1.0) for b in (spark, glow)], run_time=0.5)
    trail.presence = 1.0
    play_in(scene, t, 5, out.to(fruit, 1.0), run_time=2.4, rate_func=rate_functions.ease_out_cubic)
    play_in(scene, t, 5, *[fruit.fade(b, 0.0) for b in (spark, glow, trail)], run_time=0.8)

    # --- 5. How many fields? --------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, fruit, 0.5, FadeOut(note))
    many = Stage((0.0, -0.1, 0.0), zoom=1.0, yaw=-0.3, pitch=0.35, sway=0.02, distance=45)
    drive(many, clock, 1.0)
    sheets = []
    for i, color in enumerate((cfg.ELECTRON, cfg.PHOTON, cfg.QUARK, cfg.GLUON, cfg.HIGGS)):
        sheets.append(field_sheet(many, lambda X, Z, i=i: calm(X, Z, clock.value + 2 * i, 0.10) + packet(
            X, Z, -3 + 1.5 * i, 0.4, phase=2 * clock.value), color, y0=-2.2 + 1.1 * i, span_x=5.4, span_z=1.9, nx=50, nz=11,
            presence=0.0, width=1.5, opacity=0.6))
    scene.add(many)
    scene.play(LaggedStart(*[many.fade(m, 1.0) for m in sheets], lag_ratio=0.3), run_time=2.0)
    finish(scene, t, many, drift=0.3)
