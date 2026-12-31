"""Scene 08 — Flip it over.

A coral card "R" flips over (a turn about the vertical) and comes back blue:
"G = 1/R", "conductance"; beneath it "unit: siemens, 1 S = 1 Ω⁻¹". A second
card flips "ρ" into "κ = 1/ρ", "conductivity". Then the pair of lines
G = κ A / l and κ = G l / A (two lines, no more).

Three projected boxes of the same 0.010 M KCl (``column_stage`` × 3:
``cm.COLUMN``, ``cm.LONG``, ``cm.WIDE``) side by side: R = 710 Ω, 1420 Ω,
355 Ω underneath, then one κ for all three, 1.408 mS/cm (κ = l / (R A),
checked in the model). Last: two chips — "R and G: the apparatus" and "κ:
the solution (at a given concentration and temperature)".
"""

from manim_scenes.lesson_flow import *


class Scene08Conductivity(Scene):
    def construct(self) -> None:
        play_scene(self)


def card(latex: str, color: str, width: float = 3.4, height: float = 2.2) -> VGroup:
    frame = RoundedRectangle(width=width, height=height, corner_radius=0.25, stroke_color=color, stroke_width=4,
                             fill_color=cfg.PANEL, fill_opacity=0.95)
    body = eq(latex, cfg.FONT["hero"], color).move_to(frame)
    group = VGroup(frame, body)
    group.frame, group.body = frame, body
    return group


