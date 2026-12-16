"""Scene 05 — Molecules carry momentum. A channel of gas (the seeded toy model
``momentum_models.GAS``): 54 molecules fly in every direction (labelled "seeded toy model") while gold
drift arrows at the left show the flow faster near the top. Each molecule
is tinted from periwinkle (slow forward motion) to gold (fast). One molecule
dropping through the mid-line is ringed and trails a gold path ("carries
extra forward momentum"); one rising is ringed pale ("brings a deficit").
A dashed orange mid-line appears. First the crossing counts show almost
equal traffic in both directions. The readout switches to two bars comparing
average forward speed, then to the result: forward momentum flows down.
The screen clears for a
liquid: a packed lattice joined by short springs; the top rows slide right
and the stretched springs tug the rows below (orange arrows). Then
temperature, one pair at a time: water at 20 °C and 80 °C (Vogel fit: about
a third) and air at 20 °C and 100 °C (Sutherland: about 20 % more). The
closing chip: viscosity is how effectively momentum is exchanged between
neighbouring regions.
"""

from manim_scenes.lesson_flow import *

G = pm.GAS
TP = pm.TEMPS
BOX = dict(left=-5.7, bottom=-2.2, w=7.9, h=4.2)
RUN = G.run()
STEPS_SHOWN = G.steps
PLAY_SECONDS = 40.0           # beats 0–2 replay the whole simulation
PANEL = 5.05


class Scene05Molecules(Scene):
    def construct(self) -> None:
        play_scene(self)


def screen(x, y) -> np.ndarray:
    return np.array([BOX["left"] + BOX["w"] * x / G.width, BOX["bottom"] + BOX["h"] * y, 0.0])


def state(k: float):
    i = int(np.clip(np.floor(k), 0, STEPS_SHOWN))
    return RUN["x"][i], RUN["y"][i], RUN["vx"][i]


def pick_crosser(down: bool, lo: int, hi: int) -> tuple[int, int]:
    """A molecule that crosses the mid-line (down or up) between steps lo and hi, far from the side walls."""
    ys, xs = RUN["y"], RUN["x"]
    for k in range(lo, hi):
        for j in range(G.n):
            a, b = ys[k, j], ys[k + 1, j]
            crossed = (a >= 0.5 > b) if down else (a < 0.5 <= b)
            if crossed and 0.35 * G.width < xs[k, j] < 0.75 * G.width:
                return j, k
    raise ValueError("no crosser in range")


