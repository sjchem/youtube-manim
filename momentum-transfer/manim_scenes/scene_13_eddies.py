"""Scene 13 — Eddies carry momentum. A pipe in section full of turbulent
flow: purple swirls drift downstream while they wander across the pipe,
and white tracer dots jitter as they stream along ("eddies: giant
molecules", schematic). The swirls fade and the laminar parabola appears in
gold; "Pointier or flatter?" and a countdown. The answer is a live morph:
the profile flattens into the schematic turbulent mean profile (the 1/7-power
law, ``momentum_models.SEVENTH``). Two bars on the right compare average /
peak: laminar 50 %, turbulent 82 %. Last, the
near-wall layer is highlighted: across the same thin layer a purple line shows
the turbulent speed rising far more than the cyan laminar one (a steeper
gradient), and a chain of chips reads thinner wall layer →
steeper gradient → larger wall stress → larger pressure drop.
"""

from manim_scenes.lesson_flow import *

S7 = pm.SEVENTH
V = PipeView([-2.0, 0.55, 0], 9.4, 1.7)
XF, REACH = 0.22, 4.2
PANEL = 5.2


class Scene13Eddies(Scene):
    def construct(self) -> None:
        play_scene(self)


def eddies(clock: Knob, n: int = 9) -> VGroup:
    rng = np.random.default_rng(pm.DYE.seed + 13)
    x0 = rng.uniform(0, 1, n)
    y0 = rng.uniform(-0.55, 0.55, n)
    phase = rng.uniform(0, TAU, n)
    size = rng.uniform(0.28, 0.5, n)
    turn = rng.choice([-1, 1], n)

    def build():
        tt = clock()
        g = VGroup()
        for k in range(n):
            xf = (x0[k] + 0.06 * tt) % 1.0
            s = y0[k] + 0.32 * np.sin(0.9 * tt + phase[k])
            fade = min(1.0, 8 * xf, 8 * (1 - xf))
            sw = swirl(V.p(xf, s), size[k], cfg.EDDY, clockwise=turn[k] < 0, width=5)
            sw.rotate(-turn[k] * 2.2 * tt, about_point=V.p(xf, s))
            for part in sw.family_members_with_points():
                part.set_stroke(opacity=fade * 0.9).set_fill(opacity=fade if part.get_fill_opacity() > 0 else 0)
            g.add(sw)
        return g
    return live(VGroup(), build)


