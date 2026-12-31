"""Scene 08 — Momentum diffusivity. The boxed definition ν = μ/ρ arrives with
"kinematic viscosity" and a chip "units m²/s: a diffusivity"; below it a
gold velocity profile soaks down from a sliding plate ("how fast momentum
spreads", the exact start-up solution). The screen clears for a race: two 1 cm films (``momentum_models
.RACE``), water on the left and honey on the right, with still bottoms and
top plates ready. "Where does the bottom layer feel the pull first?" and a
countdown. Both plates start together and a clock runs from 0 to 0.1 s (in
slow motion): honey's profile snaps straight almost at once, while water's
motion is still trapped near its plate — both drawn from the exact start-up
solution at the real times. Labels give the spreading times h²/ν, about
100 s and about 0.02 s, and a gold "5000 × faster". Green force arrows then
show why honey resists: at the same speed its plate needs a far larger pull.
Finally, on τ-versus-du/dy axes drawn one curve at a time: Newtonian (a
straight line: water, air, most oils), shear-thinning (ketchup, paint,
blood) and shear-thickening (cornstarch in water), marked illustrative.
"""

from manim_scenes.lesson_flow import *

R, PL = pm.RACE, pm.PLATE
VIEWS = {"water": PlateView([-3.2, 0.2, 0], 5.0, 2.8), "honey": PlateView([4.0, 0.2, 0], 5.0, 2.8)}
FLUIDS = {"water": pm.WATER, "honey": pm.HONEY}
COLORS = {"water": cfg.WATER_FILL, "honey": cfg.HONEY_FILL}
REACH = 3.4
T_END = 0.1                    # seconds of real time replayed


