"""Sequence 15 — symmetric laws, lopsided worlds. A hot magnet: a panel of
little cyan atomic magnets jittering at random angles, with a red heat glow:
"hot: every which way". It cools: the glow fades and the arrows line up,
nucleating from one spot and spreading, until the whole piece points one way:
"cool: one direction". A second magnet cools beside it and settles a different
way: nothing in the laws decides, only "lowest energy". The Higgs version: a gold
"electroweak laws: symmetric ✓" and a violet "Higgs lowest-energy state: not
symmetric". A gold ring of equal choices with one violet ball resting on it:
"the equations keep the symmetry; the vacuum hides it". Last, a hint of the
landscape: a violet energy curve with a hump draws itself.
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene15Magnet(Scene):
    def construct(self) -> None:
        play_scene(self)


def magnet(at, rows: int, cols: int, seed: int, spacing: float = 0.62) -> SimpleNamespace:
    field = spin_field(rows, cols, at=at, spacing=spacing, seed=seed, length=0.74 * spacing)
    w, h = cols * spacing + 0.3, rows * spacing + 0.3
    frame = RoundedRectangle(width=w, height=h, corner_radius=0.18, stroke_color=cfg.STEEL, stroke_width=4,
                             fill_color=cfg.PANEL, fill_opacity=0.6).move_to(at)
    heat = Knob(1.0)
    glow = RoundedRectangle(width=w + 0.3, height=h + 0.3, corner_radius=0.3, stroke_color=cfg.RED, stroke_width=14,
                            stroke_opacity=0.35, fill_opacity=0).move_to(at)
    glow.add_updater(lambda m: m.set_stroke(opacity=0.4 * heat.value))
    field.frame, field.glow, field.heat = frame, glow, heat
    return field


def play_scene(scene: Scene) -> None:
    t = start(scene, "15")

    # --- 0. A hot magnet ---------------------------------------------------------------------------------------------------------
    hot = magnet(LEFT * 0.0 + DOWN * 0.3, 6, 11, seed=21)
    hot_tag = chip("hot: every which way", cfg.RED, cfg.FONT["label"]).move_to(UP * 3.1)
    scene.play(FadeIn(hot.frame), run_time=0.6)
    scene.add(hot.glow, hot.arrows)
    play_in(scene, t, 1, FadeIn(hot_tag, shift=DOWN * 0.1), run_time=0.8)

    # --- 1. It cools and lines up ------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    cool_tag = chip("cool: one direction", cfg.LEPTON, cfg.FONT["label"]).move_to(UP * 3.1)
    scene.play(hot.heat.to(hot.glow, 0.0), hot.order.to(hot.arrows, 1.0, rate_func=linear), run_time=5.0)
    play_in(scene, t, 2, fade_through(hot_tag, cool_tag), run_time=0.9)
    scene.remove(hot_tag)

    # --- 2. Which way? Nothing in the laws decides --------------------------------------------------------------------------------
    beat(scene, t, 2)
    hot.arrows.clear_updaters()
    hot.glow.clear_updaters()
    left = VGroup(hot.frame, hot.glow, hot.arrows)
    scene.play(left.animate.scale(0.6).move_to(LEFT * 3.6 + DOWN * 0.3), FadeOut(cool_tag), run_time=1.0)
    other = magnet(RIGHT * 3.6 + DOWN * 0.3, 6, 11, seed=58, spacing=0.372)
    scene.play(FadeIn(other.frame), run_time=0.5)
    scene.add(other.glow, other.arrows)
    which = txt("which way? the laws do not say", cfg.FONT["label"], cfg.WHITE).move_to(UP * 2.6)
    scene.play(FadeIn(which), other.heat.to(other.glow, 0.0), other.order.to(other.arrows, 1.0, rate_func=linear),
               run_time=4.0)
    lowest = chip("each settles into its lowest energy", cfg.LEPTON, cfg.FONT["label"]).move_to(DOWN * 2.9)
    play_in(scene, t, 3, FadeIn(lowest, shift=UP * 0.1), run_time=0.8)

    # --- 3. The Higgs field: symmetric laws, lopsided lowest state ------------------------------------------------------------------
    beat(scene, t, 3)
    other.arrows.clear_updaters()
    other.glow.clear_updaters()
    scene.play(FadeOut(VGroup(left, other.frame, other.glow, other.arrows, which, lowest)), run_time=0.7)
    laws = VGroup(txt("electroweak laws: symmetric", cfg.FONT["body"], cfg.GOLD), check_mark(0.3)).arrange(RIGHT, buff=0.3)
    state = VGroup(txt("Higgs lowest-energy state: not", cfg.FONT["body"], cfg.HIGGS), cross_mark(0.3)).arrange(RIGHT, buff=0.3)
    VGroup(laws, state).arrange(DOWN, buff=0.7, aligned_edge=LEFT).move_to(UP * 0.4)
    for row in (laws, state):
        fit_width(row, 13.6)
    scene.play(FadeIn(laws, shift=UP * 0.1), run_time=0.8)
    cue(scene, t, beat_time(scene, 3) + 4.4)
    play_in(scene, t, 4, FadeIn(state, shift=UP * 0.1), run_time=0.8)

    # --- 4. The equations keep it; the vacuum hides it -----------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(laws, state)), run_time=0.6)
    ring = Circle(radius=1.6, stroke_color=cfg.GOLD, stroke_width=5).move_to(DOWN * 0.4)
    seats = VGroup(*[Dot(ring.point_at_angle(a), radius=0.07, color=cfg.GOLD) for a in np.linspace(0, 2 * PI, 16, endpoint=False)])
    pick = 2 * PI * 0.37
    ball = bead(ring.point_at_angle(pick), cfg.HIGGS, 0.22, glow=0.8)
    keep = txt("the equations keep the symmetry", cfg.FONT["label"], cfg.GOLD).move_to(UP * 2.6)
    hide_ = txt("the vacuum hides it", cfg.FONT["label"], cfg.HIGGS).move_to(DOWN * 2.9)
    scene.play(Create(ring), FadeIn(seats), FadeIn(keep), run_time=1.2)
    scene.play(FadeIn(ball, scale=1.4), run_time=0.7)
    play_in(scene, t, 5, FadeIn(hide_, shift=UP * 0.1), run_time=0.8)

    # --- 5. Toward the energy landscape -------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(ring, seats, ball, keep, hide_)), run_time=0.6)
    axes = plot_axes((-1.6, 1.6, 1), (-1.2, 1.6, 1), x_length=8.0, y_length=3.8, at=DOWN * 0.6, x_label=r"\text{field}",
                     y_label=r"\text{energy}", label_size=cfg.FONT["small"])
    curve = landscape_curve(axes, lambda x: float(pm.landscape(x, 1.0)), -1.55, 1.55)
    title = txt("the energy landscape", cfg.FONT["section"], cfg.HIGGS).move_to(UP * 2.8)
    scene.play(FadeIn(axes), FadeIn(title, shift=DOWN * 0.1), run_time=0.8)
    scene.play(Create(curve), run_time=1.8)
    perched = bead(axes.c2p(0, 0) + UP * 0.2, cfg.HIGGS, 0.18, glow=0.7)
    scene.play(FadeIn(perched, shift=DOWN * 0.3), run_time=0.6)
    finish(scene, t, fill=lambda s: [Wiggle(perched, scale_value=1.15, rotation_angle=0.04 * TAU, n_wiggles=4)])
