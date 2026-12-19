"""Scene 03 — Counting arrangements. A big two-halved box (``SplitBox``) with
four numbered molecules (coral 1, gold 2, cyan 3, green 4); molecule 1 hops
left and right. Doubling, shown as boxes: one molecule → 2 small boxes, two
molecules → 4, then "2 × 2 × 2 × 2 = 16". All sixteen arrangements
(``pm.FOUR.arrangements``) appear in a 4 × 4 grid, then slide into five
columns sorted by how many molecules are on the left (4|0 … 0|4): the columns
are 1, 4, 6, 4, 1 boxes tall — the enumeration itself, not a formula. A
3-2-1 countdown for "which split has the most arrangements?", then the gold
counts and a glowing frame on the 2|2 column: "the even split wins". Last:
"each molecule: ½ left, ½ right" and "more ways → more likely".
"""

from manim_scenes.lesson_flow import *

F4 = pm.FOUR
MINI_W, MINI_H, GAP = 1.9, 0.66, 0.09
COLUMN_X = (-5.0, -2.5, 0.0, 2.5, 5.0)
BASE_Y = -1.9


class Scene03Counting(Scene):
    def construct(self) -> None:
        play_scene(self)


def mini(arrangement) -> SplitBox:
    return SplitBox(arrangement, width=MINI_W, height=MINI_H, radius=0.11, labels=False)


