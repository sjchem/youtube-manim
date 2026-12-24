"""Scene 07 — Why batteries grow old.

An old phone (the opening plate) with "battery health" counting down from
100 % while a "cycles" counter runs to 1000 (``bm.AGEING.retention``); chip
"no real process is perfectly reversible".

One graphite particle in electrolyte (``AgeingParticle``): grey layers, green
lithium tokens. On the first charge a tan skin forms round it (``form`` 0 → 1);
chip "SEI: solid electrolyte interphase". It protects: a green Li⁺ passes
through the skin (arrow, tick) while a gold e⁻ bounces off (cross); "Li⁺
through · e⁻ blocked · breakdown nearly stops".

Hundreds of cycles: the counter runs to 1000; the skin thickens as
``bm.AGEING.sei(N)`` and tokens move into it and grey out
(``bm.AGEING.trapped(N)``: 4 of 20); chip "trapped lithium: lost for good".

A positive-host particle (``CrackParticle``) swells and shrinks with each
cycle; three cracks open, each lined with fresh tan SEI; chip "fresh surface →
more SEI".

The conceptual retention curve q(N) (``bm.AGEING``) on axes cycles × capacity
%: a dot runs along it, falling fast then slowly; dashed lines at 1000 cycles
and 80 %; note "conceptual curve, not measured data"; chip "80 %: a common
'worn out' mark".

Shelf ageing: a battery on a shelf with a clock hand sweeping; three chips
"electrochemistry", "mechanics", "materials science".
"""

from manim_scenes.lesson_flow import *


