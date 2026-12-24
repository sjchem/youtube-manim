"""Scene 12 — Why does iron rust?

A rusty iron nail grows brown patches; caption "bare iron · damp air".

The iron surface in cross-section (``CorrosionView``, wide): three rows of iron
atoms under a blue water film with salmon O₂; labels "iron", "water film",
"dissolved O₂"; note "schematic, slowed down".

The anode: one iron atom lifts out as an amber Fe²⁺ (``tau`` 0 → 0.3) and two
gold electrons appear in the metal beneath it; "anode" and the half-reaction
Fe → Fe²⁺ + 2e⁻ from ``bm.RUST`` in coral.

Predict (paused): "where do the electrons go? not through the water" with a
countdown. They run through the metal to another spot, where OH⁻ (purple)
forms: "cathode" and O₂ + 2H₂O + 4e⁻ → 4OH⁻ (``bm.RUST``) in cyan. Chips
"the metal is the wire" and "the water is the electrolyte".

Fe²⁺ and OH⁻ meet in the film; red-brown flakes settle: Fe²⁺ + 2OH⁻ → Fe(OH)₂
(``bm.RUST.product``), then "→ oxidises further → rust: Fe₂O₃·xH₂O and
oxyhydroxides"; note "acidic conditions · 2Fe + O₂ + 4H⁺ → 2Fe²⁺ + 2H₂O".

More events: the pit deepens while flakes pile up loose; chip "rust: porous,
flaky, not protective".
"""

from manim_scenes.lesson_flow import *


class Scene12Rust(Scene):
    def construct(self) -> None:
        play_scene(self)


