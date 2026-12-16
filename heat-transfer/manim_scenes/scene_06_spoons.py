"""Scene 06 — The metal spoon. A turning mug introduces two spoons in hot
tea (80 °C). The model shows their handles as bars, steel above and wood
below, coloured by their computed temperature θ = erfc(y / 2√(α t))
(side losses ignored, labelled idealised).
A dashed mark at 5 cm shows where fingers hold them. "After 10 minutes, which
handle burns?" and a countdown. A fast-motion clock runs 0 → 10 min: warmth
creeps far up the steel while the wood stays cold near the tea; live readouts at
the fingers end on 48 °C (steel) and 20 °C (wood). Then a graph of T against
distance y along each handle at 10 minutes (steel and wood curves), with a
moving tangent on the steel curve labelled "temperature gradient dT/dy". Coral
arrows point down the slope: "heat flows downhill"; "how much? → the material".
"""

from manim_scenes.lesson_flow import *

S = hm.SPOONS
LENGTH = 0.15                 # m of handle drawn
X0, X1 = -4.6, 5.2            # screen x of the tea surface and the handle tip
UNIT = (X1 - X0) / LENGTH     # screen units per metre
ROWS = {"steel": 1.35, "wood": -1.05}


class Scene06Spoons(Scene):
    def construct(self) -> None:
        play_scene(self)


