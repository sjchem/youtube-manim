"""Scene 19 — crossing the horizon. A huge, quiet black hole fills the lower
frame (its disk dimmed: no hot gas) and a tiny astronaut drifts across the
shadow's edge in one piece; muted chips list what does not happen — no
surface, no flash, no frozen moment. Then a computed Eddington–Finkelstein
diagram: radius across, time up, a purple horizon line at r = r_s and the
astronaut's infall worldline (white) passing smoothly through it. Gold
messages sent outward from outside the horizon escape; messages sent from
inside bend back and fall to r = 0. Small light cones inside all point toward
r = 0: smaller r has become the future. Chips give the computed longest
proper time between horizon and singularity — about a minute for
Sagittarius A*, about 0.15 ms for ten Suns. The r = 0 line flares purple
with a question mark. Finally a small black hole begins to spin.
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene19CrossingTheHorizon(Scene):
    def construct(self) -> None:
        play_scene(self)


SX, SY, X0, Y0 = 3.3, 1.45, -5.9, 2.7


def to_screen(r: float, tstar: float) -> np.ndarray:
    return np.array([X0 + SX * r, Y0 + SY * tstar, 0.0])


def play_scene(scene: Scene) -> None:
    t = start(scene, "19")

    # --- 0. Drifting across in one piece --------------------------------------------------------------------
    hole, stars = hero(scene, DOWN * 2.0, zoom=1.05, inclination=1.45, speed=0.15)
    hole.disk = 0.35
    scene.play(hole.tween("presence", 1.0), stars.tween("presence", 0.7), run_time=1.6)
    person = astronaut(0.7).move_to(RIGHT * 2.4 + UP * 2.6)
    scene.play(FadeIn(person), run_time=0.6)
    edge = hole.centre() + UP * hole.shadow_radius() * 0.9
    play_in(scene, t, 1, person.animate(rate_func=linear).move_to(edge + RIGHT * 0.3).rotate(0.6), run_time=6.5)

    # --- 1. Nothing special happens locally ---------------------------------------------------------------
    beat(scene, t, 1)
    nots = VGroup(*[chip(word, cfg.MUTED, cfg.FONT["body"]) for word in ("no surface", "no flash", "no frozen moment")])
    nots.arrange(RIGHT, buff=0.5).move_to(UP * 3.3)
    for n in nots:
        scene.play(FadeIn(n, shift=DOWN * 0.15), run_time=0.5)
        scene.wait(1.1)
    play_in(scene, t, 2, person.animate.move_to(hole.centre() + UP * 0.6).scale(0.6).set_opacity(0.5), run_time=2.4)

    # --- 2. No message can get out -------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(nots), FadeOut(person), hole.tween("presence", 0.0), stars.tween("presence", 0.25), run_time=0.8)
    retire(scene, hole)
    t_lo = float(pm.infall_ef_time(np.array([2.2]))[0])
    horizon = Line(to_screen(1.0, t_lo - 0.2), to_screen(1.0, 0.3), stroke_color=cfg.HORIZON, stroke_width=6)
    centre_line = Line(to_screen(0.0, t_lo - 0.2), to_screen(0.0, 0.3), stroke_color=cfg.HORIZON, stroke_width=4,
                       stroke_opacity=0.6)
    rr = np.linspace(2.2, 0.01, 200)
    worldline = VMobject(stroke_color=cfg.WHITE, stroke_width=5).set_points_smoothly(
        [to_screen(r, float(pm.infall_ef_time(np.array([r]))[0])) for r in rr])
    hz = txt("horizon", cfg.FONT["small"], cfg.HORIZON).next_to(horizon, UP, buff=0.15)
    r0 = eq("r = 0", cfg.FONT["small"], cfg.HORIZON).next_to(centre_line, DOWN, buff=0.15)
    time_arrow = Arrow(to_screen(-0.3, t_lo + 0.4), to_screen(-0.3, t_lo + 2.0), buff=0, color=cfg.MUTED, stroke_width=4)
    time_tag = txt("time", cfg.FONT["small"], cfg.MUTED).next_to(time_arrow, UP, buff=0.15)
    scene.play(Create(horizon), Create(centre_line), FadeIn(hz), FadeIn(r0), GrowArrow(time_arrow), FadeIn(time_tag),
               run_time=1.0)
    scene.play(Create(worldline), run_time=1.6)
    messages = VGroup()
    for r_emit, span in ((1.75, 3.0), (1.25, 3.0), (0.8, 1.2), (0.5, 0.8)):
        t_emit = float(pm.infall_ef_time(np.array([r_emit]))[0])
        ray = pm.outgoing_ray(r_emit, span, 200)
        pts = [to_screen(r, t_emit + s) for s, r in ray if r > 0.005 and r < 2.35 and t_emit + s < 0.25]
        color = cfg.GOLD if r_emit > 1 else cfg.ORANGE
        messages.add(VMobject(stroke_color=color, stroke_width=5).set_points_smoothly(pts))
    play_in(scene, t, 3, LaggedStart(*[Create(m) for m in messages], lag_ratio=0.3), run_time=2.6)

    # --- 3. Smaller r is the future ----------------------------------------------------------------------
    beat(scene, t, 3)
    cones = VGroup()
    for r in (0.75, 0.45):
        apex = to_screen(r, float(pm.infall_ef_time(np.array([r]))[0]))
        cone = cone_2d(apex, r, 0.9, color=cfg.HORIZON, outward=RIGHT * SX / SY, up=UP)
        cones.add(cone)
    future = chip("future → smaller r", cfg.HORIZON, cfg.FONT["small"]).move_to(RIGHT * 4.5 + UP * 3.0)
    scene.play(LaggedStart(*[FadeIn(c, scale=0.7) for c in cones], lag_ratio=0.4), run_time=1.2)
    play_in(scene, t, 4, FadeIn(future, shift=DOWN * 0.15), run_time=0.8)

    # --- 4. The longest anyone can last ----------------------------------------------------------------------
    beat(scene, t, 4)
    engines = chip("no return", cfg.WARNING, cfg.FONT["small"]).move_to(RIGHT * 4.5 + UP * 1.8)
    sgr = pm.max_proper_time_inside(pm.SGR_A_MSUN * pm.M_SUN)
    ten = pm.max_proper_time_inside(10 * pm.M_SUN)
    longest = VGroup(txt("longest time inside", cfg.FONT["small"], cfg.MUTED),
                     txt(f"Sgr A*: ≈ {fx(round(sgr / 60))} minute", cfg.FONT["body"], cfg.WHITE),
                     txt(f"10 Suns: ≈ {fx(ten * 1e3, 2)} ms", cfg.FONT["body"], cfg.WHITE))
    longest.arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(RIGHT * 4.6 + DOWN * 0.5)
    scene.play(FadeIn(engines), run_time=0.7)
    scene.wait(2.6)
    scene.play(FadeIn(longest[0]), FadeIn(longest[1], shift=LEFT * 0.2), run_time=0.8)
    scene.wait(2.6)
    play_in(scene, t, 5, FadeIn(longest[2], shift=LEFT * 0.2), run_time=0.8)

    # --- 5. The singularity: nobody knows -------------------------------------------------------------------
    beat(scene, t, 5)
    flare = centre_line.copy().set_stroke(cfg.HORIZON, width=16, opacity=0.35)
    unknown = txt("?", 96, cfg.HORIZON).move_to(centre_line.get_center() + RIGHT * 1.0 + DOWN * 1.2)
    play_in(scene, t, 6, FadeIn(flare), centre_line.animate.set_stroke(width=8, opacity=1), FadeIn(unknown, scale=1.3),
            run_time=1.2)

    # --- 6. Real black holes spin ---------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(VGroup(horizon, centre_line, flare, worldline, hz, r0, time_arrow, time_tag, messages, cones, future,
                              engines, longest, unknown)), run_time=0.7)
    spinner, _ = hero(scene, UP * 0.2, zoom=0.42, inclination=1.3, stars=False, speed=0.3)
    spin = chip("real black holes spin", cfg.CYAN, cfg.FONT["body"]).move_to(DOWN * 3.1)
    scene.play(spinner.tween("presence", 1.0), FadeIn(spin), run_time=1.0)
    finish(scene, t, fill=lambda s: [spinner.tween("speed", 2.4, run_time=s, rate_func=rate_functions.ease_in_quad)])
