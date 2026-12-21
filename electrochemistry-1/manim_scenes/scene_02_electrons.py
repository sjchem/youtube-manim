"""Scene 02 — Chemistry is about electrons. A schematic atom: a salmon "+"
nucleus inside a soft cloud with four gold electron markers circling
("schematic"). Then two projected 3D atoms (``swap_stage``) drawn at their
real radii (``pm.SWAP``): grey zinc (134 pm) with two gold electron markers,
and later a blue copper(II) ion (73 pm). The two electrons lift off the zinc
and hover; "Charge left behind?" with a countdown. Answer "+2": the zinc
shrinks to Zn²⁺ (74 pm), its tag changes, and the half-equation
Zn → Zn²⁺ + 2e⁻ appears under it with the coral word "oxidation = loss of
electrons". The copper ion fades in, the electrons fly to it, it grows into a
neutral copper atom (128 pm, copper colour) and Cu²⁺ + 2e⁻ → Cu appears with
the cyan word "reduction = gain". Both equations glow on their gold "2e⁻":
"2 lost = 2 gained". Labels "reducing agent: gives e⁻" and "oxidizing agent:
takes e⁻", then the chip "OIL RIG — Oxidation Is Loss, Reduction Is Gain".
Last, a galvanized steel roof: a corrugated sheet with a spangled zinc coat,
gold electrons leaving the zinc first ("the zinc oxidizes first; the steel is
spared").
"""

from manim_scenes.lesson_flow import *

S = pm.SWAP


class Scene02Electrons(Scene):
    def construct(self) -> None:
        play_scene(self)


def schematic_atom(at) -> VGroup:
    cloud = halo(1.55, cfg.CYAN, layers=7, peak_opacity=0.1)
    nucleus = bead(ORIGIN, cfg.PLUS, 0.26, glow=0.6)
    plus = charge_mark("+", 30)
    orbiters = VGroup(*[electron_badge(0.11) for _ in range(4)])
    atom = VGroup(cloud, nucleus, plus, orbiters).move_to(at)
    centre = np.asarray(at, dtype=float)
    phase = [0.0]

    def spin(m, dt):
        phase[0] += 0.9 * dt
        for k, e in enumerate(m):
            a = phase[0] * (1 + 0.15 * k) + k * PI / 2
            r = 0.75 + 0.35 * (k % 2)
            e.move_to(centre + r * np.array([np.cos(a), 0.65 * np.sin(a), 0]))

    orbiters.add_updater(spin)
    spin(orbiters, 0)
    atom.orbiters = orbiters
    return atom


