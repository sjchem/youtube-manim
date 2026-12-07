"""Sequence 20 — masses emerge without a cosmic brake. A violet background strengthens and its meter rises. Electron and quark tokens keep moving as their Higgs-generated rest masses emerge; velocity is not tied to the field meter. A weak-force range circle shrinks schematically. A photon gains no Higgs-generated rest mass. Identical electrons connect today's common background to common particle properties. Evidence is needed to test the invisible field.
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene20MassesSwitchOn(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "20")
    field = Knob(0.0)

    # --- 0. The field grows ---------------------------------------------------------------------------------------------------------
    band = VGroup(*[Rectangle(width=13.4, height=5.6 - 0.9 * k, stroke_width=0, fill_color=cfg.HIGGS, fill_opacity=0.0)
                    for k in range(5)]).move_to(LEFT * 0.7 + DOWN * 0.2)
    band.add_updater(lambda m: [r.set_fill(opacity=0.07 * field.value) for r in m])
    decorative(band)
    meter = bar_meter(lambda: field.value, 1.0, at=RIGHT * 6.5 + DOWN * 0.2, height=4.4, width=0.5, color=cfg.HIGGS)
    m_tag = txt("Higgs field", cfg.FONT["small"], cfg.HIGGS).next_to(meter.frame, UP, buff=0.2).shift(LEFT * 0.4)
    scene.add(band)
    scene.play(FadeIn(meter), FadeIn(m_tag), run_time=0.7)
    play_in(scene, t, 1, field.to(meter, 0.35), run_time=1.6)

    # --- 1. Electrons and quarks keep moving as rest masses emerge ---------------------------------------------------------------------------------------
    beat(scene, t, 1)
    lanes = [("e", 1.9), ("u", 0.8), ("d", -0.3)]
    movers = VGroup()
    clock = Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    drive(motor, clock, 1.0)
    for k, (kind, y) in enumerate(lanes):
        tok = token(kind, 0.32)
        tok.px = -6.4 + 1.3 * k
        tok.lane_y = y

        def move(m, dt, lane=k):
            speed = 2.0 + 0.3 * lane   # illustrative motion; mass is not shown as a brake
            m.px += speed * dt
            if m.px > 5.4:
                m.px -= 11.8
            m.move_to([m.px, m.lane_y, 0])
        tok.add_updater(move)
        movers.add(tok)
    scene.add(movers)
    fast = chip("the hot universe: particles in motion", cfg.LIGHT, cfg.FONT["label"]).move_to(UP * 3.2)
    scene.play(FadeIn(fast, shift=DOWN * 0.1), run_time=0.8)
    cue(scene, t, beat_time(scene, 1) + 3.4)
    slow = chip("rest masses emerge; motion continues", cfg.MATTER, cfg.FONT["label"]).move_to(UP * 3.2)
    play_in(scene, t, 2, field.to(meter, 1.0, rate_func=smooth), fade_through(fast, slow), run_time=2.6)
    scene.remove(fast)

    # --- 2. W and Z become heavy: the weak force shrinks ---------------------------------------------------------------------------
    beat(scene, t, 2)
    w = token("W", 0.42).move_to(LEFT * 2.6 + DOWN * 2.1)
    reach = Knob(2.4)
    ring = always_redraw(lambda: Circle(radius=reach.value, stroke_color=cfg.WEAK, stroke_width=3, stroke_opacity=0.7,
                                        fill_color=cfg.WEAK, fill_opacity=0.08).move_to(w))
    w_tag = txt("weak force: a tiny range", cfg.FONT["label"], cfg.WEAK).move_to(RIGHT * 1.6 + DOWN * 2.1)
    scene.play(FadeOut(slow), FadeIn(w, scale=1.2), FadeIn(ring), run_time=0.8)
    scene.play(reach.to(ring, 0.5, rate_func=smooth), w.animate.scale(1.25), FadeIn(w_tag), run_time=2.0)
    play_in(scene, t, 3, reach.to(ring, 0.05, rate_func=smooth), run_time=1.0)

    # --- 3. The photon gains no rest mass ----------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    zip_ = Knob(0.0)
    photon = always_redraw(lambda: photon_wave([-6.0 + (11.4 * zip_.value) % 11.4 - 0.6, -1.2, 0],
                                               [-6.0 + (11.4 * zip_.value) % 11.4 + 0.6, -1.2, 0], cfg.LIGHT, cycles=3,
                                               amp=0.16, width=5))
    scene.add(photon)
    free = chip("photon: no Higgs-generated rest mass", cfg.LIGHT, cfg.FONT["label"]).move_to(UP * 3.2)
    fit_width(free, 12.4)
    scene.play(zip_.to(photon, 1.0, rate_func=linear), FadeIn(free, shift=DOWN * 0.1), run_time=1.4)
    play_in(scene, t, 4, zip_.to(photon, 3.0, rate_func=linear), run_time=2.6)

    # --- 4. Every electron has had the same mass ever since -------------------------------------------------------------------------
    beat(scene, t, 4)
    for m in (*movers, photon, ring, band, motor):
        m.clear_updaters()
    meter.fill.clear_updaters()
    scene.play(FadeOut(VGroup(movers, photon, ring, w, w_tag, free, band, meter, m_tag)), run_time=0.7)
    scene.remove(motor)
    grid = VGroup(*[token("e", 0.3) for _ in range(18)]).arrange_in_grid(rows=3, cols=6, buff=0.55).move_to(UP * 1.2)
    same = txt(f"every one: {fx(pm.MASS_MEV['electron'], 3)} MeV", cfg.FONT["body"], cfg.LEPTON).move_to(DOWN * 1.9)
    scene.play(LaggedStart(*[FadeIn(g, scale=1.2) for g in grid], lag_ratio=0.05), run_time=1.6)
    scene.play(FadeIn(same, shift=UP * 0.1), run_time=0.7)
    first = chip("the same particle properties today", cfg.GOLD, cfg.FONT["label"]).move_to(DOWN * 3.05)
    play_in(scene, t, 5, FadeIn(first, shift=UP * 0.1), run_time=0.8)

    # --- 5. Only an idea, until there is evidence ---------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(grid, same, first)), run_time=0.6)
    idea = result_label("an invisible field is only an idea", cfg.WHITE, cfg.FONT["section"]).move_to(UP * 0.8)
    until = result_label("until you find evidence", cfg.GOLD, cfg.FONT["section"]).move_to(DOWN * 0.6)
    for m in (idea, until):
        fit_width(m, 13.4)
    scene.play(FadeIn(idea, shift=UP * 0.1), run_time=0.8)
    cue(scene, t, beat_time(scene, 5) + 4.0)
    scene.play(FadeIn(until, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(until, color=cfg.WHITE, scale_factor=1.04, run_time=s)])
