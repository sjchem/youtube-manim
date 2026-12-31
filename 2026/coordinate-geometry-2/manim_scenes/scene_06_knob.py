"""Scene 06 — One knob, every curve. The same fire (now a focus) and river (now a
directrix) hold still. A scale for e runs from 0 to 2, and a field of grid points
glow while they obey "closer than e says". At e = 0.6 the curve is a closed
cyan ellipse; the knob turns up, the ellipse stretches past the window, and at
exactly 1 it opens into a green parabola. Past 1 it is magenta and a second
branch slides in beyond the river. Then the size is held fixed and e falls to
0: the focus glides to the centre, the river leaves to the left, and the curve
becomes a golden circle. A four-line summary closes the scene.
"""

from manim_scenes.conic_props import *

G = pm.FIRE
P = Plane([-1.08, -0.2, 0], 0.72, (-9.2, 4.9), (-4.6, 4.6), grid=False, names=False)
SIDE = 5.1
MID = 1.0             # centre of the fixed-size ellipse (e = 0.6 → 0)


class Scene06Knob(Scene):
    def construct(self) -> None:
        play_scene(self)


def field_points() -> np.ndarray:
    x0, x1, y0, y1 = P.window
    xs, ys = np.meshgrid(np.arange(x0 + 0.25, x1, 0.42), np.arange(y0 + 0.2, y1, 0.42))
    return np.column_stack([xs.ravel(), ys.ravel()])


FIELD = field_points()


def inside(curve: "pm.Focal") -> np.ndarray:
    """Which field points are closer to the focus than e × (their distance to the directrix)."""
    r = np.hypot(FIELD[:, 0] - curve.fx, FIELD[:, 1])
    return r < curve.e * np.abs(FIELD[:, 0] - curve.directrix)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "06", "One knob, every curve")
    e = Knob(1.0)
    mode = {"curve": lambda: G.curve(e())}
    now = lambda: mode["curve"]()

    def picture() -> VGroup:
        c = now()
        lit = inside(c)
        out = VGroup(dots(P.many(FIELD[~lit]), cfg.MUTED, 0.028, 0.16), dots(P.many(FIELD[lit]), hue(c.e), 0.042, 0.55))
        if c.directrix > P.x_range[0]:
            out.add(directrix_line(P, c.directrix))
        return out.add(focal_curve(P, c, width=7), focus_dot(P, c.focus))
    view = ghost(scene, picture)
    scale = ghost(scene, e_scale(e, [SIDE, 0.55, 0], 4.5))
    number = ghost(scene, e_readout(e, [SIDE - 1.65, 2.1, 0], size=96))

    # --- 0. a knob -------------------------------------------------------------------------------------------------------------
    scene.play(view.fade_to(1.0), run_time=0.8)
    cue(scene, t, 2.6)
    scene.play(scale.fade_to(1.0), number.fade_to(1.0), run_time=0.7)
    play_in(scene, t, 1, e.to(view, 1.12, rate_func=there_and_back), run_time=1.4)

    # --- 1. e = 0.6 ----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(e.to(view, G.walks[0]), run_time=1.5)
    walk = Knob(0.8)
    ways = ghost(scene, lambda: two_ways(P, now().point(walk()), now()))
    cue(scene, t, beat_time(scene, 1) + 3.0)
    scene.play(ways.fade_to(1.0), run_time=0.4)
    scene.play(walk.to(ways, 0.8 + TAU), run_time=5.4)
    label = curve_name("ellipse", [SIDE, -1.6, 0])
    play_in(scene, t, 2, FadeIn(label), run_time=0.6)

    # --- 2. up to one -----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(ways.fade_to(0.0), run_time=0.4)
    cue(scene, t, beat_time(scene, 2) + 1.2)
    scene.play(e.to(view, 0.92, rate_func=smooth), run_time=3.2)
    scene.play(FadeOut(label), run_time=0.3)
    scene.play(e.to(view, G.walks[1], rate_func=smooth), run_time=1.6)
    label = curve_name("parabola", [SIDE, -1.6, 0])
    play_in(scene, t, 3, FadeIn(label), run_time=0.6)

    # --- 3. past one --------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(label), run_time=0.3)
    scene.play(e.to(view, G.walks[2], rate_func=smooth), run_time=3.0)
    cue(scene, t, beat_time(scene, 3) + 5.4)
    label = curve_name("hyperbola", [SIDE, -1.6, 0])
    scene.play(FadeIn(label), run_time=0.6)
    play_in(scene, t, 4, e.to(view, 1.7, rate_func=there_and_back), run_time=2.4)

    # --- 4. and the circle? --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(label), view.fade_to(0.0), run_time=0.5)
    e.value = G.walks[0]
    mode["curve"] = lambda: G.fixed_size(e(), MID)
    scene.play(view.fade_to(1.0), run_time=0.5)
    cue(scene, t, beat_time(scene, 4) + 2.6)
    size = txt("same size", cfg.FONT["body"], cfg.MUTED).move_to([SIDE, -1.6, 0])
    scene.play(FadeIn(size), run_time=0.4)
    scene.play(e.to(view, 0.012, rate_func=smooth), run_time=5.2)
    scene.play(FadeOut(size), run_time=0.3)
    label = curve_name("circle", [SIDE, -1.6, 0])
    play_in(scene, t, 5, FadeIn(label), run_time=0.6)

    # --- 5. four in one ---------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    stop(view, scale, number, ways)
    clear(scene, run_time=0.5)
    rows = VGroup()
    pictures = family_row(0.95, 1.1, names=False)
    for kind, rule, shape, x in zip(pm.TABLE.names, (r"e = 0", r"0 < e < 1", r"e = 1", r"e > 1"), pictures, (-5.7, -1.95, 1.95, 5.7)):
        rows.add(VGroup(shape, txt(kind, cfg.FONT["body"], HUES[kind]).move_to([x, -1.35, 0]), eq(rule, cfg.FONT["section"], HUES[kind]).move_to([x, -2.35, 0])))
    for i, when in enumerate((0.5, 1.9, 3.4, 5.0)):
        cue(scene, t, beat_time(scene, 5) + when)
        scene.play(FadeIn(rows[i], shift=UP * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda left: [LaggedStart(*[Indicate(r[2], color=cfg.WHITE, scale_factor=1.12) for r in rows], lag_ratio=0.3)])
