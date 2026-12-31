"""Scene 03 — Hot is not the same as full. A ceramic mug at 80 °C sits beside
a glass water bath at 40 °C. Both are shown in 3D with gently moving particles.
A prediction and countdown lead to a separate comparison of thermal energy
above 20 °C. The true-scale bars show 200 times as much energy in the bath,
followed by the reason, 600 times as much water. The mug lifts and lowers
into the bath. Coral arrows point from the mug into the water as the readings
approach 40.1 °C. Three successive cards explain temperature, internal energy
and heat. The closing correction replaces "contains heat" with "contains
internal energy" and shows heat as energy in transit.
"""

from manim_scenes.lesson_flow import *

T = hm.TEA
CUP_AT = np.array([-4.65, -0.36, 0.22])
CUP_IN_BATH = np.array([2.16, 0.03, -0.04])
BATH_X = 2.24
MUG_HEIGHT = 1.46


class Scene03TeaBath(Scene):
    def construct(self) -> None:
        play_scene(self)


def bath_bodies() -> tuple[Body, ...]:
    """Open glass bath with a water surface below the chamfered rim."""
    plan = np.array([[-2.8, -1.03], [-2.58, -1.25], [2.58, -1.25], [2.8, -1.03],
                     [2.8, 1.03], [2.58, 1.25], [-2.58, 1.25], [-2.8, 1.03]])

    def level(y: float, inset: float = 1.0) -> np.ndarray:
        x, z = (plan * inset).T
        return np.column_stack((x + BATH_X, np.full(len(plan), y), z))

    bottom, water, rim = level(-1.32), level(0.20, 0.965), level(0.52)
    floor = Face(bottom, "#245C77", opacity=0.72, edge_opacity=0.44)
    surface = Face(water, "#4AA9C5", opacity=0.36, edge_opacity=0.78)
    surface.bias = -0.6
    glass = []
    for i, j in zip(range(len(rim)), np.roll(np.arange(len(rim)), -1)):
        glass.append(Face([bottom[i], bottom[j], rim[j], rim[i]], "#90CBDF",
                          opacity=0.13, edge_opacity=0.48))
    front_water = Face([bottom[5], bottom[6], water[6], water[5]], "#3282A8",
                       opacity=0.17, edge_opacity=0.0)
    top_edge = Curve(np.vstack([rim, rim[0]]), "#AFDCEA", width=3, opacity=0.88, glow=False)
    feet = tuple(Block([BATH_X + x, -1.42, 0.0], (0.50, 0.22, 1.9), "#366078") for x in (-2.05, 2.05))
    return (*feet, floor, surface, front_water, *glass, top_edge)


def vessel_label(name: str, temperature: float, color: str, x: float) -> VGroup:
    return VGroup(txt(name, cfg.FONT["small"], cfg.WHITE),
                  txt(f"{fx(temperature)} °C", cfg.FONT["label"], color)).arrange(RIGHT, buff=0.31).move_to([x, 1.91, 0])


