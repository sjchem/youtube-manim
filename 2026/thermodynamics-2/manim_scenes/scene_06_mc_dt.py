"""Scene 06 — Same energy, different warming. The formula q = m c ΔT is
named term by term (mass, specific heat capacity, temperature change). Then
the race: a beaker holding 1 kg of water and a 1 kg block of iron, each with
its own thermometer at 25.0 °C, each fed the same orange 4.18 kJ
(``WATER_IRON``). "Which warms more?" — a pause. The heat flows: the water
climbs to 26.0 °C (+1.0 K), the iron to 34.3 °C (+9.3 K). Then two bars of
specific heat capacity, water 4.18 and iron 0.45 J g⁻¹ K⁻¹ (heights ∝ c):
"≈ 9× smaller", and the iron-pan example. Water's large heat capacity: a
small, steady change — why calorimeters are full of water. Last, the open
question as two chips: constant volume? constant pressure?
"""

from manim_scenes.lesson_flow import *

W = pm.WATER_IRON
T0 = 25.0
TINT = celsius_tint((T0 - 1.0, T0 + W.iron_rise), (260.0, 385.0))


class Scene06McDt(Scene):
    def construct(self) -> None:
        play_scene(self)


def iron_block(at, w: float = 2.8, h: float = 1.9) -> VGroup:
    """A flat-shaded iron block (front face and a lit top)."""
    front = Rectangle(width=w, height=h, stroke_color="#AFC0CC", stroke_width=3, fill_color="#5E6E7A", fill_opacity=1)
    top = Polygon([-w / 2, h / 2, 0], [w / 2, h / 2, 0], [w / 2 + 0.4, h / 2 + 0.35, 0], [-w / 2 + 0.4, h / 2 + 0.35, 0],
                  stroke_color="#AFC0CC", stroke_width=3, fill_color="#8FA2B0", fill_opacity=1)
    side = Polygon([w / 2, -h / 2, 0], [w / 2 + 0.4, -h / 2 + 0.35, 0], [w / 2 + 0.4, h / 2 + 0.35, 0], [w / 2, h / 2, 0],
                   stroke_color="#AFC0CC", stroke_width=3, fill_color="#46545F", fill_opacity=1)
    return VGroup(front, top, side).move_to(at)


