"""Scene 15 — Two dials: angle and length (the answer to the lesson's
question). Left: the plane with the house (gold, faint original) and its
image under the multiplier w (green), plus a faint green grid carried along
by w. Right: two dials that set w — an angle dial (a circle with a rose needle
and arc, live readout "arg w") and a length dial (an orange bar meter, live
readout "|w|"). Only the angle dial turns: to 60°, and the house rotates 60°
at full size. Angle back to 0, only the length dial: to 1.5, and the house
grows, facing the same way. Both: to 1.3 at 135°; the house turns and
grows at once, and the carried grid stays a grid of squares — "squares stay
squares", "angles inside unchanged". The dials leave and the answer
arrives: boxed |zw| = |z||w| (green) and arg(zw) = arg z + arg w (rose),
"lengths multiply · angles add". Finally both dials go to i — length 1,
angle 90° — and the house makes a quarter turn; the closing line "complex
multiplication is geometry disguised as algebra". Values from
``complex_models.DIALS``.
"""

from manim_scenes.complex_props import *

D = pm.DIALS
CENTER = np.array([-3.3, -0.75, 0.0])
UNIT = 0.9
DIAL_AT = np.array([2.3, 0.85, 0.0])
BAR_AT = np.array([5.9, 0.85, 0.0])
PANEL_X = 4.2
I_LEN, I_DEG = abs(1j), pm.arg_deg(1j)


class Scene15TwoDials(Scene):
    def construct(self) -> None:
        play_scene(self)


def make_plane() -> ComplexPlane:
    return ComplexPlane(CENTER, UNIT, (-4.3, 3.6), (-1.4, 3.6), ticks=(-2, 2), i_ticks=(2,))


