"""Scene 36 — quantum electrodynamics. Three ingredient chips merge into QED.
Schwinger and Tomonaga's portraits with a medallion for Feynman (the 1940s).
What QED explains, as chips. E = hf beside a travelling photon packet. An
atom's electron drops a level and a photon wriggles away with the
difference. A Feynman diagram builds: two electron lines come in, a wavy
virtual-photon line joins them, they leave deflected; a dashed outline and a
chip insist it is a term in a calculation, not a path. A wire with photons
racing through it is struck out: classical fields emerge from QED in the
appropriate limits.
"""

from manim_scenes.common import *


class Scene36Qed(Scene):
    def construct(self) -> None:
        play_scene(self)


def photon_line(a, b, color: str = cfg.GOLD, waves: int = 6, amp: float = 0.16, width: float = 5) -> VMobject:
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    d = b - a
    n = np.array([-d[1], d[0], 0.0]) / max(np.linalg.norm(d), 1e-9)
    pts = [a + d * s + n * amp * np.sin(2 * PI * waves * s) for s in np.linspace(0, 1, 120)]
    return VMobject(stroke_color=color, stroke_width=width).set_points_smoothly(pts)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "36", "Quantum electrodynamics")
    parts = VGroup(chip("quantum mechanics", cfg.QUANTUM, cfg.FONT["body"]), chip("special relativity", cfg.GOLD, cfg.FONT["body"]),
                   chip("electromagnetism", cfg.B_FIELD, cfg.FONT["body"])).arrange(RIGHT, buff=0.5).move_to(UP * 1.4)
    fit_width(parts, 14.2)
    scene.play(LaggedStart(*[FadeIn(p, shift=DOWN * 0.1) for p in parts], lag_ratio=0.3), run_time=1.2)
    qed = result_label("QED", cfg.QUANTUM, cfg.FONT["hero"]).move_to(DOWN * 1.0)
    full = txt("quantum electrodynamics", cfg.FONT["body"], cfg.QUANTUM).next_to(qed, DOWN, buff=0.3)
    arrows = VGroup(*[Arrow(p.get_bottom(), qed.get_top(), buff=0.15, color=cfg.MUTED, stroke_width=4) for p in parts])
    scene.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.2), FadeIn(qed, scale=1.2), FadeIn(full), run_time=1.4)

    # --- 2. Feynman, Schwinger, Tomonaga --------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.5)
    trio = Group(portrait("feynman", "Richard Feynman", "1940s", height=3.2), portrait("schwinger", "Julian Schwinger", "1940s", height=3.2),
                 portrait("tomonaga", "Sin-Itiro Tomonaga", "1940s", height=3.2)).arrange(RIGHT, buff=1.0).move_to(DOWN * 0.1)
    scene.play(LaggedStart(*[FadeIn(p, shift=UP * 0.15) for p in trio], lag_ratio=0.3), run_time=1.6)
    modern = txt("its modern formulations", cfg.FONT["body"], cfg.QUANTUM).move_to(DOWN * 3.3)
    scene.play(FadeIn(modern), run_time=0.5)

    # --- 3. What it explains ------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.5)
    explains = VGroup(chip("how electrons interact electrically", cfg.ELECTRON, cfg.FONT["body"]),
                      chip("how atoms absorb and emit light", cfg.GOLD, cfg.FONT["body"]),
                      chip("with extraordinary precision", cfg.VALID, cfg.FONT["body"])).arrange(DOWN, buff=0.45)
    scene.play(LaggedStart(*[FadeIn(e, shift=UP * 0.12) for e in explains], lag_ratio=0.35), run_time=1.6)

    # --- 4. A photon: E = hf ---------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.5)
    ehf = eq(r"E = h\,f", cfg.FONT["hero"], cfg.GOLD).move_to(LEFT * 3.6 + UP * 0.6)
    phase = Knob(0.0)
    pkt = live(VGroup(), lambda: wave_curve(lambda x: 0.6 * np.cos(5 * (x - phase.value)) * np.exp(-((x - phase.value) / 0.7) ** 2),
                                            -0.5, 6.8, cfg.GOLD, y0=0.6, width=6))
    phase.value = 0.4
    drive(pkt, phase, 1.4)
    scene.play(Write(ehf), FadeIn(pkt), run_time=1.0)
    quantum = txt("a quantum of light", cfg.FONT["body"], cfg.GOLD).move_to(DOWN * 1.6 + RIGHT * 3.0)
    scene.play(FadeIn(quantum), run_time=0.6)

    # --- 5. An atom emits a photon ---------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    pkt.clear_updaters()
    clear(scene, run_time=0.5)
    upper = level(1.2, -5.6, -2.2, cfg.STATE, 5)
    lower = level(-1.4, -5.6, -2.2, cfg.STATE, 5)
    e_dot = electron_dot([-3.9, 1.2, 0], 0.14)
    gap = DoubleArrow([-1.8, -1.4, 0], [-1.8, 1.2, 0], buff=0, color=cfg.MUTED, stroke_width=4, tip_length=0.2)
    gap_l = eq(r"\Delta E", cfg.FONT["body"], cfg.MUTED).next_to(gap, RIGHT, buff=0.1)
    scene.play(Create(upper), Create(lower), FadeIn(e_dot), FadeIn(gap), FadeIn(gap_l), run_time=0.8)
    scene.play(e_dot.animate.move_to([-3.9, -1.4, 0]), run_time=0.8)
    photon = photon_line([0.4, -0.1, 0], [6.2, -0.1, 0], waves=8)
    scene.play(Create(photon), run_time=1.2)
    emit = eq(r"h f = \Delta E", cfg.FONT["section"], cfg.GOLD).move_to(UP * 1.6 + RIGHT * 2.6)
    scene.play(FadeIn(emit), run_time=0.6)

    # --- 6. A Feynman diagram ------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    a_in, b_in = np.array([-3.0, -2.6, 0]), np.array([3.0, -2.6, 0])
    a_v, b_v = np.array([-1.6, 0.0, 0]), np.array([1.6, 0.0, 0])
    a_out, b_out = np.array([-3.4, 2.6, 0]), np.array([3.4, 2.6, 0])
    lines = VGroup(Arrow(a_in, a_v, buff=0, color=cfg.ELECTRON, stroke_width=6), Arrow(b_in, b_v, buff=0, color=cfg.ELECTRON, stroke_width=6),
                   Arrow(a_v, a_out, buff=0, color=cfg.ELECTRON, stroke_width=6), Arrow(b_v, b_out, buff=0, color=cfg.ELECTRON, stroke_width=6))
    virtual = photon_line(a_v, b_v, waves=5, amp=0.22)
    tags = VGroup(eq("e^-", cfg.FONT["section"], cfg.ELECTRON).next_to(a_in, DOWN, buff=0.15),
                  eq("e^-", cfg.FONT["section"], cfg.ELECTRON).next_to(b_in, DOWN, buff=0.15),
                  txt("virtual photon", cfg.FONT["small"], cfg.GOLD).next_to(virtual, UP, buff=0.35))
    time_axis = Arrow(LEFT * 6.0 + DOWN * 2.6, LEFT * 6.0 + UP * 2.4, buff=0, color=cfg.MUTED, stroke_width=3)
    time_l = txt("time", cfg.FONT["tiny"], cfg.MUTED).next_to(time_axis, RIGHT, buff=0.15).shift(UP * 2.0)
    scene.play(GrowArrow(lines[0]), GrowArrow(lines[1]), FadeIn(tags[:2]), FadeIn(time_axis), FadeIn(time_l), run_time=0.9)
    scene.play(Create(virtual), FadeIn(tags[2]), run_time=0.8)
    scene.play(GrowArrow(lines[2]), GrowArrow(lines[3]), run_time=0.8)
    repel = txt("electric repulsion", cfg.FONT["body"], cfg.WHITE).move_to(RIGHT * 4.8 + DOWN * 0.6)
    scene.play(FadeIn(repel), run_time=0.5)

    # --- 7. A calculation, not a path ----------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    outline = DashedVMobject(SurroundingRectangle(virtual, color=cfg.MUTED, buff=0.25), num_dashes=30)
    calc = chip("a term in a calculation, not a path", cfg.MUTED, cfg.FONT["body"]).move_to(UP * 3.4)
    scene.play(Create(outline), FadeIn(calc), run_time=0.9)

    # --- 8. Not a stream of photons; classical fields emerge -----------------------------------------------------------------------
    beat(scene, t, 7)
    clear(scene, run_time=0.5)
    wire = Line(LEFT * 5.5 + UP * 1.2, RIGHT * 5.5 + UP * 1.2, stroke_color=cfg.COPPER, stroke_width=30, stroke_opacity=0.6)
    bullets = VGroup(*[photon_line([x, 1.2, 0], [x + 0.9, 1.2, 0], waves=2, amp=0.1, width=4) for x in np.linspace(-5, 3.8, 6)])
    wrong = txt("DC current = a stream of photons?", cfg.FONT["body"], cfg.RED).next_to(wire, UP, buff=0.5)
    scene.play(FadeIn(wire), FadeIn(bullets), FadeIn(wrong), run_time=0.8)
    scene.play(Create(strike(VGroup(wrong))), bullets.animate.set_opacity(0.25), run_time=0.6)
    emerge = VGroup(txt("classical fields emerge from QED", cfg.FONT["section"], cfg.VALID),
                    txt("in the appropriate limits", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.25).move_to(DOWN * 1.6)
    scene.play(FadeIn(emerge, shift=UP * 0.1), run_time=0.9)
    finish(scene, t, fill=lambda s: [emerge.animate.scale(1.03)])
