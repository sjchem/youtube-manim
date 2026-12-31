"""Scene 18 — The straight lines inside. The hyperbola a = 3, b = 4 gets a box
6 wide and 8 high; its diagonals run on as two dashed lines. A point travels
out along the curve, and a round magnifier beside it shows the gap to the
line: it shrinks and shrinks, but the number never reaches zero: asymptotes.
Then the view zooms out more than ten times and the curve looks like two
crossing lines, which turn into a double cone lying on its side.
"""

from manim_scenes.conic_props import *

H = pm.HYP
C0 = np.array([-3.35, 0.0, 0.0])
UNIT = 0.43
HALF = (3.95, 3.6)            # half-size of the picture on screen
SIDE = 4.5
LENS, LENS_R, POWER = np.array([SIDE, 0.9, 0.0]), 1.55, 2.3


class Scene18Asymptotes(Scene):
    def construct(self) -> None:
        play_scene(self)


def drawn(pieces, unit: float, color: str, width: float, dashed: bool = False, opacity: float = 1.0) -> VGroup:
    """Model polylines at a given zoom, cut at the picture's edge."""
    w, h = HALF[0] / unit, HALF[1] / unit
    parts = [part for p in pieces for part in pm.clip_curve(p, (-w, w, -h, h))]
    screen = [np.column_stack([p * unit, 0 * p[:, 0]]) + C0 for p in parts]
    if dashed:
        return VGroup(*[dashed_path(s[0], s[-1], color, width, opacity, count=34) for s in screen])
    return glow_path(screen, color, width)


def diagonals() -> list[np.ndarray]:
    far = 400.0
    return [np.array([(-far, -far * H.slope * s), (far, far * H.slope * s)]) for s in (1, -1)]


BRANCHES = [H.branch(1, 5.2, 401), H.branch(-1, 5.2, 401)]


