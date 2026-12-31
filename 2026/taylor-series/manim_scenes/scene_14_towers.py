"""Scene 14 — Towers in the complex plane (the chapter's 3D hero). A
projected stage shows the complex plane from above: a ruled floor, the real
axis bright, the imaginary axis muted, a chip "x → z". The view drops to
side-on and the white bell rises over the real line: the height is |f(z)|
for f = 1/(1 + z²). Then the whole landscape — a wireframe sheet of
``BELL.height`` over −2 ≤ Re, Im ≤ 2, tops cut off — fades in while the
stage turns, and two red-hot towers stand at the poles z = ±i
(``BELL.poles``), tagged, with "1 + z² = 0". From above, dashed green radii
of length 1 run from 0 to each tower and a green disc of radius
``BELL.radius(0)`` grows until it touches them; the real interval −1…1
is highlighted on the input plane — the wall seen in scene 13 is the
disc's shadow on the real line. All plane markings render behind the raised
landscape; a light disc fill and dashed pole-to-plane guides keep the circle
visibly grounded as the view turns. Panels name the disc and the radius of convergence, then
the boxed answer: as far as the nearest hidden singularities.
"""

from manim_scenes.lesson_flow import *
from manim_scenes.stage3d import Curve, Disc, Grid, Mesh, Segment, Stage, Tag

B = pm.BELL
R = B.radius(0.0)
S, H, SPAN, N = 1.45, 0.95, 2.0, 41          # screen units per complex unit; per unit of height; ±range; samples
STAGE_AT = np.array([-1.7, -0.85, 0.0])
PX = 4.55
PLANE_BIAS = -60.0  # all input-plane ink stays behind the height landscape


class Scene14Towers(Scene):
    def construct(self) -> None:
        play_scene(self)


def w(a: float, b: float, h: float = 0.0) -> np.ndarray:
    """Complex point a + bi at height h → stage coordinates (up is +y, +i points away)."""
    return np.array([a * S, h * H, -b * S])


