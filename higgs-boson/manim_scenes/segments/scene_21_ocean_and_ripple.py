"""Sequence 21 — the ocean and the ripple. Over the calm violet sheet, the
central question: "What is the Higgs boson, really?". The ocean picture
(labelled as an analogy): the sheet is the Higgs field, sitting at a nonzero
level (a bracket from the zero plane). A gold flash strikes the surface and a
ring ripple spreads: "the ripple = the Higgs boson". Two chips: "field:
everywhere, always" and "boson: brief, local". An inset cross-section of the
Mexican hat shows a ball rocking up and down the valley walls: the same wobble.
Then the roles: "the field → rest masses" and "the boson → the evidence": "find
the ripple, prove the ocean". Last, a boxed ≈ 125 GeV/c²: soft taps leave the
sheet barely trembling, and only a hard, concentrated strike raises a real ripple.
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene21OceanAndRipple(Scene):
    def construct(self) -> None:
        play_scene(self)


def flash_at(stage: Stage, point, color: str = cfg.GOLD, size: float = 0.8) -> VGroup:
    p = stage.screen_point(np.asarray(point, dtype=float))
    burst = VGroup(halo(size, color, layers=8, peak_opacity=0.5), glow_dot(ORIGIN, cfg.WHITE, 0.12 * size / 0.8)).move_to(p)
    decorative(burst)
    return burst


def play_scene(scene: Scene) -> None:
    t = start(scene, "21")

    # --- 0. The central question ----------------------------------------------------------------------------------------------
    stage, sea = sea_stage(DOWN * 2.2, zoom=1.15, yaw=-0.35, pitch=0.36)
    question = result_label("What is the Higgs boson, really?", cfg.HIGGS, cfg.FONT["section"]).move_to(UP * 2.8)
    fit_width(question, 13.4)
    show(scene, stage, 1.4, FadeIn(question, shift=DOWN * 0.1))
    play_in(scene, t, 1, *stage.turn(yaw=-0.2), run_time=2.0)

    # --- 1. The ocean is the field ------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    ocean = chip("the ocean = the Higgs field", cfg.HIGGS, cfg.FONT["label"]).move_to(UP * 2.8)
    analogy = chip("an analogy", cfg.MUTED, cfg.FONT["small"]).move_to(UP * 3.55 + RIGHT * 5.4)
    scene.play(fade_through(question, ocean), FadeIn(analogy), run_time=1.0)
    scene.remove(question)
    marker = level_marker(stage, sea, 2.4, 1.2, label="nonzero level")
    cue(scene, t, beat_time(scene, 1) + 5.2)
    play_in(scene, t, 2, *[stage.fade(m, 1.0) for m in marker.items], *stage.turn(yaw=-0.1), run_time=1.6)

    # --- 2. Strike it: the ripple is the Higgs boson ------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(*[stage.fade(m, 0.0) for m in marker.items], run_time=0.5)
    cue(scene, t, beat_time(scene, 2) + 2.4)
    spot = np.array([-0.8, LEVEL, 0.2])
    hit = flash_at(stage, spot, size=1.0)
    sea.strike(-0.8, 0.2, amp=0.75)
    scene.play(GrowFromCenter(hit), run_time=0.3)
    scene.play(FadeOut(hit, scale=1.6), run_time=0.6)
    ripple = chip("the ripple = the Higgs boson", cfg.HIGGS, cfg.FONT["label"]).move_to(UP * 2.8)
    play_in(scene, t, 3, fade_through(ocean, ripple), *stage.turn(yaw=0.1, pitch=0.42), run_time=2.4)
    scene.remove(ocean)

    # --- 3. Everywhere vs brief and local; the hat wobble --------------------------------------------------------------------------
    beat(scene, t, 3)
    pair = VGroup(chip("field: everywhere, always", cfg.HIGGS, cfg.FONT["label"]),
                  chip("boson: brief and local", cfg.WHITE, cfg.FONT["label"])).arrange(RIGHT, buff=0.5).move_to(UP * 2.8)
    scene.play(fade_through(ripple, pair), run_time=1.0)
    scene.remove(ripple)
    axes = plot_axes((-1.6, 1.6, 1), (-1.2, 1.0, 1), x_length=3.6, y_length=1.7, at=UP * 0.55 + RIGHT * 4.7, x_label=r"\phi",
                     y_label="V", label_size=cfg.FONT["small"])
    hat = curve_on(axes, lambda x: float(pm.hat(x) - 1.0), -1.48, 1.48, cfg.HIGGS, width=4)
    rock = Knob(0.0)
    ball = bead(ORIGIN, cfg.GOLD, 0.11, glow=0.6)
    ball.add_updater(lambda m: m.move_to(axes.c2p(1.0 + 0.3 * np.sin(5 * rock.value), float(pm.hat(1.0 + 0.3 * np.sin(5 * rock.value)) - 1.0)) + UP * 0.12))
    cue(scene, t, beat_time(scene, 3) + 4.6)
    scene.play(FadeIn(axes), Create(hat), FadeIn(ball), run_time=1.0)
    play_in(scene, t, 4, rock.to(ball, 2.4, rate_func=linear), run_time=3.0)

    # --- 4. The field gives mass; the boson is the evidence -----------------------------------------------------------------------
    beat(scene, t, 4)
    ball.clear_updaters()
    scene.play(FadeOut(VGroup(pair, axes, hat, ball)), run_time=0.6)
    roles = VGroup(VGroup(txt("the field", cfg.FONT["body"], cfg.HIGGS), txt("→ rest masses", cfg.FONT["body"], cfg.MATTER)).arrange(RIGHT, buff=0.3),
                   VGroup(txt("the boson", cfg.FONT["body"], cfg.WHITE), txt("→ the evidence", cfg.FONT["body"], cfg.GOLD)).arrange(RIGHT, buff=0.3))
    roles.arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(UP * 2.55)
    scene.play(FadeIn(roles[0], shift=UP * 0.1), run_time=0.7)
    scene.play(FadeIn(roles[1], shift=UP * 0.1), run_time=0.7)
    cue(scene, t, beat_time(scene, 4) + 6.0)
    prove = caption("find the ripple, test the field", cfg.GOLD)
    sea.strike(1.6, -0.4, amp=0.6)
    play_in(scene, t, 5, FadeIn(prove, shift=UP * 0.1), run_time=0.8)

    # --- 5. Making the ripple takes a concentrated burst ---------------------------------------------------------------------------
    beat(scene, t, 5)
    mass = boxed(eq(rf"\approx {fx(pm.MASS_MEV['higgs'] / 1000, 0)}\ \text{{GeV}}/c^2", cfg.FONT["section"], cfg.HIGGS))
    mass.move_to(UP * 2.6)
    scene.play(FadeOut(roles), FadeOut(prove), run_time=0.5)
    scene.play(FadeIn(mass, scale=1.05), run_time=0.7)
    for k, x in enumerate((-3.0, -1.0)):
        tap = flash_at(stage, np.array([x, LEVEL, 0.6]), color=cfg.STEEL, size=0.35)
        sea.strike(x, 0.6, amp=0.08)
        scene.play(GrowFromCenter(tap), run_time=0.25)
        scene.play(FadeOut(tap), run_time=0.45)
    weak = chip("a soft tap: nothing", cfg.MUTED, cfg.FONT["label"]).move_to(DOWN * 3.3)
    scene.play(FadeIn(weak, shift=UP * 0.1), run_time=0.6)
    cue(scene, t, beat_time(scene, 5) + 7.0)
    big = flash_at(stage, np.array([1.2, LEVEL, -0.2]), size=1.3)
    sea.strike(1.2, -0.2, amp=0.85)
    hard = chip("a concentrated burst: a real ripple", cfg.GOLD, cfg.FONT["label"]).move_to(DOWN * 3.3)
    scene.play(GrowFromCenter(big), fade_through(weak, hard), run_time=0.6)
    scene.remove(weak)
    scene.play(FadeOut(big, scale=1.8), run_time=0.6)
    finish(scene, t, stage, drift=0.3)
