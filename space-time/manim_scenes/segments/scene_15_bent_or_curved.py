"""Sequence 15 — bent, or truly curved? A flat wireframe sheet with a gold
triangle drawn on it rolls into a cylinder by the computed isometry (arc
length along the sheet kept exactly, nothing stretched). Chips: distances
unchanged, angles unchanged, 180°. "extrinsic: bent in a space outside".
Beside it the wireframe sphere returns, with "can't flatten without
stretching" and "intrinsic". Finally the clock lattice around a mass, with a
crossed-out chip for "bending into a fifth dimension" and the answer:
curvature shows up in measurements made within.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *
from manim_scenes.depth_occlusion import SphereFrontLayer


class Scene15BentOrCurved(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "15")

    # --- 0. Not everything that looks curved is --------------------------------------------------------
    careful = chip("looks curved?", cfg.WHITE, cfg.FONT["section"]).move_to(UP * 0.3)
    play_in(scene, t, 1, FadeIn(careful, scale=1.05), run_time=1.0)

    # --- 1. Roll a sheet without stretching -------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(careful), run_time=0.5)
    stage = Stage(DOWN * 0.1 + LEFT * 2.2, zoom=1.45, yaw=0.5, pitch=0.5, sway=0.02)
    bend = Knob(0.0)
    radius = 1.15
    u = np.linspace(-np.pi * radius * 0.98, np.pi * radius * 0.98, 25)
    v = np.linspace(-1.8, 1.8, 11)
    U, V = np.meshgrid(u, v, indexing="ij")
    flat = np.stack([U, np.zeros_like(U), V], axis=-1).reshape(-1, 3)

    def sheet() -> np.ndarray:
        return pm.roll_sheet(flat, bend.value, radius).reshape(U.shape + (3,)) - np.array([0, radius * bend.value, 0])

    mesh = Mesh(sheet, cfg.SPACETIME, width=2.0, opacity=0.75)
    corners = [np.array([-1.9, 0.0, -1.1]), np.array([1.6, 0.0, -1.3]), np.array([0.2, 0.0, 1.4])]
    sides = []
    for i in range(3):
        p, q = corners[i], corners[(i + 1) % 3]
        line = np.array([p * (1 - s) + q * s for s in np.linspace(0, 1, 40)])
        curve = Curve(lambda line=line: pm.roll_sheet(line + np.array([0, 0.02, 0]), bend.value, radius)
                      - np.array([0, radius * bend.value, 0]), cfg.GOLD, width=6.0)
        curve.bias = 5.0
        sides.append(curve)
    stage.add_body(mesh, *sides)
    show(scene, stage, 1.0)
    scene.wait(1.0)
    play_in(scene, t, 2, Param(stage, lambda: bend.value, lambda x: setattr(bend, "value", x), 1.0, rate_func=smooth),
            *stage.turn(yaw=0.85), run_time=5.6)

    # --- 2. Distances and angles unchanged: still 180 degrees ------------------------------------------
    beat(scene, t, 2)
    same = VGroup(chip("distances unchanged", cfg.MEASURE, cfg.FONT["small"]),
                  chip("angles unchanged", cfg.GOLD, cfg.FONT["small"]),
                  eq_chip(r"\text{triangle} = 180^\circ", cfg.WHITE, cfg.FONT["small"])).arrange(DOWN, buff=0.4)
    same.move_to(RIGHT * 4.6 + UP * 0.5)
    scene.play(LaggedStart(*[FadeIn(s, shift=LEFT * 0.2) for s in same], lag_ratio=0.5), run_time=3.0)
    scene.wait(2.0)
    play_in(scene, t, 3, Param(stage, lambda: bend.value, lambda x: setattr(bend, "value", x), 0.35,
                               rate_func=there_and_back), run_time=4.0)

    # --- 3. Extrinsic vs intrinsic -------------------------------------------------------------------------
    beat(scene, t, 3)
    extrinsic = chip("extrinsic: bent within a space outside", cfg.WHITE, cfg.FONT["small"]).move_to(DOWN * 3.15)
    scene.play(FadeOut(same), FadeIn(extrinsic, shift=UP * 0.15), run_time=0.8)
    scene.wait(1.6)
    globe = Stage(UP * 0.4 + RIGHT * 4.0, zoom=1.0, yaw=0.5, pitch=0.45, sway=0.02)
    sphere_mesh(globe, (0.0, 0.0, 0.0), 1.9, cfg.SPACETIME, lat=11, lon=22, opacity=0.6)
    show(scene, globe, 1.0)
    stretch = txt("can't flatten without stretching", cfg.FONT["small"], cfg.WHITE).move_to(RIGHT * 4.0 + DOWN * 2.1)
    fit_width(stretch, 6.6)
    scene.play(FadeIn(stretch), run_time=0.8)
    intrinsic = chip("intrinsic curvature", cfg.GEOMETRY, cfg.FONT["body"]).move_to(DOWN * 3.15)
    play_in(scene, t, 4, fade_through(extrinsic, intrinsic), run_time=0.8)

    # --- 4. Einstein's curvature is intrinsic -----------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stage, 0.6)
    hide(scene, globe, 0.6, FadeOut(stretch))
    lattice_stage = Stage(UP * 0.6, zoom=0.95, yaw=0.5, pitch=0.42, sway=0.03)
    lattice = ClockLattice(mass=1.0)
    lattice_stage.add_body(lattice)
    mass = lattice_mass(lattice_stage, (0.0, 0.0, 0.0), 0.42, cfg.STAR_SURFACE, glow=0.7)
    lattice_stage.add_body(SphereFrontLayer(lattice, (mass.ball,)))
    show(scene, lattice_stage, 1.0)
    fifth = chip("a fifth dimension", cfg.MUTED, cfg.FONT["body"]).move_to(RIGHT * 4.8 + UP * 3.1)
    no = strike(fifth)
    scene.play(FadeIn(fifth), run_time=0.6)
    scene.play(Create(no), run_time=0.5)
    within = chip("measured from within", cfg.GEOMETRY, cfg.FONT["body"]).move_to(DOWN * 3.15)
    scene.play(fade_through(intrinsic, within), *lattice_stage.turn(yaw=0.8), run_time=1.6)
    finish(scene, t, lattice_stage)
