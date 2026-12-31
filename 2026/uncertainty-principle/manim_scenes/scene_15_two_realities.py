"""Scene 15 — One wave, two realities. The squeeze pair returns for the last
time. Wide open (σ = 6): one wavenumber, a gold spike, "sharp momentum, no
place". The knob closes to σ = 1: a packet appears and the spike spreads,
"a spread builds a place, but costs momentum"; then to σ = 0.4, "tighter
place, bigger cost". The synthesis (``SYNTHESIS``) on two pages, with words on the
left and a name or equation on the right: a perfect wave (λ = h/p), many waves build a
packet (the Fourier transform), its square gives the chances (|ψ|²),
narrow in x means wide in k (Δx Δk ≥ ½), and with p = ħk, Heisenberg
(Δx Δp ≥ ħ/2, boxed green). The journey of one idea: heat (orange flowing
lines) → "a century later" → the quantum world (an electron cloud) → music,
photos, radio (three chips). The closing line under a breathing packet: "not
a flaw in our instruments" (struck through) and "the geometry of waves, built
into reality". Next time: a wide purple hill of chances with a detector
click — "catch it in one place?" — and the Data Alchemist subscribe card.
"""

from manim_scenes.lesson_flow import *

SIGMA_OPEN, SIGMA_MID, SIGMA_TIGHT = 6.0, 1.0, 0.4


