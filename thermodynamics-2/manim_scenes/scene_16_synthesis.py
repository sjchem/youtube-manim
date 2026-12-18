"""Scene 16 — Powerful, but incomplete. The synthesis table from
``SYNTHESIS``, two pages of three rows (words left, formula right). The one
idea: the carbon map returns with two routes of different shapes that end
on the same floor — "the route can change; ΔH between fixed endpoints
cannot". The trap, struck through: "releases energy ⇒ must happen". Two
counter-examples, drawn simply: an ice cube melting to a puddle in a warm
room (Δ_fus H = +6.01 kJ/mol, absorbs energy, yet happens) and a diamond
beside pencil lead (diamond → graphite ΔH = −1.9 kJ/mol, downhill, yet
never seen). "The energy map alone can't tell direction or speed." Then the
missing piece: entropy (ways to arrange) + enthalpy → Gibbs energy, "next
time". The subscribe card closes.
"""

from manim_scenes.lesson_flow import *
from manim_scenes.scene_01_puzzle import carbon_map

C = pm.CARBON
H = pm.HEATING


class Scene16Synthesis(Scene):
    def construct(self) -> None:
        play_scene(self)


def table_page(rows) -> VGroup:
    page = VGroup()
    for words, latex in rows:
        label = txt(words, cfg.FONT["body"], cfg.MUTED)
        formula = eq(latex, cfg.FONT["title"], cfg.ENTHALPY)
        fit_width(formula, 12.4)
        page.add(VGroup(label, formula).arrange(DOWN, buff=0.22))
    return page.arrange(DOWN, buff=0.72).to_edge(UP, buff=1.0)


def ice_cube(at, melt: ValueTracker) -> VGroup:
    """A cube that shrinks into a spreading puddle as ``melt`` goes 0 → 1."""
    def cube():
        m = melt.get_value()
        side = 1.6 * (1 - 0.85 * m)
        sq = Square(side, stroke_color=cfg.ICE, stroke_width=4, fill_color=cfg.ICE, fill_opacity=0.55)
        return sq.move_to([at[0], at[1] - 0.8 + side / 2, 0])

    def puddle():
        m = melt.get_value()
        return Ellipse(width=0.4 + 3.0 * m, height=0.12 + 0.3 * m, stroke_width=0, fill_color=cfg.WATER,
                       fill_opacity=0.6).move_to([at[0], at[1] - 0.82, 0])

    return VGroup(always_redraw(puddle), always_redraw(cube))


def gem(at) -> VGroup:
    top = Polygon([-0.7, 0.3, 0], [-0.4, 0.65, 0], [0.4, 0.65, 0], [0.7, 0.3, 0], stroke_color=cfg.ICE, stroke_width=4,
                  fill_color=cfg.ICE, fill_opacity=0.35)
    low = Polygon([-0.7, 0.3, 0], [0.7, 0.3, 0], [0, -0.75, 0], stroke_color=cfg.ICE, stroke_width=4, fill_color=cfg.ICE,
                  fill_opacity=0.22)
    return VGroup(top, low).scale(1.3).move_to(at)


