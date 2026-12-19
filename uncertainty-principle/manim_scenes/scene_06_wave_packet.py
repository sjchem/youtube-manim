"""Scene 06 — Building a wave packet. A projected 3D stage seen from above
and to the side: the component waves (``BUILD``) stand in layers one behind
the other, each in its colour by wavenumber (indigo → sky → amber → salmon),
and their white sum runs along the front. A counter and a strip of spectrum
bars (one bar per wave, height = size) sit on the right. First three equal
waves, then four, then ten: the white sum morphs each time (its repeated
lumps, every 2π/δk, march out of view). A green glass plane at x = 0 cuts all
the layers: every wave has a peak there — they agree in the middle and fight
elsewhere. Then the bell: forty waves, tallest in the middle; the far lumps
vanish and the camera turns face on to one clean packet, named "a wave
packet". On a flat screen: the Fourier series' separate bars beside a
repeating pattern, and the Fourier transform's continuous gold spread beside
the packet. Last, a purple probability preview grows under the packet: a localized electron state.
"""

from manim_scenes.lesson_flow import *
from manim_scenes.stage3d import Curve, Face, Segment, Stage

BU = pm.BUILD
SX = 10.6 / (2 * BU.half_view)     # world units per model unit along the line
SUM_H = 1.55                        # world height of the sum's central peak (1)
COMP_H = 0.55                       # world height of the biggest component
DEPTH = 7.0                         # world depth occupied by the layers
FRONT = 1.6
XS = np.linspace(-BU.half_view, BU.half_view, 900)
SPEC = Graph([5.35, -2.35, 0], x_unit=0.62, y_unit=1.7, x_range=(-2.3, 2.3), y_range=(0, 1.1), x_label="k",
             y_axis=False)


class Scene06WavePacket(Scene):
    def construct(self) -> None:
        play_scene(self)


def layer_z(n: int, j: int) -> float:
    return -0.6 - DEPTH * (j / max(n - 1, 1))


def layers(n: int) -> list[Curve]:
    ks, sizes = BU.ks(n), BU.sizes(n)
    out = []
    for j, (k, s) in enumerate(zip(ks, sizes)):
        u = j / max(n - 1, 1)
        pts = np.column_stack([XS * SX, COMP_H * (s / sizes.max()) * np.cos(k * XS), np.full_like(XS, layer_z(n, j))])
        c = Curve(pts, cfg.wave_color(u), width=3.2 if n < 20 else 2.2, glow=n < 20, opacity=0.95 if n < 20 else 0.75)
        c.presence = 0.0
        out.append(c)
    return out


def bars(n: int) -> VGroup:
    return spectrum_bars(SPEC, BU.ks(n), BU.sizes(n), k0=BU.k0, top=BU.sizes(n).max(), height=1.0,
                         bar_width=0.2 if n < 20 else 0.07)


