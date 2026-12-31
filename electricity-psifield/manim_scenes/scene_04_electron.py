"""Scene 04 — Catching the electron. A long 3D glass tube sits dark. Thomson's
portrait (1897) appears; the tube lights: a stream of glowing blue particles
leaves the cathode and strikes a green spot on the far screen. Two plates and
the field switch on, and the beam bends, the spot sliding up the screen. The
camera closes in until the beam reads as separate particles (Ψ note: an
electron is about 1/1836 of a proton's mass). One electron is left alone,
large and glowing. Then a copper wire fills with them.
"""

from manim_scenes.common import *
from manim_scenes.electric_props import *

X0, X1, PLATE_A, PLATE_B = -3.3, 3.55, 0.0, 1.6


def deflection(x: np.ndarray, bend: float) -> np.ndarray:
    """Beam height: straight before the plates, a parabola between them, a straight line after."""
    inside = np.clip(x - PLATE_A, 0, PLATE_B - PLATE_A)
    after = np.clip(x - PLATE_B, 0, None)
    span = PLATE_B - PLATE_A
    return bend * (inside ** 2 / span ** 2 * 0.35 + after * 0.7 / span * 0.6)


class Scene04Electron(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "04")

    # --- 0. A dark glass tube --------------------------------------------------------------------------
    stage = Stage((0.0, -0.2, 0.0), zoom=1.3, yaw=-0.55, pitch=0.3, sway=0.03)
    glass = Drum((0.15, 0.0, 0.0), 1.05, 3.65, cfg.GLASS, axis=(1, 0, 0), opacity=0.1, sectors=2,
                 stripe=cfg.GLASS, rim=cfg.GLASS)
    glass.bias = -40
    cathode = Drum((X0 - 0.1, 0.0, 0.0), 0.34, 0.06, cfg.STEEL, axis=(1, 0, 0), sectors=2)
    plates = [Block((0.8, y, 0.0), (1.6, 0.06, 0.95), cfg.STEEL) for y in (0.62, -0.62)]
    screen = Disc((X1, 0.0, 0.0), 0.98, "#1F4A3A", normal=(1, 0, 0), opacity=0.55)
    bend, on, flow = Knob(0.0), Knob(0.0), Knob(0.0)
    count = 46
    base = np.linspace(0, 1, count, endpoint=False)

    def beam():
        u = (base + flow.value) % 1.0
        x = X0 + (X1 - 0.05 - X0) * u
        return np.column_stack([x, deflection(x, bend.value), np.zeros_like(x)])

    dots = GlowDots(beam, cfg.ELECTRON, radius=0.045, reach=2.6, alpha=lambda: on.value)
    dots.bias = 5
    spot = Ball(lambda: np.array([X1 - 0.02, deflection(np.array([X1]), bend.value)[0], 0.0]), 0.1, cfg.GREEN, layers=10)
    spot_glow = Halo(spot, cfg.GREEN, reach=5.0, peak=0.45)
    spot.presence = spot_glow.presence = 0.0
    stage.add_body(glass, cathode, *plates, screen, dots, spot_glow, spot)
    drive(stage, flow, 0.35)
    show(scene, stage, 1.2)
    play_in(scene, t, 1, *stage.turn(yaw=-0.4), run_time=3.5)

    # --- 1. Thomson's beam bends -------------------------------------------------------------------------
    beat(scene, t, 1)
    thomson = portrait("thomson", "J. J. Thomson", pm.HISTORY["thomson"], height=3.0).move_to(LEFT * 5.6 + UP * 1.2)
    scene.play(FadeIn(thomson, shift=RIGHT * 0.2), stage.glide((1.6, -0.3, 0.0)), stage.zoom_to(1.15), run_time=1.2)
    scene.play(on.to(stage, 1.0), stage.fade(spot, 1.0), stage.fade(spot_glow, 1.0), run_time=1.4)
    scene.wait(2.6)
    scene.play(FadeOut(thomson), stage.glide((0.0, -0.2, 0.0)), stage.zoom_to(1.35), run_time=1.2)
    play_in(scene, t, 2, bend.to(stage, 1.0, rate_func=smooth), *stage.turn(yaw=-0.2, pitch=0.24), run_time=4.0)
    play_in(scene, t, 2, *stage.turn(yaw=-0.05), run_time=4.0)

    # --- 2. Tiny charged particles -------------------------------------------------------------------------
    beat(scene, t, 2)
    big = Knob(0.045)

    def grow(_m, dt):
        dots.radius = big.value
    stage.add_updater(grow)
    scene.play(stage.zoom_to(1.62), stage.glide((0.0, -0.35, 0.0)), big.to(stage, 0.075), run_time=3.0)
    note = psi_note("an electron: about 1/1836 of a proton's mass")
    play_in(scene, t, 3, FadeIn(note, shift=UP * 0.1), run_time=0.8)
    play_in(scene, t, 3, *stage.turn(yaw=0.1), run_time=8.0)

    # --- 3. The electron ----------------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, stage, 0.8, FadeOut(note))
    solo = Stage((0.0, 0.3, 0.0), zoom=1.0, yaw=0.0, pitch=0.2, sway=0.05)
    one = Ball((0.0, 0.0, 0.0), 0.7, cfg.ELECTRON, layers=20)
    solo.add_body(Halo(one, cfg.ELECTRON, reach=4.5, peak=0.4), one)
    name = tracked("the electron", 40, cfg.ELECTRON).move_to(DOWN * 2.4)
    show(scene, solo, 1.0)
    play_in(scene, t, 4, FadeIn(name, shift=UP * 0.1), solo.zoom_to(1.15), run_time=4.0)

    # --- 4. Every wire is packed with them ------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, solo, 0.7, FadeOut(name))
    wire = Stage((0.0, 0.0, 0.0), zoom=1.2, yaw=-0.55, pitch=0.3, sway=0.03)
    swarm = WireSwarm(wire, radius=1.2, length=9.0, count=115, seed=4, jiggle=0.16, dot_radius=0.06)
    swarm.run(1.0)
    show(scene, wire, 1.0)
    finish(scene, t, wire, drift=0.5)
