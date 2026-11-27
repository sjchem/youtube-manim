"""Scene 08 — deriving the drift speed. The 3D wire's electrons jiggle with no
preference; a gold field arrow appears along the wire and the whole swarm
picks up a slow drift (a blue v_d arrow). A gold cross-section and the
translucent slab of length v_d dt behind it light up: every carrier in the
slab crosses in dt. The derivation builds step by step: volume A v_d dt,
charge n e A v_d dt, I = n e A v_d (boxed), v_d = I/(neA). The numbers go in
(1 mm², 1 A, n ≈ 8.5×10^28 m^-3) and the answer lands: 7.3×10^-5 m/s =
0.073 mm/s. A metre ruler with a crawling dot and a clock sweeping 3.8 hours.
Finally n grows huge while v_d shrinks: huge × tiny = a real current.
"""

from manim_scenes.common import *

W = pm.WIRE


class Scene08Drift(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "08", "Deriving the drift speed")
    stage = Stage((0.0, 0.3, 0.0), zoom=1.2, yaw=-0.5, pitch=0.26, sway=0.02)
    swarm = WireSwarm(stage, count=170, seed=8, jiggle=0.24)
    swarm.run(1.2)
    show(scene, stage, 1.0)
    random_cap = caption("equilibrium: no preferred direction", cfg.MUTED)
    scene.play(FadeIn(random_cap), *stage.turn(yaw=-0.35), run_time=2.0)

    # --- 2. A field biases the average: drift -------------------------------------------------------------------
    beat(scene, t, 1)
    field = Vector(np.array([-4.2, 1.75, 0.0]), np.array([-1.6, 1.75, 0.0]), cfg.E_FIELD, width=0.1, tip=0.32)
    e_tag = Tag(eq(r"\vec E", cfg.FONT["section"], cfg.E_FIELD), np.array([-2.9, 2.35, 0.0]))
    hidden(field, e_tag)
    stage.add_overlay(field, e_tag)
    scene.play(stage.fade(field, 1.0), stage.fade(e_tag, 1.0), FadeOut(random_cap), run_time=0.8)
    drive(stage, swarm.drift, -0.4)
    vd = Vector(np.array([1.6, -1.75, 0.0]), np.array([-0.4, -1.75, 0.0]), cfg.ELECTRON, width=0.1, tip=0.32)
    vd_tag = Tag(eq(r"\vec v_d", cfg.FONT["section"], cfg.ELECTRON), np.array([0.6, -2.4, 0.0]))
    hidden(vd, vd_tag)
    stage.add_overlay(vd, vd_tag)
    scene.play(stage.fade(vd, 1.0), stage.fade(vd_tag, 1.0), run_time=0.8)
    avg = caption("drift velocity: the average motion", cfg.ELECTRON)
    scene.play(FadeIn(avg), run_time=0.7)

    # --- 3. Count: the slab A v_d dt -----------------------------------------------------------------------------
    beat(scene, t, 2)
    gate = Disc(np.array([-1.0, 0, 0]), swarm.radius * 1.02, cfg.GOLD, normal=(1, 0, 0), opacity=0.25, stroke=cfg.GOLD)
    slab = Drum(np.array([0.0, 0, 0]), swarm.radius * 1.01, 1.0, cfg.QUANTUM, axis=(1, 0, 0), opacity=0.22, sectors=2,
                stripe=cfg.QUANTUM, rim=cfg.QUANTUM)
    slab.bias = 20
    gate.bias = 30
    hidden(gate, slab)
    stage.add_body(slab, gate)
    a_tag = Tag(eq("A", cfg.FONT["section"], cfg.GOLD), np.array([-1.0, 1.75, 0.6]))
    len_tag = Tag(eq(r"v_d\,dt", cfg.FONT["section"], cfg.QUANTUM), np.array([0.0, -1.8, 0.8]))
    hidden(a_tag, len_tag)
    stage.add_overlay(a_tag, len_tag)
    scene.play(FadeOut(avg), stage.fade(vd, 0.0), stage.fade(vd_tag, 0.0), stage.fade(field, 0.0), stage.fade(e_tag, 0.0),
               stage.fade(gate, 1.0), stage.fade(a_tag, 1.0), run_time=0.8)
    scene.play(stage.fade(slab, 1.0), stage.fade(len_tag, 1.0), run_time=1.0)
    vol = eq(r"\text{volume} = A\,v_d\,dt", cfg.FONT["section"], cfg.WHITE).move_to(DOWN * 3.2)
    scene.play(Write(vol), run_time=1.2)
    scene.play(*stage.turn(yaw=-0.75, pitch=0.35), run_time=2.4)

    # --- 4. I = n e A v_d ------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, stage, 0.6, FadeOut(vol))
    steps = VGroup(eq(r"dQ = n\,e\,A\,v_d\,dt", cfg.FONT["section"], cfg.WHITE),
                   eq(r"I = \frac{dQ}{dt}", cfg.FONT["section"], cfg.WHITE)).arrange(DOWN, buff=0.45).move_to(UP * 1.6)
    paint(steps[0], {})
    scene.play(Write(steps[0]), run_time=1.4)
    scene.play(FadeIn(steps[1], shift=UP * 0.1), run_time=0.8)
    law = eq(r"I = n\,e\,A\,v_d", cfg.FONT["hero"], cfg.WHITE)
    law_box = boxed(law).move_to(DOWN * 1.4)
    scene.play(Write(law), run_time=1.2)
    scene.play(Create(law_box.frame), run_time=0.6)

    # --- 5. v_d = I / (n e A) --------------------------------------------------------------------------------------
    beat(scene, t, 4)
    solved = eq(r"v_d = \frac{I}{n\,e\,A}", cfg.FONT["hero"], cfg.ELECTRON).move_to(UP * 1.2)
    scene.play(FadeOut(steps), run_time=0.35)
    scene.play(law_box.animate.scale(0.6).move_to(LEFT * 4.6 + UP * 3.0), run_time=0.5)
    scene.play(Write(solved), run_time=1.2)

    # --- 6. The numbers --------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    givens = VGroup(eq(r"A = 1\ \text{mm}^2 = 10^{-6}\ \text{m}^2", cfg.FONT["body"], cfg.GOLD),
                    eq(r"I = 1\ \text{A}", cfg.FONT["body"], cfg.CURRENT),
                    eq(rf"n \approx {sci(pm.N_CU, 1)}\ \text{{m}}^{{-3}}", cfg.FONT["body"], cfg.ELECTRON))
    givens.arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(DOWN * 1.5)
    scene.play(solved.animate.scale(0.75).move_to(RIGHT * 3.6 + UP * 2.9), run_time=0.7)
    for g in givens:
        scene.play(FadeIn(g, shift=RIGHT * 0.15), run_time=0.7)
    per_atom = chip("one conduction electron per copper atom", cfg.MUTED).next_to(givens, UP, buff=0.45)
    scene.play(FadeIn(per_atom), run_time=0.7)

    # --- 7. The answer --------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(per_atom), FadeOut(givens), run_time=0.5)
    sub = eq(rf"v_d = \frac{{1}}{{({sci(pm.N_CU, 1)})(1.6\times10^{{-19}})(10^{{-6}})}}", cfg.FONT["section"], cfg.WHITE)
    fit_width(sub, 13.4)
    sub.move_to(UP * 0.4)
    scene.play(Write(sub), run_time=1.6)
    answer = eq(rf"v_d \approx {sci(W.drift_speed, 1)}\ \text{{m/s}}", cfg.FONT["title"], cfg.ELECTRON)
    answer_box = boxed(answer).move_to(DOWN * 2.0)
    scene.play(Write(answer), run_time=1.2)
    scene.play(Create(answer_box.frame), run_time=0.6)

    # --- 8. 0.073 mm/s; 3.8 hours per metre --------------------------------------------------------------------------
    beat(scene, t, 7)
    clear(scene, run_time=0.6)
    mm = eq(rf"\approx {fx(W.drift_mm_per_s, 3)}\ \text{{mm/s}}", cfg.FONT["title"], cfg.ELECTRON).move_to(UP * 2.8)
    scene.play(FadeIn(mm), run_time=0.7)
    ruler = VGroup(Line(LEFT * 5.5, RIGHT * 5.5, stroke_color=cfg.MUTED, stroke_width=5))
    for k in range(11):
        x = -5.5 + k * 1.1
        ruler.add(Line([x, -0.15, 0], [x, 0.15, 0], stroke_color=cfg.MUTED, stroke_width=3))
    ruler.add(txt("1 meter", cfg.FONT["small"], cfg.MUTED).next_to(ruler, UP, buff=0.25))
    ruler.move_to(UP * 0.8)
    crawl = Knob(0.0)
    dot = electron_dot(ORIGIN, 0.14)
    dot.add_updater(lambda m: m.move_to(ruler[0].point_from_proportion(crawl.value)))
    dial_c = DOWN * 2.2
    face = Circle(radius=1.05, stroke_color=cfg.WHITE, stroke_width=5, fill_color=cfg.PANEL, fill_opacity=0.9).move_to(dial_c)
    hours = Knob(0.0)
    hand = live(VGroup(), lambda: Line(dial_c, dial_c + 0.8 * np.array([np.sin(hours.value * PI / 6), np.cos(hours.value * PI / 6), 0]),
                                       stroke_color=cfg.GOLD, stroke_width=7))
    reading = DecimalNumber(0, num_decimal_places=1, font_size=cfg.FONT["section"] * 1.2, color=cfg.GOLD)
    reading.add_updater(lambda m: m.set_value(hours.value).next_to(face, RIGHT, buff=0.5))
    h_unit = txt("hours", cfg.FONT["body"], cfg.GOLD)
    h_unit.add_updater(lambda m: m.next_to(reading, RIGHT, buff=0.25))
    scene.play(FadeIn(ruler), FadeIn(dot), FadeIn(face), FadeIn(hand), FadeIn(reading), FadeIn(h_unit), run_time=0.8)
    scene.play(crawl.to(dot, 1.0, rate_func=linear), hours.to(hand, round(W.hours_per_metre, 1), rate_func=linear), run_time=4.6)

    # --- 9. Huge n × tiny v_d ---------------------------------------------------------------------------------------
    beat(scene, t, 8)
    for m in (dot, reading, h_unit, hand):
        m.clear_updaters()
    scene.play(FadeOut(VGroup(ruler, dot, face, hand, reading, h_unit, mm)), run_time=0.5)
    product = VGroup(*[eq(p, cfg.FONT["hero"], c) for p, c in
                       ((r"I", cfg.WHITE), ("=", cfg.WHITE), (r"n", cfg.ELECTRON), (r"e\,A", cfg.WHITE), (r"v_d", cfg.ELECTRON))])
    product.arrange(RIGHT, buff=0.28)
    scene.play(FadeIn(product), run_time=0.6)
    product.generate_target()
    product.target[2].scale(1.7)
    product.target[4].scale(0.55)
    product.target.arrange(RIGHT, buff=0.32).move_to(ORIGIN)
    scene.play(MoveToTarget(product), run_time=1.4)
    notes = VGroup(txt("enormous n", cfg.FONT["small"], cfg.ELECTRON).next_to(product[2], DOWN, buff=0.4),
                   txt("tiny drift", cfg.FONT["small"], cfg.ELECTRON).next_to(product[4], DOWN, buff=0.4))
    notes[1].shift(RIGHT * 0.5)
    scene.play(FadeIn(notes), run_time=0.6)
    finish(scene, t, fill=lambda s: [Circumscribe(product, color=cfg.ELECTRON, run_time=s)])
