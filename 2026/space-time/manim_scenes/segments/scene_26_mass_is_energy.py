"""Sequence 26 — mass is energy. Newton's source of gravity, a coral m,
and a gold question: Einstein found something richer. A beam balance weighs a
hydrogen atom (a coral proton in a cyan electron cloud) against a proton and
an electron held apart; a gold photon flies out of the atom as it binds, and
the apart side tips down (tilt exaggerated, labelled). Chips: ≈ 1 part in 70
million (computed 13.6 eV / m_H c²) and E = mc², boxed. Zoom into a proton
(schematic): three small quarks joined by wavy gluon strings in an amber
field cloud, and a bar that splits its mass into the quarks' own masses
(≈ 1%, from PDG masses) and field energy (≈ 99%). "Mass is a form of
energy", then four chips light up around "source of gravity": energy,
momentum, pressure, stress.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene26MassIsEnergy(Scene):
    def construct(self) -> None:
        play_scene(self)


def hydrogen(bound: bool) -> VGroup:
    """A hydrogen atom (proton in an electron cloud) or its two parts held apart; schematic."""
    if bound:
        return VGroup(halo(0.55, cfg.CYAN, layers=6, peak_opacity=0.3), glow_dot(ORIGIN, cfg.CORAL, 0.11))
    return VGroup(glow_dot(LEFT * 0.42, cfg.CORAL, 0.11), glow_dot(RIGHT * 0.42, cfg.CYAN, 0.07))


def play_scene(scene: Scene) -> None:
    t = start(scene, "26")

    # --- 0. Newton's source: mass -----------------------------------------------------------------------------
    newton = VGroup(txt("Newton: the source of gravity is", cfg.FONT["body"], cfg.WHITE),
                    eq("m", cfg.FONT["hero"], cfg.MATTER)).arrange(RIGHT, buff=0.4).move_to(UP * 1.0)
    scene.play(FadeIn(newton[0]), run_time=0.8)
    scene.play(FadeIn(newton[1], scale=1.2), run_time=0.8)
    scene.wait(2.0)
    richer = txt("Einstein: something richer", cfg.FONT["body"], cfg.GOLD).move_to(DOWN * 1.0)
    play_in(scene, t, 1, FadeIn(richer, shift=UP * 0.15), run_time=0.9)

    # --- 1. Weigh a hydrogen atom against its parts ------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(VGroup(newton, richer)), run_time=0.6)
    tilt = Knob(0.0)
    balance = beam_balance(tilt, at=UP * 0.9, span=6.0)
    atom = hydrogen(True)
    parts = hydrogen(False)
    for mob, side in ((atom, -1), (parts, 1)):
        mob.add_updater(lambda m, s=side: m.move_to(balance.pan_point(s) + UP * 0.3))
    tags = VGroup(txt("bound atom", cfg.FONT["small"], cfg.CYAN), txt("proton + electron apart", cfg.FONT["small"], cfg.CORAL))
    tags[0].move_to(LEFT * 3.0 + DOWN * 2.6)
    tags[1].move_to(RIGHT * 3.0 + DOWN * 2.6)
    scene.play(FadeIn(balance), FadeIn(atom), FadeIn(parts), FadeIn(tags), run_time=1.0)
    photon = Knob(0.0)
    start_at = balance.pan_point(-1) + UP * 0.3
    flash = always_redraw(lambda: VMobject(stroke_color=cfg.LIGHT, stroke_width=5).set_points_smoothly(
        [start_at + UP * (0.5 + 3.2 * photon.value) + LEFT * (0.9 * photon.value) + RIGHT * 0.14 * np.sin(18 * u)
         + UP * 0.6 * u for u in np.linspace(0, 1, 40)]).set_stroke(opacity=1 - photon.value ** 3))
    scene.add(flash)
    scene.play(photon.to(flash, 1.0, rate_func=linear), run_time=1.6)
    flash.clear_updaters()
    scene.remove(flash)
    released = txt("energy released", cfg.FONT["small"], cfg.LIGHT).move_to(LEFT * 4.8 + UP * 3.1)
    scene.play(FadeIn(released), tilt.to(balance.beam, 0.12, rate_func=smooth), run_time=1.6)
    note = txt("tilt exaggerated", cfg.FONT["tiny"], cfg.MUTED).move_to(RIGHT * 5.4 + UP * 3.2)
    scene.play(FadeIn(note), run_time=0.6)
    play_in(scene, t, 2, Indicate(parts, color=cfg.WHITE, scale_factor=1.1), run_time=1.2)

    # --- 2. One part in seventy million: E = mc² ---------------------------------------------------------------
    beat(scene, t, 2)
    for mob in (atom, parts):
        mob.clear_updaters()
    balance.beam.clear_updaters()
    scene.play(FadeOut(VGroup(balance, atom, parts, tags, released, note)), run_time=0.7)
    parts_in = round(1 / pm.hydrogen_binding_fraction() / 1e6, -1)
    tiny = chip(f"≈ 1 part in {fx(parts_in)} million", cfg.MEASURE, cfg.FONT["section"]).move_to(UP * 1.4)
    scene.play(FadeIn(tiny, shift=UP * 0.15), run_time=0.9)
    scene.wait(2.4)
    emc = boxed(eq(["E", "=", "m", "c^2"], cfg.FONT["hero"]))
    paint(emc.body, {0: cfg.ENERGY, 2: cfg.MATTER})
    emc.move_to(DOWN * 1.2)
    play_in(scene, t, 3, FadeIn(emc, scale=1.06), run_time=1.2)

    # --- 3. Inside a proton: mostly field energy ----------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(tiny, emc)), run_time=0.6)
    proton = proton_view(LEFT * 3.6 + DOWN * 0.1, 2.3)
    sketch = txt("schematic", cfg.FONT["tiny"], cfg.MUTED).next_to(proton, DOWN, buff=0.1)
    scene.play(FadeIn(proton.cloud), run_time=0.8)
    scene.play(LaggedStart(FadeIn(proton.quarks, scale=1.4), Create(proton.strings), lag_ratio=0.4), FadeIn(sketch),
               run_time=1.6)
    frac = pm.quark_mass_fraction()
    width = 6.0
    left_x = 0.9
    quark_bar = Rectangle(width=width * frac, height=0.8, stroke_width=0, fill_color=cfg.CORAL, fill_opacity=1)
    field_bar = Rectangle(width=width * (1 - frac), height=0.8, stroke_width=0, fill_color=cfg.FORCE, fill_opacity=0.9)
    quark_bar.move_to([left_x + width * frac / 2, 0.4, 0])
    field_bar.move_to([left_x + width * frac + width * (1 - frac) / 2, 0.4, 0])
    outline = Rectangle(width=width, height=0.8, stroke_color=cfg.MUTED, stroke_width=2).move_to([left_x + width / 2, 0.4, 0])
    mass_tag = txt("the proton's mass", cfg.FONT["small"], cfg.WHITE).next_to(outline, UP, buff=0.3)
    q_tag = VGroup(txt("quark masses", cfg.FONT["small"], cfg.CORAL),
                   txt(f"≈ {fx(100 * frac)}%", cfg.FONT["small"], cfg.CORAL)).arrange(DOWN, buff=0.1)
    q_tag.next_to(outline, DOWN, buff=0.35).align_to(outline, LEFT)
    f_tag = VGroup(txt("field energy", cfg.FONT["small"], cfg.FORCE),
                   txt(f"≈ {fx(100 - 100 * frac)}%", cfg.FONT["small"], cfg.FORCE)).arrange(DOWN, buff=0.1)
    f_tag.next_to(outline, DOWN, buff=0.35).align_to(outline, RIGHT)
    scene.play(FadeIn(outline), FadeIn(mass_tag), run_time=0.6)
    scene.play(GrowFromEdge(quark_bar, LEFT), FadeIn(q_tag), Indicate(proton.quarks, color=cfg.WHITE, scale_factor=1.3),
               run_time=1.4)
    scene.wait(1.0)
    scene.play(GrowFromEdge(field_bar, LEFT), FadeIn(f_tag), proton.cloud.animate.scale(1.05), run_time=2.0)
    play_in(scene, t, 4, Indicate(field_bar, color=cfg.WHITE, scale_factor=1.03), run_time=1.2)

    # --- 4. Mass is energy; the source is richer ----------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(proton, sketch, outline, quark_bar, field_bar, mass_tag, q_tag, f_tag)), run_time=0.7)
    form = chip("mass is a form of energy", cfg.ENERGY, cfg.FONT["body"]).move_to(UP * 2.6)
    scene.play(FadeIn(form, shift=UP * 0.15), run_time=0.8)
    scene.wait(1.6)
    centre = DOWN * 0.6
    source = txt("source of gravity", cfg.FONT["body"], cfg.GOLD).move_to(centre)
    names = [("energy", cfg.ENERGY, LEFT * 4.4 + UP * 0.5), ("momentum", cfg.FAR_CLOCK, RIGHT * 4.4 + UP * 0.5),
             ("pressure", cfg.FORCE, LEFT * 4.4 + DOWN * 1.9), ("stress", cfg.MEASURE, RIGHT * 4.4 + DOWN * 1.9)]
    chips = VGroup(*[chip(n, c, cfg.FONT["label"]).move_to(centre + p) for n, c, p in names])
    links = VGroup(*[Line(c.get_center(), source.get_center(), stroke_color=cfg.MUTED, stroke_width=2,
                          buff=0).set_opacity(0.5) for c in chips])
    for link, c in zip(links, chips):
        link.put_start_and_end_on(c.get_center(), source.get_center())
        link.set_length(link.get_length() - 2.2)
        link.move_to((c.get_center() + source.get_center()) / 2)
    decorative(links)
    scene.play(FadeIn(source, scale=1.05), run_time=0.8)
    scene.play(LaggedStart(*[AnimationGroup(FadeIn(c, shift=(source.get_center() - c.get_center()) * -0.05),
                                            Create(l)) for c, l in zip(chips, links)], lag_ratio=0.4), run_time=2.6)
    finish(scene, t, fill=lambda s: [Indicate(source, color=cfg.WHITE, scale_factor=1.04, run_time=s)])
