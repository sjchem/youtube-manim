"""Scene 07 — Inside the copper. The camera plunges into a glowing copper
wire through a scale change, and a 3D copper crystal swims into view:
polished ion cores stacked face-centred-cubic, turning slowly. One atom
lights up with its twelve nearest neighbours, joined by faint lines. Blue
electrons start to roam between the fixed ions. Then one electron spreads
into a wave rippling through the whole crystal (de Broglie, 1924), and more
waves overlap it.
"""

from manim_scenes.common import *
from manim_scenes.electric_props import *

SCALE = 1.9


class Scene07Copper(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "07")

    # --- 0. Shrink down a billion times ---------------------------------------------------------------------
    wire = Stage((0.0, 0.0, 0.0), zoom=1.2, yaw=-0.6, pitch=0.3, sway=0.02)
    swarm = WireSwarm(wire, radius=1.2, length=8.5, count=95, seed=7, jiggle=0.15, dot_radius=0.06)
    swarm.run(1.0)
    show(scene, wire, 0.8)
    closer = tracked("a billion times closer", 34, cfg.GOLD).move_to(DOWN * 3.2)
    scene.play(wire.zoom_to(1.46, rate_func=rate_functions.ease_in_cubic), *wire.turn(yaw=-0.34),
               FadeIn(closer), run_time=3.2)
    hide(scene, wire, 0.4)

    crystal = Stage((0.0, 0.2, 0.0), zoom=0.25, yaw=0.4, pitch=0.35, sway=0.03)
    pts = (pm.fcc_points(2) - 1.0) * SCALE
    ions = [Ball(p, 0.36, cfg.ION, layers=12) for p in pts]
    crystal.add_body(*ions)
    show(scene, crystal, 0.3)
    play_in(scene, t, 1, crystal.zoom_to(1.05, rate_func=rate_functions.ease_out_cubic), *crystal.turn(yaw=0.7),
            FadeOut(closer), run_time=3.0)

    # --- 1. Twelve neighbours ----------------------------------------------------------------------------------
    beat(scene, t, 1)
    centre = int(np.argmin(np.linalg.norm(pts, axis=1)))
    near = [i for i, p in enumerate(pts) if abs(np.linalg.norm(p - pts[centre]) - SCALE / np.sqrt(2)) < 1e-6]
    star = Halo(ions[centre], cfg.GOLD, reach=2.6, peak=0.5)
    bonds = [Segment(pts[centre], pts[i], cfg.GOLD, width=3, opacity=0.7) for i in near]
    rings = [Halo(ions[i], cfg.COPPER, reach=1.9, peak=0.35) for i in near]
    for b in [star, *bonds, *rings]:
        b.presence = 0.0
    crystal.add_body(star, *bonds, *rings)
    scene.play(crystal.fade(star, 1.0), run_time=0.8)
    scene.play(LaggedStart(*[crystal.fade(b, 1.0) for b in bonds + rings], lag_ratio=0.08),
               *crystal.turn(yaw=1.1, pitch=0.42), run_time=3.5)
    play_in(scene, t, 2, *crystal.turn(yaw=1.6), run_time=6.0)

    # --- 2. Electrons roam the whole crystal -------------------------------------------------------------------
    beat(scene, t, 2)
    roam = Knob(0.0)
    rng = np.random.default_rng(cfg.SEED + 70)
    n = 60
    start_pts = rng.uniform(-SCALE, SCALE, (n, 3))
    freq = rng.uniform(0.25, 0.6, (n, 3))
    phase = rng.random((n, 3)) * 2 * np.pi

    def roaming():
        return start_pts * 0.2 + SCALE * 0.95 * np.sin(freq * roam.value + phase)

    electrons = GlowDots(roaming, cfg.ELECTRON, radius=0.06, reach=2.8)
    electrons.bias = 20
    electrons.presence = 0.0
    crystal.add_body(electrons)
    drive(crystal, roam, 1.0)
    scene.play(*[crystal.fade(b, 0.0) for b in [star, *bonds, *rings]], crystal.fade(electrons, 1.0), run_time=1.5)
    play_in(scene, t, 3, *crystal.turn(yaw=2.3, pitch=0.3), crystal.zoom_to(1.2), run_time=10.0)

    # --- 3. Electrons behave like waves ------------------------------------------------------------------------
    beat(scene, t, 3)
    phase_k = Knob(0.0)
    spread = Knob(0.3)
    drive(crystal, phase_k, 2.2)
    wave = Curve(wave_path(-2.6 * SCALE / 1.3, 2.6 * SCALE / 1.3, lambda: phase_k.value, y=0.0, amp=0.55, k=2.2,
                           envelope=lambda xs: np.exp(-(xs / max(spread.value, 1e-3)) ** 2)),
                 cfg.ELECTRON, width=5, glow=True)
    wave.bias = 30
    wave.presence = 0.0
    crystal.add_body(wave)
    broglie = portrait("de_broglie", "Louis de Broglie", pm.HISTORY["de_broglie"], height=2.6)
    broglie.move_to(LEFT * 5.7 + UP * 1.6)
    scene.play(crystal.fade(electrons, 0.18), crystal.fade(wave, 1.0), crystal.glide((1.45, 0.2, 0.0)),
               crystal.zoom_to(1.1), FadeIn(broglie, shift=RIGHT * 0.2), run_time=1.2)
    scene.play(spread.to(crystal, 4.0, rate_func=smooth), *crystal.turn(yaw=2.6, pitch=0.18), run_time=6.0)
    scene.play(FadeOut(broglie), crystal.glide((0.0, 0.2, 0.0)), run_time=0.8)
    play_in(scene, t, 4, *crystal.turn(yaw=2.9), run_time=8.0)

    # --- 4. Packed waves follow a strange rule ------------------------------------------------------------------
    beat(scene, t, 4)
    extra = []
    for k, (y, z) in enumerate(((0.9, 0.9), (-0.9, -0.7))):
        c = Curve(wave_path(-3.4, 3.4, lambda kk=k: phase_k.value * (1.2 + 0.3 * kk) + kk, y=y, z=z, amp=0.4,
                            k=2.8 + 0.7 * k), cfg.ELECTRON, width=4, glow=True, opacity=0.85)
        c.bias = 30
        c.presence = 0.0
        extra.append(c)
    crystal.add_body(*extra)
    scene.play(*[crystal.fade(c, 1.0) for c in extra], run_time=1.2)
    finish(scene, t, crystal, drift=0.6)