class Scene08Diffusivity(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "08", "Momentum diffusivity")

    # --- 0. ν = μ/ρ: a diffusivity -----------------------------------------------------------------------------------------------
    defn = boxed(eq([r"\nu", "=", r"\frac{\mu}{\rho}"], cfg.FONT["hero"]), cfg.VISC).move_to([-3.2, 1.4, 0])
    paint(defn.body, {0: cfg.VISC, 2: cfg.VISC})
    kin = txt("kinematic viscosity", cfg.FONT["body"], cfg.VISC).next_to(defn, DOWN, buff=0.35)
    scene.play(FadeIn(defn, scale=1.05), run_time=0.9)
    scene.play(FadeIn(kin, shift=UP * 0.1), run_time=0.6)
    units = chip("units m²/s: a diffusivity", cfg.VISC, cfg.FONT["body"]).move_to([3.4, 1.85, 0])
    scene.wait(1.4)
    scene.play(FadeIn(units, shift=LEFT * 0.1), run_time=0.7)
    demo = PlateView([3.4, -0.35, 0], 5.2, 2.2)
    soak = ValueTracker(0.002)
    frac = lambda eta: PL.u_frac(eta, soak.get_value())
    scene.play(FadeIn(VGroup(demo.film(cfg.LIQUID_FILL, 0.4), demo.bottom(), demo.top())), run_time=0.6)
    arrows, line = demo.arrows(frac, 3.0, 0.14, 7), demo.curve(frac, 3.0, 0.14)
    scene.add(arrows, line)
    tag = txt("how fast momentum spreads", cfg.FONT["body"], cfg.VEL).move_to([0, -2.75, 0])
    scene.play(soak.animate(rate_func=linear).set_value(0.45), FadeIn(tag, shift=UP * 0.1), run_time=4.5)
    arrows.clear_updaters()
    line.clear_updaters()
    play_in(scene, t, 1, FadeIn(tag, shift=UP * 0.1), run_time=0.8)

    # --- 1. the race: predict ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.6)
    real = ValueTracker(0.0)
    parts = {}
    for key, view in VIEWS.items():
        nu = FLUIDS[key].nu
        frac = (lambda eta, nu=nu: PL.u_frac(eta, nu * real.get_value() / R.gap ** 2))
        group = VGroup(view.film(COLORS[key], 0.45), view.bottom(), view.top())
        name = txt(key, cfg.FONT["section"], COLORS[key]).next_to(group, UP, buff=0.62)
        brace = BraceBetweenPoints(view.p(0, 0) + LEFT * 0.25, view.p(0, 1) + LEFT * 0.25, LEFT, color=cfg.GEOM)
        gap_tag = eq(rf"{fx(R.gap_cm)}\ \mathrm{{cm}}", cfg.FONT["small"], cfg.GEOM).next_to(brace, LEFT, buff=0.1)
        parts[key] = SimpleNamespace(view=view, frac=frac, group=group, name=name, brace=brace, gap=gap_tag)
        scene.play(FadeIn(group), FadeIn(name), GrowFromCenter(brace), FadeIn(gap_tag), run_time=0.8)
    ask = txt("Where does the bottom layer feel the pull first?", cfg.FONT["body"], cfg.ANCHOR)
    fit_width(ask, 11.0)
    ask.move_to([-0.7, -2.6, 0])
    scene.play(FadeIn(ask, shift=UP * 0.1), run_time=0.6)
    countdown(scene, [6.3, -2.6, 0], 3)

    # --- 2. go: honey snaps straight, water lags ----------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(ask), run_time=0.4)
    for key, part in parts.items():
        part.arrows = part.view.arrows(part.frac, REACH, 0.12, 7)
        part.curve = part.view.curve(part.frac, REACH, 0.12)
        scene.add(part.arrows, part.curve)
    timer = readout("t =", real.get_value, 2, "s", cfg.WHITE, size=46).move_to([0, -2.4, 0])
    slow = txt("slow motion", cfg.FONT["small"], cfg.MUTED).next_to(timer, RIGHT, buff=0.6)
    scene.play(FadeIn(timer), FadeIn(slow), run_time=0.5)
    scene.play(real.animate(rate_func=linear).set_value(T_END), run_time=5.0)
    times = {"water": R.water_time, "honey": R.honey_time}
    labels = VGroup()
    for key, part in parts.items():
        decimals = 0 if times[key] >= 1 else 2
        lab = eq(rf"h^2/\nu \approx {fx(times[key], decimals)}\ \mathrm{{s}}", cfg.FONT["body"], COLORS[key])
        lab.next_to(part.group, DOWN, buff=0.35)
        labels.add(lab)
    scene.play(FadeOut(VGroup(timer, slow)), run_time=0.4)
    scene.play(FadeIn(labels[0], shift=UP * 0.1), run_time=0.7)
    scene.wait(1.6)
    scene.play(FadeIn(labels[1], shift=UP * 0.1), run_time=0.7)
    faster = boxed(txt(f"{grouped(R.ratio).replace(chr(92) + ',', ',')} × faster", cfg.FONT["section"], cfg.RESULT))
    faster.move_to([4.0, -3.2, 0])
    play_in(scene, t, 3, FadeIn(faster, scale=1.05), run_time=0.8)

    # --- 3. strong coupling, strong resistance -----------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(labels, faster)), run_time=0.5)
    pulls = VGroup()
    for key, length in (("water", 0.45), ("honey", 2.4)):
        mid = parts[key].group[2].get_center()
        lift = UP * 0.34
        pulls.add(VecArrow(mid + lift + LEFT * length / 2, mid + lift + RIGHT * length / 2, cfg.BAL, width=0.14,
                           live=False))
    same = txt("same speed: honey's plate needs a far bigger pull", cfg.FONT["body"], cfg.BAL).move_to([0, -2.7, 0])
    fit_width(same, 13.0)
    scene.play(LaggedStart(*[FadeIn(p, shift=RIGHT * 0.2) for p in pulls], lag_ratio=0.4), run_time=1.0)
    play_in(scene, t, 4, FadeIn(same, shift=UP * 0.1), run_time=0.8)

    # --- 4. Newtonian and non-Newtonian ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    for part in parts.values():
        part.arrows.clear_updaters()
        part.curve.clear_updaters()
    clear(scene, run_time=0.6)
    g = Graph(origin=[-5.8, -1.95, 0], x_unit=2.3, y_unit=1.3, x_range=(0, 3.3), y_range=(0, 3.7), x_label=r"\frac{du}{dy}",
              y_label=r"\tau", grid=False, label_color=cfg.WHITE)
    g.names[0].set_color(cfg.VEL).scale(1.3, about_edge=UR)
    g.names[1].set_color(cfg.FLUX).scale(1.3, about_edge=UR)
    scene.play(FadeIn(g.group), run_time=0.8)
    curves = (
        (1.0, cfg.WHITE, "Newtonian", "water, air, most oils", 3.2, 2.4),
        (pm.POWER.thinning, cfg.ROSE, "shear-thinning", "ketchup, paint, blood", 3.2, 0.6),
        (pm.POWER.thickening, cfg.PURPLE, "shear-thickening", "cornstarch in water", 2.1, -1.2),
    )
    rows = VGroup()
    for n, color, head, examples, x_end, y in curves:
        line = g.curve(lambda x, n=n: float(pm.POWER.stress(x, n)), 0.0, x_end, color, 6)
        row = VGroup(txt(head, cfg.FONT["section"], color), txt(examples, cfg.FONT["body"], cfg.MUTED))
        row.arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        fit_width(row, 4.9)
        row.move_to([2.6, y, 0], aligned_edge=LEFT)
        scene.play(Create(line), run_time=1.4)
        scene.play(FadeIn(row, shift=LEFT * 0.1), run_time=0.7)
        rows.add(row)
        scene.wait(1.6)
    note = txt("illustrative curves", cfg.FONT["tiny"], cfg.MUTED).move_to([4.4, -3.3, 0])
    scene.play(FadeIn(note), run_time=0.5)
    finish(scene, t, fill=lambda s: [Indicate(rows[2], color=cfg.PURPLE, scale_factor=1.04)])