def lens(u: float) -> VGroup:
    """What a magnifier sees at the travelling point: the curve, the line and the gap."""
    p = np.array(H.point(u))
    w = LENS_R / POWER
    out = VGroup(Circle(radius=LENS_R, stroke_color=cfg.WHITE, stroke_width=5, fill_color=cfg.PANEL, fill_opacity=0.95).move_to(LENS))

    def seen(points: np.ndarray) -> list[np.ndarray]:
        """The part of a densely sampled path inside the round lens."""
        d = points - p
        d = d[np.hypot(d[:, 0], d[:, 1]) < w]
        return [np.column_stack([d * POWER, 0 * d[:, 0]]) + LENS] if len(d) > 1 else []
    span = np.linspace(-1.2 * w, 1.2 * w, 240)
    foot = p + H.gap(u) * np.array([-H.b, H.a]) / H.c          # straight across to the line
    line = foot + np.outer(span, np.array([H.a, H.b]) / H.c)
    near = np.array([H.point(v) for v in np.arcsinh((p[1] + span) / H.b)])
    out.add(glow_path(seen(line), cfg.WHITE, 5), glow_path(seen(near), cfg.HYPE, 7))
    shown = (foot - p) * POWER
    if np.linalg.norm(shown) < LENS_R:
        out.add(Line(LENS, LENS + np.array([*shown, 0]), stroke_color=cfg.GOLD, stroke_width=8))
    return out.add(glow_dot(LENS, cfg.WHITE, 0.09))


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "18", "The straight lines inside")
    unit = Knob(UNIT)
    curve = ghost(scene, lambda: drawn(BRANCHES, unit(), cfg.HYPE, 7))
    scene.play(curve.fade_to(1.0), run_time=0.8)

    # --- 0. a box and its diagonals --------------------------------------------------------------------------------------------------
    cue(scene, t, 5.0)
    box = Rectangle(width=2 * H.a * UNIT, height=2 * H.b * UNIT, stroke_color=cfg.GOLD, stroke_width=5).move_to(C0)
    size = VGroup(eq(f"a = {number_tex(H.a)}", cfg.FONT["section"], cfg.XC), eq(f"b = {number_tex(H.b)}", cfg.FONT["section"], cfg.YC)).arrange(DOWN, buff=0.35).move_to([SIDE, 1.0, 0])
    a_way = Line(C0, C0 + RIGHT * H.a * UNIT, stroke_color=cfg.XC, stroke_width=8)
    b_way = Line(C0, C0 + UP * H.b * UNIT, stroke_color=cfg.YC, stroke_width=8)
    scene.play(Create(box), Create(a_way), Create(b_way), FadeIn(size), run_time=1.2)
    lines = ghost(scene, lambda: drawn(diagonals(), unit(), cfg.WHITE, 4, True, 0.85))
    cue(scene, t, 7.6)
    play_in(scene, t, 1, lines.fade_to(1.0), run_time=1.0)

    # --- 1. the gap ----------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    u = Knob(0.35)
    glass = ghost(scene, lambda: lens(u()))
    here = ghost(scene, lambda: glow_dot(C0 + np.array([*H.point(u()), 0]) * unit(), cfg.WHITE, 0.13))
    gap = ghost(scene, lambda: gap_line(u()))
    scene.play(FadeOut(VGroup(size, a_way, b_way)), box.animate.set_stroke(opacity=0.35), glass.fade_to(1.0), here.fade_to(1.0), gap.fade_to(1.0), run_time=0.7)
    play_in(scene, t, 2, u.to(here, 1.42, rate_func=smooth), run_time=time_left(scene, t, 2) - 0.2)

    # --- 2. never zero ---------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    # keep the traveller in view: the picture backs away just enough
    scene.play(u.to(here, 3.0, rate_func=smooth), unit.to(here, 0.088, rate_func=smooth), box.animate(rate_func=smooth).set_stroke(opacity=0.0), run_time=3.6)
    name = txt("asymptotes", cfg.FONT["title"], cfg.WHITE).move_to([SIDE, -3.0, 0])
    cue(scene, t, beat_time(scene, 2) + 4.8)
    scene.play(FadeIn(name), run_time=0.6)
    play_in(scene, t, 3, u.to(here, 3.15), unit.to(here, 0.074), run_time=1.6)

    # --- 3. zoom out --------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(glass.fade_to(0.0), gap.fade_to(0.0), here.fade_to(0.0), lines.fade_to(0.0), FadeOut(name), unit.to(here, UNIT), run_time=1.1)
    scene.play(unit.to(curve, 0.03, rate_func=smooth), run_time=5.0)
    almost = txt("almost two lines", cfg.FONT["section"], cfg.WHITE).move_to([SIDE, 0.4, 0])
    play_in(scene, t, 4, FadeIn(almost), run_time=0.6)

    # --- 4. a cone on its side -----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    cone = pm.Cone(k=H.slope, height=2.35)
    stage = Stage(at=C0, zoom=1.0, yaw=0.0, pitch=0.0, distance=26)
    stage.model = np.array([[0.0, 1.0, 0.0], [-1.0, 0.0, 0.0], [0.0, 0.0, 1.0]])
    stage.add_body(Shell(cone, False), Shell(cone, True))
    show(scene, stage, 1.0, FadeOut(almost))
    look = txt("a cone on its side", cfg.FONT["section"], cfg.WHITE).move_to([SIDE, 0.4, 0])
    scene.play(*stage.turn(yaw=0.32, pitch=0.16), curve.fade_to(0.0), FadeIn(look), run_time=1.8)
    finish(scene, t, stage, drift=0.12)


def gap_line(u: float) -> VGroup:
    word = txt("gap", cfg.FONT["section"], cfg.GOLD).move_to([SIDE - 1.45, -1.5, 0], aligned_edge=LEFT)
    return VGroup(word, DecimalNumber(H.gap(u), num_decimal_places=2, font_size=76, color=cfg.GOLD).next_to(word, RIGHT, buff=0.35))
