"""Scene 01 — nothing escapes. A lensed starfield fades up and the film's black
hole materialises: a void shadow, a thin golden photon ring and an accretion
disk whose far side is lifted over the top by gravity. Two computed light rays
arrive from the left: one passes outside the critical impact parameter and is
bent away, the other passes inside it and spirals into the shadow; a particle
falls straight in. A small rocket fires its engine and still slides into the
dark. The hole glides aside and two identical clocks start together; the one
deep in the well (purple) falls behind. A row of exact Eddington–Finkelstein
light cones marches toward the horizon and tips over until every future
points inward. The hole returns, larger, as the camera tilts; three red-crossed
chips dismiss the dark star, the cosmic vacuum cleaner and "just strong
gravity"; the image dissolves into a deepening 3D well of spacetime.
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene01NothingEscapes(Scene):
    def construct(self) -> None:
        play_scene(self)


def ray_path(hole: LensedHole, b: float, color: str, width: float = 5) -> VGroup:
    """A computed null geodesic with impact parameter b (in r_s), in the hole's screen frame."""
    pts = pm.null_geodesic(b, x_start=-15.0)
    c = hole.centre()
    world = [c + hole.zoom * np.array([x, y, 0.0]) for x, y in pts if abs(c[0] + hole.zoom * x) < 8.4]
    core = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0).set_points_smoothly(world)
    glow = core.copy().set_stroke(color, width=width * 3.4, opacity=0.16)
    return VGroup(glow, core)


