"""Scene 13 — An innocent curve. The white bell y = 1/(1 + x²) on wide
axes; a cyan probe glides along it from end to end — smooth everywhere, no
corners, no cliffs. Its series appears on top, 1 − x² + x⁴ − x⁶ + ⋯. The
partial sums of degree 2, 4, … 30 (``BELL.partial``) arrive one at a time:
green between the red dashed walls at x = ±1 (``BELL.radius(0)``), where
they settle onto the bell, and red outside, where each new one flies off
sooner. A soft red tint marks the outside. At x = 1 a green dot jumps
between the heights of the sums, 1, 0, 1, 0 (``BELL.at_one``), while the
true height ½ waits in white. Finally the sums leave: a spotlight on the
calm curve at x = 1 asks why the prediction stops there.
"""

from manim_scenes.lesson_flow import *

B = pm.BELL
R = B.radius(0.0)
GRAPH = dict(origin=[0, -1.35, 0], x_unit=2.0, x_range=(-3.3, 3.3), y_unit=2.25, y_range=(-0.9, 1.75))


class Scene13Bell(Scene):
    def construct(self) -> None:
        play_scene(self)


def make_graph() -> Graph:
    return Graph(**GRAPH, x_label="x", y_label="", grid=False, x_ticks=(-R, R))


def split_curve(g: Graph, f, width: float = 5) -> VGroup:
    """One partial sum: green inside |x| < R, red outside."""
    x0, x1 = GRAPH["x_range"]
    return VGroup(g.curve(f, x0, -R, cfg.MISS, width, samples=200), g.curve(f, -R, R, cfg.APPROX, width, samples=200),
                  g.curve(f, R, x1, cfg.MISS, width, samples=200))


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "13", "An innocent curve")
    g = make_graph()
    curve = g.curve(pm.bell, *GRAPH["x_range"], cfg.TRUE, 7, samples=300)

    # --- 0. smooth everywhere ------------------------------------------------------------------------------------------------
    scene.play(FadeIn(g.group), Create(curve), run_time=1.6)
    name = eq(r"y=\frac{1}{1+x^2}", cfg.FONT["section"], cfg.TRUE).move_to(g.p(-2.0, 1.25))
    scene.play(FadeIn(name), run_time=0.7)
    probe_x = ValueTracker(GRAPH["x_range"][0])
    probe = live(VGroup(), lambda: g.dot(probe_x.get_value(), pm.bell(probe_x.get_value()), cfg.ANCHOR, 0.12))
    scene.add(probe)
    smooth = chip("smooth on the real line", cfg.ANCHOR, cfg.FONT["body"]).move_to(g.p(2.0, 1.25))
    scene.play(probe_x.animate.set_value(GRAPH["x_range"][1]), FadeIn(smooth, run_time=1.0), run_time=5.0)
    probe.clear_updaters()
    play_in(scene, t, 1, FadeOut(probe), run_time=0.5)

    # --- 1. its series ------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    series = eq([r"\frac{1}{1+x^2}", r"=", r"1", r"-x^2", r"+x^4", r"-x^6", r"+\cdots"], cfg.FONT["section"], cfg.TRUE)
    series.move_to([0, 3.15, 0])
    scene.play(FadeOut(name), FadeOut(smooth), Write(series), run_time=1.8)
    play_in(scene, t, 2, Indicate(series[2:], color=cfg.APPROX, scale_factor=1.04), run_time=1.0)

    # --- 2. inside, the sums settle --------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    walls = VGroup(*[dashed_path(g.p(s * R, GRAPH["y_range"][0]), g.p(s * R, GRAPH["y_range"][1]), cfg.MISS, 4, 0.9)
                     for s in (-1, 1)])
    scene.play(Create(walls), run_time=0.7)
    current, tag = None, None
    for d in B.orders:
        p = split_curve(g, lambda x, d=d: B.partial(d, x))
        new_tag = eq(rf"\text{{degree }}{d}", cfg.FONT["body"], cfg.APPROX).move_to(g.p(-2.3, 1.45))
        anims = [Create(p)] + ([FadeOut(current), fade_through(tag, new_tag)] if current else [FadeIn(new_tag)])
        scene.play(*anims, run_time=0.75)
        current, tag = p, new_tag
    play_in(scene, t, 3, Indicate(current[1], color=cfg.APPROX, scale_factor=1.0), run_time=0.6)

    # --- 3. outside, they fly away ------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    tint = VGroup(*[Rectangle(width=abs(g.p(a, 0)[0] - g.p(b, 0)[0]), height=g.yu * (GRAPH["y_range"][1] - GRAPH["y_range"][0]),
                              stroke_width=0, fill_color=cfg.MISS, fill_opacity=0.08)
                    .move_to((g.p(a, GRAPH["y_range"][0]) + g.p(b, GRAPH["y_range"][1])) / 2)
                    for a, b in ((GRAPH["x_range"][0], -R), (R, GRAPH["x_range"][1]))])
    tint.set_z_index(-2)
    worse = chip("more terms: worse", cfg.MISS, cfg.FONT["body"]).move_to(g.p(2.3, 1.45))
    scene.play(FadeIn(tint), FadeIn(worse, shift=UP * 0.1), Indicate(current[0], color=cfg.MISS, scale_factor=1.0),
               Indicate(current[2], color=cfg.MISS, scale_factor=1.0), run_time=1.2)
    play_in(scene, t, 4, Wait(), run_time=0.5)

    # --- 4. at x = 1 the sums flip -------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(current), FadeOut(tag), FadeOut(worse), run_time=0.5)
    truth = g.dot(R, pm.bell(R), cfg.TRUE, 0.12)
    half = eq(r"\frac{1}{2}", cfg.FONT["body"], cfg.TRUE).next_to(truth, UR, buff=0.15)
    scene.play(FadeIn(truth), FadeIn(half), run_time=0.5)
    sums = B.at_one(B.flips)
    hop = g.dot(R, sums[0], cfg.APPROX, 0.14)
    readout_box = eq(str(sums[0]), cfg.FONT["section"], cfg.APPROX).next_to(g.p(R, sums[0]), LEFT, buff=0.45)
    scene.play(FadeIn(hop, scale=1.4), FadeIn(readout_box), run_time=0.5)
    for v in sums[1:]:
        new_box = eq(str(v), cfg.FONT["section"], cfg.APPROX).next_to(g.p(R, v), LEFT, buff=0.45)
        scene.play(hop.animate.move_to(g.p(R, v)), fade_through(readout_box, new_box), run_time=0.7)
        readout_box = new_box
        scene.wait(0.35)
    play_in(scene, t, 5, Wait(), run_time=0.5)

    # --- 5. nothing happens there ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(hop), FadeOut(readout_box), FadeOut(half), FadeOut(tint), run_time=0.5)
    spot = Circle(radius=0.75, stroke_color=cfg.ANCHOR, stroke_width=4).move_to(g.p(R, pm.bell(R)))
    calm = chip("nothing happens here", cfg.ANCHOR, cfg.FONT["body"]).move_to(g.p(2.3, 1.45))
    scene.play(Create(spot), FadeIn(calm, shift=UP * 0.1), run_time=1.0)
    scene.wait(1.2)
    why = txt(f"Why a wall at distance {fx(R)}?", cfg.FONT["section"], cfg.MISS)
    scene.play(FadeOut(series), run_time=0.4)
    why.move_to([0, 3.15, 0])
    scene.play(FadeIn(why, shift=DOWN * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda s: [Indicate(walls, color=cfg.MISS, scale_factor=1.0)])
