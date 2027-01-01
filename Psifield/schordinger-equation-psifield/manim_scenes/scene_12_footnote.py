"""Scene 12 — The footnote (the film's answer). Max Born's portrait. A wave scatters off an atom; then a stylised page
with one tiny line at its foot, which grows until it reads chance = |psi| squared. A corkscrew of changing width hangs
over a golden hill, its width squared, and dots fall from the rope and fill the hill. The word: possibility. A flat
wave's total chance drops to nothing twice a turn, a turning wave's never moves. Born's Nobel Prize, and two dice.
"""

from manim_scenes.wave_props import *


class Scene12Footnote(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "12")
    clock = Clock(scene)

    # --- 0. Max Born ---------------------------------------------------------------------------------------------
    room = psi_space(scene, at=(3.0, 0.1, 0), zoom=1.0, yaw=-0.55, pitch=0.2)
    Corkscrew(room, lambda x: np.exp(-(x / 3.0) ** 2) * np.exp(1j * (3.2 * x - 2.6 * clock())), -5.2, 5.2, height=1.5)
    face = portrait("born", "Max Born", str(pm.HISTORY.born_paper[0]), 4.3).move_to([-4.9, 0.3, 0])
    scene.play(*room.light(1.0), FadeIn(face, rate_func=late(0.6)), run_time=1.6)
    fill_to(scene, t, 1, *room.turn(yaw=-0.25, rate_func=linear))

    # --- 1. a footnote -------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    t1 = beat_time(scene, 1)
    hit = psi_space(scene, zoom=0.95, yaw=0.25, pitch=0.62)
    xs, zs = np.linspace(-8, 8, 260), np.linspace(-5, 5, 170)
    X, Z = np.meshgrid(xs, zs, indexing="ij")
    r = np.hypot(X, Z) + 0.25
    fade = np.clip((8 - np.abs(X)) / 2, 0, 1) * np.clip((5 - np.abs(Z)) / 1.5, 0, 1)
    Ripples(hit, clock, xs, zs, (0.55 * np.exp(5j * X) + 1.05 * np.exp(5j * r) / np.sqrt(r)) * fade * np.clip(r / 0.8, 0, 1), height=0.24, rate=4.0, power=1.0)
    hit.add(Orb(np.zeros((1, 3)), cfg.PROTON, 0.34))
    dissolve(scene, hit, room, run_time=0.9, others=[FadeOut(face, rate_func=early(0.5))])
    scene.play(*hit.turn(yaw=0.5, rate_func=linear), run_time=t1 + 6.6 - (scene.time - t))

    desk = psi_space(scene, zoom=1.0)
    rng = rng_of(121)
    sheet = Rectangle(width=6.2, height=7.9, stroke_color=cfg.MUTED, stroke_width=2, fill_color=cfg.PANEL_2, fill_opacity=1)
    rows = VGroup()
    for k in range(17):
        long = 5.0 if k % 6 != 5 else rng.uniform(2.0, 3.6)
        rows.add(Line(LEFT * 2.5, LEFT * 2.5 + RIGHT * long, stroke_color=cfg.MUTED, stroke_width=5, stroke_opacity=0.45).shift(UP * (3.35 - 0.36 * k)))
    rule = Line(LEFT * 2.5, LEFT * 0.9, stroke_color=cfg.MUTED, stroke_width=2).shift(DOWN * 2.95)
    foot = VGroup(decorative(txt("*", 30, cfg.CHANCE)), Line(ORIGIN, RIGHT * 3.6, stroke_color=cfg.CHANCE, stroke_width=5)).arrange(RIGHT, buff=0.14).move_to([-0.55, -3.35, 0])
    page = VGroup(sheet, rows, rule, foot)
    scene.play(*desk.light(1.0), FadeIn(page), run_time=0.9)
    hit.close()
    honest = note("stylised page", [5.6, -3.5, 0])
    scene.play(FadeIn(honest), page.animate(rate_func=linear).scale(1.03), run_time=0.7)
    ring = glow_frame(foot, cfg.CHANCE, buff=0.16)
    cue(scene, t, t1 + 9.9)
    scene.play(FadeIn(ring, scale=1.5), run_time=0.6)
    law = boxed(eq([r"\text{chance}", "=", r"|\psi|^2"], cfg.FONT["hero"]), buff=0.4).move_to(ORIGIN)
    paint(law.body, {0: cfg.CHANCE, 2: cfg.WAVE})
    cue(scene, t, t1 + 12.3)
    scene.play(FadeOut(honest, rate_func=early(0.3)), FadeOut(ring, rate_func=early(0.3)), page.animate.scale(4.5, about_point=foot.get_center()).set_opacity(0), FadeIn(law, rate_func=late(0.5)), run_time=1.5)
    scene.remove(page)
    fill_to(scene, t, 2, law.animate(rate_func=linear).scale(1.06))

    # --- 2. wide and thin ----------------------------------------------------------------------------------------
    beat(scene, t, 2)
    t2 = beat_time(scene, 2)
    both = psi_space(scene, zoom=1.0, yaw=-0.16, pitch=0.16)
    size = lambda x: 0.62 * np.exp(-((x + 4.3) / 1.25) ** 2) + np.exp(-((x - 0.6) / 1.5) ** 2) + 0.42 * np.exp(-((x - 5.0) / 1.1) ** 2)    # noqa: E731
    BASE, TALL = -2.95, 2.25
    Corkscrew(both, lambda x: size(x) * np.exp(1j * (4.2 * x - 2.6 * clock())), -7.2, 7.2, height=1.35, centre=(0, 1.35, 0), samples=1200, ribs=170)
    hill = chance_rope(both, lambda x: size(x) ** 2, -7.2, 7.2, height=TALL, centre=(0, BASE, 0))
    grid = np.linspace(-7, 7, 3000)
    cdf = np.cumsum(size(grid) ** 2)
    N = 420
    x_ = np.interp(rng.random(N), cdf / cdf[-1], grid)
    y_ = BASE + TALL * size(x_) ** 2 * rng.uniform(0.03, 0.95, N)
    first = np.sort(rng.uniform(0, 1, N)) ** 0.75
    rain = Knob(0.0)

    def falling():
        s = np.clip((rain() * 1.12 - first) / 0.12, 0, 1)
        return np.column_stack([x_, 1.35 + (y_ - 1.35) * s ** 2, 0 * x_])
    both.add(Motes(falling, cfg.CHANCE, lambda: 230 * np.clip((rain() * 1.12 - first) / 0.02, 0, 1)))
    small = law.copy()
    dissolve(scene, both, desk, run_time=0.9, others=[FadeOut(law, rate_func=early(0.5))])
    del small
    reach = both.arrow([0.6, 1.35, 0], lambda: np.array([0.6, 1.35, 0]) + 1.35 * np.array([0, np.cos(4.2 * 0.6 - 2.6 * clock()), np.sin(4.2 * 0.6 - 2.6 * clock())]), cfg.WHITE)
    cue(scene, t, t2 + 2.0)
    scene.play(both.stage.fade(reach, 1.0), run_time=0.7)
    cue(scene, t, t2 + 4.5)
    scene.play(*[both.fade(h, 1.0) for h in hill], run_time=1.3)
    cue(scene, t, t2 + 6.4)
    likely = txt("likely", cfg.FONT["body"], cfg.CHANCE).move_to([0.6, -3.42, 0])
    rare = txt("almost never", cfg.FONT["label"], cfg.MUTED).move_to([-2.9, -3.42, 0])
    scene.play(both.stage.fade(reach, 0.0), rain.to(both.stage, 0.45, rate_func=linear), FadeIn(likely, rate_func=late(0.4)), *both.turn(yaw=-0.08, rate_func=linear), run_time=3.2)
    scene.play(rain.to(both.stage, 0.72, rate_func=linear), FadeIn(rare), run_time=1.7)
    fill_to(scene, t, 3, rain.to(both.stage, 1.0, rate_func=linear), *both.turn(yaw=0.02, rate_func=linear))

    # --- 3. possibility ------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    t3 = beat_time(scene, 3)
    hero = psi_space(scene, at=(0, 0.35, 0), zoom=0.92, yaw=-0.95, pitch=0.16, distance=22)
    soft = lambda x: np.clip((8.1 - np.abs(x)) / 3.2, 0, 1)                            # noqa: E731
    Corkscrew(hero, lambda x: soft(x) * np.exp(1j * (2.0 * x - 2.4 * clock())), -8.1, 8.1, height=1.5)
    mist = chance_bar(hero, lambda x: soft(x) ** 2, -8.1, 8.1, height=1.5, count=6500, power=0.57)
    dissolve(scene, hero, both, run_time=1.0, others=[FadeOut(likely, rate_func=early(0.5)), FadeOut(rare, rate_func=early(0.5))])
    scene.play(*hero.turn(yaw=-0.7, rate_func=linear), run_time=max(t3 + 5.0 - (scene.time - t), 0.3))
    word = result_label("possibility", cfg.CHANCE, 92).move_to(DOWN * 3.05)
    scene.play(hero.fade(mist, 1.0), FadeIn(word, scale=1.08), *hero.turn(yaw=-0.58, rate_func=linear), run_time=1.6)
    fill_to(scene, t, 4, *hero.turn(yaw=-0.35, rate_func=linear), hero.zoom(0.96, rate_func=linear))

    # --- 4. always a hundred percent -----------------------------------------------------------------------------
    beat(scene, t, 4)
    t4 = beat_time(scene, 4)
    two = psi_space(scene, zoom=1.0, yaw=-0.42, pitch=0.2)
    turn = lambda: 1.5 * clock()                                                       # noqa: E731
    shape = lambda x: np.where(np.abs(x + 1.6) < 4.4, np.sin(np.pi * (x + 6.0) / 8.8 * 2), 0)        # noqa: E731
    top = Corkscrew(two, lambda x: shape(x) * np.cos(turn()), -6.0, 2.8, height=1.15, centre=(0, 1.75, 0)).hidden()
    low = Corkscrew(two, lambda x: shape(x) * np.exp(-1j * turn()), -6.0, 2.8, height=1.15, centre=(0, -1.65, 0)).hidden()
    dissolve(scene, two, hero, run_time=0.9, others=[FadeOut(word, rate_func=early(0.5))])

    # two gauges on the right: the total chance of each wave, live
    gauges = VGroup()
    for y, total in ((1.75, lambda: np.cos(turn()) ** 2), (-1.65, lambda: 1.0)):
        glass = Rectangle(width=0.62, height=2.3, stroke_color=cfg.MUTED, stroke_width=3).move_to([5.0, y, 0])
        fill = Rectangle(width=0.5, height=1, stroke_width=0, fill_color=cfg.CHANCE, fill_opacity=0.95)
        fill.add_updater(lambda b, y=y, total=total: b.stretch_to_fit_height(max(2.2 * float(total()), 0.01)).move_to([5.0, y - 1.1, 0], aligned_edge=DOWN))
        fill.update()
        gauges.add(VGroup(glass, fill))
    marks = VGroup(*[txt("100%", cfg.FONT["small"], cfg.CHANCE).move_to([6.2, y + 1.1, 0]) for y in (1.75, -1.65)])
    head = txt("total chance", cfg.FONT["label"], cfg.WHITE).move_to([5.0, 3.6, 0])
    scene.play(*top.fade(1.0), *low.fade(1.0), run_time=0.8)
    cue(scene, t, t4 + 2.6)
    scene.add(gauges)
    scene.play(FadeIn(marks), FadeIn(head), run_time=0.7)
    bad, good = txt("goes flat", cfg.FONT["body"], cfg.WALL).move_to([-5.6, 3.6, 0]), txt("keeps turning", cfg.FONT["body"], cfg.TEAL).move_to([-5.0, -3.4, 0])
    cue(scene, t, t4 + 10.9)
    scene.play(FadeIn(bad), *two.turn(yaw=-0.34, rate_func=linear), run_time=0.7)
    cue(scene, t, t4 + 13.4)
    scene.play(FadeIn(good), *low.fade(1.15), *top.fade(0.5), run_time=0.8)
    fill_to(scene, t, 5, *two.turn(yaw=-0.25, rate_func=linear))

    # --- 5. a prize ----------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    prize = psi_space(scene, at=(2.9, 0.5, 0), zoom=1.0, yaw=-0.7, pitch=0.15)
    thin = lambda x: np.clip((5.2 - np.abs(x)) / 2.4, 0, 1)                            # noqa: E731
    Corkscrew(prize, lambda x: thin(x) * np.exp(1j * (3.0 * x - 2.4 * clock())), -5.2, 5.2, height=1.35)
    chance_bar(prize, lambda x: thin(x) ** 2, -5.2, 5.2, height=1.3, count=6000, power=0.8, presence=1.0)
    face = portrait("born", "Max Born", "footnote, 1926", 4.3).move_to([-4.9, 0.3, 0])
    for g in gauges:
        g[1].clear_updaters()
    dissolve(scene, prize, two, run_time=0.9, others=[FadeOut(m, rate_func=early(0.5)) for m in (gauges, marks, head, bad, good)])
    scene.play(FadeIn(face), run_time=0.7)
    medal = psi_note(f"Nobel Prize in Physics, {pm.HISTORY.born_nobel}").move_to([2.9, -2.5, 0])
    cue(scene, t, beat_time(scene, 5) + 5.0)
    scene.play(FadeIn(medal, shift=UP * 0.1), run_time=0.8)
    fill_to(scene, t, 6, *prize.turn(yaw=-0.4, rate_func=linear))

    # --- 6. dice -------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    t6 = beat_time(scene, 6)
    table = psi_space(scene, zoom=1.10, yaw=0.3, pitch=0.3)
    Dice(table, clock, ((-2.8, 0.2, 0), (2.8, -0.2, 0.4)), ((0.9, 0.6), (-0.7, 0.95)), half=1.04)
    dissolve(scene, table, prize, run_time=0.9, others=[FadeOut(face, rate_func=early(0.5)), FadeOut(medal, rate_func=early(0.5))])
    scene.play(*table.turn(yaw=0.55, rate_func=linear), table.zoom(1.18, rate_func=linear), run_time=t6 + 7.3 - (scene.time - t))
    proof = psi_space(scene, zoom=1.35, yaw=0.0, pitch=0.0)
    marks_ = pm.SLITS.dots(16000)
    n = Knob(40)
    proof.add(Motes(np.column_stack([marks_, np.zeros(16000)]), cfg.CHANCE, lambda: 1700 / (1 + n() / 32) ** 0.82 * (np.arange(16000) < n()), near=1.0))
    dissolve(scene, proof, table, run_time=0.9)
    finish(scene, t, fill=lambda s: [n.to(proof.stage, 16000, rate_func=rush_into), *proof.turn(yaw=0.25)])