def trail(j: int, k: float, length: int = 45, color: str = cfg.VEL) -> VMobject:
    i = int(np.clip(np.floor(k), 1, STEPS_SHOWN))
    lo = max(i - length, 0)
    path = VMobject(stroke_color=color, stroke_width=4, stroke_opacity=0.8, fill_opacity=0)
    pts = [screen(RUN["x"][s, j], RUN["y"][s, j]) for s in range(lo, i + 1)]
    run = [pts[0]]
    for p, q in zip(pts, pts[1:]):
        if abs(q[0] - p[0]) > BOX["w"] / 2:       # wrapped round the periodic channel
            if len(run) > 1:
                path.start_new_path(run[0])
                path.add_points_as_corners(run[1:])
            run = [q]
        else:
            run.append(q)
    if len(run) > 1:
        path.start_new_path(run[0])
        path.add_points_as_corners(run[1:])
    return path


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "05", "Molecules carry momentum")
    step = ValueTracker(0.0)
    rate = STEPS_SHOWN / PLAY_SECONDS
    holder = VMobject()
    holder.add_updater(lambda m, dt: step.set_value(min(step.get_value() + rate * dt, STEPS_SHOWN)))

    # --- 0. a gas in a shear flow -----------------------------------------------------------------------------------------------
    frame = Rectangle(width=BOX["w"], height=BOX["h"], stroke_color=cfg.WALL, stroke_width=3, fill_color=cfg.PANEL,
                      fill_opacity=0.6).move_to(screen(G.width / 2, 0.5))
    drift = VGroup(*[VecArrow(screen(0, y) + LEFT * 0.1 + LEFT * 1.0, screen(0, y) + LEFT * 1.0 + RIGHT * 0.9 * G.flow(y),
                              cfg.VEL, width=0.06, tip_len=0.18, glow=False, live=False)
                     for y in (0.15, 0.35, 0.55, 0.75, 0.95)])
    dots = VGroup(*[Dot(radius=0.075) for _ in range(G.n)])

    def place(group: VGroup) -> None:
        xs, ys, vx = state(step.get_value())
        for d, x, y, v in zip(group, xs, ys, vx):
            d.move_to(screen(x, y))
            d.set_color(mu.mix(cfg.VISC, cfg.VEL, float(np.clip(v / G.top, 0, 1))))

    place(dots)
    scene.play(FadeIn(frame), run_time=0.8)
    scene.add(holder, dots)
    dots.add_updater(place)
    scene.play(LaggedStart(*[FadeIn(a, shift=RIGHT * 0.1) for a in drift], lag_ratio=0.2), run_time=1.4)
    fast = txt("faster", cfg.FONT["small"], cfg.VEL).move_to(screen(0, 1.0) + LEFT * 0.55 + UP * 0.45)
    toy = txt("seeded toy model", cfg.FONT["tiny"], cfg.MUTED).move_to(screen(0, 0) + RIGHT * 1.35 + DOWN * 0.32)
    scene.play(FadeIn(fast), FadeIn(toy), run_time=0.6)
    play_in(scene, t, 1, Wait(), run_time=6.0)

    # --- 1. one molecule drops, one rises --------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    k_now = step.get_value()
    j_down, k_down = pick_crosser(True, int(k_now + 40), int(k_now + 140))
    j_up, k_up = pick_crosser(False, int(k_down + 50), int(k_down + 190))
    ring = Circle(radius=0.2, stroke_color=cfg.VEL, stroke_width=5).move_to(dots[j_down].get_center())
    ring.add_updater(lambda m: m.move_to(dots[j_down].get_center()))
    path = live(VMobject(), lambda: trail(j_down, step.get_value()))
    scene.add(path)
    scene.play(Create(ring), run_time=0.6)
    plus = txt("+ forward momentum", cfg.FONT["small"], cfg.VEL).move_to([PANEL, 1.3, 0])
    scene.wait(max((k_down - step.get_value()) / rate, 0.1))
    scene.play(FadeIn(plus, shift=DOWN * 0.1), run_time=0.6)
    scene.wait(max((k_up - step.get_value()) / rate - 1.0, 0.1))
    ring2 = Circle(radius=0.2, stroke_color=cfg.VISC, stroke_width=5).move_to(dots[j_up].get_center())
    ring2.add_updater(lambda m: m.move_to(dots[j_up].get_center()))
    ring.clear_updaters()
    path.clear_updaters()
    scene.play(FadeOut(VGroup(ring, path, plus)), Create(ring2), run_time=0.6)
    minus = txt("Less forward momentum", cfg.FONT["small"], cfg.VISC)
    fit_width(minus, 4.55)
    minus.move_to([PANEL, 1.3, 0])
    play_in(scene, t, 2, FadeIn(minus, shift=UP * 0.1), run_time=0.6)

    # Show the counts, the speed comparison and the conclusion in turn.
    beat(scene, t, 2)
    ring2.clear_updaters()
    scene.play(FadeOut(VGroup(ring2, minus)), run_time=0.45)
    mid = dashed_path(screen(0, 0.5), screen(G.width, 0.5), cfg.FLUX, 3.5, 0.9)
    readout = panel(4.65, 4.2, cfg.GRID, 0.9).move_to([PANEL, -0.1, 0])
    scene.play(Create(mid), FadeIn(readout), run_time=0.65)

    directions = (("↓ Down", cfg.VEL), ("↑ Up", cfg.VISC))
    count_head = txt("Midline crossings", cfg.FONT["small"], cfg.WHITE).move_to([PANEL, 1.23, 0])
    counts = VGroup(*[
        VGroup(txt(label, cfg.FONT["small"], color), txt(str(count), cfg.FONT["title"], color)).arrange(DOWN, buff=0.16)
        for (label, color), count in zip(directions, G.crossings)
    ]).arrange(RIGHT, buff=0.80).move_to([PANEL, -0.15, 0])
    scene.play(FadeIn(count_head), FadeIn(counts, shift=UP * 0.1), run_time=0.65)
    scene.wait(1.8)
    scene.play(FadeOut(count_head), FadeOut(counts), run_time=0.4)

    speed_head = txt("Average forward speed", cfg.FONT["small"], cfg.WHITE)
    fit_width(speed_head, 4.06)
    speed_head.move_to([PANEL, 1.23, 0])
    scene.play(FadeIn(speed_head), run_time=0.45)
    rows = VGroup()
    for (label, color), speed, y in zip(directions, (G.mean_down, G.mean_up), (0.50, -0.70)):
        name = txt(label, cfg.FONT["small"], color).move_to([PANEL - 1.84, y, 0], aligned_edge=LEFT)
        bar = hbar(3.68 * speed / G.mean_down, color, 0.26).move_to([PANEL - 1.84, y - 0.47, 0], aligned_edge=LEFT)
        rows.add(VGroup(name, bar))
        scene.play(FadeIn(name), GrowFromEdge(bar, LEFT), run_time=0.75)
    scene.wait(2.2)
    scene.play(FadeOut(speed_head), FadeOut(rows), run_time=0.45)

    flow_down = VecArrow([PANEL, 1.1, 0], [PANEL, 0.16, 0], cfg.FLUX, width=0.12, tip_len=0.30, live=False)
    flow_tag = VGroup(txt("Forward momentum", cfg.FONT["small"], cfg.FLUX),
                      txt("flows down", cfg.FONT["section"], cfg.FLUX)).arrange(DOWN, buff=0.17)
    fit_width(flow_tag, 4.06)
    flow_tag.next_to(flow_down, DOWN, buff=0.28)
    play_in(scene, t, 3, FadeIn(flow_down, shift=DOWN * 0.1), FadeIn(flow_tag), run_time=0.75)

    # --- 3. a liquid: packed molecules tug their neighbours -------------------------------------------------------------------------------------
    beat(scene, t, 3)
    dots.clear_updaters()
    clear(scene, run_time=0.6)
    slide = Knob(0.0)
    holder2 = VMobject()
    scene.add(holder2)
    rows_n, cols_n, gap = 5, 10, 1.0
    origin = np.array([-5.2, -2.3, 0])

    def site(r: int, c: int) -> np.ndarray:
        frac = r / (rows_n - 1)
        wobble = 0.05 * np.sin(3.1 * r + 1.7 * c + 6 * slide())
        return origin + np.array([c * gap + (r % 2) * gap / 2 + slide() * frac ** 1.2, r * gap * 0.86 + wobble, 0])

    def lattice():
        g = VGroup()
        for r in range(rows_n):
            for c in range(cols_n):
                p = site(r, c)
                for dr, dc in ((0, 1), (1, 0), (1, -1 + 2 * (r % 2))):
                    rr, cc = r + dr, c + dc
                    if rr < rows_n and 0 <= cc < cols_n:
                        q = site(rr, cc)
                        stretch = np.linalg.norm(q - p) / gap
                        color = mu.mix(cfg.MUTED, cfg.FLUX, float(np.clip((stretch - 1.0) * 2.2, 0, 1)))
                        g.add(Line(p, q, stroke_color=color, stroke_width=3, stroke_opacity=0.8))
        for r in range(rows_n):
            for c in range(cols_n):
                g.add(Dot(site(r, c), radius=0.13, color=cfg.VISC))
        return g

    net = live(VGroup(), lattice)
    scene.add(net)
    liquid = txt("a liquid: packed, and tugging on neighbours", cfg.FONT["body"], cfg.WHITE).move_to([0, 2.85, 0])
    scene.play(FadeIn(liquid), run_time=0.7)
    scene.play(slide.to(holder2, 1.3), run_time=3.0)
    tugs = VGroup(*[VecArrow(origin + [x, 4.35, 0], origin + [x, 3.55, 0], cfg.FLUX, width=0.1, tip_len=0.26, live=False)
                    for x in (2.0, 4.8, 7.6)])
    play_in(scene, t, 4, FadeIn(tugs, shift=DOWN * 0.1), run_time=0.8)

    # --- 4. temperature: liquids thin, gases thicken --------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    net.clear_updaters()
    clear(scene, run_time=0.6)
    base = 3.4
    pairs = (("water", cfg.WATER_FILL, TP.cold, TP.hot_water, TP.water_ratio, "about a third"),
             ("air", cfg.MUTED, TP.cold, TP.hot_air, TP.air_ratio, f"about {TP.air_percent} % more"))
    shown = None
    for name, color, cold, hot, ratio, verdict in pairs:
        title = txt(f"{name}: viscosity", cfg.FONT["section"], cfg.VISC).move_to([0, 2.5, 0])
        bars = VGroup(vbar(base, color, 1.3), vbar(base * ratio, cfg.HEAT, 1.3)).arrange(RIGHT, buff=1.4, aligned_edge=DOWN)
        bars.move_to([-1.8, -0.5, 0]).align_to([0, -2.2, 0], DOWN)
        temps = VGroup(txt(f"{fx(cold)} °C", cfg.FONT["body"], cfg.WHITE).next_to(bars[0], DOWN, buff=0.2),
                       txt(f"{fx(hot)} °C", cfg.FONT["body"], cfg.HEAT).next_to(bars[1], DOWN, buff=0.2))
        result = txt(verdict, cfg.FONT["section"], cfg.HEAT).move_to([3.9, -0.2, 0])
        group = VGroup(title, bars, temps, result)
        if shown is not None:
            scene.play(FadeOut(shown), run_time=0.5)
        scene.play(FadeIn(title), GrowFromEdge(bars[0], DOWN), FadeIn(temps[0]), run_time=0.9)
        scene.play(GrowFromEdge(bars[1], DOWN), FadeIn(temps[1]), run_time=1.2)
        scene.play(FadeIn(result, shift=LEFT * 0.1), run_time=0.7)
        scene.wait(4.0)
        shown = group
    play_in(scene, t, 5, Wait(), run_time=0.5)

    # --- 5. what viscosity measures -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(shown), run_time=0.5)
    words_ = VGroup(txt("viscosity:", cfg.FONT["section"], cfg.VISC),
                    txt("how effectively momentum is exchanged", cfg.FONT["body"], cfg.WHITE),
                    txt("between neighbouring layers", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.3)
    key = boxed(words_, cfg.VISC).move_to([0, 0.2, 0])
    scene.play(FadeIn(key, scale=1.04), run_time=1.0)
    finish(scene, t, fill=lambda s: [Indicate(words_[0], color=cfg.VISC, scale_factor=1.06)])
