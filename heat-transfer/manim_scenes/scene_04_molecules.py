"""Scene 04 — Molecules pass energy along. A box of gas between a coral hot
wall (left) and an ice-blue cold wall (right), labelled "seeded toy model".
Molecules move along the seeded trajectories of ``hm.GAS.run()``, each
coloured by its own kinetic energy, so the gas glows warm near the hot wall and
cool near the cold one. A dashed midline appears. A single panel first
compares the nearly equal crossing counts, then compares mean energy, and
finally shows the direction of net energy transfer. A bottom line links to Episode 1:
"same traffic, new cargo:" with a dimmed gold "Episode 1: momentum" chip, then a coral
"energy" chip. The gas gives way to a solid
lattice heated from the left: atoms jiggle about fixed sites, the jiggle and
the colour spread to the right (θ = erfc, schematic), and small cyan free
electrons dart between them ("in metals: free electrons too"). The scene ends
on the gold label "conduction".
"""

from manim_scenes.lesson_flow import *

G = hm.GAS
RUN = G.run()
BOX_C = np.array([-1.6, 0.4, 0])
BOX_W, BOX_H = 8.4, 4.2
SIM_RATE = 0.62          # simulation time units per second of film
PANEL_X = 5.25


class Scene04Molecules(Scene):
    def construct(self) -> None:
        play_scene(self)


def to_screen(x, y) -> np.ndarray:
    return np.array([BOX_C[0] + (x / G.width - 0.5) * BOX_W, BOX_C[1] + (y - 0.5) * BOX_H, 0.0])


def energy_theta(e) -> np.ndarray:
    lo, hi = G.cold ** 2, G.hot ** 2
    return np.clip((np.asarray(e) - lo) / (hi - lo), 0, 1)


def gas(clock: Knob) -> VGroup:
    dots = VGroup(*[Circle(radius=0.075, stroke_width=0, fill_opacity=1) for _ in range(G.n)])
    steps = RUN["x"].shape[0] - 1

    def place(m):
        i = min(int(clock() / G.dt), steps)
        xs, ys, es = RUN["x"][i], RUN["y"][i], energy_theta(RUN["e"][i])
        for dot, x, y, th in zip(m, xs, ys, es):
            dot.move_to(to_screen(x, y)).set_fill(temp_color(th), opacity=1)

    place(dots)
    dots.add_updater(place)
    return dots


def walls() -> VGroup:
    hot = Rectangle(width=0.32, height=BOX_H + 0.3, stroke_width=0, fill_color=cfg.HOT, fill_opacity=0.95)
    hot.next_to(to_screen(0, 0.5), LEFT, buff=0.06)
    cold = Rectangle(width=0.32, height=BOX_H + 0.3, stroke_width=0, fill_color=cfg.COLD, fill_opacity=0.95)
    cold.next_to(to_screen(G.width, 0.5), RIGHT, buff=0.06)
    rim = VGroup(Line(to_screen(0, 0) + DOWN * 0.08, to_screen(G.width, 0) + DOWN * 0.08, stroke_color=cfg.WALL, stroke_width=4),
                 Line(to_screen(0, 1) + UP * 0.08, to_screen(G.width, 1) + UP * 0.08, stroke_color=cfg.WALL, stroke_width=4))
    labels = VGroup(txt("hot wall", cfg.FONT["tiny"], cfg.HOT).next_to(hot, DOWN, buff=0.15),
                    txt("cold wall", cfg.FONT["tiny"], cfg.COLD).next_to(cold, DOWN, buff=0.15))
    group = VGroup(hot, cold, rim, labels)
    group.labels = labels
    return group


