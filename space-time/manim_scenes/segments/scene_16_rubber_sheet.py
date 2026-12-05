"""Sequence 16 — the rubber sheet. The familiar picture, labelled
"analogy": a polar wireframe sheet dips under a heavy ball (a softened −1/r
dent); its heavy ball settles onto the sheet in the dip, and a small marble
spirals along the surface, passing in front of and behind the heavy ball.
Near-side grid fragments occlude the spheres at their true depth. A chip: helpful, but… Four
problems appear one by one as red-numbered chips on the right: (1) an amber
arrow pulls the heavy ball down, so it uses gravity to explain gravity;
(2) only two dimensions of space; (3) no time at all; (4) it bends "down" into
an extra dimension. The sheet fades and the film's clock lattice returns
around a mass, the clocks ticking at their computed rates, a cyan ruler
segment and a falling path drawn in it: distances, durations, paths.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *
from manim_scenes.depth_occlusion import SphereFrontLayer, supported_height


class Scene16RubberSheet(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "16")

    # --- 0. The rubber sheet -----------------------------------------------------------------------------
    stage = Stage(UP * 0.65 + LEFT * 3.7, zoom=0.78, yaw=0.3, pitch=0.5, sway=0.02)
    depth = Knob(0.0)
    sheet = polar_well(stage, lambda R: depth.value * 1.6 * pm.potential_well(R, soft=0.7), r_min=0.15, r_max=4.4, rings=12,
               spokes=28, y0=0.0, heat_depth=2.0, geometric=False, opacity=0.65, glow=False)
    sheet.bias = -50.0
    sheet.keep_in_frame = True
    # Rest on the actual sampled sheet, then settle into its changing dip.
    # The former fixed +0.2 offset put the lower half below the sheet.
    def profile(r):
        radii = np.r_[0., sheet.R[:, 0]]
        heights = depth.value*1.6*pm.potential_well(radii, soft=.7)
        return np.interp(r, radii, heights)

    heavy = Ball(lambda: (0., supported_height(profile, .5), 0.), .5, cfg.STEEL)
    stage.add_body(heavy)
    clock = Knob(0.0)
    drive(stage, clock, 1.0)

    def marble() -> np.ndarray:
        s = clock.value
        r = max(3.8 - 0.32 * s, 0.78)
        a = .65*s/(.7+.25*r)
        y = depth.value*1.6*float(pm.potential_well(np.array(r), soft=.7))
        slope = depth.value*1.6*r/(r*r+.7**2)**1.5
        normal = np.array([-slope*np.cos(a), 1., -slope*np.sin(a)])
        normal /= np.linalg.norm(normal)
        return np.array([r*np.cos(a), y, r*np.sin(a)])+.16*normal

    small = Ball(marble, 0.16, cfg.CORAL)
    stage.add_body(small)
    stage.add_body(SphereFrontLayer(sheet, (heavy, small)))
    analogy = chip("analogy", cfg.MUTED, cfg.FONT["small"]).move_to(LEFT * 2.0 + UP * 3.2)
    show(scene, stage, 1.0)
    scene.play(depth.to(stage, 1.0, rate_func=smooth), FadeIn(analogy), run_time=2.4)
    play_in(scene, t, 1, *stage.turn(yaw=0.55), run_time=4.0)

    # --- 1. Helpful, but... -------------------------------------------------------------------------------
    beat(scene, t, 1)
    helpful = chip("helpful, but…", cfg.WHITE, cfg.FONT["body"]).move_to(RIGHT * 4.6 + UP * 3.1)
    play_in(scene, t, 2, FadeIn(helpful, shift=LEFT * 0.2), run_time=0.8)

    # --- 2–4. Four problems ----------------------------------------------------------------------------------
    problems = ("needs gravity already", "only 2D of space", "leaves out time", "suggests an extra dimension")
    rows = VGroup()
    for k, text in enumerate(problems, start=1):
        num = txt(str(k), cfg.FONT["body"], cfg.WARNING)
        body = txt(text, cfg.FONT["small"], cfg.WHITE)
        rows.add(VGroup(num, body).arrange(RIGHT, buff=0.3))
    rows.arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to(RIGHT * 4.4 + UP * 0.6)
    fit_width(rows, 5.6)

    beat(scene, t, 2)
    def ball_top():
        centre, size, _ = stage.project(heavy.where()[None, :])
        return centre[0]+UP*(heavy.radius*size[0]+.10)
    pull = VecArrow(lambda: ball_top()+UP*1.5, ball_top, cfg.FORCE, width=.1, tip_len=.3)
    scene.play(pull.grow_in(), run_time=0.8)
    scene.play(FadeIn(rows[0], shift=LEFT * 0.2), run_time=0.8)
    play_in(scene, t, 3, Indicate(rows[0], color=cfg.WARNING, scale_factor=1.03), run_time=1.6)

    beat(scene, t, 3)
    scene.play(pull.fade_to(0.0), FadeIn(rows[1], shift=LEFT * 0.2), run_time=0.8)
    retire(scene, pull)
    scene.wait(2.6)
    scene.play(FadeIn(rows[2], shift=LEFT * 0.2), run_time=0.8)
    play_in(scene, t, 4, Indicate(rows[2], color=cfg.WARNING, scale_factor=1.03), run_time=1.6)

    beat(scene, t, 4)
    scene.play(FadeIn(rows[3], shift=LEFT * 0.2), *stage.turn(pitch=0.15), run_time=1.2)
    play_in(scene, t, 5, *stage.turn(pitch=0.5), run_time=2.0)

    # --- 5. Real curvature: relationships between events --------------------------------------------------
    beat(scene, t, 5)
    hide(scene, stage, 0.8, FadeOut(rows), FadeOut(helpful), FadeOut(analogy))
    lat_stage = Stage(UP * 0.6, zoom=0.95, yaw=0.5, pitch=0.42, sway=0.03)
    lattice = ClockLattice(mass=1.0)
    lat_stage.add_body(lattice)
    mass = lattice_mass(lat_stage, (0.0, 0.0, 0.0), 0.42, cfg.STAR_SURFACE, glow=0.7)
    lat_stage.add_body(SphereFrontLayer(lattice, (mass.ball,)))
    fall = Curve(np.array([(2.6 - 0.12 * s * s, 1.6 - 0.05 * s * s, 0.6) for s in np.linspace(0, 4.0, 30)]),
                 cfg.WHITE, width=4.0)
    fall.bias = 10.0
    ruler = Curve(np.array([(1.0, 0.0, 1.0), (3.0, 0.0, 1.0)]), cfg.MEASURE, width=6.0)
    ruler.bias = 10.0
    lat_stage.add_body(fall, ruler)
    show(scene, lat_stage, 1.0)
    trio = chip("distances · durations · paths", cfg.GEOMETRY, cfg.FONT["body"]).move_to(DOWN * 3.15)
    scene.play(FadeIn(trio, shift=UP * 0.15), *lat_stage.turn(yaw=0.75), run_time=1.6)
    finish(scene, t, lat_stage)
