"""Scene 15 — The atom. The walls of the box fade; a proton remains and its pull digs a
deep round pit in the landscape, seen turning in 3D. The lowest wave that fits is a
round cloud. Then the next shapes, computed from the same equation: 2p and two 3d
orbitals. Last the ladder of hydrogen, −13.6 eV at the bottom, its steps crowding
together near the top.
"""

from manim_scenes.sch_props import *

DEEP = 4.6                             # depth at which the drawing of the pit is cut
UNIT = 0.44                            # ladder: units per eV
ZERO = 3.05                            # ladder: screen height of 0 eV
A0 = 0.20                              # ladder: units per Bohr radius
MINUS = "#7D7BFF"                      # places where ψ is below zero


class Scene15Atom(Scene):
    def construct(self) -> None:
        play_scene(self)


def pit(dig: float, rings: int = 26, spokes: int = 40) -> np.ndarray:
    """The landscape −1/r around the proton, as a round sheet."""
    r = np.linspace(0.16, 1, rings) ** 1.5 * 4.7
    a = np.linspace(0, 2 * np.pi, spokes + 1)
    R, A = np.meshgrid(r, a, indexing="ij")
    return np.dstack([R * np.cos(A), -dig * np.minimum(1.45 / R, DEEP), R * np.sin(A)])


def level(n: int) -> float:
    return ZERO + UNIT * pm.HYDROGEN.energy(n)


def reach(energy: float) -> float:
    """Half width of the pit −e²/r at this energy, on the page (Bohr radii: 2·13.6/|E|)."""
    return min(A0 * 2 * pm.RYDBERG / abs(energy), 5.4)


