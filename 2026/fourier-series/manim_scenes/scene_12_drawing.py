"""Scene 12 — Drawing with clocks. The ♫ outline (``DRAWING.outline``) appears
with the question "a drawing?". A rose pen runs round it once while two
graphs on the right trace its across position x(t) and its up position y(t):
both repeat. They combine into one complex number z(t) = x(t) + i y(t) (a
chip recalls the complex-numbers lesson): one repeating pattern in the plane.
The lock machine on it: two clocks with the same size, one turning
counterclockwise (n = +1) and one clockwise (n = −1), with turn arrows. Then
the build, each stage drawing one full cycle with its clocks tip to tail from
the centre c₀ (``DRAWING.clocks``): 1 clock — a circle; 5 — a lumpy blob; 25
— the notes appear (the earlier results stay as faint ghosts). Finally 100
clocks draw the hero ♫: the sharp corners snap into place, and the original
outline lights up beneath it (``DRAWING.error`` falls from stage to stage).
"""

from manim_scenes.lesson_flow import *

D = pm.DRAWING
SMALL = Plane([-4.2, -0.2, 0], 1.6)
BIG = Plane([-1.3, -0.25, 0], 2.75)
GX = Graph([0.4, 1.55, 0], x_unit=5.4, y_unit=0.95, x_range=(0, 1.05), y_range=(-1.2, 1.2), x_label="t")
GY = Graph([0.4, -1.75, 0], x_unit=5.4, y_unit=0.95, x_range=(0, 1.05), y_range=(-1.2, 1.2), x_label="t")
SIDE_X = 4.6


class Scene12Drawing(Scene):
    def construct(self) -> None:
        play_scene(self)


