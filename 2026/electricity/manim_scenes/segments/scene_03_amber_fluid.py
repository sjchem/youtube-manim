"""Scene 03 — amber and an invisible fluid. A golden amber rod turns on a 3D
stage while a cloth rubs it; bits of straw on the floor leap up and cling.
The Greek word ἤλεκτρον morphs toward "electricity". William Gilbert's
portrait (1600) beside a big question mark. Two glass vessels exchange a
glowing fluid (labelled as the old idea it was), then Benjamin Franklin's
portrait with "+ excess" and "− deficiency" on the two vessels, and a rose
arrow from + to − that hints at the convention to come.
"""

from manim_scenes.common import *

N_BITS = 9


class Scene03AmberFluid(Scene):
    def construct(self) -> None:
        play_scene(self)


def vessel(at, level: "Knob", color: str = cfg.STATE, width: float = 2.0, height: float = 2.6) -> VGroup:
    """A glass beaker whose glowing fluid level follows ``level`` (0..1)."""
    at = np.asarray(at, dtype=float)
    outline = VMobject(stroke_color=cfg.GLASS, stroke_width=5, fill_opacity=0)
    outline.set_points_as_corners([at + [-width / 2, height / 2, 0], at + [-width / 2, -height / 2, 0],
                                   at + [width / 2, -height / 2, 0], at + [width / 2, height / 2, 0]])
    fluid = Rectangle(width=width - 0.12, height=0.01, stroke_width=0, fill_color=color, fill_opacity=0.55)
    shine = Rectangle(width=width - 0.12, height=0.01, stroke_width=0, fill_color=color, fill_opacity=0.18)

    def fit(_m=None):
        h = max((height - 0.1) * level.value, 0.01)
        fluid.stretch_to_fit_height(h).move_to(at + [0, -height / 2 + 0.05 + h / 2, 0])
        shine.stretch_to_fit_height(h + 0.25).move_to(fluid)

    fit()
    fluid.add_updater(fit)
    return VGroup(shine, fluid, outline)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "03", "Amber and an invisible fluid")
    rub, lift = Knob(0.0), Knob(0.0)
    stage = Stage((0.6, -0.6, 0.0), zoom=1.3, yaw=-0.35, pitch=0.35, sway=0.03)
    floor(stage, -1.2, reach=5.0, opacity=0.18)
    rod_y = 1.0
    amber = Drum(np.array([0.0, rod_y, 0.0]), 0.32, 2.4, cfg.AMBER, axis=(1, 0, 0), sectors=6,
                 stripe=mu.mix(cfg.AMBER, cfg.WHITE, 0.35), rim=mu.mix(cfg.AMBER, cfg.WHITE, 0.5),
                 spin=lambda: 0.4 * np.sin(rub.value))
    cloth = Block(lambda: np.array([1.2 * np.sin(rub.value), rod_y, 0.0]), (0.9, 0.82, 0.82), cfg.FELT)
    rng = np.random.default_rng(cfg.SEED + 30)
    xs = np.linspace(-2.0, 2.0, N_BITS) + rng.normal(0, 0.12, N_BITS)
    zs = rng.uniform(-0.6, 0.6, N_BITS)
    delays = rng.uniform(0, 0.45, N_BITS)

    def bit_pos(k):
        a = np.clip((lift.value - delays[k]) / 0.55, 0, 1)
        a = a * a * (3 - 2 * a)
        y = -1.12 + a * (rod_y - 0.36 + 1.12)
        return np.array([xs[k], y, zs[k] * (1 - a)])

    bits = [Block(lambda k=k: bit_pos(k), (0.34, 0.05, 0.08), "#E8D9A0", heading=float(rng.uniform(0, 3)))
            for k in range(N_BITS)]
    stage.add_body(amber, cloth, *bits)
    show(scene, stage, 1.0)
    scene.play(rub.to(stage, 6 * PI, rate_func=linear), run_time=3.2)
    scene.play(stage.fade(cloth, 0.0), run_time=0.5)
    when = chip("about 600 BC", cfg.AMBER).move_to(UP * 2.9 + RIGHT * 4.4)
    scene.play(lift.to(stage, 1.0, rate_func=linear), FadeIn(when), run_time=2.0)
    pull = caption("rubbed amber pulls on light objects", cfg.AMBER)
    scene.play(FadeIn(pull), *stage.turn(yaw=0.0), run_time=1.6)

    # --- 2. elektron ---------------------------------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, stage, 0.6, FadeOut(pull), FadeOut(when))
    greek = result_label("ἤλεκτρον", cfg.AMBER, 96).move_to(UP * 0.9)
    gloss = txt("elektron  =  amber", cfg.FONT["body"], cfg.WHITE).next_to(greek, DOWN, buff=0.4)
    scene.play(FadeIn(greek, scale=1.1), run_time=0.9)
    scene.play(FadeIn(gloss, shift=UP * 0.1), run_time=0.7)
    name = result_label("electricity", cfg.GOLD, cfg.FONT["title"]).move_to(DOWN * 2.6)
    arrow = Arrow(gloss.get_bottom() + DOWN * 0.1, name.get_top() + UP * 0.1, buff=0.05, color=cfg.MUTED, stroke_width=5)
    scene.play(GrowArrow(arrow), FadeIn(name), run_time=1.0)

    # --- 3. Gilbert ----------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.5)
    gilbert = portrait("gilbert", "William Gilbert", pm.HISTORY["gilbert"], height=4.0).move_to(LEFT * 3.6 + UP * 0.3)
    scene.play(FadeIn(gilbert, shift=RIGHT * 0.2), run_time=1.0)
    study = VGroup(txt("electric effects", cfg.FONT["body"], cfg.E_FIELD), txt("magnetic effects", cfg.FONT["body"], cfg.B_FIELD))
    study.arrange(DOWN, buff=0.4).move_to(RIGHT * 3.4 + UP * 1.4)
    scene.play(LaggedStart(*[FadeIn(s, shift=LEFT * 0.15) for s in study], lag_ratio=0.4), run_time=1.2)
    what = result_label("but what is it?", cfg.RED, cfg.FONT["section"]).move_to(RIGHT * 3.4 + DOWN * 1.0)
    scene.play(FadeIn(what, scale=1.1), run_time=0.8)

    # --- 4. The fluid ------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.5)
    left, right = Knob(0.5), Knob(0.5)
    jar_l = vessel(LEFT * 3.2 + DOWN * 0.2, left, cfg.STATE)
    jar_r = vessel(RIGHT * 3.2 + DOWN * 0.2, right, cfg.STATE)
    tube_line = Line(LEFT * 2.2 + DOWN * 1.2, RIGHT * 2.2 + DOWN * 1.2, stroke_color=cfg.GLASS, stroke_width=8)
    idea = chip("an 18th-century idea", cfg.MUTED).move_to(UP * 2.6)
    fluid_cap = caption("an invisible electric fluid?", cfg.STATE)
    scene.play(FadeIn(jar_l), FadeIn(jar_r), Create(tube_line), FadeIn(idea), run_time=1.0)
    scene.play(FadeIn(fluid_cap), left.to(jar_l, 0.3), right.to(jar_r, 0.7), run_time=1.8)
    scene.play(left.to(jar_l, 0.5), right.to(jar_r, 0.5), run_time=1.4)

    # --- 5. Franklin: excess and deficiency ------------------------------------------------------------------
    beat(scene, t, 4)
    franklin = portrait("franklin", "Benjamin Franklin", "1740s", height=3.0).move_to(UP * 0.9)
    scene.play(FadeOut(idea), FadeOut(tube_line), FadeOut(fluid_cap), run_time=0.4)
    scene.play(FadeIn(franklin, shift=DOWN * 0.2), run_time=0.6)
    plus = VGroup(charge_sign("+", size=0.3), txt("excess", cfg.FONT["body"], cfg.POSITIVE)).arrange(RIGHT, buff=0.3)
    minus = VGroup(charge_sign("-", size=0.3), txt("deficiency", cfg.FONT["body"], cfg.ELECTRON)).arrange(RIGHT, buff=0.3)
    plus.next_to(jar_l, DOWN, buff=0.35)
    minus.next_to(jar_r, DOWN, buff=0.35)
    scene.play(left.to(jar_l, 0.85), right.to(jar_r, 0.2), FadeIn(plus), FadeIn(minus), run_time=1.8)
    scene.play(Indicate(plus, color=cfg.WHITE, scale_factor=1.05), Indicate(minus, color=cfg.WHITE, scale_factor=1.05),
               run_time=1.0)

    # --- 6. A convention is born ---------------------------------------------------------------------------
    beat(scene, t, 5)
    flow_y = min(franklin.get_bottom()[1], plus.get_bottom()[1], minus.get_bottom()[1]) - 0.5
    flow_arrow = field_arrow(LEFT * 1.6 + UP * flow_y, RIGHT * 1.6 + UP * flow_y, cfg.CURRENT, width=0.12, tip_len=0.4)
    scene.play(flow_arrow.grow_in(), run_time=1.0)
    hint = caption("a convention that outlived the idea", cfg.CURRENT)
    scene.play(FadeIn(hint), run_time=0.7)
    finish(scene, t, fill=lambda s: [Indicate(flow_arrow, color=cfg.WHITE, scale_factor=1.03)])
