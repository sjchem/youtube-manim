"""Scene 07 — Particles are ripples. Paul Dirac's portrait over the electron
field. The calm blue sheet is woken by one step and a single ripple, an
electron, appears and runs along it. A stadium wave (labelled analogy) sweeps
round a bowl of spectators who only stand and sit. Then the 1989
single-electron experiment: a ripple meets a wall with two openings, spreads
through both, and lands as one dot; thousands of dots, sampled from the
two-slit pattern, build stripes on the screen.
"""

from manim_scenes.common import *
from manim_scenes.field_props import *


class Scene07Ripples(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "07")

    # --- 0. Dirac ------------------------------------------------------------------------------------------------------
    clock, lump, where = Knob(0.0), Knob(0.0), Knob(-3.2)
    stage = Stage((0.0, -0.9, 0.0), zoom=1.12, yaw=-0.4, pitch=0.42, sway=0.03, distance=30)

    def height(X, Z):
        return calm(X, Z, clock.value) + lump.value * packet(X, Z, where.value, 0.95, k=2.8, width=0.7,
                                                             phase=2.6 * clock.value)

    field_sheet(stage, height, cfg.ELECTRON, span_x=6.6, span_z=2.8, nx=78, nz=23)
    drive(stage, clock, 1.0)
    face = portrait("dirac", "Paul Dirac", "1920s", height=3.7).move_to(LEFT * 5.2 + UP * 0.9)
    stage.anchor.move_to((2.6, -0.9, 0))
    stage.zoom = 0.7
    show(scene, stage, 1.0, FadeIn(face, shift=RIGHT * 0.15))
    play_in(scene, t, 1, *stage.turn(yaw=-0.25), run_time=7.5)

    # --- 1. One step up: an electron ----------------------------------------------------------------------------------------
    beat(scene, t, 1)
    name = tracked("the electron field", 34, cfg.ELECTRON).move_to(UP * 3.4)
    scene.play(FadeOut(face), stage.glide((0.0, -0.6, 0.0)), stage.zoom_to(1.12), run_time=0.8)
    scene.play(FadeIn(name), run_time=0.7)
    cue(scene, t, beat_time(scene, 1) + 10 / PACE)
    scene.play(lump.to(stage, 1.0), run_time=1.4, rate_func=rate_functions.ease_out_back)
    electron = chip("one electron", cfg.WHITE).move_to(DOWN * 3.3)
    scene.play(FadeIn(electron, shift=UP * 0.1), where.to(stage, -1.2), run_time=1.6)
    play_in(scene, t, 2, where.to(stage, 0.6), *stage.turn(yaw=0.0), run_time=2.6)

    # --- 2. A stadium wave -----------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(electron), FadeOut(name), run_time=0.5)
    scene.play(where.to(stage, 3.8), *stage.turn(yaw=0.2), run_time=4.2, rate_func=linear)
    bowl_clock = Knob(0.0)
    bowl = Stage((0.0, -0.3, 0.0), zoom=1.05, yaw=0.0, pitch=0.62, sway=0.05, distance=24)
    drive(bowl, bowl_clock, 1.0)
    pitch_field = Disc((0, -0.9, 0), 2.0, "#2F7D4F", opacity=0.35)
    bowl.add_body(pitch_field)
    ring_angles = np.linspace(0, 2 * np.pi, 84, endpoint=False)

    def lift_of(a):
        return np.exp(-((a - 1.5 * bowl_clock.value + np.pi) % (2 * np.pi) - np.pi) ** 2 / 0.13)

    for r in range(6):
        def seats(r=r):
            up = lift_of(ring_angles)
            rad = 2.6 + 0.42 * r
            return np.column_stack([1.25 * rad * np.cos(ring_angles), -0.8 + 0.30 * r + 0.42 * up,
                                    0.85 * rad * np.sin(ring_angles)])
        still = GlowDots(seats, mu.mix(cfg.ELECTRON, cfg.PANEL_2, 0.35), radius=0.07, reach=1.6,
                         alpha=lambda: (lift_of(ring_angles) < 0.35).astype(float))
        risen = GlowDots(seats, cfg.WHITE, radius=0.09, reach=3.0, alpha=lambda: (lift_of(ring_angles) >= 0.35).astype(float))
        risen.bias = 2.0
        bowl.add_body(still, risen)
    hide(scene, stage, 0.7)
    show(scene, bowl, 0.8)
    analogy = chip("analogy", cfg.MUTED, cfg.FONT["tiny"]).move_to(LEFT * 6.2 + DOWN * 3.2)
    scene.play(FadeIn(analogy), run_time=0.4)
    play_in(scene, t, 3, *bowl.turn(yaw=0.25, pitch=0.5), run_time=8.0)

    # --- 3. One electron at a time ------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, bowl, 0.6, FadeOut(analogy))
    lab_clock, shot, hits = Knob(0.0), Knob(-1.0), Knob(0.0)
    lab = Stage((0.0, -0.3, 0.0), zoom=1.1, yaw=-0.55, pitch=0.42, sway=0.0, distance=26)
    drive(lab, lab_clock, 1.0)
    slit = 0.62
    wall = [Block((0.0, 0.2, z), (0.14, 1.9, w), cfg.STEEL, opacity=0.9) for z, w in
            ((0.0, 2 * slit - 0.36), (1.95, 2 * (1.95 - slit) - 0.36), (-1.95, 2 * (1.95 - slit) - 0.36))]
    screen_x = 4.4
    samples = pm.double_slit_samples(1500, cfg.SEED + 7)
    rng = np.random.default_rng(cfg.SEED + 8)
    spots = np.column_stack([np.full(1500, screen_x + 0.06), rng.uniform(-0.75, 1.55, 1500), samples * 0.98])
    keep = np.abs(spots[:, 2]) < 3.0
    spots = spots[keep]
    screen = Block((screen_x + 0.12, 0.4, 0.0), (0.08, 2.7, 6.3), "#22304A", edge=cfg.CYAN)
    dots = GlowDots(lambda: spots[:int(hits.value)], cfg.ELECTRON, radius=0.038, reach=2.6)
    screen.bias, dots.bias = -3.0, 3.0

    def travelling(X, Z):
        """A packet runs to the wall; past it, two circular waves overlap (their sum gives the stripes)."""
        s = shot.value
        if s < 0:
            return calm(X, Z, lab_clock.value, 0.02)
        x = -4.6 + 9.2 * s
        env = np.exp(-((X - x) / 0.85) ** 2)
        before = np.cos(5.2 * (X - x)) * env * np.exp(-(Z / 1.3) ** 2)
        r1, r2 = np.hypot(X, Z - slit), np.hypot(X, Z + slit)
        after = (np.cos(5.2 * (r1 - x)) * np.exp(-((r1 - x) / 0.85) ** 2) + np.cos(5.2 * (r2 - x)) * np.exp(-((r2 - x) / 0.85) ** 2)) * 0.6
        return 0.34 * np.where(X < 0, before, after) + calm(X, Z, lab_clock.value, 0.015)

    water = field_sheet(lab, travelling, cfg.ELECTRON, y0=-0.75, span_x=4.45, span_z=2.9, nx=90, nz=41, width=1.5,
                        opacity=0.55, heat_scale=0.3)
    water.bias = -2.0
    gun = Drum((-4.9, -0.4, 0.0), 0.32, 0.5, cfg.GRAY, axis=(1, 0, 0), sectors=2)
    lab.add_body(*wall, screen, dots, gun)
    show(scene, lab, 0.9)
    year = chip(f"{pm.HISTORY['tonomura']}: one electron at a time", cfg.WHITE).move_to(UP * 3.45)
    scene.play(FadeIn(year), run_time=0.6)
    shot.value = 0.0
    scene.play(shot.to(lab, 1.0), run_time=3.8, rate_func=linear)
    shot.value, hits.value = -1.0, 1
    play_in(scene, t, 4, *lab.turn(yaw=-0.62), run_time=3.0)

    # --- 4. Dot after dot, stripes ----------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    shot.value = 0.0
    scene.play(shot.to(lab, 1.0), run_time=1.5, rate_func=linear)
    shot.value, hits.value = -1.0, 2
    scene.play(hits.to(lab, 60), FadeOut(year), run_time=1.8, rate_func=rate_functions.ease_in_quad)
    play_in(scene, t, 5, hits.to(lab, len(spots)), *lab.turn(yaw=-1.0, pitch=0.25), lab.zoom_to(1.1), run_time=5.4)

    # --- 5. A ripple can -----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(*[lab.fade(b, 0.12) for b in wall], lab.fade(water, 0.0), lab.fade(gun, 0.0),
               *lab.turn(yaw=-1.35, pitch=0.1), lab.zoom_to(1.16), lab.glide((0.0, 0.15, 0.0)), run_time=2.0)
    note = psi_note("simulated dots · wave pattern", y=-3.3)
    scene.play(FadeIn(note, shift=UP * 0.1), run_time=0.6)
    finish(scene, t, lab, drift=-0.12)
