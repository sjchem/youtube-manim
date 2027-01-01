"""Scene 19 — Read the whole line. The equation returns and lights up part by part:
bending, landscape, total energy. A glass box is squeezed and its steps climb. Squared,
the wave shows where the electron is likely to be. The five bottles return, and above
each one stands its own wave in a box of the right width. A second electron waits at the
door of the box, for another day; then the closing card.
"""

from manim_scenes.sch_props import *
from manim_scenes.scene_01_bottles import equation
from manim_scenes.scene_09_ladder import DEEP, WIDE, height, sheet


class Scene19Synthesis(Scene):
    def construct(self) -> None:
        play_scene(self)


def small_room(d: pm.Dot, x: float, foot: float, amp: float = 0.5) -> VGroup:
    """The box of one bottle, as wide as its dots, with the lowest wave on its step."""
    half, tint = 0.128 * d.size, light(d.nm)
    y = foot + 1.45 * pm.squeeze(d.size)
    u = np.linspace(-1, 1, 90)
    out = VGroup(Line([x - half, foot, 0], [x + half, foot, 0], stroke_color=cfg.WALL, stroke_width=5))
    for side in (-1, 1):
        out.add(Line([x + side * half, foot, 0], [x + side * half, foot + 2.0, 0], stroke_color=cfg.WALL, stroke_width=5))
    return out.add(Line([x - half, y, 0], [x + half, y, 0], stroke_color=cfg.TOTAL, stroke_width=5), wave(x + half * u, y + amp * np.cos(np.pi * u / 2), y, tint, 6, 0.35))


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "19")
    clock = Clock(scene)

    # --- 0. the whole line ----------------------------------------------------------------------------------------
    line = equation(92).move_to([0, 0.75, 0])
    scene.play(LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in line], lag_ratio=0.12), run_time=1.6)
    parts = ((line[0:4], "bending", cfg.BEND), (line[5:7], "landscape", cfg.LAND), (line[8:10], "total energy", cfg.TOTAL))
    shown = VGroup()
    for (part, word, color), at in zip(parts, (3.5, 4.5, 5.5)):
        cue(scene, t, at)
        ring = glow_frame(part, color, buff=0.2)
        name = txt(word, cfg.FONT["body"], color).move_to([part.get_x() + (0.25 if word == "total energy" else -0.25 if word == "landscape" else 0), -1.45, 0])
        shown.add(ring, name)
        scene.play(FadeIn(ring), FadeIn(name, shift=UP * 0.2), run_time=0.6)

    # --- 1. trap and squeeze --------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, clock.motor, run_time=0.5)
    length = Knob(1.0)
    s = Stage(at=[0, -2.6, 0], zoom=1.25, yaw=-0.45, pitch=0.2, distance=22)
    w = lambda side: side * WIDE * length() / 2
    for side in (-1, 1):
        s.add_body(LiveFace(lambda side=side: np.array([[w(side), 0, -DEEP], [w(side), 4.6, -DEEP], [w(side), 4.6, DEEP], [w(side), 0, DEEP]]), cfg.WALL, 0.16, 0.8))
    s.add_body(LiveFace(lambda: np.array([[w(-1), 0, -DEEP], [w(1), 0, -DEEP], [w(1), 0, DEEP], [w(-1), 0, DEEP]]), cfg.MUTED, 0.14, 0.7))
    for n in (1, 2):
        s.add_body(LiveFace(lambda n=n: np.array([[w(a), height(n, length()), b] for a, b in ((-1, -DEEP), (1, -DEEP), (1, DEEP), (-1, DEEP))]), cfg.TOTAL, 0.12, 0.85))
        s.add_body(Mesh(lambda n=n: sheet(n, length()), cfg.ELECTRON, heat=lambda n=n: np.abs(np.sin(n * np.pi * np.linspace(0, 1, 41)))[None, :].repeat(7, 0) * 0.8, width=2.3, opacity=0.9))
    show(scene, s, 0.8)
    scene.play(*s.turn(yaw=-0.2, rate_func=linear), run_time=2.6)
    cue(scene, t, beat_time(scene, 1) + 4.4)
    play_in(scene, t, 2, length.to(s, 0.73), *s.turn(yaw=0.1), run_time=2.8)

    # --- 2. square the wave ---------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, clock.motor, run_time=0.5)
    x0, wide, base = -5.0, 10.0, -1.6
    grid = np.linspace(0, 1, 300)
    psi = pm.BOX.wave(2, grid) / np.sqrt(2)
    morph = Knob(0.0)

    def square() -> VGroup:
        k = morph()
        y = 1.9 * (psi * (1 - k) + 1.35 * psi ** 2 * k)
        color = mu.mix(cfg.ELECTRON, cfg.CHANCE, k)
        return VGroup(wall(x0, base - 1.6 * (1 - k) - 0.2, base + 3.4, -1), wall(x0 + wide, base - 1.6 * (1 - k) - 0.2, base + 3.4, 1),
                      Line([x0, base, 0], [x0 + wide, base, 0], stroke_color=cfg.MUTED, stroke_width=4), wave(x0 + wide * grid, base + y, base, color, 8, 0.32))
    shape = ghost(scene, square)
    scene.play(shape.fade_to(1.0), run_time=0.6)
    scene.play(morph.to(shape, 1.0), run_time=1.3)
    found = pm.BOX.hits(2, 700)
    rng = np.random.default_rng(cfg.SEED + 19)
    rain = rng.uniform(-0.38, 0.38, len(found)) + base - 0.85
    count = Knob(0.0)
    hits = ghost(scene, lambda: dots(np.column_stack([x0 + wide * found, rain])[:int(count())], cfg.CHANCE, 0.045, 0.9))
    hits.alpha = 1.0
    likely = txt("where it is likely to be", cfg.FONT["section"], cfg.CHANCE).move_to([0, 3.2, 0])
    play_in(scene, t, 3, count.to(hits, len(found), rate_func=smooth), FadeIn(likely, rate_func=early(0.3)), run_time=4.0)

    # --- 3. five bottles ------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, clock.motor, run_time=0.5)
    row = Bottles(at=(0, -2.75, 0), zoom=1.02, yaw=0.0, pitch=0.13)
    show(scene, row.stage, 0.6)
    scene.play(row.lamp.to(row.stage, 1.0), *[row.light_up(k, 1.0, rate_func=late(0.9 - 0.13 * k)) for k in range(5)], run_time=1.6)
    rooms = [small_room(d, row.above(k)[0], 0.75) for k, d in enumerate(pm.DOTS)]
    cue(scene, t, beat_time(scene, 3) + 4.6)
    scene.play(LaggedStart(*[FadeIn(r, shift=UP * 0.2) for r in rooms], lag_ratio=0.25), run_time=2.0)
    see = result_label("the size of a wave", cfg.GOLD, cfg.FONT["section"]).move_to([0, 3.62, 0])
    cue(scene, t, beat_time(scene, 3) + 8.0)
    scene.play(FadeIn(see), run_time=0.6)
    pulse = [Indicate(r[-1], color=cfg.WHITE, scale_factor=1.08) for r in rooms]
    play_in(scene, t, 4, LaggedStart(*pulse, lag_ratio=0.3), run_time=3.2)

    # --- 4. a second electron -------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, clock.motor, run_time=0.5)
    foot, half = -2.4, 2.4
    u = np.linspace(-1, 1, 200)
    step = foot + 1.2
    crate = VGroup(wall(-half, foot, 2.9, -1), wall(half, foot, 2.9, 1), Line([-half, foot, 0], [half, foot, 0], stroke_color=cfg.WALL, stroke_width=6),
                   Line([-half, step, 0], [half, step, 0], stroke_color=cfg.TOTAL, stroke_width=7), wave(half * u, step + 1.0 * np.cos(np.pi * u / 2), step, cfg.ELECTRON, 7, 0.25))
    scene.play(FadeIn(crate), run_time=0.6)
    come = Knob(0.0)

    def pair() -> VGroup:
        a = np.array([[0.35 * np.sin(1.3 * clock()), step, 0]])
        b = np.array([[6.6 - 6.6 * come(), step + 4.1 + 0.12 * np.sin(2.6 * clock()), 0]])
        return VGroup(glowing_dots(a, cfg.ELECTRON, 0.2), glowing_dots(b, cfg.TURN, 0.2))
    two = ghost(scene, pair)
    scene.play(two.fade_to(1.0), run_time=0.4)
    scene.play(come.to(two, 1.0), run_time=2.6)
    mark = txt("?", 110, cfg.GOLD).move_to([0, 1.1, 0])
    scene.play(FadeIn(mark, scale=0.7), run_time=0.6)
    play_in(scene, t, 5, Indicate(mark, color=cfg.WHITE, scale_factor=1.15), run_time=1.6)

    # --- 5. goodbye -----------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, clock.motor, run_time=0.5)
    card = subscribe_card()
    scene.play(FadeIn(card.thank_you), run_time=0.6)
    scene.play(FadeIn(card.subscribe, scale=0.9), FadeIn(card.rule), run_time=0.8)
    scene.play(FadeIn(card.tagline), run_time=0.7)
    finish(scene, t, fill=lambda left_: [Indicate(card.subscribe, color=cfg.WHITE, scale_factor=1.05, rate_func=there_and_back)])
