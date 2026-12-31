"""Scene 12 — Strong and weak electrolytes.

Two ``PopulationGrid``s of 200 molecules each (``cm.POP``). Left, HCl: every
molecule drawn split into H₃O⁺ (green) + Cl⁻ (purple): "strong: all ions".
Right, acetic acid at 0.10 M: grey whole molecules with only 3 split into
H₃O⁺ + CH₃COO⁻ (lilac), and which ones are split keeps changing (ions pair
back up while others split): "weak: most stay whole". Name: α = the fraction
ionised, "0.10 M: α ≈ 1 % (3 of 200)".

Predict: dilute tenfold, and tenfold again — α? (3-2-1.) HCl leaves; the acetic
grid grows to the centre and its split count climbs 3 → 8 → 25 with "0.010 M:
α ≈ 4 %" and "0.0010 M: α ≈ 12.5 %" (``cm.alpha_weak``): "more room: less
pairing back up". Two small bar sets: α rising, but ions per litre (c α)
falling (``cm.WEAK_STEPS``). Chip: "dilution turns more of a weak electrolyte
into ions: Λm climbs steeply". Real example: a 3D amber vinegar bottle, 5 % acetic acid
≈ 0.83 M, "≈ 1 molecule in 200 ionised" (``cm.VINEGAR``): "concentrated, yet
weak".
"""

from manim_scenes.lesson_flow import *


class Scene12Weak(Scene):
    def construct(self) -> None:
        play_scene(self)


def legend(anion_tex: str, anion_color: str) -> VGroup:
    whole = VGroup(Dot(radius=0.11, color=cfg.NEUTRAL), txt("whole molecule", cfg.FONT["small"], cfg.NEUTRAL))
    split = VGroup(Dot(radius=0.09, color=cfg.HYDRONIUM), Dot(radius=0.09, color=anion_color),
                   chem(f"H_3O^{{+}} + {anion_tex}", cfg.FONT["small"], cfg.WHITE))
    for g in (whole, split):
        g.arrange(RIGHT, buff=0.15)
    return VGroup(whole, split).arrange(RIGHT, buff=0.7)


