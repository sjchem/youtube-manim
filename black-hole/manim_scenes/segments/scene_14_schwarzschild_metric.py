"""Scene 14 — the Schwarzschild metric. A purple dashed horizon circle with a
question mark: what makes this radius special? The Schwarzschild metric is
written large; a clock (time term, cyan), a ruler pointing inward (radial
term, blue) and an angle arc (angular term, muted) light up above the three
terms in turn. The full metric clears before a compact two-item legend and a computed plot of the two factors (1 − r_s/r) and
(1 − r_s/r)⁻¹ against r/r_s: far out both settle on 1 (green dashed line,
flat spacetime); at r = r_s one drops to zero (purple) and the other shoots
up (red arrow). Then a turning wireframe globe: longitude lines crowd at the
North Pole, yet a glowing walker crosses the pole smoothly — a coordinate
artefact. Chips name the better coordinates (Eddington–Finkelstein,
Kruskal–Szekeres) and the horizon is re-labelled: not a surface, not a wall of
matter — a causal boundary.
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene14SchwarzschildMetric(Scene):
    def construct(self) -> None:
        play_scene(self)


def ruler_icon(width: float = 1.3) -> VGroup:
    body = Rectangle(width=width, height=0.32, stroke_color=cfg.BLUE, stroke_width=3, fill_color=cfg.PANEL, fill_opacity=1)
    ticks = VGroup(*[Line([x, 0.16, 0], [x, 0.16 - (0.16 if k % 2 else 0.1), 0], stroke_color=cfg.BLUE, stroke_width=2)
                     for k, x in enumerate(np.linspace(-width / 2 + 0.1, width / 2 - 0.1, 9))])
    return VGroup(body, ticks)


def angle_icon(size: float = 0.9) -> VGroup:
    a = Line(ORIGIN, RIGHT * size, stroke_color=cfg.MUTED, stroke_width=4)
    b = Line(ORIGIN, size * np.array([np.cos(0.9), np.sin(0.9), 0]), stroke_color=cfg.MUTED, stroke_width=4)
    arc = Arc(radius=size * 0.55, start_angle=0, angle=0.9, stroke_color=cfg.MUTED, stroke_width=4)
    return VGroup(a, b, arc)


def play_scene(scene: Scene) -> None:
    t = start(scene, "14")

    # --- 0. What makes this radius special? ---------------------------------------------------------------------
    ring = DashedVMobject(Circle(radius=1.6, stroke_color=cfg.HORIZON, stroke_width=6), num_dashes=36).move_to(UP * 0.2)
    void = Circle(radius=0.5, stroke_width=0, fill_color=cfg.VOID, fill_opacity=1).move_to(UP * 0.2)
    mark = txt("?", 96, cfg.GOLD).move_to(UP * 0.2 + RIGHT * 2.6)
    scene.play(FadeIn(void), Create(ring), run_time=1.2)
    play_in(scene, t, 1, FadeIn(mark, scale=1.3), run_time=0.8)

    # --- 1. The Schwarzschild metric ---------------------------------------------------------------------------
    beat(scene, t, 1)
    metric = eq([r"ds^2 =", r"-\left(1-\frac{r_s}{r}\right)c^2dt^2", r"+\left(1-\frac{r_s}{r}\right)^{-1}dr^2",
                 r"+\,r^2 d\Omega^2"], cfg.FONT["section"])
    fit_width(metric, 14.0)
    metric.move_to(DOWN * 0.6)
    scene.play(FadeOut(VGroup(ring, void, mark)), run_time=0.5)
    play_in(scene, t, 2, Write(metric), run_time=2.6)

    # --- 2. Clocks, rulers, angles ---------------------------------------------------------------------------
    beat(scene, t, 2)
    icon_clock = clock_face(ORIGIN, 0.55, cfg.FAR_CLOCK, lambda: 2.2)
    icon_clock.hand.clear_updaters()
    icons = [icon_clock, ruler_icon(), angle_icon()]
    colors = (cfg.FAR_CLOCK, cfg.BLUE, cfg.MUTED)
    for icon, part, color in zip(icons, metric[1:], colors):
        icon.next_to(part, UP, buff=0.5)
        scene.play(part.animate.set_color(color), FadeIn(icon, shift=DOWN * 0.15), run_time=0.9)
        scene.wait(2.6)
    play_in(scene, t, 3, Wait(0.1), run_time=0.1)

    # --- 3. Far away: flat spacetime ---------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(*icons)), FadeOut(metric), run_time=0.8)
    axes = plot_axes((0, 10, 2), (0, 4, 1), x_length=8.6, y_length=4.0, at=DOWN * 0.7, x_label=r"r / r_s",
                     y_label="", x_ticks=(1, 5, 10), y_ticks=(1,))
    f = curve_on(axes, lambda x: 1 - 1 / x, 1.0, 10, cfg.FAR_CLOCK)
    g = curve_on(axes, lambda x: min(1 / (1 - 1 / x), 4.0), 1.334, 10, cfg.BLUE)
    one = DashedLine(axes.c2p(0, 1), axes.c2p(10, 1), color=cfg.GREEN, dash_length=0.15, stroke_width=3)
    flat = txt("flat far away", cfg.FONT["small"], cfg.GREEN).next_to(axes.c2p(8.6, 1), UP, buff=0.5)
    legend = VGroup(*[VGroup(Line(LEFT * 0.3, RIGHT * 0.3, stroke_color=color, stroke_width=5),
                            txt(name, cfg.FONT["small"], color)).arrange(RIGHT, buff=0.2)
                       for name, color in (("time term", cfg.FAR_CLOCK), ("radial term", cfg.BLUE))]).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
    legend.move_to(RIGHT * 3.3 + UP * 2.45)
    scene.play(Create(axes), FadeIn(legend), run_time=0.8)
    scene.play(Create(f), Create(g), run_time=1.6)
    play_in(scene, t, 4, Create(one), FadeIn(flat), run_time=0.8)

    # --- 4. At r = r_s: zero and infinity -----------------------------------------------------------------------
    beat(scene, t, 4)
    zero = glow_dot(axes.c2p(1, 0), cfg.HORIZON, 0.12)
    blow = VecArrow(axes.c2p(1.3, 3.0), axes.c2p(1.3, 4.25), cfg.WARNING, width=0.08)
    inf = eq(r"\infty", cfg.FONT["section"], cfg.WARNING).next_to(axes.c2p(1.3, 4.0), RIGHT, buff=0.4)
    rs_tag = eq(r"r = r_s", cfg.FONT["body"], cfg.HORIZON).next_to(zero, DOWN, buff=0.35).shift(RIGHT * 0.5)
    scene.play(FadeIn(zero, scale=2), FadeIn(rs_tag), run_time=0.8)
    play_in(scene, t, 5, blow.grow_in(), FadeIn(inf), run_time=1.0)

    # --- 5. A flaw in the coordinates: the North Pole -----------------------------------------------------------
    beat(scene, t, 5)
    blow.clear_updaters()
    scene.play(FadeOut(VGroup(axes, f, g, one, flat, zero, rs_tag, blow, inf, legend)), run_time=0.6)
    clock = Knob(0.0)
    globe = Stage(LEFT * 2.2 + DOWN * 0.1, zoom=1.0, yaw=0.0, pitch=0.55, sway=0.02)
    drive(globe, clock, 1.0)
    sphere_mesh(globe, (0, 0, 0), 2.4, cfg.SPACETIME, lat=12, lon=24, opacity=0.6)
    walker_start = clock.value

    def walker() -> np.ndarray:
        u = 0.55 * (clock.value - walker_start) - 1.1     # along a great circle through the pole
        return 2.4 * np.array([np.sin(u), np.cos(u), 0.0])

    path = Curve(np.array([2.4 * np.array([np.sin(u), np.cos(u), 0.0]) for u in np.linspace(-1.2, 1.2, 60)]),
                 cfg.GOLD, width=3, dashed=True)
    dot = Ball(walker, 0.13, cfg.GOLD)
    globe.add_body(path, Halo(dot, cfg.GOLD, reach=2.4), dot)
    show(scene, globe, 0.9)
    artefact = chip("coordinate artefact", cfg.GREEN, cfg.FONT["body"]).move_to(RIGHT * 4.0 + UP * 0.4)
    pole = txt("longitude at the pole", cfg.FONT["small"], cfg.MUTED).next_to(artefact, DOWN, buff=0.35)
    scene.play(FadeIn(pole), *globe.turn(yaw=0.5), run_time=2.4)
    play_in(scene, t, 6, FadeIn(artefact, shift=LEFT * 0.2), *globe.turn(yaw=0.9), run_time=2.4)

    # --- 6. Better coordinates: a smooth, causal boundary --------------------------------------------------------
    beat(scene, t, 6)
    hide(scene, globe, 0.6, FadeOut(artefact), FadeOut(pole))
    names = VGroup(chip("Eddington–Finkelstein", cfg.CYAN, cfg.FONT["body"]),
                   chip("Kruskal–Szekeres", cfg.CYAN, cfg.FONT["body"])).arrange(RIGHT, buff=0.6).move_to(UP * 2.9)
    smooth_ring = Circle(radius=1.5, stroke_color=cfg.HORIZON, stroke_width=7).move_to(DOWN * 0.2)
    smooth_void = Circle(radius=1.45, stroke_width=0, fill_color=cfg.VOID, fill_opacity=1).move_to(DOWN * 0.2)
    scene.play(FadeIn(names, shift=DOWN * 0.15), FadeIn(smooth_void), Create(smooth_ring), run_time=1.2)
    nots = VGroup(VGroup(cross_mark(0.16), txt("solid surface", cfg.FONT["small"], cfg.MUTED)).arrange(RIGHT, buff=0.25),
                  VGroup(cross_mark(0.16), txt("wall of matter", cfg.FONT["small"], cfg.MUTED)).arrange(RIGHT, buff=0.25))
    nots.arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(LEFT * 5.0 + DOWN * 0.2)
    causal = VGroup(check_mark(0.2), txt("causal boundary", cfg.FONT["body"], cfg.HORIZON)).arrange(RIGHT, buff=0.25)
    causal.move_to(RIGHT * 4.6 + DOWN * 0.2)
    inward = VGroup(*[Arrow(DOWN * 0.2 + 2.6 * np.array([np.cos(a), np.sin(a), 0]),
                            DOWN * 0.2 + 1.7 * np.array([np.cos(a), np.sin(a), 0]), buff=0, color=cfg.GOLD, stroke_width=5)
                      for a in np.linspace(0.3, 2 * np.pi + 0.3, 8, endpoint=False)])
    scene.wait(3.0)
    scene.play(LaggedStart(*[FadeIn(n, shift=RIGHT * 0.2) for n in nots], lag_ratio=0.5), run_time=1.4)
    scene.wait(1.0)
    scene.play(FadeIn(causal, shift=LEFT * 0.2), LaggedStart(*[GrowArrow(a) for a in inward], lag_ratio=0.08), run_time=1.4)
    finish(scene, t, fill=lambda s: [Rotate(inward, angle=0.5, about_point=DOWN * 0.2, run_time=s)])
