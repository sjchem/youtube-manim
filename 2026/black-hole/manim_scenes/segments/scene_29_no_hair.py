"""Scene 29 — black holes have no hair. Two identical lensed black holes side
by side. Golden books stream into the left one and grey rocks into the right,
spiralling in and vanishing. Both settle: beneath each, the same three glowing
dials — M, J, Q — at identical settings, joined by a green equals sign. "M, J, Q"
is written large: three numbers describe a settled black hole. Faint ghosts of
the books fade from the left hole's side and a teal question mark remains:
where did the information go?
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene29NoHair(Scene):
    def construct(self) -> None:
        play_scene(self)


def dial(symbol: str, value: float, color: str) -> VGroup:
    ring = Circle(radius=0.55, stroke_color=color, stroke_width=5, fill_color=cfg.PANEL, fill_opacity=0.9)
    a = PI / 2 - value * 2 * PI
    needle = Line(ORIGIN, 0.42 * np.array([np.cos(a), np.sin(a), 0]), stroke_color=cfg.WHITE, stroke_width=5)
    label = eq(symbol, cfg.FONT["section"], color).next_to(ring, DOWN, buff=0.18)
    return VGroup(ring, needle, label)


def play_scene(scene: Scene) -> None:
    t = start(scene, "29")

    # --- 0. Two identical black holes -----------------------------------------------------------------------
    left, _ = hero(scene, LEFT * 3.8 + UP * 0.8, zoom=0.27, inclination=1.36, stars=False)
    right, _ = hero(scene, RIGHT * 3.8 + UP * 0.8, zoom=0.27, inclination=1.36, stars=False)
    play_in(scene, t, 1, left.tween("presence", 1.0), right.tween("presence", 1.0), run_time=1.6)

    # --- 1. A library, and the same mass of rock -------------------------------------------------------------
    beat(scene, t, 1)
    lib = txt("a library", cfg.FONT["body"], cfg.GOLD).move_to(LEFT * 3.8 + DOWN * 2.0)
    rocks = txt("the same mass of rock", cfg.FONT["body"], cfg.GRAY).move_to(RIGHT * 3.8 + DOWN * 2.0)
    scene.play(FadeIn(lib), run_time=0.5)
    for k in range(5):
        book = book_icon(0.7).move_to(LEFT * 3.8 + UP * 3.6 + RIGHT * (k - 2) * 0.7)
        scene.add(book)
        scene.play(book.animate(rate_func=rush_into).move_to(left.centre()).scale(0.05).rotate(2.0).set_opacity(0), run_time=0.7)
        scene.remove(book)
    scene.play(FadeIn(rocks), run_time=0.5)
    for k in range(5):
        rock = rock_icon(0.6, seed=k).move_to(RIGHT * 3.8 + UP * 3.6 + RIGHT * (k - 2) * 0.7)
        scene.add(rock)
        scene.play(rock.animate(rate_func=rush_into).move_to(right.centre()).scale(0.05).rotate(2.0).set_opacity(0), run_time=0.5)
        scene.remove(rock)
    play_in(scene, t, 2, Wait(0.1), run_time=0.1)

    # --- 2. The same mass, spin and charge ---------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(lib), FadeOut(rocks), run_time=0.4)
    dials = VGroup()
    for x in (-3.8, 3.8):
        row = VGroup(dial("M", 0.62, cfg.ENERGY), dial("J", 0.35, cfg.CYAN), dial("Q", 0.0, cfg.GOLD)).arrange(RIGHT, buff=0.55)
        dials.add(row.move_to([x, -1.9, 0]))
    play_in(scene, t, 3, LaggedStart(*[FadeIn(r, shift=UP * 0.15) for r in dials], lag_ratio=0.4), run_time=1.4)

    # --- 3. Identical outside: M, J, Q ---------------------------------------------------------------------------
    beat(scene, t, 3)
    same = eq("=", 110, cfg.GREEN).move_to(UP * 0.8)
    scene.play(FadeIn(same, scale=1.3), run_time=0.8)
    scene.wait(4.0)
    three = chip("M · J · Q", cfg.WHITE, cfg.FONT["section"]).move_to(UP * 3.2)
    play_in(scene, t, 4, FadeIn(three, shift=DOWN * 0.15), run_time=0.8)

    # --- 4. No hair: where did it go? ---------------------------------------------------------------------------
    beat(scene, t, 4)
    ghosts = VGroup(*[book_icon(0.6).move_to(left.centre() + 1.4 * np.array([np.cos(a), np.sin(a), 0])).set_opacity(0.6)
                      for a in np.linspace(0.3, 2 * np.pi + 0.3, 5, endpoint=False)])
    hair = chip("no hair", cfg.HORIZON, cfg.FONT["section"]).move_to(UP * 3.2)
    scene.play(fade_through(three, hair), FadeIn(ghosts), run_time=1.0)
    scene.play(*[g.animate.scale(0.4).set_opacity(0).move_to(left.centre()) for g in ghosts], run_time=2.6)
    where = txt("?", 110, cfg.INFO).move_to(LEFT * 0.0 + DOWN * 0.6 + LEFT * 0.0)
    scene.play(same.animate.shift(UP * 0.5), FadeIn(where.shift(DOWN * 0.6), scale=1.3), run_time=0.8)
    finish(scene, t, fill=lambda s: [left.tween("inclination", 1.2, run_time=s), right.tween("inclination", 1.2, run_time=s)])
