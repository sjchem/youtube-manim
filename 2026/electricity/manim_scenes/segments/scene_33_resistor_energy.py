"""Scene 33 — how energy enters a resistor. A 3D resistive wire turns
slowly: gold E arrows run along its surface, teal B rings circle it. E × B
points inward: coral arrows converge on the wire from all round, coral energy
streams in through its surface and the wire warms to an orange glow.
Poynting's theorem keeps the books, term by term. In a steady state the
field energy does not change, so the inflow through the surface is exactly
I²R (computed for a 6 V, 2 A wire: 12 W both ways). The fields are steady:
a crossed-out radiating wave makes the point.
"""

from manim_scenes.common import *

RW = pm.RESISTOR
L = 4.6
RAD = 0.55


class Scene33ResistorEnergy(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "33", "How energy enters a resistor")
    warm, flow = Knob(0.0), Knob(0.0)
    stage = Stage((0.0, -0.3, 0.0), zoom=1.2, yaw=-0.5, pitch=0.32, sway=0.025)
    wire = Drum(ORIGIN, RAD, L, "#7A5C4A", axis=(1, 0, 0), sectors=2, stripe="#8E6B57", rim=cfg.HEAT)
    heat = Drum(ORIGIN, RAD * 1.02, L * 1.0, cfg.HEAT, axis=(1, 0, 0), opacity=0.55, sectors=2, stripe=cfg.GOLD, rim=cfg.GOLD)
    heat.presence = 0.0
    stage.add_body(wire, heat)
    e_arrows = [Vector(np.array([x - 0.7, RAD + 0.12, 0.0]), np.array([x + 0.7, RAD + 0.12, 0.0]), cfg.E_FIELD, width=0.06, tip=0.22)
                for x in (-3.0, -1.0, 1.0, 3.0)]
    ang = np.linspace(0, 2 * PI, 60)
    rings = [Curve(np.column_stack([np.full(60, x), 1.05 * np.cos(ang), 1.05 * np.sin(ang)]), cfg.B_FIELD, width=3.5)
             for x in (-2.0, 0.0, 2.0)]
    stage.add_overlay(*e_arrows)
    stage.add_body(*rings)
    show(scene, stage, 0.9)
    key = VGroup(eq(r"\vec E\ \text{along}", cfg.FONT["body"], cfg.E_FIELD), eq(r"\vec B\ \text{around}", cfg.FONT["body"], cfg.B_FIELD))
    key.arrange(RIGHT, buff=0.9).move_to(UP * 3.1)
    scene.play(*stage.turn(yaw=-0.3), run_time=1.8)
    scene.play(FadeIn(key), run_time=0.6)

    # --- 2. E x B points inward ---------------------------------------------------------------------------------------
    beat(scene, t, 1)
    inward = []
    for x in (-3.4, -1.2, 1.2, 3.4):
        for a in np.linspace(0, 2 * PI, 6, endpoint=False):
            d = np.array([0.0, np.cos(a), np.sin(a)])
            v = Vector(np.array([x, 0, 0]) + d * 2.1, np.array([x, 0, 0]) + d * (RAD + 0.15), cfg.ENERGY, width=0.06, tip=0.22)
            v.keep_in_frame = False
            inward.append(v)
    hidden(*inward)
    stage.add_overlay(*inward)
    rng = np.random.default_rng(cfg.SEED + 33)
    phi = rng.uniform(0, 2 * PI, 140)
    xs = rng.uniform(-L, L, 140)
    r0 = rng.uniform(0, 1, 140)

    def converging():
        r = RAD + 1.8 * ((r0 - flow.value) % 1.0)
        return np.column_stack([xs, r * np.cos(phi), r * np.sin(phi)])

    stream = GlowDots(converging, cfg.ENERGY, radius=0.045)
    stream.presence = 0.0
    stage.add_body(stream)
    drive(stage, flow, 0.45)
    s_in = eq(r"\vec S = \tfrac{1}{\mu_0}\vec E\times\vec B\ \ \text{points inward}", cfg.FONT["body"], cfg.ENERGY).move_to(DOWN * 3.55)
    scene.play(*[stage.fade(v, 1.0) for v in inward], FadeIn(s_in), run_time=0.9)
    scene.play(stage.fade(stream, 1.0), stage.fade(heat, 0.8), run_time=1.6)

    # --- 3. Poynting's theorem keeps the books ---------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, stage, 0.5, FadeOut(key), FadeOut(s_in))
    theorem = eq([r"\frac{\partial u_{\text{EM}}}{\partial t}", "+", r"\nabla\cdot\vec S", "=", r"-\vec J\cdot\vec E"], cfg.FONT["hero"],
                 cfg.WHITE).move_to(UP * 2.4)
    fit_width(theorem, 12.0)
    paint(theorem, {2: cfg.ENERGY, 4: cfg.HEAT})
    scene.play(Write(theorem), run_time=1.8)
    notes = VGroup(txt("rate of change of field energy", cfg.FONT["body"], cfg.WHITE),
                   txt("+ energy flowing out", cfg.FONT["body"], cfg.ENERGY),
                   txt("= − energy handed to matter", cfg.FONT["body"], cfg.HEAT)).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
    notes.move_to(DOWN * 0.35)
    scene.play(LaggedStart(*[FadeIn(n, shift=UP * 0.1) for n in notes], lag_ratio=0.35), run_time=1.4)

    # --- 4. Steady state: inflow = I^2 R ---------------------------------------------------------------------------------
    beat(scene, t, 3)
    zero = cancel(theorem[0])
    steady = txt("steady: zero", cfg.FONT["body"], cfg.VALID).next_to(notes[0], RIGHT, buff=0.5)
    scene.play(Create(zero), FadeIn(steady), run_time=0.8)
    check = eq(rf"S\,(2\pi a L) = V I = I^2R = {fx(RW.inflow)}\ \text{{W}}", cfg.FONT["section"], cfg.HEAT).move_to(DOWN * 2.4)
    fit_width(check, 13.4)
    example = txt(f"a {fx(RW.voltage)} V, {fx(RW.current)} A resistive wire", cfg.FONT["small"], cfg.MUTED).next_to(check, DOWN, buff=0.25)
    scene.play(Write(check), FadeIn(example), run_time=1.6)

    # --- 5. Steady fields; no radiation needed ------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    wavy = wave_curve(lambda x: 0.5 * np.sin(4 * x), -2.2, 2.2, cfg.MUTED, width=5).move_to(RIGHT * 3.2 + UP * 0.4)
    struck = cross_mark(0.6).move_to(wavy)
    steady_cap = VGroup(txt("steady fields", cfg.FONT["section"], cfg.VALID), txt("no radiation needed", cfg.FONT["section"], cfg.WHITE))
    steady_cap.arrange(DOWN, buff=0.3).move_to(LEFT * 3.0 + UP * 0.4)
    scene.play(FadeIn(steady_cap), Create(wavy), run_time=1.0)
    scene.play(Create(struck), run_time=0.5)
    finish(scene, t, fill=lambda s: [steady_cap.animate.scale(1.04)])
