"""Three compact live 3D models compare sound in air, a water surface and
an electromagnetic wave, before the ether question leads into the
Michelson–Morley interferometer. Short labels leave the explanation to
narration; the date box and subsequent results remain inset from the edges.
"""

from manim_scenes.common import *


class Scene06NoEtherRequired(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "06", "No ether required")
    rng = np.random.default_rng(cfg.SEED + 6)
    # Three compact live models; the narration supplies the medium question.
    phase = Knob(0.0)
    panels, models = VGroup(), []
    centers = (-4.35, 0.0, 4.35)
    for x, label, color in zip(centers, ("sound · air", "water wave", "light · ?"),
                                (cfg.MUTED, cfg.BLUE, cfg.PHOTON)):
        box = panel(3.8, 3.1).move_to([x, 0.65, 0])
        name = fit_width(txt(label, cfg.FONT["small"], color), 3.5).next_to(box, DOWN, buff=0.28)
        panels.add(VGroup(box, name))
    panels.set_z_index(-1)

    air = Stage((-4.35, 0.65, 0), zoom=0.65, yaw=-0.3, pitch=0.2, sway=0.025)
    initial = rng.uniform([-1.8, -0.9, -0.9], [1.8, 0.9, 0.9], (80, 3))
    def air_positions():
        points = initial.copy()
        points[:, 0] += 0.18 * np.sin(3.4 * initial[:, 0] - phase.value)
        return points
    air.add_body(Block((0, 0, 0), (4.4, 2.4, 2.5), cfg.MUTED, opacity=0.055, edge=cfg.MUTED),
                 Dots(air_positions, cfg.MUTED, radius=0.065))
    water = Stage((0, 0.65, 0), zoom=0.5, yaw=-0.24, pitch=0.6, sway=0.025)
    field_sheet(water, lambda x, z: 0.38 * np.sin(2.3 * x - phase.value), cfg.BLUE,
                span_x=3.0, span_z=1.8, nx=30, nz=9, width=1.8, opacity=0.8, glow=False)
    light = Stage((4.35, 0.65, 0), zoom=0.5, yaw=-0.25, pitch=0.3, sway=0.025)
    xs = np.linspace(-3, 3, 100)
    light.add_body(Segment((-3, 0, 0), (3, 0, 0), cfg.MUTED, opacity=0.35),
                   Curve(lambda: np.column_stack([xs, 0.85 * np.sin(2.3 * xs - phase.value), np.zeros_like(xs)]),
                         cfg.E_FIELD, width=4, glow=True),
                   Curve(lambda: np.column_stack([xs, np.zeros_like(xs), 0.85 * np.sin(2.3 * xs - phase.value)]),
                         cfg.B_FIELD, width=4, glow=True))
    models = (air, water, light)
    drive(air, phase, 1.2)
    for model in models:
        model.presence = 0.0
        model.refresh()
    scene.add(panels, *models)
    scene.play(FadeIn(panels), *[model.fade(model, 1.0) for model in models], run_time=3.0)
    ether = result_label("the luminiferous ether?", cfg.FIELD, cfg.FONT["section"]).move_to(DOWN * 2.85)
    play_in(scene, t, 1, FadeIn(ether, shift=UP * 0.15), run_time=1.2)

    # --- 1. Michelson and Morley -------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(panels), FadeOut(ether), *[model.fade(model, 0.0) for model in models], run_time=0.6)
    for model in models:
        for member in model.get_family():
            member.clear_updaters()
        scene.remove(model)
    split = np.array([-1.0, -0.2, 0.0])
    src, m1, m2, det = split + LEFT * 4.2, split + UP * 2.6, split + RIGHT * 4.0, split + DOWN * 2.6
    parts = VGroup(
        RoundedRectangle(width=0.9, height=0.6, corner_radius=0.1, stroke_color=cfg.GOLD, stroke_width=3,
                         fill_color=cfg.PANEL, fill_opacity=1).move_to(src),
        Line(split + UL * 0.45, split + DR * 0.45, stroke_color=cfg.GLASS, stroke_width=7),
        Line(m1 + LEFT * 0.5, m1 + RIGHT * 0.5, stroke_color=cfg.METAL, stroke_width=10),
        Line(m2 + DOWN * 0.5, m2 + UP * 0.5, stroke_color=cfg.METAL, stroke_width=10),
        Rectangle(width=0.9, height=0.35, stroke_color=cfg.MUTED, stroke_width=3, fill_color=cfg.PANEL, fill_opacity=1).move_to(det),
    )
    tags = VGroup(txt("source", cfg.FONT["tiny"], cfg.MUTED).next_to(parts[0], DOWN, buff=0.2),
                  txt("mirror", cfg.FONT["tiny"], cfg.MUTED).next_to(parts[2], UP, buff=0.15),
                  txt("mirror", cfg.FONT["tiny"], cfg.MUTED).next_to(parts[3], RIGHT, buff=0.2),
                  txt("detector", cfg.FONT["tiny"], cfg.MUTED).next_to(parts[4], LEFT, buff=0.25))
    year = fit_width(chip("1887 · Michelson & Morley", cfg.GOLD, cfg.FONT["small"]), 5.0).move_to(RIGHT * 3.65 + UP * 2.9)
    scene.play(FadeIn(parts), FadeIn(tags), FadeIn(year), run_time=1.0)
    beams = VGroup(Line(src, split), Line(split, m1), Line(split, m2), Line(m1, split), Line(m2, split), Line(split, det))
    beams.set_stroke(cfg.PHOTON, width=5, opacity=0.9)
    scene.play(Create(beams[0]), run_time=0.7)
    scene.play(Create(beams[1]), Create(beams[2]), run_time=0.9)
    scene.play(Create(beams[5]), run_time=0.6)
    wind = VGroup(*[Arrow(LEFT * 6.8 + UP * y, LEFT * 4.6 + UP * y, buff=0, color=cfg.FIELD, stroke_width=5)
                    for y in (2.2, 1.4, -1.6)])
    wind_tag = txt("ether wind?", cfg.FONT["small"], cfg.FIELD).move_to(LEFT * 5.7 + UP * 3.0)
    scene.play(FadeIn(wind, shift=RIGHT * 0.6), FadeIn(wind_tag), run_time=1.0)
    fringes = VGroup(*[Circle(radius=r, stroke_color=cfg.PHOTON, stroke_width=4, fill_opacity=0) for r in (0.25, 0.5, 0.75)])
    fringes.move_to(RIGHT * 5.4 + DOWN * 2.0)
    expected = fringes.copy().set_stroke(cfg.RED, width=3, opacity=0.8).scale(1.3)
    exp_tag = txt("expected shift", cfg.FONT["tiny"], cfg.RED).next_to(expected, LEFT, buff=0.25)
    scene.play(FadeIn(fringes), run_time=0.6)
    play_in(scene, t, 2, FadeIn(expected), FadeIn(exp_tag), run_time=0.8)

    # --- 2. No shift ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    no = chip("no shift seen", cfg.RED, cfg.FONT["body"]).move_to(RIGHT * 4.9 + DOWN * 3.1)
    cross = strike(wind_tag)
    scene.play(FadeOut(expected), FadeOut(exp_tag), Indicate(fringes, color=cfg.WHITE, scale_factor=1.05),
               Create(cross), FadeIn(no), run_time=1.2)

    # --- 3. Einstein 1905 -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(parts, tags, year, beams, wind, wind_tag, fringes, no, cross)), run_time=0.6)
    einstein = portrait("einstein", "Albert Einstein", "1905", height=3.8).move_to(LEFT * 3.6)
    claims = VGroup(chip("special relativity", cfg.WHITE, cfg.FONT["body"]),
                    chip("no ether needed", cfg.VALID, cfg.FONT["body"]),
                    chip('energy & momentum', cfg.PHOTON, cfg.FONT["small"])).arrange(DOWN, buff=0.4)
    claims.move_to(RIGHT * 3.4)
    scene.play(FadeIn(einstein, shift=RIGHT * 0.2), run_time=0.9)
    scene.play(LaggedStart(*[FadeIn(c, shift=LEFT * 0.2) for c in claims], lag_ratio=0.6), run_time=3.0)

    # --- 4. Sunlight crosses empty space ---------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(einstein), FadeOut(claims), run_time=0.6)
    sun_pt, earth_pt = LEFT * 5.6 + UP * 0.6, RIGHT * 5.6 + UP * 0.6
    sun = VGroup(halo(2.0, cfg.GOLD, layers=8, peak_opacity=0.2), bead(ORIGIN, cfg.GOLD, 0.95)).move_to(sun_pt)
    earth = bead(earth_pt, cfg.BLUE, 0.32, glow=0.6)
    span = DoubleArrow(sun_pt + RIGHT * 1.3 + DOWN * 1.5, earth_pt + LEFT * 0.5 + DOWN * 1.5, buff=0, color=cfg.MUTED,
                       stroke_width=4, max_tip_length_to_length_ratio=0.03)
    dist = txt(f"≈ {qd.fixed(round(pm.AU / 1e9, -1), 0)} million km", cfg.FONT["body"], cfg.WHITE).next_to(span, DOWN, buff=0.2)
    scene.play(FadeIn(sun, scale=0.8), FadeIn(earth), run_time=0.9)
    scene.play(GrowFromCenter(span), FadeIn(dist), run_time=0.9)
    pos = Knob(0.0)
    packet_mob = always_redraw(lambda: VGroup(*[
        VMobject(stroke_color=cfg.PHOTON, stroke_width=w, stroke_opacity=o).set_points_smoothly(
            [np.array([x, 0.6 + 0.28 * np.exp(-((x - (sun_pt[0] + 1.3 + pos.value * 9.4)) ** 2) / 0.35)
                       * np.sin(9 * x - 20 * pos.value), 0]) for x in np.linspace(-4.3, 5.1, 160)])
        for w, o in ((14, 0.15), (5, 1.0))]))
    timer = txt(f"≈ {qd.fixed(round(pm.sunlight_minutes()), 0)} minutes", cfg.FONT["body"], cfg.GOLD).move_to(UP * 2.4)
    scene.add(packet_mob)
    scene.play(pos.to(packet_mob, 1.0, rate_func=linear), FadeIn(timer), run_time=3.2)
    scene.remove(packet_mob)
    scene.play(Flash(earth_pt, color=cfg.GOLD, line_length=0.4, num_lines=12), run_time=0.7)
    u_eq = eq([r"u", r"=", r"\frac{\varepsilon_0}{2}|\mathbf{E}|^2", r"+", r"\frac{1}{2\mu_0}|\mathbf{B}|^2"],
              cfg.FONT["section"], cfg.WHITE).move_to(DOWN * 2.55)
    paint(u_eq, {0: cfg.ENERGY, 2: cfg.E_FIELD, 4: cfg.B_FIELD})
    scene.play(fade_through(VGroup(dist, span), u_eq), run_time=1.8)

    # --- 5. Energy in empty space ----------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    real = boxed(txt('field energy', cfg.FONT["body"], cfg.VALID), cfg.VALID).move_to(UP * 2.4)
    scene.play(FadeOut(timer), run_time=0.4)
    scene.play(FadeIn(real, scale=1.05), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(u_eq, color=cfg.GOLD, scale_factor=1.04, run_time=s)])
