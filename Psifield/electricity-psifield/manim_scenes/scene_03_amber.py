"""Scene 03 — A spark in amber. A polished 3D amber bead turns over a dark
floor; rubbed by a soft cloth, it glows and bits of straw leap up to it. The
Greek word elektron appears beneath it. Lightning cracks across the frame:
the same spark in the sky. Franklin's portrait (1747) arrives with a big rose
"+" and blue "−". On a copper wire, a rose arrow points one way while the
blue electrons drift the other way. Volta's pile (1800) builds itself disc by
disc in 3D, and a steady glow runs up its column.
"""

from manim_scenes.common import *
from manim_scenes.electric_props import *


class Scene03Amber(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "03")

    # --- 0. Amber pulls straw ---------------------------------------------------------------------------
    stage = Stage((0.0, -0.2, 0.0), zoom=1.25, yaw=-0.3, pitch=0.42, sway=0.04)
    floor(stage, -1.3, reach=5.0, opacity=0.12)
    amber = Ball((0.0, 0.6, 0.0), 1.05, cfg.AMBER, layers=24)
    glow = Halo(amber, cfg.AMBER, reach=2.6, peak=0.32)
    glow.presence = 0.0
    stage.add_body(glow, amber)
    lift = Knob(0.0)
    rng = np.random.default_rng(cfg.SEED + 3)
    straws = []
    for k in range(9):
        a = 2 * np.pi * k / 9 + rng.uniform(-0.2, 0.2)
        r = 2.4 + rng.uniform(0, 0.8)
        start_pt = np.array([r * np.cos(a), -1.25, r * np.sin(a)])
        end_pt = np.array([1.15 * np.cos(a), 0.2 + rng.uniform(-0.5, 0.6), 1.15 * np.sin(a)])
        d = np.array([-np.sin(a), 0, np.cos(a)]) * 0.28

        def centre(s=start_pt, e=end_pt, k=k):
            u = float(np.clip(lift.value * 1.25 - 0.03 * k, 0, 1))
            u = u * u * (3 - 2 * u)
            return s + (e - s) * u

        straws.append(Segment(lambda c=centre, d=d: c() - d, lambda c=centre, d=d: c() + d, "#E8D9A8", width=5,
                              opacity=0.95))
    stage.add_body(*straws)
    show(scene, stage, 1.0)
    cloth = Ellipse(width=1.6, height=0.9, stroke_width=0, fill_color=cfg.MUTED, fill_opacity=0.55)
    cloth.move_to(stage.screen_point((1.2, 0.9, 0.6)))
    scene.play(FadeIn(cloth), run_time=0.5)
    scene.play(cloth.animate(rate_func=there_and_back).shift(LEFT * 1.1 + DOWN * 0.3), run_time=0.9)
    scene.play(cloth.animate(rate_func=there_and_back).shift(LEFT * 1.1 + DOWN * 0.3), run_time=0.9)
    scene.play(FadeOut(cloth), run_time=0.5)
    play_in(scene, t, 1, stage.fade(glow, 1.0), lift.to(stage, 1.0), *stage.turn(yaw=0.15), run_time=4.0)
    play_in(scene, t, 1, *stage.turn(yaw=0.3, pitch=0.36), run_time=3.0)

    # --- 1. elektron ------------------------------------------------------------------------------------
    beat(scene, t, 1)
    word = tracked("elektron", 54, cfg.AMBER).move_to(DOWN * 3.0)
    play_in(scene, t, 2, FadeIn(word, shift=UP * 0.12), *stage.turn(yaw=0.5), run_time=2.0)
    play_in(scene, t, 2, *stage.turn(yaw=0.7), run_time=3.5)

    # --- 2. Lightning ------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, stage, 0.7, FadeOut(word))
    horizon = VGroup(*[Line([-9, y, 0], [9, y, 0], stroke_color=cfg.GRID, stroke_width=2, stroke_opacity=0.5 - 0.1 * k)
                       for k, y in enumerate((-2.6, -2.9, -3.3))])
    scene.play(FadeIn(horizon), run_time=0.6)
    for k, (top, bottom) in enumerate((((-2.5, 4.2, 0), (-0.4, -2.6, 0)), ((3.2, 4.2, 0), (1.6, -2.6, 0)),
                                       ((0.6, 4.2, 0), (0.0, -2.6, 0)))):
        bolt = lightning_bolt(top, bottom, seed=10 + k)
        flash = Rectangle(width=18, height=10, stroke_width=0, fill_color=cfg.PURPLE, fill_opacity=0.0)
        scene.add(flash)
        scene.play(Create(bolt[1], rate_func=rate_functions.ease_out_expo), FadeIn(bolt[0]),
                   flash.animate(rate_func=there_and_back).set_fill(opacity=0.12), run_time=0.45)
        scene.play(FadeOut(bolt), run_time=0.9)
        scene.remove(flash)
        if k < 2:
            scene.wait(0.8)
    play_in(scene, t, 3, FadeOut(horizon), run_time=0.8)

    # --- 3. Franklin: + and − ----------------------------------------------------------------------------
    beat(scene, t, 3)
    franklin = portrait("franklin", "Benjamin Franklin", pm.HISTORY["franklin_fluid"], height=3.6).move_to(LEFT * 3.6)
    plus = charge_sign("+", RIGHT * 2.2 + UP * 0.2, size=0.75)
    minus = charge_sign("-", RIGHT * 4.6 + UP * 0.2, size=0.75)
    scene.play(FadeIn(franklin, shift=RIGHT * 0.2), run_time=1.0)
    scene.play(GrowFromCenter(plus), run_time=0.7)
    scene.play(GrowFromCenter(minus), run_time=0.7)
    play_in(scene, t, 4, Indicate(plus, scale_factor=1.12, color=cfg.ROSE), run_time=1.2)

    # --- 4. The arrow points the wrong way ----------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(franklin), FadeOut(plus), FadeOut(minus), run_time=0.7)
    wire = VGroup(Line(LEFT * 6.2, RIGHT * 6.2, stroke_color=cfg.COPPER, stroke_width=34),
                  Line(LEFT * 6.2, RIGHT * 6.2, stroke_color=mu.mix(cfg.COPPER, cfg.WHITE, 0.4), stroke_width=10))
    flow = Knob(0.0)
    xs0 = np.linspace(-6, 6, 15, endpoint=False)
    dots = VGroup(*[electron_dot(ORIGIN, 0.11) for _ in xs0])

    def slide(m):
        for d, x in zip(m, xs0):
            d.move_to([((x - flow.value + 6) % 12) - 6, 0, 0])

    slide(dots)
    dots.add_updater(slide)
    drive(dots, flow, 0.9)
    arrow = Arrow(LEFT * 2.6, RIGHT * 2.6, color=cfg.ROSE, stroke_width=10, buff=0).move_to(UP * 1.3)
    arrow_tag = charge_sign("+", arrow.get_left() + LEFT * 0.5, size=0.26)
    left_tag = txt("electrons", cfg.FONT["small"], cfg.ELECTRON).move_to(DOWN * 1.3)
    back = Arrow(RIGHT * 1.6, LEFT * 1.6, color=cfg.ELECTRON, stroke_width=8, buff=0).next_to(left_tag, DOWN, 0.2)
    scene.play(FadeIn(wire), FadeIn(dots), run_time=0.8)
    scene.play(GrowArrow(arrow), FadeIn(arrow_tag), run_time=0.9)
    play_in(scene, t, 5, FadeIn(left_tag), GrowArrow(back), run_time=1.0)

    # --- 5. Volta's pile ----------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.7)
    pile = Stage((0.0, -0.2, 0.0), zoom=1.4, yaw=-0.4, pitch=0.35, sway=0.03)
    floor(pile, -2.4, reach=4.0, opacity=0.12)
    discs = []
    colors = (cfg.ZINC, cfg.COPPER, "#6F7F96")
    for k in range(12):
        disc = Drum((0.0, -2.2 + 0.36 * k, 0.0), 1.15, 0.15, colors[k % 3], axis=(0, 1, 0), sectors=2,
                    stripe=mu.shade(colors[k % 3], 0.8))
        disc.presence = 0.0
        discs.append(disc)
    pile.add_body(*discs)
    show(scene, pile, 0.6)
    scene.play(LaggedStart(*[pile.fade(d, 1.0) for d in discs], lag_ratio=0.35), run_time=3.0)
    year = chip(str(pm.HISTORY["volta"]), cfg.GOLD).move_to(UP * 3.2 + RIGHT * 4.0)
    scene.play(FadeIn(year), *pile.turn(yaw=0.0), run_time=1.0)
    finish(scene, t, pile, drift=0.4)
