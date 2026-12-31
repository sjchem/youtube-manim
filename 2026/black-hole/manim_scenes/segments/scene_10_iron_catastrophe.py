"""Scene 10 — the iron catastrophe. A massive star's cross-section builds up
like an onion as the narration names each fuel: hydrogen, helium, carbon,
neon, oxygen, silicon, each a shell with its symbol, and finally a grey iron
core. Two chips give quoted burn times for a 25-solar-mass star: hydrogen for
millions of years, silicon for about a day. On the right a computed
liquid-drop binding-energy curve rises and peaks in the iron group: fusion
up to iron releases energy, beyond it costs energy (red). e⁻ + p → n + ν
appears while neutrinos stream out of the core. Then every shell plunges
inward in under a second, and the star detonates: a white flash and an
expanding shell of glowing debris — a supernova.
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene10IronCatastrophe(Scene):
    def construct(self) -> None:
        play_scene(self)


SHELLS = (("H", 3.0, "#FFD166"), ("He", 2.55, "#FFB347"), ("C", 2.15, "#FF9F43"), ("Ne", 1.8, "#FF7A59"),
          ("O", 1.45, "#F0605D"), ("Si", 1.1, "#C8506A"), ("Fe", 0.72, "#8A8F99"))


def play_scene(scene: Scene) -> None:
    t = start(scene, "10")
    centre = LEFT * 3.6 + UP * 0.1
    corona = halo(3.0 * 1.6, cfg.STAR_SURFACE, layers=6, peak_opacity=0.1).move_to(centre)

    def shell(k: int) -> VGroup:
        name, outer, color = SHELLS[k]
        inner = SHELLS[k + 1][1] if k + 1 < len(SHELLS) else 0.0
        ring = (AnnularSector(inner_radius=inner, outer_radius=outer, angle=TAU, stroke_width=0, fill_color=color,
                              fill_opacity=0.95) if inner else
                Circle(radius=outer, stroke_width=0, fill_color=color, fill_opacity=1)).move_to(centre)
        edge = Circle(radius=outer, stroke_color=mu.shade(color, 0.6), stroke_width=2).move_to(centre)
        mid = (inner + outer) / 2 if inner else 0.0
        # A legend column beside the star, with a leader line into the shell.
        y = 2.7 - 0.88 * k
        label = txt(name, cfg.FONT["body"], color).move_to([0.55, y, 0])
        swatch = Circle(radius=0.13, stroke_width=0, fill_color=color, fill_opacity=1).move_to([0.0, y, 0])
        towards = np.array([0.0, y, 0]) - centre
        towards /= np.linalg.norm(towards)
        leader = Line(swatch.get_left() + LEFT * 0.05, centre + towards * max(mid, 0.25), stroke_color=color,
                      stroke_width=2, stroke_opacity=0.8)
        return VGroup(ring, edge, VGroup(leader, swatch, label))

    shells = [shell(k) for k in range(len(SHELLS))]

    # --- 0. The onion builds ------------------------------------------------------------------------------------
    scene.play(FadeIn(corona), FadeIn(shells[0], scale=0.95), run_time=1.0)
    cue(scene, t, 4.2)
    for k in range(1, 6):
        scene.play(FadeIn(shells[k], scale=0.85), run_time=0.45)
        scene.wait(0.12)
    play_in(scene, t, 1, Wait(0.1), run_time=0.1)

    # --- 1. An iron core; each stage faster ---------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeIn(shells[6], scale=0.6), run_time=0.8)
    hydrogen = chip(f"H: ≈ {fx(pm.BURN_TIMES_YR['H'] / 1e6)} million years", "#FFD166", cfg.FONT["body"])
    silicon = chip(f"Si: ≈ {fx(pm.BURN_TIMES_YR['Si'] * 365.25)} day", "#C8506A", cfg.FONT["body"])
    VGroup(hydrogen, silicon).arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to(RIGHT * 4.3 + UP * 0.6)
    scene.wait(3.2)
    scene.play(FadeIn(hydrogen, shift=LEFT * 0.2), run_time=0.7)
    scene.wait(1.4)
    scene.play(FadeIn(silicon, shift=LEFT * 0.2), run_time=0.7)
    star_note = txt("a 25-solar-mass star", cfg.FONT["tiny"], cfg.MUTED).next_to(silicon, DOWN, buff=0.3, aligned_edge=LEFT)
    play_in(scene, t, 2, FadeIn(star_note), run_time=0.6)

    # --- 2. Iron is a dead end -----------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(hydrogen, silicon, star_note)), run_time=0.5)
    axes = plot_axes((0, 240, 60), (0, 9.5, 3), x_length=5.2, y_length=3.6, at=RIGHT * 4.4 + DOWN * 0.1,
                     x_label=r"A", y_label=r"B/A", x_color=cfg.MUTED, y_color=cfg.GOLD)
    curve = curve_on(axes, lambda a: float(pm.binding_per_nucleon(np.array([a]))[0]), 12, 238, cfg.GOLD)
    peak_a = pm.most_bound_mass_number()
    peak = glow_dot(axes.c2p(peak_a, float(pm.binding_per_nucleon(np.array([peak_a]))[0])), cfg.WHITE, 0.11)
    fe = txt("iron", cfg.FONT["small"], cfg.WHITE).next_to(peak, UP, buff=0.25)
    scene.play(Create(axes), run_time=0.7)
    scene.play(Create(curve), run_time=1.8)
    scene.play(FadeIn(peak, scale=1.5), FadeIn(fe), run_time=0.6)
    release = txt("fusion releases", cfg.FONT["tiny"], cfg.GREEN).move_to(axes.c2p(40, 4.2))
    costs = txt("costs energy", cfg.FONT["tiny"], cfg.WARNING).move_to(axes.c2p(170, 6.0))
    scene.play(FadeIn(release), run_time=0.6)
    scene.play(FadeIn(costs), Indicate(shells[6][0], color=cfg.WARNING, scale_factor=1.08), run_time=0.9)
    play_in(scene, t, 3, Wait(0.1), run_time=0.1)

    # --- 3. Electrons squeezed into protons -------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(axes, curve, peak, fe, release, costs)), run_time=0.5)
    capture = eq([r"e^-", r"+", r"p", r"\;\rightarrow\;", r"n", r"+", r"\nu_e"], cfg.FONT["title"])
    paint(capture, {0: cfg.BLUE, 2: cfg.CORAL, 4: cfg.MUTED, 6: cfg.WHITE}).move_to(RIGHT * 4.2 + UP * 1.2)
    scene.play(Write(capture), run_time=1.2)
    neutrinos = burst_dots(centre, 36, cfg.SEED + 10, color=cfg.WHITE, radius=0.035)
    scene.add(neutrinos)
    play_in(scene, t, 4, *[d.animate.move_to(centre + d.d * 7.5 * d.v).set_opacity(0) for d in neutrinos],
            VGroup(shells[6][0], shells[6][1]).animate.scale(0.85, about_point=centre), run_time=2.4, rate_func=linear)

    # --- 4. Collapse in under a second ----------------------------------------------------------------------
    beat(scene, t, 4)
    scene.remove(neutrinos)
    quick = chip("< 1 second", cfg.WARNING, cfg.FONT["section"]).move_to(RIGHT * 4.2 + DOWN * 1.2)
    scene.play(*[VGroup(s[0], s[1]).animate.scale(0.12, about_point=centre) for s in shells],
               *[FadeOut(s[2]) for s in shells], corona.animate.scale(0.3),
               FadeIn(quick), run_time=1.0, rate_func=rush_into)
    play_in(scene, t, 5, Wait(0.1), run_time=0.1)

    # --- 5. Supernova ------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(capture), FadeOut(quick), run_time=0.3)
    flash = Circle(radius=0.3, stroke_width=0, fill_color=cfg.WHITE, fill_opacity=1).move_to(centre)
    debris = burst_dots(centre, 140, cfg.SEED + 11, color=cfg.GOLD, radius=0.06)
    debris2 = burst_dots(centre, 90, cfg.SEED + 12, color=cfg.CORAL, radius=0.05)
    scene.add(flash, debris, debris2)
    scene.remove(*shells, corona)
    label = result_label("supernova", cfg.GOLD, cfg.FONT["title"]).move_to(RIGHT * 3.8 + DOWN * 2.8)
    scene.play(flash.animate.scale(22).set_opacity(0),
               *[d.animate.move_to(centre + d.d * 5.8 * d.v).set_opacity(0.15) for d in debris],
               *[d.animate.move_to(centre + d.d * 4.2 * d.v).set_opacity(0.1) for d in debris2],
               FadeIn(label, scale=1.2), run_time=3.0, rate_func=rate_functions.ease_out_cubic)
    remnant = glow_dot(centre, cfg.NEUTRON, 0.1)
    scene.play(FadeIn(remnant, scale=2.0), run_time=0.6)
    finish(scene, t, fill=lambda s: [remnant.animate(run_time=s, rate_func=there_and_back).scale(1.8),
                                      *[d.animate(run_time=s).shift(d.d * 0.8 * d.v).set_opacity(0.0) for d in debris]])
