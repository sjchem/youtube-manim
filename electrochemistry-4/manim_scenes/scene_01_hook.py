"""Scene 01 — Turning electricity into matter.

A projected 3D glass bath with a metal bench supply and blue copper sulfate (``plating_bath``): a dull
grey key hangs on the left, a copper bar stands on the right, and a small DC
supply badge sits on the wire between them. Gold electrons start round the
wire; the key's grey crossfades to copper as the stage turns slowly. Note:
"the copper comes from the solution and the bar: no new atoms".

Zoom "× 10⁹" ("schematic · slowed down"): a ``DepositView`` cut through the key's surface. Two hydrated
Cu²⁺ ions drift down; two gold electrons rise out of the metal into each; the
water shell fades; each becomes a copper atom in the top row.

Montage, one card at a time: a ``Voltameter`` filling 2 : 1 ("water → H₂ + O₂")
and a ``SmelterCell`` ("alumina → aluminium").

The challenge (``em.PLATING``): an ``Ammeter`` at 2.00 A, a ``ClockFace``
sweeping 20 minutes, "→ ? g of copper", "without weighing?". Then "count
electrons", the title card "Electrolysis · How Electricity Transforms Matter",
the series line and the channel name.
"""

from manim_scenes.lesson_flow import *


class Scene01Hook(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "01", None)
    P = em.PLATING

    # --- 0. a key in a blue bath, wired to a supply --------------------------------------------------------------------------
    coat = Knob(0.0)
    bath, ns = plating_bath([0.0, -.21, 0], coat=coat, zoom=1.55, yaw=0.18, pitch=0.22)
    for part in ns.supply:
        part.presence = 0.0
    show(scene, bath, 1.0)
    key_t = ns.label(txt("key", cfg.FONT["body"], cfg.WHITE), ns.key_point, LEFT * 2.88)
    bar_t = ns.label(txt("copper bar", cfg.FONT["body"], cfg.COPPER), ns.anode_point, RIGHT * 4.05)
    sol_t = ns.label(txt("copper sulfate solution", cfg.FONT["small"], cfg.COPPER_ION), [0.0, -1.45, 0], DOWN * 1.06)
    scene.play(bath.fade(key_t, 1.0), bath.fade(bar_t, 1.0), bath.fade(sol_t, 1.0), run_time=0.8)
    scene.wait(2.2)
    scene.play(*[bath.fade(part, 1.0) for part in ns.supply], run_time=0.7)
    play_in(scene, t, 1, ns.flow.to(bath, 1.0), *bath.turn(yaw=0.28), run_time=2.0)

    # --- 1. the key turns copper -----------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(bath.fade(sol_t, 0.0), run_time=0.4)
    scene.play(coat.to(bath, 1.0), *bath.turn(yaw=0.42), run_time=6.0, rate_func=smooth)
    real = lines("copper comes from", "the solution", "and the bar:", "no new atoms", color=cfg.MUTED,
                 size=cfg.FONT["tiny"]).move_to([-5.5, 1.3, 0])
    play_in(scene, t, 2, FadeIn(real), run_time=0.6)

    # --- 2. zoom in a billion times ------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, bath, 0.7, FadeOut(real))
    u = ValueTracker(0.0)
    view = DepositView(u.get_value, at=[0, -1.1, 0], cols=11, rows=3, r=0.3, events=2, z=2)
    zoom = VGroup(txt("× 1 000 000 000", cfg.FONT["small"], cfg.MUTED),
                  note("schematic · slowed down", cfg.MUTED, cfg.FONT["tiny"])).arrange(DOWN, buff=0.12)
    zoom.move_to([-4.6, 3.15, 0])
    metal = txt("copper metal", cfg.FONT["small"], cfg.COPPER).move_to([0, -2.75, 0])
    scene.play(FadeIn(view), FadeIn(zoom), FadeIn(metal), run_time=0.8)
    ion_t = chem(r"\mathrm{Cu^{2+}}", cfg.FONT["body"], cfg.COPPER_ION).next_to(view.starts[0], RIGHT, buff=0.45)
    scene.play(FadeIn(ion_t), run_time=0.5)
    scene.play(u.animate.set_value(0.4), run_time=2.0, rate_func=linear)
    scene.play(FadeOut(ion_t), run_time=0.3)
    e_t = eq(r"2e^-", cfg.FONT["body"], cfg.ELECTRON).move_to(view.sites[0] + RIGHT * 1.5 + DOWN * 0.15)
    scene.play(u.animate.set_value(0.72), FadeIn(e_t), run_time=1.8, rate_func=linear)
    scene.play(u.animate.set_value(1.0), run_time=1.2, rate_func=linear)
    scene.play(FadeOut(e_t), run_time=0.3)
    play_in(scene, t, 3, u.animate.set_value(2.0), run_time=3.6, rate_func=linear)

    # --- 3. the same trick: water and aluminium -----------------------------------------------------------------------------------
    beat(scene, t, 3)
    view.clear_updaters()
    scene.play(FadeOut(VGroup(view, zoom, metal)), run_time=0.5)
    gas_t = ValueTracker(0.0)
    gas_t.add_updater(lambda m, dt: m.increment_value(0.16 * dt))
    volt = Voltameter(gas_t.get_value, at=[-3.7, 0.75, 0], tube_h=3.1)
    water_t = txt("water → hydrogen + oxygen", cfg.FONT["small"], cfg.WHITE).move_to([-3.7, -2.9, 0])
    scene.add(gas_t)
    scene.play(FadeIn(volt), FadeIn(water_t), run_time=0.8)
    scene.wait(3.4)
    pot = SmelterCell(at=[3.7, 0.0, 0], w=5.6, h=3.0)
    al_t = txt("alumina → aluminium", cfg.FONT["small"], cfg.ALUMINIUM).move_to([3.7, -2.9, 0])
    play_in(scene, t, 4, FadeIn(pot), FadeIn(al_t), run_time=0.9)

    # --- 4. the challenge ----------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.6)
    mins = ValueTracker(0.0)
    meter = Ammeter(lambda: P.current, at=[-4.6, 0.7, 0], top=5)
    clock = ClockFace(mins.get_value, at=[-1.2, 0.7, 0], radius=1.15)
    amps_t = txt(f"{rd.fixed(P.current, 2)} A", cfg.FONT["body"], cfg.CHARGE).next_to(meter, DOWN, buff=0.3)
    mins_t = txt(f"{rd.fixed(P.minutes)} min", cfg.FONT["body"], cfg.GOLD).next_to(clock, DOWN, buff=0.3)
    scene.play(FadeIn(meter), FadeIn(amps_t), run_time=0.7)
    scene.play(FadeIn(clock), run_time=0.5)
    scene.play(mins.animate.set_value(P.minutes), FadeIn(mins_t), run_time=2.4, rate_func=smooth)
    arrow = Arrow([0.6, 0.7, 0], [2.0, 0.7, 0], buff=0, color=cfg.MUTED, stroke_width=7)
    ask = VGroup(txt("? g", cfg.FONT["hero"], cfg.COPPER), txt("of copper", cfg.FONT["body"], cfg.COPPER))
    ask.arrange(DOWN, buff=0.25).move_to([4.3, 0.7, 0])
    scene.play(GrowArrow(arrow), FadeIn(ask, shift=LEFT * 0.1), run_time=0.9)
    weigh = txt("…without weighing anything?", cfg.FONT["body"], cfg.GOLD).move_to([0, -2.6, 0])
    play_in(scene, t, 5, FadeIn(weigh, shift=UP * 0.1), run_time=0.7)

    # --- 5. count electrons; the title ------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    count = VGroup(*[bead([x, -2.6, 0], cfg.ELECTRON, 0.11, glow=0.8) for x in np.linspace(-2.4, 2.4, 9)])
    scene.play(FadeOut(weigh), run_time=0.3)
    cnt_t = txt("count electrons", cfg.FONT["section"], cfg.ELECTRON).move_to([0, -1.85, 0])
    scene.play(FadeIn(cnt_t), LaggedStart(*[FadeIn(c, scale=0.5) for c in count], lag_ratio=0.15), run_time=1.2)
    scene.wait(1.0)
    meter.clear_updaters()
    clock.clear_updaters()
    clear(scene, run_time=0.6)
    card = title_card("Electrolysis", cfg.VIDEO_SUBTITLE).move_to([0, 0.6, 0])
    fit_width(card, 13.0)
    series = txt(f"{cfg.SERIES_LABEL} · {cfg.PROJECT_PART}", cfg.FONT["body"], cfg.WHITE).move_to([0, -1.45, 0])
    brand = txt(cfg.CHANNEL, cfg.FONT["small"], cfg.MUTED).move_to([0, -2.3, 0])
    spark = VGroup(*[bead([x, -0.75, 0], cfg.ELECTRON if k % 2 == 0 else cfg.COPPER, 0.1, glow=0.5)
                     for k, x in enumerate(np.linspace(-3.2, 3.2, 9))])
    scene.play(FadeIn(card, scale=1.04), run_time=1.0)
    scene.play(FadeIn(series, shift=UP * 0.1), FadeIn(brand), LaggedStart(*[FadeIn(s) for s in spark], lag_ratio=0.12),
               run_time=0.9)
    finish(scene, t, fill=lambda left: [card.animate(rate_func=there_and_back).scale(1.02)])
