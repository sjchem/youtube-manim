"""Scene 20 — Fermi–Dirac and the filled band. The distribution f(E) is
written, then drawn: a sharp step at absolute zero, softening only slightly
as the temperature dial climbs to 300 K (k_BT ≈ 0.026 eV against E_F ≈ 7
eV); a magnified inset around E_F shows the soft edge. A ladder of states:
deep electrons try to move and are blocked (red), electrons near the Fermi
level step into empty states (green) — the thin shell that also explains
Drude's missing heat. Then two cosine bands with their states as dots: a
completely filled band under a field changes nothing (the velocities still
cancel), a half-filled band shifts its occupation and a net green velocity
arrow appears.
"""

from manim_scenes.common import *

F = pm.FERMI
N_K = 26


class Scene20FermiDirac(Scene):
    def construct(self) -> None:
        play_scene(self)


def band_states(at, occupied: Callable[[np.ndarray], np.ndarray], width: float = 5.0, height: float = 1.6) -> VGroup:
    """States of a cosine band E = -2cos k as dots on the curve; filled ones glow blue."""
    at = np.asarray(at, dtype=float)
    ks = -PI + 2 * PI * (np.arange(N_K) + 0.5) / N_K
    curve = VMobject(stroke_color=cfg.MUTED, stroke_width=3).set_points_smoothly(
        [at + [k / PI * width / 2, -np.cos(k) * height / 2, 0] for k in np.linspace(-PI, PI, 80)])
    occ = occupied(ks)
    dots = VGroup()
    for k, o in zip(ks, occ):
        p = at + [k / PI * width / 2, -np.cos(k) * height / 2, 0]
        dots.add(electron_dot(p, 0.09) if o else Circle(radius=0.08, stroke_color=cfg.MUTED, stroke_width=2).move_to(p))
    group = VGroup(curve, dots)
    group.velocity = float(np.sum(np.sin(ks) * occ))
    return group


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "20", "Fermi-Dirac and the filled band")
    law = eq(r"f(E) = \frac{1}{e^{(E-\mu)/k_BT} + 1}", cfg.FONT["section"], cfg.WHITE).move_to(UP * 2.7 + LEFT * 2.6)
    scene.play(Write(law), run_time=1.6)
    axes = plot_axes((0, 10), (0, 1.2), x_length=8.4, y_length=3.2, at=LEFT * 2.3 + DOWN * 0.8, x_label=r"E\ (\text{eV})",
                     y_label="f", y_ticks=[1])
    ef_tick = VGroup(Line(axes.c2p(F.E_F_eV, 0) + DOWN * 0.08, axes.c2p(F.E_F_eV, 0) + UP * 0.08, stroke_color=cfg.GOLD,
                          stroke_width=3), eq("E_F", cfg.FONT["small"], cfg.GOLD).next_to(axes.c2p(F.E_F_eV, 0), DOWN, buff=0.15))
    axes.add(ef_tick)
    temp = Knob(0.0)
    curve = live(VGroup(), lambda: curve_on(axes, lambda e: float(pm.fermi_dirac(e, F.E_F_eV, temp.value)), 0, 10, cfg.ELECTRON,
                                            samples=400))
    scene.play(FadeIn(axes), run_time=0.7)
    scene.play(FadeIn(curve), run_time=0.8)

    # --- 2. T = 0: a sharp step -----------------------------------------------------------------------------------------
    beat(scene, t, 1)
    full = txt("full", cfg.FONT["body"], cfg.ELECTRON).move_to(axes.c2p(3.5, 0.6))
    empty = txt("empty", cfg.FONT["body"], cfg.MUTED).move_to(axes.c2p(8.6, 0.6))
    t0 = eq(r"T = 0", cfg.FONT["section"], cfg.STATE).move_to(RIGHT * 4.9 + UP * 2.7)
    scene.play(FadeIn(full), FadeIn(empty), FadeIn(t0), run_time=0.8)

    # --- 3. Warm it: k_B T = 0.026 eV ------------------------------------------------------------------------------------
    beat(scene, t, 2)
    dial = VGroup(eq("T =", cfg.FONT["section"], cfg.HEAT), DecimalNumber(0, num_decimal_places=0, font_size=cfg.FONT["section"] * 1.3,
                                                                          color=cfg.HEAT), txt("K", cfg.FONT["section"], cfg.HEAT))
    dial.arrange(RIGHT, buff=0.2).move_to(RIGHT * 4.9 + UP * 2.7)
    dial[1].add_updater(lambda m: m.set_value(temp.value))
    dial[2].add_updater(lambda m: m.next_to(dial[1], RIGHT, buff=0.2))
    lens_axes = plot_axes((6.6, 7.5), (0, 1.2), x_length=3.8, y_length=2.4, at=RIGHT * 5.0 + UP * 0.25, x_label="E", y_label="f")
    lens_curve = live(VGroup(), lambda: curve_on(lens_axes, lambda e: float(pm.fermi_dirac(e, F.E_F_eV, temp.value)), 6.6, 7.5,
                                                 cfg.ELECTRON, samples=200))
    lens_frame = SurroundingRectangle(lens_axes, color=cfg.GOLD, buff=0.25, stroke_width=3)
    zoom_tag = txt("zoomed near E_F", cfg.FONT["tiny"], cfg.GOLD).next_to(lens_frame, DOWN, buff=0.15)
    scene.play(fade_through(t0, dial), FadeIn(lens_axes), FadeIn(lens_curve), Create(lens_frame), FadeIn(zoom_tag), run_time=1.0)
    scene.play(temp.to(curve, pm.ROOM_T, rate_func=smooth), run_time=2.6)
    kt = eq(rf"k_BT \approx {fx(pm.kT_eV(), 3)}\ \text{{eV}} \ll E_F \approx {fx(F.E_F_eV)}\ \text{{eV}}", cfg.FONT["body"], cfg.GOLD)
    kt = eq(rf"k_BT \approx {fx(pm.kT_eV(), 3)}\ \text{{eV}} \ll E_F \approx {fx(F.E_F_eV)}\ \text{{eV}}", cfg.FONT["body"],
            cfg.GOLD).move_to(DOWN * 3.6)
    fit_width(kt, 13.6)
    scene.play(FadeIn(kt), run_time=0.8)

    # --- 4. Deep states are locked -----------------------------------------------------------------------------------------
    beat(scene, t, 3)
    for m in (curve, lens_curve, dial[1], dial[2]):
        m.clear_updaters()
    clear(scene, run_time=0.5)
    ys = np.linspace(-3.0, 2.4, 13)
    ef_y = (ys[8] + ys[9]) / 2
    ladder = VGroup(*[level(y, -1.6, 1.6, cfg.MUTED, 3) for y in ys]).shift(LEFT * 3.0)
    electrons = VGroup(*[electron_dot([-3.0 + s * 0.7, y, 0], 0.09) for y in ys[:9] for s in (-1, 1)])
    ef = fermi_line(ef_y, -4.6, -1.4)
    scene.play(FadeIn(ladder), FadeIn(electrons), Create(ef), run_time=0.9)
    deep = electrons[2]
    blocked = CurvedArrow(deep.get_center() + RIGHT * 0.2, deep.get_center() + UP * (ys[2] - ys[1]) + RIGHT * 0.3, color=cfg.RED,
                          stroke_width=5)
    stop = cross_mark(0.2).next_to(blocked, RIGHT, buff=0.15)
    top = electrons[16]
    hop = CurvedArrow(top.get_center() + RIGHT * 0.2, np.array([-2.3, ys[10], 0]), color=cfg.VALID, stroke_width=5)
    scene.play(Create(blocked), Create(stop), run_time=0.8)
    scene.play(Create(hop), top.animate.move_to([-2.3, ys[10], 0]), run_time=1.0)
    notes = VGroup(txt("near E_F: free to change", cfg.FONT["body"], cfg.VALID),
                   txt("deep below: nowhere to go", cfg.FONT["body"], cfg.RED)).arrange(DOWN, buff=1.6, aligned_edge=LEFT)
    notes.move_to(RIGHT * 3.9 + UP * 0.2)
    scene.play(FadeIn(notes), run_time=0.8)

    # --- 5. Drude's missing heat ------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    shell = Rectangle(width=4.2, height=(ys[1] - ys[0]) * 2.4, stroke_width=0, fill_color=cfg.GOLD, fill_opacity=0.15)
    shell.move_to([-3.0, ef_y, 0])
    heat = chip(f"only a thin shell absorbs heat: ≈ {round(100 * pm.electronic_heat_ratio())} %", cfg.GOLD, cfg.FONT["small"])
    heat.move_to(RIGHT * 2.8 + DOWN * 2.6)
    scene.play(FadeIn(shell), FadeIn(heat), run_time=1.0)

    # --- 6. A filled band carries no current ----------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    shift = Knob(0.0)
    filled = live(VGroup(), lambda: band_states(LEFT * 3.6 + UP * 0.2, lambda k: np.ones_like(k, dtype=bool)))
    lab1 = txt("completely filled band", cfg.FONT["body"], cfg.ELECTRON).move_to(LEFT * 3.6 + DOWN * 1.6)
    field = field_arrow(LEFT * 1.0 + UP * 3.0, LEFT * 4.0 + UP * 3.0, cfg.E_FIELD, width=0.09, tip_len=0.3)
    scene.play(FadeIn(filled), FadeIn(lab1), run_time=0.8)
    scene.play(field.grow_in(), run_time=0.7)
    none = eq(r"\textstyle\sum v = 0 \ \Rightarrow\ I = 0", cfg.FONT["body"], cfg.RED).move_to(LEFT * 3.6 + DOWN * 2.6)
    scene.play(FadeIn(none), Wiggle(filled, scale_value=1.02), run_time=1.2)

    # --- 7. A partly filled band responds ----------------------------------------------------------------------------------------
    beat(scene, t, 6)
    half = live(VGroup(), lambda: band_states(RIGHT * 3.6 + UP * 0.2,
                                              lambda k: np.abs(((k + shift.value + PI) % (2 * PI)) - PI) < PI / 2))
    lab2 = txt("partly filled band", cfg.FONT["body"], cfg.STATE).move_to(RIGHT * 3.6 + DOWN * 1.6)
    scene.play(FadeIn(half), FadeIn(lab2), run_time=0.8)
    scene.play(shift.to(half, -2 * PI / N_K * 2.0, rate_func=smooth), run_time=1.6)
    flows = eq(r"\textstyle\sum v \neq 0 \ \Rightarrow\ I \neq 0", cfg.FONT["body"], cfg.VALID).move_to(RIGHT * 3.6 + DOWN * 2.6)
    scene.play(FadeIn(flows), run_time=0.7)

    # --- 8. Electrons AND available states --------------------------------------------------------------------------------------
    beat(scene, t, 7)
    half.clear_updaters()
    filled.clear_updaters()
    needs = caption("carriers + available states", cfg.GOLD)
    scene.play(FadeIn(needs), run_time=0.7)
    finish(scene, t, fill=lambda s: [Indicate(flows, color=cfg.WHITE, scale_factor=1.04)])
