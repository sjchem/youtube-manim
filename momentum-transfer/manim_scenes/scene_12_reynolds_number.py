"""Scene 12 — The Reynolds number. A race between two clocks on one pipe
section: a gold dot travels one diameter along the centre line (a teal brace
marks D; "travel one diameter: D/U") while periwinkle bands of momentum
creep in from both walls toward the centre ("spread across: D²/ν"); the
travel clock finishes long before the spread clock (marked "not to scale").
The Reynolds number is shown as spreading time divided by travel time,
with ρUD/μ as the usual engineering formula. Then a log-time chart: for the process
pipe (``momentum_models.PIPE``) a periwinkle spread bar to 100 s and a gold
travel bar to 0.2 s, giving Re = 500 (laminar); below it water at 1 m/s
(``WATER_PIPE``): 10 000 s (nearly 3 h) against 0.1 s, Re = 100 000
(turbulent). Last, a logarithmic Re number line with
cyan laminar (< 2300), gold transition and purple turbulent (> 4000) bands,
both pipes marked on it, and a note that the limits are approximate.
"""

from manim_scenes.lesson_flow import *

P, W = pm.PIPE, pm.WATER_PIPE
SEC = PipeView([-1.6, 0.35, 0], 9.0, 1.25)
LOG0, DEC, X0 = -2.0, 1.43, -3.7          # log-time chart: log10(seconds) of the left edge, units per decade, left x
RE_LINE = dict(lo=2.0, hi=6.0, left=-5.6, right=5.6, y=0.3)


class Scene12ReynoldsNumber(Scene):
    def construct(self) -> None:
        play_scene(self)


def xt(seconds: float) -> float:
    return X0 + (np.log10(seconds) - LOG0) * DEC


def xr(re: float) -> float:
    lo, hi, left, right = RE_LINE["lo"], RE_LINE["hi"], RE_LINE["left"], RE_LINE["right"]
    return left + (np.log10(re) - lo) / (hi - lo) * (right - left)