def landscape() -> tuple[np.ndarray, np.ndarray]:
    axis = np.linspace(-SPAN, SPAN, N)
    grid = np.zeros((N, N, 3))
    heat = np.zeros((N, N))
    for i, b in enumerate(axis):
        for j, a in enumerate(axis):
            h = B.height(complex(a, b))
            grid[i, j] = w(a, b, h)
            heat[i, j] = h / B.height(B.poles[0])
    return grid, heat


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "14", "Towers in the complex plane")
    stage = Stage(at=STAGE_AT, zoom=1.1, yaw=0.0, pitch=0.95, distance=30)
    floor = Grid(w(0, 0), RIGHT, OUT, (-SPAN * S, SPAN * S), (-SPAN * S, SPAN * S), step=S / 2, major=2, opacity=0.35)
    real = Segment(w(-SPAN, 0), w(SPAN, 0), cfg.TRUE, 4, 0.9)
    imag = Segment(w(0, -SPAN), w(0, SPAN), cfg.MUTED, 3, 0.7)
    floor.bias, real.bias, imag.bias = PLANE_BIAS - 3, PLANE_BIAS - 1, PLANE_BIAS - 1
    re_tag = Tag(txt("real", cfg.FONT["small"], cfg.TRUE), w(SPAN, 0), RIGHT * 0.55)
    im_tag = Tag(txt("imaginary", cfg.FONT["small"], cfg.MUTED), w(0, SPAN), UP * 0.35)
    stage.add_body(floor, real, imag)
    stage.add_overlay(re_tag, im_tag)

    # --- 0. the complex plane ------------------------------------------------------------------------------------------------------
    show(scene, stage, 1.2)
    to_z = eq(r"x \;\to\; z = a + bi", cfg.FONT["section"], cfg.ANCHOR).move_to([PX, 2.4, 0])
    scene.play(FadeIn(to_z, shift=DOWN * 0.1), run_time=0.8)
    play_in(scene, t, 1, *stage.turn(yaw=-0.25, pitch=0.7), run_time=3.0)

    # --- 1. height = size of f; over the real line, the bell --------------------------------------------------------------------------------
    beat(scene, t, 1)
    xs = np.linspace(-SPAN, SPAN, 161)
    bell_line = Curve(np.array([w(x, 0, pm.bell(x)) for x in xs]), cfg.TRUE, width=6)
    bell_line.presence = 0.0
    stage.add_body(bell_line)
    height = eq(r"\text{height} = |f(z)|", cfg.FONT["body"], cfg.TRUE).move_to([PX, 1.2, 0])
    scene.play(*stage.turn(yaw=0.0, pitch=0.1), stage.zoom_to(1.7), stage.glide(STAGE_AT + DOWN * 0.3),
               stage.fade(stage.overlays[1], 0.0), run_time=2.2)
    scene.play(stage.fade(bell_line, 1.0), FadeIn(height, shift=UP * 0.1), run_time=1.6)
    play_in(scene, t, 2, Wait(), run_time=0.5)

    # --- 2. off the line, two towers ---------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    grid, heat = landscape()
    sheet = Mesh(grid, cfg.MUTED, heat=heat, hot=cfg.MISS, bins=5, width=1.8, opacity=0.75)
    sheet.presence = 0.0
    stage.add_body(sheet)
    scene.play(stage.fade(sheet, 1.0), *stage.turn(yaw=-0.72, pitch=0.42), stage.zoom_to(1.1), stage.glide(STAGE_AT),
               stage.fade(bell_line, 0.35),
               FadeOut(height), run_time=3.6)
    top = B.height(B.poles[0])
    tags = [Tag(eq(name, cfg.FONT["section"], cfg.MISS), w(p.real, p.imag, top), UP * 0.45)
            for p, name in zip(B.poles, (r"i", r"-i"))]
    for tag in tags:
        tag.presence = 0.0
    stage.add_overlay(*tags)
    zero = eq(r"1 + z^2 = 0", cfg.FONT["section"], cfg.MISS).move_to([PX, 1.2, 0])
    scene.play(*[stage.fade(tag, 1.0) for tag in tags], run_time=0.9)
    scene.play(FadeIn(zero, shift=UP * 0.1), run_time=0.8)
    cut = txt("tops cut off: they go to infinity", cfg.FONT["tiny"], cfg.MUTED).move_to([PX, 0.3, 0])
    play_in(scene, t, 3, FadeIn(cut), run_time=0.7)

    # --- 3. both one unit away: the largest safe circle ---------------------------------------------------------------------------------
    beat(scene, t, 3)
    radii = [Segment(w(0, 0, 0.01), w(p.real, p.imag, 0.01), cfg.APPROX, 3, 1.0, dashed=True) for p in B.poles]
    for radius in radii:
        radius.bias = PLANE_BIAS + 2
    # Pins show that the poles meet the input plane at the rim. They also
    # give the flat circle a depth reference against the raised wireframe.
    pins = [Segment(w(p.real, p.imag, 0.02), w(p.real, p.imag, top), cfg.MISS, 2, 0.65, dashed=True)
            for p in B.poles]
    one = Tag(eq(fx(R), cfg.FONT["section"], cfg.APPROX), w(R * 0.55, -0.2, 0.01), DOWN * 0.25)
    grow = ValueTracker(0.0)
    disc = Disc(w(0, 0, 0.005), lambda: S * R * grow.get_value(), cfg.APPROX, opacity=0.08,
                stroke=cfg.APPROX, bias=PLANE_BIAS)
    for m in (*radii, *pins, one, disc):
        m.presence = 0.0
    stage.add_body(*radii, disc, *pins)
    stage.add_overlay(one)
    scene.play(FadeOut(VGroup(to_z, zero, cut)), *stage.turn(yaw=-0.45, pitch=0.82), stage.fade(sheet, 0.28),
               stage.fade(bell_line, 0.0), run_time=1.8)
    scene.play(*[stage.fade(r, 1.0) for r in (*radii, *pins)], stage.fade(one, 1.0), run_time=1.0)
    scene.wait(0.8)
    disc.presence = 1.0
    play_in(scene, t, 4, grow.animate.set_value(1.0), run_time=2.6)

    # --- 4. disc and radius of convergence; the wall is a shadow -----------------------------------------------------------------------------
    beat(scene, t, 4)
    shadow = Curve(np.array([w(x, 0, 0.02) for x in np.linspace(-R, R, 40)]), cfg.APPROX, width=4,
                   glow=False, bias=PLANE_BIAS + 3)
    shadow.presence = 0.0
    stage.add_body(shadow)
    names = VGroup(txt("disc of convergence", cfg.FONT["body"], cfg.APPROX),
                   txt("radius of convergence", cfg.FONT["body"], cfg.APPROX),
                   eq(rf"R = {fx(R)}", cfg.FONT["section"], cfg.APPROX))
    names.arrange(DOWN, buff=0.3)
    fit_width(names, 5.0)
    names.move_to([PX, 2.0, 0])
    scene.play(FadeIn(names[0], shift=UP * 0.1), run_time=0.8)
    scene.wait(1.2)
    scene.play(FadeIn(names[1:], shift=UP * 0.1), run_time=0.8)
    scene.wait(1.6)
    wall = txt("the wall is its shadow", cfg.FONT["body"], cfg.LAYER[1]).move_to([PX, 0.15, 0])
    fit_width(wall, 5.0)
    scene.play(stage.fade(shadow, 1.0), stage.fade(stage.overlays[0], 0.0), run_time=1.0)
    scene.play(FadeIn(wall, shift=UP * 0.1), run_time=0.8)
    play_in(scene, t, 5, *stage.turn(yaw=-0.6, pitch=0.55), stage.fade(sheet, 0.4), run_time=3.0)

    # --- 5. the answer -----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    answer = VGroup(txt("This series reaches up to", cfg.FONT["body"], cfg.RESULT),
                    txt("the nearest hidden singularities", cfg.FONT["body"], cfg.RESULT)).arrange(DOWN, buff=0.25)
    answer = boxed(answer).move_to([0, -3.0, 0])
    scene.play(FadeOut(VGroup(names, wall)), stage.glide([0, -0.15, 0]), run_time=1.2)
    stage.spin = -0.04
    scene.play(FadeIn(answer, scale=1.04), run_time=1.2)
    finish(scene, t, stage=stage)
