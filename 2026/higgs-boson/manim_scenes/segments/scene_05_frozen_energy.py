"""Sequence 05 — mass and rest energy. Einstein's portrait introduces E₀ = mc². An electron and a photon contrast rest mass with no rest mass. A bound atom appears without treating the electron as a stationary marble. The unresolved origin of elementary particle masses leads into the electroweak puzzle.
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene05FrozenEnergy(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "05")

    # --- 0. Einstein, 1905 --------------------------------------------------------------------------------------
    einstein = portrait("einstein", "Albert Einstein", 1905, height=4.4).move_to(LEFT * 3.8)
    form = result_label("mass is a form of energy", cfg.GOLD, cfg.FONT["section"]).move_to(RIGHT * 2.6)
    fit_width(form, 7.8)
    scene.play(FadeIn(einstein, shift=UP * 0.2), run_time=1.0)
    play_in(scene, t, 1, FadeIn(form, shift=LEFT * 0.2), run_time=1.0)

    # --- 1. E0 = mc^2 --------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(Group(einstein, form)), run_time=0.6)
    emc = eq(["E_0", "=", "m", "c^2"], cfg.FONT["hero"])
    paint(emc, {0: cfg.ENERGY, 2: cfg.MATTER})
    box = boxed(emc).move_to(UP * 1.6)
    scene.play(Write(emc), run_time=1.4)
    scene.play(Create(box.frame), run_time=0.7)
    rest = txt("rest energy", cfg.FONT["label"], cfg.ENERGY).next_to(box, LEFT, buff=0.5)
    scene.play(FadeIn(rest, shift=RIGHT * 0.15), run_time=0.7)
    cue(scene, t, beat_time(scene, 1) + 7.6)
    grain = Dot(LEFT * 3.0 + DOWN * 1.8, radius=0.06, color=cfg.MATTER)
    grain_tag = txt("tiny mass", cfg.FONT["small"], cfg.MATTER).next_to(grain, DOWN, buff=0.3)
    arrow = Arrow(LEFT * 2.2 + DOWN * 1.8, RIGHT * 0.6 + DOWN * 1.8, buff=0, color=cfg.MUTED, stroke_width=5)
    glow = VGroup(halo(1.4, cfg.ENERGY, layers=9, peak_opacity=0.3), glow_dot(ORIGIN, cfg.ENERGY, 0.2)).move_to(RIGHT * 2.8 + DOWN * 1.8)
    glow_tag = txt("huge energy", cfg.FONT["small"], cfg.ENERGY).next_to(glow, RIGHT, buff=0.2)
    scene.play(FadeIn(grain, scale=2), FadeIn(grain_tag), run_time=0.7)
    scene.play(GrowArrow(arrow), run_time=0.6)
    play_in(scene, t, 2, GrowFromCenter(glow), FadeIn(glow_tag), run_time=1.2)

    # --- 2. Electron and photon --------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(emc, box.frame, rest, grain, grain_tag, arrow, glow, glow_tag)), run_time=0.7)
    electron = token("e", 0.7).move_to(LEFT * 3.4 + UP * 0.4)
    e_tag = chip("tiny mass", cfg.LEPTON, cfg.FONT["label"]).next_to(electron, DOWN, buff=0.6)
    phase = Knob(0.0)
    photon = always_redraw(lambda: wave_curve(lambda x: 0.45 * np.exp(-((x - 3.4) ** 2) / 0.9) * np.sin(7 * x - 9 * phase.value),
                                              1.6, 5.2, cfg.LIGHT, y0=0.4, width=6))
    motor = VGroup()
    scene.add(motor)
    drive(motor, phase, 1.0)
    p_tag = chip("no rest mass", cfg.LIGHT, cfg.FONT["label"]).move_to(RIGHT * 3.4 + DOWN * 0.95)
    scene.play(FadeIn(electron, scale=1.2), run_time=0.8)
    scene.play(FadeIn(e_tag, shift=UP * 0.1), run_time=0.6)
    cue(scene, t, beat_time(scene, 2) + 5.4)
    scene.add(photon)
    scene.play(FadeIn(p_tag, shift=UP * 0.1), run_time=0.8)
    play_in(scene, t, 3, Indicate(p_tag, color=cfg.WHITE, scale_factor=1.05), run_time=1.0)

    # --- 3. A race: light never stops; the electron settles into an atom ---------------------------------------
    beat(scene, t, 3)
    photon.clear_updaters()
    scene.play(FadeOut(VGroup(photon, e_tag, p_tag)), electron.animate.scale(0.6).move_to(LEFT * 6.2 + DOWN * 1.2),
               run_time=0.8)
    lanes = VGroup(DashedLine([-7.2, 1.6, 0], [7.2, 1.6, 0], stroke_color=cfg.GRID, stroke_width=2),
                   DashedLine([-7.2, -1.2, 0], [7.2, -1.2, 0], stroke_color=cfg.GRID, stroke_width=2))
    decorative(lanes)
    speed = txt("always at the speed of light", cfg.FONT["small"], cfg.LIGHT).move_to(UP * 2.5)
    nucleus = bead(RIGHT * 3.6 + DOWN * 1.2, cfg.MATTER, 0.28, glow=0.6)
    orbit = Circle(radius=1.0, stroke_color=cfg.LEPTON, stroke_width=2, stroke_opacity=0.4).move_to(nucleus)
    scene.play(Create(lanes), FadeIn(speed), FadeIn(nucleus), run_time=0.8)
    run = Knob(0.0)
    dash = always_redraw(lambda: wave_curve(lambda x: 0.3 * np.exp(-((x - (-7.0 + (run.value * 6.2) % 14.4)) ** 2) / 0.35)
                                            * np.sin(9 * x), -7.4, 7.4, cfg.LIGHT, y0=1.6, width=5))
    scene.add(dash)
    e_start = electron.get_center().copy()
    stop_x = nucleus.get_center()[0] - 1.0

    def electron_path(m):
        u = min(run.value / 2.2, 1.0)
        x = e_start[0] + (stop_x - e_start[0]) * (1 - (1 - u) ** 2)
        if run.value <= 2.2:
            m.move_to([x, e_start[1], 0])
        else:
            a = PI + (run.value - 2.2) * 2.2
            m.move_to(nucleus.get_center() + np.array([np.cos(a), np.sin(a), 0]))

    electron.add_updater(electron_path)
    scene.play(run.to(dash, 2.2, rate_func=linear), run_time=3.2)
    scene.play(FadeIn(orbit), run.to(dash, 4.6, rate_func=linear), run_time=3.4)
    settle = txt("settles into an atom", cfg.FONT["small"], cfg.LEPTON).move_to(RIGHT * 3.6 + DOWN * 2.85)
    play_in(scene, t, 4, FadeIn(settle), run.to(dash, 5.6, rate_func=linear), run_time=1.4)

    # --- 4. Masses written in by hand ----------------------------------------------------------------------------
    beat(scene, t, 4)
    for m in (dash, electron, motor):
        m.clear_updaters()
    scene.play(FadeOut(VGroup(dash, electron, lanes, speed, nucleus, orbit, settle)), run_time=0.7)
    scene.remove(motor)
    rows = [("electron", f"{fx(pm.MASS_MEV['electron'], 3)} MeV", cfg.LEPTON),
            ("muon", f"{fx(pm.MASS_MEV['muon'], 1)} MeV", cfg.LEPTON),
            ("top quark", f"{fx(pm.MASS_MEV['top'] / 1000)} GeV", cfg.QUARK),
            ("photon", "0", cfg.LIGHT)]
    lines, whys = VGroup(), VGroup()
    for k, (name, value, color) in enumerate(rows):
        y = 1.05 - 0.82 * k
        left = Text(name, font=cfg.FONT_FAMILY, slant=ITALIC, font_size=cfg.FONT["body"], color=color)
        right = Text(value, font=cfg.FONT_FAMILY, slant=ITALIC, font_size=cfg.FONT["body"], color=cfg.WHITE)
        left.move_to([-1.2, y, 0], aligned_edge=RIGHT)
        right.move_to([-0.2, y, 0], aligned_edge=LEFT)
        lines.add(VGroup(left, right))
        whys.add(txt("why?", cfg.FONT["label"], cfg.ORANGE).move_to([4.4, y, 0]))
    page = panel(11.6, 4.4, cfg.MUTED, 0.85).move_to([0.0, lines.get_center()[1], 0])
    heading = txt("measured, then written in", cfg.FONT["label"], cfg.MUTED).next_to(page, UP, buff=0.3)
    scene.play(FadeIn(page), FadeIn(heading), run_time=0.7)
    scene.play(LaggedStart(*[Write(l) for l in lines], lag_ratio=0.45), run_time=4.0)
    play_in(scene, t, 5, LaggedStart(*[FadeIn(w, scale=1.3) for w in whys], lag_ratio=0.3), run_time=2.0)

    # --- 5. Motion is understood; origin is not -----------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(page, heading, lines, whys)), run_time=0.7)
    known = VGroup(txt("how mass affects motion", cfg.FONT["body"], cfg.WHITE), check_mark(0.3)).arrange(RIGHT, buff=0.4)
    unknown = VGroup(txt("where mass comes from", cfg.FONT["body"], cfg.HIGGS),
                     txt("?", cfg.FONT["hero"], cfg.HIGGS)).arrange(RIGHT, buff=0.4)
    known.move_to(UP * 1.0)
    unknown.move_to(DOWN * 0.9)
    scene.play(FadeIn(known, shift=UP * 0.15), run_time=0.8)
    scene.play(FadeIn(unknown, shift=UP * 0.15), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(unknown[1], color=cfg.WHITE, scale_factor=1.25, run_time=s)])