def column_spot(left: int, row: int) -> np.ndarray:
    return np.array([COLUMN_X[F4.n - left], BASE_Y + row * (MINI_H + GAP), 0.0])


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "03", "Counting arrangements")

    # --- 0. a box with two halves and four molecules ------------------------------------------------------------------------
    box = SplitBox((1, 1, 0, 0), width=6.4, height=3.2, radius=0.3, at=[-1.6, -0.2, 0])
    names = VGroup(txt("left", cfg.FONT["body"], cfg.MUTED).next_to(box.frame, UP, buff=0.25).shift(LEFT * 1.6),
                   txt("right", cfg.FONT["body"], cfg.MUTED).next_to(box.frame, UP, buff=0.25).shift(RIGHT * 1.6))
    scene.play(FadeIn(box), FadeIn(names), run_time=0.9)
    side = txt("each: left or right", cfg.FONT["body"], cfg.GOLD).move_to([4.9, 0.4, 0])
    fit_width(side, 4.6)
    scene.play(FadeIn(side, shift=UP * 0.1), run_time=0.6)
    for s in (0, 1, 0, 1):
        scene.play(box.move(0, s), run_time=0.7)
        scene.wait(0.25)
    play_in(scene, t, 1, box.move(2, 1), run_time=0.7)

    # --- 1. doubling: 2, 4, … 16 ----------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.5)
    one = VGroup(*[SplitBox((s,), width=1.6, height=MINI_H, radius=0.11, labels=False) for s in (1, 0)])
    one.arrange(RIGHT, buff=0.3).move_to([-2.4, 1.8, 0], aligned_edge=RIGHT).align_to([-6.6, 0, 0], LEFT)
    two = VGroup(*[SplitBox(a, width=1.6, height=MINI_H, radius=0.11, labels=False)
                   for a in pm.Counting(2).arrangements])
    two.arrange(RIGHT, buff=0.3).move_to([-2.4, 0.2, 0]).align_to([-6.6, 0, 0], LEFT)
    one_name = txt("1 molecule → 2", cfg.FONT["body"], cfg.WHITE).move_to([3.0, 1.8, 0], aligned_edge=LEFT)
    two_name = txt("2 molecules → 4", cfg.FONT["body"], cfg.WHITE).move_to([3.0, 0.2, 0], aligned_edge=LEFT)
    scene.play(LaggedStart(*[FadeIn(b, shift=UP * 0.1) for b in one], lag_ratio=0.4), FadeIn(one_name), run_time=1.0)
    scene.wait(1.0)
    scene.play(LaggedStart(*[FadeIn(b, shift=UP * 0.1) for b in two], lag_ratio=0.3), FadeIn(two_name), run_time=1.4)
    scene.wait(0.8)
    rule = eq([r"2\times2\times2\times2", "=", "16"], cfg.FONT["title"], cfg.WHITE).move_to([0, -1.9, 0])
    paint(rule, {2: cfg.COUNT})
    play_in(scene, t, 2, FadeIn(rule, shift=UP * 0.1), run_time=0.8)

    # --- 2. all sixteen, then sorted by the number on the left ----------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.5)
    boxes = VGroup(*[mini(a) for a in F4.arrangements])
    for k, b in enumerate(boxes):
        b.move_to([-3.9 + 2.6 * (k % 4), 1.5 - 1.05 * (k // 4), 0])
    scene.play(LaggedStart(*[FadeIn(b, scale=0.85) for b in boxes], lag_ratio=0.12), run_time=2.6)
    scene.wait(0.5)
    rows_used = {k: 0 for k in range(F4.n + 1)}
    moves = []
    for b, a in zip(boxes, F4.arrangements):
        left = sum(a)
        moves.append(b.animate.move_to(column_spot(left, rows_used[left])))
        rows_used[left] += 1
    labels = VGroup(*[txt(f"{k} | {F4.n - k}", cfg.FONT["small"], cfg.WHITE).move_to([COLUMN_X[F4.n - k], BASE_Y - 0.72, 0])
                      for k in range(F4.n, -1, -1)])
    caption_ = note("molecules: left | right", cfg.MUTED, cfg.FONT["small"]).move_to([0, BASE_Y - 1.55, 0])
    scene.play(LaggedStart(*moves, lag_ratio=0.05), run_time=3.0)
    play_in(scene, t, 3, FadeIn(labels), FadeIn(caption_), run_time=0.7)

    # --- 3. predict ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    ask = txt("which split has the most?", cfg.FONT["section"], cfg.GOLD).move_to([0, 2.9, 0])
    scene.play(FadeIn(ask, shift=DOWN * 0.1), run_time=0.6)
    countdown(scene, [5.6, 2.0, 0], 3)

    # --- 4. 1, 4, 6, 4, 1 ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(ask), run_time=0.3)
    counts = VGroup()
    for k, ways in F4.splits:
        top = column_spot(k, ways - 1)
        counts.add(txt(str(ways), cfg.FONT["section"], cfg.COUNT).move_to(top + UP * 0.72))
    scene.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.1) for c in counts], lag_ratio=0.45), run_time=3.4)
    column = VGroup(*[b for b, a in zip(boxes, F4.arrangements) if sum(a) == 2])
    frame = glow_frame(column, cfg.GOLD, buff=0.16)
    wins = result_label("the even split wins", cfg.GOLD, cfg.FONT["section"]).move_to([4.3, 2.75, 0])
    scene.play(Create(frame), FadeIn(wins, shift=DOWN * 0.1), run_time=0.9)
    play_in(scene, t, 5, Wait(), run_time=0.2)

    # --- 5. no preference, just more ways ---------------------------------------------------------------------------------------
    beat(scene, t, 5)
    each = lines("each molecule:", "50 % left · 50 % right", size=cfg.FONT["body"], buff=0.15)
    each.move_to([-4.3, 2.6, 0])
    fit_width(each, 5.4)
    scene.play(FadeIn(each, shift=DOWN * 0.1), run_time=0.7)
    scene.wait(2.6)
    more = VGroup(result_label("more ways", cfg.GOLD, cfg.FONT["section"]),
                  result_label("→ more likely", cfg.GOLD, cfg.FONT["section"])).arrange(DOWN, buff=0.32).move_to([4.5, 2.55, 0])
    scene.play(fade_through(wins, more), run_time=0.8)
    finish(scene, t, fill=lambda left: [Indicate(frame, color=cfg.GOLD, scale_factor=1.0)])
