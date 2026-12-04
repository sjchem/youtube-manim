"""Scene 08 — from Schwarzschild to Wheeler. Karl Schwarzschild's portrait
(1916) beside Einstein's field equations and an arrow to "first exact
solution". A single round mass sits among faint curvature rings; then
r_s = 2GM/c² is boxed in gold and a purple dashed circle marks that radius
around the mass. Two orange question chips ask whether it is a mathematical
curiosity or something real. A glowing timeline grows along the bottom with
four milestones, each with its own animated icon above it: 1939 Oppenheimer
& Snyder — a ball of dust collapses inside a purple horizon ring; 1963 Kerr —
a wireframe spinning body; 1965 Penrose — converging light rays focus to a
purple point; 1967 Wheeler — the words BLACK HOLE in glowing gold. The
timeline clears and a lone star waits: how does nature build one?
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene08SchwarzschildToWheeler(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "08")
    clock = Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    drive(motor, clock, 1.0)

    # --- 0. Schwarzschild, 1916 ---------------------------------------------------------------------------------
    karl = portrait("schwarzschild", "Karl Schwarzschild", pm.HISTORY["schwarzschild"], height=3.6).move_to(LEFT * 4.6 + UP * 0.2)
    efe = eq([r"G_{\mu\nu}", r"=", r"\frac{8\pi G}{c^4}T_{\mu\nu}"], cfg.FONT["section"])
    paint(efe, {0: cfg.SPACETIME, 2: cfg.ENERGY}).move_to(RIGHT * 2.6 + UP * 1.6)
    arrow = Arrow(efe.get_bottom() + DOWN * 0.15, efe.get_bottom() + DOWN * 1.35, buff=0, stroke_width=6, color=cfg.MUTED)
    exact = chip("first exact solution", cfg.GREEN, cfg.FONT["body"]).next_to(arrow, DOWN, buff=0.2)
    scene.play(FadeIn(karl, shift=RIGHT * 0.2), run_time=1.0)
    scene.play(Write(efe), run_time=1.4)
    scene.wait(3.2)
    play_in(scene, t, 1, GrowArrow(arrow), FadeIn(exact, shift=DOWN * 0.1), run_time=1.0)

    # --- 1. A single round, non-rotating mass ---------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(VGroup(efe, arrow, exact)), karl.animate.scale(0.75).move_to(LEFT * 5.4 + UP * 0.6), run_time=0.8)
    centre = RIGHT * 1.8 + DOWN * 0.1
    mass = bead(centre, cfg.STAR_SURFACE, 0.55, glow=1.0)
    rings = VGroup(*[Circle(radius=r, stroke_color=cfg.GRID, stroke_width=3, stroke_opacity=0.9 - 0.12 * k).move_to(centre)
                     for k, r in enumerate((0.9, 1.3, 1.8, 2.4, 3.1))])
    scene.play(FadeIn(mass, scale=0.7), LaggedStart(*[Create(r) for r in rings], lag_ratio=0.15), run_time=1.6)
    play_in(scene, t, 2, rings.animate.scale(0.96), run_time=1.2, rate_func=there_and_back)

    # --- 2. The Schwarzschild radius ------------------------------------------------------------------------------
    beat(scene, t, 2)
    law = boxed(eq(r"r_s = \frac{2GM}{c^2}", 80, cfg.WHITE)).move_to(UP * 2.6 + RIGHT * 1.8)
    radius = DashedVMobject(Circle(radius=1.1, stroke_color=cfg.HORIZON, stroke_width=5).move_to(centre), num_dashes=30)
    rs_tag = eq("r_s", cfg.FONT["section"], cfg.HORIZON).next_to(radius, RIGHT, buff=0.15).shift(DOWN * 0.6)
    scene.play(FadeOut(rings), Write(law.body), run_time=1.4)
    scene.play(FadeIn(law.frame), Create(radius), FadeIn(rs_tag), run_time=1.2)
    play_in(scene, t, 3, Indicate(radius, color=cfg.WHITE, scale_factor=1.05), run_time=1.0)

    # --- 3. Curiosity, or real? ------------------------------------------------------------------------------------
    beat(scene, t, 3)
    q1 = chip("mathematics?", cfg.ORANGE, cfg.FONT["body"])
    q2 = chip("physical reality?", cfg.ORANGE, cfg.FONT["body"])
    VGroup(q1, q2).arrange(RIGHT, buff=0.6).move_to(DOWN * 3.1)
    scene.play(FadeIn(q1, shift=UP * 0.15), run_time=0.7)
    scene.wait(1.8)
    play_in(scene, t, 4, FadeIn(q2, shift=UP * 0.15), run_time=0.7)

    # --- 4. The timeline: 1939, Oppenheimer and Snyder -----------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(Group(karl, mass, radius, rs_tag, q1, q2)), law.animate.scale(0.6).to_corner(UR, buff=0.5),
               run_time=0.8)
    years = [pm.HISTORY[k] for k in ("oppenheimer_snyder", "kerr", "penrose", "wheeler")]
    line = timeline(years, y=-1.5)
    names = (("Oppenheimer", "& Snyder"), ("Kerr",), ("Penrose",), ("Wheeler",))
    name_tags = VGroup(*[VGroup(*[txt(part, cfg.FONT["tiny"], cfg.MUTED) for part in n]).arrange(DOWN, buff=0.08)
                         .next_to(lab, DOWN, buff=0.26) for n, lab in zip(names, line.labels)])
    scene.play(Create(line.line), FadeIn(line[0]), run_time=1.0)
    xs = line.xs
    icon_y = 0.9

    def reveal(k: int) -> None:
        scene.play(FadeIn(line.nodes[k], scale=1.6), FadeIn(line.labels[k]), FadeIn(name_tags[k]), run_time=0.6)

    reveal(0)
    rng = np.random.default_rng(cfg.SEED + 8)
    dust = rng.normal(size=(140, 2))
    dust = dust / np.linalg.norm(dust, axis=1, keepdims=True) * np.sqrt(rng.uniform(0, 1, (140, 1))) * 1.2
    squeeze = Knob(1.0)
    cloud = VGroup(*[Dot([xs[0] + p[0], icon_y + p[1], 0], radius=0.035, color=cfg.STAR_SURFACE) for p in dust])
    cloud.add_updater(lambda m: [d.move_to([xs[0] + p[0] * squeeze.value, icon_y + p[1] * squeeze.value, 0])
                                 for d, p in zip(m, dust)])
    horizon = Circle(radius=0.42, stroke_color=cfg.HORIZON, stroke_width=5).move_to([xs[0], icon_y, 0])
    scene.play(FadeIn(cloud), run_time=0.6)
    scene.play(squeeze.to(cloud, 0.05, rate_func=rush_into), Create(horizon), run_time=3.0)
    play_in(scene, t, 5, cloud.animate.set_opacity(0), run_time=0.6)

    # --- 5. 1963, Kerr: spinning black holes ---------------------------------------------------------------------
    beat(scene, t, 5)
    reveal(1)
    spin = Stage([xs[1], icon_y, 0], zoom=0.55, pitch=0.35)
    sphere_mesh(spin, (0, 0, 0), 1.0, cfg.HORIZON, lat=9, lon=18, squash=lambda th: 1.15 - 0.35 * np.cos(th) ** 2,
                spin=lambda: 1.6 * clock.value, opacity=0.8)
    show(scene, spin, 0.8)
    play_in(scene, t, 6, Wait(0.1), run_time=0.1)

    # --- 6. 1965, Penrose: singularities are hard to avoid ------------------------------------------------------
    beat(scene, t, 6)
    reveal(2)
    focus = np.array([xs[2], icon_y, 0])
    beams = VGroup(*[Line(focus + 1.3 * np.array([np.cos(a), np.sin(a), 0]), focus, stroke_color=cfg.GOLD, stroke_width=4)
                     for a in np.linspace(0, 2 * np.pi, 10, endpoint=False)])
    point = glow_dot(focus, cfg.HORIZON, 0.12)
    scene.play(LaggedStart(*[Create(b) for b in beams], lag_ratio=0.08), run_time=1.6)
    play_in(scene, t, 7, FadeIn(point, scale=2.0), beams.animate.set_opacity(0.35), run_time=0.8)

    # --- 7. 1967, Wheeler: "black hole" -------------------------------------------------------------------------
    beat(scene, t, 7)
    reveal(3)
    name = VGroup(Text("BLACK", font=cfg.TITLE_FONT, weight=BOLD, font_size=64, color=cfg.GOLD),
                  Text("HOLE", font=cfg.TITLE_FONT, weight=BOLD, font_size=64, color=cfg.GOLD)).arrange(DOWN, buff=0.1)
    name.set_stroke("#351F05", width=3, opacity=0.8, background=True)
    name.move_to([xs[3], icon_y, 0])
    shine = name.copy().set_fill(opacity=0).set_stroke(cfg.GOLD, width=14, opacity=0.18)
    decorative(shine)
    play_in(scene, t, 8, FadeIn(name, scale=1.2), FadeIn(shine), run_time=1.0)

    # --- 8. How does nature build one? -------------------------------------------------------------------------
    beat(scene, t, 8)
    hide(scene, spin, 0.7, FadeOut(VGroup(line, name_tags, horizon, beams, point, name, shine, law, cloud)))
    cloud.clear_updaters()
    star = bead(ORIGIN + UP * 0.2, cfg.STAR_SURFACE, 1.2, glow=1.4)
    build = txt("how does one form?", cfg.FONT["section"], cfg.CYAN).move_to(DOWN * 2.6)
    scene.play(FadeIn(star, scale=0.7), FadeIn(build), run_time=1.0)
    finish(scene, t, fill=lambda s: [star.animate(run_time=s, rate_func=there_and_back).scale(1.06)])
