"""Sequence 01 — is empty space empty? A faint starfield drifts while a thin
cyan reticle closes in on an empty patch of sky. Out of that emptiness the
film's hero fades up: a live violet wireframe sheet (the Higgs field drawn as a
value over a patch of space), floating above a dashed grey "zero" plane and
breathing with a slow swell, labelled as an invisible field. The sheet gives
way to the Large Hadron Collider: a lit 27 km ring under a ground grid, with
coral and rose proton bunches counter-rotating, and a collision flash at
ATLAS. A gold "2012" appears while a fresh sheet is struck and a ripple runs
across it. The twist: a person beside a bar of their mass, a tall rose block
with only a thin violet sliver marked "from the Higgs field". Three questions
replace one another over a dim sheet; the title card closes the sequence over it.
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene01EmptySpace(Scene):
    def construct(self) -> None:
        play_scene(self)


def burst(centre, count: int = 18, seed: int = 1, reach: float = 1.4, colors=(cfg.GOLD, cfg.MEASURE, cfg.WHITE)) -> VGroup:
    """Spray of short streaks from a collision point (decorative)."""
    rng = np.random.default_rng(cfg.SEED + seed)
    centre = np.asarray(centre, dtype=float)
    g = VGroup()
    for k in range(count):
        a = rng.uniform(0, 2 * np.pi)
        r0, r1 = 0.15, reach * rng.uniform(0.5, 1.0)
        d = np.array([np.cos(a), np.sin(a), 0])
        g.add(Line(centre + d * r0, centre + d * r1, stroke_color=colors[k % len(colors)], stroke_width=3))
    g.add(halo(0.6, cfg.GOLD, layers=6, peak_opacity=0.35).move_to(centre))
    return g


def play_scene(scene: Scene) -> None:
    t = start(scene, "01")
    stars = Starfield(presence=0.0, drift=0.05)
    scene.add(stars)

    # --- 0. The emptiest place --------------------------------------------------------------------------------------
    scene.play(stars.tween("presence", 0.8), run_time=1.6)
    target = RIGHT * 1.2 + UP * 0.4
    reticle = VGroup(Circle(radius=3.4, stroke_color=cfg.CYAN, stroke_width=2.5, stroke_opacity=0.8),
                     *[Line(UP * 3.0, UP * 3.7, stroke_color=cfg.CYAN, stroke_width=3).rotate(a, about_point=ORIGIN)
                       for a in (0, PI / 2, PI, 3 * PI / 2)]).move_to(target)
    scene.play(Create(reticle[0]), FadeIn(reticle[1:]), run_time=1.2)
    play_in(scene, t, 1, reticle.animate.scale(0.32), stars.tween("presence", 0.45), run_time=4.0, rate_func=smooth)

    # --- 1. An invisible field fills every corner --------------------------------------------------------------------
    beat(scene, t, 1)
    stage, sea = sea_stage(DOWN * 1.0, zoom=1.2, yaw=-0.45, pitch=0.38)
    scene.play(FadeOut(reticle, scale=0.6), run_time=0.8)
    show(scene, stage, 2.6)
    label = caption("an invisible field?", cfg.HIGGS)
    scene.play(FadeIn(label, shift=UP * 0.15), *stage.turn(yaw=-0.2), run_time=2.0)
    sea.launch(-7.5, speed=2.4, amp=0.38)
    play_in(scene, t, 2, *stage.turn(yaw=0.05), run_time=6.0, rate_func=smooth)

    # --- 2. Half a century, one giant machine ------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(label), run_time=0.5)
    hide(scene, stage, 1.0)
    ring_stage = Stage(UP * 0.2, zoom=1.05, yaw=0.3, pitch=0.62, sway=0.03, distance=24)
    clock = Knob(0.0)
    ring = lhc_ring(ring_stage, clock, radius=3.4, depth=0.0)
    drive(ring_stage, clock, 1.0)
    for tag in ring.tags.values():
        tag.presence = 0.0
    show(scene, ring_stage, 1.6)
    years = chip("nearly fifty years of searching", cfg.MEASURE, cfg.FONT["label"]).move_to(DOWN * 3.1)
    scene.play(FadeIn(years, shift=UP * 0.15), *ring_stage.turn(yaw=0.6), run_time=2.0)
    scene.play(*ring_stage.turn(yaw=0.9), run_time=3.0, rate_func=smooth)
    spot = ring_stage.screen_point(np.array([3.4 * np.cos(IP_ANGLES["ATLAS"]), 0.0,
                                             3.4 * np.sin(IP_ANGLES["ATLAS"])]))
    flash = burst(spot, seed=2)
    scene.play(LaggedStart(*[GrowFromPoint(m, spot) for m in flash], lag_ratio=0.03), run_time=0.9)
    play_in(scene, t, 3, FadeOut(flash, scale=1.3), run_time=1.0)

    # --- 3. 2012 -------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(years), run_time=0.4)
    hide(scene, ring_stage, 0.7)
    stage2, sea2 = sea_stage(DOWN * 1.2, zoom=1.15, yaw=-0.3, pitch=0.4)
    year = result_label("2012", cfg.GOLD, cfg.FONT["hero"]).move_to(UP * 2.9)
    show(scene, stage2, 0.9, FadeIn(year, scale=1.15))
    sea2.strike(0.0, 0.0, amp=0.7)
    play_in(scene, t, 4, *stage2.turn(yaw=-0.1), run_time=3.0)

    # --- 4. The twist: most of your mass -----------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stage2, 0.8, FadeOut(year))
    body = person(3.6, cfg.WHITE).move_to(LEFT * 3.2 + DOWN * 0.2)
    bar_h, sliver = 4.2, 4.2 * pm.body_higgs_rest_mass_kg() / pm.BODY_KG
    base_y = -2.3
    rest = Rectangle(width=1.1, height=bar_h - sliver, stroke_width=0, fill_color=cfg.STRONG, fill_opacity=0.9)
    rest.move_to([1.2, base_y + sliver + (bar_h - sliver) / 2, 0])
    higgs_part = Rectangle(width=1.1, height=max(sliver, 0.05), stroke_width=0, fill_color=cfg.HIGGS, fill_opacity=1)
    higgs_part.move_to([1.2, base_y + max(sliver, 0.05) / 2, 0])
    frame = Rectangle(width=1.1, height=bar_h, stroke_color=cfg.MUTED, stroke_width=2).move_to([1.2, base_y + bar_h / 2, 0])
    mass_tag = txt("your mass", cfg.FONT["label"], cfg.WHITE).next_to(frame, UP, buff=0.25)
    arrow = Arrow(RIGHT * 4.6 + DOWN * 1.3, higgs_part.get_right() + RIGHT * 0.1, buff=0.05, color=cfg.HIGGS,
                  stroke_width=5, max_tip_length_to_length_ratio=0.15)
    note = txt("from the Higgs field", cfg.FONT["small"], cfg.HIGGS).next_to(arrow.get_start(), UP, buff=0.12)
    scene.play(FadeIn(body, shift=UP * 0.2), run_time=0.8)
    scene.play(Create(frame), FadeIn(mass_tag), run_time=0.8)
    scene.play(GrowFromEdge(higgs_part, DOWN), GrowFromEdge(rest, DOWN), run_time=1.6)
    scene.play(GrowArrow(arrow), FadeIn(note, shift=LEFT * 0.2), run_time=1.0)
    play_in(scene, t, 5, Indicate(higgs_part, color=cfg.WHITE, scale_factor=1.4), run_time=1.2)

    # --- 5. Three questions, one at a time ----------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(body, rest, higgs_part, frame, mass_tag, arrow, note)), run_time=0.7)
    stage3, sea3 = sea_stage(DOWN * 1.9, zoom=0.95, yaw=-0.25, pitch=0.3, swell=0.05)
    questions = [result_label("What is the Higgs boson?", cfg.HIGGS, cfg.FONT["section"]),
                 result_label("Why “the God particle”?", cfg.GOLD, cfg.FONT["section"]),
                 result_label("A universe without it?", cfg.CYAN, cfg.FONT["section"])]
    for q in questions:
        fit_width(q, 13)
        q.move_to(UP * 1.6)
    show(scene, stage3, 1.0, FadeIn(questions[0], shift=UP * 0.2))
    cue(scene, t, beat_time(scene, 5) + 3.0)
    scene.play(fade_through(questions[0], questions[1]), run_time=0.9)
    scene.remove(questions[0])
    sea3.launch(-8.0, speed=2.6, amp=0.32)
    cue(scene, t, beat_time(scene, 5) + 5.6)
    play_in(scene, t, 6, fade_through(questions[1], questions[2]), run_time=0.9)
    scene.remove(questions[1])

    # --- 6. Title -------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    title = film_title().move_to(UP * 1.5)
    scene.play(fade_through(questions[2], title), run_time=1.4)
    scene.remove(questions[2])
    finish(scene, t, stage3, drift=0.3)
