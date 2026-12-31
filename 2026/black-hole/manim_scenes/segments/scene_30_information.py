"""Scene 30 — can information be destroyed? A golden book catches fire:
flames rise, the book chars and crumbles into falling ash and rising smoke.
The scattered particles are joined by faint teal correlation lines: the
details survive in their positions and correlations — hopeless to recover in
practice, possible in principle. A toy: a pixel picture of a book on a
41 × 41 grid is scrambled by Arnold's cat map, an exactly reversible rule,
into noise; running the rule backwards restores it pixel for pixel (a
metaphor for reversible evolution, not a model of a black hole). Unitarity:
|ψ(t)⟩ = U(t)|ψ(0)⟩ and a boxed U†U = I. But two different books thrown into
two black holes leave the same thermal glow (identical computed Planck
curves, a red equals sign). |ψ⟩⟨ψ| → ρ_thermal: pure to mixed. A red chip:
the information paradox, with U†U = I struck through.
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene30Information(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "30")
    clock = Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    drive(motor, clock, 1.0)

    # --- 0. Burn a book ------------------------------------------------------------------------------------
    book = book_icon(3.0).move_to(DOWN * 0.4)
    scene.play(FadeIn(book, shift=UP * 0.2), run_time=0.8)
    rng = np.random.default_rng(cfg.SEED + 30)
    xs, ph = rng.uniform(-1.3, 1.3, 40), rng.uniform(0, 1, 40)
    flames = VGroup(*[glow_dot(ORIGIN, cfg.ORANGE if k % 2 else cfg.GOLD, 0.06, reach=2.0) for k in range(40)])

    def burn(group):
        for d, x, p in zip(group, xs, ph):
            s = (p + 0.8 * clock.value) % 1.0
            d.move_to([x * (1 - 0.5 * s), 0.3 + 2.4 * s, 0])
            d.set_opacity(1 - s)
    flames.add_updater(burn)
    scene.add(flames)
    scene.play(book.animate.set_color(cfg.GRAY), run_time=2.4)
    ash = VGroup(*[Dot(book.get_center() + np.array([x, 0, 0]), radius=0.04, color=cfg.GRAY) for x in rng.uniform(-1.4, 1.4, 30)])
    smoke = VGroup(*[Dot(book.get_center() + np.array([x, 0.2, 0]), radius=0.05, color=cfg.MUTED) for x in rng.uniform(-1.0, 1.0, 24)])
    gone = chip("the words seem gone", cfg.MUTED, cfg.FONT["body"]).move_to(DOWN * 3.1)
    scene.play(FadeOut(book), FadeIn(ash), FadeIn(smoke), FadeIn(gone), run_time=1.0)
    play_in(scene, t, 1, *[a.animate.shift(DOWN * rng.uniform(0.6, 1.8) + RIGHT * rng.uniform(-0.6, 0.6)) for a in ash],
            *[s.animate.shift(UP * rng.uniform(1.8, 3.4) + RIGHT * rng.uniform(-1.5, 1.5)).set_opacity(0.5) for s in smoke],
            run_time=2.4)

    # --- 1. The details live in correlations -------------------------------------------------------------
    beat(scene, t, 1)
    flames.clear_updaters()
    scene.play(FadeOut(flames), run_time=0.4)
    particles = VGroup(*ash, *smoke)
    pts = [p.get_center() for p in particles]
    links = VGroup()
    for i in range(len(pts)):
        for j in rng.choice(len(pts), 2, replace=False):
            if j != i and np.linalg.norm(pts[i] - pts[j]) < 3.0:
                links.add(Line(pts[i], pts[j], stroke_color=cfg.INFO, stroke_width=1.5, stroke_opacity=0.5))
    corr = chip("correlations preserve detail", cfg.INFO, cfg.FONT["body"]).move_to(DOWN * 3.1)
    scene.play(LaggedStart(*[Create(l) for l in links], lag_ratio=0.01), fade_through(gone, corr), run_time=2.4)
    scene.wait(4.0)
    hard = chip("reversible in principle", cfg.GOLD, cfg.FONT["small"]).move_to(UP * 3.1)
    play_in(scene, t, 2, FadeIn(hard, shift=DOWN * 0.15), run_time=0.8)

    # --- 2. A toy: a reversible scrambler ---------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(particles, links, corr, hard)), run_time=0.6)
    n = 41
    pix = pm.book_pixels(n)
    size = 0.115
    origin = np.array([-(n - 1) / 2 * size, -(n - 1) / 2 * size - 0.2, 0])
    to_xy = lambda p: origin + np.array([p[0] * size, p[1] * size, 0])  # noqa: E731
    squares = VGroup(*[Square(side_length=size * 0.92, stroke_width=0, fill_color=cfg.INFO, fill_opacity=1).move_to(to_xy(p))
                       for p in pix])
    frame = Square(side_length=n * size + 0.2, stroke_color=cfg.MUTED, stroke_width=2).move_to(origin + (n - 1) / 2 * size * (RIGHT + UP))
    toy = txt("reversible toy model", cfg.FONT["small"], cfg.MUTED).next_to(frame, UP, buff=0.2)
    scene.play(FadeIn(frame), FadeIn(squares), FadeIn(toy), run_time=0.8)
    for k in range(1, 7):
        where = pm.cat_map(pix, n, k)
        scene.play(*[s.animate.move_to(to_xy(p)) for s, p in zip(squares, where)], run_time=0.42)
    scrambled = txt("scrambled", cfg.FONT["body"], cfg.WARNING).next_to(frame, RIGHT, buff=0.5)
    scene.play(FadeIn(scrambled), run_time=0.4)
    scene.wait(0.6)
    for k in range(5, -1, -1):
        where = pm.cat_map(pix, n, k)
        scene.play(*[s.animate.move_to(to_xy(p)) for s, p in zip(squares, where)], run_time=0.42)
    restored = txt("restored", cfg.FONT["body"], cfg.GREEN).next_to(frame, RIGHT, buff=0.5)
    play_in(scene, t, 3, fade_through(scrambled, restored), run_time=0.6)

    # --- 3. Unitarity -------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(squares, frame, toy, restored)), run_time=0.6)
    evolve = eq(r"|\psi(t)\rangle = U(t)\,|\psi(0)\rangle", cfg.FONT["title"]).move_to(UP * 1.4)
    unit = boxed(eq(r"U^\dagger U = I", cfg.FONT["title"], cfg.GREEN), cfg.GREEN).move_to(DOWN * 0.6)
    name = txt("unitarity", cfg.FONT["section"], cfg.GREEN).next_to(unit, DOWN, buff=0.35)
    scene.play(Write(evolve), run_time=1.6)
    scene.wait(1.6)
    scene.play(FadeIn(unit, scale=1.05), FadeIn(name), run_time=1.0)
    play_in(scene, t, 4, Wait(0.1), run_time=0.1)

    # --- 4. Two books, the same glow -----------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(evolve, name)), run_time=0.3)
    scene.play(unit.animate.scale(0.6).to_corner(UR, buff=0.5), run_time=0.4)
    holes = []
    curves = VGroup()
    for x, seed in ((-3.8, 1), (3.8, 2)):
        h, _ = hero(scene, [x, 1.4, 0], zoom=0.22, inclination=1.36, stars=False)
        holes.append(h)
        axes = plot_axes((0, 8, 4), (0, 1.1, 1), x_length=3.6, y_length=1.6, at=[x, -1.6, 0], x_label="", y_label="")
        curve = curve_on(axes, lambda v: float(pm.planck_spectrum(np.array([v]))[0]), 0.02, 8, cfg.GOLD)
        curves.add(VGroup(axes, curve))
    books = VGroup(book_icon(0.8).move_to([-3.8, 3.3, 0]), book_icon(0.8).set_color(cfg.CYAN).move_to([3.8, 3.3, 0]))
    scene.play(*[h.tween("presence", 1.0) for h in holes], FadeIn(books), run_time=0.8)
    scene.play(books[0].animate.move_to([-3.8, 1.4, 0]).scale(0.1).set_opacity(0),
               books[1].animate.move_to([3.8, 1.4, 0]).scale(0.1).set_opacity(0), run_time=1.4)
    scene.play(FadeIn(curves), run_time=1.0)
    same = eq("=", 100, cfg.WARNING).move_to(DOWN * 1.6)
    play_in(scene, t, 5, FadeIn(same, scale=1.3), run_time=0.8)

    # --- 5. Pure becomes mixed ----------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(curves, same)), *[h.tween("presence", 0.0) for h in holes], run_time=0.6)
    retire(scene, *holes)
    mixed = eq([r"|\psi\rangle\langle\psi|", r"\;\longrightarrow\;", r"\rho_{\text{thermal}}"], 80)
    paint(mixed, {0: cfg.QUANTUM, 2: cfg.WARNING}).move_to(UP * 0.4)
    tags = VGroup(txt("pure", cfg.FONT["body"], cfg.QUANTUM).next_to(mixed[0], DOWN, buff=0.4),
                  txt("mixed", cfg.FONT["body"], cfg.WARNING).next_to(mixed[2], DOWN, buff=0.4))
    scene.play(Write(mixed), run_time=1.6)
    scene.play(FadeIn(tags), run_time=0.6)
    gone = chip("lost?", cfg.WARNING, cfg.FONT["body"]).move_to(DOWN * 2.6)
    play_in(scene, t, 6, FadeIn(gone, shift=UP * 0.15), run_time=0.8)

    # --- 6. The information paradox ------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(VGroup(mixed, tags, gone)), run_time=0.4)
    scene.play(unit.animate.scale(1 / 0.6).move_to(UP * 0.6), run_time=0.5)
    strike_line = strike(unit, cfg.WARNING, 10)
    paradox = result_label("the information paradox", cfg.WARNING, cfg.FONT["title"]).move_to(DOWN * 1.8)
    scene.play(Create(strike_line), run_time=0.6)
    scene.play(FadeIn(paradox, scale=1.05), run_time=0.9)
    which = chip("which assumption fails?", cfg.GOLD, cfg.FONT["body"]).move_to(UP * 3.1)
    scene.play(FadeIn(which, shift=DOWN * 0.15), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(paradox, color=cfg.WHITE, scale_factor=1.03, run_time=s)])