def corrugated_roof(at) -> VGroup:
    """A corrugated galvanized sheet seen at an angle: ridges as shaded strips, a spangled zinc coat."""
    group = VGroup()
    rng = np.random.default_rng(cfg.SEED + 21)
    ridges = 9
    for k in range(ridges):
        x0 = -3.6 + 0.8 * k
        ys = np.linspace(0, 1, 24)
        left = [np.array([x0 + 0.9 * y, 1.6 - 3.2 * y, 0]) for y in ys]
        right = [p + RIGHT * 0.8 for p in left]
        for half, shade in ((0, 0.95), (1, 0.62)):
            a = [p + RIGHT * 0.4 * half for p in left]
            b = [p + RIGHT * 0.4 * (half + 1) for p in left]
            strip = Polygon(*a, *b[::-1], stroke_width=0, fill_color=mu.shade(cfg.ZINC, shade), fill_opacity=1)
            group.add(strip)
        group.add(Line(right[0], right[-1], stroke_color=mu.shade(cfg.ZINC, 0.45), stroke_width=2))
    spangle = VGroup(*[Dot(radius=0.04, color=cfg.WHITE).set_opacity(0.55).move_to(
        [rng.uniform(-3.3, 3.8), rng.uniform(-1.4, 1.4), 0]) for _ in range(40)])
    edge = Line([-3.6, 1.6, 0], [3.6, 1.6, 0], stroke_color=cfg.STEEL, stroke_width=6)
    whole = VGroup(group, spangle, edge).move_to(at)
    whole.coat, whole.edge = group, edge
    return whole


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "02", "Chemistry is about electrons")

    # --- 0. an atom: + nucleus, − electrons ------------------------------------------------------------------------------------
    atom = schematic_atom([-2.6, 0.2, 0]).scale(1.35)
    scene.play(FadeIn(atom, scale=0.9), run_time=0.9)
    nuc = VGroup(charge_mark("+", 36), txt("nucleus", cfg.FONT["body"], cfg.PLUS)).arrange(RIGHT, buff=0.25)
    ele = VGroup(electron_badge(0.13), txt("electrons", cfg.FONT["body"], cfg.ELECTRON)).arrange(RIGHT, buff=0.25)
    keys = VGroup(nuc, ele).arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([3.0, 0.6, 0])
    sch = note("schematic").move_to([-2.6, -2.0, 0])
    scene.play(FadeIn(nuc, shift=LEFT * 0.1), FadeIn(sch), run_time=0.6)
    play_in(scene, t, 1, FadeIn(ele, shift=LEFT * 0.1), run_time=0.6)

    # --- 1. electrons move between atoms: redox ---------------------------------------------------------------------------------
    beat(scene, t, 1)
    redox = VGroup(txt("oxidation + reduction", cfg.FONT["body"], cfg.WHITE),
                   result_label("= redox", cfg.GOLD, cfg.FONT["section"])).arrange(DOWN, buff=0.25).move_to([3.0, -1.6, 0])
    scene.play(FadeIn(redox[0], shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 2, FadeIn(redox[1], shift=UP * 0.1), run_time=0.6)

    # --- 2. zinc gives up two electrons: predict the charge -----------------------------------------------------------------------
    beat(scene, t, 2)
    atom.orbiters.clear_updaters()
    scene.play(*[FadeOut(m) for m in (atom, keys, sch, redox)], run_time=0.5)
    stage, sw = swap_stage(at=[0.0, 1.3, 0], zoom=1.55)
    sw.cu_ion.presence = 0.0
    zn_tag = sw.label(ion_tex("Zn", "", cfg.ZINC, cfg.FONT["section"]), sw.zp, DOWN * 1.7)
    show(scene, stage, 0.8)
    scene.play(stage.fade(zn_tag, 1.0), run_time=0.5)
    scene.play(sw.give.to(stage, 0.42, rate_func=smooth), run_time=1.8)
    ask = VGroup(txt("charge left behind?", cfg.FONT["body"], cfg.GOLD)).move_to([0.0, -1.6, 0])
    scene.play(FadeIn(ask, shift=UP * 0.1), run_time=0.5)
    countdown(scene, [3.2, -1.6, 0], 3)
    beat(scene, t, 3)

    # --- 3. +2: Zn → Zn²⁺ + 2e⁻, oxidation ----------------------------------------------------------------------------------------
    zn2 = sw.label(ion_tex("Zn", "2+", cfg.ZINC, cfg.FONT["section"]), sw.zp, DOWN * 1.7)
    scene.play(FadeOut(ask), sw.shrink.to(stage, 1.0), *stage_swap(stage, zn_tag, zn2), run_time=1.2)
    size = note(f"{pm.RADIUS_PM['Zn'][0]:.0f} pm → {pm.RADIUS_PM['Zn'][1]:.0f} pm").move_to(stage.screen_point(sw.zp) + UP * 1.35)
    scene.play(FadeIn(size), run_time=0.4)
    ox = half_equation([r"\mathrm{Zn}"], [r"\mathrm{Zn^{2+}}", "+", r"2e^-"], 4, cfg.OXIDATION).move_to([0.0, -1.55, 0])
    ox_word = txt("oxidation = loss of electrons", cfg.FONT["body"], cfg.OXIDATION).move_to([0.0, -2.45, 0])
    scene.play(FadeOut(size), Write(ox), run_time=1.2)
    play_in(scene, t, 4, FadeIn(ox_word, shift=UP * 0.1), run_time=0.6)

    # --- 4. Cu²⁺ catches them: reduction ------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    cu2 = sw.label(ion_tex("Cu", "2+", cfg.COPPER_ION, cfg.FONT["section"]), sw.cp, DOWN * 1.7)
    scene.play(stage.fade(sw.cu_ion, 1.0), stage.fade(cu2, 1.0), FadeOut(ox), FadeOut(ox_word), run_time=0.8)
    scene.play(sw.give.to(stage, 1.0, rate_func=smooth), run_time=1.8)
    cu = sw.label(ion_tex("Cu", "", cfg.COPPER, cfg.FONT["section"]), sw.cp, DOWN * 1.7)
    scene.play(sw.become.to(stage, 1.0), *stage_swap(stage, cu2, cu), run_time=1.2)
    red = half_equation([r"\mathrm{Cu^{2+}}", "+", r"2e^-"], [r"\mathrm{Cu}"], 2, cfg.REDUCTION).move_to([0.0, -1.55, 0])
    red_word = txt("reduction = gain of electrons", cfg.FONT["body"], cfg.REDUCTION).move_to([0.0, -2.45, 0])
    scene.play(Write(red), run_time=1.1)
    play_in(scene, t, 5, FadeIn(red_word, shift=UP * 0.1), run_time=0.6)

    # --- 5. the books balance: 2 lost = 2 gained ----------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(red), FadeOut(red_word), run_time=0.4)
    ox.move_to([-3.4, -1.6, 0])
    red.move_to([3.4, -1.6, 0])
    scene.play(FadeIn(ox), FadeIn(red), run_time=0.7)
    marks = VGroup(glow_frame(ox[4], cfg.ELECTRON, buff=0.1), glow_frame(red[2], cfg.ELECTRON, buff=0.1))
    scene.play(Create(marks), run_time=0.7)
    balance = result_label("2 lost = 2 gained", cfg.ELECTRON, cfg.FONT["body"]).move_to([0.0, -2.5, 0])
    play_in(scene, t, 6, FadeIn(balance, shift=UP * 0.1), run_time=0.7)

    # --- 6. the agents, and OIL RIG -------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(*[FadeOut(m) for m in (ox, red, marks, balance)], run_time=0.4)
    giver = lines("reducing agent", "gives e⁻", color=cfg.OXIDATION, size=cfg.FONT["body"]).move_to([-3.9, -1.9, 0])
    taker = lines("oxidizing agent", "takes e⁻", color=cfg.REDUCTION, size=cfg.FONT["body"]).move_to([3.9, -1.9, 0])
    scene.play(FadeIn(giver, shift=UP * 0.1), run_time=0.6)
    scene.wait(1.0)
    scene.play(FadeIn(taker, shift=UP * 0.1), run_time=0.6)
    scene.wait(1.4)
    oil = chip("OIL RIG: Oxidation Is Loss · Reduction Is Gain", cfg.GOLD, cfg.FONT["small"]).move_to([0.0, 3.25, 0])
    play_in(scene, t, 7, FadeIn(oil, shift=DOWN * 0.1), run_time=0.7)

    # --- 7. galvanized steel -------------------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    hide(scene, stage, 0.5, FadeOut(giver), FadeOut(taker), FadeOut(oil))
    roof = corrugated_roof([-2.9, 0.1, 0]).scale(0.82)
    name = txt("galvanized steel", cfg.FONT["section"], cfg.ZINC).move_to([3.9, 2.3, 0])
    coat_t = txt("zinc-coated sheet", cfg.FONT["small"], cfg.ZINC).move_to([3.9, 1.5, 0])
    scene.play(FadeIn(roof, shift=UP * 0.2), FadeIn(name), FadeIn(coat_t), run_time=0.8)
    rng = np.random.default_rng(cfg.SEED + 22)
    sparks = VGroup(*[electron_badge(0.11).move_to([x, y, 0]) for x, y in zip(rng.uniform(-5.6, -0.2, 8),
                                                                                    rng.uniform(-1.0, 1.0, 8))])
    scene.play(LaggedStart(*[s.animate.shift(UP * 1.0).set_opacity(0) for s in sparks], lag_ratio=0.15),
               run_time=1.6)
    first = lines("the zinc oxidizes first:", "the steel is spared", color=cfg.WHITE, size=cfg.FONT["body"])
    first.move_to([4.0, -0.6, 0])
    scene.play(FadeIn(first, shift=UP * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda left: [roof.animate(rate_func=there_and_back).shift(UP * 0.08)])
