"""Sequence 41 — the Planck scale. A star collapses inside a forming horizon
to a red point: a singularity, where general relativity's description
breaks down; a chip asks for quantum effects. Three constant chips, G, ħ and
c, slide together into ℓ_P = √(ħG/c³) and its computed value ≈ 1.6 × 10⁻³⁵ m.
A logarithmic ruler of sizes from a person (1 m) down past an atom and a
proton to the Planck length, with the computed gap (≈ 20 powers of ten below
a proton). Three question chips: is space made of pieces? a smallest
length? we don't know. Four research paths, each with a small icon: string
theory (a vibrating loop), loop quantum gravity (a spin network), emergent
spacetime (a web of linked dots), effective theories (a wavy graviton line
between two particles). "None confirmed yet" and the closing question: is
spacetime the deepest layer?
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene41PlanckScale(Scene):
    def construct(self) -> None:
        play_scene(self)


def path_icon(kind: str, at, size: float = 1.0) -> VGroup:
    at = np.asarray(at, dtype=float)
    if kind == "string":
        a = np.linspace(0, 2 * PI, 120)
        r = size * (0.55 + 0.1 * np.sin(5 * a))
        return VGroup(VMobject(stroke_color=cfg.GOLD, stroke_width=4).set_points_smoothly(
            [at + np.array([x, y, 0]) for x, y in zip(r * np.cos(a), r * np.sin(a))]))
    if kind == "loop":
        rng = np.random.default_rng(4)
        pts = [at + size * np.array([x, y, 0]) for x, y in rng.uniform(-0.6, 0.6, (7, 2))]
        edges = [(0, 1), (1, 2), (2, 3), (3, 0), (1, 4), (4, 5), (5, 2), (3, 6), (6, 5)]
        return VGroup(*[Line(pts[i], pts[j], stroke_color=cfg.SPACETIME, stroke_width=3) for i, j in edges],
                      *[Dot(p, radius=0.07, color=cfg.WHITE) for p in pts])
    if kind == "emergent":
        rng = np.random.default_rng(8)
        pts = [at + size * np.array([x, y, 0]) for x, y in rng.uniform(-0.65, 0.65, (12, 2))]
        lines = VGroup()
        for i, p in enumerate(pts):
            near = sorted(range(len(pts)), key=lambda j: np.linalg.norm(pts[j] - p))[1:3]
            lines.add(*[Line(p, pts[j], stroke_color=cfg.PURPLE, stroke_width=2, stroke_opacity=0.7) for j in near])
        return VGroup(lines, *[Dot(p, radius=0.06, color=cfg.PURPLE) for p in pts])
    # effective: a wavy line exchanged between two particles
    a, b = at + LEFT * 0.7 * size, at + RIGHT * 0.7 * size
    xs = np.linspace(0, 1, 80)
    wiggle = VMobject(stroke_color=cfg.MEASURE, stroke_width=3).set_points_smoothly(
        [a + (b - a) * u + UP * 0.12 * size * np.sin(2 * PI * 5 * u) for u in xs])
    return VGroup(wiggle, Dot(a, radius=0.1, color=cfg.MATTER), Dot(b, radius=0.1, color=cfg.MATTER))


def play_scene(scene: Scene) -> None:
    t = start(scene, "41")

    # --- 0. Collapse to a singularity -------------------------------------------------------------------------
    centre = LEFT * 3.2 + DOWN * 0.2
    size = Knob(1.6)
    star = always_redraw(lambda: star_disc(centre, max(size.value, 0.04), glow=0.6))
    horizon = Circle(radius=0.9, stroke_color=cfg.HORIZON, stroke_width=4).move_to(centre)
    scene.add(star)
    scene.play(size.to(star, 0.9, rate_func=rate_functions.ease_in_quad), run_time=2.0)
    scene.play(Create(horizon), size.to(star, 0.04, rate_func=rate_functions.ease_in_quad), run_time=1.8)
    star.clear_updaters()
    point = glow_dot(centre, cfg.RED, 0.12)
    singular = txt("singularity", cfg.FONT["body"], cfg.RED).move_to(RIGHT * 2.8 + UP * 1.4)
    breaks = txt("general relativity breaks down", cfg.FONT["small"], cfg.WHITE).next_to(singular, DOWN, buff=0.3)
    scene.play(FadeOut(star), FadeIn(point, scale=2.0), FadeIn(singular), run_time=0.9)
    scene.play(FadeIn(breaks), run_time=0.7)
    scene.wait(2.4)
    quantum = chip("quantum effects take over? (no tested theory)", cfg.PURPLE, cfg.FONT["small"]).move_to(RIGHT * 2.8 + DOWN * 1.2)
    fit_width(quantum, 7.4)
    play_in(scene, t, 1, FadeIn(quantum, shift=UP * 0.15), run_time=0.8)

    # --- 1. The Planck length ------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(VGroup(horizon, point, singular, breaks, quantum)), run_time=0.6)
    consts = VGroup(eq_chip("G", cfg.FORCE, cfg.FONT["title"]), eq_chip(r"\hbar", cfg.PURPLE, cfg.FONT["title"]),
                    eq_chip("c", cfg.LIGHT, cfg.FONT["title"])).arrange(RIGHT, buff=1.6).move_to(UP * 1.6)
    names = VGroup(*[txt(n, cfg.FONT["small"], cfg.MUTED).next_to(c, DOWN, buff=0.25)
                     for n, c in zip(("gravity", "quantum", "relativity"), consts)])
    scene.play(LaggedStart(*[FadeIn(c, scale=1.2) for c in consts], lag_ratio=0.3), FadeIn(names), run_time=1.6)
    scene.wait(2.4)
    length = eq([r"\ell_P", "=", r"\sqrt{\hbar G / c^3}"], cfg.FONT["hero"])
    paint(length, {0: cfg.GOLD}).move_to(UP * 0.2)
    scene.play(FadeOut(names), consts.animate.scale(0.7).move_to(UP * 2.9), run_time=0.8)
    scene.play(Write(length), run_time=1.6)
    value = eq(rf"\approx {sci(pm.planck_length(), 1)}\ \text{{m}}", cfg.FONT["title"], cfg.GOLD).move_to(DOWN * 1.8)
    scene.wait(2.4)
    play_in(scene, t, 2, FadeIn(value, shift=UP * 0.15), run_time=1.0)

    # --- 2. A ruler of sizes; is space grainy? -------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(consts, length)), run_time=0.4)
    scene.play(value.animate.scale(0.75).move_to(RIGHT * 3.6 + UP * 3.0), run_time=0.5)
    axis = log_axis(-36, 0, length=12.4, at=UP * 0.6, tick_every=6, label_size=30)
    marks = [("you", 1.0, cfg.WHITE), ("atom", 1e-10, cfg.SPACETIME), ("proton", 2 * pm.PROTON_RADIUS_M, cfg.MATTER),
             ("Planck length", pm.planck_length(), cfg.GOLD)]
    pins = VGroup()
    for k, (name, size_m, colour) in enumerate(marks):
        x = axis.x_of(size_m)
        tick = Line([x, axis.y, 0], [x, axis.y + 0.7 + 0.0 * k, 0], stroke_color=colour, stroke_width=4)
        tag = txt(name, cfg.FONT["small"], colour).next_to(tick, UP, buff=0.1)
        pins.add(VGroup(tick, tag))
    scene.play(FadeIn(axis), run_time=0.8)
    scene.play(LaggedStart(*[FadeIn(p, shift=DOWN * 0.1) for p in pins], lag_ratio=0.3), run_time=1.6)
    gap = Brace(Line([axis.x_of(pm.planck_length()), axis.y - 0.6, 0], [axis.x_of(2 * pm.PROTON_RADIUS_M), axis.y - 0.6, 0]),
                DOWN, color=cfg.MUTED)
    gap_tag = txt(f"≈ {round(pm.planck_orders_below_proton())} powers of ten", cfg.FONT["small"], cfg.MUTED).next_to(gap, DOWN, buff=0.1)
    scene.play(GrowFromCenter(gap), FadeIn(gap_tag), run_time=0.8)
    questions = VGroup(*[chip(q, c, cfg.FONT["small"]) for q, c in (("made of pieces?", cfg.WHITE),
                                                                     ("a smallest length?", cfg.WHITE),
                                                                     ("we don't know", cfg.GOLD))]).arrange(RIGHT, buff=0.4)
    fit_width(questions, 13.0)
    questions.move_to(DOWN * 2.9)
    for q in questions:
        scene.play(FadeIn(q, shift=UP * 0.1), run_time=0.6)
        scene.wait(1.6)
    play_in(scene, t, 3, Indicate(questions[2], color=cfg.WHITE, scale_factor=1.05), run_time=1.0)

    # --- 3. Four paths ---------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(axis, pins, gap, gap_tag, questions, value)), run_time=0.7)
    paths = [("string", "string\ntheory", cfg.GOLD), ("loop", "loop quantum\ngravity", cfg.SPACETIME),
             ("emergent", "emergent\nspacetime", cfg.PURPLE), ("effective", "effective\ntheories", cfg.MEASURE)]
    xs = (-5.1, -1.7, 1.7, 5.1)
    columns = VGroup()
    for (kind, name, colour), x in zip(paths, xs):
        icon = path_icon(kind, [x, 0.6, 0], 1.3)
        label = txt(name, cfg.FONT["small"], colour)
        label.move_to([x, -1.4, 0])
        columns.add(VGroup(icon, label))
    for c in columns:
        scene.play(FadeIn(c, shift=UP * 0.15), run_time=0.8)
        scene.wait(2.6)
    play_in(scene, t, 4, Indicate(columns, color=cfg.WHITE, scale_factor=1.02), run_time=1.0)

    # --- 4. None confirmed; the deepest layer? --------------------------------------------------------------------
    beat(scene, t, 4)
    none = txt("none confirmed by experiment yet", cfg.FONT["body"], cfg.MUTED).move_to(DOWN * 2.6)
    scene.play(FadeIn(none), run_time=0.8)
    scene.wait(1.6)
    deepest = txt("is spacetime the deepest layer?", cfg.FONT["section"], cfg.GOLD).move_to(UP * 2.8)
    fit_width(deepest, 12.6)
    scene.play(FadeIn(deepest, shift=DOWN * 0.15), run_time=0.9)
    finish(scene, t, fill=lambda s: [Indicate(deepest, color=cfg.WHITE, scale_factor=1.02, run_time=s)])
