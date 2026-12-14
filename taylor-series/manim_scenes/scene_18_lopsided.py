"""Scene 18 — The lopsided bond. The same axes as scene 17: the coral real
bond curve (``BOND.morse``) and the orange parabola. A red "steep: costly"
arrow on the squeezed side and a green "gentle: easier" arrow on the
stretched side; then the expansion U ≈ c₂q² + c₃q³ with the purple cubic
term, drawn as a purple curve that leans with the real one (the first two
nonzero terms of ``BOND.taylor``). The atoms are heated (energy
``BOND.energies[0]``, slowed): they swing along the exact Morse motion
(``BOND.q_phase``), further out than in, a rider tracing the coral curve,
and a cyan "average" marker slides outward from the rest mark to
``BOND.mean_q``. Hotter (``BOND.energies[1]``): the swing widens smoothly
and the average moves further. A chip multiplies the shift over billions of
bonds into a growing bridge; a closing chip and an honest caveat: a simple
model — real materials have other effects, and a few even shrink.
"""

from manim_scenes.lesson_flow import *
from manim_scenes.scene_17_bridge import (ATOM_Y, GRAPH, LEFT_ATOM_X, Q_SCALE, REST, SLOW, atoms_at, make_graph,
                                          rest_mark)

Bd = pm.BOND
C2, C3 = Bd.taylor[2], Bd.taylor[3]


class Scene18Lopsided(Scene):
    def construct(self) -> None:
        play_scene(self)


def bond_atoms(q: float) -> VGroup:
    """The pair joined by a coral bond line (a real, lopsided bond — no longer a perfect spring)."""
    pair = atoms_at(q)
    a, b = pair[0].get_center(), pair[1].get_center()
    link = Line(a + RIGHT * 0.44, b + LEFT * 0.44, stroke_color=cfg.ENERGY, stroke_width=6, stroke_opacity=0.8)
    return VGroup(link, pair)


