"""Scene 17 — When a circle vanishes. A 3D page (the plane, seen at a slant).
Columns of height x² + y² rise above it and turn into a glowing blue bowl. Water
fills the bowl to height 9; its golden shoreline is a circle, and dropped onto
the page it is the circle of radius 3. The water falls: 9, 4, 1, with radii 3,
2, 1. At 0 the shoreline is one point. Below 0 the glass level sits under the
bowl and touches nothing. Closing list: greater than zero → circle, zero → one
point, below zero → nothing. (Heights are drawn at a reduced scale.)
"""

from manim_scenes.lesson_flow import *
from manim_scenes.stage3d import Curve as Curve3, Disc, Face, Grid, Mesh, Segment, Stage, Tag

B = pm.BOWL
TALL = 0.36                      # drawn height of one unit of x² + y²
SIDE = 4.9


class Scene17Vanishing(Scene):
    def construct(self) -> None:
        play_scene(self)


def ring_points(radius: float, height: float, n: int = 72) -> np.ndarray:
    a = np.linspace(0, TAU, n + 1)
    return np.column_stack([radius * np.cos(a), np.full(n + 1, height), radius * np.sin(a)])


def bowl_grid(rise: float, rows: int = 13, cols: int = 41) -> np.ndarray:
    """The surface height = x² + y² over a polar grid, scaled by ``rise`` while it grows."""
    r, a = np.meshgrid(np.linspace(0, B.r_max, rows), np.linspace(0, TAU, cols), indexing="ij")
    x, z = r * np.cos(a), r * np.sin(a)
    return np.stack([x, TALL * rise * B.height(x, z), z], axis=-1)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "17", "When a circle vanishes")
    stage = Stage(at=[-2.7, -1.75, 0], zoom=0.92, yaw=-0.5, pitch=0.36, distance=30, sway=0.05)
    rise, level = Knob(0.0), Knob(B.levels[0])
    edge = lambda: B.shoreline(level()) or 0.0

    page = Grid((0, 0, 0), (1, 0, 0), (0, 0, 1), (-4, 4), (-4, 4), step=1.0, major=0, color=cfg.GRID, width=1.8, opacity=0.6, fill=cfg.PANEL, fill_opacity=0.35)
    ax = [Segment((-4, 0, 0), (4.4, 0, 0), cfg.MUTED, 3, 0.8), Segment((0, 0, -4), (0, 0, 4.4), cfg.MUTED, 3, 0.8)]
    stage.add_body(page, *ax)
    spots = [(x, z) for x in np.arange(-2.4, 2.5, 0.8) for z in np.arange(-2.4, 2.5, 0.8)]
    columns = [stage.add_body(Segment((x, 0, z), (lambda x=x, z=z: (x, TALL * rise() * B.height(x, z), z)), cfg.LINE, 5, 0.9)) for x, z in spots]
    bowl = stage.add_body(Mesh(lambda: bowl_grid(rise()), cfg.LINE, heat=lambda: np.tile(np.linspace(0, 0.75, 13)[:, None], (1, 41)), hot=cfg.CYAN, width=1.8, opacity=0.6, glow=False))
    water = stage.add_body(Disc(lambda: np.array([0.0, TALL * level(), 0.0]), lambda: max(edge(), 1e-3), "#2E8FD8", opacity=0.45, bias=0.5))
    shore = stage.add_body(Curve3(lambda: ring_points(max(edge(), 0.02), TALL * level()), cfg.CIRC, width=6, bias=1.0))
    shadow = stage.add_body(Curve3(lambda: ring_points(max(edge(), 0.02), 0.0), cfg.CIRC, width=5, bias=-0.5))
    half = 3.9
    sheet = stage.add_body(Face(lambda: [(-half, TALL * level(), -half), (half, TALL * level(), -half), (half, TALL * level(), half), (-half, TALL * level(), half)], cfg.TEAL, 0.10, 0.6))
    for body in (*columns, bowl, water, shore, shadow, sheet):
        body.presence = 0.0
    show(scene, stage, 0.9)

    # --- 0. a height above every point -----------------------------------------------------------------------------------------------
    cue(scene, t, 3.0)
    scene.play(*[stage.fade(c, 1.0) for c in columns], run_time=0.4)
    scene.play(rise.to(stage, 1.0), run_time=2.0)
    name = paint(eq([r"\text{height}", "=", "x^2", "+", "y^2"], cfg.FONT["section"], cfg.WHITE), {2: cfg.XC, 4: cfg.YC}).move_to([SIDE, 2.7, 0])
    scene.play(FadeIn(name), run_time=0.5)
    play_in(scene, t, 1, stage.fade(bowl, 1.0), *[stage.fade(c, 0.0) for c in columns], *stage.turn(yaw=-0.2), run_time=1.6)
    stage.drop(*columns)

    # --- 1. fill it to nine ------------------------------------------------------------------------------------------------------------------
    def row(value: float, r: str | None) -> VGroup:
        big = paint(eq(["x^2 + y^2", "=", rd.number_tex(value)], cfg.FONT["section"], cfg.WHITE), {2: cfg.CIRC})
        small = eq(["r", "=", r], cfg.FONT["title"], cfg.CIRC) if r is not None else VGroup()
        return VGroup(big, small).arrange(DOWN, buff=0.4).move_to([SIDE, 0.6, 0])

    beat(scene, t, 1)
    scene.play(FadeOut(name), run_time=0.3)
    level.value = 0.05
    scene.play(stage.fade(water, 1.0), run_time=0.3)
    scene.play(level.to(stage, B.levels[0]), run_time=1.6)
    now = row(B.levels[0], rd.number_tex(B.shoreline(B.levels[0])))
    scene.play(stage.fade(shore, 1.0), FadeIn(now[0]), run_time=0.6)
    scene.play(stage.fade(shadow, 1.0), FadeIn(now[1]), run_time=0.7)

    # --- 2. let it drop --------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    for i, value in enumerate(B.levels[1:3]):
        cue(scene, t, beat_time(scene, 2) + (0.8, 4.2)[i])
        scene.play(FadeOut(now), level.to(stage, value), run_time=1.3)
        now = row(value, rd.number_tex(B.shoreline(value)))
        scene.play(FadeIn(now), run_time=0.5)

    # --- 3. one point, then nothing -------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(now), level.to(stage, B.levels[3]), run_time=1.3)
    now = row(B.levels[3], None)
    point = Tag(glow_dot(ORIGIN, cfg.CIRC, 0.13), (0, 0, 0))
    point.presence = 0.0
    stage.add_overlay(point)
    one = txt("one point", cfg.FONT["section"], cfg.CIRC).move_to([SIDE, -0.5, 0])
    scene.play(stage.fade(shore, 0.0), stage.fade(shadow, 0.0), stage.fade(water, 0.0), stage.fade(point, 1.0), FadeIn(now), FadeIn(one), run_time=0.7)
    cue(scene, t, beat_time(scene, 3) + 3.9)
    scene.play(FadeOut(now), FadeOut(one), stage.fade(sheet, 1.0), stage.fade(point, 0.0), run_time=0.5)
    scene.play(level.to(stage, B.below), *stage.turn(pitch=0.14), run_time=1.4)
    now = VGroup(paint(eq(["x^2 + y^2", "<", "0"], cfg.FONT["section"], cfg.WHITE), {2: cfg.MISS}), txt("nothing", cfg.FONT["section"], cfg.MISS)).arrange(DOWN, buff=0.4).move_to([SIDE, 0.5, 0])
    scene.play(FadeIn(now), run_time=0.5)

    # --- 4. the equation tells you first ---------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(now), stage.fade(sheet, 0.0), *stage.turn(pitch=0.36), run_time=0.8)
    level.value = B.levels[1]
    rows = VGroup()
    icons = (Circle(radius=0.34, stroke_color=cfg.CIRC, stroke_width=6), glow_dot(ORIGIN, cfg.CIRC, 0.1), verdict(False, 0.28))
    for icon, latex, word, color in zip(icons, ("r^2 > 0", "r^2 = 0", "r^2 < 0"), ("circle", "one point", "nothing"), (cfg.CIRC, cfg.CIRC, cfg.MISS)):
        rows.add(VGroup(icon.move_to([-2.2, 0, 0]), eq(latex, cfg.FONT["body"], cfg.WHITE).move_to([-0.95, 0, 0]), txt(word, cfg.FONT["body"], color).next_to([0.05, 0, 0], RIGHT, buff=0)))
    for r_, y in zip(rows, (1.8, 0.4, -1.0)):
        r_.shift([SIDE, y, 0])
    scene.play(LaggedStart(*[FadeIn(r_, shift=UP * 0.1) for r_ in rows], lag_ratio=0.45), stage.fade(water, 1.0), stage.fade(shore, 1.0), run_time=2.2)
    finish(scene, t, stage)
