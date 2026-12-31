"""Scene 10 — The parabola. The pipe returns in section with gold velocity
arrows drawn from the wall inward: zero at the walls, longest at the centre.
Three teal tangent ticks on the profile tip curve get steeper toward the wall
("slope grows steadily"), and the curve is named: parabola. Then the hero
shot on the projected 3D stage: a translucent pipe of wall rings, and a flat
rose disc of dye across it. The flow carries it: the centre races ahead while
the rim stays at the wall, and the disc stretches into a paraboloid, a
bullet, as the stage turns to show its depth (marked "illustrative"). The
wall and centre callouts clear before the boxed bullet caption appears. The
stage slides left and the equation u(r) = ΔP/(4μL)(R² − r²) arrives beside
plain-language labels for the wall and centre speeds. Teal rings and lines mark the
cylinder around the bullet, and a chip states the bullet holds half its
volume, so the average speed is half the maximum. Back in 2D, tracer dots
stream through the pipe at u(r); the profile shows a dashed average line and
readouts from ``momentum_models.PIPE``: average 0.5 m/s, centre 1 m/s. To
close, blue pressure arrows push at the inlet and orange arrows carry
momentum to both walls: the parabola is a balance.
"""

from manim_scenes.lesson_flow import *

P = pm.PIPE
V = PipeView([0, 0.55, 0], 11.0, 1.5)
L3, R3 = 7.0, 1.2          # 3D pipe length and radius (stage units)
X0 = -2.7                   # where the dye disc starts
STRETCH = 4.3               # how far the centre of the dye runs ahead
STAGE_AT = np.array([0.0, 0.1, 0.0])
FLOW = PipeView([-2.6, 0.5, 0], 8.2, 1.55)
XF, REACH = 0.18, 3.4


class Scene10Parabola(Scene):
    def construct(self) -> None:
        play_scene(self)


