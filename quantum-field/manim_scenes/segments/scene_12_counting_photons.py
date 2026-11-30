"""Scene 12 — counting photons. A 3D cavity: a wireframe box closed by two
mirror walls, with three gold standing waves breathing inside at
frequencies ω, 2ω and 3ω. The quantized Hamiltonian Ĥ = Σ ħω_k(N̂ + ½)
writes itself, and three chips decode k, λ and N̂. Then three cavity modes
become three ladders side by side. Mode 1 starts in its ground state; one
photon drops onto its first rung and a live energy readout climbs by one
ħω; a second photon climbs it again. Finally a struck-out "a little object
inside a wave" gives way to a boxed "one quantum of excitation of the field".
"""

from manim_scenes.common import *


class Scene12CountingPhotons(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "12", "Counting photons")
    clock = Knob(0.0)
    L, H, D = 5.0, 1.8, 1.8
    stage = Stage((0.0, -0.4, 0.0), zoom=1.0, yaw=-0.45, pitch=0.3, sway=0.03)
    corners = [np.array([x, y, z]) for x in (-L, L) for y in (-H, H) for z in (-D, D)]
    edges = [(a, b) for a in corners for b in corners if np.sum(np.abs(a - b) > 1e-9) == 1 and tuple(a) < tuple(b)]
    stage.add_body(*[Segment(a, b, cfg.MUTED, width=2.5, opacity=0.5) for a, b in edges])
    for x in (-L, L):
        stage.add_body(Face([(x, -H, -D), (x, H, -D), (x, H, D), (x, -H, D)], cfg.METAL, opacity=0.28, edge_opacity=0.9))
    xs = np.linspace(-L, L, 140)
    for n, z in zip((1, 2, 3), (-1.1, 0.0, 1.1)):
        stage.add_body(Curve(lambda n=n, z=z: np.column_stack([
            xs, 1.2 * np.sin(n * np.pi * (xs + L) / (2 * L)) * np.cos(1.8 * pm.cavity_frequency(n) * clock.value) / (0.6 + 0.4 * n),
            np.full_like(xs, z)]), cfg.PHOTON, width=5))
    drive(stage, clock, 1.0)
    show(scene, stage, 1.2)
    modes = txt("standing-wave modes", cfg.FONT["body"], cfg.PHOTON).move_to(DOWN * 3.1)
    scene.play(FadeIn(modes), *stage.turn(yaw=-0.25), run_time=3.0)

    # --- 1. The quantized Hamiltonian -------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    ham = eq([r"\hat{H}", r"=", r"\sum_{\mathbf{k},\lambda}", r"\hbar\omega_{\mathbf{k}}",
              r"\left(\hat{N}_{\mathbf{k},\lambda} + \tfrac{1}{2}\right)"], cfg.FONT["title"], cfg.WHITE).move_to(UP * 2.75)
    paint(ham, {0: cfg.GOLD, 4: cfg.FIELD})
    scene.play(FadeOut(modes), stage.glide((0.0, -1.0, 0.0)), stage.zoom_to(0.8), run_time=1.0)
    scene.play(Write(ham), run_time=2.2)
    play_in(scene, t, 2, Indicate(ham[4], color=cfg.WHITE), run_time=1.2)

    # --- 2. Decoding the symbols ------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, stage, 0.6)
    keys = VGroup(VGroup(eq(r"\mathbf{k}", cfg.FONT["section"], cfg.CYAN), txt("wavevector", cfg.FONT["body"], cfg.WHITE)),
                  VGroup(eq(r"\lambda", cfg.FONT["section"], cfg.CYAN), txt("polarization", cfg.FONT["body"], cfg.WHITE)),
                  VGroup(eq(r"\hat{N}", cfg.FONT["section"], cfg.FIELD), txt("how many quanta", cfg.FONT["body"], cfg.WHITE)))
    for k in keys:
        k.arrange(RIGHT, buff=0.4)
    keys.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to(DOWN * 0.6)
    play_in(scene, t, 3, LaggedStart(*[FadeIn(k, shift=RIGHT * 0.2) for k in keys], lag_ratio=0.5), run_time=2.6)

    # --- 3. Filling a mode, photon by photon ---------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(keys), run_time=0.5)
    columns = VGroup()
    for k, x in zip((1, 2, 3), (-4.6, -1.4, 1.8)):
        lad = ladder(4, x0=x - 1.0, x1=x + 1.0, y0=-2.9, step=1.05, color=cfg.FIELD, labels=False, width=5)
        name = txt(f"mode {k}", cfg.FONT["small"], cfg.PHOTON).move_to([x, -3.25, 0])
        columns.add(VGroup(lad, name))
    scene.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in columns], lag_ratio=0.3), run_time=1.4)
    first = columns[0][0]
    count = Knob(0.0)
    readout_mob = always_redraw(lambda: eq(rf"E = \hbar\omega\,({int(round(count.value))} + \tfrac{{1}}{{2}})",
                                           cfg.FONT["section"], cfg.WHITE).move_to(RIGHT * 5.2 + UP * 0.2))
    zero = chip("0 photons: ground state", cfg.MUTED, cfg.FONT["small"]).move_to(RIGHT * 5.2 + DOWN * 1.2)
    scene.add(readout_mob)
    scene.play(FadeIn(zero), Indicate(first.rungs[0], color=cfg.WHITE), run_time=1.0)
    scene.wait(1.6)
    dots = VGroup()
    for n in (1, 2):
        dot = quantum_dot([-4.6, 2.8, 0], cfg.PHOTON, 0.16)
        scene.play(FadeIn(dot, scale=0.4), run_time=0.4)
        scene.play(dot.animate.move_to([-4.6 + 0.0, first.y(n) + 0.0, 0]), count.to(readout_mob, n), run_time=1.0)
        step = eq(r"+\hbar\omega", cfg.FONT["body"], cfg.GOLD).next_to(first.rungs[n], RIGHT, buff=0.35)
        scene.play(FadeIn(step, shift=UP * 0.15), run_time=0.5)
        dots.add(dot, step)
        if n == 1:
            scene.play(FadeOut(zero), run_time=0.4)
            scene.wait(1.6)
    photon_is = txt("each quantum: a photon", cfg.FONT["body"], cfg.PHOTON)
    fit_width(photon_is, 4.6)
    photon_is.move_to(RIGHT * 5.2 + DOWN * 1.4)
    play_in(scene, t, 4, FadeIn(photon_is), run_time=0.7)

    # --- 4. A photon is a quantum of the field -------------------------------------------------------------------------------------
    beat(scene, t, 4)
    readout_mob.clear_updaters()
    scene.play(FadeOut(VGroup(columns, dots, readout_mob, photon_is)), ham.animate.scale(0.8).move_to(UP * 2.9), run_time=0.7)
    wrong = txt('a bead in a wave', cfg.FONT["body"], cfg.MUTED).move_to(UP * 0.9)
    scene.play(FadeIn(wrong), run_time=0.6)
    scene.play(Create(strike(wrong)), run_time=0.6)
    right = boxed(VGroup(txt("photon =", cfg.FONT["section"], cfg.PHOTON),
                         txt("one quantum of excitation", cfg.FONT["section"], cfg.WHITE),
                         txt("of the electromagnetic field", cfg.FONT["body"], cfg.PHOTON)).arrange(DOWN, buff=0.2))
    right.move_to(DOWN * 1.8)
    scene.play(FadeIn(right, scale=1.05), run_time=1.0)
    finish(scene, t, fill=lambda s: [Indicate(right, color=cfg.GOLD, scale_factor=1.03, run_time=s)])
