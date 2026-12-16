"""Scene 13 — The Nusselt number. Two panels share one hot wall at the bottom
and the same depth L of water. Left, "standing still": the water is shaded by
a straight-line temperature fall from the wall to the top (conduction only).
Right, "flowing": parcels drift and eddies turn; the temperature falls inside a
film L/40 thick at the wall and is flat above (film model, from the model's
Nu = 40). A side chart compares the heat flows as bars, drawn to scale: a
sliver for conduction only and a long bar for the flow, "×40". Then, on a clean
screen, the definition: Nu = hL/k = (real heat flow) ÷ (conduction only),
and the worked case: water in a 2.4 cm tube, h = 1 000 W/(m²·K), k = 0.6 →
Nu = 40 (boxed). The tube's cross-section follows, to scale: hot tube wall,
cold swirling water and a warm ring at the wall, the effective still film
k/h = 0.6 mm (1/40 of the tube). "Speed it up": the eddies spin faster, the
ring thins (live, from the model) and "h × 1.7" appears. Finally three rows,
one at a time: Re = inertia ÷ momentum diffusion, Pr = momentum diffusion ÷
heat diffusion, Nu = convection ÷ conduction.
"""

from manim_scenes.lesson_flow import *

N = hm.NUSSELT
TR = hm.TRADE
WALL_Y = -2.45
DEPTH = 4.5
PANELS = (-4.6, -0.5)            # centre x of the still and the flowing panel
PANEL_W = 3.7
TUBE_C = np.array([-2.6, -0.15, 0])
TUBE_R = 2.5


class Scene13Nusselt(Scene):
    def construct(self) -> None:
        play_scene(self)