class Scene07Ageing(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "07", "Why batteries grow old")
    A = bm.AGEING

    # --- 0. an old phone: battery health falls ----------------------------------------------------------------------------
    phone = device_plate("phone", [-4.0, -0.2, 0], 5.4, powered=True)
    n = ValueTracker(0.0)
    health = text_readout("health", lambda: 100 * A.retention(n.get_value()), "%", cfg.GREEN, size=56)
    health.move_to([2.6, 0.7, 0])
    cyc = text_readout("cycles", n.get_value, "", cfg.MUTED, size=44).move_to([2.6, -0.6, 0])
    scene.play(FadeIn(phone, shift=UP * 0.15), FadeOut(head), run_time=0.7)
    scene.play(FadeIn(health), FadeIn(cyc), run_time=0.5)
    scene.play(n.animate.set_value(A.end_cycles), run_time=4.0, rate_func=smooth)
    rev = chip("no real process is perfectly reversible", cfg.GOLD, cfg.FONT["small"]).move_to([0, -3.2, 0])
    play_in(scene, t, 1, FadeIn(rev, shift=UP * 0.1), run_time=0.6)

    # --- 1. the first charge lays down a skin: the SEI -------------------------------------------------------------------
    beat(scene, t, 1)
    health.clear_updaters()
    cyc.clear_updaters()
    clear(scene, run_time=0.5)
    sea = Rectangle(width=13.6, height=6.4, stroke_width=0, fill_color=cfg.ELECTROLYTE, fill_opacity=0.1).move_to([0, -0.3, 0])
    life = ValueTracker(0.0)
    p = AgeingParticle(life, at=[-2.6, -0.3, 0], R=1.9, unit=0.1)
    p.form.set_value(0.0)
    scene.play(FadeIn(sea), FadeIn(p), run_time=0.8)
    ely = txt("electrolyte", cfg.FONT["small"], cfg.ELECTROLYTE).move_to([-5.4, 2.4, 0])
    gp = txt("graphite particle", cfg.FONT["small"], cfg.GRAPHITE).move_to([-2.6, -2.85, 0])
    scene.play(FadeIn(ely), FadeIn(gp), run_time=0.5)
    first = txt("first charge", cfg.FONT["small"], cfg.GOLD).move_to([3.2, 1.6, 0])
    scene.play(FadeIn(first), run_time=0.4)
    scene.play(p.form.animate.set_value(1.0), run_time=2.4)
    sei = lines("SEI: solid electrolyte", "interphase", color=cfg.SEI, size=cfg.FONT["body"]).move_to([3.2, 0.2, 0])
    arrow = Arrow(sei.get_left() + LEFT * 0.1, p.surface_point(0.25), buff=0.1, color=cfg.SEI, stroke_width=5)
    play_in(scene, t, 2, FadeIn(sei, shift=LEFT * 0.1), GrowArrow(arrow), run_time=0.8)

    # --- 2. a good SEI: ions through, electrons blocked ---------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(sei), FadeOut(arrow), FadeOut(first), run_time=0.4)
    ang_i, ang_e = 0.55, -0.45
    s_i = ValueTracker(0.0)
    out_i = p.o() + (p.R + 1.4) * np.array([math.cos(ang_i), math.sin(ang_i), 0])
    in_i = p.o() + (p.R - 0.4) * np.array([math.cos(ang_i), math.sin(ang_i), 0])
    ion = always_redraw(lambda: bead(out_i + (in_i - out_i) * s_i.get_value(), cfg.LITHIUM_ION, 0.15, glow=1.0))
    scene.add(ion)
    scene.play(s_i.animate.set_value(1.0), run_time=1.4, rate_func=smooth)
    tick = check_mark(0.22).move_to(out_i + UP * 0.45)
    yes = txt("Li⁺ through", cfg.FONT["small"], cfg.LITHIUM_ION).move_to([3.4, 1.4, 0])
    scene.play(FadeIn(tick), FadeIn(yes), run_time=0.4)
    s_e = ValueTracker(0.0)
    out_e = p.o() + (p.R + 1.4) * np.array([math.cos(ang_e), math.sin(ang_e), 0])
    skin = p.surface_point(ang_e)
    el = always_redraw(lambda: bead(out_e + (skin - out_e) * (1 - abs(1 - 2 * s_e.get_value())), cfg.ELECTRON,
                                    0.12, glow=1.0))
    scene.add(el)
    scene.play(s_e.animate.set_value(1.0), run_time=1.6, rate_func=linear)
    cross = cross_mark(0.2).move_to(skin + RIGHT * 0.45 + DOWN * 0.1)
    no = txt("e⁻ blocked", cfg.FONT["small"], cfg.ELECTRON).move_to([3.4, 0.4, 0])
    scene.play(FadeIn(cross), FadeIn(no), run_time=0.4)
    stops = txt("breakdown nearly stops", cfg.FONT["small"], cfg.GREEN).move_to([3.4, -0.6, 0])
    play_in(scene, t, 3, FadeIn(stops), run_time=0.5)

    # --- 3. hundreds of cycles: the skin thickens and traps lithium ----------------------------------------------------
    beat(scene, t, 3)
    ion.clear_updaters()
    el.clear_updaters()
    scene.play(*[FadeOut(m) for m in (ion, el, tick, cross, yes, no, stops)], run_time=0.4)
    count = text_readout("cycles", life.get_value, "", cfg.MUTED, size=48).move_to([3.4, 1.5, 0])
    scene.play(FadeIn(count), run_time=0.4)
    scene.play(life.animate.set_value(A.end_cycles), run_time=5.6, rate_func=linear)
    lost = lines("trapped lithium:", "lost for good", color="#C9C3AE", size=cfg.FONT["small"]).move_to([3.4, -0.2, 0])
    play_in(scene, t, 4, FadeIn(lost, shift=LEFT * 0.1), run_time=0.6)

    # --- 4. swelling and cracking -----------------------------------------------------------------------------------
    beat(scene, t, 4)
    count.clear_updaters()
    p.clear_updaters()
    clear(scene, sea, run_time=0.5)
    cp = CrackParticle(at=[-2.6, -0.3, 0], R=1.9)
    host_t = txt("positive-host particle", cfg.FONT["small"], cfg.HOST).move_to([-2.6, -2.85, 0])
    scene.play(FadeIn(cp), FadeIn(host_t), run_time=0.6)
    sw = txt("swells, shrinks, every cycle", cfg.FONT["small"], cfg.WHITE).move_to([3.4, 1.4, 0])
    scene.play(FadeIn(sw), cp.phase.animate.set_value(2.0), run_time=2.4, rate_func=linear)
    scene.play(cp.phase.animate.set_value(4.0), cp.crack.animate.set_value(1.0), run_time=2.6, rate_func=linear)
    fresh = lines("fresh surface", "→ more SEI", color=cfg.SEI, size=cfg.FONT["small"]).move_to([3.4, -0.2, 0])
    play_in(scene, t, 5, FadeIn(fresh, shift=LEFT * 0.1), cp.phase.animate.set_value(5.0), run_time=1.2,
            rate_func=linear)

    # --- 5. the conceptual retention curve ----------------------------------------------------------------------------
    beat(scene, t, 5)
    cp.clear_updaters()
    clear(scene, run_time=0.5)
    top = A.end_cycles * 1.2
    axes = plot_axes((0, top, 200), (60, 106, 2), x_length=10.0, y_length=4.6, at=[-0.4, -0.25, 0],
                     x_label=r"\text{cycles}", y_label=r"\text{capacity}\ \%", x_ticks=(0, 500, A.end_cycles),
                     y_ticks=(60, 80, 100))
    scene.play(FadeIn(axes), run_time=0.7)
    q = lambda c: 100 * A.retention(c)
    curve = curve_on(axes, q, 0, top, cfg.CAPACITY)
    run = ValueTracker(0.0)
    dot = always_redraw(lambda: bead(axes.c2p(run.get_value(), q(run.get_value())), cfg.CAPACITY, 0.13, glow=1.2))
    scene.add(dot)
    scene.play(Create(curve), run.animate.set_value(top), run_time=4.0, rate_func=linear)
    fast = txt("fast at first, then slowly", cfg.FONT["small"], cfg.WHITE).move_to([2.6, 1.6, 0])
    scene.play(FadeIn(fast), run_time=0.4)
    end = axes.c2p(A.end_cycles, q(A.end_cycles))
    guides = VGroup(DashedLine(axes.c2p(A.end_cycles, 60), end, stroke_color=cfg.MUTED, stroke_width=3),
                    DashedLine(axes.c2p(0, q(A.end_cycles)), end, stroke_color=cfg.MUTED, stroke_width=3))
    scene.play(Create(guides), Flash(end, color=cfg.CAPACITY), run_time=0.8)
    mark = chip(f"{round(q(A.end_cycles))} %: a common 'worn out' mark", cfg.CAPACITY, cfg.FONT["small"])
    mark.move_to([1.2, -3.35, 0])
    concept = note("conceptual curve, not measured data").move_to([0, 3.1, 0])
    scene.play(FadeIn(mark, shift=UP * 0.1), FadeIn(concept), run_time=0.6)
    play_in(scene, t, 6, Indicate(mark, color=cfg.CAPACITY, scale_factor=1.04), run_time=0.8)

    # --- 6. shelf ageing; three sciences at once ----------------------------------------------------------------------
    beat(scene, t, 6)
    dot.clear_updaters()
    clear(scene, run_time=0.5)
    shelf = Line([-6.0, -1.0, 0], [-1.6, -1.0, 0], stroke_color="#8A6B4E", stroke_width=10)
    cell = cell_can([-3.8, -0.05, 0], height=1.8, width=0.6, wrap=cfg.GREEN)
    face = Circle(radius=0.75, stroke_color=cfg.MUTED, stroke_width=4).move_to([-3.8, 1.9, 0])
    hand = Line(face.get_center(), face.get_center() + UP * 0.6, stroke_color=cfg.GOLD, stroke_width=5)
    scene.play(FadeIn(shelf), FadeIn(cell), FadeIn(face), FadeIn(hand), run_time=0.6)
    scene.play(Rotate(hand, -TAU * 1.5, about_point=face.get_center()), run_time=2.2, rate_func=linear)
    fields = VGroup(chip("electrochemistry", cfg.CYAN, cfg.FONT["small"]),
                    chip("mechanics", cfg.HOST, cfg.FONT["small"]),
                    chip("materials science", cfg.GREEN, cfg.FONT["small"])).arrange(DOWN, buff=0.35)
    fields.move_to([3.2, 0.3, 0])
    scene.play(LaggedStart(*[FadeIn(f, shift=LEFT * 0.15) for f in fields], lag_ratio=0.35), run_time=1.5)
    finish(scene, t, fill=lambda s: [Rotate(hand, -TAU * s / 2.2, about_point=face.get_center(), rate_func=linear)])
