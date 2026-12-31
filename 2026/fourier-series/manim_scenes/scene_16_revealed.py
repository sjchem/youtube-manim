"""Scene 16 — The hidden clocks revealed. The tangled white wave of the
opening (``CHORD.wave``, two cycles) on a projected 3D stage, seen face on.
A teal X-ray beam sweeps across it; the stage turns sideways and three layers
appear one behind the other — the 1× (indigo), 3× (gold) and 5× (coral)
waves (``CHORD.part``) — with tags giving speed and size. Each layer lights
up in turn while its tone plays and a matching spectrum bar grows on the
right (``CHORD.b``: 1, 1/3, 1/5). The layers slide forward into the white
wave as the stage turns face on again, and the mixed sound plays. Then the
synthesis, one row at a time (``SYNTHESIS``): a clock makes a sine wave;
lock and average finds each clock; adding clocks rebuilds the pattern; odd
sizes build a square (Gibbs ≈ 9 %); slow clocks give shape, fast clocks
detail. Two views of the same sound — the wave (time) and its bars
(frequency) — with "complexity" and "simple clocks working together" beneath
and the closing line in gold. Next time: patterns that never repeat → the
Fourier transform; then the subscribe card.
"""

from manim_scenes.lesson_flow import *
from manim_scenes.stage3d import Curve, Segment, Stage

C = pm.CHORD
L = 9.0                      # world length of two cycles
K = L / 2                    # world units per cycle
A = 1.35                     # world height per unit of the wave
DEPTH = 2.4                  # spacing of the layers behind the wave
XS = np.linspace(0, 2, 700)


class Scene16Revealed(Scene):
    def construct(self) -> None:
        play_scene(self)


