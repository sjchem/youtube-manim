"""Scene 38 — the answer hidden in a light switch. The opening 3D circuit
one last time: the switch drops, the bulb blooms. Inside the wire, electrons
sit in extended purple states, filled by Pauli's rule; a band with its Fermi
level and a tiny drift arrow; then coral energy streams through the space
from battery to bulb. The journey path from the opening lights station by
station — amber, electrons, electromagnetic waves, quantum mechanics,
semiconductors, quantum fields — ending in a chip, "from lighting a room to
powering AI". The closing two lines over a glowing switch.
"""

from manim_scenes.common import *


class Scene38FinalAnswer(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "38", "The answer in a light switch")
    stage = Stage((0.0, -0.4, 0.0), zoom=1.22, yaw=-0.2, pitch=0.55, sway=0.03)
    circuit = Circuit3D(stage, electrons=70)
    show(scene, stage, 0.9)
    scene.play(circuit.close(rate_func=rate_functions.ease_in_quad), run_time=0.6)
    scene.play(*circuit.light(1.0, rate_func=rate_functions.ease_out_expo), run_time=0.6)

    # --- 2. Extended states, filled by Pauli's rule ---------------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, stage, 0.5)
    lattice = lattice_2d(12, 3, 1.0, at=UP * 0.6, radius=0.18)
    lattice.set_opacity(0.6)
    ph = Knob(0.0)
    states = VGroup(*[live(VGroup(), lambda k=k: wave_curve(lambda x: 0.35 * np.cos((1.0 + 0.5 * k) * x - ph.value), -6.0, 6.0,
                                                               cfg.QUANTUM, y0=0.6 + (k - 1) * 0.9, width=3, glow=False))
                      for k in range(3)])
    drive(states, ph, 1.2)
    scene.play(FadeIn(lattice), FadeIn(states), run_time=0.9)
    pauli = chip("Pauli constrains state occupations", cfg.QUANTUM, cfg.FONT["body"]).move_to(DOWN * 2.4)
    fit_width(pauli, 13.8)
    scene.play(FadeIn(pauli), run_time=0.7)

    # --- 3. Bands let them respond: a slow collective drift --------------------------------------------------------------
    beat(scene, t, 2)
    for s in states:
        s.clear_updaters()
    clear(scene, run_time=0.5)
    metal = band_column("metal", at=LEFT * 3.4 + DOWN * 0.2, width=2.8, height=4.6)
    drift = field_arrow(RIGHT * 1.2 + UP * 0.2, RIGHT * 2.0 + UP * 0.2, cfg.ELECTRON, width=0.1)
    drift_l = VGroup(txt("collective drift = current", cfg.FONT["body"], cfg.ELECTRON),
                     txt("(incredibly slow)", cfg.FONT["small"], cfg.MUTED)).arrange(DOWN, buff=0.15).move_to(RIGHT * 3.4 + DOWN * 1.2)
    scene.play(FadeIn(metal), run_time=0.8)
    scene.play(drift.grow_in(), FadeIn(drift_l), run_time=1.0)

    # --- 4. Fields carry the energy ----------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.4)
    stage2 = Stage((0.0, -0.4, 0.0), zoom=1.22, yaw=-0.1, pitch=0.55, sway=0.03)
    c2 = Circuit3D(stage2)
    c2.closed.value = 1.0
    c2.glow_ball.presence = c2.halo.presence = 1.0
    flow = Knob(0.0)
    stage2.add_body(circuit_energy_stream(flow, seed=cfg.SEED + 38))
    drive(stage2, flow, 0.35)
    show(scene, stage2, 0.7)
    carry = caption("fields carry the energy to the device", cfg.ENERGY)
    scene.play(FadeIn(carry), run_time=0.6)

    # --- 5. The journey ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stage2, 0.5, FadeOut(carry))
    names = ["amber", "electrons", "EM waves", "quantum mechanics", "semiconductors", "quantum fields"]
    colors = [cfg.AMBER, cfg.ELECTRON, cfg.GOLD, cfg.QUANTUM, cfg.SILICON, cfg.QUANTUM]
    xs = np.linspace(-6.0, 6.0, len(names))
    ys = [-0.6, 0.6, -0.4, 0.8, -0.5, 0.5]
    pts = [np.array([x, y, 0.0]) for x, y in zip(xs, ys)]
    path = VMobject(stroke_color=cfg.MUTED, stroke_width=4, stroke_opacity=0.7).set_points_smoothly(pts)
    scene.play(Create(path), run_time=0.9)
    for k, (p, n_, c) in enumerate(zip(pts, names, colors)):
        lab = txt(n_, cfg.FONT["small"], c).next_to(p, DOWN if k % 2 == 0 else UP, buff=0.4)
        scene.play(FadeIn(glow_dot(p, c, 0.15), scale=1.6), FadeIn(lab, shift=UP * 0.08), run_time=0.55)
    ai = chip("from amber to modern electronics", cfg.GOLD, cfg.FONT["body"]).move_to(DOWN * 2.9)
    fit_width(ai, 14.0)
    scene.play(FadeIn(ai), run_time=0.7)

    # --- 6. The closing lines -------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.6)
    plate = RoundedRectangle(width=1.5, height=2.4, corner_radius=0.2, stroke_color=cfg.MUTED, stroke_width=4, fill_color=cfg.PANEL_2,
                             fill_opacity=1).move_to(DOWN * 2.2)
    toggle = RoundedRectangle(width=0.55, height=1.0, corner_radius=0.12, stroke_width=0, fill_color=cfg.GOLD,
                              fill_opacity=1).move_to(plate).shift(UP * 0.3)
    glow = halo(1.8, cfg.GOLD, 7, 0.22).move_to(plate)
    lines = VGroup(txt("Charge, matter and fields.", cfg.FONT["body"], cfg.WHITE),
                   txt("Quantum physics behind a light switch.", cfg.FONT["section"], cfg.GOLD))
    lines.arrange(DOWN, buff=0.35).move_to(UP * 1.6)
    fit_width(lines, 14.0)
    scene.play(FadeIn(lines[0], shift=UP * 0.1), run_time=1.0)
    scene.play(FadeIn(plate), FadeIn(toggle), run_time=0.6)
    scene.play(FadeIn(glow), FadeIn(lines[1], shift=UP * 0.1), run_time=1.2)
    finish(scene, t, fill=lambda s: [glow.animate.scale(1.15)])
