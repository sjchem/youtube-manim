"""Scene 01 — The half-size pipe. The camera moves past an open 3D pump
housing, its spinning impeller and a transparent pipe full of tracer
particles. The shot blends into a side view that marks the pipe's length
and diameter. A second
pipe, half as wide, appears below with "same flow rate Q"; its tracers race
four times faster. "How much harder must the pump push?" with "2×?" and "4×?"
chips and a 3-second countdown leading directly to the gold "×16" reveal.
Two blue pressure-drop bars show 16 kPa and 256 kPa at the same flow rate
with laminar flow in both pipes. Gold velocity arrows then show the
centre racing and the walls crawling, while three questions appear one at a
time. The screen clears to "the transfer of momentum", then the title card
with the series line (Transport Phenomena · Part 01, Data Alchemist × eduX).
"""

from manim_scenes.lesson_flow import *

P, S, M = pm.PIPE, pm.SMALL, pm.MYSTERY
BIG = PipeView([-0.75, 1.55, 0], 8.9, 0.86)
LITTLE = PipeView([-0.75, -1.25, 0], 8.9, 0.43)
SPEED = 1.5          # screen units per second for 1 m/s
BAR_X = 4.55
BAR_MAX = 2.9


class Scene01Hook(Scene):
    def construct(self) -> None:
        play_scene(self)


def pump_cutaway() -> Stage:
    """A projected pump section and transparent discharge pipe."""
    stage = Stage(at=[0.35, -0.34, 0], zoom=1.08, yaw=0.58, pitch=0.25, distance=24)
    impeller = np.array([-3.78, -0.45, 0.22])
    hub_axis = (0, 0, 1)
    pipe_axis = (1, 0, 0)
    inlet, outlet, centre_y, radius = -3.2, 5.3, 0.77, 0.64
    blue_steel = "#376180"

    floor = Grid([0, -2.30, 0], RIGHT, OUT, (-6, 6), (-2.4, 2.4),
                 step=0.8, opacity=0.35, fill=cfg.PANEL, fill_opacity=0.28)
    base = Block([impeller[0], -2.00, 0], (2.90, 0.31, 1.70), blue_steel)
    supports = [Block([impeller[0] + x, -1.68, -0.06], (0.50, 0.55, 1.12), cfg.WALL_DARK)
                for x in (-0.68, 0.68)]
    casing = Drum(impeller + IN * 0.56, 1.38, 0.46, blue_steel, stripe=blue_steel, sectors=2)
    liner = Disc(impeller + IN * 0.07, 1.16, cfg.PANEL, normal=hub_axis, opacity=1.0)
    rim = Hoop(impeller + OUT * 0.18, 1.32, cfg.STEEL, width=19, stripes=0)
    angles = np.linspace(0, TAU, 12, endpoint=False)
    bolts = Dots(impeller + np.column_stack((1.30 * np.cos(angles), 1.30 * np.sin(angles),
                                             np.full_like(angles, 0.24))), cfg.WHITE, radius=0.043)
    hub = Drum(impeller + OUT * 0.15, 0.28, 0.075, blue_steel, spin=lambda: -3.4 * stage.clock, sectors=3)

    radial = np.linspace(0.26, 1.08, 12)
    sweep = 0.90 * (radial / radial[-1]) ** 1.5
    vane_angles = np.linspace(0, TAU, 7, endpoint=False)
    vanes = []
    for angle in vane_angles:
        outer = sweep + angle
        inner = outer[::-1] + 0.24
        radii = np.concatenate((radial, radial[::-1]))
        angles = np.concatenate((outer, inner))
        path = np.column_stack((radii * np.cos(angles), radii * np.sin(angles), np.zeros_like(radii)))
        vanes.append(Face(lambda path=path: impeller + path @ mu.rotation_z(-3.4 * stage.clock).T,
                          cfg.AMBER, opacity=1.0, edge_opacity=0.82))
    # Keep the concentric cutaway layers in front of one another during the orbit.
    liner.bias = 0.8
    for vane in vanes:
        vane.bias = 1.65
    hub.bias = rim.bias = bolts.bias = 2.45

    def pipe_point(x, angle):
        return [x, centre_y + radius * np.cos(angle), radius * np.sin(angle)]

    # The near half of the pipe is cut away, exposing the moving liquid.
    arc = np.linspace(PI, TAU, 17)
    shell = [Face([pipe_point(inlet, a), pipe_point(outlet, a),
                   pipe_point(outlet, b), pipe_point(inlet, b)],
                  mu.mix(blue_steel, cfg.TEAL, 0.28 + 0.28 * abs(np.cos(a))),
                  opacity=0.20, edge_opacity=0.0)
             for a, b in zip(arc[:-1], arc[1:])]
    edges = [Segment(pipe_point(inlet, a), pipe_point(outlet, a), cfg.TEAL, 4.0, 0.72)
             for a in (PI, TAU)]
    flanges = [Hoop([x, centre_y, 0], radius * 1.04, color, axis=pipe_axis, width=width, stripes=0)
               for x, color, width in ((inlet, cfg.STEEL, 13), (-2.92, cfg.STEEL, 12),
                                       (1.05, cfg.TEAL, 5), (5.09, cfg.STEEL, 13), (outlet, cfg.STEEL, 16))]
    neck = Drum([-3.11, centre_y, 0], radius * 0.97, 0.24, blue_steel, axis=pipe_axis, stripe=blue_steel)
    rng = np.random.default_rng(cfg.SEED)
    phase = rng.uniform(0, outlet - inlet, 75)
    r = np.sqrt(rng.uniform(0, 0.94 ** 2, phase.size))
    theta = rng.uniform(0, TAU, phase.size)
    y = centre_y + radius * r * np.cos(theta)
    z = radius * r * np.sin(theta)

    def flowing_points():
        along = inlet + (phase + SPEED * P.u_max * parabola(r) * stage.clock) % (outlet - inlet)
        return np.column_stack((along, y, z))

    tracer = Dots(flowing_points, cfg.GOLD, radius=0.059, alpha=0.95)
    stage.add_body(floor, base, *supports, casing, liner, neck, *shell, *edges, *flanges,
                   tracer, *vanes, hub, rim, bolts)
    return stage