def pen_at(ts):
    """The outline at time(s) t in cycles (periodic linear interpolation of the samples)."""
    z = np.append(D.outline, D.outline[0])
    s = np.mod(np.asarray(ts, dtype=float), 1.0) * D.samples
    grid = np.arange(D.samples + 1)
    return np.interp(s, grid, z.real) + 1j * np.interp(s, grid, z.imag)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "12", "Drawing with clocks")

    # --- 0. a drawing? --------------------------------------------------------------------------------------------------
    outline = SMALL.path(D.outline, cfg.SUM, 5, closed=True)
    scene.play(Create(outline), run_time=1.8)
    ask = txt("could clocks draw this?", cfg.FONT["section"], cfg.GOLD).move_to([2.6, 0.0, 0])
    play_in(scene, t, 1, FadeIn(ask, shift=LEFT * 0.15), run_time=0.7)

    # --- 1. a pen: across and up both repeat ---------------------------------------------------------------------------------
    beat(scene, t, 1)
    pen_t = ValueTracker(0.0)
    scene.play(FadeOut(ask), outline.animate.set_stroke(opacity=0.35), FadeIn(GX.axes), FadeIn(GY.axes),
               FadeIn(GX.names), FadeIn(GY.names), run_time=0.6)
    names = VGroup(VGroup(txt("across", cfg.FONT["small"], cfg.SKY), eq("x(t)", cfg.FONT["small"], cfg.SKY)).arrange(RIGHT, buff=0.2)
                   .next_to(GX.p(0, 1.2), RIGHT, buff=0.25),
                   VGroup(txt("up", cfg.FONT["small"], cfg.AMBER), eq("y(t)", cfg.FONT["small"], cfg.AMBER)).arrange(RIGHT, buff=0.2)
                   .next_to(GY.p(0, 1.2), RIGHT, buff=0.25))
    pen_trail = Trail(SMALL, pen_at, pen_t.get_value, cfg.SUM, width=5, per_cycle=1600)
    pen = live(VGroup(), lambda: glow_dot(SMALL.p(complex(pen_at(pen_t.get_value()))), cfg.ANGLE, 0.11))
    tx = GX.trace(lambda s: pen_at(s).real, pen_t.get_value, cfg.SKY, 4, samples_per_unit=1600)
    ty = GY.trace(lambda s: pen_at(s).imag, pen_t.get_value, cfg.AMBER, 4, samples_per_unit=1600)
    scene.add(pen_trail, tx, ty, pen)
    scene.play(FadeIn(names), run_time=0.4)
    scene.play(pen_t.animate(rate_func=linear).set_value(1.0), run_time=6.6)
    freeze(pen_trail, tx, ty, pen)
    repeat = txt("both repeat", cfg.FONT["body"], cfg.GOLD).move_to([SIDE_X + 0.6, 0.0, 0])
    play_in(scene, t, 2, FadeIn(repeat), run_time=0.5)

    # --- 2. one complex number: z = x + iy -------------------------------------------------------------------------------
    beat(scene, t, 2)
    z_eq = eq([r"z(t)", r"=", r"x(t)", r"+", r"i\,y(t)"], cfg.FONT["title"])
    paint(z_eq, {0: cfg.SUM, 2: cfg.SKY, 4: cfg.AMBER})
    z_eq.move_to([2.6, 0.7, 0])
    scene.play(FadeOut(repeat), FadeOut(names), FadeOut(tx), FadeOut(ty), FadeOut(GX.axes), FadeOut(GY.axes),
               FadeOut(GX.names), FadeOut(GY.names), run_time=0.6)
    scene.play(FadeIn(z_eq, shift=UP * 0.1), run_time=0.8)
    lesson = chip("as in our complex numbers lesson", cfg.MUTED, cfg.FONT["small"]).move_to([2.6, -0.6, 0])
    scene.play(FadeIn(lesson), run_time=0.5)
    scene.wait(1.4)
    one = txt("one repeating pattern in the plane", cfg.FONT["body"], cfg.SUM).move_to([2.6, -1.9, 0])
    pen_t.set_value(0.0)
    pen_trail2 = Trail(SMALL, pen_at, pen_t.get_value, cfg.SUM, width=6, per_cycle=1600)
    pen2 = live(VGroup(), lambda: glow_dot(SMALL.p(complex(pen_at(pen_t.get_value()))), cfg.ANGLE, 0.11))
    scene.remove(pen_trail, pen)
    scene.add(pen_trail2, pen2)
    scene.play(FadeIn(one, shift=UP * 0.1), pen_t.animate(rate_func=linear).set_value(1.0), run_time=4.0)
    freeze(pen_trail2, pen2)
    beat(scene, t, 3)

    # --- 3. the lock machine: clocks turn both ways ----------------------------------------------------------------------
    clear(scene, run_time=0.5)
    spin = ValueTracker(0.0)
    pair = []
    for k, n in enumerate((1, -1)):
        clock_ = D.clocks(2)[k]
        plane = Plane([-3.3 + 6.6 * k, -0.4, 0], 1.7)
        unit_clock = pm.Clock(clock_.n, 1.0, clock_.phase)
        rim = Circle(radius=plane.unit, stroke_color=cfg.MUTED, stroke_width=2.5, stroke_opacity=0.6).move_to(plane.centre)
        color = cfg.SKY if n > 0 else cfg.AMBER
        arm = VecArrow(plane.centre, lambda u=unit_clock, pl=plane: pl.p(complex(u.at(spin.get_value()))), color, width=0.09)
        turn = turn_arrow(plane.centre, plane.unit + 0.35, 0.4 if n > 0 else PI - 0.4, 1.4 * np.sign(n), color, 6, 0.28)
        label = VGroup(eq(rf"n = {'+' if n > 0 else '-'}1", cfg.FONT["body"], color),
                       txt("counterclockwise" if n > 0 else "clockwise", cfg.FONT["small"], color)) \
            .arrange(DOWN, buff=0.15).next_to(rim, DOWN, buff=0.55)
        pair.append(VGroup(rim, arm, turn, label))
    scene.play(*[FadeIn(p) for p in pair], run_time=0.8)
    both = txt("this time, clocks turn both ways", cfg.FONT["section"], cfg.GOLD).move_to([0, 2.55, 0])
    scene.play(FadeIn(both, shift=DOWN * 0.1), spin.animate(rate_func=linear).set_value(0.5), run_time=2.0)
    play_in(scene, t, 4, spin.animate(rate_func=linear).set_value(1.5), run_time=4.2)

    # --- 4. 1, 5, 25 clocks ---------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.4)
    ghosts = VGroup()
    words = {1: "a circle", 5: "a lumpy blob", 25: "the notes appear", 100: "sharp corners\nsnap into place"}
    readout_ = None
    for stage, run_time in zip(D.stages, (1.7, 1.9, 2.2, 5.0)):
        clocks = D.clocks(stage)
        clock = ValueTracker(0.0)
        chain_ = ClockChain(BIG, clocks, clock.get_value, base=D.centre, arrows=stage <= 5, circle_opacity=0.35,
                            circle_width=1.6, arm_color=cfg.SKY, arm_width=0.06, tip_radius=0.06)
        trail = Trail(BIG, lambda s, c=clocks: D.rebuild(c, s), clock.get_value, cfg.SUM, width=5 if stage < 100 else 6,
                      per_cycle=1800)
        head = VGroup(txt(fx(stage), cfg.FONT["title"], cfg.GOLD), txt("clock" if stage == 1 else "clocks", cfg.FONT["body"], cfg.MUTED)) \
            .arrange(RIGHT, buff=0.25, aligned_edge=DOWN)
        what = txt(words[stage], cfg.FONT["body"], cfg.SUM)
        new_readout = VGroup(head, what).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([SIDE_X, 1.2, 0])
        new_readout.shift(RIGHT * (2.3 - new_readout.get_left()[0]))
        if stage == D.stages[-1]:
            beat(scene, t, 5)
        if readout_ is not None:
            scene.play(FadeOut(readout_), run_time=0.2)
        scene.add(chain_, trail)
        scene.play(FadeIn(new_readout[0]), run_time=0.3)
        scene.play(clock.animate(rate_func=linear).set_value(1.0), run_time=run_time)
        scene.play(FadeIn(what, shift=UP * 0.1), run_time=0.4)
        freeze(trail)
        readout_ = new_readout
        if stage != D.stages[-1]:
            freeze(chain_)
            ghost = BIG.path(D.rebuild(clocks, np.linspace(0, 1, 900)), cfg.SKY, 2.5, glow=False, opacity=0.25, closed=True)
            scene.play(FadeOut(chain_), FadeOut(trail), FadeIn(ghost), run_time=0.4)
            scene.remove(chain_, trail)
            ghosts.add(ghost)
        else:
            scene.play(FadeOut(ghosts), chain_.fade_to(0.0), run_time=0.6)
            freeze(chain_)
    finish(scene, t, fill=lambda left: [Indicate(readout_[1], color=cfg.GOLD, scale_factor=1.05)])
