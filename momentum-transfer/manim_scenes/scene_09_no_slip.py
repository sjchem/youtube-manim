"""Scene 09 — The wall holds on. A long pipe in section fills the top of the
screen; a gold arrow along the centre line shows the flow, and red markers at
both walls read "u = 0": the no-slip condition. A magnifier opens below the
lower wall: liquid molecules jiggle against the wall, each with its own
little white velocity arrow pointing every which way, while a chip says
"average along the wall: 0". Then the forces: blue pressure arrows push at the
inlet, orange arrows carry momentum sideways from the centre to both walls,
and the walls flash as they take it away. A teal cylinder of radius r around
the centre line is outlined; as r grows, blue arrows on its end face (the push,
∝ end area, r²) and orange drag arrows along its side (∝ side area, r) grow,
two bars below show r² and r, and on a τ-versus-r graph the balance traces a
straight line from zero at the centre to its largest at the wall. Last, the
profile line across the pipe is left empty with a "?" and a countdown:
predict the velocity profile's shape.
"""

from manim_scenes.lesson_flow import *

V = PipeView([0, 1.15, 0], 12.4, 1.2)
CYL = (0.3, 0.62)            # cylinder ends, as fractions along the pipe
GRAPH = Graph(origin=[-0.6, -3.15, 0], x_unit=5.2, y_unit=2.0, x_range=(0, 1.22), y_range=(0, 1.08),
              x_label="r", y_label=r"\tau", grid=False, x_ticks=(0, 1), tick_tex={0: "0", 1: "R"},
              label_color=cfg.WHITE, tick_size=40)
for _name in GRAPH.names:
    _name.scale(1.5)


class Scene09NoSlip(Scene):
    def construct(self) -> None:
        play_scene(self)


