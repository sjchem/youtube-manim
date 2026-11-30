"""Scene 07 — energy comes in lumps. Three red problems of classical physics
(glowing hot objects, stable atoms, light meeting matter). Planck (1900)
turns a smooth energy ramp into a staircase; Einstein (1905) makes light
itself come in quanta, and E = hf writes itself beside a travelling photon.
Then a potassium plate: a few blue photons knock electrons free; a storm of
bright red photons knocks out none. The photon energies computed by the
model (blue above, red below the 2.3 eV work function) label each side.
De Broglie, Heisenberg and Schrödinger line up for the 1920s, Schrödinger's
equation and Hamiltonian write themselves over an evolving purple ψ, and two
green chips are followed by a red one: not compatible with relativity.
"""

from manim_scenes.common import *


class Scene07EnergyComesInLumps(Scene):
    def construct(self) -> None:
        play_scene(self)


def photon(at, color: str, length: float = 0.9) -> VGroup:
    at = np.asarray(at, dtype=float)
    return photon_line(at + UP * length / 2, at - UP * length / 2, color, width=5, waves=3, amp=0.12)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "07", "Energy comes in lumps")
    problems = VGroup(*[VGroup(cross_mark(0.22), txt(name, cfg.FONT["body"], cfg.WHITE)).arrange(RIGHT, buff=0.35)
                        for name in ("the glow of hot objects", "the stability of atoms",
                                     "how light and matter exchange energy")]).arrange(DOWN, buff=0.55, aligned_edge=LEFT)
    problems.move_to(DOWN * 0.2)
    trouble = txt("classical physics in trouble", cfg.FONT["section"], cfg.RED).move_to(UP * 2.4)
    scene.play(FadeIn(trouble), run_time=0.6)
    scene.play(LaggedStart(*[FadeIn(p, shift=RIGHT * 0.2) for p in problems], lag_ratio=0.7), run_time=4.5)

    # --- 1. Planck and Einstein ---------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(problems), FadeOut(trouble), run_time=0.5)
    planck = portrait("planck", "Max Planck", "1900", height=3.4).move_to(LEFT * 4.6 + UP * 0.2)
    scene.play(FadeIn(planck, shift=RIGHT * 0.2), run_time=0.8)
    ramp = Line(RIGHT * -0.8 + DOWN * 1.6, RIGHT * 3.6 + UP * 1.6, stroke_color=cfg.MUTED, stroke_width=5)
    steps = VGroup()
    for k in range(5):
        x0, y0 = -0.8 + k * 0.88, -1.6 + k * 0.64
        steps.add(Line([x0, y0, 0], [x0 + 0.88, y0, 0]), Line([x0 + 0.88, y0, 0], [x0 + 0.88, y0 + 0.64, 0]))
    steps.set_stroke(cfg.GOLD, width=7)
    stair_tag = txt("energy in discrete amounts", cfg.FONT["small"], cfg.GOLD).next_to(steps, DOWN, buff=0.35)
    scene.play(Create(ramp), run_time=0.8)
    scene.play(ReplacementTransform(ramp, steps), FadeIn(stair_tag), run_time=1.4)
    ein = chip('1905 · Einstein', cfg.PHOTON, cfg.FONT["body"]).move_to(UP * 2.9 + RIGHT * 1.6)
    play_in(scene, t, 2, FadeIn(ein, shift=DOWN * 0.15), run_time=0.8)

    # --- 2. E = hf ----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(Group(planck, steps, stair_tag, ein)), run_time=0.5)
    law = eq([r"E", r"=", r"h", r"f"], 110, cfg.WHITE).move_to(UP * 1.0)
    paint(law, {0: cfg.ENERGY, 3: cfg.PHOTON})
    scene.play(Write(law), run_time=1.2)
    pos = Knob(0.0)
    wiggle = always_redraw(lambda: photon_line(np.array([-6.5 + 13 * pos.value - 1.2, -1.6, 0]),
                                               np.array([-6.5 + 13 * pos.value + 1.2, -1.6, 0]), cfg.PHOTON, waves=4))
    h_tag = txt("h: Planck's constant", cfg.FONT["small"], cfg.MUTED).next_to(law, DOWN, buff=0.4)
    scene.add(wiggle)
    play_in(scene, t, 3, pos.to(wiggle, 1.0, rate_func=linear), FadeIn(h_tag), run_time=3.6)
    scene.remove(wiggle)

    # --- 3. The photoelectric effect -------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(law), FadeOut(h_tag), run_time=0.5)
    plate = VGroup(Rectangle(width=13.0, height=0.5, stroke_color=cfg.METAL, stroke_width=3, fill_color=cfg.METAL,
                             fill_opacity=0.35), txt("potassium", cfg.FONT["small"], cfg.METAL)).move_to(DOWN * 2.3)
    plate[1].move_to(DOWN * 2.95)
    divider = DashedLine(UP * 2.5, DOWN * 2.0, color=cfg.MUTED, dash_length=0.15)
    left_tag = txt("dim blue", cfg.FONT["body"], cfg.BLUE).move_to(LEFT * 3.4 + UP * 2.6)
    right_tag = txt("bright red", cfg.FONT["body"], cfg.RED).move_to(RIGHT * 3.4 + UP * 2.6)
    scene.play(FadeIn(plate), Create(divider), FadeIn(left_tag), FadeIn(right_tag), run_time=0.8)
    rng = np.random.default_rng(cfg.SEED + 7)
    blues = VGroup(*[photon([x, 1.6, 0], cfg.BLUE) for x in (-4.6, -2.4)])
    reds = VGroup(*[photon([x, 1.6 + rng.uniform(-0.6, 0.6), 0], cfg.RED) for x in np.linspace(1.2, 5.8, 9)])
    scene.play(FadeIn(blues), FadeIn(reds), run_time=0.4)
    scene.play(blues.animate.shift(DOWN * 3.3), reds.animate.shift(DOWN * 3.3), run_time=1.2, rate_func=rate_functions.ease_in_quad)
    electrons = VGroup(*[glow_dot([x, -1.9, 0], cfg.ELECTRON, 0.12) for x in (-4.6, -2.4)])
    scene.play(FadeOut(blues), FadeOut(reds), FadeIn(electrons), run_time=0.3)
    scene.play(electrons[0].animate.shift(UP * 3.0 + LEFT * 0.8), electrons[1].animate.shift(UP * 2.8 + RIGHT * 0.6),
               run_time=1.3)
    blue_e = qd.fixed(pm.photon_energy_ev(pm.BLUE_NM), 2)
    red_e = qd.fixed(pm.photon_energy_ev(pm.RED_NM), 2)
    w_e = qd.fixed(pm.POTASSIUM_WORK_FUNCTION_EV, 1)
    verdicts = VGroup(
        VGroup(check_mark(0.25), eq(rf"{blue_e}\ \mathrm{{eV}} > {w_e}\ \mathrm{{eV}}", cfg.FONT["body"], cfg.BLUE)).arrange(RIGHT, buff=0.3),
        VGroup(cross_mark(0.22), eq(rf"{red_e}\ \mathrm{{eV}} < {w_e}\ \mathrm{{eV}}", cfg.FONT["body"], cfg.RED)).arrange(RIGHT, buff=0.3),
    )
    verdicts[0].move_to(LEFT * 3.6 + DOWN * 0.6)
    verdicts[1].move_to(RIGHT * 3.6 + DOWN * 0.6)
    scene.play(FadeIn(verdicts, shift=UP * 0.15), run_time=0.8)
    rule = chip('photon-energy threshold', cfg.PHOTON, cfg.FONT["body"]).move_to(UP * 1.4)
    play_in(scene, t, 4, FadeIn(rule, scale=1.05), run_time=0.8)

    # --- 4. The 1920s ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(plate, divider, left_tag, right_tag, electrons, verdicts, rule)), run_time=0.6)
    trio = Group(portrait("de_broglie", "de Broglie", "1924", height=2.9, note="matter waves"),
                 portrait("heisenberg", "Heisenberg", "1925", height=2.9, note="matrix mechanics"),
                 portrait("schrodinger", "Schrödinger", "1926", height=2.9, note="wave mechanics")).arrange(RIGHT, buff=1.0)
    trio.move_to(DOWN * 0.1)
    for card in trio:
        scene.play(FadeIn(card, shift=UP * 0.2), run_time=0.8)
        scene.wait(2.2)

    # --- 5. Schrödinger's equation -------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(trio[:2]), run_time=0.4)
    scene.play(trio[2].animate.scale(0.75).move_to(LEFT * 5.6 + UP * 1.0), run_time=0.6)
    schro = eq([r"i\hbar", r"\frac{\partial \psi}{\partial t}", r"=", r"\hat{H}", r"\psi"], cfg.FONT["title"], cfg.WHITE)
    schro.move_to(RIGHT * 1.2 + UP * 1.8)
    paint(schro, {1: cfg.FIELD, 3: cfg.GOLD, 4: cfg.FIELD})
    scene.play(Write(schro), run_time=1.6)
    ham = eq([r"\hat{H}", r"=", r"-\frac{\hbar^2}{2m}\nabla^2", r"+", r"V"], cfg.FONT["section"], cfg.WHITE)
    paint(ham, {0: cfg.GOLD})
    ham.next_to(schro, DOWN, buff=0.5)
    clock = Knob(0.0)
    psi = always_redraw(lambda: wave_curve(lambda x: 0.55 * np.exp(-((x - 0.6 * np.sin(0.8 * clock.value)) ** 2) / 1.4)
                                           * np.cos(4 * x - 3 * clock.value), -4.0, 4.0, cfg.FIELD, y0=-2.6, x_offset=1.2))
    scene.add(psi)
    scene.play(Write(ham), clock.to(psi, 3.0, rate_func=linear), run_time=2.4)
    play_in(scene, t, 6, clock.to(psi, 7.0, rate_func=linear), run_time=3.0)

    # --- 6. But not relativistic -------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.remove(psi)
    good = VGroup(chip("atomic energy levels", cfg.VALID, cfg.FONT["body"]),
                  chip("chemical bonding", cfg.VALID, cfg.FONT["body"])).arrange(RIGHT, buff=0.5).move_to(DOWN * 1.9)
    bad = chip("nonrelativistic approximation", cfg.WARNING, cfg.FONT["body"]).move_to(DOWN * 3.3)
    scene.play(FadeIn(good, shift=UP * 0.15), run_time=0.8)
    scene.wait(1.8)
    scene.play(FadeIn(bad, scale=1.08), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(bad, color=cfg.RED, scale_factor=1.04, run_time=s)])
