"""Scene 13 — Frequency layers. The ♫'s clocks are sorted into three layers
(``DRAWING.layers``), each with a switch in its colour and its speed range:
slow (|n| ≤ 3, indigo), middle (4–15, gold), fast (16–50, coral). With only
the slow layer on, the drawing is a broad wobbly shape in the right place
and size; the middle layer adds stems, beam and heads; the fast layer adds
crisp corners. Each change morphs the same rebuilt path
(``DRAWING.rebuild``). Then the slow switch goes off: the drawing collapses
into a small tangle round the centre — detail has nothing to sit on. The
payoff: a strip of the 60 biggest clock sizes (``DRAWING.energy_order``), the
first 20 lit green, and "≥ 99 % of the motion" (``DRAWING.keep_count``,
``keep_fraction``) out of 1024 clocks; the drawing rebuilt from just those 20
is shown, and "compression" names it. Finally, the boxed answer to the
central question — lock and average to find the clocks, add them back to
rebuild — over a sound, a square wave and the drawing.
"""

from manim_scenes.lesson_flow import *

D = pm.DRAWING
C = pm.CHORD
S = pm.SQUARE
BIG = Plane([-3.0, -0.3, 0], 2.75)
TS = np.linspace(0, 1, 1400)
LAYERS = (("slow", cfg.LOW, 1, D.low), ("middle", cfg.MIDDLE, D.low + 1, D.mid), ("fast", cfg.FAST, D.mid + 1, D.fast))


class Scene13Layers(Scene):
    def construct(self) -> None:
        play_scene(self)


