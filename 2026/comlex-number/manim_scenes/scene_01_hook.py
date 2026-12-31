"""Scene 01 — Multiplication that turns. A complex plane fades in with one gold
arrow, z = 2 + i. "× 2": a green copy twice as long grows along the same
line (2z = 4 + 2i). "× (−1)": a green copy points the opposite way (−z).
Both copies retire. "× i": the gold arrow itself turns a quarter circle
counterclockwise, keeping its length, while a rose arc traces the turn and a
"90°" tag appears. Three more quarter turns: a counter chip "× i" ticks 2, 3,
4, rose arcs close the full circle, and green dots mark z, iz, −z, −iz; after
four the arrow is home. Then the plane dims: i² = −1 in large type and four
chips — AC circuits, sound, signals, quantum mechanics. The plane leaves and
the central question fills the screen: "How can multiplication turn an arrow?" A unit circle with a turning point recalls the
trigonometry master class; it dims and keeps turning behind the title card;
a five-step roadmap chip row closes the scene. Values from ``complex_models.HOOK``.
"""

from manim_scenes.complex_props import *

H = pm.HOOK
PLANE_AT = np.array([0.0, -0.35, 0.0])
UNIT = 1.15


class Scene01Hook(Scene):
    def construct(self) -> None:
        play_scene(self)


