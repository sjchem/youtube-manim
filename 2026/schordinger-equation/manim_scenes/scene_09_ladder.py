"""Scene 09 — The ladder. In a glass box turning in 3D, the three standing waves hang as
sheets at the heights of their energies, 1 : 4 : 9. The gap below the lowest one shows
that a trapped electron is never still. The formula E = n²h²/8mL² arrives beside the
box, L² is marked, and when the box shrinks a little the whole ladder climbs.
"""

from manim_scenes.sch_props import *

UNIT, WIDE, DEEP = 0.50, 4.6, 0.95       # screen units per E₁; box width for L = 1; half depth


class Scene09Ladder(Scene):
    def construct(self) -> None:
        play_scene(self)


def sheet(n: int, length: float, columns: int = 41, rows: int = 7) -> np.ndarray:
    """ψₙ as a sheet at the height of its energy, for a box ``length`` (in units of the first box)."""
    u = np.linspace(0, 1, columns)
    z = np.linspace(-DEEP, DEEP, rows)
    U, Z = np.meshgrid(u, z)
    return np.dstack([(U - 0.5) * WIDE * length, height(n, length) + 0.40 * np.sin(n * np.pi * U), Z])


def height(n: int, length: float) -> float:
    return UNIT * pm.Box(length).energy(n) / pm.BOX.energy(1)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "09")
    length = Knob(1.0)
    s = Stage(at=[0.0, -2.75, 0], zoom=1.08, yaw=-0.55, pitch=0.20, distance=22, sway=0.05)
    top = Knob(5.6)
    w = lambda side: side * WIDE * length() / 2
    for side in (-1, 1):
        s.add_body(LiveFace(lambda side=side: np.array([[w(side), 0, -DEEP], [w(side), top(), -DEEP], [w(side), top(), DEEP], [w(side), 0, DEEP]]), cfg.WALL, 0.16, 0.8))
    s.add_body(LiveFace(lambda: np.array([[w(-1), 0, -DEEP], [w(1), 0, -DEEP], [w(1), 0, DEEP], [w(-1), 0, DEEP]]), cfg.MUTED, 0.14, 0.7))
    waves, levels = [], []
    for n in (1, 2, 3):
        levels.append(s.add_body(LiveFace(lambda n=n: np.array([[w(-1), height(n, length()), -DEEP], [w(1), height(n, length()), -DEEP], [w(1), height(n, length()), DEEP], [w(-1), height(n, length()), DEEP]]), cfg.TOTAL, 0.10, 0.75)))
        waves.append(s.add_body(Mesh(lambda n=n: sheet(n, length()), cfg.ELECTRON, heat=lambda n=n: np.abs(np.sin(n * np.pi * np.linspace(0, 1, 41)))[None, :].repeat(7, 0) * 0.8, width=2.3, opacity=0.9)))
    hidden(*waves, *levels)
    tags = [s.add_overlay(Tag(txt(f"{n} half-wave" + ("s" if n > 1 else ""), cfg.FONT["small"], cfg.ELECTRON), lambda n=n: np.array([w(1), height(n, length()), 0]), RIGHT * 1.75 + UP * 0.05)) for n in (1, 2, 3)]
    hidden(*tags)

    # --- 0. one, two, three loops -------------------------------------------------------------------------------
    show(scene, s, 0.9)
    for k, at in enumerate((4.8, 6.1, 7.4)):
        cue(scene, t, at)
        scene.play(s.fade(waves[k], 1.0), s.fade(levels[k], 1.0), s.fade(tags[k], 1.0), run_time=0.8)
    play_in(scene, t, 1, *s.turn(yaw=-0.25, rate_func=linear), run_time=2.6)

    # --- 1. uneven steps ----------------------------------------------------------------------------------------
    beat(scene, t, 1)
    times = [s.add_overlay(Tag(eq(rf"\times {n * n}" if n > 1 else "E_1", cfg.FONT["section"], cfg.TOTAL), lambda n=n: np.array([w(-1), height(n, length()), 0]), LEFT * 1.2)) for n in (1, 2, 3)]
    hidden(*times)
    scene.play(s.fade(times[0], 1.0), run_time=0.6)
    cue(scene, t, beat_time(scene, 1) + 4.2)
    scene.play(s.fade(times[1], 1.0), run_time=0.6)
    cue(scene, t, beat_time(scene, 1) + 6.6)
    scene.play(s.fade(times[2], 1.0), run_time=0.6)
    play_in(scene, t, 2, *s.turn(yaw=0.12, rate_func=linear), run_time=3.0)

    # --- 2. never still -----------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(*stage_fade(s, [waves[1], waves[2], levels[1], levels[2]], 0.0), *stage_fade(s, [tags[1], tags[2], times[1], times[2]], 0.0), run_time=0.6)
    gap = s.add_overlay(Vector(lambda: np.array([0, 0, DEEP]), lambda: np.array([0, height(1, length()), DEEP]), cfg.WHITE, width=0.12, tip=0.22))
    hidden(gap)
    scene.play(s.fade(gap, 1.0), s.zoom_to(1.42), s.glide([0, -2.25, 0]), top.to(s, 3.55), run_time=1.6)
    zero = txt("not zero", cfg.FONT["section"], cfg.WHITE).move_to([-5.5, 1.5, 0])
    scene.play(FadeIn(zero), run_time=0.5)
    still = stacked(*[txt(w, cfg.FONT["body"], cfg.ELECTRON) for w in ("never", "completely", "still")], buff=0.2).move_to([6.05, 1.5, 0])
    cue(scene, t, beat_time(scene, 2) + 6.4)
    scene.play(FadeIn(still), run_time=0.6)
    play_in(scene, t, 3, *s.turn(yaw=0.3, rate_func=linear), run_time=2.4)

    # --- 3. the ladder in one line ------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(zero), FadeOut(still), s.fade(gap, 0.0), run_time=0.4)
    scene.play(s.zoom_to(1.0), s.glide([-3.6, -2.75, 0]), top.to(s, 5.6),
               *stage_fade(s, [waves[1], waves[2], levels[1], levels[2]], 1.0, rate_func=late(0.45)), *stage_fade(s, [tags[0], times[0]], 0.0), run_time=1.2)
    law = paint(eq(["E", "=", r"{n^2 h^2", r"\over", r"8 m", r"L^2}"], cfg.FONT["hero"]), {0: cfg.TOTAL, 5: cfg.WALL}).move_to([3.7, 0.6, 0])
    scene.play(FadeIn(law), run_time=0.7)
    cue(scene, t, beat_time(scene, 3) + 4.2)
    ring = glow_frame(law[5], cfg.WALL, buff=0.14)
    scene.play(FadeIn(ring), run_time=0.5)
    cue(scene, t, beat_time(scene, 3) + 7.0)
    s.bodies[0].keep_in_frame = False
    small = txt("smaller box, higher ladder", cfg.FONT["body"], cfg.WALL).move_to([3.7, -2.2, 0])
    scene.play(FadeIn(small, rate_func=early(0.3)), length.to(s, 0.86), run_time=2.4)
    finish(scene, t, s, drift=0.18)