def electrons(clock: Knob, lo, hi, n: int = 14) -> VGroup:
    """Free electrons darting through the lattice: straight flights folded back
    at the edges by exact reflection (a triangle wave), illustrative."""
    rng = np.random.default_rng(cfg.SEED + 41)
    start = rng.uniform(0, 1, (n, 2))
    vel = rng.normal(0, 1, (n, 2))
    vel = vel / np.linalg.norm(vel, axis=1, keepdims=True) * rng.uniform(0.35, 0.6, (n, 1))
    lo, hi = np.asarray(lo, dtype=float), np.asarray(hi, dtype=float)
    dots = VGroup(*[Dot(radius=0.05, color=cfg.CYAN) for _ in range(n)])

    def fold(u):
        u = np.mod(u, 2.0)
        return np.where(u > 1, 2 - u, u)

    def place(m):
        u = fold(start + vel * clock())
        for dot, (a, b) in zip(m, u):
            dot.move_to([lo[0] + (hi[0] - lo[0]) * a, lo[1] + (hi[1] - lo[1]) * b, 0])

    place(dots)
    dots.add_updater(place)
    return dots


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "04", "Molecules pass energy along")
    clock = Knob(0.0)
    box = walls()
    molecules = gas(clock)
    drive(molecules, clock, SIM_RATE)
    toy = txt("seeded toy model", cfg.FONT["tiny"], cfg.MUTED).next_to(box, UP, buff=0.16).align_to(box, RIGHT)
    scene.play(FadeIn(box), FadeIn(toy), run_time=0.9)
    scene.add(molecules)
    scene.play(FadeIn(molecules), run_time=0.8)
    play_in(scene, t, 1, Indicate(box[0], color=cfg.HOT, scale_factor=1.04), run_time=1.2)

    # --- 1. fast from the hot wall, slow from the cold wall ----------------------------------------------------
    beat(scene, t, 1)
    fast = chip("leave fast", cfg.HOT, cfg.FONT["small"]).move_to([PANEL_X, 1.2, 0])
    slow = chip("leave slow", cfg.COLD, cfg.FONT["small"]).move_to([PANEL_X, 0.1, 0])
    share = chip("collisions share", MID_WARM, cfg.FONT["small"]).move_to([PANEL_X, -1.0, 0])
    for item in (fast, slow, share):
        scene.play(FadeIn(item, shift=LEFT * 0.1), run_time=0.6)
        scene.wait(1.7)

    # --- 2. crossings at the mid-line -----------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(fast, slow, share)), run_time=0.5)
    mid = DashedLine(to_screen(G.width / 2, 0), to_screen(G.width / 2, 1), dash_length=0.16, color=cfg.WHITE,
                     stroke_width=3)
    scene.play(Create(mid), run_time=0.7)
    n_right, n_left = len(RUN["right"]), len(RUN["left"])
    back = panel(4.05, 2.95).move_to([PANEL_X, 0.1, 0])
    head = txt("Midline crossings", cfg.FONT["small"], cfg.WHITE)
    counts = VGroup(eq(rf"\rightarrow\ {n_right}", cfg.FONT["label"], cfg.HOT),
                    eq(rf"\leftarrow\ {n_left}", cfg.FONT["label"], cfg.COLD)).arrange(RIGHT, buff=0.42)
    nearly = txt("Nearly equal counts", cfg.FONT["tiny"], cfg.MUTED)
    tally = VGroup(head, counts, nearly).arrange(DOWN, buff=0.37).move_to(back)
    fit_width(tally, 3.65)
    scene.play(FadeIn(back), FadeIn(tally), run_time=0.8)
    scene.wait(3.0)
    scene.play(FadeOut(tally), run_time=0.35)
    e_head = VGroup(txt("Average energy", cfg.FONT["small"], cfg.WHITE),
                    txt("per crossing", cfg.FONT["tiny"], cfg.MUTED))
    e_head.arrange(DOWN, buff=0.1).move_to([PANEL_X, 0.84, 0])
    e_right, e_left = float(RUN["right"].mean()), float(RUN["left"].mean())
    top = max(e_right, e_left)
    bars = VGroup()
    for k, (value, color, sign) in enumerate(((e_right, cfg.HOT, r"\rightarrow"), (e_left, cfg.COLD, r"\leftarrow"))):
        bar = hbar(2.4 * value / top, color, 0.42).move_to([PANEL_X - 0.9, -0.02 - 0.66 * k, 0], aligned_edge=LEFT)
        mark = eq(sign, cfg.FONT["label"], color).next_to(bar, LEFT, buff=0.15)
        bars.add(VGroup(bar, mark))
    scene.play(FadeIn(e_head), *[FadeIn(b[1]) for b in bars],
               *[GrowFromEdge(b[0], LEFT) for b in bars], run_time=1.2)
    scene.wait(3.6)
    scene.play(FadeOut(e_head), FadeOut(bars), run_time=0.35)
    flux = VGroup(txt("Heat flows", cfg.FONT["small"], cfg.WHITE),
                  txt("hot → cold", cfg.FONT["label"], cfg.HEAT)).arrange(DOWN, buff=0.36).move_to(back)
    play_in(scene, t, 3, FadeIn(flux, shift=UP * 0.1), run_time=0.8)

    # --- 3. Episode 1: same traffic, different cargo ----------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(back), FadeOut(flux), run_time=0.5)
    same = txt("same traffic, new cargo:", cfg.FONT["body"], cfg.WHITE)
    old = chip("Episode 1: momentum", cfg.VEL, cfg.FONT["label"])
    new = chip("energy", cfg.HEAT, cfg.FONT["label"])
    row = VGroup(same, old, new).arrange(RIGHT, buff=0.35).move_to([0, -3.15, 0])
    fit_width(row, 14.0)
    scene.play(FadeIn(same, shift=UP * 0.1), run_time=0.6)
    scene.play(FadeIn(old, shift=UP * 0.1), run_time=0.6)
    scene.wait(1.5)
    scene.play(old.animate.set_opacity(0.4), FadeIn(new, scale=1.1), run_time=0.8)
    play_in(scene, t, 4, Indicate(new, color=cfg.HEAT, scale_factor=1.06), run_time=1.0)

    # --- 4. in a solid: vibrations, and free electrons in metals --------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.7)
    heat_t = Knob(0.02)
    shake = Knob(0.0)
    alpha, span = 1.0, 1.0

    def theta(xf):
        return hm.spread(np.asarray(xf) * span, heat_t(), alpha)

    grid = Lattice([0.3, 0.0, 0], 13, 6, 0.6, theta, shake, radius=0.12, amp=0.12, seed=3)
    drive(grid, shake, 1.0)
    source = Rectangle(width=0.34, height=3.9, stroke_width=0, fill_color=cfg.HOT, fill_opacity=0.95)
    source.next_to(grid, LEFT, buff=0.25)
    solid = txt("a solid: atoms vibrate in place", cfg.FONT["small"], cfg.PROP).next_to(grid, UP, buff=0.5)
    scene.add(grid)
    scene.play(FadeIn(source), FadeIn(grid), FadeIn(solid), run_time=0.9)
    scene.play(heat_t.to(grid, 0.5), run_time=6.0, rate_func=linear)
    lo, hi = grid.get_corner(DL), grid.get_corner(UR)
    free = electrons(shake, lo, hi)
    note = txt("in metals: free electrons too", cfg.FONT["small"], cfg.CYAN).next_to(grid, DOWN, buff=0.45)
    scene.add(free)
    scene.play(FadeIn(free), FadeIn(note), heat_t.to(grid, 1.2), run_time=3.0, rate_func=linear)
    play_in(scene, t, 5, heat_t.to(grid, 1.6), run_time=2.0, rate_func=linear)

    # --- 5. conduction ---------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(solid), FadeOut(note), run_time=0.5)
    name = result_label("conduction", cfg.RESULT, cfg.FONT["title"]).move_to([0, 2.95, 0])
    rule = txt("hot → cold, no bulk motion", cfg.FONT["body"], cfg.HEAT).move_to([0, -2.95, 0])
    scene.play(FadeIn(name, scale=1.06), run_time=0.8)
    scene.play(FadeIn(rule, shift=UP * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda s: [heat_t.to(grid, 2.6, rate_func=linear)])
