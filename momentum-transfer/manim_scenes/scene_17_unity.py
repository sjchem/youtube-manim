"""Scene 17 — One pattern, three transports. Momentum moves from faster to
slower layers, heat from hot to cold, and dissolved salt from high to low
concentration. Each direction is paired with its law's name. Then three
panels, each with a wall on the left: velocity,
temperature and concentration spread from the wall into a still medium, each
profile computed from the same erfc(y / 2√(Dt)) solution
(``momentum_models.DIFF.profile``) and shown in its own time scale, so the
three curves keep the same shape. A boxed line highlights the common pattern:
all three spread down a gradient. Last, the three diffusivities of water
in m²/s on a logarithmic bar chart — ν, α and D_AB — with "≈ 7×" between
momentum and heat and "hundreds ×" down to dissolved salt.
"""

from manim_scenes.lesson_flow import *

D = pm.DIFF
ROWS = (
    ("Momentum", "Faster layers", "Slower layers", "Newton", cfg.VEL),
    ("Heat", "Hotter regions", "Colder regions", "Fourier", cfg.HEAT),
    ("Dissolved salt", "High concentration", "Low concentration", "Fick", cfg.CONC),
)


class Scene17Unity(Scene):
    def construct(self) -> None:
        play_scene(self)


def table_row(k: int, y: float) -> VGroup:
    name, source, destination, law, color = ROWS[k]
    back = panel(13.2, 1.37, color, 0.9).move_to([0, y, 0])
    head = txt(name, cfg.FONT["body"], color)
    fit_width(head, 2.75)
    head.move_to([-6.1, y + 0.22, 0], aligned_edge=LEFT)
    credit = txt(law, cfg.FONT["small"], cfg.MUTED).move_to([-6.1, y - 0.31, 0], aligned_edge=LEFT)
    arrow = VecArrow([0.85, y, 0], [2.00, y, 0], color, width=0.11, live=False)
    start = txt(source, cfg.FONT["body"], cfg.WHITE)
    end = txt(destination, cfg.FONT["body"], cfg.WHITE)
    fit_width(start, 3.45)
    fit_width(end, 3.8)
    start.move_to([-2.95, y, 0], aligned_edge=LEFT)
    end.next_to(arrow, RIGHT, buff=0.30)
    return VGroup(VGroup(back, head, credit), start, VGroup(arrow, end))


