"""Scene 14 — Thermal resistance. Top: a little circuit, a battery (ΔV) and a
zig-zag resistor R, with cyan charges circling the loop; I = ΔV/R arrives as
its name. Below it, its twin: a hot block and a cold block joined through a
purple resistance, coral heat parcels crossing; Q̇ = ΔT/R, coloured to match
(ΔV ↔ ΔT, I ↔ Q̇, R ↔ R). Next, the two kinds of resistance: a steel slab
whose thickness L grows while its resistance bar grows with it, labelled
R = L/k, and a fluid film beside a wall, R = 1/h, with "thicker or less
conductive → more resistance". Then three zig-zag resistors in a row between
hot and cold; parcels must pass every one; their bars line up end to end:
R_total = R₁ + R₂ + R₃. Prediction: four resistances, one far longer than the
rest (the bar lengths are the fouled wall's, unlabelled until scene 16):
"Which one controls the heat flow?" and a countdown. Answer: the longest bar
glows; a garden hose with one narrow section carries water parcels that must
squeeze through it (speed ∝ 1/area), "the biggest resistance sets the flow".
"""

from manim_scenes.lesson_flow import *

R_COLOR = cfg.RES
I_COLOR = cfg.CYAN
V_COLOR = cfg.GOLD


class Scene14Resistance(Scene):
    def construct(self) -> None:
        play_scene(self)


def zigzag(a, b, color: str = R_COLOR, amp: float = 0.22, n: int = 6, width: float = 6) -> VMobject:
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    d = b - a
    normal = np.array([-d[1], d[0], 0]) / max(np.linalg.norm(d), 1e-9)
    pts = [a]
    for k in range(1, 2 * n):
        pts.append(a + d * k / (2 * n) + normal * amp * (1 if k % 2 else -1))
    pts.append(b)
    return polyline(pts, color, width)