def layer_path(on: dict) -> VGroup:
    clocks = [c for name, *_ in LAYERS if on[name] for c in D.layers[name]]
    zs = D.rebuild(clocks, TS) if clocks else np.full(len(TS), D.centre)
    return BIG.path(zs, cfg.SUM, 5, closed=True)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "13", "Frequency layers")
    on = {name: False for name, *_ in LAYERS}

    # --- 0. three layers, three switches --------------------------------------------------------------------------------
    switches = VGroup()
    for name, color, lo, hi in LAYERS:
        sw = Switch(name, color, on=False)
        speed = txt(f"speeds {lo}–{hi}", cfg.FONT["tiny"], cfg.MUTED).next_to(sw.label, RIGHT, buff=0.35)
        switches.add(VGroup(sw, speed))
    switches.arrange(DOWN, buff=0.55, aligned_edge=LEFT).move_to([3.6, 0.6, 0])
    ghost = BIG.path(D.outline, cfg.MUTED, 2.5, glow=False, opacity=0.18, closed=True)
    scene.play(FadeIn(ghost), LaggedStart(*[FadeIn(s, shift=LEFT * 0.15) for s in switches], lag_ratio=0.3), run_time=1.6)
    shape = None
    beat(scene, t, 1)

    # --- 1–3. switch on slow, middle, fast --------------------------------------------------------------------------------
    words = ("the broad shape", "stems, beam, heads", "crisp corners")
    tag = None
    for k, ((name, color, _, _), word, upto) in enumerate(zip(LAYERS, words, (2, 3, 4))):
        if k:
            beat(scene, t, k + 1)
        if tag is not None:
            scene.play(FadeOut(tag), run_time=0.25)
        on[name] = True
        new = layer_path(on)
        new_tag = txt(word, cfg.FONT["body"], color).move_to([3.6, -2.2, 0])
        anims = [switches[k][0].flip(True), Create(new) if shape is None else Transform(shape, new),
                 FadeIn(new_tag, shift=UP * 0.1)]
        shape = new if shape is None else shape
        play_in(scene, t, upto, *anims, run_time=1.4)
        tag = new_tag
    beat(scene, t, 4)

    # --- 4. slow off: the drawing collapses ------------------------------------------------------------------------------
    on["slow"] = False
    scene.play(FadeOut(tag), run_time=0.3)
    scene.play(switches[0][0].flip(False), Transform(shape, layer_path(on)), run_time=1.6)
    tangle = VGroup(txt("a small tangle", cfg.FONT["body"], cfg.MISS),
                    txt("detail needs the broad shape", cfg.FONT["small"], cfg.MUTED)).arrange(DOWN, buff=0.2)
    tangle.move_to([3.6, -2.2, 0])
    scene.play(FadeIn(tangle, shift=UP * 0.1), run_time=0.6)
    scene.wait(3.0)
    on["slow"] = True
    play_in(scene, t, 5, switches[0][0].flip(True), Transform(shape, layer_path(on)), FadeOut(tangle), run_time=1.4)

    # --- 5. the payoff: a few big clocks carry almost everything ------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(switches), run_time=0.4)
    top = D.energy_order[:60]
    biggest = max(abs(D.coefficients[n]) for n in top)
    base_y, x0, step = -2.3, 0.9, 0.095
    strip = VGroup()
    for k, n in enumerate(top):
        h = 2.7 * abs(D.coefficients[n]) / biggest
        strip.add(Rectangle(width=step * 0.7, height=max(h, 0.02), stroke_width=0,
                            fill_color=cfg.AVERAGE if k < D.keep_count else cfg.MUTED,
                            fill_opacity=0.95 if k < D.keep_count else 0.5).move_to([x0 + k * step, base_y + max(h, 0.02) / 2, 0]))
    floor = Line([x0 - 0.1, base_y, 0], [x0 + 60 * step + 0.1, base_y, 0], stroke_color=cfg.MUTED, stroke_width=2.5)
    total = VGroup(txt(fx(D.total_clocks), cfg.FONT["title"], cfg.SUM), txt("clocks in all", cfg.FONT["body"], cfg.MUTED)) \
        .arrange(RIGHT, buff=0.25, aligned_edge=DOWN).move_to([3.6, 2.5, 0])
    scene.play(FadeIn(total), Create(floor), LaggedStart(*[GrowFromEdge(b, DOWN) for b in strip], lag_ratio=0.02),
               run_time=1.6)
    sorted_note = note("sizes, biggest first").next_to(floor, DOWN, buff=0.2)
    kept = VGroup(txt(f"the biggest {fx(D.keep_count)}", cfg.FONT["body"], cfg.AVERAGE),
                  txt(f"≥ {fx(100 * D.keep_fraction)} % of the motion", cfg.FONT["body"], cfg.AVERAGE)) \
        .arrange(DOWN, buff=0.2).move_to([3.6, 1.25, 0])
    scene.play(FadeIn(sorted_note), FadeIn(kept, shift=UP * 0.1), run_time=0.7)
    twenty = [pm.Clock(n, abs(D.coefficients[n]), float(np.angle(D.coefficients[n]))) for n in D.energy_order[:D.keep_count]]
    scene.play(Transform(shape, BIG.path(D.rebuild(twenty, TS), cfg.AVERAGE, 5, closed=True)), run_time=1.6)
    scene.wait(1.2)
    squeeze = result_label("compression", cfg.AVERAGE, cfg.FONT["section"]).move_to([3.6, -0.0, 0])
    play_in(scene, t, 6, FadeIn(squeeze, shift=UP * 0.1), run_time=0.7)

    # --- 6. the answer to our question ------------------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.6)
    yes = txt("Yes.", cfg.FONT["hero"], cfg.GREEN).move_to([0, 2.6, 0])
    steps = VGroup(VGroup(txt("lock + average", cfg.FONT["section"], cfg.CAMERA), txt("→ find the hidden clocks", cfg.FONT["body"], cfg.WHITE))
                   .arrange(RIGHT, buff=0.3),
                   VGroup(txt("add them back", cfg.FONT["section"], cfg.GOLD), txt("→ rebuild the pattern", cfg.FONT["body"], cfg.WHITE))
                   .arrange(RIGHT, buff=0.3)).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to([0, 0.9, 0])
    box = glow_frame(steps, cfg.GREEN, buff=0.3)
    scene.play(FadeIn(yes, scale=1.1), run_time=0.7)
    scene.play(FadeIn(steps[0], shift=UP * 0.1), run_time=0.6)
    scene.play(FadeIn(steps[1], shift=UP * 0.1), Create(box), run_time=0.8)
    icons = VGroup()
    g1 = Graph([-6.0, -2.0, 0], x_unit=3.0, y_unit=0.7, x_range=(0, 1), arrows=False, x_label="")
    icons.add(g1.curve(C.wave, 0, 1, cfg.SUM, 4))
    g2 = Graph([-1.5, -2.0, 0], x_unit=3.0, y_unit=0.9, x_range=(0, 1), arrows=False, x_label="")
    icons.add(g2.curve(lambda s: S.partial(S.cases[-1], s), 0, 1, cfg.GOLD, 4, samples=1500))
    icons.add(Plane([4.6, -2.05, 0], 0.62).path(D.outline, cfg.SKY, 4, closed=True))
    names = VGroup(txt("a sound", cfg.FONT["small"], cfg.MUTED).move_to([-4.5, -3.4, 0]),
                   txt("a square", cfg.FONT["small"], cfg.MUTED).move_to([0.0, -3.4, 0]),
                   txt("a drawing", cfg.FONT["small"], cfg.MUTED).move_to([4.6, -3.4, 0]))
    scene.play(LaggedStart(*[AnimationGroup(Create(i), FadeIn(n)) for i, n in zip(icons, names)], lag_ratio=0.4), run_time=2.2)
    finish(scene, t, fill=lambda left: [Indicate(yes, color=cfg.GREEN, scale_factor=1.06)])
