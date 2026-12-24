"""Scene 16 — Two plates in nothing. Two 3D metal plates sink into a trembling
sheet of empty space. Between them only standing waves that fit the gap
survive (one, two, three half-waves); outside, waves of every length run free.
Arrows push the plates together. Columns show the pressure at shrinking gaps,
1, 2, 4, 8 and 16 times as the gap halves. Last, the other description: the
charges inside the two plates flicker in step, tied by faint threads.
"""

from manim_scenes.common import *
from manim_scenes.field_props import *


class Scene16Casimir(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "16")

    # --- 0. Empty space -------------------------------------------------------------------------------------------------
    clock, sink, gap = Knob(0.0), Knob(2.25), Knob(2.6)
    stage = Stage((0.0, -0.15, 0.0), zoom=1.03, yaw=-0.45, pitch=0.32, sway=0.03, distance=24)
    drive(stage, clock, 1.0)
    vacuum = pm.VacuumField(cfg.SEED + 16)
    sheet = field_sheet(stage, lambda X, Z: 0.5 * vacuum.value(X, Z, 0.5 * clock.value), cfg.HIGGS, y0=-1.6, span_x=5.75,
                        span_z=2.25, nx=53, nz=20, heat_scale=0.8, width=1.5, opacity=0.6)
    plates = [Block(lambda s=s: np.array([s * (gap.value / 2 + 0.09), sink.value, 0.0]), (0.18, 3.0, 3.2), cfg.STEEL,
                    opacity=0.92) for s in (-1, 1)]
    for plate in plates:
        plate.presence = 0.0
    sheet.keep_in_frame = True
    stage.add_body(*plates)
    show(scene, stage, 1.0)
    play_in(scene, t, 1, *[stage.fade(p, 1.0) for p in plates], sink.to(stage, 0.2), *stage.turn(yaw=-0.3), run_time=6.8,
            rate_func=smooth)

    # --- 1. Only waves that fit ---------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(gap.to(stage, 1.9), stage.fade(sheet, 0.25), run_time=1.6)
    inside = []
    for n, y in ((1, 1.05), (2, 0.25), (3, -0.55)):
        u = np.linspace(0, 1, 50)

        def standing(n=n, y=y, u=u):
            x = (u - 0.5) * gap.value
            return np.column_stack([x, y + 0.27 * np.sin(n * np.pi * u) * np.cos((1.1 + 0.9 * n) * clock.value), 0 * u + 1.65])
        inside.append(Curve(standing, cfg.CYAN, width=5))
    rng = np.random.default_rng(cfg.SEED + 160)
    outside = []
    for side in (-1, 1):
        for y in np.linspace(1.25, -0.75, 4):
            k, w, ph = rng.uniform(1.0, 7.0), rng.uniform(1.5, 4.0), rng.uniform(0, 6)
            u = np.linspace(0, 1, 110)

            def running(side=side, y=y, k=k, w=w, ph=ph, u=u):
                x0 = side * (gap.value / 2 + 0.18)
                x = x0 + (side * 5.65 - x0) * u
                return np.column_stack([x, y + 0.17 * np.sin(k * (x - x0)) * np.cos(w * clock.value + ph), 0 * u + 1.2])
            outside.append(Curve(running, cfg.HIGGS, width=3, opacity=0.8))
    for c in (*inside, *outside):
        c.presence, c.bias = 0.0, 8
        c.keep_in_frame = True
    stage.add_body(*inside, *outside)
    cue(scene, t, beat_time(scene, 1) + 16 / PACE)
    fits = chip("only waves that fit", cfg.CYAN).move_to(UP * 3.45)
    scene.play(LaggedStart(*[stage.fade(c, 1.0) for c in inside], lag_ratio=0.3), FadeIn(fits), run_time=1.6)
    cue(scene, t, beat_time(scene, 1) + 24 / PACE)
    scene.play(LaggedStart(*[stage.fade(c, 1.0) for c in outside], lag_ratio=0.1), FadeOut(fits), run_time=1.6)
    play_in(scene, t, 2, *stage.turn(yaw=-0.1), run_time=1.2)

    # --- 2. The nudge ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    push = Knob(0.0)
    arrows = []
    for s in (-1, 1):
        for y in (0.9, -0.5):
            arrows.append(Vector(lambda s=s, y=y: np.array([s * (gap.value / 2 + 0.3 + 1.5 * push.value), y, 1.75]),
                                 lambda s=s, y=y: np.array([s * (gap.value / 2 + 0.22), y, 1.75]), cfg.GOLD, width=0.16, tip=0.4))
    hidden(*arrows)
    stage.add_overlay(*arrows)
    scene.play(*[stage.fade(a, 1.0) for a in arrows], push.to(stage, 0.45), *[stage.fade(c, 0.35) for c in outside], run_time=0.9)
    scene.play(gap.to(stage, 0.95), push.to(stage, 1.0), run_time=2.4, rate_func=rate_functions.ease_in_quad)
    times = int(round(pm.casimir_pressure(0.5) / pm.casimir_pressure(1.0)))
    law = VGroup(txt("half the gap", cfg.FONT["body"], cfg.WHITE), txt(f"{times} × the pressure", cfg.FONT["body"], cfg.GOLD))
    law.arrange(RIGHT, buff=0.5).move_to(DOWN * 3.25)
    scene.play(FadeIn(law, shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 3, *stage.turn(yaw=0.05), run_time=3.0)

    # --- 3. Measured -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, stage, 0.5, FadeOut(law))
    bars = Stage((0.0, 0.15, 0.0), zoom=1.05, yaw=-0.4, pitch=0.25, sway=0.03, distance=22)
    rise = Knob(0.0)
    for i, gain in enumerate((1, 2, 4, 8, 16)):
        # The gap a that gives this gain: P ~ 1/a^4, so a = gain^(-1/4) runs from 1 to 1/2.
        a = gain ** -0.25
        h = 4.4 * pm.casimir_pressure(a) / pm.casimir_pressure(0.5)
        x = -4.0 + 2.0 * i
        bars.add_body(Block(lambda x=x, h=h: np.array([x, -2.0 + h * rise.value / 2, 0]), (0.9, 1.0, 0.9), cfg.GOLD))
        bars.bodies[-1].h = h
        for s in (-1, 1):
            bars.add_body(Block((x + s * (0.42 * a + 0.04), -2.55, 0.0), (0.07, 0.6, 0.9), cfg.STEEL))
    for b in bars.bodies:
        if hasattr(b, "h"):
            grow_place = b.place

            def place(st, R, v, b=b, inner=grow_place):
                b.half = np.array([0.45, max(b.h * rise.value, 0.01) / 2, 0.45])
                inner(st, R, v)
            b.place = place
    show(scene, bars, 0.6)
    year = chip(f"Steve Lamoreaux, {pm.HISTORY['lamoreaux']}", cfg.WHITE).move_to(UP * 3.4 + LEFT * 3.6)
    model = chip("ideal plates · predicted pressure", cfg.MUTED).move_to(DOWN * 3.45)
    scene.play(rise.to(bars, 1.0), FadeIn(year), FadeIn(model), run_time=2.2, rate_func=smooth)
    play_in(scene, t, 4, *bars.turn(yaw=-0.15), run_time=3.6)

    # --- 4. The other picture: charges -----------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, bars, 0.5, FadeOut(year), FadeOut(model))
    pair = Stage((0.0, 0.0, 0.0), zoom=1.25, yaw=-0.55, pitch=0.25, sway=0.04, distance=20)
    drive(pair, clock, 1.0)
    for s in (-1, 1):
        pair.add_body(Block((s * 1.35, 0.0, 0.0), (0.3, 3.8, 3.8), cfg.STEEL, opacity=0.35))
    grid = np.array([[y, z] for y in np.linspace(-1.5, 1.5, 6) for z in np.linspace(-1.5, 1.5, 6)])
    ph = rng.uniform(0, 6, (36, 2))

    def charges(s):
        # Both plates share the same phases, so their charges flicker in step.
        wob = 0.16 * np.sin(2.6 * clock.value + ph)
        return np.column_stack([np.full(36, s * 1.15), grid + wob])

    def tied():
        pts = np.empty((72, 3))
        pts[0::2], pts[1::2] = charges(-1), charges(1)
        return pts

    links = Needles(tied, cfg.PHOTON, width=1.8, opacity=0.4)
    links.bias = 5
    dots = [GlowDots(lambda s=s: charges(s), cfg.ELECTRON, radius=0.07, reach=3.0) for s in (-1, 1)]
    for d in dots:
        d.bias = 6
    pair.add_body(links, *dots)
    show(scene, pair, 0.8)
    scene.play(*pair.turn(yaw=0.35), run_time=8.0)
    real = tracked("the pull is real", 34, cfg.GOLD).move_to(DOWN * 3.4)
    scene.play(FadeIn(real), run_time=0.7)
    finish(scene, t, pair, drift=0.3)
