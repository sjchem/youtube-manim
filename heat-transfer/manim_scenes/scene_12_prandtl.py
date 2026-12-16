"""Scene 12 — The Prandtl number. A race in water, two columns side by side:
on the left a sliding wall (grey, striped, moving right) at the bottom spreads
momentum upward as gold arrows u = erfc(y / 2√(νt)); on the right a hot wall
spreads warmth upward as cells coloured by θ = erfc(y / 2√(αt)). Dashed lines
mark each 99 % depth; both run on one clock (water: ν = 1.0 × 10⁻⁶,
α = 1.4 × 10⁻⁷ m²/s, from the model). "Which reaches further?" with a countdown.
The race runs: momentum reaches 2.64 times deeper (boxed), "ν ≈ 7α". The
definition arrives painted and boxed: Pr = ν/α = μc_p/k, "how fast momentum
spreads ÷ how fast heat spreads". Finally a long plate with its velocity layer
(gold, fixed) and the computed thermal layer (dashed coral over warm bands)
for four fluids in turn, the edge morphing between them: liquid sodium
(Pr ≈ 0.01, reactor coolant: δ_t ≈ 7.7δ, clipped at the top of the frame),
air (0.7: 1.15δ), water (7: 0.50δ), process oil (1600: 0.08δ, a thin skin).
"""

from manim_scenes.lesson_flow import *

B = hm.BLASIUS
RACE = hm.RACE
W = hm.WATER
COL_BOTTOM, COL_TOP = -2.75, 2.35
DEPTH_END = 4.6                  # screen depth of the momentum front at the end of the race
PLATE = BoundaryPlate(x0=-6.4, y0=-2.55, length=9.4, scale=1.5 / B.eta99)
CAP = 4.9
CAP_Y = -3.35
FLUID_NOTES = {"liquid sodium": "reactor coolant"}


class Scene12Prandtl(Scene):
    def construct(self) -> None:
        play_scene(self)


def column(cx: float, kind: str, s: Knob) -> VGroup:
    """One race lane: a wall at the bottom and the disturbance spreading up."""
    width = 3.0
    box = Rectangle(width=width, height=COL_TOP - COL_BOTTOM, stroke_color=cfg.MUTED, stroke_width=2,
                    fill_color=cfg.PANEL, fill_opacity=0.85).move_to([cx, (COL_TOP + COL_BOTTOM) / 2, 0])
    wall_color = cfg.STEEL if kind == "momentum" else cfg.HOT
    wall = Rectangle(width=width, height=0.24, stroke_width=0, fill_color=wall_color, fill_opacity=1)
    wall.move_to([cx, COL_BOTTOM - 0.12, 0])
    diffusivity = W.nu if kind == "momentum" else W.alpha
    end = DEPTH_END * math.sqrt(diffusivity / W.nu)     # screen depth at the end, ∝ √(D t)

    def depth():
        return max(end * math.sqrt(max(s(), 0.0)), 1e-3)

    def profile(y):
        return float(hm.erfc(y * RACE.eta99 / depth()))

    if kind == "momentum":
        def build():
            group = VGroup()
            for k in range(14):
                y = 0.17 + k * 0.33
                length = 2.4 * profile(y)
                if length > 0.04:
                    group.add(Line([cx - 1.25, COL_BOTTOM + y, 0], [cx - 1.25 + length, COL_BOTTOM + y, 0],
                                   stroke_color=cfg.VEL, stroke_width=5).add_tip(tip_length=min(0.18, length * 0.6),
                                                                               tip_width=0.16))
            return group
    else:
        def build():
            group = VGroup()
            n = 30
            for k in range(n):
                y = (k + 0.5) * (COL_TOP - COL_BOTTOM) / n
                group.add(Rectangle(width=width - 0.1, height=(COL_TOP - COL_BOTTOM) / n, stroke_width=0,
                                    fill_color=temp_color(profile(y)), fill_opacity=0.85 * profile(y))
                          .move_to([cx, COL_BOTTOM + y, 0]))
            return group

    body = live(VGroup(), build)
    color = cfg.VEL if kind == "momentum" else cfg.HOT

    def marker():
        y = COL_BOTTOM + min(depth(), COL_TOP - COL_BOTTOM)
        return DashedLine([cx - width / 2, y, 0], [cx + width / 2, y, 0], dash_length=0.14, color=color, stroke_width=4)

    front = live(VGroup(), marker)
    lane = VGroup(box, body, wall, front)
    lane.body, lane.front, lane.front_depth = body, front, depth
    return lane


