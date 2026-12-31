"""Scene 32 — matter into light, light into matter. On a 3D stage an
electron and a positron drift together, meet in a flash and vanish; two
gold photon wave trains fly out back to back, each tagged with the electron
rest energy computed by the model, ≈ 511 keV. A PET ring of 36 detector
blocks surrounds a body outline; seeded annihilation points inside emit
back-to-back photon pairs, and the two detectors struck light up together.
Then the reverse: two photon energy bars stack up to the dashed pair
threshold E_CM ≥ 2m_ec² ≈ 1.022 MeV, crossing it, and an e⁻e⁺ pair
appears. A single photon alone fails: its momentum arrow has nothing to
balance it (red cross); with a nucleus to take up the recoil it works
(green). Finally the (p, E) plane: real photons sit on the gold line
E = pc, a purple virtual photon sits off it inside a diagram; energy and
momentum are conserved throughout.
"""

from manim_scenes.common import *


class Scene32MatterIntoLight(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "32", "Matter into light, light into matter")
    clock, meet, fly = Knob(0.0), Knob(0.0), Knob(0.0)
    stage = Stage((0.0, -0.3, 0.0), zoom=1.15, yaw=-0.3, pitch=0.25, sway=0.03)
    floor(stage, y=-1.8, reach=6.0, opacity=0.22)
    e = Ball(lambda: np.array([-4.0 * (1 - meet.value), 0.0, 0.0]), 0.5, cfg.ELECTRON, "e⁻")
    p = Ball(lambda: np.array([4.0 * (1 - meet.value), 0.0, 0.0]), 0.5, cfg.POSITRON, "e⁺")
    flash = Ball((0, 0, 0), 0.6, cfg.WHITE)
    glow = Halo(flash, cfg.GOLD, reach=3.0, peak=0.4)
    rays = [Curve(lambda s=s: wiggle_points(np.array([0.3, 0.6, -0.4]) * s * (0.3 + 5.0 * fly.value),
                                            np.array([0.3, 0.6, -0.4]) * s * (2.4 + 5.0 * fly.value), amp=0.3, waves=4, phase=10 * clock.value,
                                            normal=(0, 0, 1)), cfg.PHOTON, width=7) for s in (1.0, -1.0)]
    stage.add_body(e, p, glow, flash, *rays)
    hidden(flash, glow, *rays)
    drive(stage, clock, 1.0)
    show(scene, stage, 0.8)
    play_in(scene, t, 1, meet.to(stage, 0.92, rate_func=rate_functions.ease_in_quad), run_time=3.0)

    # --- 1. Two photons, back to back -----------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(meet.to(stage, 1.0), stage.fade(flash, 1.0), stage.fade(glow, 1.0), stage.fade(e, 0.0), stage.fade(p, 0.0), run_time=0.4)
    scene.play(stage.fade(flash, 0.0), stage.fade(glow, 0.0), *stage_fade(stage, rays, 1.0), fly.to(stage, 0.55), run_time=1.6)
    energy = f"{qd.fixed(round(pm.ANNIHILATION_PHOTON_KEV), 0)}"
    tags = [Tag(eq(rf"\approx {energy}\ \mathrm{{keV}}", cfg.FONT["section"], cfg.PHOTON),
                lambda s=s: np.array([0.3, 0.6, -0.4]) * s * (2.2 + 2.5 * fly.value) + np.array([1.4 * s, 0.4, 0])) for s in (1.0, -1.0)]
    hidden(*tags)
    stage.add_overlay(*tags)
    back = txt("back to back", cfg.FONT["body"], cfg.WHITE).move_to(DOWN * 3.1)
    play_in(scene, t, 2, *stage_fade(stage, tags, 1.0), FadeIn(back), run_time=0.8)

    # --- 2. PET -----------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, stage, 0.6, FadeOut(back))
    centre = DOWN * 0.3
    ring = VGroup()
    angles = np.linspace(0, 2 * np.pi, 36, endpoint=False)
    for a in angles:
        block = Rectangle(width=0.28, height=0.55, stroke_color=cfg.MUTED, stroke_width=2, fill_color=cfg.PANEL_2, fill_opacity=1)
        block.rotate(a).move_to(centre + 3.1 * np.array([np.cos(a), np.sin(a), 0]))
        ring.add(block)
    body = Ellipse(width=3.2, height=2.2, stroke_color=cfg.CYAN, stroke_width=3, fill_color=cfg.CYAN, fill_opacity=0.08).move_to(centre)
    pet = txt("PET scanner", cfg.FONT["body"], cfg.WHITE).move_to(RIGHT * 5.4 + UP * 2.6)
    scene.play(FadeIn(ring, lag_ratio=0.02), FadeIn(body), FadeIn(pet), run_time=1.2)
    rng = np.random.default_rng(cfg.SEED + 32)
    for _ in range(4):
        src = centre + np.array([rng.uniform(-1.0, 1.0), rng.uniform(-0.6, 0.6), 0])
        a = rng.uniform(0, np.pi)
        d = np.array([np.cos(a), np.sin(a), 0])

        def hit(direction):
            # where the ray from src meets the detector circle of radius 3.1
            rel = src - centre
            b = float(np.dot(rel, direction))
            c = float(np.dot(rel, rel)) - 3.1 ** 2
            return src + direction * (-b + np.sqrt(b * b - c))

        h1, h2 = hit(d), hit(-d)
        lit = [min(ring, key=lambda blk: np.linalg.norm(blk.get_center() - h)) for h in (h1, h2)]
        dot = glow_dot(src, cfg.POSITRON, 0.09)
        beams = VGroup(Line(src, h1, stroke_color=cfg.PHOTON, stroke_width=4), Line(src, h2, stroke_color=cfg.PHOTON, stroke_width=4))
        scene.play(FadeIn(dot, scale=3), run_time=0.3)
        scene.play(Create(beams[0]), Create(beams[1]), run_time=0.5)
        scene.play(*[b.animate.set_fill(cfg.GOLD, opacity=1) for b in lit], beams.animate.set_stroke(opacity=0.25), run_time=0.3)
    play_in(scene, t, 3, Indicate(pet, color=cfg.GOLD), run_time=0.8)

    # --- 3. Light into matter: the threshold ----------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.5)
    base_y, unit = -2.6, 4.0 / pm.PAIR_THRESHOLD_MEV
    threshold = DashedLine([-4.6, base_y + pm.PAIR_THRESHOLD_MEV * unit, 0], [0.6, base_y + pm.PAIR_THRESHOLD_MEV * unit, 0],
                           color=cfg.RED, dash_length=0.15)
    th_tag = eq(rf"2m_ec^2 \approx {qd.fixed(pm.PAIR_THRESHOLD_MEV, 3)}\ \mathrm{{MeV}}", cfg.FONT["section"], cfg.WHITE).next_to(threshold, RIGHT, buff=0.3)
    fit_width(th_tag, 4.8)
    th_tag.next_to(threshold, RIGHT, buff=0.3)
    level = Knob(0.0)
    bar_a = always_redraw(lambda: Rectangle(width=1.2, height=max(0.01, min(level.value, 0.6) * pm.PAIR_THRESHOLD_MEV * unit),
                                            stroke_width=0, fill_color=cfg.PHOTON, fill_opacity=0.85)
                          .move_to([-2.8, base_y, 0], aligned_edge=DOWN))
    bar_b = always_redraw(lambda: Rectangle(width=1.2, height=max(0.01, min(level.value, 0.6) * pm.PAIR_THRESHOLD_MEV * unit),
                                            stroke_width=0, fill_color=cfg.PHOTON, fill_opacity=0.85)
                          .move_to([-2.8, base_y + min(level.value, 0.6) * pm.PAIR_THRESHOLD_MEV * unit, 0], aligned_edge=DOWN))
    names = VGroup(eq(r"\gamma_1", cfg.FONT["body"], cfg.PHOTON).move_to([-4.0, base_y + 0.8, 0]),
                   eq(r"\gamma_2", cfg.FONT["body"], cfg.PHOTON).move_to([-4.0, base_y + 3.2, 0]))
    law = eq(r"E_{\text{CM}} \ge 2m_ec^2", cfg.FONT["title"], cfg.WHITE).move_to(UP * 2.9)
    scene.play(Write(law), Create(threshold), FadeIn(th_tag), run_time=1.4)
    scene.add(bar_a, bar_b)
    scene.play(level.to(bar_a, 0.6), FadeIn(names), run_time=2.0)
    pair = VGroup(particle([2.6, -1.0, 0], cfg.ELECTRON, "e^-", 0.32), particle([4.2, -1.0, 0], cfg.POSITRON, "e^+", 0.32))
    play_in(scene, t, 4, FadeIn(pair, scale=0.4), Flash([3.4, -1.0, 0], color=cfg.GOLD), run_time=1.0)

    # --- 4. One photon alone cannot ----------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    for m in (bar_a, bar_b):
        m.clear_updaters()
    scene.play(FadeOut(VGroup(law, threshold, th_tag, bar_a, bar_b, names, pair)), run_time=0.5)
    left = VGroup(photon_line(LEFT * 6.4 + UP * 0.6, LEFT * 4.2 + UP * 0.6, waves=4),
                  Arrow(LEFT * 6.4 + DOWN * 0.3, LEFT * 3.8 + DOWN * 0.3, buff=0, color=cfg.PHOTON, stroke_width=6),
                  eq(r"\mathbf{p}_\gamma", cfg.FONT["body"], cfg.PHOTON).move_to(LEFT * 5.1 + DOWN * 0.9),
                  eq(r"\to", cfg.FONT["title"], cfg.MUTED).move_to(LEFT * 3.2 + UP * 0.2),
                  particle(LEFT * 2.3 + UP * 0.3, cfg.ELECTRON, None, 0.26), particle(LEFT * 1.6 + UP * 0.3, cfg.POSITRON, None, 0.26))
    no = VGroup(cross_mark(0.3), txt("alone in empty space", cfg.FONT["body"], cfg.RED)).arrange(RIGHT, buff=0.3).move_to(LEFT * 3.8 + DOWN * 2.2)
    scene.play(FadeIn(left), run_time=0.8)
    scene.play(FadeIn(no), run_time=0.6)
    right = VGroup(photon_line(RIGHT * 0.8 + UP * 0.6, RIGHT * 2.6 + UP * 0.6, waves=4), bead(RIGHT * 3.6 + UP * 0.6, cfg.METAL, 0.45),
                   txt("nucleus", cfg.FONT["small"], cfg.METAL).move_to(RIGHT * 3.6 + DOWN * 0.3),
                   eq(r"\to", cfg.FONT["title"], cfg.MUTED).move_to(RIGHT * 4.7 + UP * 0.6),
                   particle(RIGHT * 5.6 + UP * 1.1, cfg.ELECTRON, None, 0.24), particle(RIGHT * 6.3 + UP * 0.2, cfg.POSITRON, None, 0.24))
    yes = VGroup(check_mark(0.3), txt("with a partner", cfg.FONT["body"], cfg.VALID)).arrange(RIGHT, buff=0.3).move_to(RIGHT * 3.6 + DOWN * 2.2)
    play_in(scene, t, 5, FadeIn(right), FadeIn(yes), run_time=1.0)

    # --- 5. Real vs virtual -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(left, no, right, yes)), run_time=0.5)
    axes = plot_axes((0, 4), (0, 4), x_length=5.4, y_length=5.0, at=LEFT * 3.2 + DOWN * 0.4, x_label="pc", y_label="E")
    shell = Line(axes.c2p(0, 0), axes.c2p(3.8, 3.8), stroke_color=cfg.PHOTON, stroke_width=6)
    shell_tag = eq(r"E = pc", cfg.FONT["section"], cfg.PHOTON).next_to(axes.c2p(3.0, 3.0), LEFT, buff=0.4)
    real = glow_dot(axes.c2p(2.2, 2.2), cfg.PHOTON, 0.14)
    virtual = glow_dot(axes.c2p(3.0, 1.2), cfg.FIELD, 0.14)
    scene.play(Create(axes), Create(shell), FadeIn(shell_tag), run_time=1.0)
    scene.play(FadeIn(real, scale=2), run_time=0.5)
    scene.play(FadeIn(virtual, scale=2), run_time=0.5)
    tags = VGroup(txt("real photon: observable", cfg.FONT["body"], cfg.PHOTON),
                  txt('virtual photon · off shell', cfg.FONT["body"], cfg.FIELD),
                  txt("not borrowed energy", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
    fit_width(tags, 7.4)
    tags.move_to(RIGHT * 3.6 + UP * 0.8)
    scene.play(LaggedStart(*[FadeIn(x, shift=LEFT * 0.2) for x in tags], lag_ratio=0.9), run_time=4.0)
    conserved = chip('energy & momentum conserved', cfg.VALID, cfg.FONT["body"]).move_to(RIGHT * 3.6 + DOWN * 2.0)
    fit_width(conserved, 7.4)
    scene.play(FadeIn(conserved), run_time=0.7)
    finish(scene, t, fill=lambda s: [virtual.animate.move_to(axes.c2p(1.2, 2.9)).set_rate_func(there_and_back)])