def rusty_nail(at) -> VGroup:
    shaft = Polygon([-2.6, 0.18, 0], [2.0, 0.18, 0], [2.7, 0, 0], [2.0, -0.18, 0], [-2.6, -0.18, 0],
                    stroke_color="#C3CED6", stroke_width=2, fill_color=cfg.IRON_METAL, fill_opacity=1)
    head = RoundedRectangle(width=0.3, height=1.2, corner_radius=0.08, stroke_color="#C3CED6", stroke_width=2,
                            fill_color=cfg.IRON_METAL, fill_opacity=1).move_to([-2.7, 0, 0])
    rng = np.random.default_rng(cfg.SEED + 120)
    spots = VGroup(*[Ellipse(width=rng.uniform(0.25, 0.6), height=rng.uniform(0.15, 0.3), stroke_width=0,
                             fill_color=cfg.RUST, fill_opacity=0.0).move_to([rng.uniform(-2.4, 2.0),
                                                                            rng.uniform(-0.1, 0.1), 0])
                     for _ in range(14)])
    group = VGroup(head, shaft, spots).move_to(at)
    group.spots = spots
    return group


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "12", "Why does iron rust?")
    Rs = bm.RUST

    # --- 0. a nail in damp air --------------------------------------------------------------------------------------
    nail = rusty_nail([0, 0.2, 0])
    nail.scale(1.5)
    scene.play(FadeOut(head), FadeIn(nail), run_time=0.6)
    damp = note("bare iron · damp air").move_to([0, -1.6, 0])
    scene.play(FadeIn(damp), run_time=0.4)
    play_in(scene, t, 1, LaggedStart(*[s.animate.set_fill(opacity=0.9) for s in nail.spots], lag_ratio=0.12),
            run_time=3.6)

    # --- 1. zoom in: the lattice under a water film -------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(nail, scale=2.0), FadeOut(damp), run_time=0.6)
    tau = ValueTracker(0.0)
    view = CorrosionView(tau, at=[0, -0.9, 0], width=12.8, events=10, spacing=0.5, film=1.6, r=0.24)
    scene.play(FadeIn(view), run_time=0.8)
    tags = VGroup(txt("iron", cfg.FONT["small"], cfg.IRON_METAL).move_to([-5.7, -2.75, 0]),
                  txt("water film", cfg.FONT["small"], cfg.WATER_O).move_to([5.2, 1.15, 0]),
                  txt("dissolved O₂", cfg.FONT["small"], cfg.OXYGEN).move_to([-4.9, 1.15, 0]))
    slow = note("schematic, slowed down").move_to([0, 3.35, 0])
    scene.play(LaggedStart(*[FadeIn(x) for x in tags], lag_ratio=0.4), FadeIn(slow), run_time=1.4)

    # --- 2. the anode: iron gives up two electrons ------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(tags), run_time=0.4)
    scene.play(tau.animate.set_value(0.32), run_time=3.0, rate_func=linear)
    an = view.anode_point()
    an_t = txt("anode", cfg.FONT["body"], cfg.ANODIC).move_to([an[0], 1.5, 0])
    an_rx = reaction(Rs.anode_l, Rs.anode_r, cfg.FONT["body"], cfg.ANODIC).next_to(an_t, UP, buff=0.25)
    scene.play(FadeIn(an_t), FadeIn(an_rx), run_time=0.6)
    play_in(scene, t, 3, Indicate(an_t, color=cfg.ANODIC), run_time=0.8)

    # --- 3. predict: where do the electrons go? --------------------------------------------------------------------
    beat(scene, t, 3)
    ask = lines("where do the electrons go?", "not through the water", color=cfg.GOLD, size=cfg.FONT["small"])
    ask.move_to([3.6, 2.2, 0])
    scene.play(FadeOut(slow), FadeIn(ask), run_time=0.5)
    left = time_left(scene, t, 4)
    if left > 3.4:
        scene.wait(left - 3.3)
    countdown(scene, [3.6, -3.2, 0], 3)

    # --- 4. through the metal to a cathode; OH⁻ forms ----------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(ask), run_time=0.3)
    scene.play(tau.animate.set_value(0.95), run_time=3.0, rate_func=linear)
    ca = view.cathode_point()
    ca_t = txt("cathode", cfg.FONT["body"], cfg.CATHODIC).move_to([ca[0], 1.5, 0])
    ca_rx = reaction(Rs.cathode_l, Rs.cathode_r, cfg.FONT["body"], cfg.CATHODIC).next_to(ca_t, UP, buff=0.25)
    fit_width(ca_rx, 6.4)
    scene.play(FadeIn(ca_t), FadeIn(ca_rx), tau.animate.set_value(1.25), run_time=1.0, rate_func=linear)
    wire = chip("the metal is the wire", cfg.ELECTRON, cfg.FONT["small"]).move_to([-3.4, -3.3, 0])
    ely = chip("the water is the electrolyte", cfg.ELECTROLYTE, cfg.FONT["small"]).move_to([3.4, -3.3, 0])
    scene.play(FadeIn(wire, shift=UP * 0.1), tau.animate.set_value(1.6), run_time=1.6, rate_func=linear)
    scene.play(FadeIn(ely, shift=UP * 0.1), tau.animate.set_value(2.0), run_time=1.6, rate_func=linear)
    play_in(scene, t, 5, tau.animate.set_value(2.6), run_time=3.0, rate_func=linear)

    # --- 5. Fe²⁺ + OH⁻ → Fe(OH)₂ → rust ------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(an_t), FadeOut(an_rx), FadeOut(ca_t), FadeOut(ca_rx), FadeOut(wire), FadeOut(ely), run_time=0.5)
    prod = reaction(Rs.product_l, Rs.product_r, cfg.FONT["body"], cfg.FE_ION).move_to([0, 2.55, 0])
    scene.play(FadeIn(prod, shift=DOWN * 0.1), tau.animate.set_value(3.2), run_time=1.4, rate_func=linear)
    then = txt("→ oxidises further → rust: Fe₂O₃·xH₂O and oxyhydroxides", cfg.FONT["small"], cfg.RUST)
    then.move_to([0, 1.6, 0])
    fit_width(then, 13.6)
    scene.play(FadeIn(then), tau.animate.set_value(4.0), run_time=2.6, rate_func=linear)
    acidic = note("acidic conditions · 2Fe + O₂ + 4H⁺ → 2Fe²⁺ + 2H₂O").move_to([0, -3.3, 0])
    play_in(scene, t, 6, FadeIn(acidic), tau.animate.set_value(4.8), run_time=3.0, rate_func=linear)

    # --- 6. rust is porous and flaky: the attack goes on ---------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(prod), FadeOut(then), FadeOut(acidic), tau.animate.set_value(5.2), run_time=0.6, rate_func=linear)
    flaky = chip("rust: porous, flaky, not protective", cfg.RUST, cfg.FONT["body"]).move_to([0, 2.6, 0])
    scene.play(FadeIn(flaky, shift=DOWN * 0.1), tau.animate.set_value(5.7), run_time=1.0, rate_func=linear)
    goes = note("water and oxygen keep reaching fresh metal").move_to([0, -3.3, 0])
    scene.play(FadeIn(goes), tau.animate.set_value(6.4), run_time=2.6, rate_func=linear)
    finish(scene, t, fill=lambda s: [tau.animate(rate_func=linear).set_value(6.4 + 0.25 * s)])
