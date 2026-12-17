"""Scene 04 — Clocks on clocks. Three clocks are placed tip to tail, one at a
time (``CHORD.clocks``): a big indigo 1× clock, a gold 3× clock a third as long
on its tip, a coral 5× clock a fifth as long on that. A legend names speed and
size in each clock's colour. The chain turns for a cycle; then a dashed
projector carries the last tip's height to a graph whose vertical unit equals
the clock radius, and two cycles of the white sum are traced — the opening
sound (``CHORD.wave``). Its three ingredients appear faintly beneath it. The
word "superposition" names the picture. Then two illustrative instruments on
the same 220 Hz note, one at a time, each with its wave, its harmonic bars
and its tone: a flute-like recipe (1×, 2×, 3× weak) and a clarinet-like one
(odd harmonics strong). The scene ends on the question: clocks → wave is
easy (green tick); wave → clocks? (red).
"""

from manim_scenes.lesson_flow import *

C = pm.CHORD
T = pm.TIMBRE
P = Plane([-4.55, 0.1, 0], 1.9)
WAVE = Graph([-1.6, 0.1, 0], x_unit=3.5, y_unit=P.unit, x_range=(0, 2.2), y_range=(-1.25, 1.25), x_label="t")
T0 = 0.06                     # a small start time, so the three arms fan out


class Scene04ClocksOnClocks(Scene):
    def construct(self) -> None:
        play_scene(self)