def marker(q: float) -> VGroup:
    x = LEFT_ATOM_X + REST + q * Q_SCALE
    line = DashedLine([x, ATOM_Y - 1.0, 0], [x, ATOM_Y + 1.1, 0], dash_length=0.12, stroke_color=cfg.ANCHOR, stroke_width=5)
    return VGroup(line, txt("average", cfg.FONT["small"], cfg.ANCHOR).next_to(line, UP, buff=0.12))


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "18", "The lopsided bond")
    g = make_graph()
    morse = g.curve(Bd.morse, *GRAPH["x_range"], cfg.ENERGY, 6, samples=300)
    bowl = g.curve(Bd.spring, -0.75, 0.75, cfg.LAYER[2], 5, samples=200, opacity=0.7)
    note = txt("illustrative units", cfg.FONT["tiny"], cfg.MUTED).move_to(g.p(1.0, -0.3))
    pair = bond_atoms(0.0)

    # --- 0. a real bond is lopsided; the cubic term is the tilt ------------------------------------------------------------------------
    scene.play(FadeIn(g.group), Create(morse), FadeIn(bowl), FadeIn(note), FadeIn(pair), run_time=1.4)
    steep_at, gentle_at = g.p(-0.55, 0.85), g.p(1.1, 0.75)
    steep_tag = txt("steep: costly", cfg.FONT["small"], cfg.MISS).move_to(steep_at + LEFT * 2.3 + UP * 0.2)
    steep = VGroup(Arrow(steep_tag.get_right() + RIGHT * 0.1, g.p(-0.45, float(Bd.morse(-0.45))) + LEFT * 0.1, buff=0.05,
                         color=cfg.MISS, stroke_width=5), steep_tag)
    gentle = VGroup(Arrow(gentle_at + UP * 0.9, g.p(1.1, float(Bd.morse(1.1))) + UP * 0.12, buff=0.05, color=cfg.APPROX,
                          stroke_width=5),
                    txt("gentle: easier", cfg.FONT["small"], cfg.APPROX).next_to(gentle_at + UP * 0.9, UP, buff=0.1))
    scene.play(FadeIn(steep, shift=RIGHT * 0.1), run_time=0.8)
    scene.wait(0.5)
    scene.play(FadeIn(gentle, shift=LEFT * 0.1), run_time=0.8)
    scene.wait(0.8)
    expand = eq([r"U \approx", r"c_2\,q^2", r"+\,c_3\,q^3"], cfg.FONT["section"], cfg.WHITE).move_to([3.4, 2.75, 0])
    paint(expand, {1: cfg.LAYER[2], 2: cfg.LAYER[3]})
    tilt = g.curve(lambda q: C2 * q ** 2 + C3 * q ** 3, -0.62, 0.62, cfg.LAYER[3], 6, samples=200)
    scene.play(FadeOut(VGroup(steep, gentle)), FadeIn(expand, shift=DOWN * 0.1), run_time=0.8)
    tilt_tag = chip("the cubic term: the tilt", cfg.LAYER[3], cfg.FONT["small"]).move_to([3.4, 1.8, 0])
    play_in(scene, t, 1, Create(tilt), FadeOut(bowl), FadeIn(tilt_tag), run_time=1.4)

    # --- 1. heat it: further out than in, the average moves out ------------------------------------------------------------------------
    beat(scene, t, 1)
    energy = ValueTracker(Bd.energies[0])
    phase = ValueTracker(0.0)
    phase.add_updater(lambda m, dt: m.increment_value(Bd.frequency(energy.get_value()) * SLOW * dt))
    q_now = lambda: float(Bd.q_phase(energy.get_value(), phase.get_value()))
    mean = ValueTracker(0.0)
    scene.remove(pair)
    swing = live(VGroup(), lambda: bond_atoms(q_now()))
    rider = live(VGroup(), lambda: g.dot(q_now(), float(Bd.morse(q_now())), cfg.ENERGY, 0.12))
    avg = live(VGroup(), lambda: marker(mean.get_value()))
    avg_on_graph = live(VGroup(), lambda: DashedLine(g.p(mean.get_value(), 0), g.p(mean.get_value(), 0.95), dash_length=0.1,
                                                     stroke_color=cfg.ANCHOR, stroke_width=4))
    scene.add(phase, swing, rider)
    heat = chip("heated (slowed down)", cfg.ENERGY, cfg.FONT["small"]).move_to([3.4, 2.75, 0])
    scene.play(FadeOut(VGroup(expand, tilt_tag, tilt)), FadeIn(rest_mark()), run_time=0.6)
    scene.play(FadeIn(heat), run_time=0.5)
    scene.wait(1.7)
    scene.add(avg, avg_on_graph)
    scene.play(mean.animate.set_value(Bd.mean_q(Bd.energies[0])), run_time=2.4)
    out = chip("average moves out", cfg.ANCHOR, cfg.FONT["body"]).move_to([3.4, 1.8, 0])
    play_in(scene, t, 2, FadeIn(out, shift=UP * 0.1), run_time=0.8)

    # --- 2. hotter: further still; billions of bonds -------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hotter = chip("hotter", cfg.MISS, cfg.FONT["small"]).move_to([3.4, 2.75, 0])
    scene.play(fade_through(heat, hotter), energy.animate.set_value(Bd.energies[1]), run_time=2.0)
    scene.play(mean.animate.set_value(Bd.mean_q(Bd.energies[1])), run_time=2.2)
    scale_up = VGroup(txt("× billions of bonds", cfg.FONT["body"], cfg.RESULT), txt("= the bridge grows", cfg.FONT["body"],
                                                                                 cfg.RESULT)).arrange(DOWN, buff=0.2)
    scale_up.move_to([LEFT_ATOM_X + REST / 2 + 0.4, 2.3, 0])
    play_in(scene, t, 3, FadeIn(scale_up, shift=UP * 0.1), run_time=0.9)

    # --- 3. a small term, a whole solid; the caveat -----------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    moral = result_label("a tiny term changes a whole solid", cfg.RESULT, cfg.FONT["body"]).move_to([0, 2.9, 0])
    scene.play(FadeOut(VGroup(out, scale_up, hotter)), run_time=0.5)
    scene.play(FadeIn(moral, shift=UP * 0.1), run_time=0.8)
    scene.wait(1.2)
    caveat = chip("simple model: real solids have other effects; a few even shrink", cfg.MUTED, cfg.FONT["tiny"])
    fit_width(caveat, 12.4)
    caveat.move_to([0, 2.0, 0])
    scene.play(FadeIn(caveat), run_time=0.7)
    finish(scene, t, fill=lambda s: [Indicate(moral, color=cfg.RESULT, scale_factor=1.04, run_time=s)])
    phase.clear_updaters()
