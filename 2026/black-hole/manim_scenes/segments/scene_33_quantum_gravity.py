"""Scene 33 — the quantum nature of spacetime. Two panels hold live perspective-projected
3D surfaces: a curved cyan geometry and a purple quantum wave packet.
A question mark separates the two models. ℓ_P = √(ħG/c³) ≈ 1.6×10⁻³⁵ m
(computed). A powers-of-ten ruler from 1 m down to 10⁻³⁶ m places a person,
an atom, a proton and the Planck length, with a brace spanning the computed
≈ 20 orders of magnitude between proton and Planck length. A purple
wireframe of "spacetime foam" seethes with random fluctuations (a cartoon of
fluctuating geometry). Then four candidate pictures, each with a glyph: a
vibrating closed string (string theory, black-hole entropy from microstate
counting); a turning 3D spin network with shaded nodes and a ladder of discrete areas (loop
quantum gravity); a sphere that collapses and bounces (a finite core);
a disk whose boundary glows teal (holography). Three orange question chips
end it — and "no confirmed theory yet".
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene33QuantumGravity(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "33")
    clock = Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    drive(motor, clock, 1.0)

    # --- 0. Two great theories meet ------------------------------------------------------------------------
    gr = panel(5.2, 4.0, cfg.SPACETIME).move_to(LEFT * 4.4 + DOWN * 0.2)
    curved = Stage(LEFT * 4.4 + DOWN * 0.1, zoom=0.53, yaw=-0.3, pitch=0.5, sway=0.035)
    field_sheet(curved, lambda X, Z: -0.85 * np.exp(-(X * X + Z * Z) / 2.2),
                cfg.SPACETIME, span_x=3.7, span_z=2.2, nx=30, nz=14,
                heat_scale=1.0, width=2.0, opacity=0.8, glow=False)
    curved.presence = 0.0
    curved.refresh()
    gr_tag = txt("general relativity", cfg.FONT["body"], cfg.SPACETIME).next_to(gr, UP, buff=0.2)
    qm = panel(5.2, 4.0, cfg.QUANTUM).move_to(RIGHT * 4.4 + DOWN * 0.2)
    wave = Stage(RIGHT * 4.4 + DOWN * 0.1, zoom=0.53, yaw=-0.3, pitch=0.5, sway=0.035)
    field_sheet(wave, lambda X, Z: 0.7 * np.exp(-X * X / 3.2) * np.cos(3.0 * X - 2.0 * clock.value),
                cfg.QUANTUM, span_x=3.7, span_z=2.2, nx=36, nz=12,
                heat_scale=0.8, width=2.0, opacity=0.8, glow=False)
    wave.presence = 0.0
    wave.refresh()
    scene.add(curved, wave)
    qm_tag = txt("quantum mechanics", cfg.FONT["body"], cfg.QUANTUM).next_to(qm, UP, buff=0.2)
    gr.set_z_index(-1)
    qm.set_z_index(-1)
    scene.play(FadeIn(gr), curved.fade(curved, 1.0), FadeIn(gr_tag), FadeIn(qm), wave.fade(wave, 1.0), FadeIn(qm_tag), run_time=1.6)
    scene.wait(4.0)
    meet = txt("?", 120, cfg.GOLD).move_to(DOWN * 0.2)
    play_in(scene, t, 1, FadeIn(meet, scale=1.4), Indicate(gr, color=cfg.WHITE, scale_factor=1.02),
            Indicate(qm, color=cfg.WHITE, scale_factor=1.02), run_time=1.2)

    # --- 1. The Planck length, twenty orders below a proton ----------------------------------------------------
    beat(scene, t, 1)
    scene.play(curved.fade(curved, 0.0), wave.fade(wave, 0.0), FadeOut(VGroup(gr, gr_tag, qm, qm_tag, meet)), run_time=0.6)
    for model in (curved, wave):
        for member in model.get_family():
            member.clear_updaters()
        scene.remove(model)
    lp = pm.planck_length()
    law = eq([r"\ell_P = \sqrt{\frac{\hbar G}{c^3}}", r"\approx " + sci(lp, 1) + r"\ \mathrm{m}"], cfg.FONT["title"])
    law[1].set_color(cfg.QUANTUM)
    law.move_to(UP * 2.4)
    scene.play(Write(law), run_time=2.0)
    axis = log_axis(-36, 0, 13.0, at=DOWN * 1.0, tick_every=6, label_size=30)
    scene.play(Create(axis[0]), FadeIn(axis[1]), run_time=0.8)
    marks = VGroup()
    for value, name, color in ((1.0, "you", cfg.WHITE), (1e-10, "atom", cfg.CYAN), (pm.PROTON_RADIUS_M, "proton", cfg.CORAL),
                               (lp, "Planck", cfg.QUANTUM)):
        x = axis.x_of(value)
        marks.add(VGroup(glow_dot([x, axis.y, 0], color, 0.1), txt(name, cfg.FONT["small"], color).move_to([x, axis.y + 0.7, 0])))
    scene.play(LaggedStart(*[FadeIn(m, shift=DOWN * 0.1) for m in marks], lag_ratio=0.35), run_time=2.4)
    span = BraceBetweenPoints([axis.x_of(lp), axis.y - 0.5, 0], [axis.x_of(pm.PROTON_RADIUS_M), axis.y - 0.5, 0], DOWN,
                              color=cfg.GOLD)
    orders = txt(f"≈ {fx(round(pm.planck_orders_below_proton()))} orders of magnitude", cfg.FONT["body"], cfg.GOLD)
    orders.next_to(span, DOWN, buff=0.15)
    play_in(scene, t, 2, GrowFromCenter(span), FadeIn(orders), run_time=1.0)

    # --- 2. Geometry itself may fluctuate -------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(law, axis, marks, span, orders)), run_time=0.6)
    foam = Stage(UP * 0.2, zoom=1.0, yaw=-0.2, pitch=0.45, sway=0.03)
    drive(foam, clock, 0.0)
    rng = np.random.default_rng(cfg.SEED + 33)
    kx, kz, ph, w = rng.uniform(1.5, 5.5, 14), rng.uniform(1.5, 5.5, 14), rng.uniform(0, 2 * np.pi, 14), rng.uniform(1.5, 4.0, 14)
    field_sheet(foam, lambda X, Z: sum(0.07 * np.sin(a * X + b * Z + c + d * clock.value) for a, b, c, d in zip(kx, kz, ph, w)),
                cfg.QUANTUM, span_x=6.6, span_z=3.2, nx=60, nz=26, heat_scale=0.35, opacity=0.8)
    show(scene, foam, 1.0)
    fluct = chip("quantum geometry?", cfg.QUANTUM, cfg.FONT["body"]).move_to(UP * 3.0)
    stage_q = chip("quantum spacetime", cfg.GOLD, cfg.FONT["body"]).move_to(DOWN * 3.1)
    scene.play(FadeIn(fluct, shift=DOWN * 0.15), run_time=0.7)
    scene.wait(6.0)
    play_in(scene, t, 3, FadeIn(stage_q, shift=UP * 0.15), *foam.turn(yaw=0.3), run_time=1.6)

    # --- 3. String theory -------------------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, foam, 0.6, FadeOut(fluct), FadeOut(stage_q))
    strings = Stage(UP * 0.4, zoom=1.35, pitch=0.35, sway=0.02)
    drive(strings, clock, 0.0)
    loop = Tube(lambda: np.array([[(1.3 + 0.22 * np.sin(3 * u + 4 * clock.value)) * np.cos(u),
                                   0.25 * np.sin(2 * u - 3 * clock.value),
                                   (1.3 + 0.22 * np.sin(3 * u + 4 * clock.value)) * np.sin(u)] for u in np.linspace(0, 2 * np.pi, 90)]),
                cfg.GOLD, width=12, closed=True)
    strings.add_body(loop)
    show(scene, strings, 0.6)
    string_tag = VGroup(txt("string theory", cfg.FONT["section"], cfg.GOLD),
                        txt("microstates in specific models", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.2)
    string_tag.move_to(DOWN * 2.5)
    play_in(scene, t, 4, FadeIn(string_tag), run_time=0.7)

    # --- 4. Loop quantum gravity ----------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, strings, 0.4, FadeOut(string_tag))
    rng2 = np.random.default_rng(cfg.SEED + 34)
    nodes = rng2.uniform([-2.4, -1.6, -1.0], [2.4, 1.6, 1.0], (11, 3))
    lqg = Stage(UP * 0.5, zoom=0.95, yaw=-0.25, pitch=0.3, sway=0.055)
    lqg.add_body(*[Segment(nodes[i], nodes[j], cfg.INFO, width=3, opacity=0.7)
                  for i in range(11) for j in range(i + 1, 11) if np.linalg.norm(nodes[i] - nodes[j]) < 2.4])
    lqg.add_body(*[Ball(node, 0.11, cfg.INFO) for node in nodes])
    lqg.add_body(*[Segment([3.4, -1.4 + 0.65 * k, 0], [4.3, -1.4 + 0.65 * k, 0], cfg.INFO, width=5)
                  for k in range(5)])
    lqg.presence = 0.0
    lqg.refresh()
    scene.add(lqg)
    lqg_tag = VGroup(txt("loop quantum gravity", cfg.FONT["section"], cfg.INFO),
                     txt("discrete geometric spectra", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.2)
    lqg_tag.move_to(DOWN * 2.5)
    play_in(scene, t, 5, lqg.fade(lqg, 1.0), FadeIn(lqg_tag), run_time=1.0)

    # --- 5. A bounce; holography ------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, lqg, 0.5, FadeOut(lqg_tag))
    bounce = Stage(LEFT * 3.6 + UP * 0.6, zoom=1.0, pitch=0.3)
    drive(bounce, clock, 0.0)
    sphere_mesh(bounce, (0, 0, 0), lambda: 0.4 + 1.2 * abs(np.cos(0.9 * clock.value)), cfg.CORAL, lat=9, lon=18, opacity=0.8)
    show(scene, bounce, 0.6)
    core = txt("a finite core? a bounce?", cfg.FONT["body"], cfg.CORAL).move_to(LEFT * 3.6 + DOWN * 2.3)
    scene.play(FadeIn(core), run_time=0.6)
    scene.wait(3.4)
    holo_disc = Circle(radius=1.6, stroke_color=cfg.INFO, stroke_width=8, fill_color=cfg.SPACETIME, fill_opacity=0.12)
    holo_disc.move_to(RIGHT * 3.6 + UP * 0.6)
    holo_grid = VGroup(*[Circle(radius=r, stroke_color=cfg.SPACETIME, stroke_width=2).move_to(holo_disc) for r in (0.5, 1.0)])
    bits = VGroup(*[glow_dot(holo_disc.get_center() + 1.6 * np.array([np.cos(a), np.sin(a), 0]), cfg.INFO, 0.07)
                    for a in np.linspace(0, 2 * np.pi, 16, endpoint=False)])
    holo = VGroup(holo_disc, holo_grid, bits)
    holo_tag = VGroup(txt("holography", cfg.FONT["body"], cfg.INFO),
                      txt("physics on the boundary", cfg.FONT["small"], cfg.WHITE)).arrange(DOWN, buff=0.12)
    holo_tag.move_to(RIGHT * 3.6 + DOWN * 2.4)
    play_in(scene, t, 6, FadeIn(holo, scale=0.8), FadeIn(holo_tag), run_time=1.0)

    # --- 6. No confirmed answer yet ---------------------------------------------------------------------------
    beat(scene, t, 6)
    hide(scene, bounce, 0.5, FadeOut(VGroup(core, holo, holo_tag)))
    asks = VGroup(*[chip(q, cfg.ORANGE, cfg.FONT["section"]) for q in ("discrete?", "no singularity?", "emergent?")])
    asks.arrange(RIGHT, buff=0.5).move_to(UP * 0.6)
    fit_width(asks, 13.4)
    not_yet = chip("no confirmed theory yet", cfg.WARNING, cfg.FONT["body"]).move_to(DOWN * 1.6)
    scene.play(LaggedStart(*[FadeIn(a, shift=UP * 0.15) for a in asks], lag_ratio=0.4), run_time=1.6)
    scene.play(FadeIn(not_yet, shift=UP * 0.15), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(asks, color=cfg.WHITE, scale_factor=1.02, run_time=s)])