def pencil(at) -> VGroup:
    body = Rectangle(width=2.8, height=0.42, stroke_width=0, fill_color=cfg.GOLD, fill_opacity=0.9)
    wood = Polygon([1.4, 0.21, 0], [2.0, 0, 0], [1.4, -0.21, 0], stroke_width=0, fill_color="#E8C89A", fill_opacity=1)
    lead = Polygon([1.82, 0.06, 0], [2.0, 0, 0], [1.82, -0.06, 0], stroke_width=0, fill_color="#4A4F55", fill_opacity=1)
    return VGroup(body, wood, lead).move_to(at)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "16", "Powerful, but incomplete")

    # --- 0. looking back ------------------------------------------------------------------------------------------------------
    head = result_label("the map we've drawn", cfg.GOLD, cfg.FONT["section"]).move_to([0, 2.55, 0])
    play_in(scene, t, 1, FadeIn(head, shift=DOWN * 0.1), run_time=0.7)

    # --- 1-2. the summary table, two pages -------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(head), run_time=0.35)
    page1 = table_page(pm.SYNTHESIS[:3])
    for row in page1:
        scene.play(FadeIn(row, shift=UP * 0.1), run_time=0.6)
        scene.wait(1.8)
    play_in(scene, t, 2, Wait(), run_time=0.3)
    beat(scene, t, 2)
    scene.play(FadeOut(page1), run_time=0.4)
    page2 = table_page(pm.SYNTHESIS[3:])
    for row in page2:
        scene.play(FadeIn(row, shift=UP * 0.1), run_time=0.6)
        scene.wait(2.6)
    play_in(scene, t, 3, Wait(), run_time=0.3)

    # --- 3. one idea: the route can change ----------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.5)
    stage, energy = carbon_map([-2.3, 0.15, 0])
    direct = energy.route([(-1.0, 0.0), (-1.0, C.burn_graphite)], cfg.CYAN)
    via = energy.route([(0.7, 0.0), (0.7, C.missing), (1.5, C.missing), (1.5, C.burn_graphite)], cfg.GOLD)
    show(scene, stage, 0.8)
    scene.play(direct.progress.to(stage, 1.0), via.progress.to(stage, 1.0, rate_func=linear), run_time=2.4)
    idea = VGroup(txt("the route can change", cfg.FONT["body"], cfg.WHITE), txt("ΔH between fixed", cfg.FONT["body"], cfg.ENTHALPY),
                  txt("endpoints cannot", cfg.FONT["body"], cfg.ENTHALPY)).arrange(DOWN, buff=0.25).move_to([4.8, 0.4, 0])
    play_in(scene, t, 4, FadeIn(idea, shift=UP * 0.1), run_time=0.7)

    # --- 4. the trap; ice melts anyway ---------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stage, 0.5, FadeOut(idea))
    trap = txt("releases energy ⇒ must happen", cfg.FONT["section"], cfg.WHITE).move_to([0, 2.4, 0])
    fit_width(trap, 12.0)
    scene.play(FadeIn(trap, shift=UP * 0.1), run_time=0.6)
    scene.play(Create(strike(trap, cfg.RED)), run_time=0.5)
    melt = ValueTracker(0.0)
    cube = ice_cube([-3.4, -0.4, 0], melt)
    room = txt("a warm room", cfg.FONT["body"], cfg.HOT).move_to([-3.4, 1.0, 0])
    scene.play(FadeIn(cube), FadeIn(room), run_time=0.6)
    scene.play(melt.animate.set_value(1.0), run_time=3.4, rate_func=linear)
    fus = VGroup(eq(rf"\Delta_{{\mathrm{{fus}}}}H=+{fx(H.fusion, 2)}\ \mathrm{{kJ\,mol^{{-1}}}}", cfg.FONT["section"], cfg.UPHILL),
                 txt("absorbs energy, yet happens", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.3).move_to([3.0, -0.2, 0])
    fit_width(fus, 7.0)
    play_in(scene, t, 5, FadeIn(fus, shift=UP * 0.1), run_time=0.7)

    # --- 5. diamond stays diamond ------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    for m in cube:
        m.clear_updaters()
    scene.play(FadeOut(cube), FadeOut(room), FadeOut(fus), run_time=0.4)
    stone = gem([-4.9, -0.2, 0])
    lead = pencil([-1.3, -0.2, 0]).scale(0.8)
    arrow = Arrow([-3.7, -0.2, 0], [-2.8, -0.2, 0], buff=0, color=cfg.MUTED, stroke_width=6)
    cross = cross_mark().scale(0.6).move_to(arrow).shift(UP * 0.5)
    scene.play(FadeIn(stone), FadeIn(lead), GrowArrow(arrow), run_time=0.8)
    dg = VGroup(eq(rf"\Delta H={rd.kj_tex(pm.DIAMOND_TO_GRAPHITE)}\ \mathrm{{mol^{{-1}}}}", cfg.FONT["section"], cfg.DOWNHILL),
                txt("downhill, yet never seen", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.3).move_to([4.0, -0.2, 0])
    fit_width(dg, 5.6)
    scene.play(FadeIn(dg, shift=UP * 0.1), FadeIn(cross), run_time=0.7)
    scene.wait(2.0)
    cant = chip("the map can't tell direction or speed", cfg.GOLD, cfg.FONT["body"]).move_to([0, -2.6, 0])
    fit_width(cant, 12.0)
    play_in(scene, t, 6, FadeIn(cant, shift=UP * 0.1), run_time=0.6)

    # --- 6. what is missing: entropy → Gibbs -----------------------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.5)
    ways = VGroup(txt("how many ways can the", cfg.FONT["body"], cfg.WHITE), txt("molecules arrange themselves?", cfg.FONT["body"], cfg.WHITE))
    ways.arrange(DOWN, buff=0.2).move_to([0, 2.4, 0])
    scene.play(FadeIn(ways, shift=UP * 0.1), run_time=0.7)
    scene.wait(1.6)
    combo = VGroup(chip("entropy  S", cfg.CYAN, cfg.FONT["section"]), eq("+", cfg.FONT["title"], cfg.WHITE),
                   chip("enthalpy  H", cfg.ENTHALPY, cfg.FONT["section"]), eq(r"\longrightarrow", cfg.FONT["title"], cfg.WHITE),
                   chip("Gibbs energy  G", cfg.GREEN, cfg.FONT["section"])).arrange(RIGHT, buff=0.35).move_to([0, 0.4, 0])
    fit_width(combo, 13.4)
    scene.play(FadeIn(combo[0], shift=UP * 0.1), run_time=0.6)
    scene.wait(1.2)
    scene.play(FadeIn(combo[1:], shift=UP * 0.1), run_time=0.8)
    nxt = txt("the direction of change: next time", cfg.FONT["body"], cfg.GOLD).move_to([0, -1.6, 0])
    scene.play(FadeIn(nxt, shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 7, Wait(), run_time=0.3)

    # --- 7. subscribe ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    clear(scene, run_time=0.5)
    card = subscribe_card()
    scene.play(FadeIn(card, scale=1.04), run_time=0.9)
    finish(scene, t, fill=lambda left: [card.subscribe.animate(rate_func=there_and_back).scale(1.04)])
