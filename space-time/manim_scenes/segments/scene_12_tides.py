"""Sequence 12 — tides. Two panels above the curve of the Earth. Left: two
balls released side by side fall along computed paths toward the Earth's
centre (dashed guides converge there) and drift together; a teal bracket
between them shrinks. Right: two balls stacked one above the other; the lower
one feels stronger gravity and the bracket grows (paths from Newton's law,
GM exaggerated and labelled). A falling lab holds a ring of free particles:
the uniform amber pull on every particle fades away (free fall cancels it),
but the ring still stretches along the radial direction and squeezes
sideways, the computed vacuum tidal tensor diag(2, −1, −1), with short cyan
tidal arrows left behind. Chip: tides = curvature. The ring settles into the
film's clock lattice: maybe gravity is geometry.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene12Tides(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "12")

    # --- 0. Can free fall make gravity disappear? --------------------------------------------------------
    planet = earth_globe(DOWN * 9.4, 6.0)
    planet.keep_in_frame = False
    lab = RoundedRectangle(width=2.0, height=2.0, corner_radius=0.12, stroke_color=cfg.STEEL, stroke_width=4,
                           fill_color=cfg.PANEL_2, fill_opacity=0.6).move_to(UP * 1.6)
    ask = chip("gone completely?", cfg.WHITE, cfg.FONT["body"]).move_to(RIGHT * 4.4 + UP * 2.8)
    scene.play(FadeIn(planet, shift=UP * 0.3), FadeIn(lab), run_time=1.0)
    scene.play(lab.animate(rate_func=rate_functions.ease_in_quad).shift(DOWN * 0.8), FadeIn(ask), run_time=1.6)
    play_in(scene, t, 1, FadeOut(lab), run_time=0.6)

    # --- 1. Side by side: they drift together -------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(ask), FadeOut(planet), run_time=0.6)
    scale = 0.85
    centres = (LEFT * 3.7 + DOWN * 6.2, RIGHT * 3.7 + DOWN * 6.2)
    caps = Group(*[earth_globe(c, 2.2, glow=0.5) for c in centres])
    for cap in caps:
        cap.keep_in_frame = False
    side = pm.tidal_pair((0.8, 0.0), centre_distance=7.0, duration=2.0)
    stack = pm.tidal_pair((0.0, 0.62), centre_distance=7.0, duration=2.0)

    def screen(c, p):
        return c + scale * np.array([p[0], p[1], 0.0])

    step = Knob(0.0)

    def at(pairs, c, i):
        k = int(np.clip(step.value, 0, 1) * (len(pairs) - 1))
        return screen(c, pairs[k, i])

    balls = VGroup()
    for pairs, c in ((side, centres[0]), (stack, centres[1])):
        for i in range(2):
            b = Circle(radius=0.2, stroke_width=0, fill_color=cfg.STEEL, fill_opacity=1)
            b.add_updater(lambda m, pairs=pairs, c=c, i=i: m.move_to(at(pairs, c, i)))
            balls.add(b)
    guides = VGroup(*[DashedLine(screen(centres[0], side[0, i]), centres[0] + UP * 2.2, stroke_color=cfg.MUTED,
                                 stroke_width=2.5, dash_length=0.12) for i in range(2)])
    gap_l = always_redraw(lambda: Line(at(side, centres[0], 0) + DOWN * 0.38, at(side, centres[0], 1) + DOWN * 0.38,
                                       stroke_color=cfg.MEASURE, stroke_width=5))
    gap_r = always_redraw(lambda: Line(at(stack, centres[1], 0) + RIGHT * 0.38, at(stack, centres[1], 1) + RIGHT * 0.38,
                                       stroke_color=cfg.MEASURE, stroke_width=5))
    names = VGroup(chip("side by side", cfg.WHITE, cfg.FONT["small"]).move_to(LEFT * 3.7 + UP * 3.2),
                   chip("stacked", cfg.WHITE, cfg.FONT["small"]).move_to(RIGHT * 3.7 + UP * 3.2))
    note = txt("pull exaggerated", cfg.FONT["tiny"], cfg.MUTED).move_to(UP * 3.2)
    scene.add(balls[0], balls[1])
    scene.play(FadeIn(caps[0]), FadeIn(balls[0]), FadeIn(balls[1]), FadeIn(names[0]), Create(guides), FadeIn(note),
               run_time=1.0)
    scene.add(gap_l)
    scene.wait(1.0)
    play_in(scene, t, 2, step.to(gap_l, 1.0, rate_func=linear), run_time=6.0)

    # --- 2. Stacked: they drift apart ---------------------------------------------------------------------
    beat(scene, t, 2)
    step2 = Knob(0.0)
    for b in balls[:2]:
        b.clear_updaters()
    gap_l.clear_updaters()

    def at2(i):
        k = int(np.clip(step2.value, 0, 1) * (len(stack) - 1))
        return screen(centres[1], stack[k, i])

    for i, b in enumerate(balls[2:]):
        b.add_updater(lambda m, i=i: m.move_to(at2(i)))
    gap_r = always_redraw(lambda: Line(at2(0) + RIGHT * 0.38, at2(1) + RIGHT * 0.38, stroke_color=cfg.MEASURE,
                                       stroke_width=5))
    scene.add(balls[2], balls[3])
    scene.play(FadeIn(caps[1]), FadeIn(balls[2]), FadeIn(balls[3]), FadeIn(names[1]), run_time=0.8)
    scene.add(gap_r)
    play_in(scene, t, 3, step2.to(gap_r, 1.0, rate_func=linear), run_time=6.0)

    # --- 3. Tidal effects inside a falling lab ----------------------------------------------------------------
    beat(scene, t, 3)
    for b in balls[2:]:
        b.clear_updaters()
    gap_r.clear_updaters()
    scene.play(FadeOut(Group(caps, balls, guides, gap_l, gap_r, names, note)), run_time=0.7)
    box = RoundedRectangle(width=5.4, height=5.4, corner_radius=0.2, stroke_color=cfg.STEEL, stroke_width=4,
                           fill_color=cfg.PANEL_2, fill_opacity=0.5).move_to(LEFT * 2.0 + UP * 0.2)
    c = box.get_center()
    angles = np.linspace(0, 2 * np.pi, 16, endpoint=False)
    ring0 = np.column_stack([np.sin(angles), np.cos(angles), np.zeros_like(angles)]) * 1.6
    strain = Knob(0.0)

    def ring_points() -> np.ndarray:
        """pm's radial axis (x) is drawn vertically, toward the Earth below."""
        q = pm.tidal_ball(ring0, strain.value, "vacuum")
        return np.column_stack([q[:, 1], q[:, 0], np.zeros(len(q))])

    dots = VGroup(*[Dot(radius=0.11, color=cfg.WHITE) for _ in angles])
    dots.add_updater(lambda m: [d.move_to(c + p) for d, p in zip(m, ring_points())])
    outline = always_redraw(lambda: VMobject(stroke_color=cfg.SPACETIME, stroke_width=3, stroke_opacity=0.6)
                            .set_points_smoothly([c + p for p in ring_points()] + [c + ring_points()[0]]))
    uniform = VGroup(*[VecArrow(c + p + DOWN * 0.15, c + p + DOWN * 0.85, cfg.FORCE, width=0.05, tip_len=0.16,
                                live=False) for p in ring_points()[::2]])
    down = txt("toward the Earth", cfg.FONT["small"], cfg.MUTED).next_to(box, DOWN, buff=0.25)
    scene.play(FadeIn(box), FadeIn(dots), FadeIn(down), run_time=0.8)
    scene.add(outline)
    scene.play(FadeIn(uniform), run_time=0.8)
    scene.wait(1.4)
    cancel_tag = chip("free fall cancels this", cfg.FORCE, cfg.FONT["small"]).move_to(RIGHT * 4.3 + UP * 2.4)
    scene.play(FadeIn(cancel_tag), run_time=0.6)
    play_in(scene, t, 4, FadeOut(uniform), run_time=1.0)

    # --- 4. ...but not the tides ---------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(strain.to(dots, 0.15, rate_func=smooth), run_time=2.6)
    tide_arrows = VGroup()
    for v in (UP, DOWN):
        tide_arrows.add(VecArrow(c + v * 2.25, c + v * 2.7, cfg.SPACETIME, width=0.07, tip_len=0.2, live=False))
    for h in (LEFT, RIGHT):
        tide_arrows.add(VecArrow(c + h * 1.95, c + h * 1.45, cfg.SPACETIME, width=0.07, tip_len=0.2, live=False))
    left_tag = chip("tides remain", cfg.SPACETIME, cfg.FONT["small"]).move_to(RIGHT * 4.3 + UP * 1.2)
    scene.play(FadeIn(tide_arrows), FadeIn(left_tag), run_time=0.8)
    equal = boxed(txt("tides = curvature", cfg.FONT["body"], cfg.GOLD)).move_to(RIGHT * 4.3 + DOWN * 1.0)
    play_in(scene, t, 5, FadeIn(equal, scale=1.04), run_time=1.0)

    # --- 5. A property of geometry itself? -------------------------------------------------------------------
    beat(scene, t, 5)
    dots.clear_updaters()
    outline.clear_updaters()
    scene.play(FadeOut(VGroup(box, dots, outline, tide_arrows, down, cancel_tag, left_tag, equal)), run_time=0.8)
    stage = Stage(UP * 0.6, zoom=0.98, yaw=0.5, pitch=0.42, sway=0.03)
    lattice = ClockLattice(mass=0.0)
    stage.add_body(lattice)
    ball = lattice_mass(stage, (0.0, 0.0, 0.0), 0.42, cfg.EARTH_BLUE, glow=0.6)
    show(scene, stage, 1.0)
    scene.play(set_attr(stage, lattice, "mass", 1.0, rate_func=smooth), *stage.turn(yaw=0.8), run_time=3.0)
    idea = chip("gravity as geometry?", cfg.GEOMETRY, cfg.FONT["body"]).move_to(DOWN * 3.15)
    scene.play(FadeIn(idea, shift=UP * 0.15), run_time=0.8)
    finish(scene, t, stage)
