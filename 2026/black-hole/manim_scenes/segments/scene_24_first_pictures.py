"""Scene 24 — the first pictures. A turning wireframe Earth with eight glowing
radio dishes linked by golden baselines: one Earth-sized telescope (chip:
10 April 2019). A model of M87* seen nearly face-on — a bright lensed ring
around a dark shadow, labelled "model, not the EHT image" — with chips for
55 million light-years and 6.5 billion Suns. A second model for Sagittarius A*
(12 May 2022, 27,000 light-years). Then one large model ring: a purple dashed
circle marks the horizon deep inside the shadow, whose edge sits at the
computed critical impact parameter, ≈ 2.6 times wider. A green check: it
matches general relativity. Finally a purple ψ rises: quantum mechanics.
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene24FirstPictures(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "24")
    clock = Knob(0.0)

    # --- 0. An Earth-sized telescope ------------------------------------------------------------------------
    stage = Stage(LEFT * 2.2 + DOWN * 0.1, zoom=1.0, pitch=0.35, sway=0.02)
    drive(stage, clock, 1.0)
    sphere_mesh(stage, (0, 0, 0), 2.4, cfg.EARTH_BLUE, lat=10, lon=20, spin=lambda: 0.25 * clock.value, opacity=0.6)
    rng = np.random.default_rng(cfg.SEED + 24)
    lat = rng.uniform(-0.9, 1.0, 8)
    lon = rng.uniform(0, 2 * np.pi, 8)

    def dishes() -> np.ndarray:
        ang = lon + 0.25 * clock.value
        return 2.42 * np.column_stack([np.cos(lat) * np.cos(ang), np.sin(lat), np.cos(lat) * np.sin(ang)])

    stage.add_body(GlowDots(dishes, cfg.GOLD, radius=0.07, reach=3.0))
    for i, j in ((0, 3), (1, 5), (2, 6), (4, 7), (0, 6), (3, 5)):
        stage.add_body(Curve(lambda i=i, j=j: np.array([dishes()[i] * (1 - s) + dishes()[j] * s for s in np.linspace(0, 1, 2)]),
                             cfg.GOLD, width=2, glow=False, opacity=0.6))
    show(scene, stage, 1.0)
    month, day, year = pm.EHT_M87_DATE
    date = chip(f"Event Horizon Telescope · {day} {month} {year}", cfg.GOLD, cfg.FONT["body"]).move_to(UP * 3.2)
    size = txt("Earth-sized telescope", cfg.FONT["body"], cfg.WHITE).move_to(RIGHT * 4.0 + DOWN * 0.2)
    scene.play(FadeIn(date, shift=DOWN * 0.15), run_time=0.8)
    play_in(scene, t, 1, FadeIn(size), *stage.turn(yaw=0.6), run_time=3.0)

    # --- 1. M87* -----------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, stage, 0.7, FadeOut(size))
    m87, _ = hero(scene, LEFT * 3.4 + UP * 0.1, zoom=0.42, inclination=0.3, stars=False, speed=0.2, r_out=4.6, rings=18)
    m87.spin_sense = -1.0
    scene.play(m87.tween("presence", 1.0), run_time=1.2)
    model = txt("model, not the EHT image", cfg.FONT["tiny"], cfg.MUTED).move_to(LEFT * 3.4 + DOWN * 2.6)
    facts = VGroup(txt("M87*", cfg.FONT["section"], cfg.GOLD),
                   txt(f"≈ {fx(pm.M87_DISTANCE_LY / 1e6)} million light-years", cfg.FONT["body"], cfg.WHITE),
                   txt(f"{fx(pm.M87_MSUN / 1e9, 1)} billion Suns", cfg.FONT["body"], cfg.WHITE))
    facts.arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(RIGHT * 3.4 + UP * 0.3)
    scene.play(FadeIn(model), FadeIn(facts[0]), run_time=0.8)
    scene.wait(3.4)
    scene.play(FadeIn(facts[1], shift=LEFT * 0.2), run_time=0.7)
    scene.wait(1.4)
    play_in(scene, t, 2, FadeIn(facts[2], shift=LEFT * 0.2), run_time=0.7)

    # --- 2. Sagittarius A* ---------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(facts), m87.glide(LEFT * 4.4 + UP * 0.6), m87.tween("zoom", 0.28), model.animate.move_to(DOWN * 2.6),
               run_time=1.0)
    sgr, _ = hero(scene, RIGHT * 3.4 + UP * 0.6, zoom=0.28, inclination=0.6, stars=False, speed=0.35, r_out=4.6, rings=18)
    month2, day2, year2 = pm.EHT_SGRA_DATE
    tags = VGroup(txt("M87*", cfg.FONT["body"], cfg.GOLD).move_to(LEFT * 4.4 + DOWN * 1.4),
                  VGroup(txt("Sagittarius A*", cfg.FONT["body"], cfg.GOLD),
                         txt(f"≈ {fx(pm.SGR_A_DISTANCE_LY / 1e3)},000 light-years", cfg.FONT["small"], cfg.WHITE))
                  .arrange(DOWN, buff=0.15).move_to(RIGHT * 3.4 + DOWN * 1.5))
    date2 = chip(f"{day2} {month2} {year2}", cfg.GOLD, cfg.FONT["body"])
    scene.play(sgr.tween("presence", 1.0), FadeIn(tags), fade_through(date, date2.move_to(UP * 3.2)), run_time=1.2)
    play_in(scene, t, 3, Wait(0.1), run_time=0.1)

    # --- 3. A shadow, not the horizon ------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(tags), FadeOut(date2), FadeOut(model), m87.tween("presence", 0.0), sgr.tween("presence", 0.0),
               run_time=0.7)
    retire(scene, m87, sgr)
    big, _ = hero(scene, LEFT * 2.6 + UP * 0.1, zoom=0.62, inclination=0.35, stars=False, speed=0.2, r_out=4.6, rings=18)
    scene.play(big.tween("presence", 1.0), run_time=1.0)
    c = big.centre()
    horizon = DashedVMobject(Circle(radius=big.zoom, stroke_color=cfg.HORIZON, stroke_width=5).move_to(c), num_dashes=24)
    hz_tag = txt("horizon", cfg.FONT["body"], cfg.HORIZON).move_to(RIGHT * 4.0 + UP * 0.9)
    sh_tag = txt("shadow", cfg.FONT["body"], cfg.GOLD).move_to(RIGHT * 4.0 + DOWN * 0.6)
    hz_line = DashedLine(hz_tag.get_left() + LEFT * 0.1, c + big.zoom * np.array([0.7, 0.7, 0]), color=cfg.HORIZON)
    sh_line = DashedLine(sh_tag.get_left() + LEFT * 0.1, c + big.shadow_radius() * np.array([0.8, -0.6, 0]), color=cfg.GOLD)
    scene.play(Create(horizon), FadeIn(hz_tag), Create(hz_line), run_time=1.2)
    scene.wait(2.6)
    scene.play(FadeIn(sh_tag), Create(sh_line), run_time=1.0)
    ratio = chip(f"≈ {fx(pm.shadow_over_horizon(), 1)} × wider", cfg.GOLD, cfg.FONT["body"]).move_to(RIGHT * 4.0 + DOWN * 1.8)
    play_in(scene, t, 4, FadeIn(ratio, shift=UP * 0.15), run_time=0.8)

    # --- 4. General relativity confirmed; quantum mechanics knocks -------------------------------------------
    beat(scene, t, 4)
    match = VGroup(check_mark(0.24), txt("consistent with relativity", cfg.FONT["body"], cfg.GREEN)).arrange(RIGHT, buff=0.3)
    match.move_to(UP * 3.2)
    scene.play(FadeIn(match, shift=DOWN * 0.15), run_time=0.8)
    scene.wait(4.0)
    psi = Text("ψ", font_size=150, color=cfg.QUANTUM, weight=BOLD)
    psi_glow = psi.copy().set_fill(opacity=0).set_stroke(cfg.QUANTUM, width=18, opacity=0.2)
    decorative(psi_glow)
    quantum = VGroup(psi_glow, psi).move_to(RIGHT * 5.4 + DOWN * 2.4)
    scene.play(FadeOut(VGroup(hz_tag, sh_tag, hz_line, sh_line, ratio)), run_time=0.5)
    scene.play(FadeIn(quantum, shift=UP * 0.4, scale=0.8), run_time=0.9)
    finish(scene, t, fill=lambda s: [quantum.animate(run_time=s).shift(UP * 0.3).scale(1.08)])
