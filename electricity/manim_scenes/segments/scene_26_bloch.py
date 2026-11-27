"""Scene 26 — Bloch waves. Felix Bloch's portrait (1928) and his theorem,
ψ_nk(r) = e^{ik·r} u_nk(r), its two factors coloured. Three stacked live
curves above a row of ions: a travelling plane wave (purple), a
lattice-periodic u(x) (copper), and their product — a wave that carries the
crystal's pattern with it as it moves (computed by ``bloch_wave``). The
product slides through the perfect lattice untouched; the crashing-ball
picture is struck out. Then the lattice starts to tremble and one ion goes
missing: real crystals are neither perfect nor still.
"""

from manim_scenes.common import *

A = 1.1        # screen units per lattice spacing


class Scene26Bloch(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "26", "Bloch waves")
    bloch = portrait("bloch", "Felix Bloch", pm.HISTORY["bloch"], height=3.8).move_to(LEFT * 4.3 + UP * 0.1)
    scene.play(FadeIn(bloch, shift=RIGHT * 0.2), run_time=0.9)
    periodic = txt("electron waves in a periodic crystal", cfg.FONT["body"], cfg.QUANTUM).move_to(RIGHT * 2.6 + UP * 0.3)
    fit_width(periodic, 7.6)
    scene.play(FadeIn(periodic), run_time=0.7)

    # --- 2. Bloch's theorem ---------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    theorem = eq([r"\psi_{n\mathbf k}(\mathbf r)", "=", r"e^{i\mathbf k\cdot\mathbf r}", r"\,u_{n\mathbf k}(\mathbf r)"],
                 cfg.FONT["title"], cfg.WHITE)
    paint(theorem, {2: cfg.QUANTUM, 3: cfg.COPPER})
    theorem.move_to(RIGHT * 2.6 + DOWN * 0.9)
    fit_width(theorem, 8.0)
    scene.play(Write(theorem), run_time=1.8)
    name = txt("Bloch's theorem", cfg.FONT["body"], cfg.GOLD).next_to(theorem, DOWN, buff=0.45)
    scene.play(FadeIn(name), run_time=0.6)

    # --- 3. Plane wave x periodic = Bloch wave -----------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.5)
    phase = Knob(0.0)
    k = 0.9
    rows = [(2.3, cfg.QUANTUM, 0, r"e^{ikx}"), (0.6, cfg.COPPER, 1, r"u(x)"), (-1.3, cfg.WHITE, 2, r"\psi(x)")]
    curves = VGroup()
    labels = VGroup()
    for y0, color, which, tex in rows:
        def build(y0=y0, color=color, which=which):
            return wave_curve(lambda x: pm.bloch_wave(np.array([x / A]), k * A, phase.value)[which][0] - (0.65 if which == 1 else 0),
                              -5.4, 6.6, color, y0=y0, scale_y=0.75, width=5)
        curves.add(live(VGroup(), build))
        labels.add(eq(tex, cfg.FONT["section"], color).move_to([-6.4, y0, 0]))
    ions = VGroup(*[ion([-5.4 + j * A, -2.9, 0], 0.17) for j in range(12)])
    drive(curves, phase, 2.0)
    times = eq(r"\times", cfg.FONT["section"], cfg.MUTED).move_to([-6.4, 1.45, 0])
    equals = eq("=", cfg.FONT["section"], cfg.MUTED).move_to([-6.4, -0.35, 0])
    scene.play(FadeIn(curves[0]), FadeIn(labels[0]), run_time=0.8)
    scene.play(FadeIn(curves[1]), FadeIn(labels[1]), FadeIn(ions), FadeIn(times), run_time=0.8)
    scene.play(FadeIn(curves[2]), FadeIn(labels[2]), FadeIn(equals), run_time=0.8)
    carries = caption("wave × periodic crystal pattern", cfg.WHITE)
    scene.play(FadeIn(carries), run_time=0.7)

    # --- 4. No scattering by a perfect static lattice -------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(curves[0], curves[1], labels[0], labels[1], times, equals)), run_time=0.5)
    perfect = chip("perfect, motionless lattice", cfg.VALID, cfg.FONT["body"]).move_to(UP * 2.7)
    scene.play(FadeIn(perfect), run_time=0.6)
    none = result_label("no ordinary resistance", cfg.VALID, cfg.FONT["section"]).move_to(UP * 1.3)
    scene.play(FadeIn(none, scale=1.1), fade_through(carries, caption("independent-electron Bloch picture", cfg.MUTED)), run_time=0.9)

    # --- 5. Not crashing into every atom ------------------------------------------------------------------------------------
    beat(scene, t, 4)
    crash = VGroup(bead(RIGHT * 4.6 + UP * 1.3, cfg.ELECTRON, 0.2),
                   Arrow(RIGHT * 3.6 + UP * 1.3, RIGHT * 4.35 + UP * 1.3, buff=0, color=cfg.MUTED, stroke_width=5))
    crash_label = txt("crashing into every atom?", cfg.FONT["body"], cfg.RED).next_to(crash, DOWN, buff=0.3)
    scene.play(FadeOut(none), FadeIn(crash), FadeIn(crash_label), run_time=0.7)
    scene.play(Create(strike(VGroup(crash, crash_label))), run_time=0.5)

    # --- 6. Real crystals ------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    curves[2].clear_updaters()
    shake = Knob(0.0)
    rng = np.random.default_rng(cfg.SEED + 26)
    jitter_phase = rng.random((12, 2)) * 2 * PI

    def tremble(m):
        for j, d in enumerate(m):
            off = 0.08 * np.sin(14 * shake.value + jitter_phase[j])
            d.move_to([-5.4 + j * A + off[0], -2.9 + off[1], 0])

    ions.add_updater(tremble)
    drive(ions, shake, 1.0)
    scene.play(ions[6].animate.set_opacity(0.0), FadeOut(perfect), run_time=0.8)
    real = result_label("neither perfect nor still", cfg.HEAT, cfg.FONT["section"]).move_to(UP * 2.7)
    scene.play(FadeIn(real), run_time=0.6)
    finish(scene, t, fill=lambda s: [real.animate.scale(1.05)])
