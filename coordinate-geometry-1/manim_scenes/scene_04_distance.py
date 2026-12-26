"""Scene 04 — How far apart? A small city from above: dark blocks, lit streets, A
at (1, 1) and B at (5, 4). A taxi drives four blocks across (blue trail) and
three up (green trail) while a counter climbs to 7 blocks. A drone hovers over
A: "how long is its path?", with a countdown. The street legs and the drone's
gold path stay as a right triangle, and a square grows on each side. Then the
hero: the 16 blue tiles and the 9 green tiles lift off, turn, and land one by
one in the tilted square on the long side. They fill it exactly, 25 tiles, so
its side is 5. The triangle keeps its place while the letters arrive: Δx, Δy,
d, and the distance formula, boxed, with 4² + 3² = 5² as the check line.
"""

from manim_scenes.lesson_flow import *

C = pm.CITY
P = Plane([-6.6, -3.9, 0], 1.45, (0.35, 6.3), (0.45, 4.9), names=False, grid=False)
Q = Plane([-2.55, -1.25, 0], 0.76, (-3, 9), (-4, 9), names=False, grid=False)


def city() -> VGroup:
    """Streets at whole numbers, buildings between them."""
    rng = np.random.default_rng(cfg.SEED + 4)
    ground = Rectangle(width=6.0 * P.unit, height=4.5 * P.unit, stroke_width=0, fill_color="#12324F", fill_opacity=1)
    ground.move_to((P.p(0.3, 0.45) + P.p(6.3, 4.95)) / 2)
    blocks = VGroup()
    for i in range(0, 7):
        for j in range(0, 5):
            x0, x1 = max(i + 0.13, 0.3), min(i + 0.87, 6.3)
            y0, y1 = max(j + 0.13, 0.45), min(j + 0.87, 4.95)
            if x1 - x0 < 0.1 or y1 - y0 < 0.1:
                continue
            shade = mu.mix("#0B2036", "#1B3A56", float(rng.uniform(0, 1)))
            block = Rectangle(width=(x1 - x0) * P.unit, height=(y1 - y0) * P.unit, stroke_color="#2C5A7A", stroke_width=1.5,
                              fill_color=shade, fill_opacity=1).move_to((P.p(x0, y0) + P.p(x1, y1)) / 2)
            blocks.add(block)
            for _ in range(int(rng.integers(3, 7))):
                spot = P.p(x0 + (x1 - x0) * rng.uniform(0.15, 0.85), y0 + (y1 - y0) * rng.uniform(0.15, 0.85))
                blocks.add(Square(0.09, stroke_width=0, fill_color=cfg.GOLD, fill_opacity=float(rng.uniform(0.15, 0.55))).move_to(spot))
    return VGroup(ground, blocks)


def cells(corner, u, v, n: int) -> list[np.ndarray]:
    """Centres (model units) of the n × n unit cells of a square with this corner and unit directions."""
    c, u, v = (np.asarray(x, dtype=float) for x in (corner, u, v))
    return [c + (i + 0.5) * u + (j + 0.5) * v for j in range(n) for i in range(n)]


def small_cells() -> tuple[list[np.ndarray], list[np.ndarray]]:
    a, b, k = np.array(C.a), np.array(C.b), np.array(C.corner)
    return cells(a, (1, 0), (0, -1), int(C.dx)), cells(k, (1, 0), (0, 1), int(C.dy))


def big_cells() -> list[np.ndarray]:
    u = np.array([C.dx, C.dy]) / C.d
    return cells(C.a, u, (-u[1], u[0]), int(C.d))


def tile(centre, color: str, angle: float = 0.0) -> Square:
    return Square(Q.unit * 0.94, stroke_color=mu.mix(color, cfg.WHITE, 0.45), stroke_width=2, fill_color=color,
                  fill_opacity=0.78).rotate(angle).move_to(Q.p(centre))


