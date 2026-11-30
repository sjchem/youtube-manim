"""Scene 14 — one field, countless particles. A shrinking row recalls the
old picture (atom → electron, proton, neutron → quarks, gluons). Then an
electron-field sheet fills a 3D stage and a single glowing ripple runs
across it: an electron. The camera pulls back as three more sheets slide
in beneath — electromagnetic (a photon), gluon and Higgs — each with its
own quantum. Finally the electron sheet alone carries five ripples at once:
one field, many particles, and a chip says the particles emerge from the
field rather than building it.
"""

from manim_scenes.common import *


class Scene14OneFieldCountlessParticles(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "14", "One field, countless particles")
    old = VGroup(
        VGroup(bead(ORIGIN, cfg.GOLD, 0.5, glow=0.6), txt("atoms", cfg.FONT["small"], cfg.MUTED)),
        VGroup(VGroup(bead(LEFT * 0.4, cfg.ELECTRON, 0.22), bead(ORIGIN, cfg.COPPER, 0.3), bead(RIGHT * 0.45, cfg.STEEL, 0.3)),
               txt("e, p, n", cfg.FONT["small"], cfg.MUTED)),
        VGroup(VGroup(*[bead(0.32 * np.array([np.cos(a), np.sin(a), 0]), c, 0.17) for a, c in
                        zip((PI / 2, PI / 2 + 2 * PI / 3, PI / 2 + 4 * PI / 3), (cfg.COLOR_R, cfg.COLOR_G, cfg.COLOR_B))]),
               txt("quarks, gluons", cfg.FONT["small"], cfg.MUTED)),
    )
    for item in old:
        item[1].next_to(item[0], DOWN, buff=0.35)
    for item in old:
        item[0].scale(1.7)
        item[1].next_to(item[0], DOWN, buff=0.35)
    old.arrange(RIGHT, buff=1.6).move_to(UP * 0.2)
    arrows = VGroup(*[Arrow(old[i].get_right(), old[i + 1].get_left(), buff=0.2, color=cfg.MUTED) for i in range(2)])
    scene.play(LaggedStart(*[FadeIn(o, shift=RIGHT * 0.2) for o in old], lag_ratio=0.5),
               LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.5), run_time=3.2)
    smaller = txt("ever smaller objects", cfg.FONT["body"], cfg.MUTED).move_to(DOWN * 2.6)
    play_in(scene, t, 1, FadeIn(smaller), run_time=0.7)

    # --- 1. An electron: a ripple in the electron field ---------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(old), FadeOut(arrows), FadeOut(smaller), run_time=0.5)
    clock = Knob(0.0)
    stage = Stage((0.0, -0.4, 0.0), zoom=1.0, yaw=-0.3, pitch=0.42, sway=0.03)
    move = lambda x0, v: ((x0 + v * clock.value + 6.0) % 12.0) - 6.0  # noqa: E731
    field_sheet(stage, lambda x, z: calm(x, z, clock.value) + packet(x, z, move(-5.0, 1.4), 0.85), cfg.ELECTRON,
                          y0=0.0)
    drive(stage, clock, 1.0)
    show(scene, stage, 0.9)
    e_tag = VGroup(txt("electron field", cfg.FONT["body"], cfg.ELECTRON), txt("→ an electron", cfg.FONT["body"], cfg.WHITE))
    e_tag.arrange(RIGHT, buff=0.3).move_to(UP * 3.0)
    play_in(scene, t, 2, FadeIn(e_tag), run_time=0.8)

    # --- 2. More fields, more kinds of quanta ------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, stage, 0.5, FadeOut(e_tag))
    clock_t = Knob(0.0)
    tower = Stage((0.9, -0.3, 0.0), zoom=0.7, yaw=-0.3, pitch=0.36, sway=0.025, distance=60.0)
    rows = [("electron", cfg.ELECTRON, 3.2), ("photon", cfg.PHOTON, 4.4), ("gluon", cfg.GLUON, 3.6), ("Higgs boson", cfg.HIGGS, 2.4)]
    meshes = []
    for k, (name, color, kk) in enumerate(rows):
        y0 = 3.9 - 2.6 * k
        mesh = field_sheet(tower, lambda x, z, k=k, kk=kk: calm(x, z, clock_t.value + k, 0.04)
                           + packet(x, z, ((2.0 * k - 5.0 + (1.3 - 0.35 * k) * clock_t.value + 6.0) % 12.0) - 6.0, 0.75, k=kk),
                           color, y0=y0, nx=52, nz=9, span_z=2.0, opacity=0.8, glow=False)
        meshes.append(mesh)
    hidden(*meshes[1:])
    drive(tower, clock_t, 1.0)
    show(scene, tower, 0.6)
    labels = VGroup()
    for k, (name, color, kk) in enumerate(rows):
        lab = txt(name, cfg.FONT["body"], color)
        lab.move_to([-5.6, tower.screen_point((-6.4, 3.9 - 2.6 * k, 0.6))[1], 0])
        labels.add(lab)
    scene.play(FadeIn(labels[0]), run_time=0.4)
    for mesh, lab in zip(meshes[1:], labels[1:]):
        scene.play(tower.fade(mesh, 1.0), FadeIn(lab, shift=RIGHT * 0.2), run_time=0.9)
        scene.wait(0.6)
    play_in(scene, t, 3, *tower.turn(yaw=-0.18), run_time=2.0)

    # --- 3. One field, many particles ------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, tower, 0.6, FadeOut(labels))
    clock2 = Knob(0.0)
    many = Stage((0.0, -0.5, 0.0), zoom=1.0, yaw=-0.3, pitch=0.42, sway=0.03)
    starts = ((-5.0, -1.4, 1.0), (-2.0, 1.2, -0.8), (1.0, -0.2, 1.3), (3.6, 1.6, -1.1), (-0.5, -1.8, -0.6))
    field_sheet(many, lambda x, z: calm(x, z, clock2.value)
                + sum(packet(x, z, ((x0 + v * clock2.value + 6.0) % 12.0) - 6.0, 0.7, z0=z0, width=0.75)
                      for x0, z0, v in starts), cfg.ELECTRON, span_z=2.6)
    drive(many, clock2, 1.0)
    show(scene, many, 0.8)
    one = chip("one field · many electrons", cfg.ELECTRON, cfg.FONT["body"]).move_to(UP * 3.0)
    emerge = txt('quantum excitations', cfg.FONT["body"], cfg.WHITE).move_to(DOWN * 3.0)
    fit_width(emerge, 13.6)
    scene.play(FadeIn(one), run_time=0.7)
    scene.wait(2.0)
    scene.play(FadeIn(emerge, shift=UP * 0.15), run_time=0.8)
    finish(scene, t, many)
