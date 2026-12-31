"""Scene 22 — Geometry disguised as algebra (the synthesis). A two-column
table, "algebra" (white) and "geometry" (gold), shown in two four-row pages as the
narration recaps the lesson: x² = −1 → i (the number we invented); a + bi
(a point in a plane); z + w (slide: the parallelogram); z̄ (mirror in the real
axis); |z| (distance from 0); arg z (direction); zw (lengths multiply, angles
add); r(cos θ + i sin θ) = re^{iθ} (polar form, De Moivre, Euler). The table
clears; the opening arrow 2 + i returns on a plane with the question "× i ?",
turns a quarter turn to −1 + 2i, and the answer "a quarter turn" and
"i² = −1: two quarter turns" appear. The plane and both arrows leave before the closing words: "The imaginary was not
the opposite of reality. It was an extension of our understanding of it."
Values from ``complex_models.HOOK`` and ``TIMES_I``.
"""

from manim_scenes.complex_props import *

H = pm.HOOK
QUARTER = pm.arg_deg(1j)
ROW_Y0, ROW_DY = 2.3, 1.1
ALG_X, GEO_X = -3.9, 2.4
GEO_LEFT = -0.2


class Scene22Synthesis(Scene):
    def construct(self) -> None:
        play_scene(self)


ROWS = [
    (r"x^2 = -1 \ \Rightarrow\ i", "the number we invented"),
    (r"a + bi", "a point in a plane"),
    (r"z + w", "slide: the parallelogram"),
    (r"\bar z", "mirror in the real axis"),
    (r"|z|", "distance from 0"),
    (r"\arg z", "direction"),
    (r"zw", "lengths multiply, angles add"),
    (r"r(\cos\theta + i\sin\theta) = re^{i\theta}", "polar form · De Moivre · Euler"),
]
BEAT_ROWS = {0: (0,), 1: (1, 2, 3), 2: (4, 5), 3: (6, 7)}


def make_row(k: int) -> VGroup:
    alg, geo = ROWS[k]
    left = eq(alg, cfg.FONT["section"], cfg.WHITE)
    fit_width(left, 6.0)
    right = txt(geo, cfg.FONT["body"], cfg.ZVEC)
    y = ROW_Y0 - ROW_DY * (k % 4)
    left.move_to([ALG_X, y, 0])
    right.move_to([GEO_X, y, 0]).align_to([GEO_LEFT, 0, 0], LEFT)
    return VGroup(left, right)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "22", "Geometry disguised as algebra")
    heads = VGroup(txt("algebra", cfg.FONT["body"], cfg.WHITE).move_to([ALG_X, 3.3, 0]),
                   txt("geometry", cfg.FONT["body"], cfg.ZVEC).move_to([GEO_X, 3.3, 0]).align_to([GEO_LEFT, 0, 0], LEFT))
    rule = Line([-7.0, 2.85, 0], [7.0, 2.85, 0], stroke_color=cfg.MUTED, stroke_width=2, stroke_opacity=0.6)
    rows = [make_row(k) for k in range(len(ROWS))]

    # --- 0–3. the table, row by row ---------------------------------------------------------------------------------------------
    for b, ks in BEAT_ROWS.items():
        if b:
            beat(scene, t, b)
            if b == 2:
                scene.play(FadeOut(VGroup(*rows[:4])), run_time=0.6)
        else:
            scene.play(FadeIn(rows[0][0], shift=UP * 0.1), run_time=0.9)
            scene.wait(max(0.0, cfg.TIMING["title_hold"] + cfg.TIMING["title_fade"] - 0.9))
            scene.play(FadeIn(heads), Create(rule), run_time=0.8)
            scene.play(FadeIn(rows[0][1], shift=LEFT * 0.1), run_time=0.9)
            continue
        for k in ks[:-1]:
            scene.play(FadeIn(rows[k][0]), FadeIn(rows[k][1], shift=LEFT * 0.1), run_time=0.9)
            scene.wait(0.6)
        k = ks[-1]
        play_in(scene, t, b + 1, FadeIn(rows[k][0]), FadeIn(rows[k][1], shift=LEFT * 0.1), run_time=0.9)

    # --- 4. the opening arrow, answered ----------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.8)
    plane = ComplexPlane(np.array([-3.4, -0.6, 0]), 1.15, (-2.8, 3.0), (-1.6, 2.9), ticks=(-2, 2), i_ticks=(2,))
    turn = ValueTracker(0.0)
    z_arrow = plane.arrow(H.z, cfg.ZVEC)
    iz_arrow = plane.arrow(lambda: cmath.rect(1.0, turn.get_value() * pm.DEG) * H.z, cfg.OUT)
    arc = angle_arc(plane, cmath.phase(H.z), lambda: cmath.phase(H.z) + turn.get_value() * pm.DEG, radius=0.8,
                    color=cfg.ANGLE, width=6, tip=True)
    ask = eq([r"\times", r"\ i", r"\ ?"], cfg.FONT["hero"], cfg.WHITE)
    paint(ask, {1: cfg.WVEC}).move_to([3.9, 1.3, 0])
    answer = txt("a quarter turn", cfg.FONT["section"], cfg.ANGLE).move_to([3.9, -0.1, 0])
    twice = eq(r"i^2 = -1:\ \text{two quarter turns}", cfg.FONT["body"], cfg.RESULT).move_to([3.9, -1.4, 0])
    fit_width(twice, 6.4)
    scene.play(FadeIn(plane.group), run_time=0.7)
    scene.add(z_arrow)
    scene.play(z_arrow.grow_in(), FadeIn(ask), run_time=0.9)
    scene.add(iz_arrow, arc)
    scene.play(turn.animate.set_value(QUARTER), run_time=2.0)
    scene.play(FadeIn(answer, shift=UP * 0.1), run_time=0.8)
    scene.wait(1.2)
    play_in(scene, t, 5, FadeIn(twice, shift=UP * 0.1), run_time=0.9)

    # --- 5. closing words ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    for m in (z_arrow, iz_arrow, arc):
        m.clear_updaters()
    scene.play(FadeOut(VGroup(ask, answer, twice, plane.group, arc, z_arrow, iz_arrow)),
               run_time=1.0)
    words = VGroup(txt("The imaginary was not", cfg.FONT["title"], cfg.WHITE),
                   txt("the opposite of reality.", cfg.FONT["title"], cfg.WHITE),
                   txt("It was an extension of", cfg.FONT["title"], cfg.RESULT),
                   txt("our understanding of it.", cfg.FONT["title"], cfg.RESULT)).arrange(DOWN, buff=0.3)
    words[2:].shift(DOWN * 0.3)
    words.move_to([0, -0.1, 0])
    scene.play(FadeIn(words[:2], shift=UP * 0.1), run_time=1.2)
    scene.wait(1.6)
    scene.play(FadeIn(words[2:], shift=UP * 0.1), run_time=1.2)
    finish(scene, t, fill=lambda s: [Indicate(words[2:], color=cfg.RESULT, scale_factor=1.02)])
