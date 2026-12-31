"""Scene 15 — Ripples in quantum fields. Two wide wireframe sheets float in
the dark, stacked: the electron field (blue, below) and the electromagnetic
field (purple, above). A bump travels across the lower sheet (an electron);
a wave rolls across the upper one (light). The wave breaks into gold lumps,
photons, beside E = hf. Two bumps on the electron sheet push apart while a
ripple passes between them through the upper sheet (Ψ note: QED's precision).
Finally a wire glows with a steady current: the gold dots that would be "a
stream of photons" are struck out; the energy sits in the field around it.
"""

from manim_scenes.common import *
from manim_scenes.electric_props import *


class Scene15Quantum(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "15")

    # --- 0. The deepest level ----------------------------------------------------------------------------------
    stage = Stage((0.0, 0.0, 0.0), zoom=1.05, yaw=-0.35, pitch=0.42, sway=0.03, distance=45)
    clock = Knob(0.0)
    drive(stage, clock, 1.0)
    walk = Knob(-4.5)
    pair_gap = Knob(0.0)
    light = Knob(0.0)
    electron_bumps = Knob(1.0)

    def bumps():
        if pair_gap.value > 0:
            return [(-pair_gap.value, 0.0, 0.55), (pair_gap.value, 0.0, 0.55)]
        return [(walk.value, 0.0, 0.6 * electron_bumps.value)]

    lower = Mesh(field_sheet_grid(lambda: clock.value, y0=-1.3, bumps=bumps), cfg.ELECTRON, width=1.6, opacity=0.7)
    upper = Mesh(field_sheet_grid(lambda: clock.value, y0=1.3, wave=lambda: light.value), cfg.E_FIELD, width=1.6,
                 opacity=0.7)
    lower.presence = upper.presence = 0.0
    stage.add_body(lower, upper)
    scene.add(stage)
    play_in(scene, t, 1, stage.fade(lower, 1.0), stage.fade(upper, 1.0), *stage.turn(yaw=-0.25), run_time=4.0)

    # --- 1. Electron = ripple in the electron field; light = ripple in the EM field ----------------------------------
    beat(scene, t, 1)
    names = [tracked("electron field", 30, cfg.ELECTRON, spacing=1800).move_to(LEFT * 4.8 + DOWN * 3.2),
             tracked("electromagnetic field", 30, cfg.E_FIELD, spacing=1800).move_to(LEFT * 4.2 + UP * 3.3)]
    scene.play(FadeIn(names[0]), walk.to(stage, -1.5), run_time=2.5)
    scene.play(FadeIn(names[1]), light.to(stage, 1.0), walk.to(stage, 1.5), run_time=3.0)
    play_in(scene, t, 2, walk.to(stage, 4.0), *stage.turn(yaw=0.1, pitch=0.36), run_time=6.0)

    # --- 2. Photons: lumps of light, E = hf ---------------------------------------------------------------------------
    beat(scene, t, 2)
    hop = Knob(0.0)
    drive(stage, hop, 1.0)
    lumps = GlowDots(lambda: np.array([[((hop.value * 2.2 + 4 * k) % 12) - 6, 1.75, 0.6 * (k - 1)] for k in range(3)]),
                     cfg.ENERGY, radius=0.14, reach=3.0)
    lumps.presence = 0.0
    lumps.bias = 10
    stage.add_body(lumps)
    law = eq_chip(r"E = h f", cfg.WHITE, cfg.FONT["section"]).move_to(DOWN * 3.1 + RIGHT * 3.6)
    scene.play(FadeOut(names[0]), light.to(stage, 0.35), stage.fade(lumps, 1.0), electron_bumps.to(stage, 0.0),
               run_time=1.5)
    play_in(scene, t, 3, FadeIn(law, shift=UP * 0.1), *stage.turn(yaw=0.3), run_time=6.0)

    # --- 3. QED: precisely tested --------------------------------------------------------------------------------------
    beat(scene, t, 3)
    note = psi_note("QED: the electron's magnetism, right to 1 part in a billion")
    scene.play(FadeOut(law), stage.fade(lumps, 0.0), light.to(stage, 0.0), run_time=0.6)
    scene.play(FadeIn(note, shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 4, *stage.turn(yaw=0.0, pitch=0.5), run_time=9.0)

    # --- 4. One electron pushes another through the field ----------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(note), electron_bumps.to(stage, 1.0), walk.to(stage, 0.0), run_time=0.8)
    pair_gap.value = 0.6
    scene.play(pair_gap.to(stage, 3.0, rate_func=rate_functions.ease_out_cubic), light.to(stage, 0.6, rate_func=there_and_back),
               run_time=3.5)
    play_in(scene, t, 5, *stage.turn(yaw=-0.2), run_time=3.0)

    # --- 5. A current is not a stream of photons -----------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, stage, 0.7, FadeOut(names[1]))
    wire = VGroup(Line(LEFT * 6.4, RIGHT * 6.4, stroke_color=cfg.COPPER, stroke_width=30),
                  Line(LEFT * 6.4, RIGHT * 6.4, stroke_color=mu.mix(cfg.COPPER, cfg.WHITE, 0.4), stroke_width=9))
    aura = VGroup(*[RoundedRectangle(width=13.4 + 0.5 * k, height=0.6 + 0.6 * k, corner_radius=0.3 + 0.3 * k,
                                     stroke_width=0, fill_color=cfg.ENERGY, fill_opacity=0.05) for k in range(5)])
    photons = VGroup(*[glow_dot([x, 0, 0], cfg.ENERGY, 0.12) for x in np.linspace(-5.5, 5.5, 8)])
    scene.play(FadeIn(wire), FadeIn(photons), run_time=0.8)
    cross = cross_mark(0.9).move_to(UP * 1.6)
    scene.play(photons.animate.set_opacity(0.25), Create(cross), run_time=0.8)
    scene.play(FadeIn(aura), FadeOut(photons), run_time=1.5)
    field_tag = chip("energy in the field around it", cfg.ENERGY).move_to(DOWN * 2.4)
    scene.play(FadeIn(field_tag, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda s: [aura.animate(rate_func=there_and_back).scale(1.06)])