def jitter_dots(clock: Knob, n: int = 70) -> VGroup:
    rng = np.random.default_rng(pm.DYE.seed + 31)
    x0, s0 = rng.uniform(0, 1, n), rng.uniform(-0.9, 0.9, n)
    ph = rng.uniform(0, TAU, (n, 2))
    dots = VGroup(*[Dot(radius=0.045, color=cfg.WHITE, fill_opacity=0.8) for _ in range(n)])

    def place(group):
        tt = clock()
        xf = (x0 + 0.08 * tt * (0.75 + 0.25 * np.cos(ph[:, 0]))) % 1.0
        s = np.clip(s0 + 0.18 * np.sin(1.7 * tt + ph[:, 1]), -0.95, 0.95)
        for k, d in enumerate(group):
            d.move_to(V.p(xf[k], s[k]))
    place(dots)
    dots.add_updater(place)
    return dots


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "13", "Eddies carry momentum")
    clock = Knob(0.0)
    holder = VMobject()
    drive(holder, clock, 1.0)
    scene.add(holder)

    # --- 0. eddies: giant molecules ---------------------------------------------------------------------------------------------------
    scene.play(FadeIn(V.body()), run_time=0.6)
    dots = jitter_dots(clock)
    swirls = eddies(clock)
    scene.add(dots, swirls)
    scene.wait(2.0)
    giant = VGroup(txt("eddies:", cfg.FONT["section"], cfg.EDDY), txt("giant molecules", cfg.FONT["section"], cfg.EDDY))
    giant.arrange(DOWN, buff=0.15).move_to([PANEL, 1.1, 0])
    scene.play(FadeIn(giant, shift=LEFT * 0.1), run_time=0.7)
    carry = txt("lumps of fluid carry momentum across", cfg.FONT["body"], cfg.WHITE).move_to([-2.0, -2.0, 0])
    fit_width(carry, 9.0)
    note = txt("schematic", cfg.FONT["tiny"], cfg.MUTED).move_to([PANEL, -3.3, 0])
    scene.wait(1.6)
    play_in(scene, t, 1, FadeIn(carry, shift=UP * 0.1), FadeIn(note), run_time=0.8)

    # --- 1. predict: pointier or flatter? ----------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    swirls.clear_updaters()
    dots.clear_updaters()
    scene.play(FadeOut(swirls), FadeOut(dots), FadeOut(giant), FadeOut(carry), run_time=0.6)
    mix = Knob(0.0)
    frac = lambda s: (1 - mix()) * parabola(s) + mix() * seventh(s)
    lam_ghost = V.profile(parabola, REACH, XF, 13, edge=0.97)[2].copy().set_stroke(cfg.RE, width=3, opacity=0.6)
    still = V.profile(parabola, REACH, XF, 13, edge=0.97)
    scene.play(FadeIn(still), run_time=0.6)
    prof = live(VGroup(), lambda: V.profile(frac, REACH, XF, 13, edge=0.97))
    scene.remove(still)
    scene.add(prof)
    name = txt("laminar: parabola", cfg.FONT["body"], cfg.RE).move_to([PANEL, 2.2, 0])
    scene.play(FadeIn(name), run_time=0.5)
    ask = VGroup(txt("pointier", cfg.FONT["section"], cfg.ANCHOR), txt("or flatter?", cfg.FONT["section"], cfg.ANCHOR))
    ask.arrange(DOWN, buff=0.15).move_to([PANEL, 0.5, 0])
    scene.play(FadeIn(ask, shift=UP * 0.1), run_time=0.6)
    countdown(scene, [PANEL, -1.2, 0], 3)
    play_in(scene, t, 2, Wait(), run_time=0.5)

    # --- 2. flatter: 82 % vs 50 % ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.add(lam_ghost)
    scene.play(FadeOut(ask), mix.to(holder, 1.0), run_time=2.0)
    flat = txt("turbulent: flatter", cfg.FONT["body"], cfg.EDDY).move_to([PANEL, 2.2, 0])
    scene.play(fade_through(name, flat), run_time=0.7)
    scene.remove(name)
    bar_h = 2.6
    bars = VGroup()
    for k, (pct, color, label) in enumerate(((pm.LAMINAR_MEAN_PERCENT, cfg.RE, "laminar"),
                                             (S7.percent, cfg.EDDY, "turbulent"))):
        x = PANEL - 1.15 + 2.3 * k
        bar = vbar(bar_h * pct / 100, color, width=0.9).move_to([x, -1.9, 0], aligned_edge=DOWN)
        value = txt(f"{fx(pct)} %", cfg.FONT["section"], color).next_to(bar, UP, buff=0.15)
        lab = txt(label, cfg.FONT["small"], color).next_to([x, -1.9, 0], DOWN, buff=0.15)
        bars.add(VGroup(bar, value, lab))
    head = txt("average / peak", cfg.FONT["body"], cfg.WHITE).move_to([PANEL, 1.4, 0])
    scene.play(FadeIn(head), run_time=0.4)
    for b in bars:
        scene.play(GrowFromEdge(b[0], DOWN), FadeIn(b[1:]), run_time=0.8)
    play_in(scene, t, 3, Wait(), run_time=0.5)

    # --- 3. a thinner wall layer: a steeper gradient ----------------------------------------------------------------------------------------
    beat(scene, t, 3)
    prof.clear_updaters()
    scene.play(FadeOut(bars), FadeOut(head), FadeOut(flat), prof[1].animate.set_opacity(0.25), run_time=0.5)
    layer = Rectangle(width=V.length, height=0.2 * V.half, stroke_width=0, fill_color=cfg.FLUX, fill_opacity=0.25)
    layer.move_to(V.p(0.5, -0.9))
    edge_s = -0.8
    gains = VGroup()
    for f, color in ((parabola, cfg.RE), (seventh, cfg.EDDY)):
        a = V.p(XF, edge_s) + DOWN * 0.0
        gains.add(Line(a, V.tip(XF, edge_s, f, REACH), stroke_color=color, stroke_width=9))
    gains[0].shift(DOWN * 0.07)
    gains[1].shift(UP * 0.07)
    scene.play(FadeIn(layer), run_time=0.5)
    scene.play(Create(gains[0]), run_time=0.6)
    scene.play(Create(gains[1]), run_time=0.6)
    same = txt("speed gained across the same thin layer", cfg.FONT["small"], cfg.WHITE).move_to([-2.0, -1.75, 0])
    scene.play(FadeIn(same, shift=UP * 0.1), run_time=0.5)
    chain = VGroup(*[txt(w, cfg.FONT["body"], c) for w, c in (("thinner wall layer", cfg.FLUX),
                                                             ("steeper gradient", cfg.GEOM),
                                                             ("larger wall stress", cfg.FLUX),
                                                             ("larger pressure drop", cfg.PRESSURE))])
    chain.arrange(DOWN, buff=0.42)
    fit_width(chain, 4.6)
    chain.move_to([PANEL, 0.4, 0])
    links = VGroup(*[Arrow(chain[k].get_bottom(), chain[k + 1].get_top(), buff=0.06, stroke_color=cfg.MUTED,
                           stroke_width=3, max_tip_length_to_length_ratio=0.35) for k in range(3)])
    for k, item in enumerate(chain):
        anims = [FadeIn(item, shift=DOWN * 0.1)] + ([GrowArrow(links[k - 1])] if k else [])
        scene.play(*anims, run_time=0.6)
        scene.wait(0.9)
    finish(scene, t, fill=lambda s: [Indicate(chain[3], color=cfg.PRESSURE, scale_factor=1.05)])
