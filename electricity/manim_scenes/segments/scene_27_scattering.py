"""Scene 27 — where resistance comes from. A 3D block of ions ripples with a
travelling lattice wave: a phonon. An electron glides through and is knocked
off course where the wave is strongest; turning up the temperature turns up
the ripple (more phonons, higher resistivity). A 2D crystal shows the
defects: a vacancy, an impurity atom, a tilted grain boundary. The computed
Bloch–Grüneisen ρ(T) curve for copper rises from a residual floor.
Electron–electron interactions get a chip. Then the energy chain of Joule
heating: P = IV = I²R; field → carriers → lattice vibrations (glowing hot).
Heaters, power lines, processors — and: what if resistance vanished?
"""

from manim_scenes.common import *


class Scene27Scattering(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "27", "Where resistance comes from")
    clock, amp = Knob(0.0), Knob(0.12)
    stage = Stage((0.0, -0.1, 0.0), zoom=1.05, yaw=-0.45, pitch=0.35, sway=0.02)
    grid = np.array([[x, y, z] for x in np.arange(-4.5, 4.51, 1.0) for y in (-1.0, 0.0, 1.0) for z in (-1.0, 0.0, 1.0)])

    def displaced(k: int):
        p = grid[k]
        return lambda: p + np.array([0.0, amp.value * np.sin(1.4 * p[0] - 3.0 * clock.value), 0.0])

    balls = [Ball(displaced(k), 0.2, cfg.ION, layers=12) for k in range(len(grid))]
    stage.add_body(*balls)
    drive(stage, clock, 1.0)
    show(scene, stage, 0.9)
    phonon = VGroup(txt("collective vibrations, quantized:", cfg.FONT["body"], cfg.WHITE),
                    txt("phonons", cfg.FONT["section"], cfg.HEAT)).arrange(RIGHT, buff=0.3).move_to(DOWN * 3.35)
    fit_width(phonon, 13.8)
    scene.play(FadeIn(phonon), *stage.turn(yaw=-0.25), run_time=1.6)

    # --- 2. Electrons scatter off phonons; hotter = more ---------------------------------------------------------------
    beat(scene, t, 1)
    glide = Knob(0.0)

    def path():
        x = -5.5 + 11.0 * glide.value
        kick = 1.2 * max(glide.value - 0.5, 0.0)
        return np.array([[x, 0.5 + kick * 1.6, 1.6 - kick * 2.0]])

    e = GlowDots(path, cfg.ELECTRON, radius=0.12)
    e.bias = 50
    stage.add_body(e)
    scene.play(glide.to(stage, 1.0, rate_func=linear), run_time=2.4)
    hot = VGroup(eq(r"T\uparrow", cfg.FONT["section"], cfg.HEAT), eq(r"\Rightarrow", cfg.FONT["section"], cfg.MUTED),
                 txt("more phonons", cfg.FONT["body"], cfg.HEAT), eq(r"\Rightarrow", cfg.FONT["section"], cfg.MUTED),
                 eq(r"\rho\uparrow", cfg.FONT["section"], cfg.RED)).arrange(RIGHT, buff=0.3).move_to(UP * 3.1)
    scene.play(FadeIn(hot), amp.to(stage, 0.32, rate_func=smooth), run_time=1.6)

    # --- 3. Defects ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, stage, 0.5, FadeOut(phonon), FadeOut(hot))
    left = lattice_2d(6, 5, 0.85, at=LEFT * 3.2 + DOWN * 0.3, radius=0.2)
    right = lattice_2d(5, 5, 0.85, at=RIGHT * 2.8 + DOWN * 0.3, radius=0.2).rotate(0.35)
    vac = left[2 * 5 + 2]
    vac_ring = DashedVMobject(Circle(radius=0.22, stroke_color=cfg.WHITE, stroke_width=3).move_to(vac), num_dashes=10)
    imp = left[4 * 5 + 1]
    imp_new = bead(imp.get_center(), cfg.QUANTUM, 0.3)
    boundary = DashedLine(UP * 2.0 + LEFT * 0.3, DOWN * 2.6 + RIGHT * 0.3, dash_length=0.15, stroke_color=cfg.GOLD, stroke_width=4)
    scene.play(FadeIn(left), FadeIn(right), run_time=0.7)
    scene.play(FadeOut(vac), Create(vac_ring), FadeOut(imp), FadeIn(imp_new), Create(boundary), run_time=1.0)
    tags = VGroup(txt("vacancy", cfg.FONT["small"], cfg.WHITE).move_to([vac_ring.get_x(), left.get_top()[1] + 0.4, 0]),
                  txt("impurity", cfg.FONT["small"], cfg.QUANTUM).move_to([imp_new.get_x(), left.get_bottom()[1] - 0.4, 0]),
                  txt("grain boundary", cfg.FONT["small"], cfg.GOLD).next_to(boundary, UP, buff=0.12))
    scene.play(FadeIn(tags), run_time=0.7)

    # --- 4. Residual resistance: rho(T) -------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.4)
    axes = plot_axes((0, 300), (0, 1.9), x_length=9.0, y_length=4.6, at=DOWN * 0.4, x_label=r"T\ (\text{K})", y_label=r"\rho",
                     x_ticks=[100, 200, 300])
    rho = lambda T: pm.bloch_gruneisen(max(T, 1.0)) / 1e-8  # noqa: E731
    curve = curve_on(axes, rho, 1, 300, cfg.RED, samples=90)
    floor_line = DashedLine(axes.c2p(0, rho(1)), axes.c2p(300, rho(1)), dash_length=0.12, stroke_color=cfg.MUTED, stroke_width=3)
    res = txt("residual (defects)", cfg.FONT["small"], cfg.MUTED).next_to(axes.c2p(160, rho(1)), UP, buff=0.12)
    scene.play(FadeIn(axes), Create(curve), run_time=1.2)
    scene.play(Create(floor_line), FadeIn(res), run_time=0.7)
    shape = chip("copper, shape only", cfg.MUTED).move_to(UP * 3.0 + RIGHT * 4.6)
    scene.play(FadeIn(shape), run_time=0.4)

    # --- 5. Electron-electron interactions ------------------------------------------------------------------------------------
    beat(scene, t, 4)
    ee = chip("+ electron–electron interactions", cfg.ELECTRON, cfg.FONT["body"]).move_to(UP * 3.0 + LEFT * 3.0)
    scene.play(FadeIn(ee, shift=DOWN * 0.1), run_time=0.7)

    # --- 6. P = IV = I^2 R ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    power = eq([r"P", "=", r"I\,V", "=", r"I^2 R"], cfg.FONT["hero"], cfg.WHITE).move_to(UP * 0.6)
    paint(power, {0: cfg.ENERGY, 4: cfg.HEAT})
    scene.play(Write(power[:3]), run_time=1.2)
    scene.play(Write(power[3:]), run_time=1.0)

    # --- 7. Field -> carriers -> lattice: Joule heating -------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(power.animate.scale(0.6).move_to(UP * 3.0), run_time=0.6)
    field = VGroup(field_arrow(LEFT * 6.4, LEFT * 4.4, cfg.E_FIELD, width=0.1), txt("field", cfg.FONT["body"], cfg.E_FIELD))
    field[1].next_to(field[0], DOWN, buff=0.3)
    carriers = VGroup(*[electron_dot(LEFT * 1.0 + RIGHT * 0.5 * k + UP * (0.2 * (-1) ** k), 0.11) for k in range(4)])
    carriers_l = txt("carriers", cfg.FONT["body"], cfg.ELECTRON).next_to(carriers, DOWN, buff=0.5)
    hot_lattice = lattice_2d(4, 3, 0.6, at=RIGHT * 4.6, radius=0.17)
    glow = halo(1.6, cfg.HEAT, 6, 0.22).move_to(hot_lattice)
    lattice_l = txt("vibrations: heat", cfg.FONT["body"], cfg.HEAT).next_to(hot_lattice, DOWN, buff=0.55)
    arrows = VGroup(Arrow(LEFT * 3.9, LEFT * 1.5, buff=0, color=cfg.ENERGY, stroke_width=6),
                    Arrow(RIGHT * 1.2, RIGHT * 3.3, buff=0, color=cfg.ENERGY, stroke_width=6))
    scene.play(field[0].grow_in(), FadeIn(field[1]), run_time=0.6)
    scene.play(GrowArrow(arrows[0]), FadeIn(carriers), FadeIn(carriers_l), run_time=0.8)
    scene.play(GrowArrow(arrows[1]), FadeIn(glow), FadeIn(hot_lattice), FadeIn(lattice_l), run_time=0.9)
    joule = result_label("Joule heating", cfg.HEAT, cfg.FONT["section"]).move_to(DOWN * 2.9)
    scene.play(FadeIn(joule), Wiggle(hot_lattice), run_time=1.0)

    # --- 8. Heaters, power lines, processors... and a question ------------------------------------------------------------------
    beat(scene, t, 7)
    clear(scene, run_time=0.5)
    uses = VGroup(chip("heaters glow", cfg.HEAT, cfg.FONT["body"]), chip("power lines lose energy", cfg.HEAT, cfg.FONT["body"]),
                  chip("processors need cooling", cfg.HEAT, cfg.FONT["body"])).arrange(DOWN, buff=0.4).move_to(UP * 0.6)
    scene.play(LaggedStart(*[FadeIn(u, shift=UP * 0.1) for u in uses], lag_ratio=0.3), run_time=1.2)
    vanish = result_label("What if resistance vanished?", cfg.QUANTUM, cfg.FONT["section"]).move_to(DOWN * 2.6)
    scene.play(FadeIn(vanish), run_time=0.7)
    finish(scene, t, fill=lambda s: [vanish.animate.scale(1.04)])
