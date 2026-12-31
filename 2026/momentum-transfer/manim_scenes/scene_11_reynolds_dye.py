"""Scene 11 — Reynolds' dye. A medallion for Osborne Reynolds and the year
(``momentum_models.REYNOLDS_YEAR``) opens the scene, then his experiment: a
glass tube of water fed from a tank on the left, with a thin needle
releasing rose dye on the centre line. The dye is a live stream of particles
carried along the tube. A speed bar on the right rises in three steps. At
low speed the dye is a perfect straight thread and the chip reads "laminar";
faster, the thread waves with an amplitude that grows downstream
("transition"); faster still, it bursts into a cloud that fills the tube,
with purple swirls from the seeded eddy field (``momentum_models.DYE``)
turning inside it ("turbulent"). The picture is labelled illustrative.
Finally the tube fades to four chips — speed, diameter, density, viscosity —
which slide together into a box: "one number".
"""

from manim_scenes.lesson_flow import *

TUBE = PipeView([0.5, 0.1, 0], 10.6, 1.05, wall=0.12)
N_DYE = 560
SPEED = 0.16                 # tube lengths per second, as a fraction
MODES = ("laminar", "transition", "turbulent")
MODE_COLORS = (regime_color(pm.LAMINAR_LIMIT / 2), regime_color((pm.LAMINAR_LIMIT + pm.TURBULENT_LIMIT) / 2),
               regime_color(pm.TURBULENT_LIMIT * 2))


class Scene11ReynoldsDye(Scene):
    def construct(self) -> None:
        play_scene(self)


