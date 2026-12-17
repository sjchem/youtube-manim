"""Scene 02 — Fourier's bold claim. A name card, "Joseph Fourier · 1807", sits
above a beveled metal bar whose left end glows hot; the glow spreads along the bar
(schematic). The claim follows on a graph: a white falling sawtooth
(``SAW.target``), jagged and repeating, and smooth waves (1×, 2×, 3×, …, sizes
1, ½, ⅓, …) blend in one by one. The running sum (``SAW.partial``)
closes in on the sawtooth. A red ring and "?" mark the sharp corner,
with the chip "Even Lagrange doubted it". Then a side-by-side recap, one
panel at a time: Taylor (last lesson) zooms on a single instant of a curve,
cyan; Fourier sweeps a bracket across one whole cycle, gold. The road map
closes the scene: clock → lock machine → square & Gibbs → drawings → heat,
pictures, particles.
"""

from manim_scenes.lesson_flow import *
from manim_scenes.thermal_mesh import metal_bar

S = pm.SAW
G = Graph([-5.6, -0.6, 0], x_unit=4.6, y_unit=1.05, x_range=(0, 2.4), y_range=(-1.7, 1.7), x_label="t")


class Scene02FourierClaim(Scene):
    def construct(self) -> None:
        play_scene(self)


def heat_bar(glow: ValueTracker) -> Stage:
    """A beveled bar whose hot left end spreads (schematic)."""
    stage = Stage(at=[0, -1.32, 0], yaw=-0.26, pitch=0.32, distance=35, presence=0)
    stage.add_body(metal_bar(lambda x: np.exp(-x / max(glow.get_value(), 1e-3)), cfg.STEEL, cfg.HOT))
    return stage


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "02", "Fourier's bold claim")

    # --- 0. Fourier, 1807, heat in metal --------------------------------------------------------------------------
    name = VGroup(txt("Joseph Fourier", cfg.FONT["hero"], cfg.WHITE), txt("1807", cfg.FONT["hero"], cfg.AMBER))
    name.arrange(RIGHT, buff=0.7).move_to([0, 1.7, 0])
    role = txt("studying how heat spreads through metal", cfg.FONT["section"], cfg.MUTED).next_to(name, DOWN, buff=0.4)
    glow = ValueTracker(0.02)
    bar = heat_bar(glow)
    schematic = note("schematic").move_to([0, -2.4, 0])
    scene.play(FadeIn(name, shift=DOWN * 0.15), run_time=0.9)
    scene.add(bar)
    scene.play(FadeIn(role), bar.fade(bar, 1.0), FadeIn(schematic), run_time=0.8)
    play_in(scene, t, 1, glow.animate.set_value(0.6), *bar.turn(yaw=-0.15, pitch=0.24), run_time=4.0)
    bar.clear_updaters()

    # --- 1. the claim: smooth waves add up to a jagged pattern ------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.6)
    target = G.curve(S.target, 0.002, 2.4, cfg.SUM, 5, samples=1400, glow=False)
    target.set_stroke(opacity=0.55)
    claim = txt("building a repeating pattern from smooth waves", cfg.FONT["body"], cfg.AMBER).move_to([0, 2.75, 0])
    fit_width(claim, 13.4)
    scene.play(FadeIn(G.axes), Create(target), FadeIn(claim, shift=DOWN * 0.1), run_time=1.4)
    count = ValueTracker(1)
    samples = np.linspace(0, 2.4, 1400)
    sums = np.array([S.partial(n, samples) for n in range(1, S.terms + 1)])

    def running_sum():
        terms = float(np.clip(count.get_value(), 1, S.terms)) - 1
        lower = min(int(terms), S.terms - 2)
        weight = smooth(terms - lower)
        return (1 - weight) * sums[lower] + weight * sums[lower + 1]

    running = live(VGroup(), lambda: G.curve(lambda _: running_sum(), 0, 2.4, cfg.SKY, 5.5, samples=len(samples)))
    readout_ = live(VGroup(), lambda: txt(f"{int(round(count.get_value()))} wave" + ("s" if round(count.get_value()) > 1 else ""),
                                          cfg.FONT["label"], cfg.SKY)
                    .move_to([5.6, 1.9, 0]))
    scene.add(running, readout_)
    scene.play(FadeIn(running), FadeIn(readout_), run_time=0.6)
    play_in(scene, t, 2, count.animate(rate_func=linear).set_value(S.terms), run_time=5.0)
    freeze(running, readout_)

    # --- 2. the doubt: a sharp corner from smooth waves? -------------------------------------------------------------
    beat(scene, t, 2)
    corner = G.p(1.0, S.target(0.999))
    ring = Circle(radius=0.55, stroke_color=cfg.MISS, stroke_width=6).move_to(G.p(1.0, 0))
    doubt = chip("Even Lagrange doubted it", cfg.MISS, cfg.FONT["body"]).move_to([3.1, -2.95, 0])
    mark = txt("?", cfg.FONT["hero"], cfg.MISS).next_to(ring, RIGHT, buff=0.15)
    scene.play(Create(ring), FadeIn(mark, scale=1.3), run_time=0.9)
    scene.play(FadeIn(doubt, shift=UP * 0.1), run_time=0.7)
    play_in(scene, t, 3, Indicate(ring, color=cfg.MISS, scale_factor=1.15), run_time=1.2)

    # --- 3. Taylor: one instant; Fourier: one whole cycle -----------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.6)
    curve_g = Graph([-6.9, -0.5, 0], x_unit=3.0, y_unit=1.45, x_range=(0, 2), y_range=(-1.4, 1.4), x_label="t",
                    arrows=True)
    wiggle = lambda s: 0.9 * np.sin(pm.TAU * s) + 0.3 * np.sin(3 * pm.TAU * s + 0.6)
    left_curve = curve_g.curve(wiggle, 0, 2, cfg.SUM, 5, samples=500)
    instant = 0.35
    dot = glow_dot(curve_g.p(instant, wiggle(instant)), cfg.CYAN, 0.1)
    lens = Circle(radius=0.7, stroke_color=cfg.CYAN, stroke_width=5).move_to(curve_g.p(instant, wiggle(instant)))
    t_name = VGroup(txt("Taylor", cfg.FONT["section"], cfg.CYAN), txt("one instant", cfg.FONT["body"], cfg.CYAN))
    t_name.arrange(DOWN, buff=0.15).move_to([-3.9, 2.6, 0])
    scene.play(FadeIn(curve_g.axes), Create(left_curve), run_time=1.2)
    scene.play(FadeIn(dot, scale=1.6), Create(lens), FadeIn(t_name, shift=DOWN * 0.1), run_time=1.0)
    scene.wait(1.6)
    right_g = Graph([0.9, -0.5, 0], x_unit=3.0, y_unit=1.45, x_range=(0, 2), y_range=(-1.4, 1.4), x_label="t",
                    arrows=True)
    right_curve = right_g.curve(wiggle, 0, 2, cfg.SUM, 5, samples=500)
    sweep = ValueTracker(0.0)
    bracket = live(VGroup(), lambda: VGroup(
        Rectangle(width=max(sweep.get_value(), 0.01) * right_g.xu, height=3.7, stroke_width=0, fill_color=cfg.AMBER,
                  fill_opacity=0.14).move_to(right_g.p(sweep.get_value() / 2, 0)),
        Line(right_g.p(sweep.get_value(), -1.3), right_g.p(sweep.get_value(), 1.3), stroke_color=cfg.AMBER,
             stroke_width=5)))
    f_name = VGroup(txt("Fourier", cfg.FONT["section"], cfg.AMBER), txt("one whole cycle", cfg.FONT["body"], cfg.AMBER))
    f_name.arrange(DOWN, buff=0.15).move_to([3.9, 2.6, 0])
    scene.play(FadeIn(right_g.axes), Create(right_curve), run_time=1.0)
    scene.add(bracket)
    scene.play(FadeIn(f_name, shift=DOWN * 0.1), run_time=0.6)
    play_in(scene, t, 4, sweep.animate.set_value(1.0), run_time=2.4)
    freeze(bracket)

    # --- 4. the road map ------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.6)
    steps = [("a clock", cfg.H1), ("the lock machine", cfg.CAMERA), ("square waves", cfg.H3),
             ("drawings", cfg.SUM), ("heat · pictures · particles", cfg.H5)]
    road = VGroup(*[chip(name_, color, cfg.FONT["section"]) for name_, color in steps]).arrange(DOWN, buff=0.42)
    road.move_to([0, 0.0, 0])
    arrows = VGroup(*[Arrow(a.get_bottom(), b.get_top(), buff=0.04, stroke_color=cfg.MUTED, stroke_width=4,
                            max_tip_length_to_length_ratio=0.5) for a, b in zip(road, road[1:])])
    for k, item in enumerate(road):
        scene.play(FadeIn(item, shift=RIGHT * 0.15), *([GrowArrow(arrows[k - 1])] if k else []), run_time=0.75)
        scene.wait(0.9)
    finish(scene, t, fill=lambda s: [Indicate(road[0], color=cfg.H1, scale_factor=1.06)])
