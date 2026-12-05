"""Sequence 20 — the geodesic equation. The equation is written in white:
d²x^μ/dτ² + Γ^μ_αβ (dx^α/dτ)(dx^β/dτ) = 0. Its pieces light up as they are
named: x^μ (coordinates), τ (the object's own clock), dx/dτ (the
four-velocity, teal). Γ turns cyan, "the connection, built from the
metric"; on a wireframe sphere a gold arrow is parallel-transported around
the octant triangle (computed: it stays tangent and keeps its angle to each
geodesic leg) and returns turned by 90°, so comparing directions depends on
the path. Without Γ (greyed) the path is a straight dashed line; with Γ the
same start bends into a computed orbit. Crossed-out chips for force and mass;
boxed: geometry + motion.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene20GeodesicEquation(Scene):
    def construct(self) -> None:
        play_scene(self)


GEODESIC = [r"{d^2 x^\mu", r"\over", r"d\tau^2}", "+", r"\Gamma^\mu_{\alpha\beta}", r"{dx^\alpha", r"\over",
            r"d\tau}", r"{dx^\beta", r"\over", r"d\tau}", "=", "0"]


def transported(stage_radius: float):
    """Parallel transport of a tangent vector around the octant triangle (north pole → (1,0,0) →
    (0,0,1) → pole). Along each great-circle leg the vector keeps its angle to the leg's tangent."""
    def at(s: float) -> tuple[np.ndarray, np.ndarray]:
        s = float(np.clip(s, 0, 1)) * 3
        if s <= 1:                                   # down the lon = 0 meridian: v = +z throughout
            a = s * np.pi / 2
            p = np.array([np.sin(a), np.cos(a), 0.0])
            v = np.array([0.0, 0.0, 1.0])
        elif s <= 2:                                 # along the equator: v stays along the motion
            phi = (s - 1) * np.pi / 2
            p = np.array([np.cos(phi), 0.0, np.sin(phi)])
            v = np.array([-np.sin(phi), 0.0, np.cos(phi)])
        else:                                        # up the lon = 90° meridian: v = −x throughout
            a = (s - 2) * np.pi / 2
            p = np.array([0.0, np.sin(a), np.cos(a)])
            v = np.array([-1.0, 0.0, 0.0])
        return p * stage_radius * 1.03, v
    return at