def dye_stream(clock: Knob, mode: Knob) -> VGroup:
    """Rose dye particles leaving the needle: a thread (mode 0), a growing wave (1), a cloud (2)."""
    rng = np.random.default_rng(pm.DYE.seed)
    phase = rng.uniform(0, 1, N_DYE)
    zeta = rng.uniform(-1, 1, N_DYE)
    twist = rng.uniform(0, TAU, N_DYE)
    cx, cy, strength, size = pm.DYE.eddy_field()
    dots = VGroup(*[Dot(radius=0.045, color=cfg.ROSE, fill_opacity=0.9) for _ in range(N_DYE)])

    def place(group: VGroup) -> None:
        tt, m = clock(), mode()
        xf = (phase + SPEED * tt) % 1.0
        wave = np.clip(m, 0, 1) * 0.42 * xf ** 1.4 * np.sin(TAU * 3.2 * xf - 4.0 * tt)
        burst = np.clip(m - 1, 0, 1)
        mixing = np.tanh(4.0 * np.maximum(xf - 0.12, 0))
        cloud = burst * mixing * 0.9 * np.sin(twist + 1.7 * tt + 6.0 * xf + 2.0 * zeta)
        swirl = np.zeros_like(xf)
        for x0, y0, s, r in zip(cx, cy, strength, size):
            swirl += s * np.exp(-((xf - x0) ** 2) / r ** 2) * 0.25 * np.sin(5 * tt + 9 * xf)
        y = 0.93 * np.tanh((wave * (1 - burst) + cloud + burst * mixing * swirl) / 0.93)
        for k, dot in enumerate(group):
            dot.move_to(TUBE.p(xf[k], y[k]))
            dot.set_opacity(0.0 if xf[k] < 0.01 else 0.9)
    place(dots)
    dots.add_updater(place)
    return dots


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "11", "Reynolds' dye")

    # --- 0. 1883: Reynolds' glass tube ----------------------------------------------------------------------------------------------
    medal = medallion("OR", "Osborne Reynolds", str(pm.REYNOLDS_YEAR), cfg.RE).move_to([0, 0.6, 0])
    scene.play(FadeIn(medal, scale=0.95), run_time=0.9)
    scene.wait(2.6)
    byline = txt(f"Osborne Reynolds, {pm.REYNOLDS_YEAR}", cfg.FONT["body"], cfg.RE).move_to([2.6, 2.45, 0])
    scene.play(FadeOut(medal, scale=0.8), run_time=0.6)
    scene.play(FadeIn(byline, shift=DOWN * 0.1), run_time=0.5)
    glass = VGroup(TUBE.fluid(cfg.WATER_FILL, 0.22), TUBE.walls(mu.mix(cfg.WALL, cfg.WHITE, 0.35), hatch=False))
    tank = RoundedRectangle(width=1.2, height=2.9, corner_radius=0.12, stroke_color=cfg.WALL, stroke_width=3,
                            fill_color=cfg.WATER_FILL, fill_opacity=0.3)
    tank.next_to(TUBE.p(0, 0), LEFT, buff=0)
    needle = VGroup(Line(TUBE.p(0, 0) + LEFT * 0.4 + UP * 1.4, TUBE.p(0, 0) + LEFT * 0.4, stroke_color=cfg.WHITE,
                         stroke_width=3),
                    Line(TUBE.p(0, 0) + LEFT * 0.4, TUBE.p(0, 0) + RIGHT * 0.05, stroke_color=cfg.WHITE, stroke_width=3))
    dye_jar = RoundedRectangle(width=0.5, height=0.5, corner_radius=0.08, stroke_color=cfg.ROSE, stroke_width=3,
                               fill_color=cfg.ROSE, fill_opacity=0.6).move_to(needle[0].get_start() + UP * 0.25)
    scene.play(FadeIn(glass), FadeIn(tank), run_time=0.8)
    scene.play(Create(needle), FadeIn(dye_jar), run_time=0.6)
    names = VGroup(txt("water", cfg.FONT["small"], cfg.WATER_FILL).next_to(tank, DOWN, buff=0.2),
                   txt("dye", cfg.FONT["small"], cfg.ROSE).next_to(dye_jar, RIGHT, buff=0.2),
                   txt("glass tube", cfg.FONT["small"], cfg.MUTED).next_to(TUBE.p(0.75, -1), DOWN, buff=0.3))
    clock, mode, speed = Knob(0.0), Knob(0.0), Knob(0.0)
    holder = VMobject()
    drive(holder, clock, 1.0)
    scene.add(holder)
    stream = dye_stream(clock, mode)
    meter = bar_meter(lambda: speed(), 3.0, at=[6.9, 0.1, 0], height=2.4, width=0.45, color=cfg.VEL)
    meter_tag = txt("speed", cfg.FONT["small"], cfg.VEL).next_to(meter, UP, buff=0.15)
    note = txt("illustrative", cfg.FONT["tiny"], cfg.MUTED).move_to([5.9, -3.3, 0])
    scene.play(FadeIn(names), FadeIn(meter), FadeIn(meter_tag), FadeIn(note), run_time=0.7)
    play_in(scene, t, 1, speed.to(holder, 1.0), run_time=1.0)

    # --- 1. low speed: a perfect thread -----------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.add(stream)
    scene.play(FadeOut(names), run_time=0.4)
    chip_y = -2.35
    chips = [chip(name, color, cfg.FONT["section"]).move_to([0.5, chip_y, 0]) for name, color in zip(MODES, MODE_COLORS)]
    scene.wait(3.2)
    play_in(scene, t, 2, FadeIn(chips[0], shift=UP * 0.1), run_time=0.7)

    # --- 2. faster: the thread waves ------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(speed.to(holder, 2.0), mode.to(holder, 1.0), run_time=1.6)
    scene.play(fade_through(chips[0], chips[1]), run_time=0.7)
    scene.remove(chips[0])
    play_in(scene, t, 3, Wait(), run_time=0.5)

    # --- 3. faster still: eddies fill the tube -------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    cx, cy, strength, size = pm.DYE.eddy_field()
    swirls = VGroup()
    for k in range(0, len(cx), 3):
        if cx[k] > 0.25:
            swirls.add(swirl(TUBE.p(cx[k], cy[k] * 0.85), 0.16 + size[k] * 1.4, cfg.EDDY, clockwise=strength[k] < 0,
                             width=4))
    scene.play(speed.to(holder, 3.0), mode.to(holder, 2.0), run_time=1.8)
    scene.play(LaggedStart(*[FadeIn(s, scale=0.6) for s in swirls], lag_ratio=0.1), fade_through(chips[1], chips[2]),
               run_time=1.0)
    scene.remove(chips[1])
    spin = Knob(0.0)
    drive(holder, spin, 1.2)
    for s in swirls:
        centre = s.get_center()
        s.add_updater(lambda m, dt, c=centre: m.rotate(-1.6 * dt, about_point=c))
    play_in(scene, t, 4, Wait(), run_time=0.5)

    # --- 4. not speed alone: one number ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    for s in swirls:
        s.clear_updaters()
    stream.clear_updaters()
    meter[2].clear_updaters()
    clear(scene, run_time=0.7)
    factors = VGroup(*[chip(name, color, cfg.FONT["body"]) for name, color in
                       (("speed", cfg.VEL), ("diameter", cfg.GEOM), ("density", cfg.WHITE), ("viscosity", cfg.VISC))])
    factors.arrange(RIGHT, buff=0.45).move_to([0, 1.2, 0])
    fit_width(factors, 12.5)
    scene.play(LaggedStart(*[FadeIn(f, shift=DOWN * 0.15) for f in factors], lag_ratio=0.25), run_time=1.6)
    box = boxed(txt("one number", cfg.FONT["section"], cfg.RE), cfg.RE).move_to([0, -1.3, 0])
    arrows = VGroup(*[Arrow(f.get_bottom(), box.get_top(), buff=0.15, stroke_color=cfg.MUTED, stroke_width=3,
                            max_tip_length_to_length_ratio=0.12) for f in factors])
    scene.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.12), run_time=1.0)
    scene.play(FadeIn(box, scale=1.05), run_time=0.7)
    finish(scene, t, fill=lambda s: [Indicate(box, color=cfg.RE, scale_factor=1.04)])
