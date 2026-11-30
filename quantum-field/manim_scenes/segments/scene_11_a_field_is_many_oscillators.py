"""Scene 11 — a field is many oscillators. A 3D chain of fourteen polished
masses joined by live coil springs. One end is nudged and a wave runs down
the chain: the motion is the exact superposition of the chain's computed
normal modes. The beads crowd together into a continuous glowing string,
φ(x, t), and then φ(r, t). A guitar string shows its first three standing
modes, each wobbling at its own frequency, and their sum makes a shape. The
Fourier expansion writes itself with chips for wavelength, momentum and
frequency; beside each mode a small purple energy ladder appears ("each
mode is an oscillator"), and "quantize every mode" is boxed. A red line
crosses a grid of springs: an analogy for the mathematics, not literal
springs in space.
"""

from manim_scenes.common import *

N = 14
SPACING = 0.82


class Scene11AFieldIsManyOscillators(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "11", "A field is many oscillators")
    omegas, shapes = pm.chain_modes(N)
    start_shape = np.exp(-((np.arange(N) - 0.0) ** 2) / 1.6)       # a nudge at the left end
    coeffs = shapes.T @ start_shape
    clock, kick = Knob(0.0), Knob(0.0)
    speed = 2.6

    def displacement() -> np.ndarray:
        return kick.value * 2.4 * shapes @ (coeffs * np.cos(omegas * speed * clock.value))

    xs = (np.arange(N) - (N - 1) / 2) * SPACING
    stage = Stage((0.0, -0.3, 0.0), zoom=1.0, yaw=-0.3, pitch=0.3, sway=0.03)
    balls = [Ball(lambda i=i: np.array([xs[i], displacement()[i], 0.0]), 0.3, cfg.CYAN) for i in range(N)]
    springs = [Tube(lambda i=i: helix((xs[i] + 0.2, displacement()[i], 0), (xs[i + 1] - 0.2, displacement()[i + 1], 0),
                                      radius=0.09, turns=5, samples=90), cfg.METAL, width=4) for i in range(N - 1)]
    anchors = [Block((xs[0] - 0.55, 0, 0), (0.2, 1.4, 1.0), cfg.METAL), Block((xs[-1] + 0.55, 0, 0), (0.2, 1.4, 1.0), cfg.METAL)]
    stage.add_body(*anchors, *springs, *balls)
    drive(stage, clock, 1.0)
    show(scene, stage, 1.2)
    scene.play(*stage.turn(yaw=-0.15), run_time=2.4)

    # --- 1. A wave runs down the chain ----------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clock.value = 0.0
    scene.play(kick.to(stage, 1.0, rate_func=rush_from), run_time=0.4)
    play_in(scene, t, 2, *stage.turn(yaw=-0.25), run_time=4.4)

    # --- 2. The continuum limit: a field ----------------------------------------------------------------------------------------
    beat(scene, t, 2)
    fine = np.linspace(xs[0], xs[-1], 200)

    def wave_shape() -> np.ndarray:
        from scipy.interpolate import CubicSpline

        d = displacement()
        return np.column_stack([fine, CubicSpline(xs, d)(fine), np.zeros_like(fine)])

    string = Curve(wave_shape, cfg.FIELD, width=7)
    stage.add_body(string)
    hidden(string)
    scene.play(*stage_fade(stage, balls + springs, 0.0), stage.fade(string, 1.0), run_time=1.6)
    phi = eq(r"\phi(x, t)", 90, cfg.FIELD).move_to(UP * 2.7)
    scene.play(Write(phi), run_time=1.0)
    scene.wait(2.2)
    phi3 = eq(r"\phi(\mathbf{r}, t)", 90, cfg.FIELD).move_to(UP * 2.7)
    three = txt("in three dimensions", cfg.FONT["small"], cfg.MUTED).next_to(phi3, DOWN, buff=0.25)
    play_in(scene, t, 3, fade_through(phi, phi3), FadeIn(three), run_time=1.0)

    # --- 3. A guitar string: modes ---------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, stage, 0.6, FadeOut(phi3), FadeOut(three))
    gclock = Knob(0.0)
    holder = VGroup()
    scene.add(holder)
    drive(holder, gclock, 1.0)
    left_x, right_x = -6.0, -1.6
    rows = []
    for j, y in zip((1, 2, 3), (2.3, 0.8, -0.7)):
        line = always_redraw(lambda j=j, y=y: wave_curve(
            lambda x: 0.7 * pm.string_mode(j, (x - left_x) / (right_x - left_x)) * np.cos(2.2 * j * gclock.value),
            left_x, right_x, cfg.FIELD, y0=y, width=6))
        pins = VGroup(Dot([left_x, y, 0], radius=0.07, color=cfg.WHITE), Dot([right_x, y, 0], radius=0.07, color=cfg.WHITE))
        tag = eq(f"n={j}", cfg.FONT["small"], cfg.MUTED).next_to([right_x, y, 0], RIGHT, buff=0.3)
        rows.append(VGroup(line, pins, tag))
    for row in rows:
        scene.play(FadeIn(row), run_time=0.7)
    total = always_redraw(lambda: wave_curve(
        lambda x: 0.55 * sum(a * pm.string_mode(j, (x - 2.0) / 5.0) * np.cos(2.2 * j * gclock.value)
                             for j, a in ((1, 1.0), (2, 0.6), (3, 0.4))), 2.0, 7.0, cfg.WHITE, y0=0.8, width=6))
    plus = eq(r"\sum", 90, cfg.MUTED).move_to(RIGHT * 1.05 + UP * 0.8)
    scene.play(FadeIn(plus), FadeIn(total), run_time=1.0)
    any_shape = txt('superposition', cfg.FONT["body"], cfg.WHITE).move_to(DOWN * 3.0)
    play_in(scene, t, 4, FadeIn(any_shape), run_time=0.7)

    # --- 4. Fourier modes of a free field -----------------------------------------------------------------------------------------
    beat(scene, t, 4)
    fourier = eq(r"\phi(\mathbf{r}, t) = \sum_{\mathbf{k}} \big(\text{mode } \mathbf{k}\big)", cfg.FONT["section"], cfg.WHITE)
    fourier.move_to(DOWN * 1.8)
    traits = VGroup(chip("wavelength", cfg.CYAN, cfg.FONT["small"]), chip("momentum", cfg.CYAN, cfg.FONT["small"]),
                    chip("frequency", cfg.CYAN, cfg.FONT["small"])).arrange(RIGHT, buff=0.4).move_to(DOWN * 3.0)
    scene.play(FadeOut(any_shape), FadeOut(plus), FadeOut(total), run_time=0.4)
    scene.play(Write(fourier), run_time=1.0)
    play_in(scene, t, 5, LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in traits], lag_ratio=0.4), run_time=1.6)

    # --- 5. Each mode is an oscillator ------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    ladders = VGroup()
    for row, y in zip(rows, (2.3, 0.8, -0.7)):
        small = ladder(4, x0=-0.6, x1=0.6, y0=-0.62, step=0.36, labels=False, width=5)
        small.move_to([3.0, y, 0])
        arrow = Arrow([1.0, y, 0], [2.2, y, 0], buff=0, color=cfg.MUTED, stroke_width=4)
        ladders.add(VGroup(arrow, small))
    osc = txt("each mode: an oscillator", cfg.FONT["body"], cfg.FIELD).move_to(RIGHT * 4.6 + UP * 3.0)
    scene.play(FadeOut(fourier), FadeOut(traits), LaggedStart(*[FadeIn(l, shift=LEFT * 0.2) for l in ladders], lag_ratio=0.3),
               FadeIn(osc), run_time=1.8)
    quant = boxed(txt('quantized modes', cfg.FONT["body"], cfg.FIELD), cfg.FIELD).move_to(DOWN * 2.8)
    play_in(scene, t, 6, FadeIn(quant, scale=1.05), run_time=0.9)

    # --- 6. Only an analogy ------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    for row in rows:
        row[0].clear_updaters()
    scene.play(FadeOut(VGroup(*rows, ladders, osc, quant)), run_time=0.6)
    grid = VGroup()
    for i in range(6):
        for j in range(4):
            p = np.array([-2.5 + i, -1.3 + j * 0.9, 0])
            grid.add(Dot(p, radius=0.1, color=cfg.CYAN))
            if i < 5:
                grid.add(VMobject(stroke_color=cfg.METAL, stroke_width=3).set_points_as_corners(
                    [p + RIGHT * (0.12 + 0.76 * s) + UP * 0.1 * np.sin(18 * s) for s in np.linspace(0, 1, 30)]))
            if j < 3:
                grid.add(VMobject(stroke_color=cfg.METAL, stroke_width=3).set_points_as_corners(
                    [p + UP * (0.12 + 0.66 * s) + RIGHT * 0.1 * np.sin(18 * s) for s in np.linspace(0, 1, 30)]))
    grid.scale(1.6).move_to(UP * 0.5)
    scene.play(FadeIn(grid), run_time=0.8)
    no = Line(grid.get_corner(DL), grid.get_corner(UR), stroke_color=cfg.RED, stroke_width=10)
    analogy = chip('mathematical analogy', cfg.FIELD, cfg.FONT["body"]).move_to(DOWN * 2.6)
    scene.play(Create(no), FadeIn(analogy), run_time=0.9)
    finish(scene, t, fill=lambda s: [Indicate(analogy, color=cfg.WHITE, scale_factor=1.04, run_time=s)])
