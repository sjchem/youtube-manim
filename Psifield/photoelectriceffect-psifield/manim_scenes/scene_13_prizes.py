"""Scene 13 — Two prizes and a memory. A gold medal turns beside Einstein: not for
relativity, but for the photoelectric effect. A second medal turns beside Millikan,
with his own words, contrary to my own expectation. Then the lamp over Lenard's tube
goes dark: he never forgave Einstein. A book opens, 1950, and the ten lamps of
Millikan's years go out one by one. Last, the straight line he found and published
anyway comes back into the light.
"""

from manim_scenes.moon_props import *

G = pm.HISTORY


class Scene13Prizes(Scene):
    def construct(self) -> None:
        play_scene(self)


def medal(at, zoom: float = 1.0, yaw: float = -0.9) -> Stage:
    """A plain gold medal with a wreath and a star (not the real Nobel design)."""
    s = Stage(at=at, zoom=zoom, yaw=yaw, pitch=0.10, distance=16, spin=0.75)
    s.add_body(Drum(ORIGIN, 1.75, 0.13, "#FFD466", axis=OUT, stripe="#FFD466", rim="#FFF3CC"))
    for side in (-1, 1):
        z = 0.14 * side
        front = lambda pts, side=side: (lambda: np.asarray(pts) if (s.rotation() @ np.array([0, 0, side]))[2] > 0.06 else np.zeros((0, 3)))
        a = np.linspace(0, TAU, 73)
        s.add_body(Curve(front(np.column_stack([1.57 * np.cos(a), 1.57 * np.sin(a), 0 * a + z])), "#FFF0C0", width=3.5, glow=False, bias=0.4))
        for sign in (-1, 1):                                    # two laurel branches
            b = np.linspace(-0.40 * np.pi, 0.36 * np.pi, 10)
            stem = np.column_stack([sign * 1.17 * np.cos(b), 1.17 * np.sin(b), 0 * b + z])
            s.add_body(Curve(front(stem), "#8A6420", width=4, glow=False, bias=0.5))
            for q, ang in zip(stem, b):
                for out in (-1, 1):
                    way = np.array([sign * np.cos(ang + 0.9 + 0.75 * out), np.sin(ang + 0.9 + 0.75 * out), 0])
                    s.add_body(Curve(front([q, q + 0.24 * way]), "#8A6420", width=8, glow=False, bias=0.5))
        c = np.arange(11) * TAU / 10 + PI / 2
        r = np.where(np.arange(11) % 2 == 0, 0.62, 0.27)
        s.add_body(Curve(front(np.column_stack([r * np.cos(c), r * np.sin(c), 0 * c + z])), "#7A5A1E", width=6, glow=False, bias=0.5))
    for body in s.bodies:
        body.keep_in_frame = False
    return s


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "13")
    clock = Clock(scene)

    # --- 0. Einstein's prize --------------------------------------------------------------------------------------------------------
    face = portrait("einstein", "Albert Einstein", "photo: 1947", 3.5, [-4.9, 0.2, 0])
    gold = medal([0.2, 0.55, 0], 1.15)
    shine = ghost(scene, lambda: halo(2.9, cfg.GOLD, 12, 0.035).move_to(gold.center_point()))
    show(scene, gold, 0.8, FadeIn(face), shine.fade_to(1.0))
    scene.bring_to_front(gold)
    year = txt(str(G.einstein_prize), cfg.FONT["hero"], cfg.GOLD).move_to([5.0, 2.3, 0])
    scene.play(FadeIn(year), run_time=0.5)
    wrong = txt("relativity?", cfg.FONT["body"], cfg.MUTED).move_to([5.0, 0.9, 0])
    cue(scene, t, 4.4)
    scene.play(FadeIn(wrong), run_time=0.5)
    cue(scene, t, 6.8)
    scene.play(Create(strike(wrong)), run_time=0.5)
    law = VGroup(txt("the photoelectric", cfg.FONT["body"], cfg.WHITE), txt("effect", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.14).move_to([5.0, -0.5, 0])
    play_in(scene, t, 1, FadeIn(law, shift=UP * 0.1), run_time=0.7)

    # --- 1. Millikan's -----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, clock.motor, run_time=0.5)
    face = portrait("millikan", "Robert Millikan", "", 3.5, [-4.9, 0.2, 0])
    gold = medal([0.2, 0.55, 0], 1.15, yaw=2.4)
    shine = ghost(scene, lambda gold=gold: halo(2.9, cfg.GOLD, 12, 0.035).move_to(gold.center_point()))
    year = txt(str(G.millikan_prize), cfg.FONT["hero"], cfg.GOLD).move_to([5.0, 2.3, 0])
    show(scene, gold, 0.6, FadeIn(face), FadeIn(year), shine.fade_to(1.0))
    scene.bring_to_front(gold)
    quote = VGroup(txt("“contrary to my", cfg.FONT["body"], cfg.WHITE), txt("own expectation”", cfg.FONT["body"], cfg.GOLD)).arrange(DOWN, buff=0.16).move_to([5.0, 0.4, 0])
    cue(scene, t, beat_time(scene, 1) + 6.2)
    play_in(scene, t, 2, FadeIn(quote, shift=UP * 0.1), run_time=0.8)

    # --- 2. the lamp goes out ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, clock.motor, run_time=0.5)
    cell = Photocell(scene, at=(0, 0.35, 0), zoom=1.30, bright=0.9)
    cell.lamp.keep_in_frame = False
    cell.clock.t = 4.0
    who = chip("Philipp Lenard", cfg.TEAL).move_to([-5.2, 3.4, 0])
    show(scene, cell.stage, 0.7, FadeIn(who))
    scene.play(*cell.stage.turn(yaw=0.18), run_time=3.2)
    cue(scene, t, beat_time(scene, 2) + 6.0)
    never = result_label("never forgave him", cfg.MUTED).move_to([0, -2.9, 0])
    scene.play(FadeIn(never), cell.bright.to(cell.stage, 0.25), run_time=1.6)
    cue(scene, t, beat_time(scene, 2) + 9.6)
    scene.play(cell.bright.to(cell.stage, 0.0), cell.stage.fade(cell.beam, 0.0), run_time=1.2)
    play_in(scene, t, 3, cell.stage.fade(cell.stage, 0.22), FadeOut(never, rate_func=late(0.45)), *cell.stage.turn(yaw=0.05), run_time=3.2)

    # --- 3. a book, and ten lamps --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, clock.motor, run_time=0.5)
    book = Stage(at=[0, 0.1, 0], zoom=1.25, yaw=0.30, pitch=0.62, distance=18, sway=0.08)
    opening, flip = Knob(0.0), Knob(0.0)
    _book(book, opening, flip)
    for body in book.bodies:
        body.keep_in_frame = False
    show(scene, book, 0.7)
    scene.play(opening.to(book, 1.0), run_time=1.6)
    year = VGroup(txt(str(G.memoir), cfg.FONT["title"], cfg.GOLD), txt(f"age {G.memoir - G.millikan_born}", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.16).move_to([5.5, 2.7, 0])
    scene.play(FadeIn(year), run_time=0.5)
    lamps = Knob(10.0)
    pips = ghost(scene, lambda: _years(lamps(), [0, -2.75, 0]))
    label = txt("the years of doubt", cfg.FONT["small"], cfg.GOLD).move_to([0, -3.45, 0])
    cue(scene, t, beat_time(scene, 3) + 5.6)
    scene.play(pips.fade_to(1.0), FadeIn(label), flip.to(book, 1.0), run_time=1.4)
    cue(scene, t, beat_time(scene, 3) + 9.0)
    play_in(scene, t, 4, lamps.to(pips, 0.0, rate_func=linear), flip.to(book, 5.0, rate_func=linear), FadeOut(label, rate_func=late(0.25)), run_time=5.6)

    # --- 4. he published it anyway ------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, clock.motor, run_time=0.5)
    H = pm.HILLS
    line = Stage(at=[2.0, -1.95, 0], zoom=1.0, yaw=0.60, pitch=0.24, distance=24, sway=0.04)
    lo, hi = H.frequencies[0], H.frequencies[-1]
    xs = -4.0 + 8.0 * (H.frequencies - lo) / (hi - lo)
    pts = np.column_stack([xs, H.heights * 3.6, 0 * xs])
    line.add_body(Grid((0, 0, 0), (1, 0, 0), (0, 0, 1), (-5, 5), (-2, 2), step=0.5, opacity=0.45)).bias = BACK
    grow = Knob(0.0)
    a, b = pts[0] - 0.10 * (pts[-1] - pts[0]), pts[-1] + 0.10 * (pts[-1] - pts[0])
    line.add_body(Curve(lambda: np.array([a, a + (b - a) * max(grow(), 1e-3)]), cfg.GOLD, width=9, bias=TOP - 2))
    for p, w in zip(pts, H.waves):
        line.add_body(Segment(p * [1, 0, 1], p, rgb_hex(w), width=6, opacity=0.6))
        line.add_body(GlowDots(p[None], rgb_hex(w), radius=0.19))
    man = portrait("millikan", "Robert Millikan", "", 3.0, [-5.4, 0.4, 0])
    show(scene, line, 0.6, FadeIn(man))
    cue(scene, t, beat_time(scene, 4) + 6.0)
    scene.play(grow.to(line, 1.0), *line.turn(yaw=0.20), run_time=1.6)
    said = result_label("and he published it anyway", cfg.GOLD).move_to([1.4, 3.3, 0])
    cue(scene, t, beat_time(scene, 4) + 8.8)
    scene.play(FadeIn(said, shift=UP * 0.1), run_time=0.7)
    finish(scene, t, line, drift=0.25)


def _years(lit: float, at) -> VGroup:
    """Ten lamps; the last ones go out first."""
    out = VGroup()
    for k in range(10):
        p = np.asarray(at, dtype=float) + RIGHT * (k - 4.5) * 0.72
        f = float(np.clip(lit - k, 0, 1))
        if f > 0.02:
            out.add(dots([p], cfg.GOLD, 0.44, 0.13 * f))
        out.add(Circle(radius=0.20, stroke_color=cfg.GOLD, stroke_width=3, stroke_opacity=0.28 + 0.72 * f, fill_color=cfg.GOLD, fill_opacity=f).move_to(p))
    return out


def _book(s: Stage, opening: Knob, flip: Knob) -> None:
    """A book lying open: two covers, two stacks of pages with printed lines, one leaf turning."""
    W, D, T = 2.7, 3.7, 0.16
    lid = lambda: PI * (1 - opening())                         # the left half swings from closed (on top) to flat

    def left(p):
        """A point of the left half: x runs outward from the spine, y up from the table."""
        a = lid()
        p = np.asarray(p, dtype=float)
        x, y = -p[..., 0], p[..., 1]
        return np.stack([x * np.cos(a) + y * np.sin(a), -x * np.sin(a) + y * np.cos(a), p[..., 2]], axis=-1)
    box = lambda x0, x1, y0, y1, d: np.array([[x, y, z] for x in (x0, x1) for y in (y0, y1) for z in (-d / 2, d / 2)], dtype=float)
    faces = [(0, 1, 3, 2), (4, 5, 7, 6), (0, 1, 5, 4), (2, 3, 7, 6), (0, 2, 6, 4), (1, 3, 7, 5)]
    right_cover = box(0, W + 0.12, -0.07, 0, D + 0.22)
    s.add_body(Solid(right_cover, faces, "#7A2E33", bias=-3))
    s.add_body(Solid(box(0, W, 0, T, D), faces, "#EFE6D2", edge="#B9AE95", bias=-2))
    s.add_body(Solid(lambda: left(box(0, W + 0.12, -0.07, 0, D + 0.22)), faces, "#7A2E33", bias=-1))
    s.add_body(Solid(lambda: left(box(0, W, 0, T, D)), faces, "#EFE6D2", edge="#B9AE95", bias=-0.5))
    rng = np.random.default_rng(cfg.SEED + 131)
    ends = rng.uniform(0.70, 0.94, 11)
    for k, e in enumerate(ends):
        z = -1.45 + 0.29 * k
        s.add_body(Segment((0.3, T + 0.01, z), (0.3 + (W - 0.55) * e, T + 0.01, z), "#5E5648", width=3.2, opacity=0.75)).bias = 1
        seg = s.add_body(Curve(lambda z=z, e=e: left([[0.3, T + 0.01, z], [0.3 + (W - 0.55) * e, T + 0.01, z]]) if opening() > 0.6 else np.zeros((0, 3)), "#5E5648", width=3.2, glow=False, opacity=0.75))
        seg.bias = 1.5

    def leaf():
        u = flip() % 1.0
        a = PI * smooth(u)
        r = np.linspace(0, W, 9)
        bend = 0.55 * np.sin(PI * smooth(u)) * np.sin(np.pi * r / W)
        x, y = r * np.cos(a) + bend * np.sin(a), T + 0.02 + r * np.sin(a) + bend * np.cos(a) * 0.4
        return np.vstack([np.column_stack([x, y, 0 * x - D / 2]), np.column_stack([x, y, 0 * x + D / 2])[::-1]])
    sheet = s.add_body(Face(leaf, "#F6EFDF", 0.96, 0.8))
    sheet.bias = 4
    place = sheet.place
    sheet.place = lambda stage, R, visibility: place(stage, R, visibility * (1.0 if 0.01 < flip() % 1.0 < 0.99 else 0.0))