def water_beaker(at, w: float = 2.5, h: float = 2.8) -> VGroup:
    glass = VMobject(stroke_color=cfg.GLASS, stroke_width=4, fill_opacity=0)
    glass.set_points_as_corners([[-w / 2 - 0.12, h / 2, 0], [-w / 2, h / 2 - 0.12, 0], [-w / 2, -h / 2, 0],
                                 [w / 2, -h / 2, 0], [w / 2, h / 2 - 0.12, 0], [w / 2 + 0.12, h / 2, 0]])
    liquid = Rectangle(width=w - 0.08, height=h * 0.78, stroke_width=0, fill_color=cfg.WATER, fill_opacity=0.6)
    liquid.move_to([0, -h / 2 + h * 0.39 + 0.02, 0])
    return VGroup(liquid, glass).move_to(at)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "06", "Same energy, different warming")

    # --- 0. q = m c ΔT, term by term -----------------------------------------------------------------------------------
    law = paint(eq(["q", "=", "m", "c", r"\Delta T"], cfg.FONT["hero"] * 1.2), {0: cfg.HEAT, 2: cfg.WHITE, 3: cfg.CYAN, 4: cfg.HOT})
    law.move_to([0, 1.7, 0])
    scene.play(Write(law), run_time=1.2)
    words_ = [("mass", 2, cfg.WHITE), ("specific heat capacity", 3, cfg.CYAN), ("temperature change", 4, cfg.HOT)]
    tags = VGroup()
    for k, (word, i, color) in enumerate(words_):
        tag = txt(word, cfg.FONT["body"], color)
        tag.next_to(law[i], DOWN, buff=0.5 + 0.95 * k)
        line = Line(law[i].get_bottom() + DOWN * 0.08, tag.get_top() + UP * 0.06, stroke_color=color, stroke_width=2)
        tags.add(VGroup(line, tag))
    for tag in tags:
        scene.play(FadeIn(tag, shift=UP * 0.1), run_time=0.5)
        scene.wait(0.9)
    play_in(scene, t, 1, Wait(), run_time=0.5)

    # --- 1. the same 4.18 kJ into 1 kg of water and 1 kg of iron ---------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.5)
    water_q, iron_q = Knob(0.0), Knob(0.0)
    water_t = lambda: T0 + water_q() * W.water_rise  # noqa: E731
    iron_t = lambda: T0 + iron_q() * W.iron_rise  # noqa: E731
    cup = water_beaker([-5.0, -0.5, 0])
    block = iron_block([1.4, -0.9, 0])
    therm_w = Thermometer(water_t, at=[-2.5, -0.2, 0], height=3.4, low=T0 - 2, high=T0 + 11, unit="°C", decimals=1, tint=TINT)
    therm_i = Thermometer(iron_t, at=[4.6, -0.2, 0], height=3.4, low=T0 - 2, high=T0 + 11, unit="°C", decimals=1, tint=TINT)
    names = VGroup(txt(f"{fx(W.mass_g / 1000)} kg water", cfg.FONT["body"], cfg.WATER).next_to(cup, UP, buff=0.4),
                   txt(f"{fx(W.mass_g / 1000)} kg iron", cfg.FONT["body"], "#AFC0CC").next_to(block, UP, buff=0.6))
    scene.play(FadeIn(cup), FadeIn(block), FadeIn(names), run_time=0.8)
    scene.play(FadeIn(therm_w), FadeIn(therm_i), run_time=0.6)
    feeds = VGroup(*[flow_arrow([x, -3.5, 0], [x, -2.15, 0], cfg.HEAT) for x in (-5.0, 1.4)])
    dose = VGroup(*[eq(rf"{fx(W.energy_kj, 2)}\,\mathrm{{kJ}}", cfg.FONT["body"], cfg.HEAT).next_to(f, LEFT, buff=0.2)
                    for f in feeds])
    scene.play(*[FadeIn(f) for f in feeds], FadeIn(dose), run_time=0.7)
    which = result_label("which warms more?", cfg.GOLD, cfg.FONT["section"]).move_to([-1.4, 3.0, 0])
    play_in(scene, t, 2, FadeIn(which, shift=DOWN * 0.1), run_time=0.7)

    # --- 2. water +1 K, iron +9.3 K ------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(water_q.to(therm_w, 1.0), iron_q.to(therm_i, 1.0), FadeOut(which), run_time=3.0)
    rises = VGroup(eq(rf"+{fx(W.water_rise, 1)}\,\mathrm{{K}}", cfg.FONT["section"], cfg.HOT).next_to(therm_w, UP, buff=0.3),
                   eq(rf"+{fx(W.iron_rise, 1)}\,\mathrm{{K}}", cfg.FONT["section"], cfg.HOT).next_to(therm_i, UP, buff=0.3))
    play_in(scene, t, 3, FadeIn(rises, shift=DOWN * 0.1), run_time=0.6)

    # --- 3. iron's specific heat is about 9× smaller -------------------------------------------------------------------------
    beat(scene, t, 3)
    for th in (therm_w, therm_i):
        th.clear_updaters()
    clear(scene, run_time=0.5)
    per = 1.0         # screen units per J g⁻¹ K⁻¹
    bars = VGroup()
    for x, c, color, label in ((-4.2, W.c_water, cfg.WATER, "water"), (-1.6, W.c_iron, "#AFC0CC", "iron")):
        bar = Rectangle(width=1.8, height=c * per, stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=0.7)
        bar.move_to([x, -2.6, 0], aligned_edge=DOWN)
        value = eq(fx(c, 2), cfg.FONT["section"], color).next_to(bar, UP, buff=0.2)
        name = txt(label, cfg.FONT["body"], cfg.WHITE).next_to(bar, DOWN, buff=0.25)
        bars.add(VGroup(bar, value, name))
    head = VGroup(eq("c", cfg.FONT["section"], cfg.CYAN), eq(r"\mathrm{J\,g^{-1}\,K^{-1}}", cfg.FONT["body"], cfg.MUTED))
    head.arrange(RIGHT, buff=0.3).move_to([-2.9, 3.25, 0])
    scene.play(FadeIn(head), GrowFromEdge(bars[0][0], DOWN), FadeIn(bars[0][1:]), run_time=0.9)
    scene.play(GrowFromEdge(bars[1][0], DOWN), FadeIn(bars[1][1:]), run_time=0.9)
    nine = result_label(f"≈ {fx(round(W.ratio))}× smaller", cfg.GOLD, cfg.FONT["section"]).move_to([3.8, 1.6, 0])
    scene.play(FadeIn(nine, shift=UP * 0.1), run_time=0.6)
    scene.wait(3.6)
    pan = VGroup(txt("iron pan: hot in a minute", cfg.FONT["body"], "#AFC0CC"),
                 txt("the water in it: much slower", cfg.FONT["body"], cfg.WATER)).arrange(DOWN, buff=0.3).move_to([3.8, -0.4, 0])
    fit_width(pan, 6.8)
    play_in(scene, t, 4, FadeIn(pan, shift=UP * 0.1), run_time=0.7)

    # --- 4. why calorimeters are full of water ------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(nine), FadeOut(pan), Indicate(bars[0][0], color=cfg.WATER, scale_factor=1.03), run_time=0.8)
    why = VGroup(txt("big c", cfg.FONT["section"], cfg.WATER), txt("→ a small, steady ΔT", cfg.FONT["body"], cfg.WHITE),
                 txt("easy to read", cfg.FONT["body"], cfg.GREEN)).arrange(DOWN, buff=0.3).move_to([3.8, 0.6, 0])
    fit_width(why, 6.6)
    scene.play(FadeIn(why[0], shift=UP * 0.1), run_time=0.5)
    scene.wait(1.0)
    scene.play(FadeIn(why[1], shift=UP * 0.1), run_time=0.5)
    scene.wait(1.4)
    play_in(scene, t, 5, FadeIn(why[2], shift=UP * 0.1), run_time=0.5)

    # --- 5. one question remains --------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    q = txt("one question remains", cfg.FONT["body"], cfg.MUTED).move_to([0, 2.0, 0])
    choices = VGroup(chip("constant volume?", cfg.U_COLOR, cfg.FONT["section"]),
                     chip("constant pressure?", cfg.ENTHALPY, cfg.FONT["section"])).arrange(RIGHT, buff=0.8).move_to([0, 0.2, 0])
    fit_width(choices, 12.6)
    scene.play(FadeIn(q), run_time=0.5)
    scene.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in choices], lag_ratio=0.5), run_time=1.2)
    finish(scene, t, fill=lambda left: [Indicate(choices, color=cfg.WHITE, scale_factor=1.03)])
