"""Scene 09 — a star's balancing act. A large limb-darkened star breathes
gently. Blue arrows of gravity press inward on its surface while coral
pressure arrows push outward from inside; they settle into balance under a
"hydrostatic equilibrium" chip, and a second chip notes the Sun has balanced
for about 4.5 billion years. dP/dr = −GM(r)ρ(r)/r² appears with a computed
pressure profile (an n = 3 polytrope from the Lane–Emden equation) falling to
zero at the surface. In the core, four blue protons fuse into a gold helium
nucleus with a flash, again and again. A fuel gauge drains: no star has an
infinite supply.
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene09BalancingAct(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "09")
    clock = Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    drive(motor, clock, 1.0)
    centre = LEFT * 3.2 + UP * 0.1
    R = 2.5

    # --- 0. A star ----------------------------------------------------------------------------------------------
    star = star_disc(centre, R)
    play_in(scene, t, 1, FadeIn(star, scale=0.9), run_time=1.6)

    # --- 1. Gravity in, pressure out ---------------------------------------------------------------------------
    beat(scene, t, 1)
    angles = np.linspace(0, 2 * np.pi, 10, endpoint=False) + 0.3
    breathe = lambda: 0.06 * np.sin(1.4 * clock.value)  # noqa: E731
    gravity = [VecArrow(lambda a=a: centre + (R + 1.05 + breathe()) * np.array([np.cos(a), np.sin(a), 0]),
                        lambda a=a: centre + (R + 0.12) * np.array([np.cos(a), np.sin(a), 0]), cfg.BLUE, width=0.09)
               for a in angles]
    pressure = [VecArrow(lambda a=a: centre + 1.0 * np.array([np.cos(a + 0.31), np.sin(a + 0.31), 0]),
                         lambda a=a: centre + (R - 0.2 + breathe()) * np.array([np.cos(a + 0.31), np.sin(a + 0.31), 0]),
                         cfg.CORAL, width=0.09) for a in angles]
    g_tag = txt("gravity", cfg.FONT["section"], cfg.BLUE).move_to(RIGHT * 3.0 + UP * 1.4)
    p_tag = txt("pressure", cfg.FONT["section"], cfg.CORAL).move_to(RIGHT * 3.0 + DOWN * 0.2)
    scene.play(*[a.grow_in() for a in gravity], FadeIn(g_tag), run_time=1.2)
    play_in(scene, t, 2, *[a.grow_in() for a in pressure], FadeIn(p_tag), run_time=1.2)

    # --- 2. Hydrostatic equilibrium; 4.5 billion years ----------------------------------------------------------
    beat(scene, t, 2)
    balance = chip("hydrostatic equilibrium", cfg.GREEN, cfg.FONT["section"]).move_to(RIGHT * 3.2 + UP * 0.6)
    scene.play(FadeOut(g_tag), FadeOut(p_tag), FadeIn(balance, scale=0.95), run_time=0.9)
    scene.wait(2.6)
    years = chip(f"the Sun: ≈ {fx(round(pm.SUN_AGE_GYR * 2) / 2, 1)} billion years", cfg.GOLD, cfg.FONT["body"])
    years.next_to(balance, DOWN, buff=0.5)
    play_in(scene, t, 3, FadeIn(years, shift=UP * 0.15), run_time=0.8)

    # --- 3. dP/dr = −GM(r)ρ(r)/r² and the pressure profile -----------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(balance), FadeOut(years), run_time=0.5)
    law = eq(r"\frac{dP}{dr} = -\,\frac{G\,M(r)\,\rho(r)}{r^{2}}", cfg.FONT["section"]).move_to(RIGHT * 3.4 + UP * 2.5)
    scene.play(Write(law), run_time=1.6)
    xi, theta = pm.lane_emden(3.0)
    axes = plot_axes((0, 1.05, 0.5), (0, 1.1, 0.5), x_length=5.0, y_length=2.8, at=RIGHT * 3.4 + DOWN * 0.9,
                     x_label="r", y_label="P", x_color=cfg.CYAN, y_color=cfg.CORAL)
    profile = curve_on(axes, lambda x: float(np.interp(x * xi[-1], xi, theta)) ** 4, 0, 1, cfg.CORAL)
    surface = txt("surface", cfg.FONT["tiny"], cfg.MUTED).next_to(axes.c2p(0.97, 0.05), UP + LEFT, buff=0.3)
    scene.play(Create(axes), run_time=0.8)
    scene.play(Create(profile), FadeIn(surface), run_time=2.0)
    play_in(scene, t, 4, Indicate(law, color=cfg.WHITE, scale_factor=1.03), run_time=1.0)

    # --- 4. Fusion in the core ---------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(law, axes, profile, surface)), *[a.fade_to(0.25) for a in (*gravity, *pressure)], run_time=0.7)
    reaction = eq(r"4\,{}^{1}\mathrm{H} \;\rightarrow\; {}^{4}\mathrm{He} + \text{energy}", cfg.FONT["section"])
    reaction.move_to(RIGHT * 3.4 + UP * 1.5)
    scene.play(Write(reaction), run_time=1.2)

    def fuse() -> None:
        protons = VGroup(*[glow_dot(centre + 0.9 * np.array([np.cos(a), np.sin(a), 0]), cfg.BLUE, 0.09)
                           for a in np.linspace(0.2, 2 * np.pi + 0.2, 4, endpoint=False)])
        scene.play(FadeIn(protons), run_time=0.3)
        scene.play(*[p.animate.move_to(centre) for p in protons], run_time=0.7, rate_func=rush_into)
        helium = glow_dot(centre, cfg.GOLD, 0.16)
        flash = Circle(radius=0.2, stroke_width=0, fill_color=cfg.WHITE, fill_opacity=0.9).move_to(centre)
        scene.add(flash)
        scene.remove(protons)
        scene.play(FadeIn(helium), flash.animate.scale(6).set_opacity(0), run_time=0.6)
        scene.remove(flash)
        scene.play(helium.animate.shift(RIGHT * 0.5 + DOWN * 0.3).set_opacity(0), run_time=0.5)

    for _ in range(3):
        fuse()
    play_in(scene, t, 5, Wait(0.1), run_time=0.1)

    # --- 5. No infinite supply of fuel -----------------------------------------------------------------------
    beat(scene, t, 5)
    fuel = Knob(1.0)
    gauge = bar_meter(lambda: fuel.value, 1.0, at=RIGHT * 3.4 + DOWN * 1.2, height=2.4, width=0.8, color=cfg.GOLD)
    fuel_tag = txt("fuel", cfg.FONT["body"], cfg.GOLD).next_to(gauge, DOWN, buff=0.2)
    scene.play(FadeIn(gauge), FadeIn(fuel_tag), run_time=0.5)
    finish(scene, t, fill=lambda s: [fuel.to(gauge, 0.08, run_time=s, rate_func=smooth),
                                      star.animate(run_time=s).set_opacity(0.75)])
