"""Scene 21 — One application at a time: a circuit's waves, sound built
from rotating arrows, two quantum outcome probabilities, and a turning sprite.
Quantum arithmetic is replaced by two labelled probability bars; the
amplitude-to-probability rule stays in narration. All data come from APPS.
"""

from manim_scenes.lesson_flow import *

Ap = pm.APPS
LEFT_C = np.array([-5.2, -0.4, 0.0])
WAVE_X0 = -2.6
WAVE_W = 4.4                 # screen width of one period
TITLE_AT = np.array([5.9, 3.25, 0.0])


class Scene21Applications(Scene):
    def construct(self) -> None:
        play_scene(self)


def note(text: str) -> Text:
    return txt(text, cfg.FONT["tiny"], cfg.MUTED).move_to([0, -3.45, 0])


def trace(points: Callable[[], list], color: str, width: float = 5) -> Mobject:
    def build():
        pts = points()
        if len(pts) < 2:
            pts = [pts[0], pts[0] + RIGHT * 1e-3]
        return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(pts)
    return live(VMobject(), build)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "21", "Where complex numbers work")

    # --- 0. four places -----------------------------------------------------------------------------------------------------
    names = VGroup(chip("AC circuits", cfg.ZVEC, cfg.FONT["body"]), chip("signals", cfg.WVEC, cfg.FONT["body"]),
                   chip("quantum", cfg.IMAG, cfg.FONT["body"]), chip("graphics", cfg.OUT, cfg.FONT["body"]))
    names.arrange(RIGHT, buff=0.45).move_to([0, 0, 0])
    play_in(scene, t, 1, LaggedStart(*[FadeIn(n, shift=UP * 0.1) for n in names], lag_ratio=0.25), run_time=1.6)

    # --- 1. AC circuits: phasors ------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    plane = ComplexPlane(LEFT_C, 1.6, (-1.3, 1.3), (-1.3, 1.3), grid=False, names=False)
    tau = ValueTracker(0.0)
    phi = Ap.phase_deg * pm.DEG
    angle = lambda: 2 * PI * tau.get_value() + PI / 2                          # noqa: E731  (starts pointing up)
    v = lambda: cmath.exp(1j * angle())                                        # noqa: E731
    cur = lambda: Ap.current_amp * cmath.exp(1j * (angle() - phi))             # noqa: E731
    v_arrow = plane.arrow(v, cfg.ZVEC)
    i_arrow = plane.arrow(cur, cfg.WVEC)
    lag = angle_arc(plane, lambda: angle() - phi, angle, radius=0.45, color=cfg.ANGLE, width=6)
    axis = Line([WAVE_X0, LEFT_C[1], 0], [WAVE_X0 + 2 * WAVE_W + 0.2, LEFT_C[1], 0], stroke_color=cfg.MUTED, stroke_width=2)

    def wave(f, upto):
        n = max(2, int(80 * upto))
        return [np.array([WAVE_X0 + WAVE_W * s, LEFT_C[1] + plane.unit * f(2 * PI * s + PI / 2).imag, 0])
                for s in np.linspace(0, upto, n)]
    v_wave = trace(lambda: wave(lambda a: cmath.exp(1j * a), tau.get_value()), cfg.ZVEC)
    i_wave = trace(lambda: wave(lambda a: Ap.current_amp * cmath.exp(1j * (a - phi)), tau.get_value()), cfg.WVEC, 4)
    link = live(VGroup(), lambda: DashedLine(plane.p(v()), [WAVE_X0 + WAVE_W * tau.get_value(), plane.p(v())[1], 0],
                                             stroke_color=cfg.ZVEC, stroke_width=2, stroke_opacity=0.6, dash_length=0.1))
    tags = VGroup(VGroup(eq("V", cfg.FONT["body"], cfg.ZVEC), txt("voltage", cfg.FONT["small"], cfg.ZVEC)).arrange(RIGHT),
                  VGroup(eq("I", cfg.FONT["body"], cfg.WVEC), txt("current", cfg.FONT["small"], cfg.WVEC)).arrange(RIGHT),
                  eq(rf"\text{{phase }}\varphi = {deg_tex(Ap.phase_deg)}", cfg.FONT["body"], cfg.ANGLE))
    tags[0].move_to([-3.9, 2.55, 0])
    tags[1].move_to([-0.9, 2.55, 0])
    tags[2].move_to([2.5, 2.55, 0])
    scheme = note("schematic: one phasor per wave, illustrative phase")
    scene.play(FadeOut(names[1:]), names[0].animate.move_to(TITLE_AT), run_time=0.8)
    scene.play(FadeIn(plane.group), Create(axis), FadeIn(scheme), run_time=0.8)
    scene.add(v_arrow)
    scene.play(v_arrow.grow_in(), FadeIn(tags[0]), run_time=0.7)
    scene.add(v_wave, link)
    scene.play(tau.animate(rate_func=linear).set_value(0.9), run_time=4.0)
    scene.add(i_arrow, lag, i_wave)
    scene.play(i_arrow.grow_in(), FadeIn(tags[1]), FadeIn(tags[2]), run_time=0.8)
    play_in(scene, t, 2, tau.animate(rate_func=linear).set_value(2.0), run_time=5.0)

    # --- 2. signals: turning arrows add up to a wave -----------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.7)
    tau.set_value(0.0)
    r0 = 1.55
    centre = LEFT_C + RIGHT * 0.3

    def chain(s: float) -> list[complex]:
        tips, z = [0j], 0j
        for k, a in Ap.fourier:
            z += r0 * a * cmath.exp(1j * (k * 2 * PI * s + PI / 2 * 0))
            tips.append(z)
        return tips

    def build_chain():
        tips = chain(tau.get_value())
        g = VGroup()
        for (k, _), a, b in zip(Ap.fourier, tips[:-1], tips[1:]):
            g.add(VecArrow(centre + np.array([a.real, a.imag, 0]), centre + np.array([b.real, b.imag, 0]),
                           [cfg.ZVEC, cfg.WVEC, cfg.OUT][len(g) % 3], width=0.06, tip_len=0.18, live=False))
        return g
    arrows = live(VGroup(), build_chain)
    tip = lambda s: chain(s)[-1]                                                     # noqa: E731
    sig = trace(lambda: [np.array([WAVE_X0 + 0.6 + WAVE_W * s, centre[1] + tip(s).imag, 0])
                         for s in np.linspace(0, tau.get_value(), max(2, int(220 * tau.get_value())))], cfg.WVEC)
    link2 = live(VGroup(), lambda: DashedLine(centre + np.array([tip(tau.get_value()).real, tip(tau.get_value()).imag, 0]),
                                              [WAVE_X0 + 0.6 + WAVE_W * tau.get_value(),
                                               centre[1] + tip(tau.get_value()).imag, 0],
                                              stroke_color=cfg.WVEC, stroke_width=2, stroke_opacity=0.6, dash_length=0.1))
    title = chip("signals", cfg.WVEC, cfg.FONT["body"]).move_to(TITLE_AT)
    speeds = eq(r"\text{speeds } " + ",\\ ".join(str(k) for k, _ in Ap.fourier), cfg.FONT["body"], cfg.WVEC)
    speeds.move_to([3.6, 2.5, 0])
    scheme2 = note("illustrative: three harmonics heading toward a square wave")
    scene.play(FadeIn(title), FadeIn(arrows), FadeIn(scheme2), FadeIn(speeds), run_time=0.8)
    scene.add(sig, link2)
    play_in(scene, t, 3, tau.animate(rate_func=linear).set_value(1.25), run_time=7.5)

    # --- 3. Two possible quantum measurement outcomes, shown as probabilities.
    beat(scene, t, 3)
    clear(scene, run_time=0.7)
    title = chip("quantum", cfg.IMAG, cfg.FONT["body"]).move_to(TITLE_AT)
    scheme3 = note("two possible outcomes · illustrative quantum state")
    scene.play(FadeIn(title), FadeIn(scheme3), run_time=0.7)
    for k, (prob, color, label) in enumerate(zip(Ap.probabilities, (cfg.REAL, cfg.IMAG), ("outcome A", "outcome B"))):
        x = -3.0 + 6.0 * k
        outline = Rectangle(width=2.2, height=3.0, stroke_color=cfg.MUTED, stroke_width=2).move_to([x, 0, 0])
        bar = Rectangle(width=2.2, height=3.0 * prob, stroke_width=0, fill_color=color, fill_opacity=0.75)
        bar.align_to(outline, DOWN).set_x(x)
        name = txt(label, cfg.FONT["small"], color).move_to([x, -2.0, 0])
        percent = txt(f"{100*prob:.0f}%", cfg.FONT["section"], color).move_to([x, 2.2, 0])
        scene.play(Create(outline), GrowFromEdge(bar, DOWN), FadeIn(name), FadeIn(percent), run_time=1.0)
    total = txt("Two possibilities, 100% in total", cfg.FONT["body"], cfg.RESULT).move_to([0, -2.65, 0])
    scene.play(FadeIn(total), run_time=0.8)

    # --- 4. graphics: turn a sprite with one multiplication ------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.7)
    gp = ComplexPlane(np.array([-4.2, -1.6, 0]), 1.25, (-1.6, 2.8), (-0.9, 3.4), ticks=(), i_ticks=())
    turn = ValueTracker(0.0)
    ghost = house(gp, 1, cfg.MUTED)
    ghost.set_opacity(0.3)
    sprite = house(gp, lambda: cmath.exp(1j * turn.get_value() * pm.DEG), cfg.OUT)
    title = chip("graphics", cfg.OUT, cfg.FONT["body"]).move_to(TITLE_AT)
    rule = txt("Turn every point together", cfg.FONT["body"], cfg.OUT).move_to([3.4, 1.4, 0])
    fit_width(rule, 6.3)
    theta = eq(rf"\theta = {deg_tex(Ap.sprite_turn_deg)}", cfg.FONT["body"], cfg.ANGLE).move_to([3.4, 0.0, 0])
    each = txt("every point, one multiplication", cfg.FONT["small"], cfg.OUT).move_to([3.4, -1.2, 0])
    scene.play(FadeIn(title), FadeIn(gp.group), FadeIn(ghost), FadeIn(sprite), FadeIn(rule), run_time=0.8)
    scene.play(turn.animate.set_value(Ap.sprite_turn_deg), FadeIn(theta), run_time=1.6)
    scene.play(FadeIn(each, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda s: [turn.animate(rate_func=there_and_back).set_value(2 * Ap.sprite_turn_deg)])
