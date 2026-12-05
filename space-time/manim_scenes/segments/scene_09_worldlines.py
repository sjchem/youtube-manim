"""Sequence 09 — worldlines. A large spacetime diagram (space across, time up,
light at 45°). A wandering dot leaves a curved cyan worldline behind it.
Sitting still: a straight vertical worldline climbs one second per second
with a live clock. A stretch of it is bracketed from "first breath" to "now".
A moving object's worldline tilts; gold light rays leave an event at 45° and
sweep out a filled light cone. Coral worldlines of massive objects fan out but
stay inside the cone, which glows as "your future". Four free objects (a
planet, an electron, a star, and a photon at 45°) draw straight lines: "free
means straight". A coral mass appears in the middle and two free worldlines
beside it bend toward it (computed Newtonian fall, drawn in the diagram); a
question chip asks what happened to the lines.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene09Worldlines(Scene):
    def construct(self) -> None:
        play_scene(self)


def fall_worldline(x0: float, gm: float, t_end: float, steps: int = 400) -> list[tuple[float, float]]:
    """x(t) of a particle released at rest at x0 beside a mass at x = 0 (a = −GM/x², softened), RK2."""
    x, v, h = float(x0), 0.0, t_end / steps
    out = [(x, 0.0)]
    for k in range(steps):
        a = -gm * np.sign(x) / (x * x + 0.25)
        xm, vm = x + 0.5 * h * v, v + 0.5 * h * a
        am = -gm * np.sign(xm) / (xm * xm + 0.25)
        x, v = x + h * vm, v + h * am
        if abs(x) < 0.32:
            break
        out.append((x, (k + 1) * h))
    return out


def play_scene(scene: Scene) -> None:
    t = start(scene, "09")
    d = Diagram(DOWN * 3.1, unit=1.15, x_range=(-5.6, 5.6), t_range=(0, 5.6), x_label="x", t_label="ct", grid=True)

    # --- 0. Every object traces a worldline --------------------------------------------------------------
    scene.play(FadeIn(d), run_time=1.0)
    wander = [(1.6 + 0.9 * np.sin(1.3 * s) - 0.25 * s, s) for s in np.linspace(0, 5.0, 120)]
    line = d.path(wander, cfg.SPACETIME, 6)
    dot = glow_dot(d.c2p(*wander[0]), cfg.WHITE, 0.11)
    scene.play(Create(line, rate_func=linear), MoveAlongPath(dot, line.core, rate_func=linear), run_time=2.6)
    name = chip("worldline", cfg.SPACETIME, cfg.FONT["body"]).next_to(dot, RIGHT, buff=0.3)
    play_in(scene, t, 1, FadeIn(name, shift=LEFT * 0.15), run_time=0.7)

    # --- 1. Sitting still: straight up the time axis -----------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(VGroup(line, dot, name)), run_time=0.6)
    you_x = -2.4
    rise = Knob(0.0)
    you_line = always_redraw(lambda: d.path([(you_x, 0.0), (you_x, max(rise.value, 0.01))], cfg.WHITE, 6))
    you_dot = glow_dot(d.c2p(you_x, 0), cfg.WHITE, 0.12)
    you_dot.add_updater(lambda m: m.move_to(d.c2p(you_x, rise.value)))
    tick = clock_face(RIGHT * 4.6 + UP * 1.6, 0.8, cfg.SPACETIME, lambda: 2 * np.pi * rise.value / 5)
    rate = txt("1 second per second", cfg.FONT["small"], cfg.SPACETIME).next_to(tick, DOWN, buff=0.3)
    scene.add(you_line, you_dot)
    scene.play(FadeIn(tick), FadeIn(rate), rise.to(you_line, 2.2, rate_func=linear), run_time=3.0)
    play_in(scene, t, 2, rise.to(you_line, 4.4, rate_func=linear), run_time=3.6)

    # --- 2. Your whole life is one stretch of it --------------------------------------------------------------
    beat(scene, t, 2)
    you_line.clear_updaters()
    you_dot.clear_updaters()
    tick.hand.clear_updaters()
    span = Line(d.c2p(you_x + 0.35, 0.6), d.c2p(you_x + 0.35, 4.4), stroke_color=cfg.GOLD, stroke_width=5)
    ends = VGroup(*[Line(d.c2p(you_x + 0.2, y_), d.c2p(you_x + 0.5, y_), stroke_color=cfg.GOLD, stroke_width=5)
                    for y_ in (0.6, 4.4)])
    born = txt("first breath", cfg.FONT["small"], cfg.GOLD).next_to(ends[0], RIGHT, buff=0.2)
    now = txt("now", cfg.FONT["small"], cfg.GOLD).next_to(ends[1], RIGHT, buff=0.2)
    scene.play(FadeOut(tick), FadeOut(rate), Create(span), FadeIn(ends), run_time=1.0)
    scene.play(FadeIn(born), FadeIn(now), run_time=0.8)
    play_in(scene, t, 3, Indicate(span, color=cfg.WHITE), run_time=1.4)

    # --- 3. Movement tilts a worldline; light tilts most: the cone ------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(span, ends, born, now, you_line, you_dot)), run_time=0.6)
    event = (0.0, 0.8)
    mover = d.path([(-0.4 * 0.8, 0.0), (0.4 * 4.0, 4.8)], cfg.MEASURE, 6)
    scene.play(Create(mover), run_time=1.2)
    rays = VGroup(d.path([event, (event[0] + 4.6, event[1] + 4.6)], cfg.LIGHT, 5),
                  d.path([event, (event[0] - 4.6, event[1] + 4.6)], cfg.LIGHT, 5))
    flash = glow_dot(d.c2p(*event), cfg.GOLD, 0.14)
    scene.play(FadeIn(flash, scale=2), Create(rays), run_time=1.6)
    cone = d.light_cone(event, 4.6, opacity=0.14)
    play_in(scene, t, 4, FadeIn(cone), run_time=1.2)

    # --- 4. Nothing with mass leaves its cone ----------------------------------------------------------------
    beat(scene, t, 4)
    fan = VGroup(*[d.path([(event[0] + 0.0, event[1]), (event[0] + 0.55 * s * k, event[1] + 4.4)], cfg.MATTER, 4,
                          glow=False) for k in (0.25, 0.5, 0.75) for s in (-1, 1)])
    scene.play(LaggedStart(*[Create(f) for f in fan], lag_ratio=0.15), FadeOut(mover), run_time=1.8)
    future = chip("every future you can reach", cfg.LIGHT, cfg.FONT["body"]).move_to(RIGHT * 4.3 + UP * 3.25)
    scene.play(cone[0].animate.set_fill(opacity=0.26), FadeIn(future, shift=DOWN * 0.15), run_time=1.0)
    play_in(scene, t, 5, Indicate(cone[0], color=cfg.GOLD), run_time=1.4)

    # --- 5. Free objects draw straight worldlines ----------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(fan, cone, rays, flash, future)), run_time=0.6)
    free = [("planet", cfg.CYAN, -4.6, 0.1), ("electron", cfg.MEASURE, -2.4, 0.35),
            ("star", cfg.STAR_SURFACE, 1.0, 0.05), ("photon", cfg.LIGHT, 2.2, 1.0)]
    lines = VGroup()
    tags = VGroup()
    for label, colour, x0, slope in free:
        lines.add(d.path([(x0, 0.0), (x0 + slope * 3.0, 3.0)], colour, 5))
        tags.add(txt(label, cfg.FONT["small"], colour).next_to(d.c2p(x0 + slope * 3.0, 3.0), UP, buff=0.2))
    for ln, tg in zip(lines, tags):
        scene.play(Create(ln), FadeIn(tg), run_time=0.7)
        scene.wait(0.4)
    straight = chip("free means straight", cfg.GREEN, cfg.FONT["body"]).move_to(RIGHT * 4.6 + UP * 3.1)
    play_in(scene, t, 6, FadeIn(straight, shift=UP * 0.15), run_time=0.8)

    # --- 6. And near matter? ---------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(VGroup(lines, tags)), run_time=0.6)
    band = Rectangle(width=0.5 * d.unit, height=5.3 * d.unit, stroke_width=0, fill_color=cfg.MATTER,
                     fill_opacity=0.35).move_to(d.c2p(0, 2.65))
    left = d.path(fall_worldline(-3.2, 2.6, 4.6), cfg.SPACETIME, 5)
    right = d.path(fall_worldline(3.2, 2.6, 4.6), cfg.SPACETIME, 5)
    scene.play(FadeIn(band), run_time=0.8)
    scene.play(Create(left), Create(right), run_time=2.4)
    ask = chip("what bends them?", cfg.WHITE, cfg.FONT["body"])
    ask.move_to(RIGHT * 4.6 + UP * 3.1)
    scene.play(fade_through(straight, ask), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(band, color=cfg.MATTER, scale_factor=1.0, run_time=s)])