def bottle(at) -> Stage:
    """An amber glass bottle with sloping shoulders and an unbranded paper label."""
    rack = Stage(at=at, yaw=.22, pitch=.12, distance=22)
    axis = (0, 1, 0)
    glass = Drum([0, -.40, 0], .87, 1.00, "#A66D25", axis=axis, stripe="#D3A050", rim="#D6A75F")
    base = Drum([0, -1.40, 0], .86, .085, "#73502A", axis=axis, stripe="#A37A3A")
    neck = Drum([0, 1.19, 0], .33, .29, "#A1692F", axis=axis, stripe="#BD9652")
    cap = Drum([0, 1.48, 0], .4, .18, "#293944", axis=axis, stripe="#657986", sectors=8)
    band = Drum([0, -.35, 0], .879, .46, "#F2DFBC", axis=axis, stripe="#DFCEA8", rim="#EBDBB7")
    # Revolving the sloping shoulder profile makes a continuous lip and neck.
    a = np.linspace(0, TAU, 24, endpoint=False)
    bottom = np.column_stack([.87 * np.cos(a), np.full(len(a), .60), .87 * np.sin(a)])
    top = np.column_stack([.33 * np.cos(a), np.full(len(a), .99), .33 * np.sin(a)])
    verts = np.vstack([bottom, top])
    n = len(a)
    faces = [list(range(n)), list(range(n, 2*n))]
    faces += [[i, (i+1) % n, n+(i+1) % n, n+i] for i in range(n)]
    shoulder = Solid(verts, faces, "#AD7838", edge="#B48246")
    rack.add_body(glass, base, shoulder, neck, cap, band)
    name = txt("vinegar", cfg.FONT["tiny"], "#3A281E")
    rack.add_overlay(Tag(name, [0, -.35, 0]))
    return rack


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "12", "Strong and weak electrolytes")
    steps = cm.WEAK_STEPS
    alphas = [cm.alpha_weak(c) for c in steps]
    counts = [cm.POP.ionised(c) for c in steps]

    # --- 0. strong: everything splits ---------------------------------------------------------------------------------------
    hcl = PopulationGrid(lambda: cm.POP.total, at=[-3.6, 0.3, 0], gap=0.29, strong=True, anion=cfg.CHLORIDE, seed=6)
    hcl_head = VGroup(chem("HCl", cfg.FONT["section"], cfg.WHITE), txt("strong: all ions", cfg.FONT["body"], cfg.HYDRONIUM))
    hcl_head.arrange(RIGHT, buff=0.35).next_to(hcl, UP, buff=0.35)
    scene.play(FadeIn(hcl), FadeIn(hcl_head), run_time=1.0)
    play_in(scene, t, 1, Indicate(hcl_head[1], color=cfg.GOLD, scale_factor=1.05), run_time=0.8)

    # --- 1. weak: acetic acid, most molecules stay whole ------------------------------------------------------------------------
    beat(scene, t, 1)
    n_split = ValueTracker(counts[0])
    acid = PopulationGrid(n_split.get_value, at=[3.6, 0.3, 0], gap=0.29, churn=0.8)
    acid_head = VGroup(chem("CH_3COOH", cfg.FONT["section"], cfg.WHITE),
                       txt("weak", cfg.FONT["body"], cfg.ACETATE)).arrange(RIGHT, buff=0.35).next_to(acid, UP, buff=0.35)
    scene.play(FadeIn(acid), FadeIn(acid_head), run_time=1.0)
    stay = lines("most stay whole;", "split ones keep pairing back up", color=cfg.NEUTRAL, size=cfg.FONT["body"])
    stay.next_to(acid, DOWN, buff=0.35)
    scene.play(FadeIn(stay), run_time=0.6)
    scene.wait(2.0)
    key = legend("CH_3COO^{-}", cfg.ACETATE).move_to([0, 3.3, 0])
    scene.play(FadeIn(key), run_time=0.7)
    play_in(scene, t, 2, Indicate(stay, color=cfg.WHITE, scale_factor=1.03), run_time=0.8)

    # --- 2. α: the fraction ionised -----------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(stay), run_time=0.4)
    alpha_def = eq_chip(r"\alpha = \text{fraction ionised}", cfg.ALPHA, cfg.FONT["section"]).move_to([3.6, -2.0, 0])
    scene.play(FadeOut(key), FadeIn(alpha_def, shift=UP * 0.1), run_time=0.8)
    scene.wait(1.5)
    first = txt(f"{steps[0]:.2f} M:  α ≈ {alphas[0] * 100:.0f} %  ({counts[0]} of {cm.POP.total})", cfg.FONT["body"],
                cfg.ALPHA).move_to([-3.6, -2.0, 0])
    play_in(scene, t, 3, FadeIn(first, shift=UP * 0.1), run_time=0.7)

    # --- 3. predict: dilute ×10, ×10 -----------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    hcl.clear_updaters()
    scene.play(FadeOut(VGroup(hcl, hcl_head, first)), FadeOut(alpha_def), run_time=0.6)
    scene.play(VGroup(acid, acid_head).animate.move_to([-2.4, 0.75, 0]), run_time=0.9)
    ask = lines("dilute ×10,", "then ×10 again:", "α up, down,", "or the same?", color=cfg.GOLD,
                size=cfg.FONT["body"]).move_to([4.6, 0.9, 0])
    scene.play(FadeIn(ask), run_time=0.6)
    left = time_left(scene, t, 4)
    if left > 3.4:
        scene.wait(left - 3.3)
    countdown(scene, [4.6, -1.75, 0], 3)

    # --- 4. it goes up: 3 → 8 → 25 ---------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(ask), run_time=0.4)
    rows = VGroup()
    for k, (c, a, n) in enumerate(zip(steps, alphas, counts)):
        pct = f"{a * 100:.0f}" if a < 0.1 else f"{a * 100:.1f}"
        rows.add(VGroup(txt(f"{c:.{2 + k}f} M", cfg.FONT["body"], cfg.WHITE),
                        txt(f"α ≈ {pct} %", cfg.FONT["body"], cfg.ALPHA)).arrange(DOWN, buff=0.12, aligned_edge=LEFT))
    rows.arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to([4.9, 0.9, 0])
    live = always_redraw(lambda: txt(f"{int(round(n_split.get_value()))} of {cm.POP.total} split", cfg.FONT["body"],
                                     cfg.ALPHA).next_to(acid, DOWN, buff=0.35))
    scene.add(live)
    scene.play(FadeIn(rows[0]), run_time=0.5)
    for k in (1, 2):
        scene.play(n_split.animate.set_value(counts[k]), FadeIn(rows[k], shift=UP * 0.08), run_time=1.6)
        scene.wait(1.2)
    room = txt("more room: less pairing back up", cfg.FONT["body"], cfg.WHITE).move_to([0, -3.0, 0])
    play_in(scene, t, 5, FadeIn(room), run_time=0.7)

    # --- 5. but ions per litre still fall ---------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    acid.clear_updaters()
    live.clear_updaters()
    scene.play(FadeOut(VGroup(acid, acid_head, room, rows, live)), run_time=0.5)
    top_a = max(alphas)
    ca = [c * a for c, a in zip(steps, alphas)]
    top_c = max(ca)
    a_bars, c_bars, ticks = VGroup(), VGroup(), VGroup()
    for k, (a, n) in enumerate(zip(alphas, ca)):
        a_bars.add(Rectangle(width=0.8, height=2.5 * a / top_a, stroke_width=0, fill_color=cfg.ALPHA, fill_opacity=0.9)
                   .move_to([-5.2 + 1.2 * k, -1.0, 0], aligned_edge=DOWN))
        c_bars.add(Rectangle(width=0.8, height=2.5 * n / top_c, stroke_width=0, fill_color=cfg.HYDRONIUM,
                             fill_opacity=0.9).move_to([1.8 + 1.2 * k, -1.0, 0], aligned_edge=DOWN))
    a_head = VGroup(eq(r"\alpha", cfg.FONT["section"], cfg.ALPHA), txt("rises", cfg.FONT["body"], cfg.ALPHA))
    a_head.arrange(RIGHT, buff=0.25).next_to(a_bars, UP, buff=0.4).set_x(-4.0)
    c_head = VGroup(txt("ions per litre (cα)", cfg.FONT["body"], cfg.HYDRONIUM), txt("fall", cfg.FONT["body"], cfg.HYDRONIUM))
    c_head.arrange(RIGHT, buff=0.25).move_to([3.0, a_head.get_y(), 0])
    base = VGroup(Line([-5.8, -1.0, 0], [-2.2, -1.0, 0], stroke_color=cfg.MUTED, stroke_width=3),
                  Line([1.2, -1.0, 0], [4.8, -1.0, 0], stroke_color=cfg.MUTED, stroke_width=3))
    dil = VGroup(txt("dilute →", cfg.FONT["small"], cfg.MUTED).move_to([-4.0, -1.4, 0]),
                 txt("dilute →", cfg.FONT["small"], cfg.MUTED).move_to([3.0, -1.4, 0]))
    scene.play(FadeIn(base), FadeIn(dil), FadeIn(a_head), *[GrowFromEdge(b, DOWN) for b in a_bars], run_time=1.0)
    play_in(scene, t, 6, FadeIn(c_head), *[GrowFromEdge(b, DOWN) for b in c_bars], run_time=1.0)

    # --- 6. why weak electrolytes' Λm climbs so much -------------------------------------------------------------------------------------
    beat(scene, t, 6)
    boost = lines("dilute a weak electrolyte: more of it becomes ions,", "so its molar conductivity climbs steeply",
                  color=cfg.MOLAR, size=cfg.FONT["body"]).move_to([0, -2.65, 0])
    scene.play(FadeIn(boost.shift(UP * 0.0)), run_time=0.8)
    play_in(scene, t, 7, Indicate(a_bars, color=cfg.GOLD, scale_factor=1.03), run_time=0.9)

    # --- 7. vinegar: concentrated, yet weak ----------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    clear(scene, run_time=0.5)
    V = cm.VINEGAR
    jar = bottle([-3.6, 0.0, 0])
    facts = VGroup(txt(f"{V.percent:.0f} % acetic acid ≈ {V.c:.2f} M", cfg.FONT["body"], cfg.WHITE),
                   txt(f"only ≈ 1 molecule in {round(V.one_in, -2):.0f} ionised", cfg.FONT["body"], cfg.ALPHA))
    facts.arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to([2.2, 0.6, 0])
    show(scene, jar, 0.8)
    scene.play(FadeIn(facts[0]), run_time=0.6)
    scene.play(FadeIn(facts[1]), run_time=0.6)
    tag = chip("concentrated, yet weak", cfg.GOLD, cfg.FONT["body"]).move_to([2.2, -1.5, 0])
    scene.play(FadeIn(tag, shift=UP * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda left_s: [*jar.turn(yaw=.34), Indicate(tag, color=cfg.WHITE, scale_factor=1.04)])
