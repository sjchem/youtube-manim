"""Scene 06 — The proton relay.

Horizontal bars of how fast each ion drifts in the same field (mobility ∝ λ°,
``cm.LAMBDA0``): Li⁺, Na⁺, K⁺ short, H⁺ shooting off to the right; "H⁺ ≈ 7 ×
Na⁺" (``cm.FAST.h_over_na``); "how?".

A chain of six water molecules (``RelayChain`` over ``cm.RELAY``): oxygens,
solid O–H bonds, dashed hydrogen bonds ("hydrogen bonds"). The first oxygen
carries a third hydrogen and a green glow with a +: "H₃O⁺ · hydronium". The
relay runs: each hydronium passes its forward proton (salmon, in flight) over
a hydrogen bond to the next oxygen; the + glow jumps one oxygen per hop to the
end of the chain. Two arrows under it: a long green one "the charge: whole
chain" and a short salmon one "each proton: one short hop". Names: "Grotthuss
mechanism · 1806" and "OH⁻ relays too: ≈ 2.6 × Cl⁻" (``cm.FAST.oh_over_cl``).

Last: the relay runs again while a hydrated Na⁺ (``RaceLane("Na")``) crawls
along beneath it carrying its shell: chips "relay" vs "carry the shell".
"""

from manim_scenes.lesson_flow import *


class Scene06Relay(Scene):
    def construct(self) -> None:
        play_scene(self)


