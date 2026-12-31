"""Scene 06 — Four numbers, four quadrants. A larger plane with faint quadrant
numerals I–IV. Each of the brief's four numbers is walked to in turn: a
cyan leg along the real axis (right or left), a purple leg up or down, then
a gold dot with its label, and that quadrant's tile glows faintly:
3 + 2i (I), −2 + 3i (II), −3 − 2i (III), 2 − 3i (IV). On the right a
sign chart appears: (+, +) I, (−, +) II, (−, −) III, (+, −) IV — the signs
of a and b pick the quadrant. Last, equality: a + bi = c + di ⇔ a = c and
b = d, boxed, with the chip "one complex equation = two real equations".
Values from ``complex_models.QUADRANT_POINTS``.
"""

from manim_scenes.complex_props import *

POINTS = pm.QUADRANT_POINTS
CENTER = np.array([-3.0, -0.45, 0.0])
UNIT = 1.0
PANEL_X = 4.75
ROMAN = {1: "I", 2: "II", 3: "III", 4: "IV"}


class Scene06Quadrants(Scene):
    def construct(self) -> None:
        play_scene(self)


def make_plane() -> ComplexPlane:
    return ComplexPlane(CENTER, UNIT, (-4.2, 4.2), (-3.3, 3.1), ticks=(-2, 2), i_ticks=(-2, 2))


def tile(plane: ComplexPlane, q: int) -> Polygon:
    sx = 1 if q in (1, 4) else -1
    sy = 1 if q in (1, 2) else -1
    corners = [0, complex(4.2 * sx, 0), complex(4.2 * sx, (3.1 if sy > 0 else 3.3) * sy), complex(0, (3.1 if sy > 0 else 3.3) * sy)]
    poly = Polygon(*[plane.p(c) for c in corners], stroke_width=0, fill_color=cfg.ZVEC, fill_opacity=0.08)
    poly.set_z_index(-2)
    return poly


def walk(scene: Scene, plane: ComplexPlane, z: complex, run_time: float = 1.6) -> VGroup:
    """Cyan leg, purple leg, gold dot and label; the quadrant tile glows."""
    legs = plane.legs(z, width=6)
    dot = plane.dot(z, cfg.ZVEC, 0.13)
    # Lower-quadrant labels sit to the right of their dots, inside the safe area.
    side = {1: UR, 2: UL, 3: RIGHT, 4: RIGHT}[pm.quadrant(z)]
    label = cnum(z, cfg.FONT["body"]).next_to(plane.p(z), side, buff=0.12)
    glow = tile(plane, pm.quadrant(z))
    scene.play(Create(legs[0]), run_time=run_time * 0.45)
    scene.play(Create(legs[1]), run_time=run_time * 0.4)
    scene.play(FadeIn(dot, scale=1.4), FadeIn(label), FadeIn(glow), run_time=run_time * 0.4)
    return VGroup(legs, dot, label, glow)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "06", "Four numbers, four quadrants")
    plane = make_plane()
    numerals = VGroup()
    for q in (1, 2, 3, 4):
        sx = 1 if q in (1, 4) else -1
        sy = 1 if q in (1, 2) else -1
        # Near the origin, on the diagonals: clear of every plotted point and label.
        numerals.add(txt(ROMAN[q], cfg.FONT["section"], cfg.MUTED).set_opacity(0.45).move_to(
            plane.p(complex(1.15 * sx, 1.15 * sy))))

    # --- 0. 3 + 2i ------------------------------------------------------------------------------------------------------------
    scene.play(FadeIn(plane.group), FadeIn(numerals), run_time=1.0)
    marks = VGroup(walk(scene, plane, POINTS[0]))

    # --- 1. −2 + 3i ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    marks.add(walk(scene, plane, POINTS[1]))

    # --- 2. −3 − 2i and 2 − 3i ------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    marks.add(walk(scene, plane, POINTS[2]))
    scene.wait(1.2)
    marks.add(walk(scene, plane, POINTS[3]))

    # --- 3. the signs choose the quadrant --------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    head = eq(r"(\,\mathrm{sign}\ a,\ \mathrm{sign}\ b\,)", cfg.FONT["body"], cfg.WHITE).move_to([PANEL_X, 3.0, 0])
    rows = VGroup()
    for q, signs in ((2, ("-", "+")), (1, ("+", "+")), (3, ("-", "-")), (4, ("+", "-"))):
        cell = eq([r"(", signs[0], r",\ ", signs[1], r")\ \ \text{" + ROMAN[q] + "}"], cfg.FONT["small"], cfg.WHITE)
        paint(cell, {1: cfg.REAL, 3: cfg.IMAG})
        rows.add(cell)
    order = [rows[1], rows[0], rows[2], rows[3]]        # I, II, III, IV
    grid = VGroup(*order).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
    grid.next_to(head, DOWN, buff=0.35)
    scene.play(FadeIn(head), run_time=0.6)
    play_in(scene, t, 4, LaggedStart(*[FadeIn(r, shift=UP * 0.1) for r in order], lag_ratio=0.3), run_time=2.0)

    # --- 4. equality: two real equations -----------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    rule = VGroup(eq(r"a + bi = c + di", cfg.FONT["body"], cfg.WHITE),
                  eq(r"\iff\ a = c,\ \ b = d", cfg.FONT["body"], cfg.OUT)).arrange(DOWN, buff=0.2)
    rule_box = boxed(rule, cfg.RESULT).move_to([PANEL_X, -1.85, 0])
    two = VGroup(txt("one complex equation", cfg.FONT["tiny"], cfg.OUT), txt("= two real ones", cfg.FONT["tiny"], cfg.OUT))
    two.arrange(DOWN, buff=0.1).move_to([PANEL_X, -3.25, 0])
    scene.play(FadeIn(rule_box, scale=1.04), run_time=1.0)
    scene.play(FadeIn(two, shift=UP * 0.1), run_time=0.8)
    dots = [m[1] for m in marks]
    finish(scene, t, fill=lambda s: [LaggedStart(*[Indicate(d, color=cfg.ZVEC, scale_factor=1.5) for d in dots],
                                                 lag_ratio=0.25, run_time=s)])
