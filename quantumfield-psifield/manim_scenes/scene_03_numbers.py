"""Scene 03 — A number at every point. A glowing room: a cold blue window wall
on the left, a warm heater on the right, and a sheet of points between them
coloured by temperature. The points lift into a landscape (value = height).
Then the wind: arrows of changing length and direction sweep over the same
floor. The air drains away and both fields vanish with it, leaving an empty
floor; a yellow ghost of a wave with nothing under it poses the puzzle.
"""

from manim_scenes.common import *
from manim_scenes.field_props import *


class Scene03Numbers(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "03")

    # --- 0. The room ----------------------------------------------------------------------------------------
    clock, lift, air = Knob(0.0), Knob(0.0), Knob(1.0)
    stage = Stage((0.0, -0.5, 0.0), zoom=1.12, yaw=-0.5, pitch=0.5, sway=0.03, distance=26)
    stage.add_body(Grid((0, -1.2, 0), (1, 0, 0), (0, 0, 1), (-5, 5), (-2.6, 2.6), step=1.0, opacity=0.35))
    window = Block((-5.25, 0.3, 0.0), (0.12, 2.6, 3.4), cfg.COLD, opacity=0.55)
    heater = Block((5.25, -0.5, 0.0), (0.3, 1.3, 3.0), cfg.WARM, opacity=0.95)
    ribs = [Block((5.05, -0.5, z), (0.16, 1.2, 0.18), mu.mix(cfg.WARM, cfg.WHITE, 0.3)) for z in np.linspace(-1.2, 1.2, 6)]
    stage.add_body(window, heater, *ribs)
    X, Z = np.meshgrid(np.linspace(-4.7, 4.7, 27), np.linspace(-2.2, 2.2, 11))
    T = pm.room_temperature(X / 4.7, Z / 2.2)
    bins = 7
    dots = []
    for k in range(bins):
        chosen = np.clip((T * bins).astype(int), 0, bins - 1) == k
        color = mu.mix(cfg.COLD, cfg.WHITE, k / 3 * 0.6) if k <= 3 else mu.mix(cfg.WHITE, cfg.WARM, (k - 3) / 3)

        def where(c=chosen):
            y = -1.0 + lift.value * (2.3 * T[c] - 0.1) + 0.05 * np.sin(2 * clock.value + 1.7 * X[c] + Z[c])
            return np.column_stack([X[c], y, Z[c]])
        dots.append(GlowDots(where, color, radius=0.065, reach=2.6, alpha=lambda: air.value))
    hidden(*dots)
    stage.add_body(*dots)
    drive(stage, clock, 1.0)
    show(scene, stage, 1.3)
    scene.play(LaggedStart(*[stage.fade(d, 1.0) for d in dots], lag_ratio=0.25), run_time=4.0)
    play_in(scene, t, 1, *stage.turn(yaw=-0.25), run_time=5.0)

    # --- 1. A field: a value everywhere -----------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(lift.to(stage, 1.0), run_time=2.4)
    note = psi_note("field: a value at every point in space", y=-3.35)
    scene.play(FadeIn(note, shift=UP * 0.1), run_time=0.7)
    play_in(scene, t, 2, *stage.turn(yaw=0.2, pitch=0.38), run_time=6.4)

    # --- 2. Wind: strength and direction -------------------------------------------------------------------------
    beat(scene, t, 2)
    arrows = []
    gust = Knob(0.0)
    for x in np.linspace(-4.2, 4.2, 9):
        for z in (-1.8, -0.6, 0.6, 1.8):
            def ends(x=x, z=z):
                a = 0.75 * np.sin(0.7 * x + 0.9 * clock.value) + 0.35 * z * np.cos(0.5 * x)
                size = (0.42 + 0.28 * np.sin(0.9 * x - 1.3 * clock.value + z)) * gust.value * air.value
                return size * np.array([np.cos(a), 0.0, np.sin(a)])
            arrows.append(Vector(lambda x=x, z=z, e=ends: np.array([x, -0.3, z]) - e(),
                                 lambda x=x, z=z, e=ends: np.array([x, -0.3, z]) + e(), cfg.CYAN, width=0.055, tip=0.2,
                                 glow=False))
    stage.add_overlay(*arrows)
    scene.play(FadeOut(note), *[stage.fade(d, 0.0) for d in dots], run_time=0.7)
    scene.play(gust.to(stage, 1.0), *stage.turn(pitch=0.62), run_time=1.6)
    play_in(scene, t, 3, *stage.turn(yaw=0.4), run_time=6.5)

    # --- 3. Both are made of air ------------------------------------------------------------------------------------
    beat(scene, t, 3)
    for d in dots:
        d.alpha = lambda: 0.75 * air.value
    scene.play(*[stage.fade(d, 1.0) for d in dots], *stage.turn(yaw=0.2, pitch=0.5), run_time=2.0)
    cue(scene, t, beat_time(scene, 3) + 13 / PACE)
    scene.play(air.to(stage, 0.0), stage.fade(window, 0.3), stage.fade(heater, 0.3),
               *[stage.fade(r, 0.3) for r in ribs], run_time=2.2)

    # --- 4. The puzzle -------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    for d in dots:
        d.presence = 0.0
    puzzle = chip("a field with nothing underneath?", cfg.WHITE, cfg.FONT["body"]).move_to(UP * 2.9)
    ghost = field_sheet(stage, lambda X, Z: 0.42 * np.sin(1.5 * X - 2.2 * clock.value) * np.cos(0.7 * Z), cfg.PHOTON,
                        y0=0.2, span_x=4.6, span_z=2.2, nx=48, nz=15, presence=0.0, heat_scale=0.7)
    scene.play(FadeIn(puzzle, shift=DOWN * 0.1), run_time=0.8)
    scene.play(stage.fade(ghost, 1.0), run_time=1.5)
    finish(scene, t, stage, drift=0.3)
