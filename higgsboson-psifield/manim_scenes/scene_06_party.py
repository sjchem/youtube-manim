"""Scene 06 — The party. A champagne bottle turns beside a single blank page:
the 1993 challenge. A crowd of violet guests fills a dark floor in 3D. A yellow
stranger crosses and nobody moves. A white star enters and the crowd closes in
and travels with it; pushing it takes a big arrow. Then the flaw: honey is
struck out, and an electron glides over the violet ocean, leaving evenly spaced
marks that show its speed never drops. At rest, it still glows with energy.
"""

from manim_scenes.common import *
from manim_scenes.higgs_props import *


class Scene06Party(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "06")
    clock = Knob(0.0)

    # --- 0. One page, one bottle --------------------------------------------------------------------------------------
    desk = Stage((-2.9, -0.1, 0.0), zoom=1.45, yaw=-0.3, pitch=0.18, sway=0.04, distance=16)
    drive(desk, clock, 1.0)
    bottle(desk, (0, 0, 0), lambda: mu.rotation_y(0.5 * clock.value), 1.15)
    page = VGroup(RoundedRectangle(width=3.5, height=4.6, corner_radius=0.08, stroke_width=0, fill_color="#F1EDE0", fill_opacity=1))
    for k in range(9):
        page.add(Line(LEFT * 1.35, RIGHT * (1.35 if k % 4 != 3 else 0.3), stroke_color="#8E97A8", stroke_width=4).move_to(
            [0 if k % 4 != 3 else -0.52, 1.25 - 0.38 * k, 0]))
    page.add(Line(LEFT * 0.9, RIGHT * 0.9, stroke_color="#4A3B8C", stroke_width=9).move_to([0, 1.8, 0]))
    page.rotate(-0.06).move_to(RIGHT * 2.9 + UP * 0.35)
    show(scene, desk, 1.0)
    scene.play(FadeIn(page[0], shift=LEFT * 0.2), run_time=0.6)
    scene.play(LaggedStart(*[Create(line) for line in (page[-1], *page[1:-1])], lag_ratio=0.3), run_time=4.6)
    year = chip(f"{pm.HISTORY['party']}  ·  David Miller", cfg.GOLD).move_to(DOWN * 3.15)
    scene.play(FadeIn(year, shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 1, *desk.turn(yaw=0.1), run_time=2.4)

    # --- 1. Nobody notices a photon --------------------------------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, desk, 0.5, FadeOut(page), FadeOut(year))
    room = Stage((0.0, -0.55, 0.0), zoom=0.94, yaw=-0.28, pitch=0.68, sway=0.03, distance=20)
    drive(room, clock, 1.0)
    room.add_body(Grid((0, 0, 0), (1, 0, 0), (0, 0, 1), (-6.5, 6.5), (-3.5, 3.5), step=1.1, color=cfg.HIGGS_DEEP, opacity=0.28))
    crowd = Crowd(room, clock)
    show(scene, room, 0.9)
    analogy = txt("an analogy", cfg.FONT["tiny"], cfg.MUTED).move_to(UP * 3.75 + RIGHT * 6.0)
    scene.play(FadeIn(analogy), *room.turn(yaw=0.0), run_time=3.4, rate_func=smooth)
    walk = Knob(-6.1)
    stranger = Pawn(room, lambda: np.array([walk.value, 0.0, 0.0]), cfg.PHOTON, tall=1.04)
    stranger.fade_in_place(0.0)
    scene.play(*stranger.show(1.0), run_time=0.3)
    play_in(scene, t, 2, walk.to(room, 6.1, rate_func=linear), run_time=4.6)
    scene.play(*stranger.show(0.0), run_time=0.25)

    # --- 2. The star ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    step = Knob(-6.0)
    star = Pawn(room, lambda: np.array([step.value, 0.0, 0.15]), cfg.WHITE, tall=1.4)
    star.fade_in_place(0.0)
    crowd.focus = lambda: np.array([step.value, 0.15])
    scene.play(*star.show(1.0), crowd.pull.to(room, 1.0), run_time=1.0, rate_func=smooth)
    scene.play(step.to(room, -2.4), run_time=3.2, rate_func=smooth)
    push = VecArrow(lambda: room.screen_point([step.value - 4.0, 0.7, 0.15]), lambda: room.screen_point([step.value - 2.0, 0.7, 0.15]),
                    cfg.GOLD, width=0.2, tip_len=0.5)
    scene.add(push)
    scene.play(push.grow_in(), run_time=0.7)
    play_in(scene, t, 3, step.to(room, 1.3), run_time=6.0, rate_func=rate_functions.ease_in_out_sine)

    # --- 3. But no honey ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(push.fade_to(0.0), run_time=0.3)
    scene.remove(push)
    hide(scene, room, 0.5, FadeOut(analogy))
    honey = chip("like honey?", cfg.WARNING, cfg.FONT["title"]).move_to(UP * 2.5)
    sea, ocean = ocean_stage((0.0, -2.7, 0.0), pitch=0.24, yaw=-0.05)
    drive(sea, clock, 1.0)
    show(scene, sea, 0.8, FadeIn(honey, shift=UP * 0.1))
    cue(scene, t, beat_time(scene, 3) + 17 / PACE)
    slash = strike(honey, width=11)
    scene.play(Create(slash), run_time=0.5)
    glide = Knob(0.0)
    x_of = lambda s: -6.6 + 13.2 * s  # noqa: E731
    e_at = lambda: np.array([x_of(glide.value), ocean.rise + 1.25, 1.2])  # noqa: E731
    e = Ball(e_at, 0.36, cfg.ELECTRON, "e", layers=28)
    glow = Halo(e, cfg.ELECTRON, reach=2.6, peak=0.25)
    ties = field_threads(ocean, e_at, 0.36, strands=7)
    marks = np.linspace(0.04, 0.96, 12)
    prints = GlowDots(lambda: np.array([[x_of(m), ocean.rise + 1.25, 1.2] for m in marks if m < glide.value - 0.02]).reshape(-1, 3),
                      cfg.ELECTRON, radius=0.07, alpha=0.75)
    hidden(e, glow, ties)
    sea.add_body(prints, ties, glow, e)
    scene.play(FadeOut(honey), FadeOut(slash), *[sea.fade(b, 1.0) for b in (e, glow, ties)], run_time=0.6)
    steady = chip("equal gaps: no slowing down", cfg.ELECTRON).move_to(UP * 2.9)
    left = time_left(scene, t, 4)
    scene.play(FadeIn(steady, rate_func=lambda a: smooth(max((a - 0.5) / 0.15, 0) if a < 0.65 else 1)),
               glide.to(sea, 0.985, rate_func=linear), run_time=left - 0.1)

    # --- 4. Energy at rest ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(steady), *[sea.fade(b, 0.0) for b in (e, glow, ties, prints)], run_time=0.5)
    glide.value = 0.5
    still = lambda: np.array([0.0, ocean.rise + 1.7, 2.6])  # noqa: E731
    big = Ball(still, 0.52, cfg.ELECTRON, "e", layers=34)
    aura = Halo(big, cfg.HIGGS, reach=3.0, layers=16, peak=0.34)
    bond = field_threads(ocean, still, 0.52, strands=11)
    hidden(big, aura, bond)
    sea.add_body(bond, aura, big)
    scene.play(sea.fade(big, 1.0), run_time=0.7)
    scene.play(sea.fade(bond, 1.0), sea.zoom_to(1.12), run_time=1.6, rate_func=smooth)
    scene.play(sea.fade(aura, 1.0), run_time=1.6, rate_func=smooth)
    cue(scene, t, beat_time(scene, 4) + 21 / PACE)
    law = chip("energy at rest  =  mass", cfg.WHITE, cfg.FONT["body"]).move_to(UP * 3.0)
    scene.play(FadeIn(law, shift=DOWN * 0.1), run_time=0.7)
    finish(scene, t, sea, drift=0.15)
