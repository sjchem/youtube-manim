"""Scene 06 — Thomson finds the electron. J. J. Thomson's portrait, then a
3D cathode-ray tube on a turning stage: a glass tube, the cathode, a pair of
deflecting plates and a fluorescent screen. A glowing blue beam crosses it.
Charge the plates and the beam bends (a parabola between the plates, a
straight line after); switch on a magnetic field and it bends back. The
charge-to-mass ratio of the electron towers over the hydrogen ion's
(computed: about 1836 times). Thomson's 1897 sentence; the word "electron".
Charge carrier ≠ energy transport. Then: how fast do they move?
"""

from manim_scenes.common import *

TUBE_L, TUBE_R = 4.4, 0.95
PLATE_X0, PLATE_X1 = -1.2, 0.6
SCREEN_X = 3.9


class Scene06Thomson(Scene):
    def construct(self) -> None:
        play_scene(self)


def beam_path(deflect: float, samples: int = 60) -> np.ndarray:
    """Straight to the plates, a parabola between them, straight after (tangent-continuous)."""
    xs = np.linspace(-3.6, SCREEN_X, samples)
    L = PLATE_X1 - PLATE_X0
    ys = []
    for x in xs:
        if x < PLATE_X0:
            ys.append(0.0)
        elif x < PLATE_X1:
            ys.append(deflect * ((x - PLATE_X0) / L) ** 2)
        else:
            ys.append(deflect + 2 * deflect / L * (x - PLATE_X1))
    return np.column_stack([xs, ys, np.zeros_like(xs)])


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "06", "Thomson finds the electron")
    thomson = portrait("thomson", "J. J. Thomson", pm.HISTORY["thomson"], height=3.6).move_to(LEFT * 4.9 + UP * 0.3)
    scene.play(FadeIn(thomson, shift=RIGHT * 0.2), run_time=0.9)
    deflect = Knob(0.0)
    stage = Stage((1.9, -0.2, 0.0), zoom=1.05, yaw=-0.45, pitch=0.28, sway=0.025)
    glass = Drum(ORIGIN, TUBE_R, TUBE_L, cfg.GLASS, axis=(1, 0, 0), opacity=0.12, sectors=2, stripe=cfg.GLASS, rim=cfg.GLASS)
    glass.bias = -80
    cathode = Drum(np.array([-3.9, 0, 0]), 0.3, 0.12, cfg.STEEL, axis=(1, 0, 0), sectors=2)
    anode = Hoop(np.array([-2.6, 0, 0]), 0.32, cfg.STEEL, axis=(1, 0, 0), width=8, stripes=0)
    top = Block(np.array([(PLATE_X0 + PLATE_X1) / 2, 0.6, 0]), (PLATE_X1 - PLATE_X0, 0.05, 0.8), cfg.POSITIVE)
    bottom = Block(np.array([(PLATE_X0 + PLATE_X1) / 2, -0.6, 0]), (PLATE_X1 - PLATE_X0, 0.05, 0.8), cfg.ELECTRON)
    screen = Disc(np.array([SCREEN_X, 0, 0]), 0.9, "#1C4F3A", normal=(1, 0, 0), opacity=0.7, stroke=cfg.VALID)
    beam = Curve(lambda: beam_path(deflect.value), cfg.ELECTRON, width=5)
    spot = Ball(lambda: beam_path(deflect.value)[-1], 0.1, cfg.VALID, layers=10)
    spot_glow = Halo(spot, cfg.VALID, reach=4.0, peak=0.3)
    stage.add_body(glass, cathode, anode, top, bottom, screen, beam, spot_glow, spot)
    show(scene, stage, 1.0)
    rays = caption("cathode rays in a near-vacuum tube", cfg.ELECTRON)
    scene.play(FadeIn(rays), *stage.turn(yaw=-0.3), run_time=1.6)

    # --- 2. Bend it ------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    plates = txt("charged plates", cfg.FONT["small"], cfg.E_FIELD).move_to(RIGHT * 0.8 + UP * 2.3)
    scene.play(fade_through(rays, plates), run_time=0.7)
    scene.play(deflect.to(stage, 0.38, rate_func=smooth), run_time=1.6)
    magnet = txt("+ a magnetic field", cfg.FONT["small"], cfg.B_FIELD).next_to(plates, RIGHT, buff=0.5)
    scene.play(FadeIn(magnet), run_time=0.6)
    scene.play(deflect.to(stage, -0.08, rate_func=smooth), run_time=1.6)
    ratio = eq(r"\text{bending}\ \Rightarrow\ \frac{e}{m}", cfg.FONT["section"], cfg.WHITE).move_to(RIGHT * 2.0 + DOWN * 2.9)
    scene.play(FadeIn(ratio, shift=UP * 0.1), deflect.to(stage, 0.0), run_time=1.0)

    # --- 3. Huge charge-to-mass ratio ---------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, stage, 0.6, FadeOut(plates), FadeOut(magnet), FadeOut(ratio))
    ratio_val = pm.charge_to_mass_ratio()
    base_y = -2.4
    bar_e = Rectangle(width=1.3, height=0.01, stroke_width=0, fill_color=cfg.ELECTRON, fill_opacity=0.95)
    bar_h = Rectangle(width=1.3, height=5.0 / ratio_val + 0.03, stroke_width=0, fill_color=cfg.POSITIVE, fill_opacity=0.95)
    bar_e.move_to([0.6, base_y, 0], aligned_edge=DOWN)
    bar_h.move_to([4.0, base_y, 0], aligned_edge=DOWN)
    baseline = Line([-0.4, base_y, 0], [5.2, base_y, 0], stroke_color=cfg.MUTED, stroke_width=3)
    names = VGroup(txt("electron", cfg.FONT["small"], cfg.ELECTRON).next_to(bar_e, DOWN, buff=0.2),
                   txt("hydrogen ion", cfg.FONT["small"], cfg.POSITIVE).next_to(bar_h, DOWN, buff=0.2))
    em = eq(r"e/m", cfg.FONT["section"], cfg.WHITE).move_to([2.3, 3.0, 0])
    scene.play(Create(baseline), FadeIn(names), FadeIn(bar_h), FadeIn(em), run_time=0.8)
    scene.play(bar_e.animate.stretch_to_fit_height(5.0, about_edge=DOWN), run_time=1.6)
    times = eq(rf"\approx {fx(round(ratio_val))}\times", cfg.FONT["section"], cfg.GOLD).next_to(bar_e, RIGHT, buff=0.3)
    times.shift(UP * 1.6)
    scene.play(FadeIn(times, scale=1.2), run_time=0.8)
    neg = txt("negative particles", cfg.FONT["body"], cfg.ELECTRON).move_to([2.3, -3.6, 0])
    scene.play(FadeIn(neg), run_time=0.6)

    # --- 4. Electrons; his words ----------------------------------------------------------------------------------
    beat(scene, t, 3)
    quote = quote_card(["…charges of negative electricity", "carried by particles of matter."], "J. J. Thomson, 1897", width=8.6)
    quote.move_to(RIGHT * 2.0 + UP * 0.9)
    scene.play(FadeOut(VGroup(bar_e, bar_h, baseline, names, em, times, neg)), run_time=0.5)
    scene.play(FadeIn(quote, shift=UP * 0.15), run_time=0.9)
    word = result_label("the electron", cfg.ELECTRON, cfg.FONT["title"]).move_to(RIGHT * 2.0 + DOWN * 2.2)
    scene.play(FadeIn(word, scale=1.1), FadeIn(electron_dot(RIGHT * 4.9 + DOWN * 2.2, 0.15)), run_time=0.8)

    # --- 5. Carrier is not the whole story ------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    pair = VGroup(chip("what carries the charge", cfg.ELECTRON, cfg.FONT["body"]),
                  eq(r"\neq", cfg.FONT["title"], cfg.RED),
                  chip("how the energy travels", cfg.ENERGY, cfg.FONT["body"])).arrange(RIGHT, buff=0.5)
    fit_width(pair, 14.0)
    scene.play(LaggedStart(*[FadeIn(p, shift=UP * 0.1) for p in pair], lag_ratio=0.35), run_time=1.4)

    # --- 6. How fast? ----------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    wire = Line(LEFT * 6, RIGHT * 6, stroke_color=cfg.COPPER, stroke_width=36, stroke_opacity=0.5)
    e = electron_dot(LEFT * 2, 0.16)
    speed = eq(r"v = \ ?", cfg.FONT["hero"], cfg.WHITE).move_to(UP * 2.0)
    scene.play(FadeIn(wire), FadeIn(e), run_time=0.6)
    scene.play(Write(speed), e.animate.shift(RIGHT * 1.2), run_time=1.4)
    finish(scene, t, fill=lambda s: [e.animate.shift(RIGHT * 0.3)])
