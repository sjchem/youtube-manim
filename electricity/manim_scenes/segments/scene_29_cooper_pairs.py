"""Scene 29 — Cooper pairs. John Bardeen's portrait with medallions for Leon
Cooper and Robert Schrieffer (1957, BCS). On a 3D stage, a sheet of ion cores:
a passing electron tugs the ions toward its path, leaving a lingering pucker
of positive charge (a decaying wake), and a second electron is drawn along
behind it. The two are joined by a purple bond: a Cooper pair. An energy
gap opens around E_F while pairs move in step (one arrow for all). Pauli's
rule still holds per electron. A superconducting ring carries a current that
circulates without fading. Caveats as chips; then the original mystery
returns: slow electrons, fast energy.
"""

from manim_scenes.common import *

NX, NZ = 11, 5


class Scene29CooperPairs(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "29", "Cooper pairs")
    bardeen = portrait("bardeen", "John Bardeen", pm.HISTORY["bcs"], height=3.4)
    cooper = portrait("cooper", "Leon Cooper", pm.HISTORY["bcs"], height=3.4)
    schrieffer = portrait("schrieffer", "Robert Schrieffer", pm.HISTORY["bcs"], height=3.4)
    trio = Group(bardeen, cooper, schrieffer).arrange(RIGHT, buff=1.0).move_to(UP * 0.2)
    scene.play(LaggedStart(*[FadeIn(p, shift=UP * 0.15) for p in trio], lag_ratio=0.3), run_time=1.5)
    bcs = chip("BCS · conventional superconductivity", cfg.QUANTUM, cfg.FONT["body"]).move_to(DOWN * 3.2)
    fit_width(bcs, 13.6)
    scene.play(FadeIn(bcs), run_time=0.6)

    # --- 2. A passing electron tugs the ions ----------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.5)
    x1, x2, wake = Knob(-6.5), Knob(-9.0), Knob(1.0)
    stage = Stage((0.0, -0.4, 0.0), zoom=1.05, yaw=-0.3, pitch=0.55, sway=0.02)
    sites = np.array([[x, 0.0, z] for x in np.linspace(-5.5, 5.5, NX) for z in np.linspace(-2.0, 2.0, NZ)])

    def ion_pos(k: int):
        p = sites[k]

        def where():
            dx = p[0] - x1.value
            # ahead of the electron: a local tug; behind it: a slowly relaxing wake
            pull = 0.45 * np.exp(-dx * dx * 3.0) if dx > 0 else 0.45 * wake.value * np.exp(dx / 2.4)
            pull *= np.exp(-p[2] ** 2 / 1.4)
            return p + np.array([0.0, 0.0, -np.sign(p[2]) * pull])
        return where

    ions = [Ball(ion_pos(k), 0.24, cfg.ION, label="+", layers=12) for k in range(len(sites))]
    stage.add_body(*ions)
    first = GlowDots(lambda: np.array([[x1.value, 0.35, 0.0]]), cfg.ELECTRON, radius=0.14, reach=3.2)
    second = GlowDots(lambda: np.array([[x2.value, 0.35, 0.0]]), cfg.ELECTRON, radius=0.14, reach=3.2)
    first.bias = second.bias = 50
    second.presence = 0.0
    stage.add_body(first, second)
    show(scene, stage, 0.8)
    tug = caption("electron–lattice interaction", cfg.ELECTRON)
    scene.play(FadeIn(tug), x1.to(stage, -0.5, rate_func=linear), run_time=2.6)

    # --- 3. The pucker attracts a second electron -------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(stage.fade(second, 1.0), run_time=0.4)
    attract = caption("lattice-mediated attraction", cfg.QUANTUM)
    scene.play(fade_through(tug, attract), x1.to(stage, 3.2, rate_func=linear), x2.to(stage, 0.8, rate_func=linear), run_time=3.0)
    via = chip("lattice-mediated mechanism · schematic", cfg.QUANTUM).move_to(UP * 3.1)
    scene.play(FadeIn(via), run_time=0.6)

    # --- 4. A Cooper pair -----------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    bond = Curve(lambda: np.array([[x2.value, 0.35, 0.0], [x1.value, 0.35, 0.0]]), cfg.QUANTUM, width=3, dashed=True, glow=False)
    bond.presence = 0.0
    stage.add_body(bond)
    pair = result_label("Cooper pair · schematic", cfg.QUANTUM, cfg.FONT["title"])
    scene.play(stage.fade(bond, 1.0), FadeOut(via), run_time=0.6)
    scene.play(fade_through(attract, pair.move_to(DOWN * 3.3)), x1.to(stage, 4.4), x2.to(stage, 2.0), run_time=1.0)

    # --- 5. A coherent state with an energy gap -----------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stage, 0.5, FadeOut(pair))
    ef_y = -0.2
    bands = VGroup(band_box(-3.0, ef_y - 0.55, -6.0, -2.2, fill=1.0), band_box(ef_y + 0.55, 2.6, -6.0, -2.2, fill=0.0))
    gap = Brace(Line([-2.0, ef_y - 0.55, 0], [-2.0, ef_y + 0.55, 0]), RIGHT, color=cfg.GOLD)
    gap_l = txt("excitation gap", cfg.FONT["body"], cfg.GOLD).next_to(gap, RIGHT, buff=0.15)
    scene.play(FadeIn(bands), GrowFromCenter(gap), FadeIn(gap_l), run_time=1.0)
    drift = Knob(0.0)
    pairs = VGroup()
    rng = np.random.default_rng(cfg.SEED + 29)
    spots = rng.uniform([1.4, -2.4], [6.2, 2.0], (9, 2))
    for x, y in spots:
        pairs.add(VGroup(electron_dot([x - 0.22, y, 0], 0.09), electron_dot([x + 0.22, y, 0], 0.09),
                         Line([x - 0.22, y, 0], [x + 0.22, y, 0], stroke_color=cfg.QUANTUM, stroke_width=5)))
    pairs.add_updater(lambda m, dt: m.shift(RIGHT * 0.25 * dt * np.cos(drift.value)))
    drive(pairs, drift, 0.6)
    together = field_arrow(RIGHT * 2.6 + UP * 2.8, RIGHT * 5.2 + UP * 2.8, cfg.VALID, width=0.1)
    coherent = txt("one coherent quantum state", cfg.FONT["body"], cfg.QUANTUM).move_to(DOWN * 3.3)
    scene.play(FadeIn(pairs), together.grow_in(), FadeIn(coherent), run_time=1.0)
    below = chip("below critical limits", cfg.VALID).move_to(UP * 3.5 + LEFT * 2.6)
    fit_width(below, 8.0)
    scene.play(FadeIn(below), run_time=0.6)

    # --- 6. Pauli still holds -------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    pauli = VGroup(chip("each electron: still a fermion", cfg.ELECTRON), chip("the paired state: boson-like", cfg.QUANTUM))
    pauli.arrange(RIGHT, buff=0.5).move_to(DOWN * 3.3)
    fit_width(pauli, 14.0)
    scene.play(fade_through(coherent, pauli), run_time=0.9)

    # --- 7. A current with no ordinary resistance ------------------------------------------------------------------------------
    beat(scene, t, 6)
    pairs.clear_updaters()
    clear(scene, run_time=0.5)
    spin = Knob(0.0)
    ring_stage = Stage((0.0, -0.3, 0.0), zoom=1.3, yaw=0.0, pitch=0.75, sway=0.02)
    ring = Hoop(ORIGIN, 2.6, "#5B7393", axis=(0, 1, 0), width=34, stripes=0)
    angles = np.linspace(0, 2 * PI, 24, endpoint=False)
    flow = GlowDots(lambda: np.column_stack([2.6 * np.cos(angles + spin.value), np.full(24, 0.0), 2.6 * np.sin(angles + spin.value)]),
                    cfg.ELECTRON, radius=0.08)
    flow.bias = 60
    ring_stage.add_body(ring, flow)
    drive(ring_stage, spin, 0.9)
    show(scene, ring_stage, 0.7)
    persist = result_label("no ordinary DC resistance", cfg.VALID, cfg.FONT["section"]).move_to(DOWN * 3.3)
    scene.play(FadeIn(persist), run_time=0.6)

    # --- 8. Caveats ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    hide(scene, ring_stage, 0.5, FadeOut(persist))
    caveats = VGroup(chip("not every metal superconducts", cfg.MUTED, cfg.FONT["body"]),
                     chip("not every superconductor is BCS", cfg.MUTED, cfg.FONT["body"]),
                     chip("quantum mechanics on a scale you can see", cfg.QUANTUM, cfg.FONT["body"])).arrange(DOWN, buff=0.45)
    scene.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in caveats], lag_ratio=0.35), run_time=1.6)

    # --- 9. Back to the first mystery --------------------------------------------------------------------------------------------
    beat(scene, t, 8)
    clear(scene, run_time=0.5)
    slow = VGroup(electron_dot(LEFT * 5.0 + UP * 0.6, 0.14), txt("electrons: drift slowly", cfg.FONT["body"], cfg.ELECTRON))
    slow[1].next_to(slow[0], RIGHT, buff=0.4)
    fast = VGroup(field_arrow(LEFT * 5.4 + DOWN * 1.0, LEFT * 3.2 + DOWN * 1.0, cfg.ENERGY, width=0.12),
                  txt("energy: arrives fast", cfg.FONT["body"], cfg.ENERGY))
    fast[1].next_to(fast[0], RIGHT, buff=0.4)
    scene.play(FadeIn(slow), run_time=0.7)
    scene.play(fast[0].grow_in(), FadeIn(fast[1]), run_time=0.8)
    how = result_label("How?", cfg.WHITE, cfg.FONT["hero"]).move_to(RIGHT * 4.6 + DOWN * 0.2)
    scene.play(FadeIn(how, scale=1.2), slow[0].animate.shift(RIGHT * 0.15), run_time=0.8)
    finish(scene, t, fill=lambda s: [slow[0].animate.shift(RIGHT * 0.2)])
