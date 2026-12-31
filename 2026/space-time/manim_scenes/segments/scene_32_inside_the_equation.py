"""Sequence 32 — inside the equation. G_μν = R_μν − ½Rg_μν, then the full
equation R_μν − ½Rg_μν + Λg_μν = (8πG/c⁴)T_μν. Each symbol is lit and named
in turn: g_μν the metric (rulers and clocks); R_μν the Ricci curvature, shown
beside it as a ring of falling particles whose area shrinks (as inside
matter); R one number; Λ the cosmological constant; T_μν energy, momentum and
stress; 8πG/c⁴ the coupling. A chip: no need to calculate, just follow the
chain. A row of boxes lights up left to right: metric g → connection Γ →
Riemann → Ricci and R → Einstein G = T. Then a gold arrow runs back along the
bottom: given matter and starting conditions, find the metric.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene32InsideTheEquation(Scene):
    def construct(self) -> None:
        play_scene(self)


FULL = [r"R_{\mu\nu}", "-", r"\tfrac{1}{2}", "R", r"g_{\mu\nu}", "+", r"\Lambda", r"g_{\mu\nu}", "=", r"{8\pi G", r"\over",
        r"c^4}", r"T_{\mu\nu}"]


def play_scene(scene: Scene) -> None:
    t = start(scene, "32")

    # --- 0. The Einstein tensor, and the full equation ----------------------------------------------------
    tensor = eq([r"G_{\mu\nu}", "=", r"R_{\mu\nu}", "-", r"\tfrac{1}{2}", "R", r"g_{\mu\nu}"], cfg.FONT["hero"])
    paint(tensor, {0: cfg.GEOMETRY}).move_to(UP * 1.2)
    scene.play(Write(tensor), run_time=2.0)
    scene.wait(2.4)
    full = eq(FULL, cfg.FONT["title"])
    fit_width(full, 12.8)
    full.move_to(UP * 2.6)
    scene.play(FadeOut(tensor), run_time=0.5)
    scene.play(Write(full), run_time=2.2)
    play_in(scene, t, 1, Indicate(full, color=cfg.WHITE, scale_factor=1.02), run_time=1.2)

    # --- 1. The metric, and Ricci curvature --------------------------------------------------------------------
    beat(scene, t, 1)
    note_at = DOWN * 0.4

    def name(parts: Sequence[int], colour: str, text: str) -> VGroup:
        tag = txt(text, cfg.FONT["body"], colour).move_to(note_at)
        return tag

    metric = name((4, 7), cfg.GEOMETRY, "g: the metric, our rulers and clocks")
    fit_width(metric, 12.0)
    scene.play(full[4].animate.set_color(cfg.GEOMETRY), full[7].animate.set_color(cfg.GEOMETRY), FadeIn(metric), run_time=0.9)
    scene.wait(3.0)
    ricci = txt("Ricci curvature", cfg.FONT["body"], cfg.SPACETIME).move_to(LEFT * 3.4 + DOWN * 0.4)
    ring_at = RIGHT * 3.2 + DOWN * 1.0
    squeeze = Knob(1.0)
    ring = always_redraw(lambda: VGroup(*[glow_dot(ring_at + 1.3 * squeeze.value * np.array([np.cos(a), np.sin(a), 0]),
                                                   cfg.WHITE, 0.07) for a in np.linspace(0, 2 * PI, 14, endpoint=False)]))
    outline = always_redraw(lambda: DashedVMobject(Circle(radius=1.3 * squeeze.value, stroke_color=cfg.SPACETIME,
                                                          stroke_width=3).move_to(ring_at), num_dashes=30))
    falling = txt("falling particles", cfg.FONT["small"], cfg.MUTED).move_to(ring_at + DOWN * 2.0)
    scene.play(FadeOut(metric), run_time=0.4)
    scene.play(full[0].animate.set_color(cfg.SPACETIME), FadeIn(ricci), run_time=0.6)
    scene.add(ring, outline)
    scene.play(FadeIn(falling), run_time=0.5)
    scene.play(squeeze.to(ring, 0.62, rate_func=smooth), run_time=3.0)
    shrink = txt("the ball shrinks", cfg.FONT["small"], cfg.SPACETIME).next_to(ricci, DOWN, buff=0.3)
    play_in(scene, t, 2, FadeIn(shrink), run_time=0.8)

    # --- 2. R, Λ, T, and the coupling ---------------------------------------------------------------------------
    beat(scene, t, 2)
    ring.clear_updaters()
    outline.clear_updaters()
    scene.play(FadeOut(VGroup(ring, outline, falling, ricci, shrink)), run_time=0.6)
    steps = [((3,), cfg.SPACETIME, "R: one number distilled from Ricci"),
             ((6,), cfg.PURPLE, "Λ: the cosmological constant"),
             ((12,), cfg.MATTER, "T: energy, momentum and stress"),
             ((9, 10, 11), cfg.GOLD, "8πG/c⁴: the coupling")]
    previous = None
    for parts, colour, text in steps:
        tag = txt(text, cfg.FONT["body"], colour).move_to(note_at)
        fit_width(tag, 12.0)
        anims = [full[i].animate.set_color(colour) for i in parts]
        if previous is not None:
            scene.play(FadeOut(previous), run_time=0.4)
        scene.play(*anims, FadeIn(tag), run_time=0.8)
        scene.wait(1.9)
        previous = tag
    play_in(scene, t, 3, Indicate(full[9:12], color=cfg.WHITE, scale_factor=1.06), run_time=1.0)

    # --- 3. Just follow the chain ----------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(previous), run_time=0.4)
    relax = chip("no need to calculate: follow the chain", cfg.WHITE, cfg.FONT["body"]).move_to(note_at)
    fit_width(relax, 12.4)
    play_in(scene, t, 4, FadeIn(relax, shift=UP * 0.15), run_time=0.8)

    # --- 4. The chain: metric → Γ → Riemann → Ricci, R → G = T -----------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(relax), run_time=0.4)
    links = [(r"g_{\mu\nu}", "metric", cfg.GEOMETRY), (r"\Gamma", "connection", cfg.MEASURE),
             (r"R^{\rho}{}_{\sigma\mu\nu}", "Riemann", cfg.SPACETIME), (r"R_{\mu\nu},\ R", "Ricci", cfg.SPACETIME),
             (r"G_{\mu\nu} \propto T_{\mu\nu}", "Einstein", cfg.GOLD)]
    boxes = VGroup()
    for tex, word, colour in links:
        body = VGroup(eq(tex, cfg.FONT["label"], colour), txt(word, cfg.FONT["tiny"], cfg.WHITE)).arrange(DOWN, buff=0.15)
        frame = RoundedRectangle(width=max(2.1, body.width + 0.4), height=1.6, corner_radius=0.14, stroke_color=colour,
                                 stroke_width=3, fill_color=cfg.PANEL, fill_opacity=0.9)
        boxes.add(VGroup(frame, body.move_to(frame)))
    boxes.arrange(RIGHT, buff=0.55)
    fit_width(boxes, 13.4)
    boxes.move_to(DOWN * 0.6)
    arrows = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.06, stroke_color=cfg.MUTED, stroke_width=4, tip_length=0.18)
                      for a, b in zip(boxes[:-1], boxes[1:])])
    scene.play(FadeIn(boxes[0], shift=UP * 0.1), run_time=0.8)
    scene.wait(1.0)
    for arrow, box in zip(arrows, boxes[1:]):
        scene.play(GrowArrow(arrow), FadeIn(box, shift=RIGHT * 0.1), run_time=0.8)
        scene.wait(1.4)
    play_in(scene, t, 5, Indicate(boxes[-1], color=cfg.WHITE, scale_factor=1.05), run_time=1.0)

    # --- 5. Working backwards -----------------------------------------------------------------------------------
    beat(scene, t, 5)
    back = CurvedArrow(boxes[-1].get_bottom() + DOWN * 0.15, boxes[0].get_bottom() + DOWN * 0.15, angle=-PI / 5,
                       stroke_color=cfg.GOLD, stroke_width=5, tip_length=0.24)
    solve = txt("given matter and starting conditions: find the metric", cfg.FONT["small"], cfg.GOLD)
    fit_width(solve, 12.0)
    solve.move_to(DOWN * 3.3)
    scene.play(Create(back), run_time=1.4)
    scene.play(FadeIn(solve, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(boxes[0], color=cfg.WHITE, scale_factor=1.05, run_time=s)])