def angle_dial(deg: ValueTracker) -> VGroup:
    """A circular dial: rim, zero tick, live rose needle and arc."""
    radius = 1.05
    rim = Circle(radius=radius, stroke_color=cfg.MUTED, stroke_width=3).move_to(DIAL_AT)
    zero = Line(DIAL_AT + RIGHT * (radius - 0.18), DIAL_AT + RIGHT * (radius + 0.12), stroke_color=cfg.WHITE,
                stroke_width=3)

    def build():
        a = deg.get_value() * pm.DEG
        tip = DIAL_AT + radius * 0.92 * np.array([np.cos(a), np.sin(a), 0.0])
        needle = Line(DIAL_AT, tip, stroke_color=cfg.ANGLE, stroke_width=7)
        hub = Dot(DIAL_AT, radius=0.07, color=cfg.ANGLE)
        sweep = a if abs(a) > 1e-3 else 1e-3
        arc = Arc(radius=0.45, start_angle=0, angle=sweep, arc_center=DIAL_AT, stroke_color=cfg.ANGLE, stroke_width=5)
        return VGroup(arc, needle, hub)
    return VGroup(rim, zero, live(VGroup(), build))


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "15", "Two dials: angle and length")
    plane = make_plane()
    r = ValueTracker(1.0)
    deg = ValueTracker(0.0)
    w = lambda: D.w(r.get_value(), deg.get_value())             # noqa: E731

    # --- 0. the house and two dials -------------------------------------------------------------------------------------------
    base = house(plane, 1, cfg.ZVEC)
    base.set_opacity(0.35)
    image = house(plane, w, cfg.OUT)
    grid = mapped_grid(plane, w, reach=2, color=cfg.OUT, opacity=0.3)
    dial = angle_dial(deg)
    meter = bar_meter(lambda: r.get_value(), 2.0, at=BAR_AT, height=2.1, width=0.6, color=cfg.WVEC)
    a_read = readout(r"\arg w =", lambda: deg.get_value(), 0, " ", cfg.ANGLE, size=40)
    a_read.number.unit = r"^{\circ}"
    a_read.number.set_value(0.0)
    l_read = readout(r"|w| =", lambda: r.get_value(), 2, " ", cfg.WVEC, size=40)
    a_read.move_to(DIAL_AT + DOWN * 1.75)
    l_read.move_to(BAR_AT + DOWN * 1.75)
    names = VGroup(txt("angle", cfg.FONT["small"], cfg.ANGLE).move_to(DIAL_AT + UP * 1.6),
                   txt("length", cfg.FONT["small"], cfg.WVEC).move_to(BAR_AT + UP * 1.6))
    scene.play(FadeIn(plane.group), run_time=0.9)
    scene.play(FadeIn(base), FadeIn(image), FadeIn(grid), run_time=1.0)
    scene.play(FadeIn(dial), FadeIn(names[0]), FadeIn(a_read), run_time=1.0)
    play_in(scene, t, 1, FadeIn(meter), FadeIn(names[1]), FadeIn(l_read), run_time=1.0)

    # --- 1. angle only ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(deg.animate.set_value(D.angle_only), run_time=2.6)
    play_in(scene, t, 2, Indicate(names[0], color=cfg.ANGLE), run_time=0.9)

    # --- 2. length only ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(deg.animate.set_value(0.0), run_time=1.0)
    scene.play(r.animate.set_value(D.length_only), run_time=2.4)
    play_in(scene, t, 3, Indicate(names[1], color=cfg.WVEC), run_time=0.9)

    # --- 3. both: turn and scale at once ---------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    r_both, deg_both = D.both
    keep = VGroup(txt("squares stay squares", cfg.FONT["small"], cfg.OUT),
                  txt("angles inside unchanged", cfg.FONT["small"], cfg.OUT)).arrange(DOWN, buff=0.25)
    keep.move_to([PANEL_X, -2.75, 0])
    scene.play(r.animate.set_value(r_both), deg.animate.set_value(deg_both), run_time=3.2)
    scene.play(FadeIn(keep[0], shift=UP * 0.1), run_time=0.8)
    scene.wait(1.4)
    play_in(scene, t, 4, FadeIn(keep[1], shift=UP * 0.1), run_time=0.8)

    # --- 4. the answer: lengths multiply, angles add --------------------------------------------------------------------------------
    beat(scene, t, 4)
    gauges = VGroup(dial, meter, a_read, l_read, names, keep)
    for m in gauges.get_family():
        m.clear_updaters()
    scene.play(FadeOut(gauges), run_time=0.7)
    times = eq([r"\times", r"\ w"], cfg.FONT["section"], cfg.WHITE)
    paint(times, {1: cfg.WVEC}).move_to([PANEL_X, 2.7, 0])
    mod_rule = boxed(eq(r"|zw| = |z|\,|w|", cfg.FONT["section"], cfg.OUT), color=cfg.OUT).move_to([PANEL_X, 1.35, 0])
    arg_rule = boxed(eq(r"\arg(zw) = \arg z + \arg w", cfg.FONT["body"], cfg.ANGLE), color=cfg.ANGLE)
    fit_width(arg_rule, 6.6)
    arg_rule.move_to([PANEL_X, -0.1, 0])
    motto = txt("lengths multiply · angles add", cfg.FONT["small"], cfg.RESULT).move_to([PANEL_X, -1.35, 0])
    scene.play(FadeIn(times), run_time=0.6)
    scene.play(FadeIn(mod_rule, scale=1.05), run_time=1.0)
    scene.wait(0.8)
    scene.play(FadeIn(arg_rule, scale=1.05), run_time=1.0)
    play_in(scene, t, 5, FadeIn(motto, shift=UP * 0.1), run_time=0.9)

    # --- 5. i = length 1, angle 90° -----------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    i_is = eq([r"i", rf"= 1\ \text{{at}}\ {deg_tex(I_DEG)}"], cfg.FONT["section"], cfg.WHITE)
    paint(i_is, {0: cfg.WVEC}).move_to([PANEL_X, -2.45, 0])
    i_is[1].set_color(cfg.ANGLE)
    scene.play(FadeIn(i_is, shift=UP * 0.1), r.animate.set_value(I_LEN), deg.animate.set_value(I_DEG), run_time=2.4)
    scene.wait(1.0)
    hero = txt("Complex multiplication is\ngeometry disguised as algebra", cfg.FONT["body"], cfg.RESULT)
    hero.move_to([0.6, -2.95, 0])
    scene.play(FadeOut(VGroup(i_is, motto)), run_time=0.5)
    scene.play(FadeIn(hero, shift=UP * 0.1), run_time=1.0)
    finish(scene, t, fill=lambda s: [Indicate(hero, color=cfg.RESULT, scale_factor=1.03)])