def fluid_tag(name: str, pr: float) -> VGroup:
    value = fx(pr, 2) if pr < 0.1 else fx(pr, 1) if pr < 1 else rd.grouped(round(pr)) if pr > 100 else fx(pr, 0)
    words = name + (f" ({FLUID_NOTES[name]})" if name in FLUID_NOTES else "")
    return VGroup(txt(words, cfg.FONT["body"], cfg.WHITE),
                  eq(rf"\mathrm{{Pr}} \approx {value}", cfg.FONT["label"], cfg.DIMLESS)).arrange(RIGHT, buff=0.4)


def ratio_tag(pr: float) -> VGroup:
    return boxed(eq(rf"\delta_t \approx {fx(B.thickness_ratio(pr), 2)}\,\delta", cfg.FONT["label"], cfg.RESULT))


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "12", "The Prandtl number")
    s = Knob(0.0)
    lanes = VGroup(column(-4.6, "momentum", s), column(-1.0, "heat", s))
    names = VGroup(txt("sliding wall", cfg.FONT["small"], cfg.STEEL), txt("hot wall", cfg.FONT["small"], cfg.HOT))
    for name, lane in zip(names, lanes):
        name.next_to(lane[2], DOWN, buff=0.14)
    slide = VecArrow([-5.5, COL_BOTTOM - 0.12, 0], [-3.7, COL_BOTTOM - 0.12, 0], cfg.WHITE, width=0.05, tip_len=0.18,
                     glow=False)
    water = txt("both in water", cfg.FONT["body"], cfg.COLD).move_to([4.2, 2.6, 0])
    for lane in lanes:
        scene.add(lane[0], lane.body, lane[2], lane.front)
    scene.play(FadeIn(lanes[0][0]), FadeIn(lanes[1][0]), FadeIn(lanes[0][2]), FadeIn(lanes[1][2]), FadeIn(names),
               run_time=0.9)
    scene.add(slide)
    scene.play(slide.grow_in(), FadeIn(water), run_time=0.7)
    labels = VGroup(txt("momentum", cfg.FONT["body"], cfg.VEL), txt("heat", cfg.FONT["body"], cfg.HEAT))
    for label, lane in zip(labels, lanes):
        label.next_to(lane[0], UP, buff=0.15)
    scene.play(FadeIn(labels), run_time=0.6)
    scene.play(s.to(lanes, 0.03), run_time=2.0, rate_func=linear)
    same = txt("same time", cfg.FONT["body"], cfg.WHITE).move_to([4.2, 1.8, 0])
    play_in(scene, t, 1, FadeIn(same), run_time=0.6)

    # --- 1. predict -------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    ask = txt("Which reaches further?", cfg.FONT["section"], cfg.GOLD).move_to([3.9, 0.6, 0])
    fit_width(ask, 6.0)
    scene.play(FadeIn(ask), run_time=0.5)
    countdown(scene, [4.2, -0.9, 0], 3)
    cue(scene, t, beat_time(scene, 2) - 0.01)

    # --- 2. momentum, 2.64 times deeper; nu ≈ 7 alpha -----------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(ask), run_time=0.3)
    scene.play(s.to(lanes, 1.0), run_time=4.5, rate_func=smooth)
    span = DoubleArrow([1.2, COL_BOTTOM, 0], [1.2, COL_BOTTOM + DEPTH_END, 0], buff=0, color=cfg.VEL, stroke_width=4,
                       tip_length=0.2)
    deeper = boxed(eq(rf"{fx(RACE.water, 2)}\times\ \text{{deeper}}", cfg.FONT["label"], cfg.RESULT)).move_to([4.3, 0.1, 0])
    scene.play(GrowFromCenter(span), FadeIn(deeper, scale=1.05), run_time=0.8)
    seven = eq(r"\nu \approx 7\,\alpha", cfg.FONT["section"], cfg.WHITE).move_to([4.3, -1.4, 0])
    seven[0][0].set_color(cfg.VEL)
    seven[0][-1].set_color(cfg.PROP)
    play_in(scene, t, 3, FadeIn(seven), run_time=0.7)

    # --- 3. Pr = nu / alpha = mu c_p / k ---------------------------------------------------------------------------------
    beat(scene, t, 3)
    for lane in lanes:
        lane.body.clear_updaters()
        lane.front.clear_updaters()
    clear(scene, run_time=0.6)
    law = eq([r"\mathrm{Pr}", r"=", r"\frac{\nu}{\alpha}", r"=", r"\frac{\mu\, c_p}{k}"], cfg.FONT["hero"], cfg.WHITE)
    paint(law, {0: cfg.DIMLESS})
    law[2][0].set_color(cfg.VEL)
    law[2][2].set_color(cfg.PROP)
    box = boxed(law).move_to([0, 1.0, 0])
    scene.play(FadeIn(box, scale=1.05), run_time=0.9)
    scene.wait(1.6)
    meaning = VGroup(txt("how fast momentum spreads", cfg.FONT["body"], cfg.VEL),
                     Line(LEFT * 3.2, RIGHT * 3.2, color=cfg.MUTED, stroke_width=3),
                     txt("how fast heat spreads", cfg.FONT["body"], cfg.HEAT)).arrange(DOWN, buff=0.18).move_to([0, -1.7, 0])
    play_in(scene, t, 4, FadeIn(meaning, shift=UP * 0.1), run_time=0.8)

    # --- 4. the plate again: sodium, then air ----------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.6)
    slab = PLATE.plate()
    v_edge = PLATE.edge(B.eta99, cfg.VEL, 6)
    v_name = txt("velocity layer", cfg.FONT["small"], cfg.VEL).next_to(PLATE.p(1.0, B.eta99), RIGHT, buff=0.25)
    scene.play(FadeIn(slab), Create(v_edge), FadeIn(v_name), run_time=1.2)
    fluids = hm.PRANDTL
    state: dict[str, Mobject] = {}

    def show_fluid(k: int, first: bool = False) -> None:
        name, pr = fluids[k]
        edge = PLATE.edge(B.eta_t99(pr), cfg.HOT, 6, dashed=True, cap=CAP)
        bands = thermal_bands(PLATE, pr, cap=CAP, opacity=0.22)
        tag = fluid_tag(name, pr).move_to([0, 3.05, 0])
        fit_width(tag, 9.5)
        ratio = ratio_tag(pr).move_to([5.4, 1.6, 0])
        if first:
            scene.add(bands)
            scene.bring_to_front(slab, v_edge, v_name)
            scene.play(FadeIn(tag), FadeIn(bands), Create(edge), run_time=1.6)
            scene.play(FadeIn(ratio, scale=1.05), run_time=0.6)
        else:
            scene.play(FadeOut(state["tag"]), FadeOut(state["ratio"]), run_time=0.4)
            scene.play(FadeIn(tag), Transform(state["edge"], edge), Transform(state["bands"], bands), run_time=1.6)
            scene.play(FadeIn(ratio, scale=1.05), run_time=0.6)
            edge, bands = state["edge"], state["bands"]
        state.update(tag=tag, ratio=ratio, edge=edge, bands=bands)

    show_fluid(0, first=True)
    t_name = txt("thermal layer", cfg.FONT["small"], cfg.HOT).move_to([-1.6, 1.2, 0])
    far = txt("far thicker", cfg.FONT["body"], cfg.HOT).move_to([5.4, 0.6, 0])
    scene.play(FadeIn(t_name), FadeIn(far), run_time=0.6)
    scene.wait(2.6)
    scene.play(FadeOut(t_name), FadeOut(far), run_time=0.4)
    show_fluid(1)
    similar = txt("similar", cfg.FONT["body"], cfg.WHITE).move_to([5.4, 0.6, 0])
    play_in(scene, t, 5, FadeIn(similar), run_time=0.6)

    # --- 5. water, then a viscous oil ------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(similar), run_time=0.3)
    show_fluid(2)
    half = txt("about half", cfg.FONT["body"], cfg.WHITE).move_to([5.4, 0.6, 0])
    scene.play(FadeIn(half), run_time=0.5)
    scene.wait(3.4)
    scene.play(FadeOut(half), run_time=0.3)
    show_fluid(3)
    skin = txt("a thin skin", cfg.FONT["body"], cfg.HOT).move_to([5.4, 0.6, 0])
    scene.play(FadeIn(skin), run_time=0.5)
    finish(scene, t, fill=lambda s_: [Indicate(state["ratio"], color=cfg.RESULT, scale_factor=1.04)])