def ladder_pit() -> VGroup:
    e = np.concatenate([np.linspace(-14.4, -2, 60), -np.geomspace(2, 2 * pm.RYDBERG * A0 / 5.4, 60)])
    x = np.array([A0 * 2 * pm.RYDBERG / abs(v) for v in e])
    y = ZERO + UNIT * e
    out = VGroup()
    for side in (-1, 1):
        out.add(curve(side * x, y, cfg.LAND, 7))
    return out


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "15")
    clock = Clock(scene)

    # --- 0. a proton digs a pit -----------------------------------------------------------------------------------
    s = Stage(at=[0, 0.9, 0], zoom=1.18, yaw=-0.35, pitch=0.36, distance=20)
    walls = [s.add_body(LiveFace(np.array([[d * 1.6, -1.6, -1.6], [d * 1.6, 1.7, -1.6], [d * 1.6, 1.7, 1.6], [d * 1.6, -1.6, 1.6]]), cfg.WALL, 0.2, 0.85)) for d in (-1, 1)]
    walls += [s.add_body(LiveFace(np.array([[-1.6, -1.6, d * 1.6], [-1.6, 1.7, d * 1.6], [1.6, 1.7, d * 1.6], [1.6, -1.6, d * 1.6]]), cfg.WALL, 0.10, 0.6)) for d in (-1, 1)]
    dig = Knob(0.0)
    r = np.linspace(0.16, 1, 26) ** 1.5
    sheet = s.add_body(Mesh(lambda: pit(dig()), cfg.LAND, heat=np.repeat(np.clip(1.05 - 2.2 * r, 0, 1)[:, None], 41, 1), hot="#FFE3B0", width=2.2, opacity=0.8))
    proton = s.add_body(GlowDots(lambda: np.array([[0, -DEEP * dig() - 0.1, 0]]), "#FFB27A", 0.17))
    hidden(sheet, proton)
    show(scene, s, 0.8)
    cue(scene, t, 2.6)
    scene.play(*stage_fade(s, walls, 0.0), *s.turn(yaw=-0.1), run_time=1.7)
    cue(scene, t, 4.5)
    tag = s.add_overlay(Tag(txt("proton", cfg.FONT["body"], "#FFB27A"), lambda: np.array([0, -DEEP * dig() - 0.1, 0]), RIGHT * 1.45 + DOWN * 0.5))
    hidden(tag)
    scene.play(s.fade(proton, 1.0), s.fade(tag, 1.0), s.fade(sheet, 1.0), run_time=0.9)
    cue(scene, t, 7.4)
    scene.play(dig.to(s, 1.0), s.glide([0, 2.6, 0]), *s.turn(yaw=0.25, pitch=0.5), run_time=2.6)
    play_in(scene, t, 1, *s.turn(yaw=0.6, rate_func=linear), run_time=2.8)

    # --- 1. the lowest wave ---------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(s.glide([-4.2, 2.1, 0]), s.zoom_to(0.68), s.fade(tag, 0.0), *s.turn(yaw=0.8), run_time=1.2)
    ask = txt("Which waves fit in here?", cfg.FONT["body"], cfg.WHITE).move_to([3.3, 3.55, 0])
    scene.play(FadeIn(ask), *s.turn(yaw=0.95, rate_func=linear), run_time=0.7)
    swell = Knob(0.35)
    ball = picture(scene, lambda px: cloud_pixels(lambda x, y, z: pm.orbital("1s", x, y, z), np.eye(3), px, 3.6, gain=0.9, depth=30), lambda: 7.0 * swell(), [3.3, 0.1, 0], px=300)
    cue(scene, t, beat_time(scene, 1) + 4.6)
    scene.play(ball.fade_to(1.0), swell.to(ball, 1.0, rate_func=rush_from), *s.turn(yaw=1.2, rate_func=linear), run_time=1.6)
    round_ = txt("a round cloud", cfg.FONT["body"], cfg.ELECTRON).move_to([3.3, -3.2, 0])
    scene.play(FadeIn(round_), *s.turn(yaw=1.35, rate_func=linear), run_time=0.8)
    play_in(scene, t, 2, *s.turn(yaw=1.8, rate_func=linear), swell.to(ball, 1.06, rate_func=there_and_back), run_time=2.8)

    # --- 2. new shapes --------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, clock.motor, run_time=0.5)
    shapes = (("2p", 11.0, 1.7, -4.9), ("3d_xy", 25.0, 1.5, 0.0), ("3d", 27.0, 1.5, 4.9))
    clouds, tags = [], []
    for k, (name, half, gain, x) in enumerate(shapes):
        clouds.append(picture(scene, lambda px, name=name, half=half, gain=gain, k=k: cloud_pixels(lambda a, b, c: pm.orbital(name, a, b, c), mu.view_rotation(0.55 * clock() + k, 0.22), px, half, gain=gain, minus=MINUS, depth=30), (5.2, 6.1, 6.1)[k], [x, 0.85, 0], px=250))
        tags.append(txt(name[:2], cfg.FONT["section"], cfg.WHITE).move_to([x, -1.8, 0]))
        cue(scene, t, beat_time(scene, 2) + (0.9, 1.9, 2.9)[k])
        scene.play(clouds[k].fade_to(1.0), FadeIn(tags[k]), run_time=0.7)
    word = result_label("orbitals", cfg.GOLD, cfg.FONT["section"]).move_to([0, 3.72, 0])
    cue(scene, t, beat_time(scene, 2) + 4.0)
    scene.play(FadeIn(word), run_time=0.5)
    from manim_scenes.scene_01_bottles import equation

    line = equation(cfg.FONT["section"]).move_to([0, -3.15, 0])
    cue(scene, t, beat_time(scene, 2) + 8.2)
    scene.play(LaggedStart(*[FadeIn(p, shift=UP * 0.15) for p in line], lag_ratio=0.1), run_time=1.3)

    # --- 3. a ladder that crowds ----------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, clock.motor, run_time=0.5)
    shape = ladder_pit()
    top = dashed_path([-7.0, ZERO, 0], [7.0, ZERO, 0], cfg.MUTED, 4, 0.8, count=50)
    scene.play(FadeIn(shape), FadeIn(top), run_time=0.7)
    steps = VGroup()
    for n in range(1, 13):
        y, half = level(n), reach(pm.HYDROGEN.energy(n))
        steps.add(Line([-half, y, 0], [half, y, 0], stroke_color=cfg.TOTAL, stroke_width=7 if n < 5 else 3.5))
    scene.play(LaggedStart(*[FadeIn(x, scale=0.7) for x in steps], lag_ratio=0.35), run_time=3.0)
    nums = VGroup(*[txt(f"{n}", cfg.FONT["body"], cfg.WHITE).move_to([reach(pm.HYDROGEN.energy(n)) + 0.42, level(n) - 0.02, 0]) for n in (1, 2)])
    scene.play(FadeIn(nums), run_time=0.4)
    cue(scene, t, beat_time(scene, 3) + 7.4)
    low = txt(f"−{fx(-pm.HYDROGEN.energy(1), 1)} eV", cfg.FONT["section"], cfg.TOTAL).move_to([3.0, level(1), 0])
    scene.play(FadeIn(low), Indicate(steps[0], color=cfg.WHITE, scale_factor=1.15), run_time=0.9)
    finish(scene, t, fill=lambda left_: [LaggedStart(*[Indicate(x, color=cfg.WHITE, scale_factor=1.03) for x in steps], lag_ratio=0.12)])
