"""Scene 18 — From molecules to pipelines. The opening question returns: the
big and the half-size pipe with "why 16× the pressure drop?". Then three
recap cards build one at a time, pairing diagrams with the engineering
takeaways: layers trade momentum, the centre is fastest in laminar flow,
and wall drag sets the pressure drop. The
hand-off: a "theory, this episode" panel with the parabola beside a
"practice, eduX" panel with a schematic flowsheet (pump → pipe →
valve, labelled schematic) and the companion topic, pipe sizing and
pressure-drop calculations in Aspen HYSYS, joined by a gold arrow. Last, the
teaser: a lattice of molecules jiggling next to a hot wall, warming from
blue to coral as heat spreads in, with "Next episode: The Hidden Physics of
Heat Transfer".
"""

from manim_scenes.lesson_flow import *

M = pm.MYSTERY
CARD_Y = (2.05, 0.2, -1.65)


class Scene18Synthesis(Scene):
    def construct(self) -> None:
        play_scene(self)


def card(y: float, icon: Mobject, title: str, detail: Mobject, color: str) -> VGroup:
    frame = RoundedRectangle(width=13.6, height=1.6, corner_radius=0.18, stroke_color=color, stroke_width=2.5,
                             fill_color=cfg.PANEL, fill_opacity=0.85).move_to([0, y, 0])
    icon.move_to([-5.3, y, 0])
    head = txt(title, cfg.FONT["body"], color).move_to([-3.65, y, 0], aligned_edge=LEFT)
    detail.move_to([0, y, 0]).align_to(frame, RIGHT).shift(LEFT * 0.3)
    return VGroup(frame, icon, head, detail)


def layers_icon() -> VGroup:
    top = VecArrow([-1.0, 0.3, 0], [1.0, 0.3, 0], cfg.VEL, width=0.1, tip_len=0.25, glow=False, live=False)
    low = VecArrow([-1.0, -0.3, 0], [0.0, -0.3, 0], cfg.VEL, width=0.1, tip_len=0.25, glow=False, live=False)
    flux = VecArrow([0.6, 0.18, 0], [0.6, -0.4, 0], cfg.FLUX, width=0.08, tip_len=0.2, glow=False, live=False)
    return VGroup(top, low, flux)


