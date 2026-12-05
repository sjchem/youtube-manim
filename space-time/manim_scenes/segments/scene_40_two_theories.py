"""Sequence 40 — two great theories. A timeline of tests (1915, 1919, 1959,
2015) lights up node by node, then "the final word?". Two pillars: general
relativity (a cyan grid bent by a mass, schematic) and quantum theory (a
violet wave packet of probability spread over a fixed, flat grey grid). Both
get green checks; a dashed bridge between them carries a gold question mark:
one tested theory? A single particle in a superposition of two places, two
translucent copies, with ½√2(|here⟩ + |there⟩). Then the problem: matter
shapes geometry, so two grids, each bent around one copy, are overlaid
half-transparent below the state, with a clear gap: which geometry? A superposition of spacetimes?
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene40TwoTheories(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "40")

    # --- 0. A century of tests --------------------------------------------------------------------------------
    H = pm.HISTORY
    years = [H["general_relativity"], H["eclipse"], H["pound_rebka"], H["ligo"]]
    line = Line(LEFT * 5.6, RIGHT * 5.6, stroke_color=cfg.MUTED, stroke_width=3).move_to(UP * 0.4)
    span = years[-1] - years[0]
    nodes = VGroup(*[VGroup(Dot(line.point_from_proportion((y - years[0]) / span), radius=0.12, color=cfg.GREEN),
                            txt(str(y), cfg.FONT["small"], cfg.WHITE).next_to(line.point_from_proportion((y - years[0]) / span),
                                                                              UP if k % 2 else DOWN, buff=0.3))
                     for k, y in enumerate(years)])
    scene.play(Create(line), run_time=0.8)
    scene.play(LaggedStart(*[FadeIn(n, scale=1.3) for n in nodes], lag_ratio=0.35), run_time=2.4)
    final = txt("the final word?", cfg.FONT["section"], cfg.GOLD).move_to(DOWN * 2.0)
    play_in(scene, t, 1, FadeIn(final, shift=UP * 0.15), run_time=0.9)

    # --- 1. Two foundations -----------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(VGroup(line, nodes, final)), run_time=0.6)
    left_c, right_c = LEFT * 3.6 + DOWN * 0.1, RIGHT * 3.6 + DOWN * 0.1
    bent = warped_grid(lambda: [(left_c, 1.2)], centre=left_c, width=5.2, height=3.8, lines=13, strength=0.9, reach=1.2)
    bent.clear_updaters()
    flat = warped_grid(lambda: [], centre=right_c, width=5.2, height=3.8, lines=13, color=cfg.MUTED, opacity=0.5)
    flat.clear_updaters()
    mass = glow_dot(left_c, cfg.MATTER, 0.2)
    xs = np.linspace(-2.4, 2.4, 160)
    packet = VMobject(stroke_color=cfg.PURPLE, stroke_width=5).set_points_smoothly(
        [right_c + np.array([x, 1.1 * np.exp(-x * x / 0.9) * np.cos(7 * x), 0]) for x in xs])
    cloud = VMobject(stroke_width=0, fill_color=cfg.PURPLE, fill_opacity=0.25).set_points_as_corners(
        [right_c + np.array([x, 1.1 * np.exp(-x * x / 0.9), 0]) for x in xs]
        + [right_c + np.array([x, -1.1 * np.exp(-x * x / 0.9), 0]) for x in xs[::-1]])
    heads = VGroup(txt("general relativity", cfg.FONT["body"], cfg.GEOMETRY).move_to(left_c + UP * 2.6),
                   txt("quantum theory", cfg.FONT["body"], cfg.PURPLE).move_to(right_c + UP * 2.6))
    subs = VGroup(txt("geometry bends and evolves", cfg.FONT["small"], cfg.WHITE).move_to(left_c + DOWN * 2.45),
                  txt("on a fixed stage", cfg.FONT["small"], cfg.WHITE).move_to(right_c + DOWN * 2.45))
    sketch = txt("schematic", cfg.FONT["tiny"], cfg.MUTED).move_to(DOWN * 3.3)
    scene.play(FadeIn(bent), FadeIn(mass), FadeIn(heads[0]), run_time=1.0)
    scene.play(FadeIn(subs[0]), run_time=0.6)
    scene.wait(3.0)
    scene.play(FadeIn(flat), FadeIn(cloud), Create(packet), FadeIn(heads[1]), FadeIn(sketch), run_time=1.4)
    play_in(scene, t, 2, FadeIn(subs[1]), run_time=0.6)

    # --- 2. Both work; joining them is hard -------------------------------------------------------------------
    beat(scene, t, 2)
    checks = VGroup(check_mark(0.4).next_to(heads[0], RIGHT, buff=0.25), check_mark(0.4).next_to(heads[1], RIGHT, buff=0.25))
    scene.play(Create(checks[0]), Create(checks[1]), run_time=0.8)
    scene.wait(1.6)
    bridge = DashedLine(left_c + RIGHT * 2.7 + UP * 0.4, right_c + LEFT * 2.7 + UP * 0.4, stroke_color=cfg.GOLD,
                        stroke_width=5, dash_length=0.15)
    mark = txt("?", cfg.FONT["hero"], cfg.GOLD).next_to(bridge, DOWN, buff=0.15)
    scene.play(Create(bridge), FadeIn(mark, scale=1.3), run_time=1.0)
    play_in(scene, t, 3, Indicate(mark, color=cfg.WHITE, scale_factor=1.2), run_time=1.2)

    # --- 3. One particle, two places ----------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(bent, flat, mass, packet, cloud, heads, subs, sketch, checks, bridge, mark)), run_time=0.7)
    here, there = LEFT * 2.4 + DOWN * 0.4, RIGHT * 2.4 + DOWN * 0.4
    copies = VGroup(glow_dot(here, cfg.MATTER, 0.28), glow_dot(there, cfg.MATTER, 0.28)).set_opacity(0.6)
    state = eq(r"\tfrac{1}{\sqrt{2}}\big(|\text{here}\rangle + |\text{there}\rangle\big)", cfg.FONT["title"], cfg.PURPLE)
    state.move_to(UP * 3.15)
    fit_width(state, 10.0)
    scene.play(FadeIn(copies, scale=1.3), run_time=1.0)
    scene.play(Write(state), run_time=1.6)
    play_in(scene, t, 4, Indicate(copies, color=cfg.WHITE, scale_factor=1.15), run_time=1.2)

    # --- 4. Which geometry? ------------------------------------------------------------------------------------
    beat(scene, t, 4)
    g1 = warped_grid(lambda: [(here, 1.0)], width=11.0, height=4.8, lines=17, strength=0.8, reach=1.4,
                     color=cfg.GEOMETRY, opacity=0.34, centre=DOWN * 0.4)
    g2 = warped_grid(lambda: [(there, 1.0)], width=11.0, height=4.8, lines=17, strength=0.8, reach=1.4,
                     color=cfg.PURPLE, opacity=0.34, centre=DOWN * 0.4)
    g1.clear_updaters()
    g2.clear_updaters()
    scene.play(FadeIn(g1), run_time=1.0)
    scene.play(FadeIn(g2), run_time=1.0)
    scene.bring_to_front(copies)
    which = chip("which geometry?", cfg.WHITE, cfg.FONT["body"])
    superposed = chip("a superposition of spacetimes?", cfg.PURPLE, cfg.FONT["small"])
    VGroup(which, superposed).arrange(RIGHT, buff=0.9).move_to(DOWN * 3.3)
    scene.play(FadeIn(which, shift=UP * 0.15), run_time=0.7)
    scene.wait(1.4)
    scene.play(FadeIn(superposed, shift=UP * 0.15), run_time=0.7)
    finish(scene, t, fill=lambda s: [Indicate(copies, color=cfg.WHITE, scale_factor=1.1, run_time=s)])