class Scene15TwoRealities(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "15", "One wave, two realities")

    # --- 0. Fourier, one last time ----------------------------------------------------------------------------------------------
    pair = SqueezePair(top=(0, 1.05, 0), bottom=(0, -2.35, 0), sigma=SIGMA_OPEN, k_height=1.3)
    wave, spec = pair.wave(), pair.spectrum()
    for live in (wave, spec):
        live.alpha = 0.0
    scene.add(wave, spec)
    scene.play(FadeIn(pair.top.group), FadeIn(pair.bottom.group), wave.fade_to(1.0), spec.fade_to(1.0), run_time=1.2)
    play_in(scene, t, 1, Indicate(pair.bottom.axes, color=cfg.K_COLOR, scale_factor=1.0), run_time=0.8)

    # --- 1. the cost of a place -----------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    one = txt("one wavenumber: sharp momentum, no place", cfg.FONT["body"], cfg.K_COLOR).move_to([0, -3.3, 0])
    scene.play(FadeIn(one, shift=UP * 0.1), run_time=0.6)
    scene.wait(2.6)
    builds = txt("a spread builds a place, but costs momentum", cfg.FONT["body"], cfg.X_COLOR).move_to([0, -3.3, 0])
    scene.play(FadeOut(one), pair.knob.to(wave, SIGMA_MID, rate_func=smooth), run_time=2.6)
    scene.play(FadeIn(builds, shift=UP * 0.1), run_time=0.5)
    scene.wait(1.6)
    cost = txt("tighter place, bigger cost", cfg.FONT["body"], cfg.GOLD).move_to([0, -3.3, 0])
    scene.play(FadeOut(builds), pair.knob.to(wave, SIGMA_TIGHT), run_time=2.0)
    play_in(scene, t, 2, FadeIn(cost, shift=UP * 0.1), run_time=0.5)

    # --- 2. in one picture: the synthesis -----------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    stop(wave, spec)
    clear(scene, run_time=0.6)
    def recap_page(items, *, is_result=False) -> VGroup:
        page = VGroup()
        for i, (words, latex) in enumerate(items):
            final = is_result and i == len(items) - 1
            caption = txt(words, cfg.FONT["body"], cfg.WHITE)
            formula = eq(latex, cfg.FONT["section"], cfg.RESULT if final else cfg.GOLD)
            fit_width(caption, 5.85)
            fit_width(formula, 4.9)
            page.add(VGroup(caption, formula))
        page.arrange(DOWN, buff=0.82).set_y(0.35)
        for caption, formula in page:
            caption.align_to([-6.05, 0, 0], LEFT)
            formula.set_x(3.5)
        return page

    first = recap_page(pm.SYNTHESIS[:3])
    scene.wait(0.45)
    for row, hold in zip(first, (2.8, 1.3, 1.8), strict=True):
        scene.play(FadeIn(row, shift=UP * 0.12), run_time=0.6)
        scene.wait(hold)
    scene.play(FadeOut(first), run_time=0.4)
    second = recap_page(pm.SYNTHESIS[3:], is_result=True)
    scene.play(FadeIn(second[0], shift=UP * 0.12), run_time=0.6)
    scene.wait(1.9)
    scene.play(FadeIn(second[1], shift=UP * 0.12), run_time=0.6)
    result_box = SurroundingRectangle(second[-1][1], color=cfg.RESULT, buff=0.2, corner_radius=0.12, stroke_width=4)
    play_in(scene, t, 3, Create(result_box), run_time=0.7)

    # --- 3. heat → quantum → music, photos, radio --------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.6)
    heat = VGroup(*[VMobject(stroke_color=cfg.PHOTON, stroke_width=6).set_points_smoothly(
        [np.array([0.18 * np.sin(3 * y + k), y, 0]) + RIGHT * 0.45 * k for y in np.linspace(-0.7, 0.7, 20)])
        for k in range(3)]).scale(1.6).move_to([-4.6, 1.1, 0])
    heat_tag = txt("heat", cfg.FONT["body"], cfg.PHOTON).next_to(heat, DOWN, buff=0.3)
    cloud = VGroup(*[Dot(np.array([np.cos(a), 0.6 * np.sin(a), 0]) * r, radius=0.05, color=cfg.PROB)
                     for a, r in zip(np.linspace(0, 40, 90), np.linspace(0.15, 1.0, 90))])
    cloud.add(electron(ORIGIN, 0.13)).move_to([3.9, 1.1, 0])
    cloud_tag = txt("the quantum world", cfg.FONT["body"], cfg.PROB).next_to(cloud, DOWN, buff=0.3)
    arrow = Arrow([-2.8, 1.1, 0], [2.1, 1.1, 0], buff=0, stroke_color=cfg.WHITE, stroke_width=5, tip_length=0.28)
    later = txt("a century later", cfg.FONT["small"], cfg.MUTED).next_to(arrow, UP, buff=0.2)
    scene.play(LaggedStart(*[Create(h) for h in heat], lag_ratio=0.25), FadeIn(heat_tag), run_time=1.0)
    scene.wait(1.2)
    scene.play(GrowArrow(arrow), FadeIn(later), run_time=0.8)
    scene.play(FadeIn(cloud, scale=0.8), FadeIn(cloud_tag), run_time=0.8)
    scene.wait(0.8)
    uses = VGroup(chip("music", cfg.AMBER, cfg.FONT["body"]), chip("photos", cfg.SKY, cfg.FONT["body"]),
                  chip("radio", cfg.SALMON, cfg.FONT["body"])).arrange(RIGHT, buff=0.7).move_to([0, -2.1, 0])
    same = txt("the same mathematics", cfg.FONT["small"], cfg.MUTED).move_to([0, -1.0, 0])
    scene.play(FadeIn(same), run_time=0.4)
    scene.play(LaggedStart(*[FadeIn(u, shift=UP * 0.15) for u in uses], lag_ratio=0.3), run_time=1.1)
    play_in(scene, t, 4, Indicate(uses, color=cfg.WHITE, scale_factor=1.04), run_time=0.8)

    # --- 4. the closing line ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.6)
    breath = Knob(1.0)
    hero = SqueezePair(top=(0, 1.5, 0), bottom=(0, -6.0, 0), sigma=1.0, labels=False)
    hero.knob = breath
    glow_wave = hero.wave()
    glow_wave.alpha = 0.0
    scene.add(glow_wave)
    scene.play(glow_wave.fade_to(1.0), run_time=0.8)
    flaw = txt("not a flaw in our instruments", cfg.FONT["body"], cfg.MUTED).move_to([0, -0.6, 0])
    strike = Line(flaw.get_left() + LEFT * 0.1, flaw.get_right() + RIGHT * 0.1, stroke_color=cfg.MISS, stroke_width=6)
    scene.play(FadeIn(flaw), breath.to(glow_wave, 0.7), run_time=1.2)
    scene.play(Create(strike), breath.to(glow_wave, 1.2), run_time=1.0)
    geometry = result_label("the geometry of waves", cfg.RESULT, cfg.FONT["title"]).move_to([0, -1.9, 0])
    built = txt("built into reality", cfg.FONT["body"], cfg.WHITE).move_to([0, -2.95, 0])
    scene.play(FadeIn(geometry, shift=UP * 0.15), breath.to(glow_wave, 0.8), run_time=1.2)
    scene.play(FadeIn(built), breath.to(glow_wave, 1.1), run_time=1.0)
    play_in(scene, t, 5, breath.to(glow_wave, 0.9), run_time=1.6)

    # --- 5. next time, and goodbye ----------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    stop(glow_wave)
    clear(scene, run_time=0.6)
    hill_g = Graph([0, -0.6, 0], x_unit=0.9, y_unit=2.0, x_range=(-5.5, 5.5), y_range=(0, 1.1), x_label="x", y_axis=False)
    wide = pm.Packet(sigma=1.8)
    hill = VGroup(hill_g.fill(wide.density, cfg.PROB, 0.3), hill_g.curve(wide.density, cfg.PROB, 5))
    nxt = txt("Next time", cfg.FONT["section"], cfg.GOLD).move_to([0, 3.0, 0])
    scene.play(FadeIn(nxt), FadeIn(hill_g.group), FadeIn(hill), run_time=0.8)
    spot = hill_g.p(1.2, 0)
    click = Dot(spot, radius=0.16, color=cfg.WHITE)
    spike = hill_g.curve(lambda x: np.exp(-((x - 1.2) ** 2) / (2 * 0.12 ** 2)), cfg.PROB, 5)
    ask = txt("catch it in one place: then what?", cfg.FONT["body"], cfg.WHITE).move_to([0, 2.1, 0])
    scene.play(FadeIn(ask), run_time=0.6)
    scene.wait(1.4)
    scene.play(Flash(spot, color=cfg.WHITE, line_length=0.4, num_lines=14), FadeIn(click, scale=2.0), run_time=0.7)
    scene.play(Transform(hill, spike), run_time=1.0)
    huh = eq("?", cfg.FONT["hero"], cfg.GOLD).move_to(hill_g.p(3.4, 0.8))
    scene.play(FadeIn(huh, scale=1.3), run_time=0.5)
    scene.wait(1.4)
    clear(scene, run_time=0.6)
    card = subscribe_card().scale(0.9).move_to([0, -0.2, 0])
    brand = txt(cfg.CHANNEL, cfg.FONT["section"], cfg.WHITE).move_to([0, 3.0, 0])
    scene.play(FadeIn(brand), FadeIn(card.thank_you, shift=DOWN * 0.1), run_time=0.7)
    scene.play(FadeIn(card.subscribe, scale=1.1), Create(card.rule), run_time=0.8)
    scene.play(FadeIn(card.tagline, shift=UP * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda left: [Indicate(card.subscribe, color=cfg.GOLD, scale_factor=1.05)])