def jiggle_box(clock: Knob, at, width: float, height: float, n: int = 22) -> VGroup:
    """Molecules against a wall, jiggling about fixed spots; arrows show each one's velocity."""
    at = np.asarray(at, dtype=float)
    rng = np.random.default_rng(cfg.SEED + 9)
    base = np.column_stack([rng.uniform(-width / 2 + 0.3, width / 2 - 0.3, n),
                            rng.uniform(-height / 2 + 0.45, height / 2 - 0.25, n)])
    phase = rng.uniform(0, TAU, (n, 2))
    omega = rng.uniform(5.0, 9.0, (n, 2))
    amp = 0.09

    def build():
        tt = clock()
        g = VGroup()
        for k in range(n):
            ang = omega[k] * tt + phase[k]
            pos = at + np.array([*(base[k] + amp * np.sin(ang)), 0.0])
            vel = amp * omega[k] * np.cos(ang)
            tip = pos + np.array([*(0.32 * vel / (amp * 9.0)), 0.0])
            g.add(Line(pos, tip, stroke_color=cfg.WHITE, stroke_width=3, stroke_opacity=0.85).add_tip(
                tip_length=0.1, tip_width=0.1))
            g.add(Dot(pos, radius=0.075, color=cfg.VISC))
        return g
    return live(VGroup(), build)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "09", "The wall holds on")
    body = V.body()
    scene.play(FadeIn(body), run_time=0.8)

    # --- 0. no slip ---------------------------------------------------------------------------------------------------------------
    core = VecArrow(V.p(0.36, 0), V.p(0.64, 0), cfg.VEL, width=0.12, live=False)
    flow = txt("flow", cfg.FONT["body"], cfg.VEL).next_to(core, UP, buff=0.15)
    scene.play(FadeIn(core, shift=RIGHT * 0.3), FadeIn(flow), run_time=0.8)
    marks = VGroup()
    for s in (1, -1):
        for xf in (0.15, 0.85):
            marks.add(Dot(V.p(xf, s * 0.97), radius=0.09, color=cfg.MISS))
    zero = VGroup(*[eq("u = 0", cfg.FONT["label"], cfg.MISS).next_to(V.p(xf, -1), DOWN, buff=0.3)
                    for xf in (0.15, 0.85)])
    scene.wait(2.0)
    scene.play(LaggedStart(*[FadeIn(m, scale=1.4) for m in marks], lag_ratio=0.15), run_time=0.9)
    scene.play(FadeIn(zero, shift=UP * 0.1), run_time=0.6)
    name = chip("no-slip condition", cfg.MISS, cfg.FONT["section"]).move_to([0, -2.0, 0])
    play_in(scene, t, 1, FadeIn(name, shift=UP * 0.1), run_time=0.8)

    # --- 1. the molecules still jiggle ----------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(name), FadeOut(zero), run_time=0.5)
    box_c = np.array([-1.6, -2.15, 0])
    frame = RoundedRectangle(width=7.2, height=2.6, corner_radius=0.15, stroke_color=cfg.MUTED, stroke_width=2.5,
                             fill_color=cfg.PANEL, fill_opacity=0.92).move_to(box_c)
    floor = Rectangle(width=7.2, height=0.24, stroke_width=0, fill_color=cfg.WALL, fill_opacity=0.9)
    floor.move_to(frame.get_bottom() + UP * 0.12)
    target = V.p(0.37, -1.0)
    rays = VGroup(dashed_path(target, frame.get_corner(UL)), dashed_path(target, frame.get_corner(UR)))
    ring = Circle(radius=0.22, stroke_color=cfg.WHITE, stroke_width=3).move_to(target)
    clock = Knob(0.0)
    holder = VMobject()
    drive(holder, clock, 1.0)
    scene.add(holder)
    swarm = jiggle_box(clock, box_c + UP * 0.12, 7.2, 2.36)
    scene.play(Create(ring), FadeIn(rays), FadeIn(frame), FadeIn(floor), run_time=0.8)
    scene.add(swarm)
    zoom = txt("magnified", cfg.FONT["tiny"], cfg.MUTED).next_to(frame, LEFT, buff=0.25).align_to(frame, UP)
    avg = VGroup(txt("average along", cfg.FONT["body"], cfg.WHITE), txt("the wall:", cfg.FONT["body"], cfg.WHITE),
                 eq("0", cfg.FONT["hero"], cfg.MISS)).arrange(DOWN, buff=0.12)
    avg.move_to([5.05, -2.15, 0])
    scene.play(FadeIn(zoom), run_time=0.4)
    scene.wait(1.6)
    play_in(scene, t, 2, FadeIn(avg, shift=LEFT * 0.1), run_time=0.8)

    # --- 2. pressure pushes, viscosity carries momentum to the wall -------------------------------------------------------------
    beat(scene, t, 2)
    swarm.clear_updaters()
    scene.play(FadeOut(VGroup(swarm, frame, floor, rays, ring, zoom, avg, flow)), run_time=0.6)
    push = VGroup(*[VecArrow(V.p(-0.02, s) + LEFT * 0.55, V.p(-0.02, s) + RIGHT * 0.15, cfg.PRESSURE, width=0.1,
                             tip_len=0.26, live=False) for s in (-0.6, -0.2, 0.2, 0.6)])
    push_tag = txt("pressure pushes", cfg.FONT["body"], cfg.PRESSURE).move_to([-4.3, -0.9, 0])
    scene.play(LaggedStart(*[FadeIn(a, shift=RIGHT * 0.2) for a in push], lag_ratio=0.15), FadeIn(push_tag),
               run_time=0.9)
    side = VGroup()
    for xf in (0.2, 0.5, 0.8):
        for sign in (1, -1):
            side.add(VecArrow(V.p(xf, sign * 0.12), V.p(xf, sign * 0.84), cfg.FLUX, width=0.09, tip_len=0.24,
                              live=False))
    carry = txt("viscosity carries momentum to the wall", cfg.FONT["body"], cfg.FLUX).move_to([0.9, -1.6, 0])
    fit_width(carry, 9.0)
    scene.play(LaggedStart(*[FadeIn(a) for a in side], lag_ratio=0.08), FadeIn(carry), run_time=1.2)
    scene.play(*[Indicate(slab, color=cfg.FLUX, scale_factor=1.0) for slab in body.walls[::2]], run_time=0.9)
    scene.play(FadeOut(side), FadeOut(carry), FadeOut(push_tag), FadeOut(push), FadeOut(core), FadeOut(marks),
               run_time=0.6)

    r = Knob(0.3)
    x0, x1 = V.p(CYL[0])[0], V.p(CYL[1])[0]

    def cylinder():
        h = r() * V.half
        g = VGroup(Rectangle(width=x1 - x0, height=2 * h, stroke_color=cfg.GEOM, stroke_width=4, fill_color=cfg.GEOM,
                             fill_opacity=0.14).move_to([(x0 + x1) / 2, V.c[1], 0]))
        for s in np.linspace(-0.7, 0.7, 4):
            y = V.c[1] + s * h
            g.add(VecArrow([x0 - 0.75, y, 0], [x0 - 0.06, y, 0], cfg.PRESSURE, width=0.06 + 0.06 * r(), tip_len=0.2,
                           glow=False, live=False))
        for sign in (1, -1):
            y = V.c[1] + sign * (h + 0.14)
            length = 0.25 + 1.1 * r()
            for xc in np.linspace(x0 + 0.6, x1 - 0.4, 3):
                g.add(VecArrow([xc + length / 2, y, 0], [xc - length / 2, y, 0], cfg.FLUX, width=0.07, tip_len=0.2,
                               glow=False, live=False))
        return g
    axis = DashedLine(V.p(0, 0), V.p(1, 0), stroke_color=cfg.MUTED, stroke_width=2, dash_length=0.15)
    cyl = live(VGroup(), cylinder)
    brace_r = live(VGroup(), lambda: VGroup(
        Line(V.p(CYL[1], 0) + RIGHT * 0.35, V.p(CYL[1], r()) + RIGHT * 0.35, stroke_color=cfg.GEOM, stroke_width=3),
        eq("r", cfg.FONT["label"], cfg.GEOM).move_to(V.p(CYL[1], r() / 2) + RIGHT * 0.65)))
    scene.play(Create(axis), run_time=0.5)
    scene.add(cyl, brace_r)
    tag_end = txt("push on the ends", cfg.FONT["small"], cfg.PRESSURE).move_to([-4.5, -0.75, 0])
    tag_side = txt("drag on the side", cfg.FONT["small"], cfg.FLUX).move_to([2.9, -0.75, 0])
    play_in(scene, t, 3, FadeIn(tag_end), FadeIn(tag_side), run_time=0.7)

    # --- 3. ends ∝ r², side ∝ r → τ grows in a straight line -----------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(tag_end), FadeOut(tag_side), run_time=0.4)
    bars = VGroup(
        bar_meter(lambda: r() ** 2, 1.0, at=[-6.8, -2.1, 0], height=1.6, width=0.6, color=cfg.PRESSURE),
        bar_meter(lambda: r(), 1.0, at=[-5.6, -2.1, 0], height=1.6, width=0.6, color=cfg.FLUX),
    )
    names = VGroup(txt("ends", cfg.FONT["small"], cfg.PRESSURE), txt("side", cfg.FONT["small"], cfg.FLUX))
    powers = VGroup(eq("r^2", cfg.FONT["body"], cfg.PRESSURE), eq("r", cfg.FONT["body"], cfg.FLUX))
    for bar, nm, pw in zip(bars, names, powers):
        nm.next_to(bar, UP, buff=0.15)
        pw.next_to(bar, DOWN, buff=0.12)
    scene.play(FadeIn(bars), FadeIn(names), FadeIn(powers), FadeIn(GRAPH.group), run_time=0.8)
    trace = live(VGroup(), lambda: VGroup(
        Line(GRAPH.p(0, 0), GRAPH.p(r(), r()), stroke_color=cfg.FLUX, stroke_width=6),
        Dot(GRAPH.p(r(), r()), radius=0.09, color=cfg.FLUX)))
    scene.add(trace)
    scene.play(r.to(holder, 0.02), run_time=1.5)
    scene.play(r.to(holder, 1.0), run_time=5.0, rate_func=linear)
    ends = VGroup(txt("zero at the centre", cfg.FONT["small"], cfg.WHITE).next_to(GRAPH.p(0, 0), LEFT, buff=0.3),
                  txt("largest at the wall", cfg.FONT["small"], cfg.FLUX).next_to(GRAPH.p(1, 1), LEFT, buff=0.3)
                  .shift(UP * 0.3))
    scene.play(FadeIn(ends[0]), run_time=0.5)
    play_in(scene, t, 4, FadeIn(ends[1]), run_time=0.6)

    # --- 4. predict the velocity profile ------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    for mob in (cyl, brace_r, trace):
        mob.clear_updaters()
    scene.play(FadeOut(VGroup(cyl, brace_r, trace, bars, names, powers, GRAPH.group, ends, axis)), run_time=0.6)
    line = Line(V.p(0.5, -1), V.p(0.5, 1), stroke_color=cfg.VEL, stroke_width=4)
    mark = txt("?", cfg.FONT["hero"], cfg.VEL).next_to(line, RIGHT, buff=0.6)
    ask = txt("Predict the velocity profile's shape", cfg.FONT["section"], cfg.ANCHOR).move_to([-0.6, -1.6, 0])
    fit_width(ask, 11.0)
    scene.play(Create(line), FadeIn(mark, scale=1.2), FadeIn(ask, shift=UP * 0.1), run_time=0.8)
    countdown(scene, [0, -2.9, 0], 3)
    finish(scene, t)
