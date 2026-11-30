"""Scene 22 — the quantum vacuum. A sealed 3D chamber full of seeded gas
molecules and a few dust grains, drifting. The pump runs: molecules and
dust fade away, a shield chip appears and a live thermometer falls toward
absolute zero. Inside the now-empty box a purple field sheet is still
there, breathing gently: no particles is not no fields. Ĥ|0⟩ = E_vac|0⟩
writes itself with "a particular quantum state". A row of small oscillator
ladders (one per mode) lights each ground rung, ½ħω, and the formal sum
E_vac = ½ Σ ħω_k appears. Bars of the summed zero-point energy, cut off at
ever higher frequency (∝ Λ⁴), climb off the top of the frame toward a
purple ∞; then two green chips: energy differences and vacuum correlations
are measurable.
"""

from manim_scenes.common import *


class Scene22TheQuantumVacuum(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "22", "The quantum vacuum")
    clock, gas, cold = Knob(0.0), Knob(1.0), Knob(0.0)
    W, H, D = 4.2, 2.0, 2.0
    stage = Stage((0.0, 0.1, 0.0), zoom=0.92, yaw=-0.45, pitch=0.3, sway=0.03)
    corners = [np.array([x, y, z]) for x in (-W, W) for y in (-H, H) for z in (-D, D)]
    edges = [(a, b) for a in corners for b in corners if np.sum(np.abs(a - b) > 1e-9) == 1 and tuple(a) < tuple(b)]
    stage.add_body(*[Segment(a, b, cfg.GLASS, width=3, opacity=0.6) for a, b in edges])
    rng = np.random.default_rng(cfg.SEED + 22)
    base = rng.uniform([-W, -H, -D], [W, H, D], (140, 3)) * 0.9
    vel = rng.normal(0, 1, (140, 3))
    keep = rng.uniform(0, 1, 140)

    def molecules() -> np.ndarray:
        p = base + 0.6 * np.sin(vel * clock.value + keep[:, None] * 6)
        return np.clip(p, [-W, -H, -D], [W, H, D])

    stage.add_body(GlowDots(molecules, cfg.CYAN, radius=0.05, alpha=lambda: np.clip(gas.value * 1.6 - keep, 0, 1), reach=2.4))
    dust = Dots(lambda: molecules()[:6] * 0.8, cfg.MUTED, radius=0.11, alpha=1.0)
    stage.add_body(dust)
    sheet = field_sheet(stage, lambda x, z: calm(x, z, clock.value, 0.22), cfg.FIELD, span_x=W, span_z=D, nx=40, nz=16,
                        heat_scale=0.4, opacity=0.8)
    hidden(sheet)
    drive(stage, clock, 1.0)
    show(scene, stage, 1.0)

    # --- 1. Pump, shield, cool ------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    temp = readout("T =", lambda: 300 * (1 - cold.value) ** 1.5, 2, "K", cfg.CYAN, size=44).move_to(RIGHT * 5.0 + UP * 2.9)
    pump = chip("pump out every molecule", cfg.MUTED, cfg.FONT["small"]).move_to(LEFT * 4.4 + DOWN * 2.9)
    scene.play(FadeIn(pump), FadeIn(temp), run_time=0.6)
    scene.play(gas.to(stage, 0.0), stage.fade(dust, 0.0), run_time=3.2)
    shield = chip("shield all radiation", cfg.MUTED, cfg.FONT["small"]).move_to(RIGHT * 4.4 + DOWN * 2.9)
    scene.play(FadeIn(shield), cold.to(stage, 0.99), run_time=3.0)

    # --- 2. The fields remain ------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    empty = txt("classically: empty space", cfg.FONT["body"], cfg.MUTED).move_to(DOWN * 3.0)
    scene.play(FadeOut(pump), FadeOut(shield), run_time=0.3)
    scene.play(FadeIn(empty), run_time=0.4)
    scene.wait(1.6)
    scene.play(stage.fade(sheet, 1.0), FadeOut(empty), run_time=1.6)
    still = VGroup(chip("no particles", cfg.CYAN, cfg.FONT["body"]), eq(r"\neq", cfg.FONT["section"], cfg.RED),
                   chip("no fields", cfg.FIELD, cfg.FONT["body"])).arrange(RIGHT, buff=0.35).move_to(DOWN * 3.0)
    play_in(scene, t, 3, FadeIn(still, shift=UP * 0.15), run_time=0.8)

    # --- 3. The vacuum state -------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(still), temp.animate.set_opacity(0), stage.glide((0.0, -1.0, 0.0)),
               stage.zoom_to(0.85), run_time=0.8)
    for member in temp.get_family():
        member.clear_updaters()
    scene.remove(temp)
    state = eq([r"\hat{H}", r"|0\rangle", r"=", r"E_{\text{vac}}", r"|0\rangle"], cfg.FONT["title"], cfg.WHITE).move_to(UP * 2.9)
    paint(state, {1: cfg.FIELD, 4: cfg.FIELD})
    scene.play(Write(state), run_time=1.6)
    scene.wait(1.6)
    tag = chip('vacuum state', cfg.FIELD, cfg.FONT["body"]).move_to(DOWN * 3.0)
    play_in(scene, t, 4, FadeIn(tag), run_time=0.8)

    # --- 4. Zero-point energy of every mode -------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stage, 0.6, FadeOut(tag), FadeOut(state))
    ladders = VGroup()
    for k in range(6):
        step = 0.7 + 0.28 * k
        lad = ladder(3, x0=-0.6, x1=0.6, y0=-0.3, step=step, labels=False, color=cfg.MUTED, width=5)
        lad.move_to([-5.6 + 2.1 * k, -0.6, 0], aligned_edge=DOWN)
        ladders.add(lad)
    names = VGroup(*[eq(rf"\omega_{{{k + 1}}}", cfg.FONT["small"], cfg.MUTED).next_to(lad, DOWN, buff=0.25) for k, lad in enumerate(ladders)])
    scene.play(LaggedStart(*[FadeIn(l, shift=UP * 0.2) for l in ladders], lag_ratio=0.1), FadeIn(names), run_time=1.6)
    glows = VGroup(*[lad.rungs[0].copy().set_stroke(cfg.FIELD, width=9) for lad in ladders])
    halves = VGroup(eq(r"\tfrac{1}{2}\hbar\omega", cfg.FONT["section"], cfg.FIELD).move_to(UP * 2.6 + LEFT * 3.0),
                    txt("in every mode", cfg.FONT["body"], cfg.FIELD).move_to(UP * 2.6 + RIGHT * 1.6))
    scene.play(LaggedStart(*[Create(g) for g in glows], lag_ratio=0.1), FadeIn(halves), run_time=1.6)
    total = eq(r"E_{\text{vac}} = \tfrac{1}{2}\sum_{\mathbf{k}} \hbar\omega_{\mathbf{k}}", cfg.FONT["title"], cfg.WHITE).move_to(DOWN * 2.6)
    scene.play(Write(total), run_time=1.6)

    # --- 5. The sum diverges; differences are measurable --------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(ladders, names, glows, halves, total)), run_time=0.6)
    cutoffs = np.array([1.0, 1.5, 2.0, 2.5, 3.0, 3.5])
    values = [pm.continuum_zero_point(c) for c in cutoffs]
    base_y, unit = -3.0, 6.2 / max(values)
    bars = VGroup()
    for k, (c, v) in enumerate(zip(cutoffs, values)):
        h = v * unit
        bars.add(Rectangle(width=0.8, height=h, stroke_width=0, fill_color=cfg.FIELD, fill_opacity=0.85)
                 .move_to([-6.0 + 1.1 * k, base_y + h / 2, 0]))
    for bar in bars:
        bar.keep_in_frame = True
    axis = Line([-6.6, base_y, 0], [0.4, base_y, 0], stroke_color=cfg.MUTED, stroke_width=3)
    cut_tag = txt('increasing cutoff', cfg.FONT["small"], cfg.MUTED).next_to(axis, DOWN, buff=0.2)
    scene.play(Create(axis), FadeIn(cut_tag), run_time=0.5)
    scene.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.25), run_time=2.4)
    inf = eq(r"\infty", 120, cfg.INFINITY).move_to(RIGHT * 1.2 + UP * 2.6)
    scene.play(FadeIn(inf, scale=1.4), run_time=0.6)
    good = VGroup(chip("differences in vacuum energy", cfg.VALID, cfg.FONT["small"]),
                  chip("vacuum correlations", cfg.VALID, cfg.FONT["small"])).arrange(DOWN, buff=0.3)
    fit_width(good, 6.0)
    good.move_to(RIGHT * 4.0 + DOWN * 0.6)
    meas = txt("measurable", cfg.FONT["body"], cfg.VALID).next_to(good, UP, buff=0.3)
    scene.play(FadeIn(meas), LaggedStart(*[FadeIn(g, shift=LEFT * 0.2) for g in good], lag_ratio=0.4), run_time=1.4)
    finish(scene, t, fill=lambda s: [Indicate(inf, color=cfg.WHITE, scale_factor=1.15, run_time=s)])
