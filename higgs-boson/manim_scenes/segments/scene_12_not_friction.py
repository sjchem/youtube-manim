"""Sequence 12 — rest mass without friction. The sticky-medium analogy is crossed out. Steady motion continues without energy loss; equal pushes distinguish light and heavy particles. Three bars illustrate interaction with the Higgs background, not every possible Higgs interaction. A photon gains no rest mass from this background, while electron and top-quark masses differ. A short rest-energy chain recalls Einstein's relation.
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene12NotFriction(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "12")

    # --- 0. Not like honey --------------------------------------------------------------------------------------------------
    honey = Rectangle(width=6.5, height=2.0, stroke_width=0, fill_color=cfg.GOLD, fill_opacity=0.25).move_to(RIGHT * 2.6 + UP * 0.4)
    honey_tag = txt("like honey?", cfg.FONT["body"], cfg.GOLD).move_to(RIGHT * 2.6 + UP * 2.2)
    slow = Knob(0.0)

    def honey_x(u: float) -> float:
        # constant speed until the honey edge (x = -0.65), then an exponential slowdown (drag)
        x_edge = -0.65
        if u < 0.4:
            return -6.0 + (x_edge + 6.0) * u / 0.4
        return x_edge + 2.6 * (1 - np.exp(-(u - 0.4) * 6))

    def honey_speed(u: float) -> float:
        return 1.0 if u < 0.4 else float(np.exp(-(u - 0.4) * 6))

    ball = token("", 0.34, glow=0.4, color=cfg.STEEL)
    ball.add_updater(lambda m: m.move_to([honey_x(slow.value), 0.4, 0]))
    speed = VecArrow(lambda: ball.get_center() + RIGHT * 0.45 + DOWN * 0.75,
                     lambda: ball.get_center() + RIGHT * (0.45 + 1.4 * honey_speed(slow.value)) + DOWN * 0.75, cfg.LEPTON,
                     width=0.1)
    scene.play(FadeIn(honey), FadeIn(honey_tag), run_time=0.7)
    scene.add(ball, speed)
    scene.play(slow.to(ball, 1.0, rate_func=linear), run_time=3.4)
    cross = strike(honey_tag, cfg.RED)
    nofric = chip("not friction", cfg.RED, cfg.FONT["label"]).move_to(DOWN * 2.6)
    play_in(scene, t, 1, Create(cross), FadeIn(nofric, shift=UP * 0.1), run_time=0.9)

    # --- 1. Gliding forever at a steady speed ---------------------------------------------------------------------------------
    beat(scene, t, 1)
    for m in (ball, speed):
        m.clear_updaters()
    scene.play(FadeOut(VGroup(honey, honey_tag, cross, ball, speed, nofric)), run_time=0.6)
    band = VGroup(*[Rectangle(width=15.0, height=2.4 - 0.4 * k, stroke_width=0, fill_color=cfg.HIGGS,
                              fill_opacity=0.08) for k in range(5)]).move_to(DOWN * 0.1)
    band_tag = txt("Higgs field", cfg.FONT["label"], cfg.HIGGS).move_to(LEFT * 5.4 + DOWN * 1.75)
    glide = Knob(0.0)
    heavy = token("t", 0.5)
    heavy.add_updater(lambda m: m.move_to([-6.2 + 12.4 * glide.value, -0.1, 0]))
    heavy_speed = VecArrow(lambda: heavy.get_center() + RIGHT * 0.65 + UP * 0.9,
                           lambda: heavy.get_center() + RIGHT * 2.05 + UP * 0.9, cfg.LEPTON, width=0.1)
    steady = txt("steady speed, no energy lost", cfg.FONT["label"], cfg.WHITE).move_to(UP * 2.6)
    scene.play(FadeIn(band), FadeIn(band_tag), run_time=0.7)
    scene.add(heavy, heavy_speed)
    scene.play(glide.to(heavy, 0.5, rate_func=linear), FadeIn(steady), run_time=4.0)
    play_in(scene, t, 2, glide.to(heavy, 0.85, rate_func=linear), run_time=2.8)

    # --- 2. Changing motion is what is hard -----------------------------------------------------------------------------------
    beat(scene, t, 2)
    for m in (heavy, heavy_speed):
        m.clear_updaters()
    scene.play(FadeOut(VGroup(heavy, heavy_speed, steady, band, band_tag)), run_time=0.5)
    kick = Knob(0.0)
    lanes = {"light": (UP * 1.0, token("e", 0.36), 1.0), "heavy": (DOWN * 1.3, token("t", 0.5), 0.12)}
    paths = VGroup()
    movers = []
    for name, (at, tok, bend) in lanes.items():
        def place(m, at=at, bend=bend):
            u = kick.value
            x = -5.8 + 11.0 * u
            y = at[1] + (0 if u < 0.35 else 2.2 * bend * (u - 0.35) ** 2 * (1 if name == "light" else 1))
            m.move_to([x, y, 0])
        tok.add_updater(place)
        tok.update()
        movers.append(tok)
        paths.add(TracedPath(tok.get_center, stroke_color=cfg.MUTED, stroke_width=3, stroke_opacity=0.6))
    names = VGroup(txt("light", cfg.FONT["label"], cfg.LEPTON).move_to(LEFT * 6.3 + UP * 1.75),
                   txt("heavy", cfg.FONT["label"], cfg.QUARK).move_to(LEFT * 6.3 + DOWN * 0.55))
    scene.add(paths, *movers)
    scene.play(FadeIn(names), kick.to(movers[0], 0.35, rate_func=linear), run_time=1.6)
    pushes = [VecArrow(np.array([m.get_x(), m.get_y() - 1.25, 0]), np.array([m.get_x(), m.get_y() - 0.55, 0]), cfg.FORCE,
                       width=0.12, live=False) for m in movers]
    scene.add(*pushes)
    scene.play(*[p.grow_in() for p in pushes], run_time=0.5)
    scene.play(kick.to(movers[0], 1.0, rate_func=linear), *[p.fade_to(0.0) for p in pushes], run_time=3.2)
    resist = chip("resistance to a change of motion = mass", cfg.MATTER, cfg.FONT["label"]).move_to(DOWN * 3.3)
    fit_width(resist, 13.6)
    play_in(scene, t, 3, FadeIn(resist, shift=UP * 0.1), run_time=0.8)

    # --- 3. Each particle has its own coupling --------------------------------------------------------------------------------
    beat(scene, t, 3)
    for m in (*movers, *paths):
        m.clear_updaters()
    scene.play(FadeOut(VGroup(*movers, paths, names, resist, *pushes)), run_time=0.6)
    kinds = (("gamma", "photon", 0.0), ("e", "electron", pm.yukawa("electron")), ("t", "top quark", pm.yukawa("top")))
    xs = (-4.4, 0.0, 4.4)
    bar_w = 3.0
    tokens, bars, labels = VGroup(), VGroup(), VGroup()
    for (kind, name, y), x in zip(kinds, xs):
        tok = token(kind, 0.55).move_to([x, 1.4, 0])
        frame = Rectangle(width=bar_w, height=0.32, stroke_color=cfg.MUTED, stroke_width=2).move_to([x, -0.15, 0])
        fill = Rectangle(width=max(bar_w * min(y, 1.0), 0.02), height=0.32, stroke_width=0, fill_color=cfg.HIGGS,
                         fill_opacity=0.95 if y > 0 else 0).align_to(frame, LEFT).set_y(-0.15)
        tokens.add(tok)
        bars.add(VGroup(frame, fill))
        labels.add(txt(name, cfg.FONT["label"], tok.tint).move_to([x, 2.55, 0]))
    coupling = txt("interaction with the Higgs background", cfg.FONT["label"], cfg.HIGGS).move_to(DOWN * 1.0)
    scene.play(LaggedStart(*[FadeIn(VGroup(tok, lab), shift=UP * 0.1) for tok, lab in zip(tokens, labels)], lag_ratio=0.3),
               run_time=1.4)
    scene.play(FadeIn(VGroup(*[b[0] for b in bars])), FadeIn(coupling), run_time=0.6)
    play_in(scene, t, 4, LaggedStart(*[GrowFromEdge(b[1], LEFT) for b in bars], lag_ratio=0.3), run_time=1.4)

    # --- 4. No coupling, no mass; weak, light; strong, heavy -----------------------------------------------------------------
    beat(scene, t, 4)
    verdicts = [("no mass", cfg.LIGHT), ("light", cfg.LEPTON), ("heavy", cfg.QUARK)]
    glows = VGroup()
    for (kind, _, y), tok in zip(kinds, tokens):
        if y > 0:
            glows.add(halo(0.55 + 1.1 * y ** 0.5, cfg.HIGGS, layers=8, peak_opacity=0.35 * max(y, 0.04) ** 0.5).move_to(tok))
    tags = VGroup(*[txt(w, cfg.FONT["body"], c).move_to([x, -2.1, 0]) for (w, c), x in zip(verdicts, xs)])
    scene.play(FadeIn(tags[0], shift=UP * 0.1), run_time=0.7)
    cue(scene, t, beat_time(scene, 4) + 4.6)
    scene.play(FadeIn(glows[0]), FadeIn(tags[1], shift=UP * 0.1), run_time=0.8)
    cue(scene, t, beat_time(scene, 4) + 8.0)
    play_in(scene, t, 5, FadeIn(glows[1], scale=0.6), FadeIn(tags[2], shift=UP * 0.1), run_time=1.0)

    # --- 5. Interaction with a nonzero field = rest energy = mass ---------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(tokens, bars, labels, coupling, tags, glows)), run_time=0.6)
    steps = VGroup(chip("field value ≠ 0", cfg.HIGGS, cfg.FONT["label"]), chip("interaction", cfg.HIGGS, cfg.FONT["label"]),
                   chip("rest energy", cfg.ENERGY, cfg.FONT["label"]), chip("mass", cfg.MATTER, cfg.FONT["body"]))
    steps.arrange(RIGHT, buff=0.75)
    fit_width(steps, 14.2)
    steps.move_to(UP * 0.6)
    arrows = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.12, color=cfg.MUTED, stroke_width=4,
                            max_tip_length_to_length_ratio=0.3) for a, b in zip(steps[:-1], steps[1:])])
    emc = eq(["E_0", "=", "m", "c^2"], cfg.FONT["section"])
    paint(emc, {0: cfg.ENERGY, 2: cfg.MATTER})
    emc.move_to(DOWN * 1.6)
    scene.play(FadeIn(steps[0], shift=RIGHT * 0.1), run_time=0.6)
    for a, s in zip(arrows, steps[1:]):
        scene.play(GrowArrow(a), FadeIn(s, shift=RIGHT * 0.1), run_time=0.8)
    cue(scene, t, beat_time(scene, 5) + 7.0)
    scene.play(Write(emc), run_time=1.2)
    finish(scene, t, fill=lambda s: [Indicate(steps[-1], color=cfg.WHITE, scale_factor=1.1, run_time=s)])
