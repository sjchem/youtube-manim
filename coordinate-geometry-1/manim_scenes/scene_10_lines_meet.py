"""Scene 10 — When lines meet. On a railway track (a computed pinhole view), the
two rails run to one point on the horizon. The camera climbs and tips until it
looks straight down: equal double arrows show that the gap never changes. The
view rolls, and the rails become two blue parallel lines, "same slope, different
places". On the plane, y = ½x + 1 (blue) and y = −2x + 6 (orange) cross once, at
the magenta point (2, 2). The point is put into both rules, one at a time, and
each earns a tick. "Solving two equations = finding where two lines meet." Then
two taxis: ₹50 + ₹20 per km against ₹100 + ₹10 per km. They cost the same at
5 km; before it the first line is the lower one, after it the second
("illustrative fares").
"""

from manim_scenes.lesson_flow import *

R, X = pm.PAIR, pm.TAXI
P = Plane([-3.6, -1.1, 0], 0.86, (-4, 6), (-2, 5))
F = Plane([-5.9, -2.75, 0], 1.02, (0, 8.2), (0, 215), y_unit=0.0258, grid=False, names=False)
SIDE = 5.0
GAUGE = 0.75           # half the distance between the rails


class Scene10LinesMeet(Scene):
    def construct(self) -> None:
        play_scene(self)


def track_view(height: float, pitch: float, roll: float, focal: float = 9.0):
    """Pinhole camera above a straight track: ground (across, along) → screen, and the depth."""
    s, c = np.sin(pitch), np.cos(pitch)
    cr, sr = np.cos(roll), np.sin(roll)

    def see(across: float, along: float) -> tuple[np.ndarray, float]:
        depth = height * s + along * c
        u, v = focal * across / depth, focal * (along * s - height * c) / depth
        return np.array([cr * u - sr * v, sr * u + cr * v, 0.0]), depth
    return see


