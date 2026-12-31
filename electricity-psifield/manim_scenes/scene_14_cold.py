"""Scene 14 — When resistance vanishes. A 3D sheet of ions shakes hard, glowing
orange; as it cools their shaking calms and the glow turns ice blue. Onnes's
portrait sits beside a resistance-versus-temperature curve (shape only) that
falls, then drops straight to zero near 4.2 K (Ψ note). A frosty 3D ring
carries a current of electrons that circles on and on. The electrons pair
up and glide together; a hospital MRI magnet ring turns in the dark. Last,
the open question: why do some materials do this far warmer?
"""

from manim_scenes.common import *
from manim_scenes.electric_props import *

ICE = "#9FDFFF"


class Scene14Cold(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "14")

    # --- 0. Cooling calms the lattice --------------------------------------------------------------------------
    stage = Stage((0.0, -0.4, 0.0), zoom=1.15, yaw=0.3, pitch=0.42, sway=0.03)
    plane = IonPlane(stage, n=7, spacing=1.15, radius=0.2, seed=14)
    plane.heat.value = 1.0
    hot = [Halo(b, cfg.HEAT, reach=2.4, peak=0.4) for b in plane.balls]
    cold = [Halo(b, ICE, reach=2.4, peak=0.32) for b in plane.balls]
    stage.add_body(*hot, *cold)

    def tint(_m, dt):
        h = plane.heat.value
        for a, b in zip(hot, cold):
            a.presence, b.presence = h, (1 - h) * 0.9
    stage.add_updater(tint)
    show(scene, stage, 1.0)
    play_in(scene, t, 1, plane.heat.to(stage, 0.05, rate_func=smooth), *stage.turn(yaw=0.6), run_time=6.5)

    # --- 1. Onnes, 1911: the resistance vanishes --------------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, stage, 0.6)
    onnes = portrait("onnes", "Heike Kamerlingh Onnes", pm.HISTORY["onnes"], height=3.2).move_to(LEFT * 5.0 + UP * 0.3)
    axes = plot_axes((0, 8, 1), (0, 1.15, 0.5), x_length=7.0, y_length=4.2, at=RIGHT * 2.3 + UP * 0.1, x_label="T",
                     y_label="R", x_ticks=(4,))
    curve = curve_on(axes, lambda T: float(pm.mercury_resistance(T)), 0.2, 7.8, ICE, samples=400)
    shape = chip("shape only", cfg.MUTED, cfg.FONT["tiny"]).move_to(axes.c2p(6.2, 1.12))
    scene.play(FadeIn(onnes, shift=RIGHT * 0.2), FadeIn(axes), FadeIn(shape), run_time=1.0)
    curve.reverse_points()   # draw it as the metal cools: from warm (right) down to 4.2 K
    scene.play(Create(curve), run_time=3.0)
    note = psi_note(f"mercury, {fx(pm.MERCURY_TC, 1)} K: zero resistance")
    play_in(scene, t, 2, FadeIn(note, shift=UP * 0.1), run_time=0.8)

    # --- 2. A current that circles for years ------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.7)
    ring_stage = Stage((0.0, -0.2, 0.0), zoom=1.2, yaw=0.0, pitch=0.75, sway=0.03)
    ring = Hoop((0, 0, 0), 2.6, ICE, axis=(0, 1, 0), width=26, stripes=0)
    spin = Knob(0.0)
    n = 36
    base = np.linspace(0, 2 * np.pi, n, endpoint=False)
    pair = Knob(0.0)

    def circling():
        # Pairing: every odd electron closes up on its even partner.
        a = base + spin.value - pair.value * (np.arange(n) % 2) * (2 * np.pi / n) * 0.72
        return np.column_stack([2.6 * np.cos(a), np.full(n, 0.05), 2.6 * np.sin(a)])

    current = GlowDots(circling, cfg.ELECTRON, radius=0.06, reach=2.6)
    current.bias = 5
    ring_stage.add_body(ring, current)
    drive(ring_stage, spin, 0.7)
    show(scene, ring_stage, 0.9)
    play_in(scene, t, 3, *ring_stage.turn(yaw=0.6, pitch=0.6), run_time=7.0)

    # --- 3. Paired electrons; an MRI magnet ---------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(pair.to(ring_stage, 1.0), run_time=1.5)
    scene.play(*ring_stage.turn(yaw=1.0, pitch=0.5), run_time=3.5)
    hide(scene, ring_stage, 0.6)
    mri = Stage((0.0, 0.2, 0.0), zoom=1.1, yaw=-0.7, pitch=0.2, sway=0.03)
    shell = Drum((0, 0, 0), 2.3, 1.5, "#C9D3DE", axis=(1, 0, 0), sectors=2, stripe="#AEBBC9", rim=cfg.WHITE)
    bore = Drum((0, 0, 0), 1.15, 1.52, "#0E1626", axis=(1, 0, 0), sectors=2, stripe="#0E1626")
    bore.bias = 3
    bed = Block((1.6, -0.75, 0), (4.2, 0.12, 0.9), cfg.STEEL)
    mri.add_body(shell, bore, bed)
    label = tracked("MRI magnet", 30, cfg.WHITE).move_to(DOWN * 3.0)
    show(scene, mri, 0.8)
    play_in(scene, t, 4, FadeIn(label), *mri.turn(yaw=-0.3), run_time=4.0)

    # --- 4. The open question ------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, mri, 0.6, FadeOut(label))
    question = title_card("Why?", f"warm superconductors · found {pm.HISTORY['high_tc']}")
    scene.play(FadeIn(question, scale=0.95), run_time=1.0)
    finish(scene, t, fill=lambda s: [question.animate(rate_func=linear).scale(1.05)])
