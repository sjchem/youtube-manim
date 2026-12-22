"""Scene 05 — The invisible baggage.

Two race lanes under the same rose field: Li⁺ (orange, top) and K⁺ (green,
bottom), drawn bare at their Shannon radii (76 pm and 138 pm, ``cm.RADIUS_PM``):
"Li⁺ is smaller: which is faster?", a 3-2-1 countdown. "Go": both drift right
at speeds ∝ λ° (``RaceLane``); K⁺ crosses the finish line while Li⁺ is about
halfway: "K⁺ ≈ 1.9 × faster" (``cm.BAGGAGE.speed_ratio``).

Hydration shells fade in around both ions, oxygen facing the cation: "a
hydration shell". Then a size comparison: "bare ion" to scale — Li⁺ 76 pm,
K⁺ 138 pm — and "moving size (ion + shell)": water-blue spheres ∝ the Stokes
radii estimated from λ° (relative only), Li⁺ with a crowded shell: "lithium
moves like a ball 1.9 × wider" (``cm.BAGGAGE.moving``). Last, the
lanes again with shells on: K⁺'s loosely held waters come and go, Li⁺'s stay;
three chips: charge · moving size · how sticky the water is.
"""

from manim_scenes.lesson_flow import *


class Scene05Baggage(Scene):
    def construct(self) -> None:
        play_scene(self)


PX = 0.0045            # screen units per pm in the race lanes


def lanes(clock, shell, finish_x: float = 5.2, speed: float = 0.66) -> tuple[VGroup, VGroup]:
    """Two lanes (Li⁺ top, K⁺ bottom) with names, a field and a finish line; returns (furniture, racers)."""
    furniture, racers = VGroup(), VGroup()
    for ion, y in (("Li", 1.35), ("K", -1.2)):
        color = cfg.LITHIUM if ion == "Li" else cfg.POTASSIUM
        lane = RoundedRectangle(width=11.4, height=2.25, corner_radius=0.3, stroke_color=cfg.MUTED, stroke_width=2.5,
                                fill_color=cfg.PANEL, fill_opacity=0.65).move_to([0.2, y, 0])
        name = VGroup(chem(f"{ion}^{{+}}", cfg.FONT["section"], color),
                      txt(f"{cm.RADIUS_PM[ion]:.0f} pm", cfg.FONT["small"], cfg.MUTED)).arrange(DOWN, buff=0.12)
        name.next_to(lane, LEFT, buff=0.2)
        furniture.add(lane, name)
        racers.add(RaceLane(ion, clock, y=y, x0=-4.7, speed=speed, px_per_pm=PX, shell=shell))
    line = DashedLine([finish_x, 2.55, 0], [finish_x, -2.4, 0], color=cfg.WHITE, stroke_width=3, dash_length=0.15)
    field = Arrow([-5.0, 2.85, 0], [4.6, 2.85, 0], buff=0, color=cfg.FIELD, stroke_width=5,
                  max_tip_length_to_length_ratio=0.04)
    f_tag = VGroup(txt("same field", cfg.FONT["small"], cfg.FIELD), eq(r"\vec E", cfg.FONT["body"], cfg.FIELD))
    f_tag.arrange(RIGHT, buff=0.15).next_to(field, RIGHT, buff=0.15)
    furniture.add(line, field, f_tag)
    furniture.finish = line
    return furniture, racers