def spread_panel(center, color: str, clock: Knob, label: str) -> VGroup:
    """A wall on the left and a profile spreading into the medium: erfc(x / ℓ), ℓ growing like √t."""
    center = np.asarray(center, dtype=float)
    w, h = 3.7, 2.3
    frame = Rectangle(width=w, height=h, stroke_color=cfg.MUTED, stroke_width=2, fill_color=cfg.PANEL, fill_opacity=0.6)
    frame.move_to(center)
    wall = Rectangle(width=0.22, height=h, stroke_width=0, fill_color=cfg.WALL, fill_opacity=1)
    wall.next_to(frame, LEFT, buff=0)
    x0, y0 = frame.get_left()[0], frame.get_bottom()[1]

    def build():
        ell = 0.08 + 0.75 * np.sqrt(max(clock(), 0.0))
        xs = np.linspace(0, w, 90)
        ys = h * 0.9 * D.profile(xs / ell)
        pts = [np.array([x0 + x, y0 + y, 0]) for x, y in zip(xs, ys)]
        area = Polygon(*pts, [x0 + w, y0, 0], [x0, y0, 0], stroke_width=0, fill_color=color, fill_opacity=0.3)
        return VGroup(area, polyline(pts, color, 5))
    curve = live(VGroup(), build)
    tag = txt(label, cfg.FONT["body"], color).next_to(frame, UP, buff=0.2)
    group = VGroup(frame, wall, curve, tag)
    group.curve = curve
    return group


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "17", "One pattern, three transports")
    holder = VMobject()
    scene.add(holder)

    # --- 0. momentum: fast → slow ---------------------------------------------------------------------------------------------------------
    ys = (1.85, 0.0, -1.85)
    rows = [table_row(k, y) for k, y in enumerate(ys)]
    scene.wait(0.6)
    scene.play(FadeIn(rows[0][0]), FadeIn(rows[0][1], shift=RIGHT * 0.2), run_time=0.8)
    scene.wait(0.7)
    play_in(scene, t, 1, FadeIn(rows[0][2], shift=RIGHT * 0.17), run_time=0.8)

    # --- 1. heat (Fourier) and mass (Fick) ----------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    for k in (1, 2):
        scene.play(FadeIn(rows[k][0]), FadeIn(rows[k][1], shift=RIGHT * 0.2), run_time=0.7)
        scene.wait(0.8)
        scene.play(FadeIn(rows[k][2], shift=RIGHT * 0.17), run_time=0.8)
        if k == 1:
            scene.wait(2.7)

    # --- 2. the same spreading shape --------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.6)
    clock = Knob(0.0)
    panels = VGroup(spread_panel([-4.7, 0.6, 0], cfg.VEL, clock, "velocity"),
                    spread_panel([0.0, 0.6, 0], cfg.HEAT, clock, "temperature"),
                    spread_panel([4.7, 0.6, 0], cfg.CONC, clock, "concentration"))
    scene.play(FadeIn(panels), run_time=0.8)
    scene.play(clock.to(holder, 1.0, rate_func=linear), run_time=4.5)
    for p in panels:
        p.curve.clear_updaters()
    own = txt("each in its own time", cfg.FONT["small"], cfg.MUTED).move_to([0, -1.2, 0])
    scene.play(FadeIn(own), run_time=0.5)
    law = boxed(txt("All three spread down a gradient", cfg.FONT["section"], cfg.WHITE))
    fit_width(law, 12.6)
    law.move_to([0, -2.6, 0])
    scene.wait(0.6)
    play_in(scene, t, 3, FadeIn(law, scale=1.04), run_time=0.9)

    # --- 3. diffusivities, m²/s ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.6)
    lo = -10.0                       # log10 of the chart's left edge
    unit = 1.1                      # screen units per decade
    left = -4.4
    items = ((D.momentum, r"\nu", "momentum", cfg.VEL), (D.heat, r"\alpha", "heat", cfg.HEAT),
             (D.mass, r"D_{AB}", "salt", cfg.CONC))
    head = VGroup(txt("diffusivity in water", cfg.FONT["body"], cfg.WHITE), eq(r"\mathrm{m^2/s}", cfg.FONT["body"],
                                                                                 cfg.MUTED)).arrange(RIGHT, buff=0.3)
    head.move_to([0, 2.7, 0])
    scene.play(FadeIn(head), run_time=0.5)
    bars = VGroup()
    for k, (value, sym, name, color) in enumerate(items):
        y = 1.5 - 1.25 * k
        length = (np.log10(value) - lo) * unit
        bar = hbar(length, color, height=0.55).move_to([left, y, 0], aligned_edge=LEFT)
        label = VGroup(eq(sym, cfg.FONT["section"], color), txt(name, cfg.FONT["small"], color)).arrange(RIGHT, buff=0.2)
        label.next_to([left, y, 0], LEFT, buff=0.3)
        bars.add(VGroup(bar, label))
    for b in bars:
        scene.play(GrowFromEdge(b[0], LEFT), FadeIn(b[1]), run_time=0.7)
    note = txt("log scale", cfg.FONT["tiny"], cfg.MUTED).move_to([left + 0.6, -2.0, 0])
    seven = txt(f"≈ {fx(D.prandtl_round)}× faster than heat", cfg.FONT["body"], cfg.HEAT).next_to(bars[0][0], RIGHT, buff=0.3)
    hundreds = txt("hundreds × faster than salt", cfg.FONT["body"], cfg.CONC).next_to(seven, DOWN, buff=0.25).align_to(seven, LEFT)
    scene.play(FadeIn(note), run_time=0.4)
    scene.play(FadeIn(seven, shift=LEFT * 0.1), run_time=0.6)
    scene.wait(0.8)
    scene.play(FadeIn(hundreds, shift=LEFT * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda s_: [Indicate(bars[0][1], color=cfg.VEL, scale_factor=1.06)])
