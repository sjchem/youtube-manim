"""Scene 10 — Newton's law of cooling. A hot surface (coral) faces a moving
fluid; two dashed levels mark T_s at the surface and T_∞ far away, with a ΔT
bracket and coral arrows leaving the surface. The law arrives large and painted:
q'' = h (T_s − T_∞), with "h: convective heat transfer coefficient" (rose).
On a clean screen the coffee numbers: still air, h = 10, ΔT = 60 K → 600 W/m²
(boxed, with a coral bar); then blowing, h = 40 → 2 400 W/m², its bar four
times longer, "×4". Trap: the chip "h of air = ?" is crossed out in red, and
three chips show what h depends on: the fluid, how fast it moves, the shape of
the surface. Finally a log-scale chart of typical h ranges, one bar at a time
(Incropera Table 1.1): still air, moving air, moving water, boiling and
condensing.
"""

from manim_scenes.lesson_flow import *

CO = hm.COFFEE
H_COLOR = cfg.ROSE


class Scene10NewtonCooling(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "10", "Newton's law of cooling")
    clock = Knob(0.0)
    surface = Rectangle(width=0.5, height=4.4, stroke_width=0, fill_color=cfg.HOT, fill_opacity=0.95).move_to([-5.8, -0.3, 0])
    rng = np.random.default_rng(cfg.SEED + 101)
    ys = rng.uniform(-2.3, 1.7, 24)
    x0s = rng.uniform(0, 1, 24)

    def flow():
        group = VGroup()
        for y, x0 in zip(ys, x0s):
            x = -5.3 + ((x0 + 0.12 * clock()) % 1.0) * 2.7
            group.add(Line([x, y, 0], [x + 0.35, y, 0], stroke_color=cfg.VEL, stroke_width=3, stroke_opacity=0.55))
        return group

    stream = live(VGroup(), flow)
    drive(stream, clock, 1.0)
    ts = DashedLine([-5.5, 1.3, 0], [-2.4, 1.3, 0], dash_length=0.15, color=cfg.HOT, stroke_width=3)
    tinf = DashedLine([-5.5, -1.6, 0], [-2.4, -1.6, 0], dash_length=0.15, color=cfg.COLD, stroke_width=3)
    ts_l = eq(r"T_s", cfg.FONT["label"], cfg.HOT).next_to(ts, RIGHT, buff=0.15)
    tinf_l = eq(r"T_\infty", cfg.FONT["label"], cfg.COLD).next_to(tinf, RIGHT, buff=0.15)
    brace = BraceBetweenPoints([-1.5, 1.3, 0], [-1.5, -1.6, 0], RIGHT, color=cfg.TEMP)
    dt = eq(r"\Delta T", cfg.FONT["label"], cfg.TEMP).next_to(brace, RIGHT, buff=0.12)
    scene.add(stream)
    scene.play(FadeIn(surface), FadeIn(stream), run_time=0.8)
    scene.play(Create(ts), Create(tinf), FadeIn(ts_l), FadeIn(tinf_l), run_time=0.8)
    scene.play(GrowFromCenter(brace), FadeIn(dt), run_time=0.6)
    out = VGroup(*[heat_arrow([-5.45, y, 0], [-4.2, y, 0], 0.1) for y in (0.6, -0.2, -1.0)])
    scene.add(*out)
    scene.play(*[a.grow_in() for a in out], run_time=0.7)
    law = eq([r"q''", r"=", r"h", r"(T_s - T_\infty)"], cfg.FONT["hero"], cfg.WHITE)
    paint(law, {0: cfg.HEAT, 2: H_COLOR, 3: cfg.TEMP})
    box = boxed(law).move_to([3.75, 1.0, 0])
    fit_width(box, 7.0)
    scene.play(FadeIn(box, scale=1.05), run_time=0.9)
    name = txt("Newton's law of cooling", cfg.FONT["body"], cfg.WHITE).next_to(box, DOWN, buff=0.4)
    play_in(scene, t, 1, FadeIn(name, shift=UP * 0.1), run_time=0.7)

    # --- 1. still air: h ≈ 10, ΔT = 60 K → 600 W/m² ------------------------------------------------------------------
    beat(scene, t, 1)
    h_name = txt("h: convective heat transfer coefficient", cfg.FONT["small"], H_COLOR).move_to([3.9, -1.3, 0])
    fit_width(h_name, 6.6)
    scene.play(FadeOut(name), FadeIn(h_name), run_time=0.7)
    scene.wait(1.6)
    stream.clear_updaters()
    for a in out:
        a.clear_updaters()
    clear(scene, run_time=0.6)
    head = txt("coffee in still air", cfg.FONT["section"], cfg.WHITE).move_to([0, 2.6, 0])
    sub = eq([r"q''", r"=", rf"{fx(CO.h_still)}", r"\times", rf"{fx(CO.delta_t)}"], cfg.FONT["hero"], cfg.WHITE).move_to([0, 1.1, 0])
    paint(sub, {0: cfg.HEAT, 2: H_COLOR, 4: cfg.TEMP})
    scene.play(FadeIn(head), FadeIn(sub), run_time=0.8)
    units = txt("h in W/(m²·K) · ΔT in K", cfg.FONT["tiny"], cfg.MUTED).next_to(sub, DOWN, buff=0.3)
    scene.play(FadeIn(units), run_time=0.5)
    ans = boxed(eq(rf"{fx(CO.still)}\ \mathrm{{W/m^2}}", cfg.FONT["section"], cfg.RESULT)).move_to([3.9, -1.0, 0])
    unit_len = 5.0 / CO.blow
    bar1 = hbar(unit_len * CO.still, cfg.HEAT, 0.55).move_to([-5.4, -1.0, 0], aligned_edge=LEFT)
    lab1 = txt("still", cfg.FONT["small"], cfg.MUTED).next_to(bar1, UP, buff=0.12).align_to(bar1, LEFT)
    scene.play(GrowFromEdge(bar1, LEFT), FadeIn(lab1), FadeIn(ans, scale=1.05), run_time=1.0)
    play_in(scene, t, 2, Indicate(ans, color=cfg.RESULT, scale_factor=1.04), run_time=1.0)

    # --- 2. blow: h ≈ 40 → 2 400 W/m², four times ----------------------------------------------------------------------
    beat(scene, t, 2)
    head2 = txt("blow on it", cfg.FONT["section"], cfg.VEL).move_to(head)
    sub2 = eq([r"q''", r"=", rf"{fx(CO.h_blow)}", r"\times", rf"{fx(CO.delta_t)}"], cfg.FONT["hero"], cfg.WHITE).move_to(sub)
    paint(sub2, {0: cfg.HEAT, 2: H_COLOR, 4: cfg.TEMP})
    scene.play(fade_through(head, head2), FadeOut(sub), run_time=0.6)
    scene.remove(head)
    scene.play(FadeIn(sub2), run_time=0.5)
    bar2 = hbar(unit_len * CO.blow, cfg.HEAT, 0.55).move_to([-5.4, -2.4, 0], aligned_edge=LEFT)
    lab2 = txt("blowing", cfg.FONT["small"], cfg.VEL).next_to(bar2, UP, buff=0.12).align_to(bar2, LEFT)
    ans2 = boxed(eq(rf"{rd.grouped(CO.blow)}\ \mathrm{{W/m^2}}", cfg.FONT["section"], cfg.RESULT)).next_to(bar2, RIGHT, buff=0.4)
    scene.play(FadeOut(ans), run_time=0.4)
    scene.play(GrowFromEdge(bar2, LEFT), FadeIn(lab2), run_time=1.4)
    scene.play(FadeIn(ans2, scale=1.05), run_time=0.6)
    four = eq(rf"\times {fx(CO.ratio)}", cfg.FONT["section"], cfg.RESULT).next_to(bar1, RIGHT, buff=0.5)
    play_in(scene, t, 3, FadeIn(four, scale=1.1), run_time=0.7)

    # --- 3. trap: h is not a property of air -----------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.5)
    wrong = chip("h of air = ?", cfg.WHITE, cfg.FONT["section"]).move_to([0, 2.2, 0])
    scene.play(FadeIn(wrong), run_time=0.6)
    cross = cross_mark(0.45).move_to(wrong.get_right() + RIGHT * 0.6)
    scene.play(Create(cross), wrong.pill.animate.set_stroke(cfg.RED), run_time=0.6)
    unlike = txt("not a material property, unlike k", cfg.FONT["body"], cfg.RED).move_to([0, 1.0, 0])
    scene.play(FadeIn(unlike), run_time=0.6)
    deps = VGroup(chip("the fluid", cfg.PROP, cfg.FONT["body"]), chip("how fast it moves", cfg.VEL, cfg.FONT["body"]),
                  chip("the shape", cfg.GEOM, cfg.FONT["body"])).arrange(RIGHT, buff=0.45).move_to([0, -0.8, 0])
    on = txt("h depends on", cfg.FONT["body"], H_COLOR).next_to(deps, UP, buff=0.35)
    scene.play(FadeIn(on), run_time=0.5)
    for d in deps:
        scene.play(FadeIn(d, shift=UP * 0.1), run_time=0.55)
        scene.wait(0.5)

    # --- 4. typical ranges of h ------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    lo, hi = 0, 5
    x0, x1 = -1.6, 6.6

    def x_of(v):
        return x0 + (x1 - x0) * (math.log10(v) - lo) / (hi - lo)

    axis = Arrow([x0 - 0.1, -2.1, 0], [x1 + 0.4, -2.1, 0], buff=0, color=cfg.MUTED, stroke_width=4)
    ticks = VGroup()
    for p in range(lo, hi + 1):
        mark = Line([x_of(10 ** p), -2.2, 0], [x_of(10 ** p), -2.0, 0], color=cfg.MUTED, stroke_width=3)
        ticks.add(mark, eq(rf"10^{{{p}}}", cfg.FONT["body"], cfg.MUTED).next_to(mark, DOWN, buff=0.12))
    unit = eq(r"h\ \ \mathrm{W/(m^2\,K)}", cfg.FONT["small"], H_COLOR).move_to([2.5, 2.9, 0])
    src = txt("typical ranges · Incropera, Table 1.1", cfg.FONT["tiny"], cfg.MUTED).move_to([2.5, -3.45, 0])
    scene.play(GrowArrow(axis), FadeIn(ticks), FadeIn(unit), FadeIn(src), run_time=0.8)
    colors = (cfg.COLD, cfg.VEL, cfg.BLUE, cfg.HOT)
    for k, ((name, a, b), color) in enumerate(zip(hm.H_RANGES, colors)):
        y = 1.7 - 0.95 * k
        bar = Rectangle(width=x_of(b) - x_of(a), height=0.55, stroke_width=0, fill_color=color, fill_opacity=0.85)
        bar.move_to([(x_of(a) + x_of(b)) / 2, y, 0])
        label = txt(name, cfg.FONT["small"], color).move_to([-4.6, y, 0])
        scene.play(FadeIn(label, shift=RIGHT * 0.1), GrowFromEdge(bar, LEFT), run_time=0.7)
        scene.wait(0.6)
    finish(scene, t, fill=lambda s: [Indicate(unit, color=H_COLOR, scale_factor=1.04)])