def handle(material: hm.Material, y: float, seconds: Knob) -> Strip:
    def theta(s):
        return hm.spread(np.asarray(s) * LENGTH, seconds(), material.alpha)
    return Strip([X0, y, 0], X1 - X0, 0.42, theta, cells=70)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "06", "The metal spoon")
    stage = Stage(at=[0, -0.5, 0], zoom=1.35, yaw=-0.28, pitch=0.47, distance=24)
    stage.add_body(*mug_bodies([0, -0.72, 0], 1.0, 1.65, "#7D492D"))
    spoons = (
        ([-0.40, 0.14, 0.28], [-2.43, 1.63, 0.41], 0.092, cfg.STEEL),
        ([0.13, 0.06, 0.37], [2.4, 1.57, 0.28], 0.117, "#B88757"),
    )
    for root, tip, radius, color in spoons:
        root, tip = np.array(root), np.array(tip)
        direction = tip - root
        stage.add_body(Drum((root + tip) / 2, radius, np.linalg.norm(direction) / 2,
                            color, axis=direction, stripe=color, sectors=2))
    show(scene, stage, 0.65)
    scene.play(*stage.turn(yaw=0.18, pitch=0.57), run_time=1.9)
    hide(scene, stage, 0.5)

    seconds = Knob(0.0)
    tea = Rectangle(width=1.6, height=4.6, stroke_color=cfg.WHITE, stroke_width=3, fill_color=cfg.HOT, fill_opacity=0.55)
    tea.next_to([X0, 0.15, 0], LEFT, buff=0.0)
    tea_tag = VGroup(txt("tea", cfg.FONT["small"], cfg.WHITE),
                     eq(rf"{fx(S.tea)}\,^{{\circ}}\mathrm{{C}}", cfg.FONT["small"], cfg.WHITE)).arrange(DOWN, buff=0.12)
    tea_tag.move_to(tea)
    steel = handle(hm.STEEL, ROWS["steel"], seconds)
    wood = handle(hm.WOOD, ROWS["wood"], seconds)
    names = VGroup(txt("steel", cfg.FONT["label"], cfg.STEEL).next_to(steel, UP, buff=0.22).align_to(steel, RIGHT),
                   txt("wood", cfg.FONT["label"], cfg.WOOD).next_to(wood, UP, buff=0.22).align_to(wood, RIGHT))
    names[1].set_color(mu.mix(cfg.WOOD, cfg.WHITE, 0.35))
    scene.play(FadeIn(tea), FadeIn(tea_tag), run_time=0.8)
    scene.play(FadeIn(steel), FadeIn(wood), FadeIn(names), run_time=1.0)
    finger_x = X0 + UNIT * S.handle
    mark = DashedLine([finger_x, 2.35, 0], [finger_x, -2.05, 0], dash_length=0.14, color=cfg.MUTED, stroke_width=3)
    finger = txt(f"fingers · {fx(S.handle * 100)} cm", cfg.FONT["tiny"], cfg.MUTED).next_to(mark, UP, buff=0.12)
    play_in(scene, t, 1, Create(mark), FadeIn(finger), run_time=1.0)

    # --- 1. predict -----------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    ask = txt(f"After {fx(S.minutes)} minutes, which handle burns?", cfg.FONT["body"], cfg.ANCHOR).move_to([-0.6, -3.1, 0])
    scene.play(FadeIn(ask, shift=UP * 0.1), run_time=0.7)
    cue(scene, t, beat_time(scene, 2) - 3.08)
    countdown(scene, [5.6, -3.1, 0], 3)

    # --- 2. the race, in fast motion ----------------------------------------------------------------------------------------
    beat(scene, t, 2)
    minutes = readout(r"t =", lambda: seconds() / 60, 1, "min", cfg.WHITE, 46).move_to([3.2, -3.1, 0])
    fast = txt("fast motion · idealised: no losses to the air", cfg.FONT["tiny"], cfg.MUTED).move_to([-2.6, -3.1, 0])
    reads = VGroup(readout(r"T =", lambda: float(S.temp(hm.STEEL, S.handle, seconds())), 0, "°C", cfg.TEMP, 44),
                   readout(r"T =", lambda: float(S.temp(hm.WOOD, S.handle, seconds())), 0, "°C", cfg.TEMP, 44))
    reads[0].move_to([finger_x + 1.75, ROWS["steel"] - 0.72, 0])
    reads[1].move_to([finger_x + 1.75, ROWS["wood"] - 0.72, 0])
    scene.play(FadeOut(ask), run_time=0.4)
    scene.play(FadeIn(minutes), FadeIn(fast), FadeIn(reads), run_time=0.6)
    scene.play(seconds.to(steel, S.seconds), run_time=8.5, rate_func=lambda a: a ** 1.3)
    burns = chip("burns", cfg.RED, cfg.FONT["small"]).next_to(reads[0], RIGHT, buff=0.3)
    cool = chip("cool", cfg.COLD, cfg.FONT["small"]).next_to(reads[1], RIGHT, buff=0.3)
    play_in(scene, t, 3, FadeIn(burns, scale=1.1), FadeIn(cool, scale=1.1), run_time=0.8)

    # --- 3. temperature along each handle: the gradient ----------------------------------------------------------------------
    beat(scene, t, 3)
    for m in (minutes, *reads):
        m.clear_updaters()
    clear(scene, run_time=0.7)
    graph = Graph(origin=[-5.9, -2.6, 0], x_unit=0.56, y_unit=0.062, x_range=(0, 12.5), y_range=(0, 85),
                  x_label="y\\ (\\mathrm{cm})", y_label="T\\ (^{\\circ}\\mathrm{C})", x_ticks=(5, 10), y_ticks=(20, 40, 60),
                  grid=False)
    def temp_cm(material):
        return lambda y: float(S.temp(material, y / 100, S.seconds))

    steel_temp = temp_cm(hm.STEEL)
    wood_temp = temp_cm(hm.WOOD)
    steel_c = graph.curve(steel_temp, 0, 12, cfg.TEMP, 6)
    wood_c = graph.curve(wood_temp, 0, 12, mu.mix(cfg.WOOD, cfg.WHITE, 0.35), 6)
    lab = VGroup(txt("steel", cfg.FONT["small"], cfg.TEMP).next_to(graph.p(6.5, steel_temp(6.5)), UR, buff=0.12),
                 txt("wood", cfg.FONT["small"], mu.mix(cfg.WOOD, cfg.WHITE, 0.35))
                 .next_to(graph.p(10, wood_temp(10)), DOWN, buff=0.16))
    scene.play(FadeIn(graph.group), run_time=0.8)
    scene.play(Create(steel_c), Create(wood_c), FadeIn(lab), run_time=1.6)
    position = Knob(1.7)
    h = 1e-4

    def tangent_span():
        y = position()
        slope = (steel_temp(y + h) - steel_temp(y - h)) / (2 * h)
        return graph.tangent_tip(y, steel_temp(y), slope, 1.6)

    tangent = Line(*tangent_span(), stroke_color=cfg.WHITE, stroke_width=5)
    dot = graph.dot(position(), steel_temp(position()), cfg.WHITE, 0.09)
    grad = VGroup(txt("temperature gradient", cfg.FONT["small"], cfg.TEMP), eq(r"\frac{dT}{dy}", cfg.FONT["body"], cfg.TEMP))
    grad.arrange(RIGHT, buff=0.3).move_to([4.5, 1.9, 0])
    scene.play(Create(tangent), FadeIn(dot), run_time=0.9)
    tangent.add_updater(lambda mob: mob.put_start_and_end_on(*tangent_span()))
    dot.add_updater(lambda mob: mob.move_to(graph.p(position(), steel_temp(position()))))
    play_in(scene, t, 4, position.to(tangent, 5.2), run_time=4.2)
    tangent.clear_updaters()
    dot.clear_updaters()
    play_in(scene, t, 4, FadeIn(grad, shift=LEFT * 0.1), run_time=0.8)

    # --- 4. heat flows down the slope; how much depends on the material ------------------------------------------------------------
    beat(scene, t, 4)
    arrows = VGroup(*[heat_arrow(graph.p(y, temp_cm(hm.STEEL)(y)) + UP * 0.45, graph.p(y + 1.6, temp_cm(hm.STEEL)(y + 1.6)) + UP * 0.45,
                                 0.08) for y in (0.6, 3.6)])
    downhill = txt("heat flows downhill", cfg.FONT["body"], cfg.HEAT).move_to([4.5, 0.5, 0])
    scene.add(*arrows)
    scene.play(*[a.grow_in() for a in arrows], FadeIn(downhill, shift=UP * 0.1), run_time=1.0)
    much = VGroup(txt("how much?", cfg.FONT["body"], cfg.WHITE), txt("→ the material", cfg.FONT["body"], cfg.PROP))
    much.arrange(DOWN, buff=0.2).move_to([4.5, -1.2, 0])
    scene.wait(2.5)
    scene.play(FadeIn(much, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(much[1], color=cfg.PROP, scale_factor=1.05)])