def instrument(name: str, recipe, y: float) -> SimpleNamespace:
    g = Graph([-3.4, y, 0], x_unit=3.25, y_unit=0.9, x_range=(0, 2.0), y_range=(-1.6, 1.6), x_label="", arrows=False)
    wave = g.curve(lambda s: T.wave(recipe, s), 0, 2.0, cfg.SUM, 5, samples=700)
    base = g.hline(0, cfg.MUTED, 2, 0.35, dashed=False)
    icon = speaker(cfg.SUM, 0.55).move_to([-4.3, y, 0])
    label = txt(name, cfg.FONT["section"], cfg.WHITE).next_to(icon, LEFT, buff=0.3)
    sizes = dict(recipe)
    bars = VGroup()
    for k, n in enumerate(range(1, 8)):
        h = 1.7 * sizes.get(n, 0.0)
        x = 3.75 + 0.52 * k
        bars.add(Rectangle(width=0.36, height=max(h, 0.02), stroke_width=0, fill_color=cfg.harmonic_color(n),
                           fill_opacity=0.9 if h else 0.25).move_to([x, y - 0.75 + max(h, 0.02) / 2, 0]))
    axis = Line([3.45, y - 0.75, 0], [7.2, y - 0.75, 0], stroke_color=cfg.MUTED, stroke_width=2.5)
    tags = VGroup(*[txt(str(n), 30, cfg.MUTED).move_to([3.75 + 0.52 * k, y - 1.05, 0]) for k, n in enumerate(range(1, 8))])
    return SimpleNamespace(g=g, wave=wave, base=base, icon=icon, label=label, bars=bars, axis=axis, tags=tags)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "04", "Clocks on clocks")
    clock = ValueTracker(T0)

    # --- 0. three clocks, tip to tail ------------------------------------------------------------------------------
    chain_ = ClockChain(P, C.clocks, clock.get_value, count=1, arm_width=0.09)
    chain_.alpha = 0.0
    chain_.refresh()
    scene.add(chain_)
    scene.play(chain_.fade_to(1.0), run_time=0.8)
    for count in (2, 3):
        scene.wait(1.4 if count == 2 else 1.0)
        ghost = chain_.copy()
        chain_.count = count
        chain_.refresh()
        tip_mark = Circle(radius=0.28, stroke_color=cfg.harmonic_color(C.harmonics[count - 1]), stroke_width=5)
        tip_mark.move_to(P.p(chain_.joints()[count - 1]))
        scene.play(Create(tip_mark), run_time=0.5)
        scene.play(FadeOut(tip_mark), run_time=0.4)
    play_in(scene, t, 1, Wait(), run_time=0.3)

    # --- 1. legend: speeds and sizes; one cycle --------------------------------------------------------------------
    beat(scene, t, 1)
    legend = VGroup()
    for n, a in zip(C.harmonics, C.sizes):
        row = VGroup(harmonic_tag(n, cfg.FONT["body"]), txt("size", cfg.FONT["small"], cfg.MUTED),
                     eq(size_tex(float(a)), cfg.FONT["body"], cfg.harmonic_color(n))).arrange(RIGHT, buff=0.22)
        legend.add(row)
    legend.arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([3.4, 1.4, 0])
    for row in legend:
        scene.play(FadeIn(row, shift=LEFT * 0.15), run_time=0.6)
        scene.wait(1.6)
    play_in(scene, t, 2, clock.animate(rate_func=linear).set_value(T0 + 1.0), run_time=4.8)
    clock.set_value(T0)

    # --- 2. the last tip's height: our sound --------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(legend), FadeIn(WAVE.axes), FadeIn(WAVE.names), run_time=0.6)
    clock.set_value(0.0)
    height = lambda s: C.wave(s)
    trace = WAVE.trace(height, clock.get_value, cfg.SUM, 6)
    proj = live(VMobject(), lambda: dashed_path(P.p(chain_.tip()), WAVE.p(clock.get_value(), float(height(clock.get_value()))),
                                                cfg.MUTED, 2.4, 0.7, count=18))
    head = live(VGroup(), lambda: glow_dot(WAVE.p(clock.get_value(), float(height(clock.get_value()))), cfg.SUM, 0.08))
    scene.add(trace, proj, head)
    scene.play(clock.animate(rate_func=linear).set_value(2.0), run_time=7.0)
    freeze(trace, proj, head, chain_)
    parts = VGroup(*[WAVE.curve(lambda s, k=k: C.part(k, s), 0, 2.0, cfg.harmonic_color(n), 3, glow=False, samples=700,
                                opacity=0.55) for k, n in enumerate(C.harmonics)])
    same = chip("= the opening sound", cfg.SUM, cfg.FONT["body"]).move_to([2.1, -2.75, 0])
    scene.play(FadeOut(proj), FadeIn(parts), run_time=0.9)
    scene.bring_to_front(trace)
    play_in(scene, t, 3, FadeIn(same, shift=UP * 0.1), run_time=0.7)

    # --- 3. name it: superposition ------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.6)
    word = result_label("superposition", cfg.SUM, cfg.FONT["hero"]).move_to([0, 0.9, 0])
    gloss = txt("waves add, point by point", cfg.FONT["section"], cfg.MUTED).next_to(word, DOWN, buff=0.4)
    scene.play(FadeIn(word, scale=1.05), run_time=0.9)
    scene.play(FadeIn(gloss, shift=UP * 0.1), run_time=0.7)
    pair = VGroup(txt("flute", cfg.FONT["section"], cfg.SKY), txt("vs", cfg.FONT["body"], cfg.MUTED),
                  txt("clarinet", cfg.FONT["section"], cfg.AMBER)).arrange(RIGHT, buff=0.45).move_to([0, -1.7, 0])
    play_in(scene, t, 4, FadeIn(pair, shift=UP * 0.1), run_time=0.8)

    # --- 4. same note, different recipes ---------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    pitch = chip(f"same note: {fx(T.f0)} Hz", cfg.SUM, cfg.FONT["body"]).move_to([0, 3.05, 0])
    illus = note("illustrative recipes").move_to([5.1, -3.45, 0])
    scene.play(FadeIn(pitch, shift=DOWN * 0.1), FadeIn(illus), run_time=0.6)
    for name, recipe, y, sound in (("flute", T.flute, 1.2, "flute"), ("clarinet", T.clarinet, -1.75, "clarinet")):
        ins = instrument(name, recipe, y)
        scene.play(FadeIn(ins.label), FadeIn(ins.icon), FadeIn(ins.base), FadeIn(ins.axis), FadeIn(ins.tags), run_time=0.5)
        play_tone(scene, sound)
        scene.play(Create(ins.wave), pulse(ins.icon), run_time=1.6, rate_func=linear)
        scene.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in ins.bars], lag_ratio=0.12), run_time=1.0)
        scene.wait(0.4)
    play_in(scene, t, 5, Wait(), run_time=0.3)

    # --- 5. easy forwards; backwards? ----------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.6)
    forward = VGroup(txt("clocks", cfg.FONT["title"], cfg.H3), txt("→", cfg.FONT["title"], cfg.MUTED),
                     txt("wave", cfg.FONT["title"], cfg.SUM), check_mark(0.38)).arrange(RIGHT, buff=0.4)
    backward = VGroup(txt("wave", cfg.FONT["title"], cfg.SUM), txt("→", cfg.FONT["title"], cfg.MUTED),
                      txt("clocks", cfg.FONT["title"], cfg.H3), txt("?", cfg.FONT["hero"], cfg.MISS)).arrange(RIGHT, buff=0.4)
    VGroup(forward, backward).arrange(DOWN, buff=0.8, aligned_edge=LEFT).move_to([0, 0.2, 0])
    easy = txt("easy", cfg.FONT["body"], cfg.GREEN).next_to(forward, RIGHT, buff=0.5)
    scene.play(FadeIn(forward, shift=RIGHT * 0.15), FadeIn(easy), run_time=0.9)
    scene.wait(1.6)
    scene.play(FadeIn(backward, shift=RIGHT * 0.15), run_time=0.9)
    finish(scene, t, fill=lambda s: [Indicate(backward[-1], color=cfg.MISS, scale_factor=1.15)])