def track(height: float, pitch: float, roll: float, blue: float = 0.0) -> VGroup:
    """Rails, sleepers and ground. ``blue`` mixes the steel into the line colour."""
    see = track_view(height, pitch, roll)
    c = max(float(np.cos(pitch)), 1e-6)
    near = max(-14.0, (0.45 - height * np.sin(pitch)) / c)       # nothing behind the camera
    far = 14.0 if c < 0.05 else 90.0
    out = VGroup()
    horizon = 9.0 * np.tan(min(pitch, 1.5))
    if horizon < 5:
        out.add(Polygon([-9.4, horizon, 0], [9.4, horizon, 0], [9.4, -5, 0], [-9.4, -5, 0], stroke_width=0, fill_color="#0C2536", fill_opacity=0.85 * (1 - blue)))
    for z in np.arange(np.ceil(near), min(far, 46.0), 1.0):
        (a, d), (b, _) = see(-1.25, z), see(1.25, z)
        out.add(Line(a, b, stroke_color="#7A6552", stroke_width=float(np.clip(70 / d, 1.0, 22)), stroke_opacity=(1 - blue) * float(np.clip(1.2 - z / 46, 0.1, 0.9))))
    steel = mu.mix("#C9D6E0", cfg.LINE, blue)
    for side in (-GAUGE, GAUGE):
        half = 0.055
        quad = [see(side - half, near)[0], see(side - half, far)[0], see(side + half, far)[0], see(side + half, near)[0]]
        out.add(Polygon(*quad, stroke_color=steel, stroke_width=1.5, fill_color=steel, fill_opacity=1))
    return out


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "10", "When lines meet")

    # --- 0. rails that seem to meet ---------------------------------------------------------------------------------------
    h, tip, roll, blue = Knob(1.5), Knob(6.0), Knob(0.0), Knob(0.0)
    rails = ghost(scene, lambda: track(h(), tip() * DEG, roll() * DEG, blue()))
    scene.play(rails.fade_to(1.0), run_time=1.0)
    far = glow_dot([0, 9 * np.tan(6 * DEG), 0], cfg.SPECIAL, 0.12)
    ask = txt("do they meet?", cfg.FONT["title"], cfg.WHITE).move_to([0, 2.35, 0])
    cue(scene, t, 3.6)
    play_in(scene, t, 1, FadeIn(far, scale=2), FadeIn(ask), run_time=0.6)

    # --- 1. fly up and look down ----------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(far), FadeOut(ask), run_time=0.3)
    scene.play(h.to(rails, 5.0), tip.to(rails, 90), run_time=2.6)
    gap = 9 * GAUGE / 5.0
    arrows = VGroup(*[DoubleArrow([-gap + 0.1, y, 0], [gap - 0.1, y, 0], buff=0, stroke_color=cfg.GOLD, stroke_width=6, tip_length=0.2) for y in (-2.4, 0, 2.4)])
    scene.play(LaggedStart(*[GrowFromCenter(a) for a in arrows], lag_ratio=0.25), run_time=1.0)
    cue(scene, t, beat_time(scene, 1) + 5.2)
    scene.play(FadeOut(arrows), run_time=0.3)
    scene.play(roll.to(rails, -58), blue.to(rails, 1.0), run_time=1.5)
    par = chip("same slope: parallel", cfg.LINE, cfg.FONT["body"]).move_to([4.2, -2.6, 0])
    play_in(scene, t, 2, FadeIn(par), run_time=0.5)

    # --- 2. different slopes: one crossing -----------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(rails.fade_to(0.0), FadeOut(par), run_time=0.5)
    stop(rails)
    scene.remove(rails)
    half = rd.frac_tex(rd.frac(R.m1))
    e1 = paint(eq(["y", "=", half, "x", "+", rd.number_tex(R.c1)], cfg.FONT["title"], cfg.LINE), {}).move_to([SIDE, 2.7, 0])
    e2 = eq(["y", "=", rd.number_tex(R.m2), "x", "+", rd.number_tex(R.c2)], cfg.FONT["title"], cfg.LINE2).move_to([SIDE, 1.5, 0])
    l1, l2 = P.line(R.first, cfg.LINE, 7), P.line(R.second, cfg.LINE2, 7)
    scene.play(FadeIn(P.group), run_time=0.5)
    cue(scene, t, beat_time(scene, 2) + 2.6)
    scene.play(Create(l1), FadeIn(e1), run_time=1.0)
    cue(scene, t, beat_time(scene, 2) + 5.2)
    scene.play(Create(l2), FadeIn(e2), run_time=1.0)
    dot = P.dot(R.crossing, cfg.SPECIAL, 0.15)
    play_in(scene, t, 3, FadeIn(dot, scale=3), run_time=0.6)

    # --- 3. the crossing passes both tests -------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    tag = P.tag(R.crossing, side=RIGHT, size=cfg.FONT["body"], buff=0.4).shift(DOWN * 0.12)
    scene.play(FadeIn(tag), run_time=0.5)
    cx, cy = (rd.number_tex(v) for v in R.crossing)
    tests = VGroup()
    for m, c, color, y in ((half, R.c1, cfg.LINE, -0.2), (rd.number_tex(R.m2), R.c2, cfg.LINE2, -1.4)):
        row = paint(eq([m, r"\times", cx, "+", rd.number_tex(c), "=", cy], cfg.FONT["section"], cfg.WHITE), {0: color, 4: color, 2: cfg.XC, 6: cfg.YC})
        tests.add(VGroup(row, verdict(True, 0.28)).arrange(RIGHT, buff=0.35).move_to([SIDE, y, 0]))
    cue(scene, t, beat_time(scene, 3) + 5.0)
    scene.play(FadeIn(tests[0][0], shift=UP * 0.1), run_time=0.6)
    cue(scene, t, beat_time(scene, 3) + 7.2)
    scene.play(Create(tests[0][1]), Indicate(l1.core, color=cfg.WHITE, scale_factor=1.0), run_time=0.6)
    scene.play(FadeIn(tests[1][0], shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 4, Create(tests[1][1]), Indicate(l2.core, color=cfg.WHITE, scale_factor=1.0), run_time=0.6)

    # --- 4. solving = meeting ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(tests), run_time=0.4)
    brace = VGroup(txt("solve both", cfg.FONT["title"], cfg.WHITE), eq("=", cfg.FONT["title"], cfg.GOLD), txt("where they meet", cfg.FONT["section"], cfg.SPECIAL)).arrange(DOWN, buff=0.22).move_to([SIDE, -1.1, 0])
    scene.play(FadeIn(brace, lag_ratio=0.3), run_time=1.2)
    play_in(scene, t, 5, Flash(P.p(R.crossing), color=cfg.SPECIAL, line_length=0.35, flash_radius=0.3), run_time=0.8)

    # --- 5. two taxis -------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.4)
    graph = fare_axes(F, (1, 2, 3, 4, 5, 6, 7), (50, 100, 150, 200))
    end = 8.0
    first = Line(F.p(0, X.fare(0)), F.p(end, X.fare(end)), stroke_color=cfg.LINE, stroke_width=7)
    second = Line(F.p(0, X.fare2(0)), F.p(end, X.fare2(end)), stroke_color=cfg.LINE2, stroke_width=7)
    scene.play(FadeIn(graph), run_time=0.5)
    row1 = VGroup(car(cfg.LINE, 1.0, sign=True), eq(rf"{rd.number_tex(X.rate)}x + {rd.number_tex(X.fee)}", cfg.FONT["section"], cfg.LINE)).arrange(RIGHT, buff=0.35).move_to([5.3, 2.8, 0])
    row2 = VGroup(car(cfg.LINE2, 1.0, sign=True), eq(rf"{rd.number_tex(X.rate2)}x + {rd.number_tex(X.fee2)}", cfg.FONT["section"], cfg.LINE2)).arrange(RIGHT, buff=0.35).move_to([5.3, 1.7, 0])
    row2.align_to(row1, LEFT)
    scene.play(Create(first), FadeIn(row1), run_time=0.9)
    scene.play(Create(second), FadeIn(row2), run_time=1.0)
    ask = txt("cheaper?", cfg.FONT["section"], cfg.WHITE).move_to([5.4, 0.2, 0])
    cue(scene, t, beat_time(scene, 5) + 6.8)
    scene.play(FadeIn(ask), run_time=0.5)
    cue(scene, t, beat_time(scene, 5) + 9.0)
    cross = F.dot((X.even, X.fare(X.even)), cfg.SPECIAL, 0.15)
    drop = F.seg((X.even, 0), (X.even, X.fare(X.even)), cfg.SPECIAL, 3.5, dashed=18)
    five = boxed(txt(f"{int(X.even)} km", cfg.FONT["title"], cfg.WHITE), cfg.GOLD, 0.25).move_to([5.4, 0.2, 0])
    scene.play(FadeOut(ask), FadeIn(cross, scale=3), run_time=0.6)
    scene.play(Create(drop), FadeIn(five), run_time=0.6)
    lo = Line(F.p(0, X.fare(0)), F.p(X.even, X.fare(X.even)), stroke_color=cfg.LINE, stroke_width=14)
    hi = Line(F.p(X.even, X.fare2(X.even)), F.p(end, X.fare2(end)), stroke_color=cfg.LINE2, stroke_width=14)
    under = txt("shorter: first taxi", cfg.FONT["small"], cfg.LINE).move_to([5.4, -1.2, 0])
    over = txt("longer: second taxi", cfg.FONT["small"], cfg.LINE2).move_to([5.4, -1.9, 0])
    scene.play(first.animate.set_stroke(opacity=0.35), second.animate.set_stroke(opacity=0.35), Create(lo), FadeIn(under), run_time=1.0)
    cue(scene, t, beat_time(scene, 5) + 13.6)
    scene.play(Create(hi), FadeIn(over), run_time=1.0)
    scene.play(FadeIn(note("illustrative fares").move_to([5.4, -3.0, 0])), run_time=0.4)
    finish(scene, t, fill=lambda left: [Indicate(five.body, color=cfg.GOLD)])