def size_pair(title: str, radii: tuple[float, float], at, k: float, shell: bool) -> VGroup:
    """Li⁺ and K⁺ side by side.

    ``shell=False``: bare ions to scale (radius × k), sizes in pm underneath. ``shell=True``: the moving size as a
    water-blue sphere ∝ the Stokes radius (relative only, so no pm), with the ion as a small marker inside."""
    group = VGroup()
    head = txt(title, cfg.FONT["body"], cfg.WHITE)
    cells = VGroup()
    for ion, r in zip(("Li", "K"), radii):
        color = cfg.LITHIUM if ion == "Li" else cfg.POTASSIUM
        if shell:
            shell_radius = r * k
            halo = set_alpha(bead(ORIGIN, cfg.WATER_O, shell_radius, glow=0), .25)
            boundary = Circle(radius=shell_radius, stroke_color=cfg.WATER_O, stroke_width=2.5,
                              stroke_opacity=.64)
            ring = shell_radius - .23
            rear, near = VGroup(), VGroup()
            n = 8 if ion == "Li" else 5
            for j in range(n):
                theta = TAU * j / n + .28
                facing = math.sin(theta) > 0
                point = ring * np.array([math.cos(theta), .82 * math.sin(theta), 0])
                glyph = water_glyph(point, theta + PI, 1.18 if facing else .95, .95 if facing else .55)
                (near if facing else rear).add(glyph)
            body = VGroup(halo, boundary, rear, bead(ORIGIN, color, .22), near)
            label = chem(f"{ion}^{{+}}", cfg.FONT["body"], color)
        else:
            body = VGroup(bead(ORIGIN, color, r * k))
            label = VGroup(chem(f"{ion}^{{+}}", cfg.FONT["body"], color),
                           txt(f"{r:.0f} pm", cfg.FONT["body"], cfg.WHITE)).arrange(RIGHT, buff=0.25)
        cells.add(VGroup(body, label))
    for c in cells:
        c[1].move_to(c[0].get_center() + DOWN * 2.25)
    cells.arrange(RIGHT, buff=0.6, aligned_edge=DOWN)
    head.next_to(cells, UP, buff=0.35)
    group.add(head, cells)
    group.move_to(at)
    group.head, group.cells = head, cells
    return group


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "05", "The invisible baggage")
    B = cm.BAGGAGE

    # --- 0. small or big: predict -----------------------------------------------------------------------------------------
    clock = ValueTracker(0.0)
    shell = ValueTracker(0.0)
    furniture, racers = lanes(clock.get_value, shell.get_value)
    scene.play(FadeIn(furniture), FadeIn(racers), run_time=0.9)
    ask = txt("lithium is smaller: which is faster?", cfg.FONT["body"], cfg.GOLD).move_to([-1.0, -3.15, 0])
    scene.play(FadeIn(ask), run_time=0.6)
    left = time_left(scene, t, 1)
    if left > 3.4:
        scene.wait(left - 3.3)
    countdown(scene, [5.6, -3.15, 0], 3)

    # --- 1. go ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(ask), run_time=0.3)
    go = txt("go!", cfg.FONT["section"], cfg.GOLD).move_to([0, -3.15, 0])
    scene.play(FadeIn(go, scale=1.2), run_time=0.3)
    k_lane = racers[1]
    t_finish = (furniture.finish.get_x() - k_lane.x0) / k_lane.v
    race = time_left(scene, t, 2)
    scene.play(clock.animate.set_value(t_finish * race / (race + 1.2)), FadeOut(go), run_time=race, rate_func=linear)

    # --- 2. potassium wins ------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(clock.animate.set_value(t_finish), run_time=1.2, rate_func=linear)
    win = chip(f"potassium wins: about {B.speed_ratio:.1f} × faster", cfg.POTASSIUM, cfg.FONT["body"])
    win.move_to([0, -3.15, 0])
    play_in(scene, t, 3, FadeIn(win, shift=UP * 0.1), run_time=0.7)

    # --- 3. never alone: the hydration shell --------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(win), run_time=0.4)
    scene.play(shell.animate.set_value(1.0), run_time=2.0)
    shell_tag = txt("hydration shell: water held by the ion", cfg.FONT["body"], cfg.WATER_O)
    shell_tag.move_to([0, -3.15, 0])
    play_in(scene, t, 4, FadeIn(shell_tag), run_time=0.7)

    # --- 4. bare size vs moving size, to scale --------------------------------------------------------------------------------
    beat(scene, t, 4)
    for r in racers:
        r.clear_updaters()
    clear(scene, run_time=0.5)
    k = 0.0068
    bare = size_pair("bare ion", B.bare, [-3.7, 0.6, 0], k, shell=False)
    moving = size_pair("moving size (ion + shell)", B.moving, [3.2, 0.6, 0], 1.65 / B.moving[0], shell=True)
    divider = DashedLine([-0.3, 2.6, 0], [-0.3, -2.4, 0], color=cfg.MUTED, stroke_width=2)
    scene.play(FadeIn(bare.head), FadeIn(bare.cells), run_time=0.8)
    small = txt("lithium is smaller", cfg.FONT["small"], cfg.MUTED).next_to(bare, DOWN, buff=0.25)
    scene.play(FadeIn(small), run_time=0.5)
    scene.wait(2.6)
    scene.play(Create(divider), FadeIn(moving.head), run_time=0.7)
    scene.play(FadeIn(moving.cells[1]), run_time=0.8)
    scene.play(FadeIn(moving.cells[0], scale=0.7), run_time=1.2)
    grip = txt(f"lithium moves like a ball {B.moving[0] / B.moving[1]:.1f} × wider", cfg.FONT["small"], cfg.LITHIUM).next_to(moving, DOWN, buff=0.25)
    est = note("moving sizes: relative, estimated from mobility (Stokes' law)", cfg.MUTED, cfg.FONT["small"])
    est.move_to([0, -3.1, 0])
    scene.play(FadeIn(grip), run_time=0.6)
    play_in(scene, t, 5, FadeIn(est), run_time=0.6)

    # --- 5. a breathing shell; what sets the speed ----------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    clock2 = ValueTracker(0.0)
    clock2.add_updater(lambda m, dt: m.increment_value(dt))
    scene.add(clock2)
    furniture2, racers2 = lanes(clock2.get_value, lambda: 1.0, speed=0.2)
    furniture2.remove(furniture2.finish)
    scene.play(FadeIn(furniture2), FadeIn(racers2), run_time=0.8)
    swap = note("waters come and go: an average shell", cfg.WATER_O, cfg.FONT["small"]).move_to([0, 3.45, 0])
    scene.play(FadeIn(swap), run_time=0.5)
    scene.wait(2.5)
    factors = VGroup(chip("charge", cfg.WHITE, cfg.FONT["body"]), chip("moving size", cfg.WATER_O, cfg.FONT["body"]),
                     chip("how sticky the water is", cfg.MUTED, cfg.FONT["body"])).arrange(RIGHT, buff=0.35)
    factors.move_to([0, -3.15, 0])
    for f in factors:
        scene.play(FadeIn(f, shift=UP * 0.1), run_time=0.5)
    clock2.clear_updaters()
    finish(scene, t, fill=lambda left_s: [clock2.animate(rate_func=linear).increment_value(left_s)])
