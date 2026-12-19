"""Scene 07 — Why a logarithm? Two systems side by side: A with 10
microstates (a column of 10 cyan cells) and B with 20 (a row of 20 coral
cells) — ``pm.PAIR``. Every state of A pairs with every state of B: a
10 × 20 grid of purple cells fills row by row while a counter climbs to 200:
"counts multiply". Then lengths: a cyan bar ln 10 and a coral bar ln 20 slide
end to end and match a purple bar ln 200 exactly (lengths ∝ the model's
logarithms) — "ln 200 = ln 10 + ln 20", "entropy adds". Last, three transparent 3D
chambers, one per beat, each with a purple "S ↑": a gas expands when its
partition lifts (more places), a gas warms (molecules speed up and redden:
more ways to share energy), ice melts (a jiggling lattice loosens into a
liquid: new ways to move) — "more microstates → more entropy".
"""

from manim_scenes.lesson_flow import *

P = pm.PAIR


class Scene07Log(Scene):
    def construct(self) -> None:
        play_scene(self)


def gas_example(at, *, expands: bool) -> tuple[Stage, Knob]:
    """A 3D gas chamber with either a removable partition or a temperature change."""
    stage = Stage(at=at, yaw=-0.38, pitch=0.28, distance=24)
    progress = Knob(0.0)
    half = 1.24
    bounds = np.full(3, half - 0.13)
    right = bounds.copy()
    if expands:
        right[0] = -0.10
    sim = pm.GasSim(24, -bounds, right, seed=cfg.SEED + (161 if expands else 162), speed=1.5)
    floor = Face([[-half, -half, -half], [half, -half, -half], [half, -half, half], [-half, -half, half]],
                 cfg.GLASS, opacity=0.10, edge_opacity=0)
    floor.bias = -50
    if expands:
        def gate_corners():
            bottom = -half + 2 * half * min(1.0, progress() / 0.5)
            return [[0, bottom, -half], [0, half, -half], [0, half, half], [0, bottom, half]]

        partition = Face(gate_corners, cfg.GLASS, opacity=0.20, edge_opacity=0.9)
        stage.add_body(partition)
        particles = Dots(lambda: sim.pos, cfg.GAS, radius=0.104)
    else:
        particles = LiveDots(lambda: sim.pos, lambda: cfg.temp_color(235 + 150 * progress()), radius=0.104)
    particles.keep_in_frame = True
    stage.add_body(floor, particles, *box_edges((half, half, half)))

    def step(view, dt):
        if not view._live:
            return
        if expands:
            released = progress() >= 0.5
            sim.step(min(dt, 0.14), hi=bounds if released else right)
            partition.presence = 0.0 if released else 1.0
        else:
            sim.step(min(dt, 0.14), scale=0.52 + 1.5 * progress())

    stage.add_updater(step, index=0)
    return stage, progress


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "07", "Why a logarithm?")

    # --- 0. two systems --------------------------------------------------------------------------------------------------
    cell = 0.24
    col_a = VGroup(*[Square(cell, stroke_width=1.5, stroke_color=cfg.BG, fill_color=cfg.MOL_A, fill_opacity=0.9)
                     for _ in range(P.a)]).arrange(DOWN, buff=0.04)
    row_b = VGroup(*[Square(cell, stroke_width=1.5, stroke_color=cfg.BG, fill_color=cfg.MOL_B, fill_opacity=0.9)
                     for _ in range(P.b)]).arrange(RIGHT, buff=0.04)
    col_a.move_to([-3.9, -0.7, 0])
    row_b.next_to(col_a, UP, buff=0.3).align_to(col_a, LEFT).shift(RIGHT * (cell + 0.3))
    name_a = eq(rf"\Omega_A={P.a}", cfg.FONT["body"], cfg.MOL_A).next_to(col_a, LEFT, buff=0.35)
    name_b = eq(rf"\Omega_B={P.b}", cfg.FONT["body"], cfg.MOL_B).next_to(row_b, UP, buff=0.3)
    scene.wait(1.2)
    scene.play(LaggedStart(*[FadeIn(c) for c in col_a], lag_ratio=0.08), FadeIn(name_a), run_time=1.4)
    scene.play(LaggedStart(*[FadeIn(c) for c in row_b], lag_ratio=0.04), FadeIn(name_b), run_time=1.4)
    play_in(scene, t, 1, Wait(), run_time=0.2)

    # --- 1. every pairing: 10 × 20 = 200 -----------------------------------------------------------------------------------------
    beat(scene, t, 1)
    grid = VGroup()
    for i, a in enumerate(col_a):
        for j, b in enumerate(row_b):
            grid.add(Square(cell, stroke_width=1.2, stroke_color=cfg.BG, fill_color=cfg.ENTROPY,
                            fill_opacity=0.75).move_to([b.get_center()[0], a.get_center()[1], 0]))
    filled = Knob(0.0)
    counter = Integer(0, font_size=cfg.FONT["title"] * MATH_SCALE, color=cfg.COUNT).move_to([5.3, 1.0, 0])
    counter.add_updater(lambda m: m.set_value(int(round(filled()))))
    combos = txt("combinations", cfg.FONT["body"], cfg.WHITE).move_to([5.3, 0.1, 0])
    scene.add(counter)
    scene.play(FadeIn(combos), run_time=0.4)
    scene.play(LaggedStart(*[FadeIn(c) for c in grid], lag_ratio=0.02), filled.to(counter, P.combined, rate_func=linear),
               run_time=4.6)
    counter.clear_updaters()
    counter.set_value(P.combined)
    product = eq([rf"{P.a}", r"\times", rf"{P.b}", "=", rf"{P.combined}"], cfg.FONT["section"], cfg.WHITE)
    paint(product, {0: cfg.MOL_A, 2: cfg.MOL_B, 4: cfg.COUNT}).move_to([5.0, -1.2, 0])
    multiply = result_label("counts multiply", cfg.GOLD, cfg.FONT["body"]).move_to([5.0, -2.3, 0])
    scene.play(FadeIn(product, shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 2, FadeIn(multiply, shift=UP * 0.1), run_time=0.6)

    # --- 2. logarithms add: lengths end to end ------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.5)
    unit, left_x = 2.0, -5.4

    def bar(length: float, color: str, y: float) -> VGroup:
        rect = Rectangle(width=length * unit, height=0.55, stroke_width=2, stroke_color=mu.shade(color, 0.6),
                         fill_color=color, fill_opacity=0.9)
        return rect.move_to([left_x + length * unit / 2, y, 0])

    la = bar(P.ln_a, cfg.MOL_A, 1.2)
    lb = bar(P.ln_b, cfg.MOL_B, 0.2)
    lab = bar(P.ln_combined, cfg.ENTROPY, -1.4)
    tag_a = eq(rf"\ln {P.a}", cfg.FONT["body"], cfg.MOL_A).next_to(la, LEFT, buff=0.25)
    tag_b = eq(rf"\ln {P.b}", cfg.FONT["body"], cfg.MOL_B).next_to(lb, LEFT, buff=0.25)
    tag_ab = eq(rf"\ln {P.combined}", cfg.FONT["body"], cfg.ENTROPY).next_to(lab, LEFT, buff=0.25)
    scene.play(GrowFromEdge(la, LEFT), FadeIn(tag_a), run_time=0.8)
    scene.play(GrowFromEdge(lb, LEFT), FadeIn(tag_b), run_time=0.8)
    scene.play(lb.animate.next_to(la, RIGHT, buff=0).set_y(1.2), FadeOut(tag_b), run_time=1.2)
    tag_b = eq(rf"\ln {P.b}", cfg.FONT["body"], cfg.MOL_B).next_to(lb, UP, buff=0.2)
    tag_a2 = eq(rf"\ln {P.a}", cfg.FONT["body"], cfg.MOL_A).next_to(la, UP, buff=0.2)
    scene.play(FadeIn(tag_b), FadeOut(tag_a), FadeIn(tag_a2), run_time=0.5)
    scene.play(GrowFromEdge(lab, LEFT), FadeIn(tag_ab), run_time=1.0)
    ends = DashedLine([lab.get_right()[0], -1.9, 0], [lab.get_right()[0], 1.75, 0], color=cfg.WHITE, stroke_width=2.5)
    scene.play(Create(ends), run_time=0.6)
    rule = eq([rf"\ln {P.combined}", "=", rf"\ln {P.a}", "+", rf"\ln {P.b}"], cfg.FONT["section"], cfg.WHITE)
    paint(rule, {0: cfg.ENTROPY, 2: cfg.MOL_A, 4: cfg.MOL_B}).move_to([0, -2.85, 0])
    scene.play(FadeIn(rule, shift=UP * 0.1), run_time=0.7)
    adds = result_label("entropy adds", cfg.ENTROPY, cfg.FONT["section"]).move_to([4.6, 2.6, 0])
    play_in(scene, t, 3, FadeIn(adds, shift=DOWN * 0.1), run_time=0.6)

    # --- 3–5. three everyday increases, one per beat -------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.5)
    xs = (-4.7, 0.0, 4.7)
    captions = (("gas expands", "more places"), ("gas warms", "more ways to share energy"),
                ("ice melts", "new ways to move"))
    ups, subs = [], []
    for k, (x, (head, sub)) in enumerate(zip(xs, captions)):
        if k:
            beat(scene, t, 3 + k)
        at = [x, 0.30, 0]
        if k == 2:
            box = FreezeBox(at=at, size=2.48)
            progress = box.frozen
            progress.value = 1.0
            box.step(0.0)
            target = 0.0
        else:
            box, progress = gas_example(at, expands=k == 0)
            target = 1.0
        cap = VGroup(txt(head, cfg.FONT["body"], cfg.WHITE), txt(sub, cfg.FONT["small"], cfg.MUTED)).arrange(DOWN, buff=0.15)
        fit_width(cap, 4.2)
        cap.move_to([x, -2.0, 0])
        up = eq(r"S\uparrow", cfg.FONT["section"], cfg.ENTROPY).move_to([x, 2.45, 0])
        show(scene, box, 0.5, FadeIn(cap))
        scene.play(progress.to(box, target, rate_func=smooth), *box.turn(yaw=-0.50), run_time=3.5)
        scene.play(FadeIn(up, shift=UP * 0.15), run_time=0.5)
        ups.append(up)
        subs.append(cap[1])
    scene.play(*[FadeOut(sub) for sub in subs], run_time=0.4)
    more = result_label("more microstates → more entropy", cfg.GOLD, cfg.FONT["section"]).move_to([0, -2.9, 0])
    fit_width(more, 12.0)
    scene.play(FadeIn(more, shift=UP * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda left: [Succession(*[Indicate(u, color=cfg.LILAC) for u in ups], run_time=left)])