def word_card(title: str, line: str, color: str, icon: Mobject) -> VGroup:
    head = txt(title, cfg.FONT["section"], color)
    body = txt(line, cfg.FONT["small"], cfg.WHITE)
    fit_width(body, 10.0)
    words = VGroup(head, body).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
    card = VGroup(icon, words).arrange(RIGHT, buff=0.6)
    return card


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "03", "Hot is not the same as full")
    cup_temp, bath_temp = Knob(T.cup_temp), Knob(T.bath_temp)
    dip = Knob(0.0)
    stage = Stage(at=[0.1, 0.10, 0], zoom=1.12, yaw=-0.19, pitch=0.39, sway=0.045, distance=24)

    def mug_at():
        return interpolate(CUP_AT, CUP_IN_BATH, dip()) + UP * (1.3 * math.sin(PI * dip()))

    mug = mug_bodies(mug_at, 0.79, MUG_HEIGHT, "#995134")
    stage.add_body(*bath_bodies(), *mug)
    rng = np.random.default_rng(cfg.SEED + 3)
    angles = rng.uniform(0, TAU, 8)
    tea_sites = np.column_stack((0.47 * np.cos(angles), np.full(len(angles), MUG_HEIGHT / 2 + 0.055),
                                 0.47 * np.sin(angles)))
    bath_sites = rng.uniform([-2.25, -0.94, -0.86], [2.25, 0.16, 0.86], size=(24, 3)) + RIGHT * BATH_X
    phases = rng.uniform(0, TAU, size=(len(bath_sites), 3))

    def tea_points():
        amplitude = 0.09 * math.sqrt((cup_temp() - hm.ROOM) / (T.cup_temp - hm.ROOM))
        jitter = amplitude * np.column_stack((np.sin(5.1 * stage.clock + angles),
                                             np.zeros_like(angles), np.cos(5.8 * stage.clock + angles)))
        return mug_at() + tea_sites + jitter

    tea = Dots(tea_points, "#FFC095", radius=0.045, alpha=0.85)
    tea.bias = 0.50
    water = Dots(lambda: bath_sites + 0.055 * np.sin(3.4 * stage.clock + phases), cfg.COLD, radius=0.044, alpha=0.78)
    stage.add_body(tea, water)
    cup_tag = vessel_label("Tea", T.cup_temp, cfg.HOT, -4.55)
    bath_tag = vessel_label("Water bath", T.bath_temp, cfg.COLD, 2.60)
    show(scene, stage, 0.95)
    scene.play(FadeIn(cup_tag, shift=UP * 0.12), *stage.turn(yaw=-0.26, pitch=0.43), run_time=2.2)
    scene.play(FadeIn(bath_tag, shift=UP * 0.12), run_time=0.75)
    play_in(scene, t, 1, *stage.turn(yaw=-0.31, pitch=0.46), run_time=4.4)

    # --- 1. predict: which holds more thermal energy? -------------------------------------------------------
    beat(scene, t, 1)
    ask = txt("Which holds more thermal energy?", cfg.FONT["body"], cfg.ANCHOR).move_to([-0.8, -3.1, 0])
    scene.play(FadeIn(ask, shift=UP * 0.1), run_time=0.7)
    cue(scene, t, beat_time(scene, 2) - 3.08)
    countdown(scene, [5.9, -3.1, 0], 3)

    # --- 2. the bath, two hundred times ----------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(ask), FadeOut(cup_tag), FadeOut(bath_tag), stage.fade(stage, 0.0), run_time=0.65)
    head = txt(f"Thermal energy above {fx(hm.ROOM)} °C", cfg.FONT["body"], cfg.WHITE).move_to([0, 2.02, 0])
    full = 10.35
    bath_bar = hbar(full, cfg.COLD, 0.55).move_to([-4.8, -0.35, 0], aligned_edge=LEFT)
    cup_bar = hbar(full / T.ratio, cfg.HOT, 0.55).move_to([-4.8, 0.78, 0], aligned_edge=LEFT)
    bar_names = VGroup(txt("Tea", cfg.FONT["label"], cfg.HOT).next_to(cup_bar, LEFT, buff=0.32),
                       txt("Bath", cfg.FONT["label"], cfg.COLD).next_to(bath_bar, LEFT, buff=0.32))
    bar_names[1].align_to(bar_names[0], RIGHT)
    scene.play(FadeIn(head), FadeIn(bar_names), run_time=0.6)
    scene.play(GrowFromEdge(cup_bar, LEFT), run_time=0.6)
    scene.play(GrowFromEdge(bath_bar, LEFT), run_time=1.6, rate_func=rush_from)
    ratio = txt(f"{fx(T.ratio)}× as much energy", cfg.FONT["section"], cfg.RESULT).move_to([0, -2.0, 0])
    scene.play(FadeIn(ratio, shift=UP * 0.12), run_time=0.75)
    scene.wait(2.6)
    water_more = txt(f"{fx(T.bath_mass / T.cup_mass)}× as much water", cfg.FONT["section"], cfg.COLD).move_to(ratio)
    swap(scene, ratio, water_more, run_time=0.85)

    # --- 3. dip the cup in: heat flows from the tea to the bath ------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(head, cup_bar, bath_bar, bar_names, water_more)), run_time=0.55)
    scene.play(stage.fade(stage, 1.0), run_time=0.6)
    scene.play(dip.to(stage, 1.0), stage.fade(mug[0], 0.0), stage.glide([-2.32, 0.74, 0]),
               stage.zoom_to(1.28), *stage.turn(yaw=-0.18, pitch=0.44), run_time=2.3)
    ripple_scale = Knob(0.82)
    ripple_angles = np.linspace(0, TAU, 65)
    ripple_path = np.column_stack((np.cos(ripple_angles), np.zeros_like(ripple_angles), 0.68 * np.sin(ripple_angles)))
    waterline = np.array([CUP_IN_BATH[0], 0.219, CUP_IN_BATH[2]])
    ripple = Curve(lambda: waterline + ripple_scale() * ripple_path, cfg.COLD, width=2.5, glow=False, opacity=0.64)
    ripple.presence = 0
    stage.add_body(ripple)
    arrows = []
    for a, b in ((-0.8, -2.03), (1.01, 2.10)):
        start_point = CUP_IN_BATH + np.array([a, -0.32, 0.59])
        end_point = CUP_IN_BATH + np.array([b, -0.32, 0.59])
        arrow = Vector(start_point, end_point, cfg.HEAT, width=0.10)
        arrow.presence = 0
        arrows.append(arrow)
    stage.add_overlay(*arrows)
    cup_read = readout(r"\text{Tea}", cup_temp, 1, "°C", cfg.HOT, 53).move_to([-3.6, -2.33, 0])
    bath_read = readout(r"\text{Bath}", bath_temp, 1, "°C", cfg.COLD, 53).move_to([3.6, -2.33, 0])
    scene.play(*[stage.fade(arrow, 1.0) for arrow in arrows], stage.fade(ripple, 1.0), ripple_scale.to(stage, 1.42),
               FadeIn(cup_read), FadeIn(bath_read), run_time=0.9)
    cooling = lambda a: 1 - (1 - a) ** 3
    scene.play(cup_temp.to(stage, T.final, rate_func=cooling), bath_temp.to(stage, T.final, rate_func=cooling),
               stage.fade(ripple, 0, rate_func=lambda a: smooth(min(1.0, 4.0 * a))), run_time=5.5)
    rule = txt("Heat flows from hot to cold", cfg.FONT["label"], cfg.HEAT).move_to([0, -3.22, 0])
    play_in(scene, t, 4, FadeIn(rule, shift=UP * 0.1), run_time=0.8)

    # --- 4. three words -------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    cup_read.clear_updaters()
    bath_read.clear_updaters()
    hide(scene, stage, 0.7, FadeOut(cup_read), FadeOut(bath_read), FadeOut(rule))
    gauge = VGroup(RoundedRectangle(width=0.36, height=1.5, corner_radius=0.18, stroke_color=cfg.WHITE, stroke_width=3),
                   Circle(radius=0.32, stroke_color=cfg.WHITE, stroke_width=3, fill_color=cfg.HOT, fill_opacity=1))
    gauge[1].next_to(gauge[0], DOWN, buff=-0.12)
    gauge.add(Rectangle(width=0.16, height=0.9, stroke_width=0, fill_color=cfg.HOT, fill_opacity=1)
              .align_to(gauge[1], DOWN).shift(UP * 0.3))
    tank = VGroup(RoundedRectangle(width=1.2, height=1.4, corner_radius=0.2, stroke_color=cfg.WHITE, stroke_width=3),
                  Rectangle(width=1.0, height=0.9, stroke_width=0, fill_color=cfg.PROP, fill_opacity=0.7))
    tank[1].align_to(tank[0], DOWN).shift(UP * 0.1)
    boundary = VGroup(DashedLine(UP * 0.8, DOWN * 0.8, color=cfg.MUTED, stroke_width=3),
                      heat_arrow(LEFT * 0.75, RIGHT * 0.75, 0.1))
    specs = (("Temperature", "How vigorously molecules move", cfg.TEMP, gauge),
             ("Internal energy", "Energy stored in matter", cfg.PROP, tank),
             ("Heat", "Energy crossing a boundary\nbecause of a temperature difference", cfg.HEAT, boundary))
    previous = None
    for k, (title, line, color, icon) in enumerate(specs):
        if previous is not None:
            scene.play(FadeOut(previous), run_time=0.35)
        card = word_card(title, line, color, icon).move_to([0, 0.25, 0])
        scene.play(FadeIn(card[0], scale=1.05), FadeIn(card[1], shift=LEFT * 0.1), run_time=0.9)
        scene.wait(4.0 if k < 2 else 1.0)
        previous = card

    # --- 5. an object holds internal energy; heat is energy in transit --------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(previous), run_time=0.6)
    wrong = txt("A hot object contains heat", cfg.FONT["section"], cfg.WHITE).move_to([0, 1.3, 0])
    scene.play(FadeIn(wrong), run_time=0.6)
    bad = wrong[-4:]
    cut = strike(bad)
    scene.play(Create(cut), bad.animate.set_color(cfg.RED), run_time=0.6)
    right = txt("It contains internal energy", cfg.FONT["section"], cfg.PROP).move_to(wrong)
    transit = txt("heat = energy in transit", cfg.FONT["section"], cfg.HEAT)
    flow = heat_arrow([-3.2, -1.7, 0], [3.2, -1.7, 0], 0.12)
    transit.next_to(flow, DOWN, buff=0.3)
    swap(scene, VGroup(wrong, cut), right, run_time=0.85)
    scene.play(flow.grow_in(), FadeIn(transit), run_time=1.0)
    finish(scene, t, fill=lambda s: [Indicate(transit, color=cfg.HEAT, scale_factor=1.05)])
