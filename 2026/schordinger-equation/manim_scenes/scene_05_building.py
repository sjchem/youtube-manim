"""Scene 05 — Building the equation. A ball rolls through a 3D landscape while a stacked
bar shows its energy of motion (green) and its height (orange) always adding up to the
same total. Then the ball gives way to ψ, and each word turns into its term: energy of
motion → bending, landscape → Vψ, total → Eψ. The fraction and the minus sign are
explained on the finished line, and Schrödinger appears beside his guess.
"""

from manim_scenes.scene_01_bottles import equation
from manim_scenes.sch_props import *

H = pm.HILLS


class Scene05Building(Scene):
    def construct(self) -> None:
        play_scene(self)


def land_grid() -> np.ndarray:
    xs, zs = np.linspace(-4.35, 4.35, 46), np.linspace(-1.7, 1.7, 15)
    X, Z = np.meshgrid(xs, zs)
    return np.dstack([X, H.height(X) + 0.10 * Z ** 2, Z])


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "05")
    clock = Clock(scene, 1.0)

    # --- 0. the landscape ---------------------------------------------------------------------------------------
    s = Stage(at=[-2.3, -1.5, 0], zoom=1.12, yaw=-0.35, pitch=0.38, distance=20, sway=0.05)
    grid = land_grid()
    top = grid[..., 1].max()
    s.add_body(Mesh(grid, cfg.LAND, heat=np.clip(grid[..., 1] / top, 0, 1), hot="#FFE0B0", width=2.0, opacity=0.75))
    ball = lambda: np.array([H.at(clock()), float(H.height(H.at(clock()))) + 0.24, 0.0])
    body = s.add_body(Ball(ball, 0.24, cfg.ELECTRON))
    body.bias = 6.0
    show(scene, s, 1.0)
    word = txt("landscape", cfg.FONT["section"], cfg.LAND).move_to([-2.3, 3.3, 0])
    small = txt("potential energy", cfg.FONT["body"], cfg.WHITE).next_to(word, DOWN, buff=0.18)
    cue(scene, t, 7.2)
    scene.play(FadeIn(small), run_time=0.6)
    cue(scene, t, 10.2)
    scene.play(FadeIn(word), run_time=0.6)
    play_in(scene, t, 1, *s.turn(yaw=0.0, rate_func=linear), run_time=3.0)

    # --- 1. motion + landscape = total --------------------------------------------------------------------------
    beat(scene, t, 1)
    unit, foot, bx = 2.6, -2.35, 5.35

    def stack() -> VGroup:
        v = float(H.height(H.at(clock())))
        k = H.motion(clock())
        return VGroup(Rectangle(width=1.25, height=max(unit * v, 0.01), stroke_width=0, fill_color=cfg.LAND, fill_opacity=0.9).move_to([bx, foot + unit * v / 2, 0]),
                      Rectangle(width=1.25, height=max(unit * k, 0.01), stroke_width=0, fill_color=cfg.BEND, fill_opacity=0.9).move_to([bx, foot + unit * (v + k / 2), 0]))
    bar = ghost(scene, stack)
    level = foot + unit * H.total
    line = Line([bx - 1.1, level, 0], [bx + 1.1, level, 0], stroke_color=cfg.TOTAL, stroke_width=8)
    names = VGroup(txt("motion", cfg.FONT["body"], cfg.BEND), txt("+", cfg.FONT["body"]), txt("landscape", cfg.FONT["body"], cfg.LAND), txt("=", cfg.FONT["body"]), txt("total", cfg.FONT["body"], cfg.TOTAL)).arrange(RIGHT, buff=0.3).move_to([-2.3, 3.2, 0])
    scene.play(FadeOut(word), FadeOut(small), bar.fade_to(1.0), run_time=0.5)
    cue(scene, t, beat_time(scene, 1) + 1.4)
    scene.play(FadeIn(names[0]), run_time=0.4)
    scene.play(FadeIn(names[1:3]), run_time=0.5)
    cue(scene, t, beat_time(scene, 1) + 3.3)
    scene.play(FadeIn(names[3:]), FadeIn(line), run_time=0.5)
    play_in(scene, t, 2, *s.turn(yaw=0.3, rate_func=linear), run_time=3.4)

    # --- 2. the ball becomes a wave -----------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, clock.motor, run_time=0.5)
    xs = np.linspace(-6.8, 6.8, 500)
    fade = soft_edge(xs, -6.8, 6.8, 1.6)
    ripple = ghost(scene, lambda: curve(xs, 2.35 + 0.75 * fade * np.sin(2 * np.pi * (xs / 1.9 - 0.45 * clock())), cfg.ELECTRON, 6))
    scene.play(ripple.fade_to(1.0), run_time=0.7)
    psi = eq(r"\psi", 110, cfg.ELECTRON).move_to([0, 0.35, 0])
    cue(scene, t, beat_time(scene, 2) + 2.4)
    scene.play(FadeIn(psi, scale=0.7), run_time=0.7)
    words = VGroup(txt("motion", cfg.FONT["section"], cfg.BEND), txt("+", cfg.FONT["section"]), txt("landscape", cfg.FONT["section"], cfg.LAND), txt("=", cfg.FONT["section"]), txt("total", cfg.FONT["section"], cfg.TOTAL))
    spots = (-4.4, -1.75, 0.95, 3.45, 5.3)
    for w, x in zip(words, spots):
        w.move_to([x, -0.9, 0])
    scene.play(FadeOut(psi), run_time=0.35)
    scene.play(FadeIn(words), run_time=0.5)
    terms = [paint(eq([r"-\frac{\hbar^2}{2m}", r"\frac{d^2", r"\psi", r"}{dx^2}"], cfg.FONT["title"]), {0: cfg.BEND, 1: cfg.BEND, 2: cfg.ELECTRON, 3: cfg.BEND}),
             paint(eq(["V", r"\psi"], cfg.FONT["title"]), {0: cfg.LAND, 1: cfg.ELECTRON}),
             paint(eq(["E", r"\psi"], cfg.FONT["title"]), {0: cfg.TOTAL, 1: cfg.ELECTRON})]
    for term, k, at in zip(terms, (0, 2, 4), (6.0, 7.7, 9.3)):
        term.move_to([spots[k], -2.72, 0])
        cue(scene, t, beat_time(scene, 2) + at)
        scene.play(FadeIn(term, shift=DOWN * 0.3), run_time=0.7)

    # --- 3. the finished line -----------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(words), run_time=0.35)
    whole = equation(cfg.FONT["hero"]).move_to([0, -1.2, 0])
    scene.play(*[FadeOut(m) for m in terms], run_time=0.3)
    scene.play(FadeIn(whole), run_time=0.6)
    frame = glow_frame(whole, cfg.GOLD, buff=0.28)
    scene.play(FadeIn(frame), run_time=0.5)
    cue(scene, t, beat_time(scene, 3) + 3.2)
    ring = glow_frame(whole[0][1:], cfg.WHITE, buff=0.1)
    scale = txt("sets the scale", cfg.FONT["body"], cfg.WHITE).next_to(whole[0], DOWN, buff=0.55)
    scene.play(FadeIn(ring), FadeIn(scale), run_time=0.6)
    cue(scene, t, beat_time(scene, 3) + 9.0)
    scene.play(FadeOut(ring), FadeOut(scale), run_time=0.35)
    minus = glow_frame(whole[0][0], cfg.WHITE, buff=0.14)
    down = txt("the top of a wave bends down", cfg.FONT["body"], cfg.BEND).move_to([0, -3.15, 0])
    scene.play(FadeIn(minus), run_time=0.4)
    cue(scene, t, beat_time(scene, 3) + 10.6)

    def crest_arrow() -> VGroup:
        """Follows one crest; the arrow points the way the crest bends."""
        x = 1.9 * (0.25 + (0.45 * clock() + 0.6) % 4.0 - 2.0)
        y = 2.35 + 0.75
        return VGroup(glowing_dots(np.array([[x, y, 0]]), cfg.WHITE, 0.1), Arrow([x, y - 0.12, 0], [x, y - 1.15, 0], buff=0, color=cfg.BEND, stroke_width=9, max_tip_length_to_length_ratio=0.35))
    follow = ghost(scene, crest_arrow)
    scene.play(FadeIn(down), follow.fade_to(1.0), run_time=0.6)

    # --- 4. an inspired guess -----------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, clock.motor, run_time=0.5)
    face = portrait("schrodinger", "Erwin Schrödinger", "photo: 1933", 3.7, [-4.9, 0.2, 0])
    line2 = equation(cfg.FONT["section"]).move_to([2.6, 0.9, 0])
    scene.play(FadeIn(face), FadeIn(line2), run_time=0.8)
    guess = result_label("an inspired guess", cfg.GOLD, cfg.FONT["section"]).move_to([2.6, -1.1, 0])
    cue(scene, t, beat_time(scene, 4) + 2.6)
    scene.play(FadeIn(guess), run_time=0.6)
    agree = VGroup(check_mark(0.28), txt("tested ever since", cfg.FONT["body"], cfg.GREEN)).arrange(RIGHT, buff=0.3).move_to([2.6, -2.2, 0])
    cue(scene, t, beat_time(scene, 4) + 5.0)
    scene.play(FadeIn(agree), run_time=0.6)
    finish(scene, t, fill=lambda s: [Group(face).animate(rate_func=linear).scale(1.03)])
