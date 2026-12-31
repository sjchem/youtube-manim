"""Scene 16 — Turbulent pipes. A turbulent pipe with purple swirls opens
the scene, then the Darcy–Weisbach equation ΔP = f (L/D)(ρU²/2) arrives,
each term labelled (friction factor, length over diameter, kinetic energy
per volume). Halving D at a fixed flow rate: factors appear under the terms,
U² ×16 and L/D ×2, while f gets a "?"; together "∝ 1/D⁵: ×32 if f stayed
constant" (``momentum_models.TURB.constant_f``). Then a Moody chart computed
on log axes: the laminar line 64/Re, and Colebrook curves for a smooth pipe
and for commercial steel in the 0.1 m and 0.05 m pipes, labelled "computed
from Colebrook". Water at 1 m/s: dots mark the big pipe (Re 10⁵) and the
half-size pipe (Re 2×10⁵) on the smooth and steel curves, and bars on the
right compare the ratios: a dashed 32 (constant f), smooth ≈ 28, steel ≈ 33.
Last, hydraulic power P = QΔP: for the laminar process line a pump icon spins
faster as a readout climbs from 63 W to 1 kW (``POWER_USE``), with a note that
pump efficiency and the rest of the system are not counted.
"""

from manim_scenes.lesson_flow import *

T, PW = pm.TURB, pm.POWER_USE
RE0, F0 = 3.0, -2.2                       # chart: log10 Re and log10 f at the origin
CHART = Graph(origin=[-6.3, -2.75, 0], x_unit=1.6, y_unit=4.5, x_range=(0, 4.1), y_range=(0, 1.22),
              x_label=r"\mathrm{Re}", y_label="f", grid=False, label_color=cfg.WHITE, tick_size=34,
              x_ticks=(0, 1, 2, 3), tick_tex={k: rf"10^{k + 3}" for k in range(4)},
              y_ticks=tuple(np.log10(v) - F0 for v in (0.01, 0.02, 0.05)),
              y_tick_tex={np.log10(v) - F0: f"{v:g}" for v in (0.01, 0.02, 0.05)})


class Scene16Turbulent(Scene):
    def construct(self) -> None:
        play_scene(self)


def cp(re: float, f: float) -> np.ndarray:
    return CHART.p(np.log10(re) - RE0, np.log10(f) - F0)