def counter(n: int) -> VGroup:
    return VGroup(txt(str(n), cfg.FONT["title"], cfg.WHITE), txt("waves", cfg.FONT["body"], cfg.MUTED)) \
        .arrange(RIGHT, buff=0.22, aligned_edge=DOWN).move_to([5.35, 2.55, 0])


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "06", "Building a wave packet")
    stages = BU.stages
    state = {"a": stages[0], "b": stages[0]}
    mix = ValueTracker(1.0)

    def sum_points():
        m = mix.get_value()
        y = (1 - m) * BU.total(state["a"], XS) + m * BU.total(state["b"], XS)
        return np.column_stack([XS * SX, SUM_H * y, np.full_like(XS, FRONT)])

    stage = Stage(at=[-1.6, -0.35, 0], zoom=0.86, yaw=-0.55, pitch=0.42, distance=34)
    axis = Segment(np.array([-BU.half_view * SX - 0.2, 0, FRONT]), np.array([BU.half_view * SX + 0.3, 0, FRONT]),
                   cfg.MUTED, 2.5, 0.5)
    total = Curve(sum_points, cfg.SUM, width=5)
    stage.add_body(axis, total)
    current = layers(stages[0])
    stage.add_body(*current)

    # --- 0. three waves, four, ten -------------------------------------------------------------------------------------------
    show(scene, stage, 0.8)
    scene.play(*[stage.fade(c, 1.0) for c in current], run_time=0.7)
    cnt = counter(stages[0])
    spec = bars(stages[0])
    scene.play(FadeIn(cnt), FadeIn(SPEC.axes), FadeIn(SPEC.names), FadeIn(spec), run_time=0.6)
    for n in stages[1:3]:
        new = layers(n)
        stage.add_body(*new)
        state["a"], state["b"] = state["b"], n
        mix.set_value(0.0)
        new_cnt, new_spec = counter(n), bars(n)
        scene.play(FadeOut(cnt), FadeOut(spec), run_time=0.3)
        scene.play(*[stage.fade(c, 0.0) for c in current], *[stage.fade(c, 1.0) for c in new],
                   mix.animate.set_value(1.0), FadeIn(new_cnt), FadeIn(new_spec), run_time=1.6)
        stage.drop(*current)
        current, cnt, spec = new, new_cnt, new_spec
        scene.wait(0.25)
    play_in(scene, t, 1, *stage.turn(yaw=-0.62, pitch=0.48), run_time=0.8)

    # --- 1. they agree in the middle --------------------------------------------------------------------------------------
    beat(scene, t, 1)
    plane = Face([np.array([0, -1.0, FRONT + 0.3]), np.array([0, 1.9, FRONT + 0.3]), np.array([0, 1.9, -DEPTH - 1.0]),
                  np.array([0, -1.0, -DEPTH - 1.0])], cfg.GREEN, opacity=0.22, edge_opacity=0.95)
    plane.presence = 0.0
    stage.add_body(plane)
    scene.play(stage.fade(plane, 1.0), run_time=1.0)
    agree = VGroup(txt("all agree here", cfg.FONT["body"], cfg.GREEN), txt("fight elsewhere", cfg.FONT["body"], cfg.MUTED)) \
        .arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([-4.7, -2.75, 0])
    scene.play(FadeIn(agree[0], shift=DOWN * 0.1), run_time=0.6)
    scene.wait(1.0)
    play_in(scene, t, 2, FadeIn(agree[1], shift=DOWN * 0.1), run_time=0.6)

    # --- 2. the bell of forty: one packet ----------------------------------------------------------------------------------
    beat(scene, t, 2)
    n = stages[3]
    new = layers(n)
    stage.add_body(*new)
    state["a"], state["b"] = state["b"], n
    mix.set_value(0.0)
    new_cnt, new_spec = counter(n), bars(n)
    scene.play(FadeOut(cnt), FadeOut(spec), FadeOut(agree), stage.fade(plane, 0.0), run_time=0.4)
    scene.play(*[stage.fade(c, 0.0) for c in current], *[stage.fade(c, 1.0) for c in new], mix.animate.set_value(1.0),
               FadeIn(new_cnt), FadeIn(new_spec), run_time=2.2)
    stage.drop(*current, plane)
    current, cnt, spec = new, new_cnt, new_spec
    bell = txt("tallest in the middle", cfg.FONT["small"], cfg.MUTED).move_to([5.1, -3.3, 0])
    scene.play(FadeIn(bell), run_time=0.5)
    scene.wait(0.8)
    scene.play(*stage.turn(yaw=0.0, pitch=0.0), stage.zoom_to(1.0), stage.glide([-1.3, 0.2, 0]),
               *[stage.fade(c, 0.0) for c in current], run_time=2.8)
    name = result_label("a wave packet", cfg.SUM, cfg.FONT["title"]).move_to([-1.3, 2.75, 0])
    play_in(scene, t, 3, FadeIn(name, shift=DOWN * 0.1), run_time=0.8)

    # --- 3. series → transform ------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, stage, 0.6, FadeOut(name), FadeOut(cnt), FadeOut(spec), FadeOut(bell), FadeOut(SPEC.axes),
         FadeOut(SPEC.names))
    left = Graph([-6.6, 1.3, 0], x_unit=2.5, y_unit=0.75, x_range=(0, 2.0), y_range=(-1.2, 1.2), x_label="", y_axis=False,
                 arrows=False)
    rep = left.curve(lambda x: pm.SQUARE.partial(4, x), cfg.SUM, 4, samples=800)
    LB = Graph([-6.2, -1.9, 0], x_unit=0.62, y_unit=1.2, x_range=(0, 8.0), y_range=(0, 1.1), x_label="", y_axis=False)
    sep = VGroup(*[Rectangle(width=0.32, height=1.2 / (2 * j + 1), stroke_width=0, fill_color=cfg.wave_color(j / 3),
                             fill_opacity=0.92).move_to(LB.p(1 + 2 * j, 0) + UP * 0.6 / (2 * j + 1)) for j in range(4)])
    right = Graph([3.6, 1.3, 0], x_unit=0.5, y_unit=0.75, x_range=(-6.0, 6.0), y_range=(-1.2, 1.2), x_label="",
                  y_axis=False, arrows=False)
    pk = pm.Packet(sigma=1.0, k0=6.0)
    packet = right.curve(pk.wave, cfg.SUM, 4, samples=900)
    RB = Graph([3.6, -1.9, 0], x_unit=0.9, y_unit=1.2, x_range=(-3.0, 3.0), y_range=(0, 1.1), x_label="", y_axis=False)
    cont = VGroup(RB.fill(lambda u: pk.spectrum(u + pk.k0), cfg.K_COLOR, 0.3),
                  RB.curve(lambda u: pk.spectrum(u + pk.k0), cfg.K_COLOR, 4, samples=300))
    rule = Line([0.0, 2.6, 0], [0.0, -3.2, 0], stroke_color=cfg.MUTED, stroke_width=2, stroke_opacity=0.5)
    heads = VGroup(txt("Fourier series", cfg.FONT["body"], cfg.WHITE).move_to([-3.6, 2.85, 0]),
                   txt("Fourier transform", cfg.FONT["body"], cfg.GOLD).move_to([3.6, 2.85, 0]))
    scene.play(Create(rule), FadeIn(heads[0]), Create(rep), run_time=1.0)
    scene.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in sep], lag_ratio=0.2), FadeIn(LB.axes), run_time=1.0)
    sep_name = txt("separate frequencies", cfg.FONT["small"], cfg.MUTED).move_to([-3.6, -2.75, 0])
    scene.play(FadeIn(sep_name), run_time=0.4)
    scene.wait(0.6)
    scene.play(FadeIn(heads[1]), Create(packet), run_time=1.0)
    scene.play(FadeIn(RB.axes), FadeIn(cont, shift=UP * 0.1), run_time=1.0)
    cont_name = txt("a continuous spread", cfg.FONT["small"], cfg.GOLD).move_to([3.6, -2.75, 0])
    play_in(scene, t, 4, FadeIn(cont_name), run_time=0.4)

    # --- 4. an electron somewhere in particular ------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    PG = Graph([0, 0.2, 0], x_unit=1.0, y_unit=1.6, x_range=(-6.6, 6.6), y_range=(-1.1, 1.1), x_label="", y_axis=False,
               arrows=False)
    hero = PG.curve(pk.wave, cfg.SUM, 5, samples=1200)
    env = VGroup(PG.path(pk.envelope, samples=300).set_stroke(cfg.X_COLOR, 3, 0.85),
                 PG.path(lambda x: -pk.envelope(x), samples=300).set_stroke(cfg.X_COLOR, 3, 0.85))
    scene.play(Create(hero), Create(env), run_time=1.2)
    density_axis = Graph([0, -2.35, 0], x_unit=1.0, y_unit=0.65, x_range=(-6.6, 6.6), y_range=(0, 1.1),
                         x_label="", y_axis=False, arrows=False)
    chances = VGroup(density_axis.fill(pk.density, cfg.PROB, 0.27),
                     density_axis.curve(pk.density, cfg.PROB, 3, samples=260))
    here = txt("a localized electron state", cfg.FONT["body"], cfg.SKY).move_to([0, -3.08, 0])
    scene.play(FadeIn(chances), FadeIn(here, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda left: [Indicate(chances, color=cfg.PROB, scale_factor=1.04)])
