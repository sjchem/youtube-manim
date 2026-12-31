"""Scene 17 — What is a field made of? The whole journey stands in one row:
apple, atom, electron, field sheet; the first three go out and the sheet is
left alone. "No known smaller parts" appears over the dimmed sheet. A 3D globe:
a gold marker walks north to the Pole, where its arrow spins and finds no
north. The apple dissolves into a sheet and rises again: things are made of
fields. The sheet's lines fade; at each point only a flickering spread of
possible values remains. Earth and Moon with a beam between them give the
scale of one part in a trillion.
"""

from manim_scenes.common import *
from manim_scenes.field_props import *


class Scene17Answer(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "17")
    clock = Knob(0.0)

    # --- 0. All the way down ------------------------------------------------------------------------------------------------
    row = Stage((0.0, 0.2, 0.0), zoom=1.0, yaw=0.0, pitch=0.25, sway=0.02, distance=30)
    drive(row, clock, 1.0)
    apple = Apple(row, at=(-5.6, 0.0, 0.0), size=1.05, dots=5)
    apple.spin(0.5)
    atom = Atom(row, clock, at=(-2.0, 0.0, 0.0), size=0.75, dots=220, seed=17)
    ball = Ball((1.1, 0.0, 0.0), 0.3, cfg.ELECTRON, layers=20)
    ball_glow = Halo(ball, cfg.ELECTRON, reach=2.8, peak=0.35)
    patch = field_sheet(row, lambda X, Z: calm(X, Z, clock.value, 0.03) + packet(X, Z, 4.9, 0.55, width=0.55, phase=2.6 * clock.value),
                        cfg.ELECTRON, y0=-0.1, span_x=1.9, span_z=1.6, nx=34, nz=24, centre=(4.9, 0.0), width=1.6)
    groups = [apple.solid, atom.bodies(), [ball_glow, ball], [patch]]
    row.add_body(ball_glow, ball)
    for g in groups:
        hidden(*g)
    scene.add(row)
    names = [txt(n, cfg.FONT["small"], cfg.WHITE).move_to([x, -2.3, 0]) for n, x in
             (("apple", -5.6), ("atom", -2.0), ("electron", 1.1), ("field", 4.9))]
    cue(scene, t, 0.9)
    for g, n in zip(groups, names):
        scene.play(*[row.fade(b, 1.0) for b in g], FadeIn(n, shift=UP * 0.1), run_time=0.7)
        play_in(scene, t, 1, *row.turn(yaw=row.yaw + 0.02), run_time=0.25)
    cue(scene, t, 14 / PACE + 0.4)
    play_in(scene, t, 1, *[row.fade(b, 0.12) for g in groups[:3] for b in g], *[n.animate.set_opacity(0.2) for n in names[:3]],
            run_time=1.4)

    # --- 1. The honest answer ---------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    dark = Stage((0.0, -1.65, 0.0), zoom=1.15, yaw=-0.3, pitch=0.42, sway=0.03, distance=30)
    drive(dark, clock, 1.0)
    sheet = field_sheet(dark, lambda X, Z: calm(X, Z, clock.value, 0.08), cfg.ELECTRON,
                        span_x=5.8, span_z=2.45, nx=58, nz=17, opacity=0.52)
    sheet.keep_in_frame = True
    hide(scene, row, 0.6, *[FadeOut(n) for n in names])
    show(scene, dark, 0.9)
    cue(scene, t, beat_time(scene, 1) + 5 / PACE)
    answer = title_card("No known\nsmaller parts", "where the evidence stops").scale(0.88).move_to(UP * 1.6)
    scene.play(FadeIn(answer, shift=UP * 0.12), run_time=0.9)
    play_in(scene, t, 2, *dark.turn(yaw=-0.1), run_time=2.0)

    beat(scene, t, 2)
    cue(scene, t, beat_time(scene, 2) + 12 / PACE)
    hide(scene, dark, 0.6, FadeOut(answer))
    globe = Stage((0.0, -0.75, 0.0), zoom=1.2, yaw=0.0, pitch=0.55, sway=0.0, distance=18)
    drive(globe, clock, 1.0)
    R = 2.3
    ball_skin = LitSurface(sphere_grid(radius=R, rows=40, cols=80), "#2D6FA8", bands=30, gloss=0.3)
    globe.add_body(ball_skin)
    lat = Knob(0.25)
    spin = Knob(0.0)

    def surface(la, lo, r=R * 1.012):
        return r * np.stack([np.cos(la) * np.sin(lo), np.sin(la) * np.ones_like(lo), np.cos(la) * np.cos(lo)], axis=-1)

    s = np.linspace(-0.35, np.pi / 2, 50)
    for lo in np.linspace(-np.pi / 2, np.pi / 2, 9):
        line = Curve(surface(s, lo + 0 * s), cfg.CYAN, width=1.8, glow=False, opacity=0.5)
        line.bias = 3
        globe.add_body(line)
    ring = np.linspace(-np.pi, np.pi, 90)
    for la in (0.95, 1.25):
        line = Curve(surface(la + 0 * ring, ring), cfg.CYAN, width=1.8, glow=False, opacity=0.5)
        line.bias = 3
        globe.add_body(line)

    walker = Ball(lambda: surface(np.array(lat.value), np.array(0.0), R + 0.13), 0.15, cfg.GOLD, layers=16)
    walker_glow = Halo(walker, cfg.GOLD, reach=3.2, peak=0.4)
    walker.bias, walker_glow.bias = 6, 5.9

    def tip():
        la = lat.value
        north = np.array([0.0, np.cos(la), -np.sin(la)])
        turned = mu.rotation_about([0, 1, 0], spin.value) @ north
        return surface(np.array(la), np.array(0.0), R + 0.16) + 0.95 * turned

    pointer = Vector(lambda: surface(np.array(lat.value), np.array(0.0), R + 0.16), tip, cfg.WHITE, width=0.13, tip=0.32)
    globe.add_body(walker_glow, walker)
    globe.add_overlay(pointer)
    show(scene, globe, 0.6)
    scene.play(lat.to(globe, np.pi / 2), run_time=2.4, rate_func=smooth)
    play_in(scene, t, 3, spin.to(globe, 3.4 * np.pi), run_time=4.4, rate_func=rate_functions.ease_in_out_sine)

    # --- 3. Things are made of fields ------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, globe, 0.6)
    weave = Stage((0.0, -0.35, 0.0), zoom=1.12, yaw=-0.3, pitch=0.3, sway=0.03, distance=26)
    drive(weave, clock, 1.0)
    ripple = lambda X, Z: calm(X, Z, clock.value, 0.12)  # noqa: E731
    field_sheet(weave, ripple, cfg.ELECTRON, y0=-1.6, span_x=6.2, span_z=2.6, nx=66, nz=19, opacity=0.6)
    fruit = Apple(weave, at=(0.0, 0.8, 0.0), size=1.55, sheet_y=-1.6, span=(6.0, 2.5), dots=800, ripple=ripple)
    fruit.spin(0.4)
    show(scene, weave, 0.7)
    scene.play(*fruit.show_solid(0.0), fruit.show_cloud(1.0), run_time=1.0)
    scene.play(fruit.dust.to(weave, 1.0), run_time=3.8, rate_func=smooth)
    scene.play(*weave.turn(yaw=-0.1), run_time=0.7)
    scene.play(fruit.dust.to(weave, 0.0), *weave.turn(yaw=0.15), run_time=3.8, rate_func=smooth)
    play_in(scene, t, 4, *fruit.show_solid(1.0), fruit.show_cloud(0.0), run_time=1.2)

    # --- 4. No fabric: possible values, exact rules --------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, weave, 0.6)
    bare = Stage((0.0, -0.4, 0.0), zoom=1.12, yaw=-0.35, pitch=0.35, sway=0.03, distance=26)
    drive(bare, clock, 1.0)
    fabric = field_sheet(bare, lambda X, Z: calm(X, Z, clock.value, 0.14), cfg.ELECTRON, span_x=6.0, span_z=2.6, nx=61, nz=21)
    picture = chip("only a picture", cfg.MUTED).move_to(UP * 3.45)
    show(scene, bare, 0.6, FadeIn(picture))
    PX, PZ = np.meshgrid(np.linspace(-5.6, 5.6, 17), np.linspace(-2.3, 2.3, 6))
    PX, PZ = PX.ravel(), PZ.ravel()
    rng = np.random.default_rng(cfg.SEED + 17)
    layers = []
    for k in range(7):
        # A Gaussian spread of possible values above and below each point; brighter near the middle.
        z = rng.normal(0, 0.36, len(PX))
        rate, phase = rng.uniform(0.7, 1.8, len(PX)), rng.uniform(0, 6, len(PX))
        layers.append(GlowDots(lambda z=z: np.column_stack([PX, z, PZ]), cfg.ELECTRON, radius=0.055, reach=3.0,
                               alpha=lambda rate=rate, phase=phase, z=z: np.exp(-(z / 0.6) ** 2)
                               * np.clip(np.sin(rate * clock.value + phase), 0, 1)))
    dots = GlowDots(np.column_stack([PX, 0 * PX, PZ]), cfg.WHITE, radius=0.03, reach=2.0)
    hidden(*layers, dots)
    bare.add_body(*layers, dots)
    cue(scene, t, beat_time(scene, 4) + 9 / PACE)
    scene.play(bare.fade(fabric, 0.0), bare.fade(dots, 1.0), run_time=1.8)
    scene.play(FadeOut(picture), run_time=0.4)
    cue(scene, t, beat_time(scene, 4) + 24 / PACE)
    scene.play(LaggedStart(*[bare.fade(x, 1.0) for x in layers], lag_ratio=0.2), run_time=2.4)
    play_in(scene, t, 5, *bare.turn(yaw=0.0, pitch=0.42), run_time=4.0)

    # --- 5. Tested to one part in a trillion ------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, bare, 0.6)
    space = Stage((0.0, 0.2, 0.0), zoom=1.1, yaw=-0.25, pitch=0.2, sway=0.03, distance=24)
    drive(space, clock, 1.0)
    electron = Ball((0, 0, 0), 0.75, cfg.ELECTRON, layers=36)
    aura = Halo(electron, cfg.ELECTRON, reach=2.4, peak=0.3)
    loops = []
    for w in range(8):
        turn = mu.rotation_y(2 * np.pi * w / 8)
        for size in (1.5, 2.4):
            a = np.linspace(0.02, np.pi - 0.02, 60)
            r = size * np.sin(a) ** 2       # dipole field line, r = r0 sin^2(theta)
            loops.append(Curve(np.column_stack([r * np.sin(a), r * np.cos(a), 0 * a]) @ turn.T, cfg.B_FIELD, width=2, glow=False,
                               opacity=0.7))
    space.add_body(*loops, aura, electron)
    show(scene, space, 0.8)
    note = psi_note("electron magnetism · a trillionth-level test", y=-3.35)
    scene.play(FadeIn(note, shift=UP * 0.1), *space.turn(yaw=0.2), run_time=1.4)
    cue(scene, t, beat_time(scene, 5) + 23 / PACE)
    hide(scene, space, 0.5)
    sky = Stage((0.0, 0.2, 0.0), zoom=1.1, yaw=-0.3, pitch=0.18, sway=0.03, distance=24)
    drive(sky, clock, 1.0)
    rngs = rng.uniform([-9, -4, -6], [9, 5, -2], (160, 3))
    earth = LitSurface(sphere_grid((-4.6, 0, 0), 1.25, 36, 72), "#2D7FC0", bands=30, gloss=0.35)
    moon = LitSurface(sphere_grid((4.9, 0.6, 0), 0.42, 24, 48), "#B9BEC6", bands=24, gloss=0.1)
    reach = Knob(0.0)
    a, b = np.array([-3.3, 0.1, 0.0]), np.array([4.5, 0.58, 0.0])
    ray = Curve(lambda: np.array([a, a + (b - a) * max(reach.value, 0.01)]), cfg.PHOTON, width=4)
    sky.add_body(GlowDots(rngs, cfg.WHITE, radius=0.018, reach=2.0, alpha=0.7), earth, moon, ray)
    show(scene, sky, 0.6)
    scene.play(reach.to(sky, 1.0), run_time=1.3, rate_func=linear)
    half = chip("off by less than half a millimetre", cfg.GREEN).move_to(UP * 3.2)
    scene.play(FadeIn(half, shift=DOWN * 0.1), run_time=0.6)
    finish(scene, t, sky, drift=0.3)