def play_scene(scene: Scene) -> None:
    t = start(scene, "01")
    hole, stars = hero(scene, ORIGIN + UP * 0.2, zoom=0.5, inclination=1.42)

    # --- 0. Nothing can leave -----------------------------------------------------------------------------
    scene.play(stars.tween("presence", 1.0), run_time=1.4)
    play_in(scene, t, 1, hole.tween("presence", 1.0, rate_func=smooth), hole.tween("zoom", 0.56), run_time=3.2)

    # --- 1. Not a spacecraft, not a particle, not even light ---------------------------------------------
    beat(scene, t, 1)
    escape = ray_path(hole, 1.35 * pm.CRITICAL_IMPACT, cfg.GOLD, 4)
    capture = ray_path(hole, 0.97 * pm.CRITICAL_IMPACT, cfg.GOLD, 6)
    c = hole.centre()
    particle = glow_dot(c + RIGHT * 6.6 + UP * 3.4, cfg.CYAN, 0.1)
    scene.play(Create(escape, rate_func=linear), FadeIn(particle), run_time=2.0)
    scene.play(Create(capture, rate_func=linear),
               particle.animate(rate_func=rush_into).move_to(c).set_opacity(0), run_time=2.4)
    play_in(scene, t, 2, FadeOut(escape), capture.animate.set_stroke(opacity=0.15), run_time=1.2)

    # --- 2. No way back -----------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.remove(particle)
    ship = rocket_icon(1.1).rotate(PI).move_to(c + RIGHT * 6.4 + DOWN * 0.2)
    scene.play(FadeIn(ship, shift=LEFT * 0.4), FadeOut(capture), run_time=0.8)
    flame = ship.flame
    scene.play(ship.animate(rate_func=linear).shift(LEFT * 2.4), run_time=1.8)
    # Engine at full thrust: the flame grows, and the ship still slides in.
    scene.play(flame.animate.scale(2.2, about_edge=LEFT).set_color(cfg.WHITE), run_time=0.5)
    no_way = chip("no way back", cfg.HORIZON, cfg.FONT["body"]).move_to(DOWN * 3.1)
    scene.play(ship.animate(rate_func=rush_into).move_to(c + RIGHT * 0.9).scale(0.4).set_opacity(0),
               FadeIn(no_way), run_time=3.0)
    scene.remove(ship)
    play_in(scene, t, 3, FadeOut(no_way), run_time=0.6)

    # --- 3. Two identical clocks disagree ----------------------------------------------------------------
    beat(scene, t, 3)
    left = LEFT * 4.6 + UP * 0.2
    scene.play(hole.glide(left), hole.tween("zoom", 0.32), run_time=1.6)
    clock = Knob(0.0)
    holder = VGroup()
    scene.add(holder)
    drive(holder, clock, 1.0)
    rate_near = pm.clock_rate(1.15)
    near = clock_face(RIGHT * 0.9 + UP * 0.5, 1.15, cfg.NEAR_CLOCK, lambda: 1.6 * rate_near * clock.value,
                      label="near")
    far = clock_face(RIGHT * 5.0 + UP * 0.5, 1.15, cfg.FAR_CLOCK, lambda: 1.6 * clock.value, label="far")
    link = dashed_path(hole.centre() + RIGHT * 1.3, near.ring.get_left() + LEFT * 0.12, cfg.HORIZON, opacity=0.7)
    scene.play(FadeIn(near), FadeIn(far), Create(link), run_time=1.0)
    play_in(scene, t, 4, Indicate(near.ring, color=cfg.WHITE, scale_factor=1.04), run_time=1.2)

    # --- 4. Every future points inward -------------------------------------------------------------------
    beat(scene, t, 4)
    for face in (near, far):
        face.hand.clear_updaters()
    scene.play(FadeOut(near), FadeOut(far), FadeOut(link), hole.tween("presence", 0.0), stars.tween("presence", 0.35),
               run_time=0.8)
    holder.clear_updaters()
    scene.remove(holder)
    radii = (4.0, 2.4, 1.6, 1.15, 0.8, 0.5)
    xs = np.linspace(5.6, -5.0, len(radii))
    base = DOWN * 1.2
    cones = VGroup(*[cone_2d(base + RIGHT * x, r, 2.7) for x, r in zip(xs, radii)])
    for cone, r in zip(cones, radii):
        if r < 1:
            cone[0].set_fill(cfg.HORIZON, opacity=0.25)
            cone[1].set_stroke(cfg.HORIZON)
    x_h = float(np.interp(1.0, radii[::-1], xs[::-1]))
    horizon = DashedLine([x_h, -2.2, 0], [x_h, 2.2, 0], color=cfg.HORIZON, stroke_width=5, dash_length=0.18)
    hz = txt("horizon", cfg.FONT["small"], cfg.HORIZON).next_to(horizon, UP, buff=0.12)
    inward = VecArrow(RIGHT * 2.0 + DOWN * 2.9, LEFT * 3.2 + DOWN * 2.9, cfg.MUTED, width=0.06, tip_len=0.26)
    toward = txt("toward the hole", cfg.FONT["tiny"], cfg.MUTED).next_to(inward.body, DOWN, buff=0.14)
    scene.play(LaggedStart(*[FadeIn(cone, shift=LEFT * 0.3) for cone in cones], lag_ratio=0.35),
               Create(horizon), FadeIn(hz), run_time=3.0)
    play_in(scene, t, 5, inward.grow_in(), FadeIn(toward), run_time=0.8)

    # --- 5. We call these places black holes -------------------------------------------------------------
    beat(scene, t, 5)
    inward.clear_updaters()
    scene.play(FadeOut(VGroup(cones, horizon, hz, inward, toward)), run_time=0.6)
    scene.remove(inward)
    play_in(scene, t, 6, hole.glide(UP * 0.5), hole.tween("zoom", 0.58), hole.tween("presence", 1.0),
            hole.tween("inclination", 1.3), stars.tween("presence", 1.0), run_time=2.6)

    # --- 6. Not a dark star, not a vacuum cleaner, not just strong gravity ------------------------------
    beat(scene, t, 6)
    names = ("a dark star", "a cosmic vacuum", "just strong gravity")
    chips = VGroup(*[chip(n, cfg.WHITE, cfg.FONT["small"]) for n in names]).arrange(RIGHT, buff=0.5)
    chips.move_to(DOWN * 3.1)
    fit_width(chips, 13.6)
    crosses = VGroup(*[cross_mark(0.18).move_to(ch.get_corner(UR) + LEFT * 0.05 + DOWN * 0.02) for ch in chips])
    for k, (ch, x) in enumerate(zip(chips, crosses)):
        scene.play(FadeIn(ch, shift=UP * 0.15), run_time=0.6)
        scene.play(Create(x), ch.animate.set_opacity(0.55), run_time=0.5)
        scene.wait(1.2)
    play_in(scene, t, 7, hole.tween("inclination", 1.45), run_time=2.0)

    # --- 7. The shape of spacetime has changed -----------------------------------------------------------
    beat(scene, t, 7)
    depth = Knob(0.0)
    stage = Stage(DOWN * 0.2, zoom=0.82, yaw=0.0, pitch=0.36, sway=0.04)
    r_max = 7.0
    polar_well(stage, lambda R: depth.value * 0.7 * (pm.flamm_depth(np.maximum(R, 1.0)) - pm.flamm_depth(r_max)),
               r_min=1.0, r_max=r_max, rings=18, spokes=48, y0=1.6, heat_depth=3.5)
    stage.presence = 0.0
    scene.add(stage)
    scene.play(FadeOut(chips), FadeOut(crosses), hole.tween("presence", 0.0), stars.tween("presence", 0.4),
               stage.fade(stage, 1.0), depth.to(stage, 0.4), run_time=1.6)
    retire(scene, hole)
    scene.play(depth.to(stage, 1.0, rate_func=smooth), *stage.turn(yaw=0.5), run_time=2.6)
    finish(scene, t, stage)