def pipe_row(view: PipeView, pipe: pm.Pipe, clock: Knob, seed: int) -> VGroup:
    body = view.body()
    dots = view.tracers(clock, parabola, SPEED * pipe.u_max, rows=5 if view.half < 0.5 else 7, per_row=7, seed=seed,
                        radius=0.045)
    feed = Line(view.p(0, 0) + LEFT * 0.75, view.p(0, 0), stroke_color=cfg.WALL, stroke_width=view.half * 40)
    return VGroup(feed, body, dots)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "01")
    clock = Knob(0.0)

    # Open on the running pump, then pull back into the side-view diagram.
    stage = pump_cutaway()
    scene.add(stage)
    hook = Text("Would you halve the pipe diameter?", font_size=cfg.FONT["title"], color=cfg.WHITE,
                weight=BOLD, t2c={"halve": cfg.GOLD})
    fit_width(hook, 13.2)
    hook.move_to([0, 2.98, 0])
    scene.play(*stage.turn(yaw=0.43, pitch=0.28), stage.zoom_to(1.13), run_time=1.25)
    scene.play(FadeIn(hook, shift=UP * 0.12), *stage.turn(yaw=0.29, pitch=0.22), run_time=1.50)
    scene.play(*stage.turn(yaw=0.17, pitch=0.12), stage.zoom_to(0.99),
               stage.glide([-1.12, 0.57, 0]), run_time=3.05)
    pump_big = pump(BIG.p(0, 0) + LEFT * 1.25, 0.58, angle=lambda: -2.2 * clock())
    drive(pump_big, clock, 1.0)
    big = pipe_row(BIG, P, clock, 1)
    hide(scene, stage, 0.85, FadeOut(hook), FadeIn(pump_big), FadeIn(big[0]), FadeIn(big[1]))
    scene.add(big[2])
    length_tag = eq(rf"L = {fx(P.length)}\ \mathrm{{m}}", cfg.FONT["label"], cfg.GEOM).next_to(BIG.p(0.5, 1), UP, buff=0.36)
    d_brace = BraceBetweenPoints(BIG.p(1, -1) + RIGHT * 0.1, BIG.p(1, 1) + RIGHT * 0.1, RIGHT, color=cfg.GEOM)
    d_tag = eq(rf"D = {fx(P.diameter * 100)}\ \mathrm{{cm}}", cfg.FONT["label"], cfg.GEOM).next_to(d_brace, RIGHT, 0.14)
    scene.play(FadeIn(length_tag, shift=DOWN * 0.1), run_time=0.8)
    scene.play(GrowFromCenter(d_brace), FadeIn(d_tag), run_time=0.9)
    liquid = txt("process liquid", cfg.FONT["tiny"], cfg.MUTED).next_to(BIG.p(0.5, -1), DOWN, buff=0.3)
    play_in(scene, t, 1, FadeIn(liquid), run_time=0.8)

    # --- 1. half the diameter, the same flow: predict ---------------------------------------------------------------
    beat(scene, t, 1)
    pump_small = pump(LITTLE.p(0, 0) + LEFT * 1.25, 0.58, angle=lambda: -2.2 * clock())
    small = pipe_row(LITTLE, S, clock, 2)
    d2_brace = BraceBetweenPoints(LITTLE.p(1, -1) + RIGHT * 0.1, LITTLE.p(1, 1) + RIGHT * 0.1, RIGHT, color=cfg.GEOM)
    d2_tag = eq(rf"D = {fx(S.diameter * 100)}\ \mathrm{{cm}}", cfg.FONT["label"], cfg.GEOM).next_to(d2_brace, RIGHT, 0.14)
    same_q = txt("same flow rate Q", cfg.FONT["tiny"], cfg.MUTED).next_to(LITTLE.p(0.5, -1), DOWN, buff=0.3)
    scene.play(FadeOut(liquid), FadeIn(pump_small), FadeIn(small[0]), FadeIn(small[1]), run_time=1.0)
    scene.add(small[2])
    scene.play(GrowFromCenter(d2_brace), FadeIn(d2_tag), FadeIn(same_q), run_time=0.9)
    scene.wait(2.2)
    ask = txt("How much harder must the pump push?", cfg.FONT["body"], cfg.ANCHOR)
    fit_width(ask, 9.2)
    guesses = VGroup(chip("2×?", cfg.MUTED, cfg.FONT["label"]), chip("4×?", cfg.MUTED, cfg.FONT["label"])).arrange(RIGHT, buff=0.3)
    VGroup(ask, guesses).arrange(RIGHT, buff=0.45).move_to([-0.9, -3.15, 0])
    scene.play(FadeOut(same_q), FadeIn(ask, shift=UP * 0.1), run_time=0.8)
    scene.play(LaggedStart(*[FadeIn(g, scale=1.1) for g in guesses], lag_ratio=0.5), run_time=1.2)
    cue(scene, t, beat_time(scene, 2) - 3.08)
    countdown(scene, [6.3, -3.0, 0], 3)

    # --- 2. sixteen times -----------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(ask, guesses)), FadeOut(VGroup(d_brace, d_tag, d2_brace, d2_tag)), run_time=0.6)
    head = txt("pressure drop", cfg.FONT["small"], cfg.PRESSURE).move_to([BAR_X + BAR_MAX / 2, 2.85, 0])
    times = boxed(eq(rf"\times {fx(M.ratio)}", cfg.FONT["hero"], cfg.RESULT)).move_to([BAR_X + BAR_MAX / 2, 0.2, 0])
    scene.play(FadeIn(times, scale=1.2), FadeIn(head), run_time=0.65)
    bars = []
    labels = []
    for view, pipe in ((BIG, P), (LITTLE, S)):
        bar = hbar(BAR_MAX * pipe.kpa / S.kpa, cfg.PRESSURE, 0.5)
        bar.move_to([BAR_X, view.c[1], 0], aligned_edge=LEFT)
        bars.append(bar)
        labels.append(eq(rf"{fx(pipe.kpa)}\ \mathrm{{kPa}}", cfg.FONT["label"], cfg.WHITE))
    labels[0].next_to(bars[0], RIGHT, buff=0.2)
    labels[1].next_to(bars[1], DOWN, buff=0.2).align_to(bars[1], RIGHT)
    scene.play(GrowFromEdge(bars[0], LEFT), FadeIn(labels[0]), run_time=1.0)
    scene.wait(0.6)
    scene.play(GrowFromEdge(bars[1], LEFT), run_time=2.2, rate_func=rush_into)
    scene.play(FadeIn(labels[1], shift=UP * 0.1), run_time=0.6)
    note = txt("Same flow rate · Laminar in both pipes", cfg.FONT["body"], cfg.WHITE).move_to([-1.0, -3.15, 0])
    play_in(scene, t, 3, FadeIn(note), run_time=0.8)

    # --- 3. three questions; the centre races, the walls crawl --------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(head, *bars, *labels, times, note)), run_time=0.6)
    prof = BIG.profile(parabola, 2.0, xf=0.6, n=9)
    scene.play(FadeIn(prof[0]), LaggedStart(*[FadeIn(a, shift=RIGHT * 0.15) for a in prof.arrows], lag_ratio=0.12), run_time=1.6)
    scene.play(Create(prof[2]), run_time=0.8)
    question = None
    for q, c in (("What is the liquid fighting?", cfg.WHITE), ("Why is the centre fast and the wall slow?", cfg.VEL),
                 ("Why does the diameter matter so much?", cfg.GEOM)):
        line = txt(q, cfg.FONT["body"], c).move_to([0, -3.05, 0])
        fit_width(line, 12.5)
        if question is None:
            scene.play(FadeIn(line, shift=UP * 0.1), run_time=0.7)
        else:
            scene.play(fade_through(question, line), run_time=0.8)
            scene.remove(question)
        question = line
        scene.wait(2.6)
    play_in(scene, t, 4, Indicate(prof[2], color=cfg.VEL, scale_factor=1.03), run_time=1.0)

    # --- 4. the transfer of momentum; title -----------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.7)
    answer = result_label("the transfer of momentum", cfg.VEL, cfg.FONT["title"]).move_to([0, 0.4, 0])
    scene.play(FadeIn(answer, scale=1.05), run_time=1.0)
    scene.wait(2.6)
    scene.play(FadeOut(answer), run_time=0.6)
    card = title_card(cfg.PROJECT_TITLE, cfg.VIDEO_SUBTITLE).move_to([0, 0.75, 0])
    series = txt(f"{cfg.SERIES_LABEL} · {cfg.EPISODE_LABEL}", cfg.FONT["label"], cfg.MUTED)
    partners = txt(f"{cfg.CHANNEL}  ×  {cfg.PARTNER}", cfg.FONT["body"], cfg.WHITE)
    VGroup(series, partners).arrange(DOWN, buff=0.25).next_to(card, DOWN, buff=0.6)
    scene.play(FadeIn(card, scale=1.04), run_time=1.3)
    scene.play(FadeIn(series, shift=UP * 0.1), FadeIn(partners, shift=UP * 0.1), run_time=0.9)
    finish(scene, t, fill=lambda s: [Indicate(card.title[0], color=cfg.GOLD, scale_factor=1.03)])
