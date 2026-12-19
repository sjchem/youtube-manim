"""Scene 10 — Heisenberg's equation. Two hills side by side: where the electron
might be found (purple |ψ|², position) and which momenta it carries (gold,
p = ħk; ``Packet`` σ = 1, illustrative units with ħ = 1). Dashed marks at one
standard deviation each side become the Δx and Δp brackets ("spread of
positions", "spread of momenta", "each one standard deviation").
The one algebra block, three lines, each tagged: waves: Δx Δk ≥ ½ (from the
experiment of scene 08); de Broglie: p = ħk turns into Δp = ħ Δk; a gold
"× ħ" lands on the first line and out comes Heisenberg: Δx Δp ≥ ħ/2, boxed
and named "Heisenberg's uncertainty principle". The first two lines leave;
"your textbook: ħ/2 = h/4π (same number)". The answer: the central question
returns above a live squeeze pair; as the packet narrows its wavenumber hill
widens, and the chain reads "narrow wave → many wavelengths → many momenta".
"At least": a bar chart of Δx Δk for three packet shapes (``SHAPES``, computed
by FFT): bell 0.50 sitting on the green ½ floor, tent 0.55, two bumps ≈ 1.5;
"nothing goes below ½".
"""

from manim_scenes.lesson_flow import *

P = pm.Packet(sigma=1.0)
SH = pm.SHAPES
POS_G = Graph([-3.7, -0.75, 0], x_unit=0.85, y_unit=2.3, x_range=(-3.2, 3.2), y_range=(0, 1.1), x_label="x",
              y_axis=False)
MOM_G = Graph([3.7, -0.75, 0], x_unit=1.3, y_unit=2.3, x_range=(-2.1, 2.1), y_range=(0, 1.1), x_label="p",
              y_axis=False)


class Scene10Heisenberg(Scene):
    def construct(self) -> None:
        play_scene(self)


def sd_marks(g: Graph, f, s: float, color: str) -> VGroup:
    return VGroup(*[g.vline(x, 0, float(f(x)), color, 3, 0.9) for x in (-s, s)])


