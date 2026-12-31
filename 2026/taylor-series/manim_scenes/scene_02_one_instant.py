"""Scene 02 — What one instant knows. The ship is frozen at the blackout
instant on its faint orbit. Its position is a teal glowing point; the gold
velocity arrow grows along the path (perpendicular to the radius); the
orange acceleration arrow points at the planet, while a short orange arc
shows the path bending; the purple jerk arrow points backwards along the
path. All four directions are ``taylor_models.ORBIT.derivative(n)``. A
panel explains derivatives in words: change in position, velocity and
acceleration. On a fresh screen the motion recipe x = x₀ + v₀t + ½a₀t²
arrives with each term in its layer colour and a plain label under it; a
purple "+ ⋯" is appended: the start of a Taylor series.
"""

from manim_scenes.lesson_flow import *

O = pm.ORBIT
VIEW = OrbitView([-4.4, -0.5, 0.0], 3.0)
LENGTHS = (0.0, 2.0, 1.5, 1.25)       # screen lengths of the velocity, acceleration and jerk arrows
PANEL_X = 4.1


class Scene02OneInstant(Scene):
    def construct(self) -> None:
        play_scene(self)


def layer_arrow(k: int) -> VecArrow:
    """The k-th derivative of the position at t = 0, drawn from the ship."""
    base = VIEW.at(0)
    d = O.derivative(k)
    tip = base + LENGTHS[k] * np.array([d[0], d[1], 0.0]) / np.linalg.norm(d)
    return VecArrow(base, tip, cfg.LAYER[k], width=0.1, tip_len=0.32)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "02", "What one instant knows")
    stars = star_field()
    world = planet(VIEW.center, 0.7)
    ring = VIEW.ring(opacity=0.3)
    craft = ship_at(VIEW, 0.0, size=0.46).set_opacity(0.55)
    base = VIEW.at(0)

    # --- 0. position and velocity ---------------------------------------------------------------------------------------
    scene.play(FadeIn(stars), FadeIn(world), Create(ring), FadeIn(craft), run_time=1.2)
    point = glow_dot(base, cfg.LAYER[0], 0.11)
    p_tag = txt("position", cfg.FONT["label"], cfg.LAYER[0]).next_to(base, RIGHT, buff=0.5)
    scene.play(FadeIn(point, scale=1.4), FadeIn(p_tag), run_time=0.9)
    scene.wait(1.0)
    vel = layer_arrow(1)
    v_tag = txt("velocity", cfg.FONT["label"], cfg.LAYER[1]).next_to(vel.tip(), RIGHT, buff=0.25)
    scene.add(vel)
    play_in(scene, t, 1, vel.grow_in(), FadeIn(v_tag), run_time=1.2)

    # --- 1. acceleration bends the path; jerk points back ------------------------------------------------------------------
    beat(scene, t, 1)
    acc = layer_arrow(2)
    a_tag = txt("acceleration", cfg.FONT["label"], cfg.LAYER[2]).next_to((acc.tip() + acc.tail()) / 2, UP, buff=0.4).shift(LEFT * 0.4)
    bend = Arc(radius=VIEW.unit, start_angle=-0.25, angle=0.5, arc_center=VIEW.center, stroke_color=cfg.LAYER[2],
               stroke_width=8)
    scene.add(acc)
    scene.play(acc.grow_in(), FadeIn(a_tag), run_time=1.2)
    scene.play(Create(bend), run_time=1.2)
    scene.play(FadeOut(bend), run_time=0.6)
    scene.wait(2.2)
    jerk = layer_arrow(3)
    j_tag = txt("jerk", cfg.FONT["label"], cfg.LAYER[3]).next_to(jerk.tip(), RIGHT, buff=0.25)
    scene.add(jerk)
    play_in(scene, t, 2, jerk.grow_in(), FadeIn(j_tag), run_time=1.2)

    # --- 2. the layers are derivatives ------------------------------------------------------------------------------------
    beat(scene, t, 2)
    head = words_panel("derivative\n= a measure of change", cfg.WHITE, size=cfg.FONT["body"], at=(PANEL_X, 2.0, 0), width=5.5)
    rows = VGroup(*[txt(w, cfg.FONT["body"], c) for w, c in (
        ("change in position", cfg.LAYER[1]),
        ("change in velocity", cfg.LAYER[2]),
        ("change in acceleration", cfg.LAYER[3]))])
    for reading in rows:
        fit_width(reading, 5.3)
    rows.arrange(DOWN, buff=0.5, aligned_edge=LEFT)
    rows.move_to([PANEL_X, -0.4, 0])
    scene.play(FadeIn(head, shift=UP * 0.1), run_time=0.8)
    for row, arrow in zip(rows, (vel, acc, jerk)):
        scene.play(FadeIn(row, shift=RIGHT * 0.12), Indicate(arrow, scale_factor=1.05), run_time=1.0)
        scene.wait(1.4)
    layer = chip("one new layer each", cfg.MUTED, cfg.FONT["small"]).move_to([PANEL_X, -2.6, 0])
    play_in(scene, t, 3, FadeIn(layer), run_time=0.8)

    # --- 3. the Class 11 formula, term by term -----------------------------------------------------------------------------
    beat(scene, t, 3)
    freeze(vel, acc, jerk)
    clear(scene, run_time=0.7)
    formula = eq([r"x", r"=", r"x_0", r"+", r"v_0 t", r"+", r"\tfrac{1}{2}\,a_0 t^2"], cfg.FONT["hero"])
    paint(formula, {2: cfg.LAYER[0], 4: cfg.LAYER[1], 6: cfg.LAYER[2]})
    fit_width(formula, 12.5)
    formula.move_to([0, 0.5, 0])
    tag = chip("a motion recipe", cfg.MUTED, cfg.FONT["small"]).move_to([0, 2.5, 0])
    names = VGroup(*[txt(w, cfg.FONT["small"], c).next_to(formula[i], DOWN, buff=0.45)
                     for i, w, c in ((2, "where", cfg.LAYER[0]), (4, "how fast", cfg.LAYER[1]),
                                     (6, "how it bends", cfg.LAYER[2]))])
    scene.play(FadeIn(tag), Write(formula[:2]), run_time=1.0)
    for i in (2, 4, 6):
        scene.play(FadeIn(formula[i - 1:i + 1] if i > 2 else formula[i], shift=UP * 0.1), run_time=0.8)
        scene.play(FadeIn(names[(i - 2) // 2]), run_time=0.5)
        scene.wait(0.6)

    # --- 4. secretly the start of a series ---------------------------------------------------------------------------------
    beat(scene, t, 4)
    more = eq(r"+\;\cdots", cfg.FONT["hero"], cfg.LAYER[3])
    row = VGroup(formula.copy(), more).arrange(RIGHT, buff=0.3)
    fit_width(row, 13.2)
    row.move_to([0, 0.5, 0])
    scene.play(FadeOut(names), run_time=0.4)
    scene.play(formula.animate.move_to(row[0]).scale(row[0].width / formula.width), run_time=0.7)
    scene.play(FadeIn(more, shift=LEFT * 0.2), run_time=0.6)
    start_of = result_label("the start of a Taylor series", cfg.RESULT, cfg.FONT["body"]).move_to([0, -1.9, 0])
    scene.play(FadeIn(start_of, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(more, color=cfg.LAYER[3], scale_factor=1.15)])