class Scene04Distance(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "04", "How far apart?")

    # --- 0. a city, A and B -------------------------------------------------------------------------------------------
    town = city()
    a_pin, b_pin = P.dot(C.a, cfg.WHITE, 0.13), P.dot(C.b, cfg.WHITE, 0.13)
    tag_a = on_panel(eq("A" + rd.point_tex(C.a), cfg.FONT["small"]), cfg.MUTED, 0.12, 0.94).next_to(P.p(C.a), DOWN, buff=0.12).shift(RIGHT * 0.1)
    tag_b = on_panel(eq("B" + rd.point_tex(C.b), cfg.FONT["small"]), cfg.MUTED, 0.12, 0.94).next_to(P.p(C.b), UP, buff=0.16)
    scene.play(FadeIn(town), run_time=0.9)
    scene.play(FadeIn(a_pin, scale=2), FadeIn(tag_a), run_time=0.7)
    play_in(scene, t, 1, FadeIn(b_pin, scale=2), FadeIn(tag_b), run_time=0.7)

    # --- 1. the taxi: seven blocks -------------------------------------------------------------------------------------
    beat(scene, t, 1)
    gone = Knob(0.0)

    def taxi_at(s: float) -> tuple[tuple[float, float], bool]:
        return ((C.a[0] + s, C.a[1]), False) if s <= C.dx else ((C.b[0], C.a[1] + s - C.dx), True)

    def cab() -> VGroup:
        where, up = taxi_at(gone())
        roof = RoundedRectangle(width=0.62, height=0.34, corner_radius=0.1, stroke_color=cfg.WHITE, stroke_width=2, fill_color=cfg.GOLD, fill_opacity=1)
        glass = Rectangle(width=0.12, height=0.24, stroke_width=0, fill_color="#0B1722", fill_opacity=1).shift(RIGHT * 0.12)
        body = VGroup(halo(0.5, cfg.GOLD, 4, 0.14), roof, glass)
        return body.rotate(PI / 2 if up else 0, about_point=ORIGIN).shift(P.p(where))

    def track() -> VGroup:
        s = gone()
        out = VGroup(P.seg(C.a, (C.a[0] + min(max(s, 1e-3), C.dx), C.a[1]), cfg.XC, 10))
        if s > C.dx:
            out.add(P.seg(C.corner, (C.b[0], C.a[1] + s - C.dx), cfg.YC, 10))
        return out

    street, taxi = ghost(scene, track, cab)
    count = DecimalNumber(0, num_decimal_places=0, font_size=130, color=cfg.WHITE).move_to([5.3, 1.5, 0])
    count.add_updater(lambda m: m.set_value(np.floor(gone() + 1e-6)).move_to([5.3, 1.5, 0]))
    word = txt("blocks", cfg.FONT["body"], cfg.MUTED).move_to([5.3, 0.35, 0])
    scene.play(street.fade_to(1.0), taxi.fade_to(1.0), FadeIn(count), FadeIn(word), run_time=0.6)
    scene.bring_to_front(a_pin, b_pin, taxi)
    scene.play(gone.to(taxi, C.dx, rate_func=linear), run_time=3.0)
    scene.play(gone.to(taxi, C.blocks, rate_func=linear), run_time=2.4)
    count.clear_updaters()
    play_in(scene, t, 2, Indicate(count, color=cfg.GOLD), run_time=0.7)

    # --- 2. the drone: predict -----------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(taxi.fade_to(0.0), FadeOut(count), FadeOut(word), run_time=0.5)
    bot = drone(1.25).move_to(P.p(C.a) + UP * 0.2)
    ask = txt("the drone's path?", cfg.FONT["small"], cfg.GOLD).move_to([5.2, 2.0, 0])
    scene.play(FadeIn(bot, shift=DOWN * 0.3), FadeIn(ask), run_time=0.7)
    countdown(scene, [5.2, 0.3, 0], 3)
    flight = P.seg(C.a, C.b, cfg.GOLD, 8)
    play_in(scene, t, 3, Create(flight), bot.animate.move_to(P.p(C.b)), run_time=1.8)

    # --- 3. a right triangle, and three squares --------------------------------------------------------------------------
    beat(scene, t, 3)
    stop(street, taxi)
    tri_small = VGroup(Q.seg(C.a, C.corner, cfg.XC, 7), Q.seg(C.corner, C.b, cfg.YC, 7), Q.seg(C.a, C.b, cfg.GOLD, 7))
    tri_big = VGroup(P.seg(C.a, C.corner, cfg.XC, 9), P.seg(C.corner, C.b, cfg.YC, 9), flight)
    scene.add(tri_big)
    scene.play(FadeOut(town), FadeOut(street), FadeOut(taxi), FadeOut(bot), FadeOut(ask), FadeOut(a_pin), FadeOut(b_pin),
               FadeOut(tag_a), FadeOut(tag_b), run_time=0.6)
    scene.play(Transform(tri_big, tri_small), run_time=1.0)
    mark = right_angle(Q.p(C.corner), LEFT, UP, 0.26)
    scene.play(Create(mark), run_time=0.4)
    blue_c, green_c = small_cells()
    blue = VGroup(*[tile(c, cfg.XC) for c in blue_c])
    green = VGroup(*[tile(c, cfg.YC) for c in green_c])
    u = np.array([C.dx, C.dy]) / C.d
    n = np.array([-u[1], u[0]]) * C.d
    a, b = np.array(C.a), np.array(C.b)
    frame = Polygon(*[Q.p(q) for q in (a, b, b + n, a + n)], stroke_color=cfg.GOLD, stroke_width=6, fill_color=cfg.GOLD, fill_opacity=0.07)
    scene.play(LaggedStart(*[FadeIn(m, scale=0.5) for m in blue], lag_ratio=0.05), run_time=1.0)
    scene.play(LaggedStart(*[FadeIn(m, scale=0.5) for m in green], lag_ratio=0.05), run_time=0.8)
    play_in(scene, t, 4, Create(frame), run_time=0.9)

    # --- 4. the tiles fill the big square -------------------------------------------------------------------------------
    beat(scene, t, 4)
    n16 = eq(rd.number_tex(len(blue)), cfg.FONT["title"], cfg.XC).move_to([4.6, 1.9, 0])
    plus = eq("+", cfg.FONT["title"]).move_to([5.45, 1.9, 0])
    n9 = eq(rd.number_tex(len(green)), cfg.FONT["title"], cfg.YC).move_to([6.2, 1.9, 0])
    scene.play(FadeIn(n16), Indicate(blue, color=cfg.XC, scale_factor=1.03), run_time=0.8)
    scene.play(FadeIn(plus), FadeIn(n9), Indicate(green, color=cfg.YC, scale_factor=1.03), run_time=0.8)
    turn = float(np.arctan2(C.dy, C.dx))
    homes = big_cells()
    movers = [*blue, *green]
    scene.bring_to_front(blue, green)
    moves = [m.animate(path_arc=0.7).rotate(turn).move_to(Q.p(h)) for m, h in zip(movers, homes)]
    scene.play(LaggedStart(*moves, lag_ratio=0.09), run_time=4.6)
    total = eq("= " + rd.number_tex(C.d ** 2), cfg.FONT["title"], cfg.GOLD).move_to([5.4, 0.75, 0])
    scene.play(FadeIn(total, shift=UP * 0.1), run_time=0.5)
    side = eq(rd.number_tex(C.d), cfg.FONT["hero"], cfg.GOLD).move_to(Q.p(np.array(C.mid) + np.array([0.62, -0.75])))
    play_in(scene, t, 5, FadeIn(side, scale=1.4), run_time=0.7)

    # --- 5. the distance formula ------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    tiles = VGroup(*movers)
    scene.play(FadeOut(tiles), FadeOut(frame), FadeOut(n16), FadeOut(plus), FadeOut(n9), FadeOut(total), FadeOut(side), run_time=0.6)
    tri = VGroup(tri_big, mark)
    scene.play(tri.animate.scale(1.15).move_to([-5.0, 0.1, 0]), run_time=0.8)
    lx = eq(r"x_2 - x_1", cfg.FONT["small"], cfg.XC).next_to(tri_big[0], DOWN, buff=0.22)
    ly = eq(r"y_2 - y_1", cfg.FONT["small"], cfg.YC).next_to(tri_big[1], RIGHT, buff=0.2)
    ld = eq("d", cfg.FONT["section"], cfg.GOLD).move_to(tri_big[2].get_center() + UL * 0.42)
    scene.play(FadeIn(lx), run_time=0.4)
    scene.play(FadeIn(ly), run_time=0.4)
    scene.play(FadeIn(ld), run_time=0.4)
    formula = paint(eq(["d", "=", r"\sqrt{", r"(x_2 - x_1)^2", "+", r"(y_2 - y_1)^2", "}"], cfg.FONT["body"], cfg.WHITE),
                    {0: cfg.GOLD, 3: cfg.XC, 5: cfg.YC})
    fit_width(formula, 8.0)
    box = boxed(formula, cfg.GOLD, 0.3).move_to([3.05, 0.9, 0])
    scene.play(FadeIn(box.body, shift=UP * 0.1), run_time=1.0)
    scene.play(Create(box.frame), run_time=0.7)
    line = paint(eq([rf"{rd.number_tex(C.dx)}^2", "+", rf"{rd.number_tex(C.dy)}^2", "=", rf"{rd.number_tex(C.d)}^2"], cfg.FONT["section"], cfg.WHITE),
                 {0: cfg.XC, 2: cfg.YC, 4: cfg.GOLD}).move_to([3.05, -1.3, 0])
    scene.play(FadeIn(line, shift=UP * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda left: [Indicate(tri_big[2], color=cfg.WHITE, scale_factor=1.0), Indicate(line[4], color=cfg.WHITE)])