def tagged(tag: str, latex: list[str], colors: dict[int, str], y: float) -> VGroup:
    body = paint(eq(latex, cfg.FONT["title"], cfg.WHITE), colors).move_to([1.0, y, 0])
    name = txt(tag, cfg.FONT["small"], cfg.MUTED).move_to([-4.6, y, 0])
    row = VGroup(name, body)
    row.body = body
    return row


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "10", "Heisenberg's equation")

    # --- 0. two hills: position and momentum ---------------------------------------------------------------------------------
    pos_f = P.density
    mom_f = lambda u: P.spectrum_density(u + P.k0)
    heads = VGroup(txt("position", cfg.FONT["body"], cfg.X_COLOR).move_to([-3.7, 2.2, 0]),
                   txt("momentum", cfg.FONT["body"], cfg.P_COLOR).move_to([3.7, 2.2, 0]))
    pos = VGroup(POS_G.fill(pos_f, cfg.PROB, 0.3), POS_G.curve(pos_f, cfg.PROB, 5))
    mom = VGroup(MOM_G.fill(mom_f, cfg.P_COLOR, 0.28), MOM_G.curve(mom_f, cfg.P_COLOR, 5))
    scene.play(FadeIn(POS_G.group), FadeIn(MOM_G.group), FadeIn(heads), run_time=0.8)
    scene.play(FadeIn(pos[0]), Create(pos[1]), run_time=1.0)
    play_in(scene, t, 1, FadeIn(mom[0]), Create(mom[1]), run_time=1.0)

    # --- 1. Δx and Δp: spreads, each one standard deviation -------------------------------------------------------------------
    beat(scene, t, 1)
    mx = sd_marks(POS_G, pos_f, P.dx, cfg.X_COLOR)
    bx = bracket(POS_G.p(-P.dx, -0.22), POS_G.p(P.dx, -0.22), cfg.X_COLOR, r"\Delta x", size=cfg.FONT["body"])
    scene.play(Create(mx), run_time=0.7)
    scene.play(FadeIn(bx), run_time=0.6)
    wx = txt("spread of positions", cfg.FONT["small"], cfg.X_COLOR).move_to([-3.7, -2.65, 0])
    scene.play(FadeIn(wx, shift=UP * 0.1), run_time=0.5)
    scene.wait(2.0)
    mp = sd_marks(MOM_G, mom_f, P.dk, cfg.P_COLOR)
    bp = bracket(MOM_G.p(-P.dk, -0.22), MOM_G.p(P.dk, -0.22), cfg.P_COLOR, r"\Delta p", size=cfg.FONT["body"])
    scene.play(Create(mp), run_time=0.7)
    scene.play(FadeIn(bp), run_time=0.6)
    wp = txt("spread of momenta", cfg.FONT["small"], cfg.P_COLOR).move_to([3.7, -2.65, 0])
    scene.play(FadeIn(wp, shift=UP * 0.1), run_time=0.5)
    scene.wait(1.2)
    sd = chip("each one standard deviation", cfg.MUTED, cfg.FONT["small"]).move_to([0, -3.4, 0])
    units = note("illustrative units").move_to([0, 2.95, 0])
    play_in(scene, t, 2, FadeIn(sd), FadeIn(units), run_time=0.5)

    # --- 2. line one: the rule of waves ---------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.6)
    half = rd.frac_tex(rd.frac(SH.floor))
    l1 = tagged("waves", [r"\Delta x", r"\,\Delta k", r"\ge", half], {0: cfg.X_COLOR, 1: cfg.K_COLOR, 3: cfg.FLOOR}, 1.75)
    scene.play(FadeIn(l1.body, shift=UP * 0.15), run_time=0.9)
    scene.play(FadeIn(l1[0]), run_time=0.4)
    play_in(scene, t, 3, Indicate(l1.body[2], color=cfg.GOLD), run_time=0.9)

    # --- 3. line two: p = ħk, so Δp = ħ Δk ---------------------------------------------------------------------------------------
    beat(scene, t, 3)
    pk = paint(eq([r"p", "=", r"\hbar", r"k"], cfg.FONT["title"], cfg.WHITE), {0: cfg.P_COLOR, 3: cfg.K_COLOR})
    pk.move_to([1.0, 0.35, 0])
    tag2 = txt("de Broglie", cfg.FONT["small"], cfg.MUTED).move_to([-4.6, 0.35, 0])
    scene.play(FadeIn(pk, shift=UP * 0.15), FadeIn(tag2), run_time=0.8)
    scene.wait(1.6)
    l2 = tagged("de Broglie", [r"\Delta p", "=", r"\hbar", r"\,\Delta k"], {0: cfg.P_COLOR, 3: cfg.K_COLOR}, 0.35)
    play_in(scene, t, 4, TransformMatchingTex(pk, l2.body), run_time=1.2)
    scene.remove(tag2)
    scene.add(l2[0])

    # --- 4. multiply by ħ: Heisenberg ----------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    times = eq(r"\times\,\hbar", cfg.FONT["title"], cfg.GOLD).next_to(l1.body, RIGHT, buff=0.6)
    scene.play(FadeIn(times, shift=LEFT * 0.3), run_time=0.7)
    scene.play(Indicate(l1.body, color=cfg.GOLD, scale_factor=1.05), run_time=0.8)
    l3 = tagged("Heisenberg", [r"\Delta x", r"\,\Delta p", r"\ge", r"\frac{\hbar}{2}"],
                {0: cfg.X_COLOR, 1: cfg.P_COLOR, 3: cfg.FLOOR}, -1.25)
    scene.play(TransformFromCopy(VGroup(l1.body, l2.body, times), l3.body), FadeIn(l3[0]), run_time=1.6)
    box = boxed(l3.body.copy(), cfg.RESULT)
    scene.play(Create(box.frame), run_time=0.7)
    name = result_label("Heisenberg's uncertainty principle", cfg.RESULT, cfg.FONT["body"]).move_to([0, -2.75, 0])
    play_in(scene, t, 5, FadeIn(name, shift=UP * 0.1), run_time=0.8)

    # --- 5. the textbook form: h over four pi -------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(l1), FadeOut(l2), FadeOut(times), FadeOut(name), run_time=0.5)
    hero = VGroup(l3.body, box.frame)
    scene.play(FadeOut(l3[0]), hero.animate.scale(1.15).move_to([0, 1.2, 0]), run_time=0.9)
    same = paint(eq([r"\frac{\hbar}{2}", "=", r"\frac{h}{4\pi}"], cfg.FONT["section"], cfg.WHITE),
                 {0: cfg.FLOOR, 2: cfg.FLOOR}).move_to([0.9, -1.1, 0])
    book = txt("your textbook", cfg.FONT["small"], cfg.MUTED).next_to(same, LEFT, buff=0.6)
    scene.play(FadeIn(book), FadeIn(same, shift=UP * 0.1), run_time=0.8)
    num = txt("same number", cfg.FONT["small"], cfg.FLOOR).move_to([0, -2.3, 0])
    play_in(scene, t, 6, FadeIn(num), run_time=0.5)

    # --- 6. the answer -----------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.6)
    ask = txt("Why no sharp position and sharp momentum at once?", cfg.FONT["body"], cfg.WHITE).move_to([0, 3.1, 0])
    pair = SqueezePair(top=(0, 1.15, 0), bottom=(0, -2.0, 0), sigma=1.4, k_height=1.25)
    wave, spec = pair.wave(), pair.spectrum()
    dxb, dkb = pair.dx_bracket(-1.2), pair.dk_bracket(-0.3)
    for live in (wave, spec, dxb, dkb):
        live.alpha = 0.0
    scene.play(FadeIn(ask, shift=DOWN * 0.1), run_time=0.6)
    scene.add(wave, spec, dxb, dkb)
    scene.play(FadeIn(pair.top.group), FadeIn(pair.bottom.group), wave.fade_to(1.0), spec.fade_to(1.0),
               dxb.fade_to(1.0), dkb.fade_to(1.0), run_time=1.0)
    scene.wait(0.8)
    press = squeeze_arrows(pair.top.p(0, 0), 1.4 * 1.6, cfg.X_COLOR)
    scene.play(FadeIn(press), run_time=0.3)
    scene.play(pair.knob.to(wave, 0.45), press.animate.become(squeeze_arrows(pair.top.p(0, 0), 0.45 * 1.6, cfg.X_COLOR)),
               run_time=2.6)
    words = ["narrow wave", "many wavelengths", "many momenta"]
    colors = [cfg.X_COLOR, cfg.K_COLOR, cfg.P_COLOR]
    chain = VGroup()
    for i, (w, c) in enumerate(zip(words, colors)):
        if i:
            chain.add(eq(r"\rightarrow", cfg.FONT["body"], cfg.WHITE))
        chain.add(txt(w, cfg.FONT["body"], c))
    chain.arrange(RIGHT, buff=0.3).move_to([0, -3.35, 0])
    scene.play(FadeOut(press), FadeIn(chain[0]), run_time=0.5)
    scene.wait(0.6)
    scene.play(FadeIn(chain[1]), FadeIn(chain[2]), run_time=0.6)
    scene.wait(0.8)
    play_in(scene, t, 7, FadeIn(chain[3]), FadeIn(chain[4]), run_time=0.6)

    # --- 7. "at least": three shapes, one floor -------------------------------------------------------------------------------------
    beat(scene, t, 7)
    stop(wave, spec, dxb, dkb)
    clear(scene, run_time=0.6)
    base_y, scale = -1.9, 2.9
    xs = (-4.0, 0.0, 4.0)
    axis = Line([-6.2, base_y, 0], [6.2, base_y, 0], stroke_color=cfg.MUTED, stroke_width=3)
    floor_y = base_y + SH.floor * scale
    floor = DashedLine([-6.2, floor_y, 0], [6.2, floor_y, 0], stroke_color=cfg.FLOOR, stroke_width=4, dash_length=0.18)
    floor_tag = eq(rd.frac_tex(rd.frac(SH.floor)), cfg.FONT["body"], cfg.FLOOR).next_to(floor, LEFT, buff=0.2)
    product = eq(r"\Delta x\,\Delta k", cfg.FONT["section"], cfg.WHITE).move_to([-5.3, 2.4, 0])
    scene.play(Create(axis), FadeIn(product), run_time=0.5)
    scene.play(Create(floor), FadeIn(floor_tag), run_time=0.7)
    grid = np.linspace(-6.0, 6.0, 300)
    for i, (shape, x, v) in enumerate(zip(SH.names, xs, SH.products)):
        ys = SH.shape(shape, grid)
        icon = VMobject(stroke_color=cfg.PROB, stroke_width=4).set_points_as_corners(
            [[x + g * 0.27, base_y - 0.95 + 0.55 * y / ys.max(), 0] for g, y in zip(grid, ys)])
        label = txt(shape, cfg.FONT["small"], cfg.MUTED).move_to([x, base_y - 1.55, 0])
        bar = Rectangle(width=1.5, height=v * scale, stroke_color=cfg.SKY, stroke_width=3, fill_color=cfg.SKY,
                        fill_opacity=0.45).move_to([x, base_y + v * scale / 2, 0])
        value = (rd.fixed(v, 2) if i < 2 else r"\approx " + rd.fixed(v, 1))
        tag = eq(value, cfg.FONT["body"], cfg.WHITE).next_to(bar, UP, buff=0.18)
        scene.play(Create(icon), FadeIn(label), run_time=0.6)
        scene.play(GrowFromEdge(bar, DOWN), run_time=0.9)
        scene.play(FadeIn(tag, shift=UP * 0.1), run_time=0.4)
        if i == 0:
            scene.play(Indicate(floor, color=cfg.FLOOR, scale_factor=1.0), run_time=0.8)
            scene.wait(0.6)
        else:
            scene.wait(1.2)
    never = eq_chip(r"\text{nothing goes below }" + rd.frac_tex(rd.frac(SH.floor)), cfg.FLOOR).move_to([-0.4, 2.8, 0])
    scene.play(FadeIn(never, shift=DOWN * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda left: [Indicate(floor, color=cfg.FLOOR, scale_factor=1.0)])