def lane_cells(cx: float, theta) -> VGroup:
    n = 45
    cell = DEPTH / n
    return VGroup(*[Rectangle(width=PANEL_W, height=cell * 1.1, stroke_width=0, fill_color=temp_color(theta(y)),
                              fill_opacity=0.8).move_to([cx, WALL_Y + (k + 0.5) * cell, 0])
                    for k, y in enumerate((np.arange(n) + 0.5) * cell)])


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "13", "The Nusselt number")
    clock = Knob(0.0)
    film = DEPTH / N.nu
    still = lane_cells(PANELS[0], lambda y: 1 - y / DEPTH)
    flowing = lane_cells(PANELS[1], lambda y: max(0.0, 1 - y / film))
    walls = VGroup(*[Rectangle(width=PANEL_W, height=0.24, stroke_width=0, fill_color=cfg.HOT, fill_opacity=1)
                     .move_to([cx, WALL_Y - 0.12, 0]) for cx in PANELS])
    frames = VGroup(*[Rectangle(width=PANEL_W, height=DEPTH, stroke_color=cfg.MUTED, stroke_width=2)
                      .move_to([cx, WALL_Y + DEPTH / 2, 0]) for cx in PANELS])
    heads = VGroup(txt("standing still", cfg.FONT["body"], cfg.COLD), txt("flowing", cfg.FONT["body"], cfg.VEL))
    for head, frame in zip(heads, frames):
        head.next_to(frame, UP, buff=0.15)
    depth = DoubleArrow([PANELS[0] - PANEL_W / 2 - 0.3, WALL_Y, 0], [PANELS[0] - PANEL_W / 2 - 0.3, WALL_Y + DEPTH, 0],
                        buff=0, color=cfg.GEOM, stroke_width=4, tip_length=0.2)
    depth_l = eq("L", cfg.FONT["label"], cfg.GEOM).next_to(depth, LEFT, buff=0.1)
    rng = np.random.default_rng(cfg.SEED + 131)
    px, py, ph = rng.uniform(0, 1, 26), rng.uniform(0.35, DEPTH - 0.2, 26), rng.uniform(0, TAU, 26)
    x_lo = PANELS[1] - PANEL_W / 2 + 0.15

    def parcels():
        group = VGroup()
        for x0, y0, p in zip(px, py, ph):
            x = x_lo + ((x0 + 0.13 * clock()) % 1.0) * (PANEL_W - 0.3)
            y = WALL_Y + y0 + 0.16 * math.sin(2.1 * clock() + p)
            group.add(Dot([x, y, 0], radius=0.065, color=cfg.COLD, fill_opacity=0.9))
        return group

    flow = live(VGroup(), parcels)
    drive(flow, clock, 1.0)
    scene.play(FadeIn(walls), FadeIn(frames), FadeIn(heads), run_time=0.8)
    scene.play(FadeIn(still), FadeIn(flowing), GrowFromCenter(depth), FadeIn(depth_l), run_time=1.0)
    scene.add(flow)
    scene.play(FadeIn(flow), run_time=0.6)
    unit = 3.9
    bars = VGroup(hbar(unit / N.nu, cfg.HEAT, 0.5), hbar(unit, cfg.HEAT, 0.5))
    bars[0].move_to([2.9, 0.9, 0], aligned_edge=LEFT)
    bars[1].move_to([2.9, -0.9, 0], aligned_edge=LEFT)
    bar_names = VGroup(txt("conduction only", cfg.FONT["small"], cfg.COLD), txt("with the flow", cfg.FONT["small"], cfg.VEL))
    for name, bar in zip(bar_names, bars):
        name.next_to(bar, UP, buff=0.15).align_to(bars[0], LEFT)
    heat_head = txt("heat flow", cfg.FONT["body"], cfg.HEAT).move_to([4.85, 2.35, 0])
    scene.play(FadeIn(heat_head), FadeIn(bar_names[0]), GrowFromEdge(bars[0], LEFT), run_time=0.8)
    scene.wait(0.6)
    scene.play(FadeIn(bar_names[1]), GrowFromEdge(bars[1], LEFT), run_time=1.6)
    times = eq(rf"\times {fx(N.nu)}", cfg.FONT["section"], cfg.RESULT).next_to(bars[1], DOWN, buff=0.35).align_to(bars[1], RIGHT)
    play_in(scene, t, 1, FadeIn(times, scale=1.1), run_time=0.7)

    # --- 1. Nu = hL/k; the worked tube: Nu = 40 ---------------------------------------------------------------------
    beat(scene, t, 1)
    flow.clear_updaters()
    clear(scene, run_time=0.6)
    law = eq([r"\mathrm{Nu}", r"=", r"\frac{h\,L}{k}"], cfg.FONT["hero"], cfg.WHITE)
    paint(law, {0: cfg.DIMLESS})
    law[2][0].set_color(cfg.ROSE)
    law[2][1].set_color(cfg.GEOM)
    law[2][3].set_color(cfg.PROP)
    box = boxed(law).move_to([-3.3, 1.2, 0])
    meaning = VGroup(txt("real heat flow", cfg.FONT["body"], cfg.HEAT), Line(LEFT * 2.3, RIGHT * 2.3, color=cfg.MUTED, stroke_width=3),
                     txt("conduction only", cfg.FONT["body"], cfg.COLD)).arrange(DOWN, buff=0.16).move_to([-3.3, -1.4, 0])
    scene.play(FadeIn(box, scale=1.05), run_time=0.8)
    scene.play(FadeIn(meaning), run_time=0.7)
    givens = VGroup(
        eq(rf"L = D = {fx(N.diameter * 100, 1)}\ \mathrm{{cm}}", cfg.FONT["label"], cfg.GEOM),
        eq(rf"h = {rd.grouped(N.h)}\ \mathrm{{W/(m^2\,K)}}", cfg.FONT["label"], cfg.ROSE),
        eq(rf"k_{{\text{{water}}}} = {fx(N.fluid.k, 1)}\ \mathrm{{W/(m\,K)}}", cfg.FONT["label"], cfg.PROP),
    ).arrange(DOWN, buff=0.32, aligned_edge=LEFT).move_to([3.5, 1.3, 0])
    for g in givens:
        scene.play(FadeIn(g, shift=LEFT * 0.1), run_time=0.5)
        scene.wait(0.5)
    answer = boxed(eq(rf"\mathrm{{Nu}} = {fx(N.nu)}", cfg.FONT["section"], cfg.RESULT)).move_to([3.5, -1.3, 0])
    play_in(scene, t, 2, FadeIn(answer, scale=1.08), run_time=0.8)

    # --- 2. the effective still film: k/h = 0.6 mm, 1/40 of the tube ------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.6)
    speed = Knob(1.0)
    gain = Knob(1.0)
    wall = Circle(radius=TUBE_R + 0.12, stroke_color=cfg.HOT, stroke_width=14).move_to(TUBE_C)
    water = Circle(radius=TUBE_R, stroke_width=0, fill_color=cfg.COLD, fill_opacity=0.28).move_to(TUBE_C)
    film_w = TUBE_R * 2 / N.nu        # the film drawn to the tube's scale

    def ring():
        w = film_w / gain()
        return Annulus(inner_radius=TUBE_R - w, outer_radius=TUBE_R, stroke_width=0, fill_color=MID_WARM,
                       fill_opacity=0.95).move_to(TUBE_C)

    film_ring = live(VGroup(), ring)
    spin = Knob(0.0)

    def eddies():
        group = VGroup()
        for k, (r, a) in enumerate(((1.2, 0.0), (1.2, 2.1), (1.2, 4.2), (0.0, 0.0))):
            c = TUBE_C + r * np.array([math.cos(a + 0.2 * spin()), math.sin(a + 0.2 * spin()), 0])
            e = swirl(c, 0.42 if r else 0.5, cfg.EDDY, clockwise=bool(k % 2), width=5)
            group.add(e.rotate(spin() * (1 if k % 2 else -1), about_point=c))
        return group

    swirls = live(VGroup(), eddies)
    swirls.add_updater(lambda m, dt: setattr(spin, "value", spin.value + 1.6 * speed() * dt), call_updater=False)
    scene.play(FadeIn(water), Create(wall), run_time=0.8)
    scene.add(film_ring, swirls)
    scene.play(FadeIn(film_ring), FadeIn(swirls), run_time=0.7)
    diameter = DoubleArrow(TUBE_C + LEFT * TUBE_R + DOWN * 0.0, TUBE_C + RIGHT * TUBE_R, buff=0, color=cfg.GEOM,
                           stroke_width=3, tip_length=0.18).shift(DOWN * (TUBE_R + 0.55))
    d_label = eq(rf"D = {fx(N.diameter * 1000)}\ \mathrm{{mm}}", cfg.FONT["label"], cfg.GEOM).next_to(diameter, DOWN, buff=0.08)
    scene.play(GrowFromCenter(diameter), FadeIn(d_label), run_time=0.7)
    film_eq = eq(rf"\text{{film}} \approx \frac{{k}}{{h}} = {fx(N.film_mm, 1)}\ \mathrm{{mm}}", cfg.FONT["label"], MID_WARM)
    film_eq.move_to([3.9, 1.5, 0])
    pointer = Arrow(film_eq.get_left() + LEFT * 0.1 + DOWN * 0.1, TUBE_C + TUBE_R * np.array([0.72, 0.69, 0]), buff=0.1,
                    color=MID_WARM, stroke_width=4, max_tip_length_to_length_ratio=0.12)
    scene.play(FadeIn(film_eq), GrowArrow(pointer), run_time=0.8)
    fortieth = eq(rf"= \tfrac{{1}}{{{fx(N.nu)}}}\ \text{{of the tube}}", cfg.FONT["label"], cfg.WHITE).next_to(film_eq, DOWN, buff=0.35)
    scale_note = txt("drawn to scale", cfg.FONT["tiny"], cfg.MUTED).next_to(fortieth, DOWN, buff=0.3)
    play_in(scene, t, 3, FadeIn(fortieth), FadeIn(scale_note), run_time=0.7)

    # --- 3. speed it up: the film thins, h rises 1.7× --------------------------------------------------------------------------
    beat(scene, t, 3)
    fast = txt("double the speed", cfg.FONT["body"], cfg.VEL).move_to([3.9, -1.0, 0])
    scene.play(FadeOut(pointer), FadeOut(scale_note), run_time=0.4)
    scene.play(FadeIn(fast), run_time=0.4)
    scene.play(speed.to(swirls, 2.4), gain.to(film_ring, TR.h_gain), run_time=3.0, rate_func=smooth)
    h_up = boxed(eq(rf"h \times {fx(TR.h_gain, 1)}", cfg.FONT["section"], cfg.RESULT)).next_to(fast, DOWN, buff=0.4)
    turb = txt("turbulent tube flow", cfg.FONT["tiny"], cfg.MUTED).next_to(h_up, DOWN, buff=0.2)
    play_in(scene, t, 4, FadeIn(h_up, scale=1.08), FadeIn(turb), run_time=0.8)

    # --- 4. three numbers tell the story -------------------------------------------------------------------------------------
    beat(scene, t, 4)
    swirls.clear_updaters()
    film_ring.clear_updaters()
    clear(scene, run_time=0.6)
    table = VGroup()
    for symbol, top, bottom, color in ((r"\mathrm{Re}", "inertia", "momentum diffusion", cfg.VEL),
                                       (r"\mathrm{Pr}", "momentum diffusion", "heat diffusion", cfg.DIMLESS),
                                       (r"\mathrm{Nu}", "convection", "conduction", cfg.HEAT)):
        name = eq(symbol, cfg.FONT["section"], color)
        words = txt(f"{top}  ÷  {bottom}", cfg.FONT["body"], cfg.WHITE)
        table.add(VGroup(name, words).arrange(RIGHT, buff=0.6))
    table.arrange(DOWN, buff=0.6, aligned_edge=LEFT).move_to([0, 0.1, 0])
    for row in table:
        scene.play(FadeIn(row, shift=RIGHT * 0.1), run_time=0.6)
        scene.wait(2.2)
    finish(scene, t, fill=lambda s: [Indicate(table[2], color=cfg.HEAT, scale_factor=1.03)])