def dye_grid(progress: Knob, rows: int = 10, cols: int = 36):
    rho = np.linspace(0.0, 1.0, rows)[:, None]
    theta = np.linspace(0.0, TAU, cols)[None, :]

    def grid():
        x = X0 + STRETCH * progress() * parabola(rho) + 0 * theta
        y = R3 * 0.985 * rho * np.cos(theta)
        z = R3 * 0.985 * rho * np.sin(theta)
        return np.stack([x, y, z], axis=-1)
    return grid


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "10", "The parabola")

    # --- 0. a straight-line slope → a parabola ---------------------------------------------------------------------------------------
    body = V.body()
    scene.play(FadeIn(body), run_time=0.7)
    prof = V.profile(parabola, 3.6, 0.3, 11, edge=0.96)
    scene.play(Create(prof[0]), run_time=0.4)
    scene.play(LaggedStart(*[FadeIn(a, shift=RIGHT * 0.2) for a in prof.arrows], lag_ratio=0.07), run_time=1.6)
    scene.play(Create(prof[2]), run_time=1.0)
    ticks = VGroup()
    for s in (0.15, 0.5, 0.85):
        tip = V.tip(0.3, s, parabola, 3.6)
        d = mu.unit(np.array([-2 * 3.6 * s, V.half, 0.0]))
        ticks.add(Line(tip - d * 0.55, tip + d * 0.55, stroke_color=cfg.GEOM, stroke_width=7))
    slope = txt("slope grows steadily", cfg.FONT["body"], cfg.GEOM).move_to([3.6, 1.3, 0])
    scene.play(LaggedStart(*[Create(k) for k in ticks], lag_ratio=0.35), FadeIn(slope), run_time=1.6)
    name = boxed(txt("parabola", cfg.FONT["section"], cfg.VEL)).move_to([3.6, -0.1, 0])
    play_in(scene, t, 1, FadeIn(name, scale=1.05), run_time=0.8)

    # --- 1. hero: a dye disc stretches into a paraboloid ----------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.6)
    stage = Stage(at=STAGE_AT, zoom=1.2, yaw=-0.35, pitch=0.25, distance=24)
    rings = [Hoop([x, 0, 0], R3, cfg.WALL, axis=(1, 0, 0), width=7, stripes=0)
             for x in np.linspace(-L3 / 2, L3 / 2, 7)]
    rails = [Segment([-L3 / 2, R3 * np.cos(a), R3 * np.sin(a)], [L3 / 2, R3 * np.cos(a), R3 * np.sin(a)], cfg.WALL, 2.0,
                     0.45) for a in np.linspace(0, TAU, 8, endpoint=False)]
    centre_line = Segment([-L3 / 2, 0, 0], [L3 / 2, 0, 0], cfg.MUTED, 2.0, 0.5, dashed=True)
    progress = Knob(0.0)
    dye = Mesh(dye_grid(progress), cfg.ROSE, width=2.0, opacity=0.85, glow=True)
    dye.presence = 0.0
    stage.add_body(*rings, *rails, centre_line, dye)
    show(scene, stage, 1.0)
    holder = VMobject()
    scene.add(holder)
    scene.play(stage.fade(dye, 1.0), run_time=0.7)
    disc_tag = txt("a flat disc of dye", cfg.FONT["body"], cfg.ROSE).move_to([0, -2.6, 0])
    scene.play(FadeIn(disc_tag, shift=UP * 0.1), run_time=0.5)
    scene.wait(1.2)
    scene.play(progress.to(holder, 1.0, rate_func=linear), *stage.turn(yaw=-0.6, pitch=0.4), FadeOut(disc_tag),
               run_time=7.0)
    tags = VGroup(txt("centre races ahead", cfg.FONT["body"], cfg.VEL).move_to([3.4, 2.55, 0]),
                  txt("edge stays at the wall", cfg.FONT["body"], cfg.WALL).move_to([-3.4, 2.55, 0]))
    scene.play(FadeIn(tags[0]), run_time=0.5)
    scene.play(FadeIn(tags[1]), run_time=0.5)
    bullet = boxed(txt("Dye stretches into a bullet", cfg.FONT["section"], cfg.ROSE)).move_to([0, -2.95, 0])
    note = txt("illustrative", cfg.FONT["tiny"], cfg.MUTED).move_to([6.4, 3.4, 0])
    scene.play(FadeIn(note), run_time=0.4)
    scene.wait(1.0)
    scene.play(FadeOut(tags), run_time=0.45)
    play_in(scene, t, 2, FadeIn(bullet, scale=1.05), *stage.turn(yaw=-0.42, pitch=0.3), run_time=1.6)

    # --- 2. the equation beside the bullet ------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(bullet), stage.glide([-3.5, 0.3, 0]), stage.zoom_to(0.92), run_time=1.2)
    law = eq([r"u(r)", "=", r"\frac{\Delta P}{4\mu L}", r"\left(R^2 - r^2\right)"], cfg.FONT["section"])
    paint(law, {0: cfg.VEL, 2: cfg.PRESSURE, 3: cfg.GEOM})
    fit_width(law, 6.6)
    law.move_to([3.7, 1.5, 0])
    scene.play(Write(law), run_time=1.6)
    facts = VGroup(txt("Zero speed at the wall", cfg.FONT["body"], cfg.WALL),
                   txt("Fastest at the centre", cfg.FONT["body"], cfg.VEL))
    facts.arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([3.7, -0.4, 0])
    scene.wait(1.6)
    scene.play(FadeIn(facts[0], shift=UP * 0.1), run_time=0.6)
    scene.wait(1.0)
    play_in(scene, t, 3, FadeIn(facts[1], shift=UP * 0.1), run_time=0.6)

    # --- 3. half the cylinder → average = half the maximum -------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(law), FadeOut(facts), run_time=0.5)
    shell = [Hoop([x, 0, 0], R3 * 1.01, cfg.GEOM, axis=(1, 0, 0), width=9, stripes=0) for x in (X0, X0 + STRETCH)]
    edges = [Segment([X0, R3 * np.cos(a), R3 * np.sin(a)], [X0 + STRETCH, R3 * np.cos(a), R3 * np.sin(a)], cfg.GEOM, 3.0,
                     0.9) for a in np.linspace(0, TAU, 6, endpoint=False)]
    for item in (*shell, *edges):
        item.presence = 0.0
    stage.add_body(*shell, *edges)
    scene.play(*[stage.fade(item, 1.0) for item in (*shell, *edges)], run_time=1.0)
    cyl_tag = txt("the cylinder around it", cfg.FONT["body"], cfg.GEOM).move_to([3.7, 1.8, 0])
    scene.play(FadeIn(cyl_tag), run_time=0.5)
    half = txt("Dye fills half its volume", cfg.FONT["body"], cfg.ROSE)
    fit_width(half, 6.4)
    half.move_to([3.7, 0.6, 0])
    scene.wait(1.0)
    scene.play(FadeIn(half, shift=UP * 0.1), run_time=0.8)
    avg = boxed(eq(r"u_{\text{avg}} = \tfrac{1}{2}\,u_{\max}", cfg.FONT["section"], cfg.VEL)).move_to([3.7, -0.9, 0])
    scene.wait(1.4)
    play_in(scene, t, 4, FadeIn(avg, scale=1.05), run_time=0.8)

    # --- 4. our process pipe: 0.5 m/s average, 1 m/s at the centre ---------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stage, 0.6, FadeOut(VGroup(cyl_tag, half, avg, note)))
    pipe = FLOW.body()
    clock = Knob(0.0)
    drive(holder, clock, 1.0)
    dots = FLOW.tracers(clock, parabola, 1.9, rows=9, per_row=9, seed=10)
    prof = FLOW.profile(parabola, REACH, XF, 11, edge=0.96)
    scene.play(FadeIn(pipe), run_time=0.5)
    scene.add(dots)
    scene.play(FadeIn(prof), run_time=0.7)
    mean_x = FLOW.p(XF, 0)[0] + REACH * P.mean_speed / P.u_max
    mean_line = DashedLine([mean_x, FLOW.p(0, -1)[1], 0], [mean_x, FLOW.p(0, 1)[1], 0], stroke_color=cfg.RESULT,
                           stroke_width=4, dash_length=0.14)
    rows = VGroup(
        VGroup(txt("centre", cfg.FONT["body"], cfg.VEL), eq(rf"{fx(P.u_max)}\ \mathrm{{m/s}}", cfg.FONT["section"], cfg.VEL)),
        VGroup(txt("average", cfg.FONT["body"], cfg.RESULT),
               eq(rf"{fx(P.mean_speed, 1)}\ \mathrm{{m/s}}", cfg.FONT["section"], cfg.RESULT)),
    )
    for row in rows:
        row.arrange(DOWN, buff=0.12)
    rows.arrange(DOWN, buff=0.55).move_to([4.9, 0.5, 0])
    scene.play(FadeIn(rows[0], shift=LEFT * 0.1), run_time=0.6)
    scene.wait(0.8)
    play_in(scene, t, 5, Create(mean_line), FadeIn(rows[1], shift=LEFT * 0.1), run_time=0.8)

    # --- 5. the parabola is a balance -------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(rows), FadeOut(mean_line), run_time=0.5)
    push = VGroup(*[VecArrow(FLOW.p(0, s) + LEFT * 0.55, FLOW.p(0, s) + RIGHT * 0.2, cfg.PRESSURE, width=0.1,
                             tip_len=0.26, live=False) for s in (-0.6, -0.2, 0.2, 0.6)])
    carry = VGroup()
    for xf in (0.55, 0.85):
        for sign in (1, -1):
            carry.add(VecArrow(FLOW.p(xf, sign * 0.15), FLOW.p(xf, sign * 0.85), cfg.FLUX, width=0.09, tip_len=0.24,
                               live=False))
    words_ = VGroup(txt("pressure pushes", cfg.FONT["body"], cfg.PRESSURE),
                    txt("viscosity carries", cfg.FONT["body"], cfg.FLUX),
                    txt("momentum to the wall", cfg.FONT["body"], cfg.FLUX)).arrange(DOWN, buff=0.2)
    fit_width(words_, 5.2)
    words_.move_to([4.6, 0.5, 0])
    scene.play(LaggedStart(*[FadeIn(a, shift=RIGHT * 0.2) for a in push], lag_ratio=0.15), FadeIn(words_[0]),
               run_time=0.9)
    scene.play(LaggedStart(*[FadeIn(a) for a in carry], lag_ratio=0.1), FadeIn(words_[1:]), run_time=1.0)
    balance = boxed(txt("a balance", cfg.FONT["section"], cfg.BAL), cfg.BAL).move_to([4.9, -1.6, 0])
    scene.play(FadeIn(balance, scale=1.05), run_time=0.7)
    finish(scene, t, fill=lambda s: [Indicate(balance, color=cfg.BAL, scale_factor=1.04)])