def loop_point(s: float, x0: float, y0: float, x1: float, y1: float) -> np.ndarray:
    """A point a fraction s around the rectangle, clockwise from the bottom-left corner."""
    w, h = x1 - x0, y1 - y0
    d = (s % 1.0) * 2 * (w + h)
    if d < h:
        return np.array([x0, y0 + d, 0])
    d -= h
    if d < w:
        return np.array([x0 + d, y1, 0])
    d -= w
    if d < h:
        return np.array([x1, y1 - d, 0])
    d -= h
    return np.array([x1 - d, y0, 0])


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "14", "Thermal resistance")
    clock = Knob(0.0)
    X0, Y0, X1, Y1 = -5.6, 0.55, -1.4, 2.65
    wires = VGroup(Line([X0, Y0, 0], [X0, 1.3, 0]), Line([X0, 1.9, 0], [X0, Y1, 0]), Line([X0, Y1, 0], [-4.4, Y1, 0]),
                   Line([-2.6, Y1, 0], [X1, Y1, 0]), Line([X1, Y1, 0], [X1, Y0, 0]), Line([X1, Y0, 0], [X0, Y0, 0]))
    wires.set_stroke(cfg.WHITE, 4)
    battery = VGroup(Line([X0 - 0.4, 1.9, 0], [X0 + 0.4, 1.9, 0], stroke_width=6),
                     Line([X0 - 0.22, 1.3, 0], [X0 + 0.22, 1.3, 0], stroke_width=10)).set_color(V_COLOR)
    resistor = zigzag([-4.4, Y1, 0], [-2.6, Y1, 0])
    dv = eq(r"\Delta V", cfg.FONT["label"], V_COLOR).next_to(battery, LEFT, buff=0.2)
    r_lab = eq("R", cfg.FONT["label"], R_COLOR).next_to(resistor, UP, buff=0.15)

    def charges():
        return VGroup(*[Dot(loop_point(k / 14 + 0.05 * clock(), X0, Y0, X1, Y1), radius=0.07, color=I_COLOR)
                        for k in range(14)])

    current = live(VGroup(), charges)
    drive(current, clock, 1.0)
    scene.play(Create(wires), FadeIn(battery), Create(resistor), FadeIn(dv), FadeIn(r_lab), run_time=1.2)
    scene.add(current)
    scene.play(FadeIn(current), run_time=0.6)
    scene.wait(2.0)
    ohm = eq([r"I", r"=", r"\frac{\Delta V}{R}"], cfg.FONT["section"], cfg.WHITE)
    ohm[0].set_color(I_COLOR)
    ohm[2][0:2].set_color(V_COLOR)
    ohm[2][-1].set_color(R_COLOR)
    ohm.move_to([1.5, 1.6, 0])
    circuit_tag = txt("electric circuit", cfg.FONT["small"], cfg.MUTED).next_to(ohm, RIGHT, buff=0.6)
    play_in(scene, t, 1, FadeIn(ohm), FadeIn(circuit_tag), run_time=0.8)

    # --- 1. heat works the same way: Q = ΔT / R ------------------------------------------------------------------
    beat(scene, t, 1)
    hot = Rectangle(width=1.3, height=1.9, stroke_width=0, fill_color=cfg.HOT, fill_opacity=0.9).move_to([-5.6, -1.8, 0])
    cold = Rectangle(width=1.3, height=1.9, stroke_width=0, fill_color=cfg.COLD, fill_opacity=0.9).move_to([-1.4, -1.8, 0])
    hr = Rectangle(width=0.5, height=1.9, stroke_color=R_COLOR, stroke_width=3, fill_color=R_COLOR,
                   fill_opacity=0.55).move_to([-3.5, -1.8, 0])
    hr_lab = eq("R", cfg.FONT["label"], R_COLOR).next_to(hr, UP, buff=0.15)
    t_lab = VGroup(eq(r"T_{\text{hot}}", cfg.FONT["label"], cfg.HOT).next_to(hot, UP, buff=0.15),
                   eq(r"T_{\text{cold}}", cfg.FONT["label"], cfg.COLD).next_to(cold, UP, buff=0.15))
    rng = np.random.default_rng(cfg.SEED + 141)
    ys, phase = rng.uniform(-2.6, -1.0, 12), rng.uniform(0, 1, 12)

    def parcels():
        group = VGroup()
        for y, p in zip(ys, phase):
            x = -4.95 + ((p + 0.09 * clock()) % 1.0) * 2.9
            group.add(Dot([x, y, 0], radius=0.07, color=cfg.HEAT))
        return group

    flow = live(VGroup(), parcels)
    scene.play(FadeIn(hot), FadeIn(cold), FadeIn(hr), FadeIn(hr_lab), FadeIn(t_lab), run_time=0.8)
    scene.add(flow)
    scene.bring_to_front(hr)
    scene.play(FadeIn(flow), run_time=0.6)
    scene.wait(1.8)
    law = eq([r"\dot Q", r"=", r"\frac{\Delta T}{R}"], cfg.FONT["section"], cfg.WHITE)
    law[0].set_color(cfg.HEAT)
    law[2][0:2].set_color(cfg.TEMP)
    law[2][-1].set_color(R_COLOR)
    law.move_to([1.5, -1.7, 0])
    box = boxed(law)
    heat_tag = txt("heat", cfg.FONT["small"], cfg.MUTED).next_to(box, RIGHT, buff=0.45)
    scene.play(FadeIn(box, scale=1.05), FadeIn(heat_tag), run_time=0.8)
    pairs = VGroup(*[DashedLine(ohm[i].get_bottom() + DOWN * 0.1, law[i].get_top() + UP * 0.3, dash_length=0.1,
                                color=cfg.MUTED, stroke_width=2) for i in (0, 2)])
    play_in(scene, t, 2, Create(pairs), run_time=0.8)

    # --- 2. wall R = L/k; film R = 1/h ---------------------------------------------------------------------------------
    beat(scene, t, 2)
    current.clear_updaters()
    flow.clear_updaters()
    clear(scene, run_time=0.6)
    thick = Knob(0.6)

    def slab():
        w = thick()
        body = Rectangle(width=w, height=3.0, stroke_width=0, fill_color=cfg.STEEL, fill_opacity=0.9).move_to([-3.6, 0.4, 0])
        brace = BraceBetweenPoints(body.get_corner(DL), body.get_corner(DR), DOWN, color=cfg.GEOM, buff=0.1)
        bar = hbar(1.6 * w, R_COLOR, 0.42).move_to([-5.6, -2.55, 0], aligned_edge=LEFT)
        return VGroup(body, brace, bar)

    wall_live = live(VGroup(), slab)
    l_lab = eq("L", cfg.FONT["label"], cfg.GEOM).move_to([-3.6, -1.75, 0])
    k_lab = eq("k", cfg.FONT["label"], cfg.WHITE).move_to([-3.6, 2.3, 0])
    r_name = txt("resistance", cfg.FONT["small"], R_COLOR).move_to([-4.6, -3.2, 0])
    wall_eq = boxed(eq([r"R", r"=", r"\frac{L}{k}"], cfg.FONT["section"], cfg.WHITE)).move_to([-0.6, 0.6, 0])
    wall_eq[0][0].set_color(R_COLOR)
    scene.add(wall_live)
    scene.play(FadeIn(wall_live), FadeIn(l_lab), FadeIn(k_lab), FadeIn(r_name), run_time=0.8)
    scene.play(FadeIn(wall_eq), run_time=0.6)
    scene.play(thick.to(wall_live, 1.35), run_time=2.0)
    film_wall = Rectangle(width=0.3, height=3.0, stroke_width=0, fill_color=cfg.STEEL, fill_opacity=0.9).move_to([3.0, 0.4, 0])
    film = Rectangle(width=0.55, height=3.0, stroke_width=0, fill_color=cfg.COLD, fill_opacity=0.35).next_to(film_wall, RIGHT, buff=0)
    stream = VGroup(*[Arrow([4.3, y, 0], [4.3, y + 0.9, 0], buff=0, color=cfg.VEL, stroke_width=4,
                            max_tip_length_to_length_ratio=0.3) for y in (-0.9, 0.5)])
    film_lab = txt("fluid film", cfg.FONT["small"], cfg.COLD).next_to(film, UP, buff=0.2).shift(RIGHT * 0.3)
    film_eq = boxed(eq([r"R", r"=", r"\frac{1}{h}"], cfg.FONT["section"], cfg.WHITE)).move_to([5.9, 0.6, 0])
    film_eq[0][0].set_color(R_COLOR)
    scene.play(FadeIn(film_wall), FadeIn(film), FadeIn(stream), FadeIn(film_lab), run_time=0.7)
    scene.play(FadeIn(film_eq), run_time=0.6)
    more = txt("thicker or less conductive → more resistance", cfg.FONT["body"], R_COLOR).move_to([1.4, -3.2, 0])
    fit_width(more, 8.6)
    play_in(scene, t, 3, FadeIn(more), run_time=0.7)

    # --- 3. in series, resistances add ------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    wall_live.clear_updaters()
    clear(scene, run_time=0.6)
    ends = (Dot([-6.2, 0.9, 0], radius=0.22, color=cfg.HOT), Dot([6.2, 0.9, 0], radius=0.22, color=cfg.COLD))
    xs = (-4.8, -1.2, 2.4)
    chain = VGroup(Line([-6.0, 0.9, 0], [xs[0] - 0.8, 0.9, 0]))
    resistors = VGroup()
    for k, x in enumerate(xs):
        resistors.add(zigzag([x - 0.8, 0.9, 0], [x + 0.8, 0.9, 0]))
        nxt = xs[k + 1] - 0.8 if k + 1 < len(xs) else 6.0
        chain.add(Line([x + 0.8, 0.9, 0], [nxt, 0.9, 0]))
    chain.set_stroke(cfg.WHITE, 4)
    names = VGroup(*[eq(rf"R_{k + 1}", cfg.FONT["label"], R_COLOR).next_to(r, UP, buff=0.25) for k, r in enumerate(resistors)])

    def path_parcels():
        return VGroup(*[Dot([-6.0 + ((k / 10 + 0.06 * clock()) % 1.0) * 12.0, 0.9, 0], radius=0.08, color=cfg.HEAT)
                        for k in range(10)])

    series_flow = live(VGroup(), path_parcels)
    drive(series_flow, clock, 1.0)
    scene.play(FadeIn(VGroup(*ends)), Create(chain), *[Create(r) for r in resistors], FadeIn(names), run_time=1.0)
    scene.add(series_flow)
    scene.play(FadeIn(series_flow), run_time=0.5)
    lengths = (1.3, 0.9, 1.7)
    bar_parts = VGroup()
    x = -sum(lengths) / 2
    for k, w in enumerate(lengths):
        bar_parts.add(Rectangle(width=w, height=0.5, stroke_color=cfg.BG, stroke_width=2,
                                fill_color=mu.mix(R_COLOR, cfg.WHITE, 0.25 * k), fill_opacity=0.9)
                      .move_to([x + w / 2, -0.8, 0]))
        x += w
    for part in bar_parts:
        scene.play(FadeIn(part, shift=RIGHT * 0.15), run_time=0.45)
    total = eq([r"R_{\text{total}}", r"=", r"R_1 + R_2 + R_3"], cfg.FONT["section"], cfg.WHITE).move_to([0, -2.3, 0])
    total[0].set_color(R_COLOR)
    play_in(scene, t, 4, FadeIn(total), run_time=0.7)

    # --- 4. predict: which resistance controls? -------------------------------------------------------------------------------
    beat(scene, t, 4)
    series_flow.clear_updaters()
    clear(scene, run_time=0.5)
    rb = ResistanceBar([-5.6, 0.8, 0], unit=1.6, height=0.8)
    segs = rb.segments(hm.FOULED)
    for k, seg in enumerate(segs):
        seg.set_fill(mu.mix(R_COLOR, cfg.WHITE, 0.3 * (k % 2)), opacity=0.9).set_stroke(cfg.BG, width=5)
    seg_names = VGroup(*[eq(rf"R_{k + 1}", cfg.FONT["label"], R_COLOR) for k in range(len(segs))])
    for name, seg in zip(seg_names, segs):
        name.next_to(seg, UP if seg.width > 0.6 else DOWN, buff=0.2)
    seg_names[1].next_to(segs[1], UP, buff=0.2)
    seg_names[2].next_to(segs[2], UP, buff=0.2)
    seg_names[0].next_to(segs[0], DOWN, buff=0.2)
    seg_names[3].next_to(segs[3], DOWN, buff=0.2)
    scene.play(LaggedStart(*[GrowFromEdge(s, LEFT) for s in segs], lag_ratio=0.3), FadeIn(seg_names), run_time=1.6)
    ask = txt("Which one controls the heat flow?", cfg.FONT["section"], cfg.GOLD).move_to([0, 2.6, 0])
    fit_width(ask, 11.0)
    scene.play(FadeIn(ask), run_time=0.6)
    countdown(scene, [0, -1.7, 0], 3)
    cue(scene, t, beat_time(scene, 5) - 0.01)

    # --- 5. the biggest one, like the narrowest section of a hose ---------------------------------------------------------------
    beat(scene, t, 5)
    biggest = max(segs, key=lambda s: s.width)
    scene.play(FadeOut(ask), Indicate(biggest, color=cfg.GOLD, scale_factor=1.04), run_time=0.9)
    glow = glow_frame(biggest, cfg.GOLD)
    scene.play(Create(glow), run_time=0.5)
    widths = ((-6.4, -2.6, 0.62), (-2.6, -1.2, 0.2), (-1.2, 6.4, 0.62))      # x from, x to, half-width
    hose_y = -2.0
    hose = VGroup()
    for a, b, hw in widths:
        hose.add(Rectangle(width=b - a, height=2 * hw, stroke_color=cfg.VEL, stroke_width=3, fill_color=cfg.COLD,
                           fill_opacity=0.18).move_to([(a + b) / 2, hose_y, 0]))
    hose_name = txt("garden hose", cfg.FONT["small"], cfg.MUTED).next_to(hose, DOWN, buff=0.18).align_to(hose, LEFT)

    def water():
        """Steady flow: a parcel's speed is set by the area it is in (narrow → fast), one clock for all."""
        group = VGroup()
        wide_v, narrow_v = 0.35, 0.35 * 0.62 / 0.2
        # time to traverse each section; parcels distributed along a cycle of total time T
        times = [(b - a) / (narrow_v if hw < 0.3 else wide_v) for a, b, hw in widths]
        cycle = sum(times)
        for k in range(18):
            tau = (k / 18 * cycle + clock()) % cycle
            for (a, b, hw), dt in zip(widths, times):
                if tau <= dt:
                    x = a + (b - a) * tau / dt
                    y = hose_y + (((k * 7) % 5) - 2) / 2.0 * (hw * 0.6)
                    group.add(Dot([x, y, 0], radius=0.06, color=cfg.COLD))
                    break
                tau -= dt
        return group

    stream_w = live(VGroup(), water)
    drive(stream_w, clock, 1.0)
    scene.play(FadeIn(hose), FadeIn(hose_name), run_time=0.6)
    scene.add(stream_w)
    scene.play(FadeIn(stream_w), run_time=0.5)
    sets = txt("the biggest resistance sets the flow", cfg.FONT["body"], cfg.GOLD).move_to([0, 2.6, 0])
    scene.play(FadeIn(sets), run_time=0.6)
    finish(scene, t, fill=lambda s: [Indicate(sets, color=cfg.GOLD, scale_factor=1.03)])
