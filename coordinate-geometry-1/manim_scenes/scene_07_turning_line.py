"""Scene 07 — The turning line. A blue line turns about the origin. One step
across (run 1) a green ruler stands upright: the line crosses it at a height
that *is* the slope, and a big readout m follows it. Flat: 0. At 45°: 1. At 60°:
√3 ≈ 1.7. "Exactly vertical?", with a countdown. The line climbs to 80°, 85°,
88°: the crossing moves beyond the grid, a green arrow marks the direction, and the readout races.
At 90° there is no run: the green ruler and the readout vanish and a red
"undefined" takes their place. Past the vertical the line falls from left to
right, the crossing drops below the axis and m is negative (135°: −1). The
angle arc is named θ, and m = tan θ is boxed: slope is direction, written as a
number.
"""

from manim_scenes.lesson_flow import *

T = pm.TURN
P = Plane([-3.4, -0.2, 0], 1.55, (-2.4, 3.2), (-2.2, 2.2))
SIDE = 4.9


def turned(degrees: float, color: str = cfg.LINE) -> VGroup:
    """The line through the origin at this angle, clipped to the plane."""
    return P.line(pm.Line.point_angle((0, 0), degrees * DEG), color, 8)


def crossing(degrees: float) -> tuple[float, float] | None:
    """Where the line meets the ruler x = 1: the point (1, m)."""
    m = T.slope(degrees)
    return None if m is None else (1.0, m)


