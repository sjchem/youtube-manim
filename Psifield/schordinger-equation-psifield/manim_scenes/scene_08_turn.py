"""Scene 08 — The number that means turn. An arrow on a glowing dial: times minus one is half a turn; times i, twice, is
two quarter turns, so i squared is minus one. Descartes's word from 1637. Schrödinger's complaint to Lorentz, as a
quotation beside his portrait, and his last paper two weeks later with the i still in place. Then two corkscrews side
by side: the slow one carries little energy, the fast one a lot.
"""

from manim_scenes.wave_props import *


class Scene08Turn(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "08")
    clock = Clock(scene)
    R = 2.35
    space = psi_space(scene, zoom=1.0, yaw=0.0, pitch=0.0, sway=0.0)
    angle, swept, grown = Knob(0.0), Knob(0.0), Knob(0.03)
    spot = lambda a, r=R: np.array([r * np.cos(a), r * np.sin(a), 0.0])               # noqa: E731
    loop = np.linspace(0, 2 * np.pi, 161)
    space.add(Strand(np.stack([spot(a) for a in loop]), cfg.MUTED, 0.22))
    space.add(Strand(np.array([[-3.4, 0, 0], [3.4, 0, 0]]), cfg.WAVE, 0.35))
    upright = space.add(Strand(np.array([[0, -2.9, 0], [0, 2.9, 0]]), cfg.SIDE, 0.35), presence=0.0)
    space.add(Strand(lambda: np.stack([spot(a) for a in np.linspace(swept(), angle() + 1e-4, 90)]), cfg.CHANCE, lambda: np.linspace(0.15, 1.1, 90)))
    hue = lambda: C_WAVE * np.cos(angle()) ** 2 + C_SIDE * np.sin(angle()) ** 2        # noqa: E731
    space.add(Strand(lambda: np.array([[0, 0, 0], spot(angle(), R * grown())]), lambda: hue(), 1.6))
    space.add(Strand(lambda: np.array([[0, 0, 0], spot(angle(), R * grown())]) * 0.995, "#FFFFFF", 0.4))
    space.add(Sparks(lambda: spot(angle(), R * grown())[None], hue, 0.20, 1.2))
    space.add(Sparks(np.zeros((1, 3)), "#FFFFFF", 0.07))

    # --- 0. half a turn ------------------------------------------------------------------------------------------
    one, minus = eq("1", cfg.FONT["title"], cfg.WAVE).move_to([3.95, 0, 0]), eq("-1", cfg.FONT["title"], cfg.WAVE).move_to([-4.15, 0, 0])
    scene.play(*space.light(1.0), FadeIn(one), FadeIn(minus), run_time=1.0)
    op = eq(r"\times\,(-1)", cfg.FONT["title"]).move_to([5.5, 2.5, 0])
    cue(scene, t, 2.4)
    scene.play(grown.to(space.stage, 1.0), run_time=1.6)
    cue(scene, t, 5.3)
    scene.play(FadeIn(op), run_time=0.5)
    scene.play(angle.to(space.stage, np.pi), run_time=1.9)
    beat(scene, t, 1)

    # --- 1. a quarter turn ---------------------------------------------------------------------------------------
    t1 = beat_time(scene, 1)
    scene.play(FadeOut(op), swept.to(space.stage, np.pi), run_time=0.5)
    angle.value, swept.value = -np.pi, -np.pi
    scene.play(angle.to(space.stage, 0.0), swept.to(space.stage, 0.0), run_time=1.1)
    op = eq(r"\times\,?", cfg.FONT["title"], cfg.SIDE).move_to([5.5, 2.5, 0])
    cue(scene, t, t1 + 2.2)
    scene.play(FadeIn(op), space.fade(upright, 1.0), angle.to(space.stage, np.pi / 2), run_time=1.2)
    cue(scene, t, t1 + 4.2)
    scene.play(angle.to(space.stage, np.pi), run_time=1.2)
    name = eq(r"\times\,i", cfg.FONT["title"], cfg.SIDE).move_to([5.5, 2.5, 0])
    top = eq("i", cfg.FONT["title"], cfg.SIDE).move_to([0.55, 2.95, 0])
    cue(scene, t, t1 + 9.8)
    scene.play(fade_through(op, name), FadeIn(top), swept.to(space.stage, np.pi), run_time=0.8)
    scene.remove(op)
    law = boxed(eq(["i", r"\times", "i", "=", "-1"], cfg.FONT["section"])).move_to([5.3, -2.5, 0])
    paint(law.body, {0: cfg.SIDE, 2: cfg.SIDE, 4: cfg.WAVE})
    cue(scene, t, t1 + 11.0)
    scene.play(FadeIn(law), run_time=0.7)
    fill_to(scene, t, 2, angle.to(space.stage, 2 * np.pi, rate_func=smooth))

    # --- 2. a bad name -------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    t2 = beat_time(scene, 2)
    word = VGroup(txt(str(pm.HISTORY.descartes), cfg.FONT["body"], cfg.GOLD), txt("“imaginary”", cfg.FONT["title"], cfg.SIDE)).arrange(DOWN, buff=0.25).move_to([-5.4, 2.75, 0])
    swept.value, angle.value = 0.0, 0.0
    scene.play(FadeOut(law), FadeOut(name), run_time=0.5)
    cue(scene, t, t2 + 1.6)
    scene.play(FadeIn(word), run_time=0.8)
    cut = strike(word[1], cfg.WHITE, 6)
    cue(scene, t, t2 + 8.6)
    scene.play(Create(cut), run_time=0.5)
    good = txt("a quarter turn", cfg.FONT["section"], cfg.WHITE).move_to([5.1, 2.75, 0])
    scene.play(FadeIn(good), angle.to(space.stage, np.pi / 2), run_time=1.2)
    fill_to(scene, t, 3, space.zoom(1.06))

    # --- 3. a letter ---------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    t3 = beat_time(scene, 3)
    desk = psi_space(scene, zoom=1.0, yaw=-0.5, pitch=0.25, at=(0, -2.9, 0))
    Corkscrew(desk, lambda x: np.clip((8.5 - np.abs(x)) / 2, 0, 1) * np.exp(1j * (2.4 * x - 2.0 * clock())), -8.5, 8.5, height=0.55, power=0.55)
    face = portrait("schrodinger", "Erwin Schrödinger", "6 June", 3.9).move_to([-5.0, 0.95, 0])
    dissolve(scene, desk, space, run_time=0.9, others=[FadeOut(m, rate_func=early(0.5)) for m in (one, minus, top, word, cut, good)])
    scene.play(FadeIn(face), run_time=0.8)
    quote = VGroup(*[txt(s, cfg.FONT["section"]) for s in ("“What is unpleasant here…", "is the use of", "complex numbers.”")]).arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to([2.3, 1.45, 0])
    cite = note("to Hendrik Lorentz, 1926 (translated)").next_to(quote, DOWN, buff=0.45, aligned_edge=LEFT)
    cue(scene, t, t3 + 5.6)
    scene.play(FadeIn(quote, shift=UP * 0.1), run_time=0.9)
    scene.play(FadeIn(cite), run_time=0.5)
    fill_to(scene, t, 4, *desk.turn(yaw=-0.3, rate_func=linear))

    # --- 4. still there ------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(quote), FadeOut(cite), run_time=0.5)
    day = txt("21 June", cfg.FONT["section"], cfg.GOLD).move_to([2.3, 2.7, 0])
    line = equation(cfg.FONT["section"]).move_to([2.3, 1.1, 0])
    scene.play(FadeIn(day), FadeIn(line), run_time=0.9)
    ring = glow_frame(line[0], cfg.SIDE, buff=0.16)
    cue(scene, t, beat_time(scene, 4) + 4.7)
    scene.play(FadeIn(ring, scale=1.6), run_time=0.7)
    fill_to(scene, t, 5, *desk.turn(yaw=-0.1, rate_func=linear))

    # --- 5. energy is how fast it turns --------------------------------------------------------------------------
    beat(scene, t, 5)
    two = psi_space(scene, zoom=0.91, yaw=-0.45, pitch=0.19, distance=24)
    soft = lambda x: np.clip((7.2 - np.abs(x)) / 1.8, 0, 1)                            # noqa: E731
    Corkscrew(two, lambda x: soft(x) * np.exp(1j * (1.5 * x - 1.0 * clock())), -7.2, 7.2, height=1.05, centre=(0, 1.75, 0))
    Corkscrew(two, lambda x: soft(x) * np.exp(1j * (4.5 * x - 9.0 * clock())), -7.2, 7.2, height=1.05, centre=(0, -1.6, 0), samples=1400, ribs=200)
    dissolve(scene, two, desk, run_time=0.9, others=[FadeOut(m, rate_func=early(0.5)) for m in (face, day, line, ring)])
    low = txt("slower turn · lower energy", cfg.FONT["label"]).move_to([0, 3.55, 0])
    high = txt("faster turn · higher energy", cfg.FONT["label"]).move_to([0, -3.5, 0])
    cue(scene, t, beat_time(scene, 5) + 3.6)
    scene.play(FadeIn(low), *two.turn(yaw=-0.35, rate_func=linear), run_time=0.7)
    scene.play(FadeIn(high), *two.turn(yaw=-0.27, rate_func=linear), run_time=0.7)
    finish(scene, t, fill=lambda s: [*two.turn(yaw=0.2)])
