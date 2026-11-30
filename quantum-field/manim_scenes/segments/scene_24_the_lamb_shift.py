"""Scene 24 — the Lamb shift. Willis Lamb and Robert Retherford (1947): a
hydrogen atom (a proton bead in a blue cloud) bathed in gold microwave
wiggles. An energy-level diagram: Dirac's theory puts 2S½ and 2P½ on one
line. They separate: the 2S½ line lifts by a hair, a magnifier ring opens
on the gap and the computed numbers appear — Δf ≈ 1058 MHz, ΔE = hΔf ≈
4.37×10⁻⁶ eV. Finally QED's explanation as two Feynman-diagram cartoons
(an electron with a photon loop, a photon with an electron–positron loop)
labelled self-energy and vacuum polarization, and a boxed line: the electron
in hydrogen cannot be separated from the quantum electromagnetic field.
"""

from manim_scenes.common import *


class Scene24TheLambShift(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "24", "The Lamb shift")
    duo = Group(portrait("lamb", "Willis Lamb", "1947", height=2.8), portrait("retherford", "Robert Retherford", "1947", height=2.8))
    duo.arrange(RIGHT, buff=0.6).move_to(LEFT * 3.6 + UP * 0.2)
    rng = np.random.default_rng(cfg.SEED + 24)
    cloud = VGroup(*[Dot([4.0 + x, 0.2 + y, 0], radius=0.03, color=cfg.ELECTRON).set_opacity(0.6)
                     for x, y in rng.normal(0, 0.55, (220, 2))])
    atom = VGroup(cloud, bead([4.0, 0.2, 0], cfg.COPPER, 0.14))
    waves = VGroup(*[photon_line([1.2, 0.2 + dy, 0], [2.6, 0.2 + dy, 0], cfg.PHOTON, waves=4) for dy in (-0.8, 0.0, 0.8)])
    scene.play(FadeIn(duo, shift=RIGHT * 0.2), FadeIn(atom), run_time=1.0)
    play_in(scene, t, 1, FadeIn(waves, shift=RIGHT * 0.4), run_time=1.0)

    # --- 1. Dirac: one level ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(Group(duo, atom, waves)), run_time=0.5)
    split = Knob(0.0)
    y_level = 0.2
    s_line = always_redraw(lambda: Line([-4.4, y_level + 1.4 * split.value, 0], [-0.6, y_level + 1.4 * split.value, 0],
                                        stroke_color=cfg.ELECTRON, stroke_width=7))
    p_line = Line([0.6, y_level, 0], [4.4, y_level, 0], stroke_color=cfg.FIELD, stroke_width=7)
    s_tag = always_redraw(lambda: eq(r"2S_{1/2}", cfg.FONT["section"], cfg.ELECTRON).next_to(s_line, UP, buff=0.25))
    p_tag = eq(r"2P_{1/2}", cfg.FONT["section"], cfg.FIELD).next_to(p_line, UP, buff=0.25)
    dirac = chip('same energy', cfg.MUTED, cfg.FONT["body"]).move_to(DOWN * 2.0)
    scene.add(s_line, s_tag)
    scene.play(Create(s_line), Create(p_line), FadeIn(s_tag), FadeIn(p_tag), run_time=1.2)
    guide = DashedLine([-4.4, y_level, 0], [4.4, y_level, 0], color=cfg.MUTED, dash_length=0.12)
    play_in(scene, t, 2, FadeIn(dirac), Create(guide), run_time=1.0)

    # --- 2. They split ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(dirac), split.to(s_line, 1.0), run_time=1.6)
    gap = DoubleArrow([-0.2, y_level, 0], [-0.2, y_level + 1.4, 0], buff=0, color=cfg.GOLD, stroke_width=5)
    freq = eq(rf"\Delta f \approx {qd.fixed(round(pm.LAMB_SHIFT_MHZ), 0)}\ \mathrm{{MHz}}", cfg.FONT["section"], cfg.GOLD)
    freq.move_to(DOWN * 1.8)
    note = txt('gap magnified', cfg.FONT["tiny"], cfg.MUTED).next_to(freq, DOWN, buff=0.25)
    play_in(scene, t, 3, GrowFromCenter(gap), Write(freq), FadeIn(note), run_time=1.2)

    # --- 3. ΔE = h Δf -------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    conv = eq(r"\Delta E = h\,\Delta f", cfg.FONT["section"], cfg.WHITE).move_to(DOWN * 1.8 + LEFT * 3.4)
    scene.play(freq.animate.move_to(DOWN * 1.8 + RIGHT * 3.4), FadeOut(note), run_time=0.6)
    scene.play(FadeIn(conv), run_time=0.5)
    energy = boxed(eq(rf"\Delta E \approx {qd.sci_tex(pm.lamb_shift_ev(), 2)}\ \mathrm{{eV}}", cfg.FONT["title"], cfg.WHITE))
    energy.move_to(DOWN * 3.3)
    scene.play(FadeIn(energy, scale=1.05), run_time=1.0)
    scene.wait(1.6)
    tiny = chip('a measurable shift', cfg.RED, cfg.FONT["body"]).move_to(UP * 3.45 + RIGHT * 3.0)
    play_in(scene, t, 4, FadeIn(tiny), run_time=0.7)

    # --- 4. QED: radiative corrections -------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    s_line.clear_updaters()
    s_tag.clear_updaters()
    scene.play(FadeOut(VGroup(s_line, s_tag, p_line, p_tag, guide, gap, freq, conv, energy, tiny)), run_time=0.5)
    c1 = LEFT * 3.4 + UP * 0.6
    self_energy = VGroup(fermion_line(c1 + LEFT * 2.2, c1 + LEFT * 0.9), fermion_line(c1 + LEFT * 0.9, c1 + RIGHT * 0.9),
                         fermion_line(c1 + RIGHT * 0.9, c1 + RIGHT * 2.2),
                         VMobject(stroke_color=cfg.PHOTON, stroke_width=5).set_points_smoothly(
                             [c1 + np.array([0.9 * np.cos(a), 0.9 * np.sin(a) + 0.12 * np.sin(14 * a), 0]) for a in np.linspace(np.pi, 0, 80)]),
                         vertex(c1 + LEFT * 0.9), vertex(c1 + RIGHT * 0.9))
    c2 = RIGHT * 3.4 + UP * 0.6
    loop = VGroup(Arc(radius=0.7, start_angle=0, angle=PI, arc_center=c2, stroke_color=cfg.ELECTRON, stroke_width=6),
                  Arc(radius=0.7, start_angle=PI, angle=PI, arc_center=c2, stroke_color=cfg.POSITRON, stroke_width=6))
    vac_pol = VGroup(photon_line(c2 + LEFT * 2.3, c2 + LEFT * 0.7), loop, photon_line(c2 + RIGHT * 0.7, c2 + RIGHT * 2.3),
                     vertex(c2 + LEFT * 0.7), vertex(c2 + RIGHT * 0.7))
    names = VGroup(txt("self-energy", cfg.FONT["body"], cfg.ELECTRON).next_to(self_energy, DOWN, buff=0.5),
                   txt("vacuum polarization", cfg.FONT["body"], cfg.FIELD).next_to(vac_pol, DOWN, buff=0.5))
    scene.play(FadeIn(self_energy), FadeIn(names[0]), run_time=1.0)
    scene.play(FadeIn(vac_pol), FadeIn(names[1]), run_time=1.0)
    box = boxed(txt('electron–field coupling', cfg.FONT["body"], cfg.WHITE))
    fit_width(box, 13.8)
    box.move_to(DOWN * 3.0)
    scene.play(FadeIn(box), run_time=0.9)
    finish(scene, t, fill=lambda s: [Indicate(VGroup(self_energy, vac_pol), color=cfg.WHITE, scale_factor=1.03, run_time=s)])