def colebrook_curve(rel: float, color: str, width: float = 5) -> VMobject:
    res = np.logspace(np.log10(pm.TURBULENT_LIMIT), 7, 120)
    return polyline([cp(re, pm.colebrook(re, rel)) for re in res], color, width)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "16", "Turbulent pipes")
    clock = Knob(0.0)
    holder = VMobject()
    drive(holder, clock, 1.0)
    scene.add(holder)

    # --- 0. Darcy–Weisbach -------------------------------------------------------------------------------------------------------------
    view = PipeView([0, 2.35, 0], 11.0, 0.7)
    tube = view.body()
    swirls = VGroup(*[swirl(view.p(x, s), 0.32, cfg.EDDY, clockwise=k % 2 == 0, width=4)
                      for k, (x, s) in enumerate(((0.12, 0.3), (0.3, -0.35), (0.48, 0.25), (0.66, -0.3), (0.84, 0.3)))])
    scene.play(FadeIn(tube), LaggedStart(*[FadeIn(s_, scale=0.6) for s_ in swirls], lag_ratio=0.15), run_time=1.0)
    for s_ in swirls:
        c = s_.get_center()
        s_.add_updater(lambda m, dt, c=c: m.rotate(-1.8 * dt, about_point=c))
    darcy = eq([r"\Delta P", "=", "f", r"\,\frac{L}{D}", r"\,\frac{\rho U^2}{2}"], cfg.FONT["hero"])
    paint(darcy, {0: cfg.PRESSURE, 2: cfg.EDDY, 3: cfg.GEOM, 4: cfg.VEL})
    darcy.move_to([0, 0.5, 0])
    name = txt("Darcy–Weisbach", cfg.FONT["section"], cfg.RESULT).next_to(darcy, UP, buff=0.35)
    scene.wait(1.6)
    for s_ in swirls:
        s_.clear_updaters()
    scene.play(FadeOut(swirls), FadeOut(tube), run_time=0.6)
    scene.play(Write(darcy), FadeIn(name), run_time=1.4)
    notes = VGroup(txt("f: friction factor", cfg.FONT["body"], cfg.EDDY),
                   txt("L/D: length over diameter", cfg.FONT["body"], cfg.GEOM),
                   txt("ρU²/2: kinetic energy per volume", cfg.FONT["body"], cfg.VEL)).arrange(DOWN, buff=0.18)
    notes.move_to([0, -2.2, 0])
    scene.play(LaggedStart(*[FadeIn(n, shift=UP * 0.1) for n in notes], lag_ratio=0.3), run_time=1.2)
    play_in(scene, t, 1, Wait(), run_time=0.5)

    # --- 1. halve D at fixed Q: U² ×16, L/D ×2 → ×32 if f were constant -------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(notes), FadeOut(name), run_time=0.5)
    scene.play(darcy.animate.move_to([0, 1.7, 0]), run_time=0.6)
    u_fac = round(pm.MYSTERY.speed_factor ** 2)
    factors = VGroup(eq(rf"\times {fx(u_fac)}", cfg.FONT["section"], cfg.VEL).next_to(darcy[4], DOWN, buff=0.45),
                     eq(rf"\times {fx(P_ld := pm.PIPE.diameter / pm.SMALL.diameter)}", cfg.FONT["section"], cfg.GEOM)
                     .next_to(darcy[3], DOWN, buff=0.45),
                     eq("?", cfg.FONT["section"], cfg.EDDY).next_to(darcy[2], DOWN, buff=0.45))
    floor_y = darcy.get_bottom()[1] - 0.5
    for fac, term in zip(factors, (darcy[4], darcy[3], darcy[2])):
        fac.move_to([term.get_center()[0], floor_y, 0], aligned_edge=UP)
    speed = txt(f"U × {fx(pm.MYSTERY.speed_factor)}", cfg.FONT["body"], cfg.VEL).next_to(factors[0], RIGHT, buff=0.5)
    scene.wait(0.6)
    scene.play(FadeIn(speed, shift=UP * 0.1), run_time=0.5)
    scene.play(FadeIn(factors[0], shift=UP * 0.1), run_time=0.6)
    scene.wait(1.6)
    scene.play(FadeIn(factors[1], shift=UP * 0.1), run_time=0.6)
    scene.wait(1.0)
    fifth = eq(r"\Delta P \propto \frac{1}{D^5}", cfg.FONT["hero"], cfg.PRESSURE).move_to([-2.6, -2.0, 0])
    scene.play(FadeIn(fifth, shift=UP * 0.1), run_time=0.8)
    scene.wait(1.0)
    scene.play(FadeIn(factors[2], scale=1.2), run_time=0.5)
    const = boxed(txt(f"× {fx(T.constant_f)} if f stayed constant", cfg.FONT["body"], cfg.PRESSURE), cfg.PRESSURE)
    const.move_to([3.4, -2.0, 0])
    play_in(scene, t, 2, FadeIn(const, scale=1.05), run_time=0.8)

    # --- 2. f depends on Re and roughness: a computed Moody chart --------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.6)
    scene.play(FadeIn(CHART.group), run_time=0.8)
    laminar = polyline([cp(re, 64 / re) for re in np.logspace(3.0, np.log10(pm.LAMINAR_LIMIT), 40)],
                       regime_color(1000), 6)
    lam_tag = eq(r"\frac{64}{\mathrm{Re}}", cfg.FONT["body"], regime_color(1000))
    lam_tag.move_to(cp(1000, 64 / 1000) + RIGHT * 0.75 + UP * 0.25)
    scene.play(Create(laminar), FadeIn(lam_tag), run_time=1.0)
    smooth = colebrook_curve(0.0, cfg.WHITE)
    steel_big = colebrook_curve(T.roughness / T.big.diameter, cfg.WALL)
    steel_small = colebrook_curve(T.roughness / T.small.diameter, mu.mix(cfg.WALL, cfg.WHITE, 0.4))
    scene.play(Create(smooth), run_time=1.2)
    scene.play(Create(steel_big), Create(steel_small), run_time=1.2)
    keys = VGroup(txt("smooth", cfg.FONT["small"], cfg.WHITE), txt("steel, 0.1 m", cfg.FONT["small"], cfg.WALL),
                  txt("steel, 0.05 m", cfg.FONT["small"], mu.mix(cfg.WALL, cfg.WHITE, 0.4)))
    for key, curve, nudge in zip(keys, (smooth, steel_big, steel_small), (0.0, -0.12, 0.12)):
        key.next_to(curve.get_end(), RIGHT, buff=0.15).shift(UP * nudge)
    source = VGroup(txt("Moody chart,", cfg.FONT["body"], cfg.RESULT), txt("computed from Colebrook", cfg.FONT["body"],
                                                                         cfg.RESULT)).arrange(DOWN, buff=0.12)
    fit_width(source, 5.2)
    source.move_to([4.9, 2.3, 0])
    sim = txt("as process simulators do", cfg.FONT["small"], cfg.MUTED).next_to(source, DOWN, buff=0.2)
    scene.play(FadeIn(keys), FadeIn(source), run_time=0.8)
    play_in(scene, t, 3, FadeIn(sim), run_time=0.6)

    # --- 3. water at 1 m/s: smooth ≈ 28×, steel ≈ 33× ------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(source, sim)), run_time=0.4)
    dots = VGroup()
    for pipe, rel_big in ((T.big, 0.0), (T.small, 0.0), (T.big, T.roughness / T.big.diameter),
                          (T.small, T.roughness / T.small.diameter)):
        dots.add(glow_dot(cp(pipe.reynolds, pm.colebrook(pipe.reynolds, rel_big)), cfg.VEL, 0.1, 1.6))
    water = txt("Water · Same flow rate", cfg.FONT["small"], cfg.VEL).move_to([5.13, 2.95, 0])
    scene.play(FadeIn(water), run_time=0.5)
    scene.play(FadeIn(dots[0], scale=1.4), FadeIn(dots[1], scale=1.4), run_time=0.8)
    scene.wait(1.2)
    bar_max = 3.4
    base_y = -2.75
    bars = VGroup()
    for k, (value, color, label, dashed) in enumerate(((T.constant_f, cfg.MUTED, "f fixed", True),
                                                       (T.smooth, cfg.WHITE, "smooth", False),
                                                       (T.steel, cfg.WALL, "steel", False))):
        x = 3.35 + 1.75 * k
        h = bar_max * value / T.steel
        if dashed:
            bar = DashedVMobject(Rectangle(width=0.8, height=h, stroke_color=color, stroke_width=3), num_dashes=24)
        else:
            bar = vbar(h, color, width=0.8)
        bar.move_to([x, base_y, 0], aligned_edge=DOWN)
        text = (rf"\times {fx(value)}" if dashed else rf"\approx {fx(round(value))}\times")
        val = eq(text, cfg.FONT["body"], color).next_to(bar, UP, buff=0.15)
        lab = txt(label, cfg.FONT["small"], color).next_to([x, base_y, 0], DOWN, buff=0.15)
        bars.add(VGroup(bar, val, lab))
    scene.play(FadeIn(bars[0]), run_time=0.6)
    scene.play(GrowFromEdge(bars[1][0], DOWN), FadeIn(bars[1][1:]), run_time=0.8)
    scene.wait(1.6)
    scene.play(FadeIn(dots[2], scale=1.4), FadeIn(dots[3], scale=1.4), run_time=0.8)
    rough = VGroup(txt("narrow pipe:", cfg.FONT["small"], cfg.WALL), txt("relatively rougher", cfg.FONT["small"], cfg.WALL))
    rough.arrange(DOWN, buff=0.08).move_to([5.2, 2.0, 0])
    scene.play(FadeIn(rough), run_time=0.5)
    play_in(scene, t, 4, GrowFromEdge(bars[2][0], DOWN), FadeIn(bars[2][1:]), run_time=0.8)

    # --- 4. hydraulic power Q·ΔP: 63 W → 1 kW ---------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.6)
    power = eq([r"P", "=", r"Q", r"\,\Delta P"], cfg.FONT["hero"])
    paint(power, {0: cfg.HEAT, 2: cfg.VEL, 3: cfg.PRESSURE})
    power.move_to([0, 2.3, 0])
    scene.play(Write(power), run_time=1.0)
    spin = Knob(0.0)
    rate = Knob(1.0)
    drive(holder, spin, rate)
    icon = pump([-3.6, -0.4, 0], 1.4, angle=lambda: spin())
    scene.play(FadeIn(icon), run_time=0.6)
    line = txt("our laminar process line", cfg.FONT["body"], cfg.WHITE).move_to([2.4, 0.9, 0])
    scene.play(FadeIn(line), run_time=0.5)
    level = Knob(PW.before)
    meter = readout("P \\approx", lambda: level(), 0, "W", cfg.HEAT, size=60).move_to([2.4, -0.3, 0])
    scene.play(FadeIn(meter), run_time=0.5)
    scene.wait(1.0)
    scene.play(level.to(holder, PW.after, rate_func=rate_functions.ease_in_quad), rate.to(holder, 6.0), run_time=3.0)
    meter.clear_updaters()
    kw = eq(rf"\approx {fx(PW.after_kw)}\ \mathrm{{kW}}", cfg.FONT["section"], cfg.HEAT).next_to(meter, DOWN, buff=0.35)
    scene.play(FadeIn(kw, shift=UP * 0.1), run_time=0.6)
    note = txt("before pump efficiency and the rest of the system", cfg.FONT["small"], cfg.MUTED).move_to([0, -3.0, 0])
    scene.play(FadeIn(note), run_time=0.5)
    finish(scene, t, fill=lambda s_: [Indicate(kw, color=cfg.HEAT, scale_factor=1.06)])