def pipe_icon(frac, color: str = cfg.VEL) -> VGroup:
    view = PipeView(ORIGIN, 2.6, 0.5, wall=0.08)
    return VGroup(view.body(), view.profile(frac, 1.2, 0.2, 5, color=color, edge=0.9))


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "18", "From molecules to pipelines")
    holder = VMobject()
    scene.add(holder)

    # --- 0. the question we started with -----------------------------------------------------------------------------------------------
    big, small = PipeView([-1.5, 1.0, 0], 8.0, 0.8), PipeView([-1.5, -1.3, 0], 8.0, 0.4)
    pipes = VGroup(big.body(), small.body())
    scene.play(FadeIn(pipes), run_time=0.8)
    question = VGroup(txt("why", cfg.FONT["section"], cfg.ANCHOR),
                      eq(rf"{fx(M.ratio)}\times", cfg.FONT["hero"], cfg.RESULT),
                      txt("the pressure drop?", cfg.FONT["body"], cfg.ANCHOR)).arrange(DOWN, buff=0.2)
    question.move_to([5.2, 0, 0])
    scene.play(FadeIn(question, shift=LEFT * 0.1), run_time=0.8)
    play_in(scene, t, 1, Indicate(question[1], color=cfg.RESULT), run_time=1.0)

    # --- 1-3. three recap cards -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.6)
    cards = [
        card(CARD_Y[0], layers_icon(), "viscosity",
             txt("Layers trade momentum", cfg.FONT["body"], cfg.WHITE), cfg.VISC),
        card(CARD_Y[1], pipe_icon(parabola), "laminar flow",
             txt("Fastest at the centre", cfg.FONT["body"], cfg.WHITE), cfg.VEL),
        card(CARD_Y[2], pipe_icon(parabola), "pressure drop",
             txt("Wall drag sets the loss", cfg.FONT["body"], cfg.WHITE), cfg.PRESSURE),
    ]
    for k, c in enumerate(cards):
        if k:
            beat(scene, t, k + 1)
        scene.play(FadeIn(c[0]), FadeIn(c[1], shift=RIGHT * 0.2), run_time=0.8)
        scene.play(FadeIn(c[2]), run_time=0.5)
        scene.wait(1.6 if k == 0 else 0.8)
        scene.play(FadeIn(c[3], shift=LEFT * 0.1), run_time=0.7)
        if k < 2:
            play_in(scene, t, k + 2, Wait(), run_time=0.5)
    story = txt("Half the diameter · 16× the pressure drop", cfg.FONT["body"], cfg.RESULT)
    story.move_to([0, -3.25, 0])
    scene.wait(0.6)
    play_in(scene, t, 4, FadeIn(story, scale=1.05), run_time=0.8)

    # --- 4. pipe sizing with eduX
    beat(scene, t, 4)
    clear(scene, run_time=0.6)
    theory = VGroup(txt("theory", cfg.FONT["section"], cfg.VEL), txt("this episode", cfg.FONT["small"], cfg.MUTED),
                    pipe_icon(parabola).scale(1.6)).arrange(DOWN, buff=0.3).move_to([-4.3, 0.6, 0])
    blocks = VGroup(pump([0, 0, 0], 0.4), Rectangle(width=1.6, height=0.32, stroke_color=cfg.WALL, stroke_width=3,
                                                    fill_color=cfg.LIQUID_FILL, fill_opacity=0.6),
                    VGroup(Triangle(fill_color=cfg.WALL, fill_opacity=1, stroke_width=0).scale(0.22).rotate(-PI / 2),
                           Triangle(fill_color=cfg.WALL, fill_opacity=1, stroke_width=0).scale(0.22).rotate(PI / 2))
                    .arrange(RIGHT, buff=0)).arrange(RIGHT, buff=0.2)
    blocks[0][3].set_opacity(0)
    blocks.scale(1.5)
    sheet_note = txt("schematic flowsheet", cfg.FONT["tiny"], cfg.MUTED).next_to(blocks, DOWN, buff=0.2)
    practice = VGroup(txt(cfg.PARTNER, cfg.FONT["section"], cfg.ANCHOR), txt("@eduXinsight", cfg.FONT["small"], cfg.WHITE),
                      VGroup(blocks, sheet_note)).arrange(DOWN, buff=0.3).move_to([4.0, 0.6, 0])
    link = VecArrow([-1.8, 0.6, 0], [1.4, 0.6, 0], cfg.RESULT, width=0.12, live=False)
    topic = VGroup(txt("pipe sizing and pressure-drop calculations", cfg.FONT["body"], cfg.WHITE),
                   txt("in Aspen HYSYS", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.12).move_to([0, -2.4, 0])
    scene.play(FadeIn(theory, shift=RIGHT * 0.2), run_time=0.8)
    scene.play(FadeIn(link, shift=RIGHT * 0.3), run_time=0.6)
    scene.play(FadeIn(practice, shift=LEFT * 0.2), run_time=0.8)
    scene.wait(0.8)
    play_in(scene, t, 5, FadeIn(topic, shift=UP * 0.1), run_time=0.8)

    # --- 5. next: heat transfer ----------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.6)
    clock, warmth = Knob(0.0), Knob(0.0)
    drive(holder, clock, 1.0)
    rng = np.random.default_rng(cfg.SEED + 18)
    cols, rows_ = 11, 6
    base = np.array([[-5.4 + 0.95 * i, -1.9 + 0.75 * j] for j in range(rows_) for i in range(cols)])
    ph = rng.uniform(0, TAU, (len(base), 2))
    wall = Rectangle(width=0.4, height=4.6, stroke_width=0, fill_color=cfg.HEAT, fill_opacity=0.9).move_to([-6.3, 0.0, 0])
    wall_tag = txt("hot wall", cfg.FONT["small"], cfg.HEAT).next_to(wall, UP, buff=0.15)

    def lattice():
        tt, w = clock(), warmth()
        g = VGroup()
        for k, (x, y) in enumerate(base):
            depth = (x + 5.4) / (0.95 * (cols - 1))
            heat = float(np.clip(w * 1.6 - depth, 0, 1))
            amp = 0.05 + 0.1 * heat
            p = np.array([x + amp * np.sin(9 * tt + ph[k, 0]), y + amp * np.sin(8 * tt + ph[k, 1]), 0])
            g.add(Dot(p, radius=0.11, color=mu.mix(cfg.BLUE, cfg.HEAT, heat)))
        return g
    swarm = live(VGroup(), lattice)
    scene.play(FadeIn(wall), FadeIn(wall_tag), run_time=0.6)
    scene.add(swarm)
    carry = txt("the same jiggling carries heat", cfg.FONT["body"], cfg.WHITE).move_to([0.4, -3.0, 0])
    scene.play(warmth.to(holder, 0.45, rate_func=linear), run_time=4.0)
    scene.play(FadeIn(carry, shift=UP * 0.1), warmth.to(holder, 0.7, rate_func=linear), run_time=2.0)
    scene.play(warmth.to(holder, 1.0, rate_func=linear), run_time=4.0)
    teaser = VGroup(txt("Next episode", cfg.FONT["body"], cfg.MUTED),
                    txt("The Hidden Physics of Heat Transfer", cfg.FONT["section"], cfg.HEAT)).arrange(DOWN, buff=0.3)
    teaser.move_to([0.6, 3.2, 0])
    fit_width(teaser, 12.0)
    scene.play(FadeIn(teaser[0], shift=DOWN * 0.1), run_time=0.6)
    scene.wait(0.6)
    scene.play(FadeIn(teaser[1], shift=DOWN * 0.1), run_time=0.9)
    finish(scene, t, fill=lambda s_: [Indicate(teaser[1], color=cfg.HEAT, scale_factor=1.04)])