def time_bar(seconds: float, y: float, color: str, words: str, value_tex: str) -> VGroup:
    bar = hbar(xt(seconds) - X0, color, height=0.36).move_to([X0, y, 0], aligned_edge=LEFT)
    name = txt(words, cfg.FONT["small"], color).next_to(bar, LEFT, buff=0.25)
    value = eq(value_tex, cfg.FONT["body"], color).next_to(bar, RIGHT, buff=0.2)
    return VGroup(bar, name, value)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "12", "The Reynolds number")

    # --- 0. two clocks ---------------------------------------------------------------------------------------------------------------------
    scene.play(FadeIn(SEC.body(cfg.WATER_FILL)), run_time=0.7)
    d_screen = 2 * SEC.half
    a, b = 0.12, 0.12 + d_screen / SEC.length
    brace = BraceBetweenPoints(SEC.p(a, -1) + DOWN * 0.22, SEC.p(b, -1) + DOWN * 0.22, DOWN, color=cfg.GEOM)
    d_tag = eq("D", cfg.FONT["body"], cfg.GEOM).next_to(brace, DOWN, buff=0.08)
    travel = Knob(0.0)
    spread = Knob(0.0)
    holder = VMobject()
    scene.add(holder)
    dot = live(VGroup(), lambda: glow_dot(SEC.p(a + (b - a) * travel(), 0), cfg.VEL, 0.13, 2.0))

    def bands():
        h = SEC.half * spread()
        g = VGroup()
        for sign in (1, -1):
            edge = SEC.c[1] + sign * SEC.half
            g.add(Rectangle(width=SEC.length, height=max(h, 0.01), stroke_width=0, fill_color=cfg.VISC,
                            fill_opacity=0.35).move_to([SEC.c[0], edge - sign * h / 2, 0]))
        return g
    soak = live(VGroup(), bands)
    scene.play(GrowFromCenter(brace), FadeIn(d_tag), run_time=0.6)
    scene.add(soak, dot)
    labels = VGroup(
        VGroup(txt("travel one diameter", cfg.FONT["body"], cfg.VEL), eq(r"\frac{D}{U}", cfg.FONT["section"], cfg.VEL)),
        VGroup(txt("spread across", cfg.FONT["body"], cfg.VISC), eq(r"\frac{D^2}{\nu}", cfg.FONT["section"], cfg.VISC)),
    )
    for lab in labels:
        lab.arrange(DOWN, buff=0.15)
    labels.arrange(DOWN, buff=0.6).move_to([5.0, 0.35, 0])
    scene.play(FadeIn(labels[0], shift=LEFT * 0.1), run_time=0.5)
    scene.play(travel.to(holder, 1.0, rate_func=linear), run_time=1.4)
    scene.play(FadeIn(labels[1], shift=LEFT * 0.1), run_time=0.5)
    scene.play(spread.to(holder, 1.0, rate_func=linear), run_time=6.0)
    note = txt("not to scale", cfg.FONT["tiny"], cfg.MUTED).move_to([-1.6, -2.2, 0])
    play_in(scene, t, 1, FadeIn(note), run_time=0.5)

    # --- 1. their ratio: the Reynolds number ----------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    for mob in (dot, soak):
        mob.clear_updaters()
    clear(scene, run_time=0.6)
    clocks = VGroup(txt("Spreading time", cfg.FONT["section"], cfg.VISC),
                    Line(LEFT * 1.85, RIGHT * 1.85, stroke_color=cfg.MUTED, stroke_width=4),
                    txt("Travel time", cfg.FONT["section"], cfg.VEL)).arrange(DOWN, buff=0.23)
    ratio = VGroup(txt("Reynolds number", cfg.FONT["section"], cfg.RE),
                   txt("=", cfg.FONT["section"], cfg.WHITE), clocks).arrange(RIGHT, buff=0.5).move_to([0, 1.15, 0])
    scene.play(FadeIn(ratio, shift=UP * 0.1), run_time=0.9)
    scene.wait(2.0)
    formula = boxed(eq(r"\mathrm{Re}=\frac{\rho U D}{\mu}", cfg.FONT["section"], cfg.RE), cfg.RE)
    formula.move_to([0, -1.15, 0])
    play_in(scene, t, 2, FadeIn(formula, shift=UP * 0.1), run_time=0.8)

    # --- 2. the process pipe: 100 s vs 0.2 s → Re 500 --------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.6)
    axis = VGroup(Line([X0, -3.0, 0], [xt(1e5) + 0.2, -3.0, 0], stroke_color=cfg.MUTED, stroke_width=3))
    for k in range(-1, 5):
        x = xt(10.0 ** k)
        axis.add(Line([x, -3.08, 0], [x, -2.92, 0], stroke_color=cfg.MUTED, stroke_width=3))
        if k == 3:
            continue
        axis.add(txt(grouped(10.0 ** k).replace(r"\,", " ") if k >= 0 else fx(0.1, 1), cfg.FONT["small"], cfg.MUTED)
                 .next_to([x, -3.08, 0], DOWN, buff=0.12))
    scale_note = txt("seconds, log scale", cfg.FONT["small"], cfg.MUTED).next_to(axis[0], UP, buff=0.12).align_to(axis[0], LEFT)
    scene.play(FadeIn(axis), FadeIn(scale_note), run_time=0.6)

    def block(pipe, y, head, verdict, color):
        header = VGroup(txt(head, cfg.FONT["body"], cfg.WHITE)).move_to([-6.9, y, 0], aligned_edge=LEFT)
        spread_bar = time_bar(pipe.diffusion_time, y - 0.7, cfg.VISC, "spread",
                              rf"{grouped(pipe.diffusion_time)}\ \mathrm{{s}}")
        travel_bar = time_bar(pipe.travel_time, y - 1.5, cfg.VEL, "travel", rf"{fx(pipe.travel_time, 1)}\ \mathrm{{s}}")
        result = chip(f"Re = {fx(pipe.reynolds) if pipe.reynolds < 1e4 else grouped(pipe.reynolds).replace(chr(92) + ',', ',')}"
                      f": {verdict}", color, cfg.FONT["body"]).move_to([-3.5, y, 0], aligned_edge=LEFT)
        return header, spread_bar, travel_bar, result

    top = block(P, 2.5, "process pipe", "laminar", regime_color(P.reynolds))
    scene.play(FadeIn(top[0]), run_time=0.4)
    for bar in top[1:3]:
        scene.play(GrowFromEdge(bar[0], LEFT), FadeIn(bar[1]), run_time=0.9)
        scene.play(FadeIn(bar[2]), run_time=0.4)
    scene.wait(1.0)
    play_in(scene, t, 3, FadeIn(top[3], scale=1.05), run_time=0.8)

    # --- 3. water at 1 m/s: 10 000 s vs 0.1 s → Re 100 000 -------------------------------------------------------------------------------
    beat(scene, t, 3)
    low = block(W, -0.1, "water, 1 m/s", "turbulent", regime_color(W.reynolds))
    scene.play(FadeIn(low[0]), run_time=0.4)
    scene.play(GrowFromEdge(low[1][0], LEFT), FadeIn(low[1][1]), run_time=1.4)
    hours = txt(f"nearly {fx(np.ceil(W.diffusion_time / 3600))} h", cfg.FONT["small"], cfg.VISC)
    hours.next_to(low[1][2], DOWN, buff=0.28)
    scene.play(FadeIn(low[1][2]), FadeIn(hours), run_time=0.5)
    scene.wait(1.4)
    scene.play(GrowFromEdge(low[2][0], LEFT), FadeIn(low[2][1]), run_time=0.8)
    scene.play(FadeIn(low[2][2]), run_time=0.4)
    scene.wait(1.6)
    play_in(scene, t, 4, FadeIn(low[3], scale=1.05), run_time=0.8)

    # --- 4. the regimes on a Re line --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.6)
    y = RE_LINE["y"]
    bands = VGroup()
    for lo, hi, color, name in ((10 ** RE_LINE["lo"], pm.LAMINAR_LIMIT, regime_color(pm.LAMINAR_LIMIT / 2), "laminar"),
                                (pm.LAMINAR_LIMIT, pm.TURBULENT_LIMIT, regime_color(3000), "transition"),
                                (pm.TURBULENT_LIMIT, 10 ** RE_LINE["hi"], regime_color(1e5), "turbulent")):
        rect = Rectangle(width=xr(hi) - xr(lo), height=0.7, stroke_width=0, fill_color=color, fill_opacity=0.7)
        rect.move_to([(xr(lo) + xr(hi)) / 2, y, 0])
        label = txt(name, cfg.FONT["body"], color).next_to(rect, UP, buff=0.2)
        bands.add(VGroup(rect, label))
    bands[1][1].shift(UP * 0.5)
    limits = VGroup(*[txt(grouped(v).replace(r"\,", ","), cfg.FONT["body"], cfg.WHITE).next_to([xr(v), y - 0.35, 0], DOWN,
                                                                                                  buff=0.15)
                      for v in (pm.LAMINAR_LIMIT, pm.TURBULENT_LIMIT)])
    limits[0].shift(LEFT * 0.6)
    limits[1].shift(RIGHT * 0.6)
    scene.play(LaggedStart(*[FadeIn(b_, shift=UP * 0.1) for b_ in bands], lag_ratio=0.3), run_time=1.4)
    scene.play(FadeIn(limits), run_time=0.6)
    pins = VGroup()
    for pipe, name in ((P, "process pipe"), (W, "water")):
        x = xr(pipe.reynolds)
        pin = VGroup(Triangle(fill_color=cfg.WHITE, fill_opacity=1, stroke_width=0).scale(0.14).rotate(PI)
                     .move_to([x, y - 0.55, 0]),
                     txt(name, cfg.FONT["body"], cfg.WHITE).move_to([x, y - 1.75, 0]),
                     txt(fx(pipe.reynolds) if pipe.reynolds < 1e4 else grouped(pipe.reynolds).replace(r"\,", ","),
                         cfg.FONT["body"], cfg.RE).move_to([x, y - 2.35, 0]))
        pins.add(pin)
    probe = Knob(RE_LINE["lo"])
    sweep = live(VGroup(), lambda: glow_dot([xr(10 ** probe()), y, 0], regime_color(10 ** probe()), 0.15, 2.2))
    scene.add(sweep)
    scene.play(probe.to(holder, RE_LINE["hi"], rate_func=smooth), run_time=4.0)
    sweep.clear_updaters()
    scene.play(FadeOut(sweep), run_time=0.4)
    for pin in pins:
        scene.play(FadeIn(pin, shift=UP * 0.15), run_time=0.7)
        scene.wait(0.6)
    caveat = txt("limits are approximate: disturbances matter", cfg.FONT["small"], cfg.MUTED).move_to([0, -3.1, 0])
    scene.play(FadeIn(caveat), run_time=0.6)
    finish(scene, t, fill=lambda s_: [Indicate(bands[1][1], color=regime_color(3000), scale_factor=1.06)])
