"""Scene 08 — Every electron is the same. Two apples that differ in size and
colour beside two electrons that do not differ at all. The big apple dissolves
into a cloud of blue electrons; two of them, ringed in gold, trade places and
nothing changes. A 3D keyboard strikes middle C again and again and sends out
the same ripple each time (labelled analogy). Last, one enormous blue sheet:
one ripple near your hand, an identical one by a distant star.
"""

from manim_scenes.common import *
from manim_scenes.field_props import *


class Scene08Identical(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "08")

    # --- 0. Apples differ, electrons do not --------------------------------------------------------------------------------
    stage = Stage((0.0, 0.3, 0.0), zoom=1.1, yaw=0.0, pitch=0.3, sway=0.03)
    big = Apple(stage, at=(-1.9, 0.0, 0.0), size=1.55, dust_color=cfg.ELECTRON, dots=700)
    small = Apple(stage, at=(2.1, -0.2, 0.0), size=1.2, color="#A9C64A", seed=1, dots=10)
    big.spin(0.4)
    small.spin(-0.5)
    show(scene, stage, 1.0)
    differ = tracked("never alike", 34, cfg.MUTED).move_to(DOWN * 3.0)
    scene.play(FadeIn(differ), run_time=0.6)
    cue(scene, t, 11 / PACE)
    pair = Stage((0.0, 0.3, 0.0), zoom=1.1, yaw=0.0, pitch=0.3, sway=0.03)
    twins = [Ball((x, 0.0, 0.0), 0.62, cfg.ELECTRON, layers=30) for x in (-1.9, 1.9)]
    pair.add_body(*[Halo(b, cfg.ELECTRON, reach=2.4, peak=0.3) for b in twins], *twins)
    scene.play(stage.fade(stage, 0.0), FadeOut(differ), run_time=0.7)
    show(scene, pair, 0.8)
    same = tracked("exactly alike", 34, cfg.ELECTRON).move_to(DOWN * 3.0)
    scene.play(FadeIn(same), run_time=0.6)
    play_in(scene, t, 1, *pair.turn(yaw=0.5), run_time=4.0)

    # --- 1. Swap any two -------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, pair, 0.6, FadeOut(same))
    small_parts = [*small.solid, small.cloud]
    for b in small_parts:
        b.presence = 0.0
    big.at = np.array([0.0, 0.0, 0.0])
    big.size.value = 2.0
    scene.play(stage.fade(stage, 1.0), run_time=0.8)
    scene.play(*big.show_solid(0.0), big.show_cloud(1.0), run_time=1.3)
    swap = Knob(0.0)
    a, b = np.array([-1.5, 0.5, 0.9]), np.array([1.4, -0.5, 0.9])

    def trade(sign):
        th = np.pi * swap.value
        mid, half = (a + b) / 2, (a - b) / 2
        return mid + sign * (half * np.cos(th) + np.array([0.0, 0.9, 0.4]) * np.sin(th))

    chosen = [Ball(lambda s=s: trade(s), 0.17, cfg.ELECTRON, layers=14) for s in (1, -1)]
    rings = [Halo(c, cfg.GOLD, reach=3.0, peak=0.5) for c in chosen]
    for c in (*chosen, *rings):
        c.bias += 6
    hidden(*chosen, *rings)
    stage.add_body(*rings, *chosen)
    count = eq_chip(rf"\approx {rd.sci_tex(pm.apple_electrons(), 0)}\ \text{{electrons}}", cfg.WHITE,
                    stroke=cfg.ELECTRON).move_to(DOWN * 3.2)
    scene.play(*[stage.fade(c, 1.0) for c in (*chosen, *rings)], FadeIn(count, shift=UP * 0.1), run_time=0.8)
    scene.play(swap.to(stage, 1.0), run_time=2.6, rate_func=smooth)
    play_in(scene, t, 2, swap.to(stage, 2.0), run_time=2.6, rate_func=smooth)

    # --- 2. Middle C -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, stage, 0.7, FadeOut(count))
    clock, press = Knob(0.0), Knob(0.0)
    piano = Stage((0.0, -0.7, 0.0), zoom=1.15, yaw=-0.35, pitch=0.5, sway=0.02, distance=24)
    drive(piano, clock, 1.0)
    strikes = [Knob(-1.0) for _ in range(3)]
    keys = []
    for i in range(-7, 8):
        if i == 0:
            key = Block(lambda: np.array([0.0, -0.9 - 0.16 * press.value, 0.9]), (0.5, 0.3, 2.4), cfg.GOLD)
        else:
            key = Block((0.56 * i, -0.9, 0.9), (0.5, 0.3, 2.4), "#E8EEF5", edge=cfg.GRAY)
        keys.append(key)
    # Middle C sits just left of a pair of black keys; the 2-3 pattern repeats every seven white keys.
    for i in range(-7, 7):
        if i % 7 in (0, 1, 3, 4, 5):
            keys.append(Block((0.56 * i + 0.28, -0.66, 0.35), (0.3, 0.32, 1.3), "#161B26", edge=cfg.GRAY))
            keys[-1].bias = 4.0
    piano.add_body(*keys)
    xs = np.linspace(-1.1, 1.1, 90)
    notes = []
    for k, s in enumerate(strikes):
        def curve(s=s):
            rise = max(s.value, 0.0)
            return np.column_stack([xs, 0.1 + 3.4 * rise + 0.42 * np.exp(-(xs / 0.6) ** 2) * np.cos(9 * xs), 0 * xs])
        c = Curve(curve, cfg.GOLD, width=7)
        c.bias = 10
        c.presence = 0.0
        notes.append(c)
    piano.add_body(*notes)
    show(scene, piano, 0.8)
    analogy = chip("analogy", cfg.MUTED, cfg.FONT["tiny"]).move_to(LEFT * 6.2 + DOWN * 3.2)
    scene.play(FadeIn(analogy), run_time=0.4)
    for k, (s, c) in enumerate(zip(strikes, notes)):
        s.value = 0.0
        play_in(scene, t, 3, press.to(piano, 1.0, rate_func=there_and_back), piano.fade(c, 1.0),
                s.to(piano, 0.36), *[strikes[j].to(piano, 0.36 + 0.3 * (k - j)) for j in range(k)], run_time=1.5)
        play_in(scene, t, 3, *piano.turn(yaw=piano.yaw + 0.12), run_time=0.7)
    play_in(scene, t, 3, *piano.turn(yaw=0.15), run_time=2.0)

    # --- 3. Your hand, a distant star ------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, piano, 0.6, FadeOut(analogy))
    wide = Stage((0.0, -0.4, 0.0), zoom=1.08, yaw=-0.35, pitch=0.4, sway=0.03, distance=26)
    drive(wide, clock, 1.0)

    def height(X, Z):
        c = clock.value
        return (calm(X, Z, c) + packet(X, Z, -4.6, 0.85, k=2.8, width=0.7, phase=2.6 * c)
                + packet(X, Z, 4.6, 0.85, k=2.8, width=0.7, phase=2.6 * c))

    field_sheet(wide, height, cfg.ELECTRON, span_x=7.4, span_z=2.6, nx=88, nz=21)
    star = Ball((5.2, 2.3, -1.6), 0.3, "#FFE9B0", layers=20)
    wide.add_body(Halo(star, cfg.PHOTON, reach=4.5, peak=0.5), star)
    near = Tag(txt("your hand", cfg.FONT["small"], cfg.WHITE), (-4.6, 1.75, 0.0))
    far = Tag(txt("a distant star", cfg.FONT["small"], cfg.WHITE), (3.2, 2.55, -1.6))
    wide.add_overlay(near, far)
    show(scene, wide, 1.0)
    finish(scene, t, fill=lambda s: [*wide.turn(yaw=-0.05, pitch=0.46), wide.zoom_to(1.14)])
