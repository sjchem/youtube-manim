"""Sequence 30 — a conversation between matter and geometry. The rubber-sheet
picture once more (a sheet sagging down into an extra dimension, side view)
gets a red cross: not pushed into another dimension. Two panels: contents
(coral lumps of matter) and geometry (a cyan grid whose lines bend toward
the lumps, schematic), joined by a gold link marked "law". The lumps move
and the grid follows them live. A loop of two arrows: matter moves →
geometry evolves → guides matter. Three vignettes: a collapsing star, two
black holes spiralling together (computed inspiral law), galaxies spreading
apart. A source flashes and a gold ring spreads outward at c: news travels at
light speed, not instantly. Einstein's portrait and a gold chip: November 1915.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene30Conversation(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "30")

    # --- 0. Not pushed into another dimension ---------------------------------------------------------------
    xs = np.linspace(-5.0, 5.0, 120)
    sag = VMobject(stroke_color=cfg.GEOMETRY, stroke_width=5).set_points_smoothly(
        [np.array([x, 0.4 - 1.8 * np.exp(-x * x / 2.2), 0]) for x in xs])
    ball = Circle(radius=0.45, stroke_width=0, fill_color=cfg.MATTER, fill_opacity=1).move_to(UP * (0.4 - 1.8 + 0.45))
    down = Arrow(UP * 2.6, UP * 1.0, buff=0, stroke_color=cfg.MUTED, stroke_width=5)
    sheet_tag = txt("pushed into another dimension?", cfg.FONT["body"], cfg.WHITE).move_to(UP * 3.0)
    scene.play(Create(sag), FadeIn(ball), FadeIn(sheet_tag), run_time=1.4)
    scene.play(GrowArrow(down), run_time=0.6)
    scene.wait(1.6)
    cross = cross_mark(1.6).move_to(DOWN * 0.4)
    play_in(scene, t, 1, Create(cross), run_time=0.8)

    # --- 1. Contents and geometry, tied by a law ---------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(VGroup(sag, ball, down, sheet_tag, cross)), run_time=0.6)
    left_c, right_c = LEFT * 3.6 + DOWN * 0.3, RIGHT * 3.6 + DOWN * 0.3
    frames = VGroup(panel(5.6, 4.4).move_to(left_c), panel(5.6, 4.4).move_to(right_c))
    titles = VGroup(txt("contents", cfg.FONT["body"], cfg.MATTER).next_to(frames[0], UP, buff=0.25),
                    txt("geometry", cfg.FONT["body"], cfg.GEOMETRY).next_to(frames[1], UP, buff=0.25))
    spots = [Knob(-1.2), Knob(0.6), Knob(1.3)]
    heights = [Knob(0.5), Knob(-0.7), Knob(0.9)]
    weights = (1.0, 0.7, 0.5)
    lumps = always_redraw(lambda: VGroup(*[glow_dot(left_c + np.array([x.value, y.value, 0]), cfg.MATTER, 0.1 + 0.12 * w)
                                           for x, y, w in zip(spots, heights, weights)]))
    grid = warped_grid(lambda: [(right_c + np.array([x.value, y.value, 0]), w) for x, y, w in zip(spots, heights, weights)],
                       centre=right_c, width=5.0, height=3.8, lines=15, strength=0.9, reach=1.1)
    sketch = txt("schematic", cfg.FONT["tiny"], cfg.MUTED).next_to(frames[1], DOWN, buff=0.15)
    link = DoubleArrow(frames[0].get_right() + RIGHT * 0.05, frames[1].get_left() + LEFT * 0.05, buff=0,
                       stroke_color=cfg.GOLD, stroke_width=6, tip_length=0.2)
    law = txt("law", cfg.FONT["small"], cfg.GOLD).next_to(link, UP, buff=0.15)
    scene.play(FadeIn(frames), FadeIn(titles), run_time=0.8)
    scene.add(lumps, grid)
    scene.play(FadeIn(sketch), run_time=0.6)
    scene.play(GrowFromCenter(link), FadeIn(law), run_time=0.9)
    play_in(scene, t, 2, Indicate(law, color=cfg.WHITE, scale_factor=1.2), run_time=1.0)

    # --- 2. Rearrange the contents: the geometry changes ------------------------------------------------------
    beat(scene, t, 2)
    scene.play(spots[0].to(lumps, 1.4), heights[0].to(lumps, -1.0), spots[2].to(lumps, -1.5), heights[2].to(lumps, -0.4),
               run_time=2.6)
    play_in(scene, t, 3, spots[1].to(lumps, -0.2), heights[1].to(lumps, 1.1), run_time=2.0)

    # --- 3. A continuous conversation ------------------------------------------------------------------------
    beat(scene, t, 3)
    lumps.clear_updaters()
    grid.clear_updaters()
    scene.play(FadeOut(VGroup(frames, lumps, grid, sketch, link, law)), titles.animate.shift(DOWN * 0.6), run_time=0.8)
    top = CurvedArrow(titles[0].get_top() + UP * 0.25, titles[1].get_top() + UP * 0.25, angle=-PI / 2.4,
                      stroke_color=cfg.MATTER, stroke_width=5, tip_length=0.22)
    bottom = CurvedArrow(titles[1].get_bottom() + DOWN * 0.25, titles[0].get_bottom() + DOWN * 0.25, angle=-PI / 2.4,
                         stroke_color=cfg.GEOMETRY, stroke_width=5, tip_length=0.22)
    moves = txt("matter moves", cfg.FONT["small"], cfg.MATTER).next_to(top, UP, buff=0.15)
    evolves = txt("geometry guides matter", cfg.FONT["small"], cfg.GEOMETRY).next_to(bottom, DOWN, buff=0.15)
    scene.play(Create(top), FadeIn(moves), run_time=1.2)
    scene.wait(1.0)
    scene.play(Create(bottom), FadeIn(evolves), run_time=1.2)
    conversation = txt("a continuous conversation", cfg.FONT["body"], cfg.GOLD).move_to(DOWN * 2.9)
    scene.play(FadeIn(conversation), run_time=0.8)
    play_in(scene, t, 4, Indicate(VGroup(top, bottom), color=cfg.WHITE, scale_factor=1.02), run_time=1.2)

    # --- 4. Collapse, inspiral, expansion ----------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(top, bottom, moves, evolves, conversation, titles)), run_time=0.6)
    centres = [LEFT * 4.6 + DOWN * 0.2, DOWN * 0.2, RIGHT * 4.6 + DOWN * 0.2]
    clock = Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    drive(motor, clock, 1.0)
    star = always_redraw(lambda: star_disc(centres[0], max(0.3, 1.4 * (1 - 0.8 * min(clock.value / 5.0, 1)) ** 1.5),
                                           glow=0.7))
    pair = Inspiral(merge_at=7.5, a0=2.0, omega0=1.2)

    def binary():
        a = pair.separation(clock.value) / 2
        ph = float(pair.phase(clock.value))
        d = np.array([np.cos(ph), np.sin(ph), 0])
        if a <= 0:
            return VGroup(Circle(radius=0.55, stroke_color=cfg.HORIZON, stroke_width=3, fill_color=cfg.VOID,
                                 fill_opacity=1).move_to(centres[1]))
        return VGroup(*[Circle(radius=0.4, stroke_color=cfg.HORIZON, stroke_width=3, fill_color=cfg.VOID,
                               fill_opacity=1).move_to(centres[1] + s * a * d) for s in (-1, 1)])

    holes = always_redraw(binary)
    rng = np.random.default_rng(12)
    seeds = rng.uniform(-0.75, 0.75, (22, 2))
    galaxies = always_redraw(lambda: VGroup(*[glow_dot(centres[2] + (1 + 0.12 * clock.value) * np.array([x, y, 0]),
                                                       cfg.LIGHT, 0.08) for x, y in seeds]))
    labels = VGroup(*[txt(s, cfg.FONT["small"], cfg.WHITE).move_to(c + DOWN * 2.2)
                      for s, c in zip(("a star collapses", "black holes merge", "the universe expands"), centres)])
    scene.add(star, holes, galaxies)
    scene.play(FadeIn(labels), run_time=0.8)
    scene.wait(5.4)
    answers = txt("matter moves; the geometry answers", cfg.FONT["body"], cfg.GOLD).move_to(UP * 2.8)
    play_in(scene, t, 5, FadeIn(answers, shift=UP * 0.15), run_time=0.8)

    # --- 5. News spreads at the speed of light --------------------------------------------------------------------
    beat(scene, t, 5)
    for mob in (star, holes, galaxies):
        mob.clear_updaters()
    motor.clear_updaters()
    scene.play(FadeOut(VGroup(star, holes, galaxies, labels, answers)), run_time=0.6)
    source = glow_dot(LEFT * 3.0, cfg.WHITE, 0.16)
    radius = Knob(0.05)
    ring = always_redraw(lambda: Circle(radius=radius.value, stroke_color=cfg.LIGHT, stroke_width=6,
                                        stroke_opacity=max(0.0, 1 - radius.value / 6.5)).move_to(source))
    at_c = txt("spreads at the speed of light", cfg.FONT["body"], cfg.LIGHT).move_to(RIGHT * 3.2 + UP * 2.8)
    scene.play(FadeIn(source, scale=2.0), run_time=0.5)
    scene.add(ring)
    scene.play(radius.to(ring, 6.0, rate_func=linear), FadeIn(at_c), run_time=3.2)
    not_now = txt("not instantly", cfg.FONT["small"], cfg.MUTED).next_to(at_c, DOWN, buff=0.25)
    play_in(scene, t, 6, FadeIn(not_now), run_time=0.6)

    # --- 6. November 1915 -------------------------------------------------------------------------------------
    beat(scene, t, 6)
    ring.clear_updaters()
    scene.play(FadeOut(VGroup(source, ring, at_c, not_now)), run_time=0.6)
    einstein = portrait("einstein", "Albert Einstein", pm.HISTORY["general_relativity"], height=3.6).move_to(LEFT * 3.0)
    month = chip(f"November {pm.HISTORY['general_relativity']}", cfg.GOLD, cfg.FONT["section"]).move_to(RIGHT * 3.0 + UP * 0.6)
    struggle = txt("after years of struggle", cfg.FONT["small"], cfg.MUTED).next_to(month, DOWN, buff=0.35)
    scene.play(FadeIn(einstein, shift=RIGHT * 0.2), run_time=1.0)
    scene.play(FadeIn(month, scale=1.05), FadeIn(struggle), run_time=1.0)
    finish(scene, t, fill=lambda s: [Indicate(month, color=cfg.WHITE, scale_factor=1.03, run_time=s)])