class Scene07TurningLine(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "07", "The turning line")
    deg = Knob(25.0)
    turn = lambda v, **k: deg.to(line, v, **k)

    # --- 0. flat: slope zero -------------------------------------------------------------------------------------------
    line = LiveDraw(lambda: turned(deg()), alpha=0.0)
    lo, hi = P.y_range

    def ruler() -> VGroup:
        c = crossing(deg())
        out = VGroup(P.seg((1, lo), (1, hi), cfg.YC, 2.5, dashed=26, opacity=0.5), P.seg((0, 0), (1, 0), cfg.XC, 9))
        if c is not None:
            rise = float(np.clip(c[1], lo, hi))
            out.add(P.seg((1, 0), (1, rise if abs(rise) > 1e-3 else 1e-3), cfg.YC, 10))
            if lo <= c[1] <= hi:
                out.add(P.dot(c, cfg.SPECIAL, 0.11))
            else:
                tip = P.p(1, rise)
                base = tip - np.sign(rise) * UP * 0.38
                out.add(Arrow(base, tip, buff=0, color=cfg.YC, stroke_width=5,
                              tip_length=0.17, max_tip_length_to_length_ratio=0.55))
        return out

    rule = LiveDraw(ruler, alpha=0.0)
    rule.keep_in_frame = True
    scene.add(rule, line)
    m_live = readout("m =", lambda: float(np.clip(T.slope(deg()) if T.slope(deg()) is not None else 0, -99, 99)), 1, "", cfg.LINE, size=92)
    m_live.move_to([SIDE, 1.4, 0])
    scene.play(FadeIn(P.group), line.fade_to(1.0), run_time=0.8)
    one = eq("1", cfg.FONT["body"], cfg.XC).next_to(P.p(0.5, 0), DOWN, buff=0.18)
    scene.play(rule.fade_to(1.0), FadeIn(m_live), FadeIn(one), run_time=0.7)
    play_in(scene, t, 1, turn(T.flat), run_time=1.8)

    # --- 1. 45° and 60° -------------------------------------------------------------------------------------------------
    beat(scene, t, 1)

    def angle_card(d: float) -> MathTex:
        return eq(rf"{int(d)}^{{\circ}}", cfg.FONT["title"], cfg.ANGLE).move_to([SIDE, 3.0, 0])

    arc = LiveDraw(lambda: angle_arc(P, (0, 0), deg() * DEG, 0.55), alpha=0.0)
    scene.add(arc)
    scene.play(arc.fade_to(1.0), turn(T.diagonal), run_time=1.6)
    a45 = angle_card(T.diagonal)
    scene.play(FadeIn(a45), run_time=0.4)
    scene.wait(1.6)
    scene.play(FadeOut(a45), run_time=0.3)
    scene.play(turn(T.steep), run_time=1.4)
    a60 = angle_card(T.steep)
    root = eq(r"\sqrt{3} \approx " + rd.fixed(T.slope(T.steep), 1), cfg.FONT["section"], cfg.LINE).move_to([SIDE, 0.0, 0])
    scene.play(FadeIn(a60), FadeIn(root), run_time=0.5)

    # --- 2. vertical? predict --------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(a60), FadeOut(root), run_time=0.3)
    ask = txt("exactly vertical?", cfg.FONT["body"], cfg.WHITE).move_to([SIDE, 3.0, 0])
    ghost_line = VGroup(P.seg((0, lo), (0, hi), cfg.WHITE, 5, dashed=22, opacity=0.8))
    scene.play(FadeIn(ask), FadeIn(ghost_line), run_time=0.6)
    cue(scene, t, beat_time(scene, 3) - 3.5)
    countdown(scene, [SIDE, -0.6, 0], 3)
    play_in(scene, t, 3, FadeOut(ask), run_time=0.3)

    # --- 3. the number races away, then nothing ----------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(turn(80), run_time=1.2)
    scene.play(turn(85), run_time=0.9)
    scene.play(turn(88.5), run_time=1.2)
    stop(m_live)
    scene.play(turn(T.vertical), FadeOut(m_live), FadeOut(ghost_line), rule.fade_to(0.0), FadeOut(one), run_time=0.8)
    zero = paint(eq(["{" + r"\text{rise}", r"\over", "0}"], cfg.FONT["title"], cfg.WHITE), {0: cfg.YC, 2: cfg.MISS}).move_to([SIDE, 1.7, 0])
    scene.play(FadeIn(zero, shift=UP * 0.1), run_time=0.6)
    scene.wait(0.6)
    scene.play(Create(strike(zero)), run_time=0.5)
    undef = result_label("undefined", cfg.MISS, cfg.FONT["title"]).move_to([SIDE, -0.1, 0])
    cue(scene, t, beat_time(scene, 4) - 3.2)
    scene.play(FadeIn(undef, scale=1.1), run_time=0.6)

    # --- 4. past the vertical: falling, negative ------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, line, rule, arc, *[m for m in scene.mobjects if m is P.group], run_time=0.4)
    scene.play(turn(100), rule.fade_to(1.0), run_time=0.8)
    m_live = readout("m =", lambda: float(np.clip(T.slope(deg()) or 0, -99, 99)), 1, "", cfg.LINE, size=92).move_to([SIDE, 1.4, 0])
    scene.play(FadeIn(m_live), run_time=0.3)
    scene.play(turn(T.falling), run_time=1.8)
    neg = txt("falling: negative", cfg.FONT["small"], cfg.WHITE).move_to([SIDE, 0.1, 0])
    play_in(scene, t, 5, FadeIn(neg), run_time=0.5)

    # --- 5. m = tan θ ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(neg), turn(T.diagonal - 8), run_time=1.2)
    theta = ghost(scene, lambda: eq(r"\theta", cfg.FONT["section"], cfg.ANGLE).move_to(
        P.p(0.76 * np.cos(deg() * DEG / 2), 0.76 * np.sin(deg() * DEG / 2))))
    ratio = paint(eq(["m", "=", "{" + r"\text{rise}", r"\over", r"\text{run}}", "=", r"\tan\theta"], cfg.FONT["section"], cfg.WHITE),
                  {0: cfg.LINE, 2: cfg.YC, 4: cfg.XC, 6: cfg.ANGLE}).move_to([SIDE, -0.5, 0])
    scene.play(theta.fade_to(1.0), run_time=0.4)
    scene.play(FadeIn(ratio, shift=UP * 0.1), run_time=0.8)
    cue(scene, t, beat_time(scene, 5) + 5.0)
    box = boxed(paint(eq(["m", "=", r"\tan\theta"], cfg.FONT["title"], cfg.WHITE), {0: cfg.LINE, 2: cfg.ANGLE}), cfg.GOLD, 0.28).move_to([SIDE, -0.5, 0])
    scene.play(FadeOut(ratio), run_time=0.3)
    scene.play(FadeIn(box.body), Create(box.frame), run_time=0.7)
    line_txt = VGroup(txt("slope is direction,", cfg.FONT["small"], cfg.WHITE), txt("written as a number", cfg.FONT["small"], cfg.WHITE)).arrange(DOWN, buff=0.12).move_to([SIDE, -2.5, 0])
    scene.play(FadeIn(line_txt), run_time=0.6)
    finish(scene, t, fill=lambda left: [turn(58, rate_func=there_and_back)])
