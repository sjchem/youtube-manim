"""Scene 31 — quantum electrodynamics. Two field sheets, electron (blue)
and electromagnetic (gold), carry ripples that slide past one another
without effect; four red-crossed chips list what such a universe would lack.
Then gold coupling threads join the sheets wherever the ripples sit, and
three chips name real couplings (electron–light, quark–gluon, many fields–
Higgs). The QED Lagrangian writes itself in white; braces split it into the
free Dirac field (blue), the free electromagnetic field (gold) and the
interaction term, which glows. Feynman (late 1940s) and the one basic
vertex, drawn large. Four small diagrams — annihilation, pair production,
Compton scattering, electron–electron scattering — each built from that
vertex, with their reactions. Finally "a photograph of paths" is struck
out: a diagram is a term in a calculation, amplitude = Σ diagrams.
"""

from manim_scenes.common import *


class Scene31QuantumElectrodynamics(Scene):
    def construct(self) -> None:
        play_scene(self)


def diagram(kind: str, centre, scale: float = 1.0) -> VGroup:
    """A small tree-level QED diagram (time runs left to right)."""
    c = np.asarray(centre, dtype=float)
    s = scale
    if kind == "annihilation":
        v1, v2 = c + UP * 0.5 * s, c + DOWN * 0.5 * s
        return VGroup(fermion_line(c + (LEFT * 1.1 + UP * 0.9) * s, v1), fermion_line(v2, c + (LEFT * 1.1 + DOWN * 0.9) * s, cfg.POSITRON),
                      fermion_line(v1, v2, cfg.ELECTRON, arrow=False), photon_line(v1, c + (RIGHT * 1.1 + UP * 0.9) * s, waves=4),
                      photon_line(v2, c + (RIGHT * 1.1 + DOWN * 0.9) * s, waves=4), vertex(v1), vertex(v2))
    if kind == "pair":
        v1, v2 = c + UP * 0.5 * s, c + DOWN * 0.5 * s
        return VGroup(photon_line(c + (LEFT * 1.1 + UP * 0.9) * s, v1, waves=4), photon_line(c + (LEFT * 1.1 + DOWN * 0.9) * s, v2, waves=4),
                      fermion_line(v1, v2, cfg.ELECTRON, arrow=False), fermion_line(v1, c + (RIGHT * 1.1 + UP * 0.9) * s),
                      fermion_line(c + (RIGHT * 1.1 + DOWN * 0.9) * s, v2, cfg.POSITRON), vertex(v1), vertex(v2))
    if kind == "compton":
        v1, v2 = c + LEFT * 0.5 * s, c + RIGHT * 0.5 * s
        return VGroup(fermion_line(c + (LEFT * 1.3 + DOWN * 0.8) * s, v1), photon_line(c + (LEFT * 1.3 + UP * 0.8) * s, v1, waves=4),
                      fermion_line(v1, v2), fermion_line(v2, c + (RIGHT * 1.3 + DOWN * 0.8) * s),
                      photon_line(v2, c + (RIGHT * 1.3 + UP * 0.8) * s, waves=4), vertex(v1), vertex(v2))
    v1, v2 = c + UP * 0.55 * s, c + DOWN * 0.55 * s
    return VGroup(fermion_line(c + (LEFT * 1.2 + UP * 0.9) * s, v1), fermion_line(v1, c + (RIGHT * 1.2 + UP * 0.9) * s),
                  fermion_line(c + (LEFT * 1.2 + DOWN * 0.9) * s, v2), fermion_line(v2, c + (RIGHT * 1.2 + DOWN * 0.9) * s),
                  photon_line(v1, v2, waves=3, amp=0.12), vertex(v1), vertex(v2))


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "31", "Quantum electrodynamics")
    clock = Knob(0.0)
    stage = Stage((0.0, -0.4, 0.0), zoom=0.85, yaw=-0.3, pitch=0.32, sway=0.03, distance=40.0)
    e_pos = lambda: ((clock.value * 1.3 + 6.0) % 12.0) - 6.0  # noqa: E731
    g_pos = lambda: ((-clock.value * 1.3 + 6.0) % 12.0) - 6.0  # noqa: E731
    field_sheet(stage, lambda x, z: calm(x, z, clock.value, 0.04) + packet(x, z, e_pos(), 0.7), cfg.ELECTRON, y0=-1.6, nx=56, nz=11,
                glow=False)
    field_sheet(stage, lambda x, z: calm(x, z, clock.value + 1, 0.04) + packet(x, z, g_pos(), 0.7, k=4.6), cfg.PHOTON, y0=1.8, nx=56,
                nz=11, glow=False)
    threads = [Segment(lambda dx=dx: (e_pos() + dx, -1.2, 0.0), lambda dx=dx: (e_pos() + dx, 1.4, 0.0), cfg.GOLD, width=3, opacity=0.8)
               for dx in (-0.5, 0.0, 0.5)]
    hidden(*threads)
    stage.add_body(*threads)
    drive(stage, clock, 1.0)
    show(scene, stage, 0.9)
    lacks = VGroup(*[VGroup(cross_mark(0.16), txt(w, cfg.FONT["small"], cfg.WHITE)).arrange(RIGHT, buff=0.2)
                     for w in ("atoms", "light emitted", "chemistry", "starlight")]).arrange(RIGHT, buff=0.6).move_to(DOWN * 3.1)
    fit_width(lacks, 13.6)
    scene.play(LaggedStart(*[FadeIn(l) for l in lacks], lag_ratio=0.4), run_time=2.4)

    # --- 1. Couplings -----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(lacks), *stage_fade(stage, threads, 1.0), run_time=1.0)
    pairs = VGroup(chip("electron ↔ light", cfg.ELECTRON, cfg.FONT["small"]), chip("quarks ↔ gluons", cfg.QUARK, cfg.FONT["small"]),
                   chip("many fields ↔ Higgs", cfg.HIGGS, cfg.FONT["small"])).arrange(RIGHT, buff=0.4).move_to(DOWN * 3.1)
    fit_width(pairs, 13.6)
    play_in(scene, t, 2, LaggedStart(*[FadeIn(p, shift=UP * 0.15) for p in pairs], lag_ratio=0.5), run_time=2.4)

    # --- 2. The QED Lagrangian ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, stage, 0.6, FadeOut(pairs))
    lag = eq([r"\mathcal{L}_{\text{QED}}", r"=", r"\bar{\psi}(i\gamma^\mu\partial_\mu - m)\psi", r"-\tfrac{1}{4}F_{\mu\nu}F^{\mu\nu}",
              r"-e\,\bar{\psi}\gamma^\mu\psi A_\mu"], cfg.FONT["section"], cfg.WHITE)
    fit_width(lag, 14.0)
    lag.move_to(UP * 1.2)
    scene.play(Write(lag), run_time=2.4)
    units = txt("natural units: ħ = c = 1", cfg.FONT["small"], cfg.MUTED).move_to(UP * 2.9)
    play_in(scene, t, 3, FadeIn(units), run_time=0.6)

    # --- 3. Three parts --------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    parts = [(lag[2], "free electron field", cfg.ELECTRON), (lag[3], "free electromagnetic field", cfg.PHOTON),
             (lag[4], "the interaction", cfg.VALID)]
    marks = VGroup()
    for k, (part, name, color) in enumerate(parts):
        brace = Brace(part, DOWN, color=color)
        label = txt(name, cfg.FONT["small"], color)
        fit_width(label, 4.4)
        label.next_to(brace, DOWN, buff=0.15 + 0.55 * (k % 2))
        scene.play(part.animate.set_color(color), FadeIn(brace), FadeIn(label), run_time=0.9)
        scene.wait(1.4 if k < 2 else 0.4)
        marks.add(brace, label)
    play_in(scene, t, 4, Indicate(lag[4], color=cfg.WHITE, scale_factor=1.08), run_time=1.0)

    # --- 4. Feynman and the vertex ------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(lag, units, marks)), run_time=0.5)
    feynman = portrait("feynman", "Richard Feynman", "late 1940s", height=3.0).move_to(LEFT * 4.6 + UP * 0.3)
    scene.play(FadeIn(feynman, shift=RIGHT * 0.2), run_time=0.8)
    v = RIGHT * 2.2 + DOWN * 0.2
    big = VGroup(fermion_line(v + LEFT * 2.4 + DOWN * 1.8, v, width=8), fermion_line(v, v + LEFT * 2.4 + UP * 1.8, width=8),
                 photon_line(v, v + RIGHT * 2.8, width=7, amp=0.2), vertex(v, radius=0.16))
    names = VGroup(txt("electron", cfg.FONT["small"], cfg.ELECTRON).next_to(v + LEFT * 2.4 + DOWN * 1.8, RIGHT, buff=0.2),
                   txt("photon", cfg.FONT["small"], cfg.PHOTON).next_to(v + RIGHT * 2.8, DOWN, buff=0.3))
    scene.play(Create(big[0]), Create(big[1]), run_time=1.0)
    scene.play(Create(big[2]), FadeIn(big[3], scale=2), FadeIn(names), run_time=1.0)
    basic = chip("the basic vertex", cfg.WHITE, cfg.FONT["body"]).move_to(RIGHT * 2.2 + UP * 2.9)
    play_in(scene, t, 5, FadeIn(basic), run_time=0.6)

    # --- 5. Four processes -----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(Group(feynman, big, names, basic)), run_time=0.5)
    cells = VGroup()
    for k, (kind, reaction) in enumerate((("annihilation", r"e^- e^+ \to \gamma\gamma"), ("pair", r"\gamma\gamma \to e^- e^+"),
                                          ("compton", r"e^-\gamma \to e^-\gamma"), ("moller", r"e^- e^- \to e^- e^-"))):
        centre = np.array([-5.4 + 3.6 * k, 0.6, 0])
        d = diagram(kind, centre, 0.95)
        r = eq(reaction, cfg.FONT["small"], cfg.WHITE).next_to(d, DOWN, buff=0.45)
        cells.add(VGroup(d, r))
    titles = VGroup(*[txt(n, cfg.FONT["tiny"], cfg.MUTED).next_to(c, DOWN, buff=0.45)
                      for n, c in zip(("annihilation", "pair production", "Compton", "e⁻e⁻ scattering"), cells)])
    scene.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in cells], lag_ratio=0.3), FadeIn(titles), run_time=2.4)

    # --- 6. A term in a calculation --------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(cells.animate.scale(0.75).move_to(UP * 1.6), FadeOut(titles), run_time=0.6)
    photo = txt('literal particle paths', cfg.FONT["body"], cfg.MUTED).move_to(DOWN * 1.0)
    scene.play(FadeIn(photo), run_time=0.5)
    scene.play(Create(strike(photo)), run_time=0.5)
    term = boxed(eq(r"\text{amplitude} = \sum \text{diagrams}", cfg.FONT["section"], cfg.WHITE)).move_to(DOWN * 2.8)
    scene.play(FadeIn(term, scale=1.05), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(term, color=cfg.GOLD, scale_factor=1.03, run_time=s)])
