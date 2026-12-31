"""Scene 35 — particles are ripples in fields. A recap strip: a ball, a wave,
a band. Then a 3D field sheet fills the stage, a mesh of lines that gently
breathes. A single localised ripple (a wave packet) runs across it: a
particle as a quantized excitation. Two sheets, one above the other: the
electron field (blue) and the electromagnetic field (gold), each carrying
its own ripple — an electron and a photon. Three identical ripples cross the
electron sheet: every electron is an excitation of the same field. Paul
Dirac's portrait closes the scene.
"""

from manim_scenes.common import *

NX, NZ = 34, 13
SPAN_X, SPAN_Z = 6.4, 2.6


class Scene35QuantumFields(Scene):
    def construct(self) -> None:
        play_scene(self)


def field_sheet(stage: Stage, y0: float, color: str, height: Callable[[np.ndarray, np.ndarray], np.ndarray]) -> list[Curve]:
    """A mesh of lines over x in [-SPAN_X, SPAN_X], z in [-SPAN_Z, SPAN_Z] at height y0 + height(x, z)."""
    xs = np.linspace(-SPAN_X, SPAN_X, NX * 3)
    zs = np.linspace(-SPAN_Z, SPAN_Z, NZ)
    lines = []
    for z in zs:
        lines.append(Curve(lambda z=z: np.column_stack([xs, y0 + height(xs, np.full_like(xs, z)), np.full_like(xs, z)]), color,
                           width=2.2, glow=False, opacity=0.75))
    zz = np.linspace(-SPAN_Z, SPAN_Z, NZ * 3)
    for x in np.linspace(-SPAN_X, SPAN_X, NX // 2):
        lines.append(Curve(lambda x=x: np.column_stack([np.full_like(zz, x), y0 + height(np.full_like(zz, x), zz), zz]), color,
                           width=1.6, glow=False, opacity=0.45))
    stage.add_body(*lines)
    return lines


def packet(x: np.ndarray, z: np.ndarray, centre: float, amp: float, k: float = 3.2, width: float = 0.9) -> np.ndarray:
    d = x - centre
    return amp * np.exp(-(d * d + z * z) / (2 * width ** 2)) * np.cos(k * d)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "35", "Particles are ripples in fields")
    strip = VGroup(VGroup(bead(ORIGIN, cfg.ELECTRON, 0.35), txt("tiny balls", cfg.FONT["small"], cfg.MUTED)).arrange(DOWN, buff=0.3),
                   VGroup(wave_curve(lambda x: 0.35 * np.sin(4 * x), -0.9, 0.9, cfg.QUANTUM, width=5),
                          txt("wavefunctions", cfg.FONT["small"], cfg.QUANTUM)).arrange(DOWN, buff=0.3),
                   VGroup(band_box(-0.5, 0.5, -0.7, 0.7, fill=0.5), txt("bands, collective states", cfg.FONT["small"], cfg.STATE))
                   .arrange(DOWN, buff=0.3))
    arrows = VGroup(eq(r"\to", cfg.FONT["title"], cfg.MUTED), eq(r"\to", cfg.FONT["title"], cfg.MUTED))
    row = VGroup(strip[0], arrows[0], strip[1], arrows[1], strip[2]).arrange(RIGHT, buff=0.8).move_to(UP * 0.2)
    scene.play(FadeIn(strip[0]), run_time=0.6)
    scene.play(FadeIn(arrows[0]), FadeIn(strip[1]), run_time=0.8)
    scene.play(FadeIn(arrows[1]), FadeIn(strip[2]), run_time=0.8)
    strike_ball = strike(strip[0])
    scene.play(Create(strike_ball), run_time=0.5)

    # --- 2. Fields fill all of space ------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.5)
    clock, centre, amp = Knob(0.0), Knob(-5.0), Knob(0.0)
    stage = Stage((0.0, -0.6, 0.0), zoom=1.0, yaw=-0.35, pitch=0.45, sway=0.03)
    breathe = lambda x, z: 0.06 * np.sin(1.3 * x + 1.7 * clock.value) * np.cos(1.1 * z - 1.1 * clock.value)  # noqa: E731
    sheet = field_sheet(stage, 0.0, cfg.QUANTUM, lambda x, z: breathe(x, z) + packet(x, z, centre.value, amp.value))
    drive(stage, clock, 1.0)
    show(scene, stage, 1.0)
    fill = caption("fields fill all of space", cfg.QUANTUM)
    scene.play(FadeIn(fill), *stage.turn(yaw=-0.2), run_time=1.6)

    # --- 3. A ripple: a particle ------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(amp.to(stage, 0.9), run_time=0.6)
    scene.play(centre.to(stage, 4.5, rate_func=linear), run_time=3.6)
    ripple = caption("a particle: a quantized ripple in a field", cfg.WHITE)
    scene.play(fade_through(fill, ripple), run_time=0.6)

    # --- 4. Two fields: an electron and a photon -----------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, stage, 0.5, FadeOut(ripple))
    clock2, e_c, p_c = Knob(0.0), Knob(-5.0), Knob(5.0)
    two = Stage((0.0, -0.4, 0.0), zoom=0.85, yaw=-0.35, pitch=0.42, sway=0.03)
    soft = lambda x, z: 0.05 * np.sin(1.3 * x + 1.7 * clock2.value) * np.cos(1.1 * z)  # noqa: E731
    field_sheet(two, -1.4, cfg.ELECTRON, lambda x, z: soft(x, z) + packet(x, z, e_c.value, 0.8))
    field_sheet(two, 1.6, cfg.GOLD, lambda x, z: soft(x, z) + packet(x, z, p_c.value, 0.8, k=5.0, width=0.7))
    drive(two, clock2, 1.0)
    tags = VGroup(txt("electromagnetic field", cfg.FONT["small"], cfg.GOLD).move_to(UP * 3.1 + LEFT * 4.3),
                  txt("electron field", cfg.FONT["small"], cfg.ELECTRON).move_to(DOWN * 2.4 + LEFT * 5.4))
    show(scene, two, 0.8, FadeIn(tags))
    scene.play(e_c.to(two, 2.0, rate_func=linear), p_c.to(two, -2.0, rate_func=linear), run_time=2.4)
    names = VGroup(txt("electron", cfg.FONT["body"], cfg.ELECTRON), txt("photon", cfg.FONT["body"], cfg.GOLD)).arrange(RIGHT, buff=4.0)
    names.move_to(DOWN * 3.5 + RIGHT * 1.2)
    scene.play(FadeIn(names), run_time=0.6)

    # --- 5. Every electron: the same field ---------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, two, 0.5, FadeOut(names), FadeOut(tags))
    clock3, shift = Knob(0.0), Knob(0.0)
    many = Stage((0.0, -0.6, 0.0), zoom=1.0, yaw=-0.3, pitch=0.45, sway=0.03)
    field_sheet(many, 0.0, cfg.ELECTRON,
                lambda x, z: 0.05 * np.sin(1.3 * x + 1.7 * clock3.value) + sum(packet(x, z - dz, c + shift.value, 0.7)
                                                                               for c, dz in ((-4.0, -1.2), (0.0, 1.2), (4.0, 0.0))))
    drive(many, clock3, 1.0)
    drive(many, shift, 0.5)
    show(scene, many, 0.8)
    same = caption("one electron field · identical electrons", cfg.ELECTRON)
    identical = chip("exactly identical", cfg.VALID, cfg.FONT["body"]).move_to(UP * 3.1)
    scene.play(FadeIn(same), FadeIn(identical), run_time=0.8)

    # --- 6. Dirac --------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, many, 0.5, FadeOut(same), FadeOut(identical))
    dirac = portrait("dirac", "Paul Dirac", "late 1920s", height=3.8).move_to(LEFT * 4.0 + UP * 0.1)
    unify = VGroup(chip("quantum mechanics", cfg.QUANTUM, cfg.FONT["body"]), eq("+", cfg.FONT["section"], cfg.WHITE),
                   chip("special relativity", cfg.GOLD, cfg.FONT["body"])).arrange(DOWN, buff=0.3).move_to(RIGHT * 2.8 + UP * 0.6)
    for_e = txt("for the electron", cfg.FONT["body"], cfg.ELECTRON).next_to(unify, DOWN, buff=0.45)
    scene.play(FadeIn(dirac, shift=RIGHT * 0.2), run_time=0.8)
    scene.play(FadeIn(unify), FadeIn(for_e), run_time=1.0)
    finish(scene, t, fill=lambda s: [for_e.animate.scale(1.05)])