def play_scene(scene: Scene) -> None:
    t = start(scene, "20")

    # --- 0. The equation -------------------------------------------------------------------------------------
    law = eq(GEODESIC, cfg.FONT["title"]).move_to(UP * 1.2)
    play_in(scene, t, 1, Write(law), run_time=3.2)

    # --- 1. Coordinates, own clock, four-velocity ---------------------------------------------------------
    beat(scene, t, 1)
    notes = VGroup(VGroup(eq(r"x^\mu", cfg.FONT["label"], cfg.WHITE), txt("where and when", cfg.FONT["small"], cfg.MUTED)),
                   VGroup(eq(r"\tau", cfg.FONT["label"], cfg.SPACETIME), txt("its own clock", cfg.FONT["small"], cfg.MUTED)),
                   VGroup(eq(r"dx/d\tau", cfg.FONT["label"], cfg.MEASURE), txt("four-velocity", cfg.FONT["small"],
                                                                               cfg.MUTED)))
    for n in notes:
        n.arrange(RIGHT, buff=0.3)
    notes.arrange(RIGHT, buff=0.9).move_to(DOWN * 1.4)
    fit_width(notes, 14.0)
    scene.play(FadeIn(notes[0], shift=UP * 0.15), Indicate(law[0], color=cfg.WHITE), run_time=1.0)
    scene.wait(1.4)
    scene.play(FadeIn(notes[1], shift=UP * 0.15), law[2].animate.set_color(cfg.SPACETIME), run_time=1.0)
    scene.wait(1.6)
    scene.play(FadeIn(notes[2], shift=UP * 0.15), *[law[i].animate.set_color(cfg.MEASURE) for i in (5, 7, 8, 10)],
               run_time=1.0)
    play_in(scene, t, 2, Indicate(notes[2], color=cfg.WHITE, scale_factor=1.03), run_time=1.2)

    # --- 2. Γ: the connection; parallel transport around a triangle ------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(notes), law.animate.scale(0.72).move_to(UP * 3.0), run_time=0.8)
    scene.play(law[4].animate.set_color(cfg.GEOMETRY), run_time=0.6)
    conn = VGroup(eq(r"\Gamma", cfg.FONT["section"], cfg.GEOMETRY), txt("the connection, built from the metric",
                                                                        cfg.FONT["small"], cfg.WHITE)).arrange(RIGHT, buff=0.3)
    conn.move_to(RIGHT * 3.6 + UP * 1.4)
    fit_width(conn, 7.0)
    Rs = 2.3
    stage = Stage(LEFT * 3.4 + DOWN * 0.5, zoom=1.15, yaw=-0.78, pitch=0.5, sway=0.0)
    sphere_mesh(stage, (0.0, 0.0, 0.0), Rs, cfg.CYAN, lat=11, lon=22, opacity=0.40)
    n, a, b = (Rs * p for p in pm.octant_triangle())
    for p, q in ((n, a), (a, b), (b, n)):
        sphere_arc(stage, p, q, cfg.SPACETIME, width=4.0)
    walk = Knob(0.0)
    at = transported(Rs)
    arrow = Vector(lambda: at(walk.value)[0], lambda: at(walk.value)[0] + 1.2 * at(walk.value)[1], cfg.GOLD,
                   width=0.12, tip=0.32)
    start_ghost = Vector(n * 1.03, n * 1.03 + 1.2 * np.array([0.0, 0.0, 1.0]), cfg.MUTED, width=0.08, tip=0.26, glow=False)
    stage.add_overlay(start_ghost, arrow)
    show(scene, stage, 0.8)
    scene.play(FadeIn(conn, shift=LEFT * 0.2), run_time=0.8)
    scene.play(walk.to(stage, 1.0, rate_func=linear), run_time=6.0)
    turned = chip("comes back turned 90°", cfg.GOLD, cfg.FONT["body"]).move_to(RIGHT * 3.6 + DOWN * 0.4)
    play_in(scene, t, 3, FadeIn(turned, shift=UP * 0.15), run_time=0.8)

    # --- 3. Without Γ: straight. With Γ: bent -----------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, stage, 0.6, FadeOut(conn), FadeOut(turned))
    origin = LEFT * 0.6 + DOWN * 1.2
    unit = 1.45
    pts = pm.cannon_path(1.0, r0=1.6)[:700]
    start_pt = origin + unit * np.array([pts[0][0], pts[0][1], 0])
    straight = DashedLine(start_pt, start_pt + RIGHT * 6.4, stroke_color=cfg.MUTED, stroke_width=4, dash_length=0.15)
    bent = VMobject(stroke_color=cfg.SPACETIME, stroke_width=6).set_points_smoothly(
        [origin + unit * np.array([x, y_, 0]) for x, y_ in pts])
    centre_dot = glow_dot(origin, cfg.STAR_SURFACE, 0.14)
    scene.play(law[4].animate.set_opacity(0.25), Create(straight), run_time=1.4)
    scene.wait(0.6)
    scene.play(law[4].animate.set_opacity(1.0), FadeIn(centre_dot), Create(bent), run_time=2.4)
    play_in(scene, t, 4, Indicate(bent, color=cfg.WHITE), run_time=1.2)

    # --- 4. No force, no mass: geometry and motion ------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(straight, bent, centre_dot)), run_time=0.6)
    missing = VGroup(chip("force", cfg.FORCE, cfg.FONT["body"]), chip("mass", cfg.MATTER, cfg.FONT["body"]))
    missing.arrange(RIGHT, buff=0.8).move_to(UP * 0.4)
    scene.play(FadeIn(missing, shift=UP * 0.15), run_time=0.7)
    scene.play(Create(strike(missing[0])), Create(strike(missing[1])), run_time=0.8)
    only = boxed(txt("geometry + motion", cfg.FONT["section"], cfg.GOLD)).move_to(DOWN * 1.6)
    scene.play(FadeIn(only, scale=1.04), run_time=0.9)
    finish(scene, t, fill=lambda s: [Indicate(law[4], color=cfg.WHITE, scale_factor=1.06, run_time=s)])