def speed_bars(ions, at, length: float) -> VGroup:
    """Horizontal bars ∝ λ° (mobility for |z| = 1), names on the left."""
    rows = VGroup()
    top = max(cm.LAMBDA0[i] for i in ions)
    colors = {"H": cfg.PROTON, "Li": cfg.LITHIUM, "Na": cfg.SODIUM, "K": cfg.POTASSIUM, "OH": cfg.HYDROXIDE,
              "Cl": cfg.CHLORIDE}
    tex = {"H": "H^{+}", "Li": "Li^{+}", "Na": "Na^{+}", "K": "K^{+}", "OH": "OH^{-}", "Cl": "Cl^{-}"}
    for ion in ions:
        name = chem(tex[ion], cfg.FONT["body"], colors[ion])
        bar = Rectangle(width=max(length * cm.LAMBDA0[ion] / top, 0.05), height=0.42, stroke_width=0,
                        fill_color=colors[ion], fill_opacity=0.85)
        row = VGroup(name, bar)
        name.move_to(ORIGIN, aligned_edge=RIGHT)
        bar.next_to([0.25, 0, 0], RIGHT, buff=0)
        rows.add(row)
    rows.arrange(DOWN, buff=0.38, aligned_edge=LEFT)
    for r in rows:
        r[0].move_to([rows.get_left()[0] + 0.9, r[0].get_y(), 0], aligned_edge=RIGHT)
        r[1].next_to([rows.get_left()[0] + 1.15, r[1].get_y(), 0], RIGHT, buff=0)
    rows.move_to(at)
    return rows


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "06", "The proton relay")
    F, R = cm.FAST, cm.RELAY

    # --- 0. one ion breaks the rules ------------------------------------------------------------------------------------------
    bars = speed_bars(("Li", "Na", "K", "H"), [0.2, 0.3, 0], 10.0)
    head = txt("drift speed in the same field", cfg.FONT["small"], cfg.MUTED).next_to(bars, UP, buff=0.35)
    scene.play(FadeIn(head), *[FadeIn(r[0]) for r in bars], *[GrowFromEdge(r[1], LEFT) for r in bars[:3]], run_time=0.9)
    scene.play(GrowFromEdge(bars[3][1], LEFT), run_time=1.2)
    fast = eq_chip(rf"\mathrm{{H^{{+}}}} \approx {F.h_over_na:.0f}\times\,\mathrm{{Na^{{+}}}}", cfg.PROTON,
                   cfg.FONT["section"]).move_to([3.4, -2.5, 0])
    scene.play(FadeIn(fast, shift=UP * 0.1), run_time=0.6)
    how = txt("how?", cfg.FONT["section"], cfg.GOLD).move_to([-3.2, -2.5, 0])
    play_in(scene, t, 1, FadeIn(how), run_time=0.6)

    # --- 1. a hydrogen-bonded chain with one extra proton ------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.5)
    clock = ValueTracker(0.0)
    unit = 1.35
    chain = RelayChain(clock.get_value, at=[0, 0.7, 0], unit=unit)
    scene.play(FadeIn(chain), run_time=1.0)
    hb = chain.hbonds[2]
    hb_tag = txt("hydrogen bonds", cfg.FONT["small"], cfg.MUTED).next_to(hb, UP, buff=0.75)
    hb_arrow = Arrow(hb_tag.get_bottom(), hb.get_center() + UP * 0.08, buff=0.08, color=cfg.MUTED, stroke_width=4,
                     max_tip_length_to_length_ratio=0.3)
    scene.play(FadeIn(hb_tag), GrowArrow(hb_arrow), run_time=0.7)
    scene.wait(2.5)
    hyd = VGroup(chem("H_3O^{+}", cfg.FONT["body"], cfg.HYDRONIUM), txt("hydronium", cfg.FONT["small"], cfg.HYDRONIUM))
    hyd.arrange(DOWN, buff=0.12).next_to(chain.oxygens[0], DOWN, buff=0.95)
    scene.play(Indicate(chain.glow, color=cfg.HYDRONIUM, scale_factor=1.15), FadeIn(hyd, shift=UP * 0.1), run_time=1.0)
    schem = note("schematic · slowed down", cfg.MUTED, cfg.FONT["small"]).move_to([0, -3.2, 0])
    play_in(scene, t, 2, FadeIn(schem), run_time=0.5)

    # --- 2. watch the relay -----------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(hb_tag), FadeOut(hb_arrow), FadeOut(hyd), run_time=0.4)
    run = time_left(scene, t, 3)
    scene.play(clock.animate.set_value(3.0), run_time=run - 0.2, rate_func=linear)

    # --- 3. no proton travels far; the charge does --------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(clock.animate.set_value(R.hops), run_time=3.6, rate_func=linear)
    y = -1.25
    whole = flow_arrow(chain.p([R.oxygen(0)[0], 0]) * [1, 0, 0] + [0, y, 0],
                       chain.p([R.oxygen(R.hops)[0], 0]) * [1, 0, 0] + [0, y, 0], cfg.HYDRONIUM)
    whole_tag = txt("the + charge: the whole chain", cfg.FONT["small"], cfg.HYDRONIUM).next_to(whole, DOWN, buff=0.2)
    hop = R.proton_travel(0) * unit
    a0 = chain.p(R.oxygen(2) + np.array([R.oh, 0.0]))[0]
    short = flow_arrow([a0, y - 1.5, 0], [a0 + hop, y - 1.5, 0], cfg.PROTON)
    short_tag = txt("each proton: one short hop", cfg.FONT["small"], cfg.PROTON).next_to(short, RIGHT, buff=0.3)
    scene.play(FadeOut(schem), FadeIn(whole), FadeIn(whole_tag), run_time=0.7)
    scene.play(FadeIn(short), FadeIn(short_tag), run_time=0.7)
    play_in(scene, t, 4, Indicate(short_tag, color=cfg.GOLD, scale_factor=1.05), run_time=0.8)

    # --- 4. a name, and hydroxide ---------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(whole, whole_tag, short, short_tag)), run_time=0.5)
    name = chip(f"the Grotthuss mechanism · {cm.GROTTHUSS_YEAR}", cfg.GOLD, cfg.FONT["body"]).move_to([0, -1.5, 0])
    scene.play(FadeIn(name, shift=UP * 0.1), run_time=0.8)
    scene.wait(2.5)
    oh = VGroup(chem("OH^{-}", cfg.FONT["body"], cfg.HYDROXIDE),
                txt(f"relays too: ≈ {F.oh_over_cl:.1f} × as fast as", cfg.FONT["body"], cfg.WHITE),
                chem("Cl^{-}", cfg.FONT["body"], cfg.CHLORIDE)).arrange(RIGHT, buff=0.25).move_to([0, -2.65, 0])
    play_in(scene, t, 5, FadeIn(oh, shift=UP * 0.1), run_time=0.8)

    # --- 5. relay vs vehicle --------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(name), FadeOut(oh), chain.animate.shift(UP * 0.6), run_time=0.6)
    clock.set_value(0.0)
    crawl = ValueTracker(0.0)
    na = RaceLane("Na", crawl.get_value, y=-1.64, x0=chain.p(R.oxygen(0))[0], speed=0.6 * R.spacing * unit / 3.0,
                  px_per_pm=0.0045)
    na_tag = VGroup(chem("Na^{+}", cfg.FONT["body"], cfg.SODIUM), txt("carries its shell", cfg.FONT["small"], cfg.SODIUM))
    na_tag.arrange(RIGHT, buff=0.25).move_to([-3.9, -.18, 0])
    relay_tag = VGroup(chem("H^{+}", cfg.FONT["body"], cfg.HYDRONIUM), txt("relay", cfg.FONT["small"], cfg.HYDRONIUM))
    relay_tag.arrange(RIGHT, buff=0.25).move_to([-3.9, 2.55, 0])
    scene.play(FadeIn(na), FadeIn(na_tag), FadeIn(relay_tag), run_time=0.7)
    go = 4.5
    scene.play(clock.animate.set_value(R.hops), crawl.animate.set_value(go), run_time=go, rate_func=linear)
    two = chip("more than one way to move charge", cfg.WHITE, cfg.FONT["body"]).move_to([0, -3.05, 0])
    scene.play(FadeIn(two, shift=UP * 0.1), crawl.animate.increment_value(0.8), run_time=0.8, rate_func=linear)
    finish(scene, t, fill=lambda left_s: [crawl.animate(rate_func=linear).increment_value(left_s)])
