"""Scene 15 — light cones tip over. A 3D spacetime diagram in ingoing
Eddington–Finkelstein coordinates: radius runs left toward the hole, time
runs up, and a translucent purple wall stands at r = r_s. A computed
worldline of free fall from rest at infinity (white) descends smoothly through
the wall. Exact future light cones sit along it: far out the cone is upright,
with gold in- and outward edges; nearer the hole the cones lean inward; at the
horizon the outward edge stands vertical, and an outgoing ray launched there
(gold) hovers on the wall forever; inside, the whole cone points inward and a
ray aimed outward still falls to r = 0. A ray launched outside escapes. A
green chip notes that every falling observer still measures light at c. The
camera swings round the cones, and a purple chip closes: escaping would be
like travelling into your own past. A screen-vertical time-direction arrow
stays clear of the separate clock at the right during the closing camera drift.
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene15LightCones(Scene):
    def construct(self) -> None:
        play_scene(self)


SX, SY = 1.3, 0.62   # world units per r_s (across) and per unit of t* (up). Worldline, rays and cones all
R0, T0 = 1.7, 2.5    # share this scaling, so every slope in the picture stays mutually exact.


def world(r: float, tstar: float, z: float = 0.0) -> np.ndarray:
    return np.array([(r - R0) * SX, (tstar + T0) * SY, z * SX])


def play_scene(scene: Scene) -> None:
    t = start(scene, "15")
    stage = Stage(DOWN * 0.1, zoom=1.3, yaw=-0.3, pitch=0.14, sway=0.02)

    # The horizon wall, the r = 0 line and the infalling worldline (computed in EF time).
    y_lo, y_hi = world(0, -5.7)[1], world(0, 0.7)[1]
    wall = Face([(world(1, 0)[0], y_lo, -1.1), (world(1, 0)[0], y_hi, -1.1), (world(1, 0)[0], y_hi, 1.1),
                 (world(1, 0)[0], y_lo, 1.1)], cfg.HORIZON, opacity=0.14, edge_opacity=0.55)
    centre_line = Segment((world(0, 0)[0], y_lo, 0), (world(0, 0)[0], y_hi, 0), cfg.HORIZON, width=6, opacity=0.9)
    rr = np.linspace(3.4, 0.02, 160)
    path = np.array([world(r, float(pm.infall_ef_time(np.array([r]))[0])) for r in rr])
    worldline = Curve(path, cfg.WHITE, width=4, glow=False, opacity=0.85)
    stage.add_body(wall, centre_line, worldline)
    hz = Tag(txt("horizon", cfg.FONT["body"], cfg.HORIZON), (world(1, 0)[0], y_hi, 0), UP * 0.4 + RIGHT * 0.3)
    r0_tag = Tag(eq(r"r = 0", cfg.FONT["body"], cfg.HORIZON), (world(0, 0)[0], y_lo, 0), DOWN * 0.45)
    stage.add_overlay(hz, r0_tag)
    # This direction cue belongs to the screen, so perspective cannot lean it
    # toward the clock as the diagram turns. Keep both endpoints at the same x.
    time_arrow = VecArrow(RIGHT * 4.65 + DOWN * 2.6, RIGHT * 4.65 + DOWN * 0.65,
                          cfg.MUTED, width=0.06, tip_len=0.22)
    time_tag = txt("time", cfg.FONT["small"], cfg.MUTED).next_to(time_arrow.body, UP, buff=0.25)
    show(scene, stage, 1.0, time_arrow.grow_in(), FadeIn(time_tag))
    axis_tag = txt("← inward", cfg.FONT["small"], cfg.MUTED).move_to(DOWN * 3.1 + RIGHT * 0.6)

    def cone_at(r: float, color: str = cfg.LIGHT) -> LightCone:
        tstar = float(pm.infall_ef_time(np.array([r]))[0])
        cone = LightCone(world(r, tstar), r, size=1.05, outward=(SX, 0, 0), up=(0, SY, 0), side=(0, 0, SX), color=color,
                         fill_opacity=0.2)
        cone.presence = 0.0
        stage.add_body(cone)
        return cone

    # --- 0. A cone at every event ---------------------------------------------------------------------------------
    far = cone_at(3.2)
    scene.play(stage.fade(far, 1.0), FadeIn(axis_tag), run_time=1.0)
    play_in(scene, t, 1, *stage.turn(yaw=-0.12), run_time=3.0)

    # --- 1. Far away: upright -------------------------------------------------------------------------------------
    beat(scene, t, 1)
    upright = chip("inward or outward", cfg.GOLD, cfg.FONT["small"]).move_to(UP * 2.5 + RIGHT * 4.6)
    play_in(scene, t, 2, FadeIn(upright), run_time=0.8)

    # --- 2. Closer in, they tilt --------------------------------------------------------------------------------
    beat(scene, t, 2)
    mids = [cone_at(r) for r in (2.2, 1.5)]
    scene.play(FadeOut(upright), *[stage.fade(c, 1.0) for c in mids], run_time=1.4)
    play_in(scene, t, 3, *stage.turn(yaw=-0.2), run_time=2.0)

    # --- 3. At the horizon: outgoing light hovers -------------------------------------------------------------
    beat(scene, t, 3)
    edge = cone_at(1.0, cfg.HORIZON)
    t_h = float(pm.infall_ef_time(np.array([1.0]))[0])
    hover = Curve(np.array([world(1.0, t_h + s) for s in np.linspace(0, -t_h + 0.6, 30)]), cfg.GOLD, width=5)
    hover.presence = 0.0
    stage.add_body(hover)
    scene.play(stage.fade(edge, 1.0), run_time=1.0)
    hovers = chip("outward: on the horizon", cfg.HORIZON, cfg.FONT["small"]).move_to(UP * 2.5 + RIGHT * 4.6)
    play_in(scene, t, 4, stage.fade(hover, 1.0), FadeIn(hovers), run_time=1.4)

    # --- 4. Inside: every future points inward --------------------------------------------------------------
    beat(scene, t, 4)
    inside = cone_at(0.6, cfg.HORIZON)
    t_in = float(pm.infall_ef_time(np.array([0.65]))[0])
    ray = pm.outgoing_ray(0.65, 2.0, 200)
    ray = ray[ray[:, 1] > 0.01]
    falling = Curve(np.array([world(r, t_in + s) for s, r in ray]), cfg.GOLD, width=5)
    falling.presence = 0.0
    stage.add_body(falling)
    inward = chip("all futures: inward", cfg.HORIZON, cfg.FONT["small"]).move_to(UP * 2.5 + RIGHT * 4.6)
    scene.play(stage.fade(inside, 1.0), fade_through(hovers, inward), run_time=1.0)
    play_in(scene, t, 5, stage.fade(falling, 1.0), run_time=1.4)

    # --- 5. Light still moves at c; outside, it escapes -------------------------------------------------------
    beat(scene, t, 5)
    t_out = float(pm.infall_ef_time(np.array([1.6]))[0])
    out = pm.outgoing_ray(1.6, 3.6, 200)
    escape = Curve(np.array([world(r, t_out + s) for s, r in out if r < 3.8 and t_out + s < 0.7]), cfg.GOLD, width=5)
    escape.presence = 0.0
    stage.add_body(escape)
    local = chip("locally: light speed c", cfg.GREEN, cfg.FONT["small"]).move_to(UP * 2.5 + RIGHT * 4.6)
    scene.play(stage.fade(escape, 1.0), fade_through(inward, local), run_time=1.4)
    play_in(scene, t, 6, *stage.turn(yaw=-0.55, pitch=0.25), run_time=3.0)

    # --- 6. Like travelling into your own past -----------------------------------------------------------------
    beat(scene, t, 6)
    past = chip("no outward future", cfg.HORIZON, cfg.FONT["small"]).move_to(UP * 2.5 + RIGHT * 4.6)
    scene.play(fade_through(local, past), run_time=1.0)
    scene.play(*stage.turn(yaw=0.25, pitch=0.18), run_time=5.0)
    play_in(scene, t, 7, *stage.turn(yaw=-0.3), run_time=4.0)

    # --- 7. Time runs differently ---------------------------------------------------------------------------
    beat(scene, t, 7)
    clock = Knob(0.0)
    holder = VGroup()
    scene.add(holder)
    drive(holder, clock, 1.0)
    tick = clock_face(RIGHT * 6.35 + DOWN * 1.3, 0.75, cfg.NEAR_CLOCK, lambda: 0.6 * clock.value)
    scene.play(FadeIn(tick, scale=0.8), FadeOut(past), run_time=0.8)
    finish(scene, t, stage)