def make_plane() -> ComplexPlane:
    return ComplexPlane(PLANE_AT, UNIT, (-5.4, 5.4), (-2.7, 3.0), ticks=(), i_ticks=())


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "01")
    plane = make_plane()
    phi = ValueTracker(0.0)

    def tip() -> complex:
        return H.z * cmath.exp(1j * phi.get_value())

    # --- 0. an arrow; ×2 stretches; ×(−1) flips ----------------------------------------------------------------------------
    scene.play(FadeIn(plane.group), run_time=1.2)
    z_arrow = plane.arrow(tip, cfg.ZVEC, width=0.11, tip_len=0.34)
    z_tag = live(VMobject(), lambda: eq("z", cfg.FONT["section"], cfg.ZVEC).move_to(
        plane.p(tip() * 1.0) + 0.42 * mu.unit(plane.p(tip()) - plane.p(0)) + 0.3 * UP))
    scene.add(z_arrow)
    scene.play(z_arrow.grow_in(), FadeIn(z_tag), run_time=1.2)
    double = plane.arrow(H.doubled, cfg.OUT, width=0.08, tip_len=0.3)
    double.set_z_index(-1)
    d_tag = eq("2z", cfg.FONT["section"], cfg.OUT).next_to(plane.p(H.doubled), UP, buff=0.2)
    times2 = chip("× 2", cfg.OUT, cfg.FONT["body"]).move_to([-4.6, 2.9, 0])
    scene.add(double)
    scene.play(double.grow_in(), FadeIn(times2), run_time=1.4)
    scene.play(FadeIn(d_tag, shift=UP * 0.1), run_time=0.6)
    flip = plane.arrow(H.flipped, cfg.OUT, width=0.08, tip_len=0.3)
    f_tag = eq("-z", cfg.FONT["section"], cfg.OUT).next_to(plane.p(H.flipped), DOWN, buff=0.2)
    times_m1 = chip("× (−1)", cfg.OUT, cfg.FONT["body"]).move_to([-4.6, 2.9, 0])
    scene.wait(1.2)
    scene.play(fade_through(times2, times_m1), run_time=0.7)
    scene.add(flip)
    scene.play(flip.grow_in(), FadeIn(f_tag, shift=DOWN * 0.1), run_time=1.4)

    # --- 1. × i turns it a quarter --------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    for m in (double, flip):
        m.clear_updaters()
    scene.play(FadeOut(VGroup(double, flip, d_tag, f_tag)), run_time=0.6)
    times_i = chip("× i", cfg.ZVEC, cfg.FONT["section"]).move_to([-4.6, 2.9, 0])
    scene.play(fade_through(times_m1, times_i), run_time=0.7)
    base = cmath.phase(H.z)
    r = abs(H.z) * UNIT
    trail = angle_arc(plane, base, lambda: base + phi.get_value(), radius=r, color=cfg.ANGLE, width=5)
    scene.add(trail)
    scene.wait(2.0)
    scene.play(phi.animate.set_value(PI / 2), run_time=2.6, rate_func=smooth)
    quarter = txt("90°", cfg.FONT["body"], cfg.ANGLE).move_to(plane.p(cmath.rect(abs(H.z) * 0.62, base + PI / 4)))
    same = txt("same length", cfg.FONT["small"], cfg.MUTED).next_to(times_i, DOWN, buff=0.3)
    play_in(scene, t, 2, FadeIn(quarter, scale=1.2), FadeIn(same), run_time=0.9)

    # --- 2. again, again, again: home ------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(quarter, same)), run_time=0.5)
    marks = VGroup(plane.dot(H.cycle()[0], cfg.OUT, 0.11), plane.dot(H.cycle()[1], cfg.OUT, 0.11))
    scene.play(FadeIn(marks), run_time=0.5)
    counter = VGroup()
    for k in (2, 3, 4):
        new_count = eq(rf"\times\, i^{{{k}}}" if k > 1 else r"\times\, i", cfg.FONT["body"], cfg.ZVEC)
        new_count.next_to(times_i, DOWN, buff=0.3)
        anims = [phi.animate.set_value(k * PI / 2)]
        if len(counter):
            anims.append(fade_through(counter, new_count))
        else:
            anims.append(FadeIn(new_count))
        scene.play(*anims, run_time=1.7, rate_func=smooth)
        counter = new_count
        if k < 4:
            dot = plane.dot(H.cycle()[k], cfg.OUT, 0.11)
            marks.add(dot)
            scene.play(FadeIn(dot, scale=1.3), run_time=0.35)
    home = txt("home", cfg.FONT["body"], cfg.OUT).next_to(plane.p(H.z), RIGHT, buff=0.45)
    play_in(scene, t, 3, FadeIn(home, shift=LEFT * 0.1), Indicate(marks[0], scale_factor=1.6, color=cfg.OUT),
            run_time=1.0)

    # --- 3. i² = −1, and where it works ---------------------------------------------------------------------------------------
    beat(scene, t, 3)
    phi.set_value(0.0)
    trail.clear_updaters()
    z_tag.clear_updaters()
    rule = eq(r"i^2 = -1", cfg.FONT["hero"], cfg.WHITE)
    rule[0][0].set_color(cfg.IMAG)
    rule.move_to([0, 1.35, 0])
    rule_back = BackgroundRectangle(rule, color=cfg.BG, fill_opacity=0.85, buff=0.3)
    # Stroke opacity only: set_opacity would fill the open trail arc.
    scene.play(plane.group.animate.set_opacity(0.18), marks.animate.set_opacity(0.18),
               trail.animate.set_stroke(opacity=0.18), FadeOut(VGroup(home, counter, times_i, z_tag)),
               z_arrow.fade_to(0.35), run_time=0.9)
    scene.play(FadeIn(rule_back), Write(rule), run_time=1.4)
    uses = VGroup(chip("AC circuits", cfg.REAL), chip("sound", cfg.IMAG), chip("signals", cfg.ZVEC),
                  chip("quantum mechanics", cfg.OUT)).arrange(RIGHT, buff=0.35)
    fit_width(uses, 13.6)
    uses.move_to([0, -1.2, 0])
    scene.wait(3.0)
    play_in(scene, t, 4, LaggedStart(*[FadeIn(u, shift=UP * 0.15) for u in uses], lag_ratio=0.45), run_time=3.2)

    # --- 4. the central question -----------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    question = VGroup(txt("How can multiplication", cfg.FONT["section"], cfg.WHITE),
                      txt("turn an arrow?", cfg.FONT["section"], cfg.ZVEC)).arrange(DOWN, buff=0.3)
    question.move_to([0, 0.5, 0])
    why = txt("Why exactly a quarter turn?", cfg.FONT["body"], cfg.ANGLE).next_to(question, DOWN, buff=0.55)
    z_arrow.clear_updaters()
    scene.play(FadeOut(VGroup(rule, rule_back, uses, plane.group, marks, trail, z_arrow)), run_time=0.8)
    scene.play(FadeIn(question[0], shift=UP * 0.1), run_time=1.0)
    scene.play(FadeIn(question[1], shift=UP * 0.1), run_time=1.0)
    scene.wait(3.0)
    play_in(scene, t, 5, FadeIn(why, shift=UP * 0.1), run_time=1.0)

    # --- 5. the bridge from trigonometry, then the title ------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(question, why)), run_time=0.6)
    ring_c = np.array([0.0, 0.4, 0.0])
    ring = Circle(radius=1.5, stroke_color=cfg.UNIT, stroke_width=4).move_to(ring_c)
    turn = ValueTracker(0.3)
    point = live(VGroup(), lambda: glow_dot(ring_c + 1.5 * np.array([np.cos(turn.get_value()), np.sin(turn.get_value()), 0]),
                                            cfg.ZVEC, 0.12))
    radius_line = live(VMobject(), lambda: Line(ring_c, ring_c + 1.5 * np.array(
        [np.cos(turn.get_value()), np.sin(turn.get_value()), 0]), stroke_color=cfg.ZVEC, stroke_width=5))
    recall = txt("last time: trigonometry, a turning point", cfg.FONT["small"], cfg.MUTED).move_to([0, -2.0, 0])
    scene.play(Create(ring), FadeIn(radius_line), FadeIn(point), FadeIn(recall), run_time=1.0)
    scene.play(turn.animate.set_value(0.3 + TAU), run_time=3.6, rate_func=smooth)
    card = title_card(cfg.PROJECT_TITLE, cfg.VIDEO_SUBTITLE)
    card.move_to([0, 0.4, 0])
    # The turning point stays behind the title, dimmed, and keeps turning.
    for m in (point, radius_line):
        m.clear_updaters()
    # A glow dot cannot be dimmed by set_opacity (its halo layers turn solid): it leaves.
    scene.play(FadeOut(VGroup(recall, point)), ring.animate.set_stroke(opacity=0.22),
               radius_line.animate.set_stroke(opacity=0.3), run_time=0.6)
    spin = VGroup(radius_line)
    play_in(scene, t, 6, FadeIn(card, scale=1.04), Rotate(spin, PI / 3, about_point=ring_c), run_time=1.4)

    # --- 6. the road map ----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    steps = ["number line", "plane", "arithmetic", "rotation", "Euler"]
    colors = [cfg.MUTED, cfg.REAL, cfg.OUT, cfg.ZVEC, cfg.ANGLE]
    road = VGroup()
    for k, (name, color) in enumerate(zip(steps, colors)):
        road.add(chip(name, color, cfg.FONT["tiny"]))
        if k < len(steps) - 1:
            road.add(txt("→", cfg.FONT["small"], cfg.MUTED))
    road.arrange(RIGHT, buff=0.22)
    fit_width(road, 14.2)
    road.move_to([0, -2.55, 0])
    scene.play(card.animate.shift(UP * 0.7), Rotate(spin, PI / 6, about_point=ring_c), run_time=0.7)
    scene.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.1) for m in road], lag_ratio=0.25), run_time=2.2)
    finish(scene, t, fill=lambda s: [Indicate(road[6], color=cfg.ZVEC, scale_factor=1.12),
                                     Rotate(spin, s * 0.5, about_point=ring_c, rate_func=linear)])