def flip(scene: Scene, old: VGroup, new: VGroup, run_time: float = 1.2) -> None:
    """Turn a card edge-on, swap its face, turn it back."""
    new.move_to(old).stretch(0.02, 0)
    scene.play(old.animate.stretch(0.02, 0), run_time=run_time / 2, rate_func=rush_into)
    scene.remove(old)
    scene.add(new)
    scene.play(new.animate.stretch(50.0, 0), run_time=run_time / 2, rate_func=rush_from)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "08", "Flip it over")
    C = cm.COLUMN

    # --- 0. ask the other way round ------------------------------------------------------------------------------------------
    r_card = card("R", cfg.RESIST).move_to([-3.6, 0.6, 0])
    r_name = txt("resistance: how hard?", cfg.FONT["body"], cfg.RESIST).next_to(r_card, DOWN, buff=0.4)
    scene.play(FadeIn(r_card, scale=0.95), FadeIn(r_name), run_time=0.9)
    ease_q = txt("ask instead: how easily?", cfg.FONT["body"], cfg.GOLD).move_to([3.4, 0.6, 0])
    play_in(scene, t, 1, FadeIn(ease_q, shift=LEFT * 0.1), run_time=0.7)

    # --- 1. conductance G = 1/R, in siemens ----------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(ease_q), FadeOut(r_name), run_time=0.4)
    g_card = card(r"G = \tfrac{1}{R}", cfg.CONDUCT, width=4.4)
    flip(scene, r_card, g_card)
    g_name = txt("conductance", cfg.FONT["body"], cfg.CONDUCT).next_to(g_card, DOWN, buff=0.4)
    scene.play(FadeIn(g_name), run_time=0.5)
    unit = VGroup(txt("unit: the siemens", cfg.FONT["body"], cfg.WHITE),
                  eq(r"1\ \mathrm{S} = 1\ \Omega^{-1}", cfg.FONT["section"], cfg.CONDUCT)).arrange(DOWN, buff=0.3)
    unit.move_to([3.4, 0.6, 0])
    play_in(scene, t, 2, FadeIn(unit, shift=UP * 0.1), run_time=0.8)

    # --- 2. conductivity κ = 1/ρ ------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(unit), VGroup(g_card, g_name).animate.shift(UP * 0.0), run_time=0.4)
    rho_card = card(r"\rho", cfg.RESIST).move_to([3.4, 0.6, 0])
    scene.play(FadeIn(rho_card, scale=0.95), run_time=0.6)
    k_card = card(r"\kappa = \tfrac{1}{\rho}", cfg.CONDUCT, width=4.4)
    flip(scene, rho_card, k_card, run_time=1.0)
    k_name = txt("conductivity", cfg.FONT["body"], cfg.CONDUCT).next_to(k_card, DOWN, buff=0.4)
    play_in(scene, t, 3, FadeIn(k_name), run_time=0.5)

    # --- 3. G = κ A/l, κ = G l/A ---------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(g_card, g_name, k_card, k_name)), run_time=0.5)
    pair = VGroup(eq(r"G = \kappa\,\frac{A}{l}", cfg.FONT["title"], cfg.CONDUCT),
                  eq(r"\kappa = G\,\frac{l}{A}", cfg.FONT["title"], cfg.CONDUCT)).arrange(DOWN, buff=0.7)
    pair.move_to([0, 0.4, 0])
    scene.play(FadeIn(pair[0], shift=UP * 0.1), run_time=0.8)
    scene.wait(2.2)
    turn = txt("turn it around", cfg.FONT["small"], cfg.MUTED).next_to(pair[1], RIGHT, buff=0.5)
    play_in(scene, t, 4, FadeIn(pair[1], shift=UP * 0.1), FadeIn(turn), run_time=0.8)

    # --- 4. three boxes, three resistances, one κ ---------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(pair), FadeOut(turn), run_time=0.5)
    boxes = []
    for x, model in zip((-4.7, -0.2, 4.6), (cm.COLUMN, cm.LONG, cm.WIDE)):
        st, ns = column_stage(at=[x, 1.65, 0], zoom=0.72, unit=2.3, yaw=-0.55, pitch=0.3, ions=10)
        ns.length.value, ns.area.value = model.length, model.area
        boxes.append((st, ns, model))
    for st, _, _ in boxes:
        st.presence = 0.0
        st.refresh()
        scene.add(st)
    scene.play(*[st.fade(st, 1.0) for st, _, _ in boxes], run_time=0.9)
    rs = VGroup(*[eq(rf"R = {m.r:.0f}\ \Omega", cfg.FONT["body"], cfg.RESIST).move_to([x, -0.6, 0])
                  for (_, _, m), x in zip(boxes, (-4.7, -0.2, 4.6))])
    scene.play(LaggedStart(*[FadeIn(r, shift=UP * 0.1) for r in rs], lag_ratio=0.3), run_time=1.4)
    scene.wait(1.2)
    values = {round(m.length / (m.r * m.area) * 1e3, 3) for _, _, m in boxes}       # one value, checked in the model
    kappa = eq(rf"\kappa = {values.pop():.3f}\ \mathrm{{mS/cm}}", cfg.FONT["section"], cfg.CONDUCT).move_to([0, -1.7, 0])
    feeds = Brace(rs, DOWN, buff=0.12, color=cfg.CONDUCT)
    kappa.next_to(feeds, DOWN, buff=0.15)
    ks = VGroup(kappa)
    scene.play(GrowFromCenter(feeds), run_time=0.8)
    scene.play(FadeIn(kappa, scale=1.05), run_time=0.6)
    one = chip("same solution: one conductivity", cfg.CONDUCT, cfg.FONT["body"]).move_to([0, -2.85, 0])
    play_in(scene, t, 5, FadeIn(one, shift=UP * 0.1), run_time=0.7)

    # --- 5. apparatus vs solution ------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(one), FadeOut(feeds), run_time=0.4)
    app = chip("R and G: the apparatus", cfg.RESIST, cfg.FONT["body"]).move_to([-4.0, -2.85, 0])
    solu_text = VGroup(txt("conductivity: the solution", cfg.FONT["body"], cfg.CONDUCT),
                       txt("at a given concentration and temperature", cfg.FONT["tiny"], cfg.MUTED)).arrange(DOWN, buff=0.1)
    solu = VGroup(RoundedRectangle(width=solu_text.width + 0.6, height=solu_text.height + 0.3, corner_radius=0.22,
                                   stroke_color=cfg.CONDUCT, stroke_width=3, fill_color=cfg.PANEL, fill_opacity=0.92),
                  solu_text).move_to([3.6, -2.85, 0])
    scene.play(FadeIn(app, shift=UP * 0.1), Indicate(rs, color=cfg.GOLD, scale_factor=1.03), run_time=0.9)
    scene.play(FadeIn(solu, shift=UP * 0.1), Indicate(ks, color=cfg.GOLD, scale_factor=1.03), run_time=0.9)
    finish(scene, t, fill=lambda left_s: [*[a for st, _, _ in boxes for a in st.turn(yaw=-0.35)]])