def bar_for(index: int, base=np.array([3.4, -2.0, 0.0]), scale: float = 3.4) -> SimpleNamespace:
    n = C.harmonics[index]
    size = C.b(n)
    h = scale * size
    x = base[0] + 1.25 * index
    bar = Rectangle(width=0.75, height=h, stroke_width=0, fill_color=cfg.harmonic_color(n), fill_opacity=0.92)
    bar.move_to([x, base[1] + h / 2, 0])
    value = eq(size_tex(size), cfg.FONT["section"], cfg.harmonic_color(n))
    value.next_to(bar, UP, buff=0.18)
    name = txt(f"{n}×", cfg.FONT["small"], cfg.harmonic_color(n)).move_to([x, base[1] - 0.35, 0])
    return SimpleNamespace(bar=bar, value=value, name=name)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "16", "The hidden clocks revealed")

    # --- 0. the tangled wave ------------------------------------------------------------------------------------------
    stage = Stage(at=[0, -0.1, 0], zoom=1.15, yaw=0.0, pitch=0.0, distance=30)
    merge = ValueTracker(0.0)
    axis = Segment(np.array([-L / 2 - 0.3, 0, 0]), np.array([L / 2 + 0.4, 0, 0]), cfg.MUTED, 3, 0.6)
    sound = Curve(np.column_stack([K * XS - L / 2, A * C.wave(XS), np.zeros_like(XS)]), cfg.SUM, width=5)
    layers = []
    for k, n in enumerate(C.harmonics):
        z = -DEPTH * (k + 1)
        layer = Curve(lambda k=k, z=z: np.column_stack([K * XS - L / 2, A * C.part(k, XS),
                                                        np.full_like(XS, z * (1 - merge.get_value()))]),
                      cfg.harmonic_color(n), width=4.5)
        base = Segment(np.array([-L / 2, 0, z]), np.array([L / 2, 0, z]), cfg.harmonic_color(n), 2, 0.35)
        layer.presence = base.presence = 0.0
        layers.append((layer, base))
    stage.add_body(axis, sound, *[x for pair in layers for x in pair])
    show(scene, stage, 1.0)
    play_in(scene, t, 1, *stage.turn(yaw=0.08, pitch=0.05), run_time=2.0)

    # --- 1. a frequency X-ray: three layers -------------------------------------------------------------------------------
    beat(scene, t, 1)
    scan = ValueTracker(-L / 2 - 0.3)
    beam = Curve(lambda: np.array([[scan.get_value(), -1.9, 1.0], [scan.get_value(), 1.9, 1.0],
                                   [scan.get_value(), 1.9, -DEPTH * 3.6], [scan.get_value(), -1.9, -DEPTH * 3.6],
                                   [scan.get_value(), -1.9, 1.0]]),
                 cfg.CAMERA, width=3, fill=cfg.CAMERA, fill_opacity=0.16)
    stage.add_body(beam)
    xray = chip("frequency X-ray", cfg.CAMERA, cfg.FONT["small"]).move_to([0, 3.0, 0])
    scene.play(FadeIn(xray), scan.animate(rate_func=linear).set_value(L / 2 + 0.4), *stage.turn(yaw=0.0, pitch=0.0),
               run_time=3.0)
    stage.drop(beam)
    scene.play(*stage.turn(yaw=0.25, pitch=0.9), stage.zoom_to(0.72), stage.glide([-2.5, -2.2, 0]),
               *[stage.fade(x, 1.0) for pair in layers for x in pair], run_time=3.0)
    behind = txt("one behind the other", cfg.FONT["body"], cfg.MUTED).move_to([3.6, 2.4, 0])
    play_in(scene, t, 2, FadeIn(behind), FadeOut(xray), run_time=0.6)

    # --- 2. listen to each layer --------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(behind), run_time=0.3)
    bars = []
    caption_ = None
    for k, n in enumerate(C.harmonics):
        caption_new = VGroup(harmonic_tag(n, cfg.FONT["section"]), txt("size", cfg.FONT["body"], cfg.MUTED),
                             eq(size_tex(C.b(n)), cfg.FONT["section"], cfg.harmonic_color(n))).arrange(RIGHT, buff=0.25)
        caption_new.move_to([-2.3, 2.85, 0])
        others = [stage.fade(layers[j][0], 0.25 if j != k else 1.0) for j in range(len(layers))]
        b = bar_for(k)
        bars.append(b)
        if caption_ is not None:
            scene.play(FadeOut(caption_), run_time=0.25)
        play_tone(scene, f"tone_{n}")
        scene.play(FadeIn(caption_new, shift=DOWN * 0.1), *others, GrowFromEdge(b.bar, DOWN), FadeIn(b.value), FadeIn(b.name),
                   run_time=0.9)
        caption_ = caption_new
        scene.wait(2.05)
    spectrum = txt("the spectrum", cfg.FONT["small"], cfg.MUTED).move_to([4.65, -2.9, 0])
    play_in(scene, t, 3, FadeIn(spectrum), FadeOut(caption_), *[stage.fade(pair[0], 1.0) for pair in layers], run_time=0.6)

    # --- 3. back together: the sound returns -----------------------------------------------------------------------------
    beat(scene, t, 3)
    play_tone(scene, "mix")
    scene.play(merge.animate.set_value(1.0), *stage.turn(yaw=0.0, pitch=0.0), stage.zoom_to(0.9), stage.glide([-2.4, -0.2, 0]),
               *[stage.fade(pair[1], 0.0) for pair in layers], run_time=2.6)
    back = result_label("the original sound returns", cfg.SUM, cfg.FONT["body"]).move_to([-2.3, 2.6, 0])
    play_in(scene, t, 4, FadeIn(back, shift=DOWN * 0.1), *[stage.fade(pair[0], 0.0) for pair in layers], run_time=0.9)

    # --- 4. the synthesis, row by row --------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stage, 0.5, FadeOut(back), *[FadeOut(m) for b in bars for m in (b.bar, b.value, b.name)], FadeOut(spectrum))
    head = txt("in one picture", cfg.FONT["section"], cfg.GOLD).move_to([0, 3.3, 0])
    scene.play(FadeIn(head, shift=DOWN * 0.1), run_time=0.5)
    rows = VGroup()
    for k, (words_, latex) in enumerate(pm.SYNTHESIS):
        left = txt(words_, cfg.FONT["body"], cfg.WHITE)
        right = eq(latex, cfg.FONT["body"], cfg.GOLD)
        fit_width(right, 6.2)
        if right.height > 1.08:
            right.scale(1.08 / right.height)
        row = VGroup(left, right)
        left.move_to([-3.4, 2.35 - 1.24 * k, 0])
        right.move_to([3.2, 2.35 - 1.24 * k, 0])
        rows.add(row)
    rule = Line([0.0, 2.75, 0], [0.0, -2.9, 0], stroke_color=cfg.MUTED, stroke_width=2, stroke_opacity=0.5)
    scene.play(Create(rule), run_time=0.4)
    for row in rows:
        scene.play(FadeIn(row[0], shift=RIGHT * 0.1), run_time=0.5)
        scene.play(FadeIn(row[1], shift=LEFT * 0.1), run_time=0.5)
        scene.wait(1.65)
    beat(scene, t, 5)

    # --- 5. two ways of looking -----------------------------------------------------------------------------------------
    clear(scene, run_time=0.5)
    question = txt("another way of looking at patterns", cfg.FONT["section"], cfg.GOLD).move_to([0, 3.15, 0])
    g = Graph([-6.3, 0.2, 0], x_unit=2.6, y_unit=1.1, x_range=(0, 2.0), y_range=(-1.1, 1.1), x_label="", arrows=False)
    wave = g.curve(C.wave, 0, 2.0, cfg.SUM, 5, samples=900)
    swap_ = txt("⇄", cfg.FONT["hero"], cfg.MUTED).move_to([0.4, 0.2, 0])
    spectrum2 = VGroup(*[VGroup(b.bar, b.value, b.name) for b in (bar_for(k, np.array([2.0, -1.3, 0.0]), 2.9) for k in range(3))])
    views = VGroup(txt("in time", cfg.FONT["small"], cfg.MUTED).move_to([-3.7, -1.55, 0]),
                   txt("in frequency", cfg.FONT["small"], cfg.MUTED).move_to([6.0, 1.3, 0]))
    scene.play(FadeIn(question, shift=DOWN * 0.1), run_time=0.7)
    scene.play(Create(wave), FadeIn(views[0]), run_time=1.2)
    scene.play(FadeIn(swap_), LaggedStart(*[FadeIn(s, shift=UP * 0.1) for s in spectrum2], lag_ratio=0.3), FadeIn(views[1]),
               run_time=1.2)
    beat(scene, t, 6)

    # --- 6. complexity, or simple clocks -------------------------------------------------------------------------------------
    under = VGroup(txt("complexity", cfg.FONT["body"], cfg.MISS).move_to([-3.7, -2.3, 0]),
                   txt("simple clocks, together", cfg.FONT["body"], cfg.GREEN).move_to([3.25, -2.3, 0]))
    scene.play(FadeIn(under[0], shift=UP * 0.1), run_time=0.6)
    scene.wait(1.2)
    scene.play(FadeIn(under[1], shift=UP * 0.1), run_time=0.6)
    scene.wait(1.0)
    close = txt("The pattern hasn't changed. Only our perspective has.", cfg.FONT["body"], cfg.GOLD).move_to([0, -3.1, 0])
    play_in(scene, t, 7, FadeIn(close, shift=UP * 0.1), run_time=0.8)

    # --- 7. next time; subscribe ------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    clear(scene, run_time=0.5)
    nxt = chip("next time", cfg.CYAN, cfg.FONT["small"]).move_to([0, 2.2, 0])
    never = txt("what if the pattern never repeats?", cfg.FONT["section"], cfg.WHITE).move_to([0, 1.0, 0])
    transform = result_label("→ the Fourier transform", cfg.GOLD, cfg.FONT["title"]).move_to([0, -0.4, 0])
    scene.play(FadeIn(nxt), FadeIn(never, shift=UP * 0.1), run_time=0.8)
    scene.play(FadeIn(transform, shift=UP * 0.1), run_time=0.8)
    scene.wait(2.0)
    clear(scene, run_time=0.5)
    card = subscribe_card()
    scene.play(FadeIn(card.thank_you, shift=DOWN * 0.1), FadeIn(card.subscribe, scale=1.08), run_time=0.9)
    scene.play(Create(card.rule), FadeIn(card.tagline, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda left: [Indicate(card.subscribe, color=cfg.GOLD, scale_factor=1.04)])
