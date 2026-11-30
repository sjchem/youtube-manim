"""Scene 09 — Dirac and antimatter. Dirac's portrait (1928) and his
equation, with green chips for relativity and spin. The relativistic energy
E = ±√(p²c² + m²c⁴) is plotted: a blue positive branch and a mirror-image
negative branch separated by a gap of 2mc², the lower one tagged
"negative energy?" and then "antimatter". A cloud chamber in a magnetic
field (⊙ markers, a lead plate) fills the frame; a seeded droplet track
curls the "wrong" way beside a dashed electron track. Anderson 1932; the
positron chip: same mass, positive charge, confirmed. Then the lesson: a
field sheet whose ripples appear and vanish — quantize the fields — and a
small spring with a mass and a question mark for what comes next.
"""

from manim_scenes.common import *


class Scene09DiracAndAntimatter(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "09", "Dirac and antimatter")
    dirac = portrait("dirac", "Paul Dirac", "1928", height=3.6).move_to(LEFT * 4.6 + DOWN * 0.2)
    dirac_eq = eq(r"(i\hbar\gamma^\mu\partial_\mu - mc)\,\psi = 0", cfg.FONT["title"], cfg.WHITE).move_to(RIGHT * 2.2 + UP * 0.6)
    scene.play(FadeIn(dirac, shift=RIGHT * 0.2), run_time=0.8)
    play_in(scene, t, 1, Write(dirac_eq), run_time=1.8)

    # --- 1. Relativity and spin ----------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    wins = VGroup(chip("special relativity", cfg.VALID, cfg.FONT["body"]),
                  chip("spin, naturally", cfg.VALID, cfg.FONT["body"])).arrange(RIGHT, buff=0.4)
    wins.next_to(dirac_eq, DOWN, buff=0.6)
    play_in(scene, t, 2, LaggedStart(*[FadeIn(w, shift=UP * 0.15) for w in wins], lag_ratio=0.5), run_time=1.4)

    # --- 2. Negative energy -----------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(Group(dirac, dirac_eq, wins)), run_time=0.5)
    axes = plot_axes((-3, 3), (-3.2, 3.2), x_length=7.0, y_length=6.0, at=LEFT * 2.6 + DOWN * 0.3, x_label="p", y_label="E")
    upper = curve_on(axes, lambda p: np.sqrt(p * p + 1.0), -2.8, 2.8, cfg.ELECTRON)
    lower = curve_on(axes, lambda p: -np.sqrt(p * p + 1.0), -2.8, 2.8, cfg.FIELD)
    rel = fit_width(eq(r"E = \pm\sqrt{p^2c^2 + m^2c^4}", cfg.FONT["section"], cfg.WHITE), 5.5).move_to(RIGHT * 3.9 + UP * 2.4)
    scene.play(Create(axes), Write(rel), run_time=1.2)
    scene.play(Create(upper), run_time=0.8)
    scene.play(Create(lower), run_time=0.8)
    gap = DoubleArrow(axes.c2p(0, -1), axes.c2p(0, 1), buff=0, color=cfg.MUTED, stroke_width=4)
    gap_tag = eq(r"2mc^2", cfg.FONT["body"], cfg.MUTED).next_to(gap, RIGHT, buff=0.2).shift(UP * 0.55)
    neg = txt("negative energy?", cfg.FONT["body"], cfg.FIELD).move_to(RIGHT * 3.9 + DOWN * 1.6)
    scene.play(GrowFromCenter(gap), FadeIn(gap_tag), FadeIn(neg), run_time=1.0)
    anti = VGroup(result_label("antimatter", cfg.POSITRON, cfg.FONT["section"]),
                  txt("positive physical energy", cfg.FONT["tiny"], cfg.MUTED)).arrange(DOWN, buff=0.18)
    anti.move_to(RIGHT * 4.3 + DOWN * 2.8)
    play_in(scene, t, 3, FadeIn(anti, scale=1.1), run_time=0.9)

    # --- 3. Anderson's cloud chamber ----------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(axes, upper, lower, rel, gap, gap_tag, neg, anti)), run_time=0.5)
    box = RoundedRectangle(width=9.4, height=5.8, corner_radius=0.3, stroke_color=cfg.MUTED, stroke_width=3,
                           fill_color=cfg.PANEL, fill_opacity=0.75).move_to(LEFT * 1.6 + UP * 0.2)
    lead = Rectangle(width=9.0, height=0.22, stroke_width=0, fill_color=cfg.METAL, fill_opacity=0.8).move_to(box.get_center() + UP * 0.6)
    lead_tag = txt("lead plate", cfg.FONT["tiny"], cfg.METAL).next_to(lead.get_left(), UR, buff=0.12).shift(RIGHT * 0.2)
    dots = VGroup()
    for x in np.linspace(-5.4, 2.2, 6):
        for y in np.linspace(-2.8, 2.2, 4):
            dots.add(VGroup(Circle(radius=0.13, stroke_color=cfg.B_FIELD, stroke_width=2.5, fill_opacity=0),
                            Circle(radius=0.035, stroke_width=0, fill_color=cfg.B_FIELD, fill_opacity=1))
                     .move_to([x, y + 0.3, 0]).set_opacity(0.5))
    b_tag = eq(r"\mathbf{B}\ \odot", cfg.FONT["body"], cfg.B_FIELD).move_to(box.get_corner(UL) + RIGHT * 0.8 + DOWN * 0.45)
    anderson = portrait("anderson", "Carl Anderson", "1932", height=2.6).move_to(RIGHT * 5.6 + UP * 1.0)
    scene.play(FadeIn(box), FadeIn(dots), FadeIn(lead), FadeIn(lead_tag), FadeIn(b_tag), FadeIn(anderson), run_time=1.0)
    # B points out of the screen; a positive charge moving up bends to the right (F = q v × B), an electron to the left.
    bottom = box.get_bottom() + UP * 0.15
    bend = bottom + UP * 0.9
    radius = 1.7
    arc = Arc(radius=radius, start_angle=PI, angle=-0.8 * PI, arc_center=bend + RIGHT * radius)
    rng = np.random.default_rng(cfg.SEED + 9)
    path = VMobject().set_points_as_corners([bottom, bend])
    path.append_points(arc.points)
    track = VGroup(*[Dot(path.point_from_proportion(s) + np.append(rng.normal(0, 0.03, 2), 0), radius=0.045,
                         color=cfg.POSITRON) for s in np.linspace(0, 1, 120)])
    scene.play(LaggedStart(*[FadeIn(d, scale=2) for d in track], lag_ratio=0.02), run_time=2.6)
    mirror_arc = Arc(radius=radius, start_angle=0, angle=0.8 * PI, arc_center=bend + LEFT * radius)
    e_path = DashedVMobject(VMobject().set_points(np.concatenate([Line(bottom, bend).points, mirror_arc.points])),
                            num_dashes=36)
    e_path.set_stroke(cfg.ELECTRON, width=3, opacity=0.7)
    e_tag = VGroup(txt("an electron", cfg.FONT["tiny"], cfg.ELECTRON), txt("would bend left", cfg.FONT["tiny"], cfg.ELECTRON))
    e_tag.arrange(DOWN, buff=0.08).move_to([bend[0] - radius - 0.3, box.get_bottom()[1] - 0.55, 0])
    scene.play(Create(e_path), FadeIn(e_tag), run_time=1.4)
    wrong = VGroup(txt("this one", cfg.FONT["small"], cfg.POSITRON), txt("bends right", cfg.FONT["small"], cfg.POSITRON))
    wrong.arrange(DOWN, buff=0.08).move_to([bend[0] + radius + 0.3, box.get_bottom()[1] - 0.55, 0])
    play_in(scene, t, 4, FadeIn(wrong), run_time=0.6)

    # --- 4. The positron ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    card = VGroup(result_label("the positron", cfg.POSITRON, cfg.FONT["section"]),
                  txt("electron's mass", cfg.FONT["small"], cfg.WHITE),
                  txt("positive charge", cfg.FONT["small"], cfg.WHITE)).arrange(DOWN, buff=0.28)
    fit_width(card, 3.9)
    card.move_to(RIGHT * 5.4 + UP * 0.4)
    ok = check_mark(0.3).next_to(card, DOWN, buff=0.3)
    scene.play(FadeOut(anderson), run_time=0.4)
    play_in(scene, t, 5, FadeIn(card, scale=1.05), Create(ok), run_time=0.8)

    # --- 5. Quantize the fields ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(Group(box, dots, lead, lead_tag, b_tag, track, e_path, e_tag, wrong, card, ok)), run_time=0.6)
    lesson = VGroup(VGroup(txt("quantum mechanics", cfg.FONT["body"], cfg.WHITE), check_mark(0.24)).arrange(RIGHT, buff=0.3),
                    VGroup(txt('fixed particle number', cfg.FONT["body"], cfg.WHITE), cross_mark(0.2)).arrange(RIGHT, buff=0.3))
    lesson.arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(UP * 2.4)
    scene.play(FadeIn(lesson[0]), run_time=0.6)
    scene.play(FadeIn(lesson[1]), run_time=0.6)
    clock = Knob(0.0)
    stage = Stage((0.0, -1.4, 0.0), zoom=0.95, yaw=-0.3, pitch=0.45, sway=0.03)
    blips = ((-3.6, 0.3), (0.8, 2.4), (3.8, 4.1), (-1.6, 5.6))
    field_sheet(stage, lambda x, z: calm(x, z, clock.value)
                + sum(packet(x, z, c, 0.8 * max(0.0, np.sin(np.pi * np.clip((clock.value - s) / 2.4, 0, 1))), z0=zc)
                      for (c, s), zc in zip(blips, (-0.8, 0.9, -0.4, 0.6))), cfg.FIELD, span_z=2.2)
    drive(stage, clock, 1.0)
    show(scene, stage, 0.8)
    born = boxed(txt("quantize the fields themselves", cfg.FONT["section"], cfg.FIELD), cfg.FIELD).move_to(DOWN * 3.0)
    scene.play(FadeIn(born, shift=UP * 0.15), run_time=0.8)
    play_in(scene, t, 6, Indicate(born, color=cfg.WHITE, scale_factor=1.04), run_time=1.4)

    # --- 6. Next: a mass on a spring ------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    hide(scene, stage, 0.6, FadeOut(born), FadeOut(lesson))
    wall = Rectangle(width=0.3, height=1.8, stroke_width=0, fill_color=cfg.METAL, fill_opacity=0.8).move_to(LEFT * 3.0)
    coil = VMobject(stroke_color=cfg.METAL, stroke_width=5).set_points_as_corners(
        [np.array([x, 0.35 * np.sin(14 * np.pi * (x + 2.85) / 3.3), 0]) for x in np.linspace(-2.85, 0.45, 120)])
    mass = Square(side_length=1.1, stroke_color=cfg.CYAN, stroke_width=4, fill_color=cfg.CYAN, fill_opacity=0.25).move_to(RIGHT * 1.0)
    ask = txt("?", 120, cfg.FIELD).move_to(RIGHT * 3.4)
    spring = VGroup(wall, coil, mass, ask).move_to(UP * 0.2)
    scene.play(FadeIn(spring), run_time=0.8)
    finish(scene, t, fill=lambda s: [Wiggle(mass, scale_value=1.05, rotation_angle=0.02 * TAU, run_time=s)])
