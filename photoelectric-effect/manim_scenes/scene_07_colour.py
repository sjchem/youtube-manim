"""Scene 07 — Knob two: colour. Caesium under red light of 650 nm: no electrons.
The lamp becomes a hundred times brighter, glaring red, and still none. Then the
light goes faint and its colour slides along the spectrum: orange, nothing; at
579 nm, in the yellow, the first electrons creep out; green, blue and violet
throw them out faster and faster. The border is named the threshold frequency.
"""

from manim_scenes.photo_props import *

SIDE = 4.55
CS = pm.CAESIUM


class Scene07KnobColour(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "07", "Knob two: colour", x=4.4)
    cell = Photocell(scene, at=(-3.0, 0.95, 0), zoom=1.15, nm=pm.RED.nm, bright=0.18)
    cell.clock.t = 4.0
    stage = cell.stage
    circuit = cell.circuit(2.85)
    beads, meter = ghost(scene, circuit.beads, circuit.meter)
    show(scene, stage, 0.8, FadeIn(circuit.wire), beads.fade_to(1.0), meter.fade_to(1.0))
    scene.bring_to_front(beads, meter)

    # --- 0. red, then a hundred times brighter -------------------------------------------------------------------------------------
    none = txt("no electrons", cfg.FONT["body"], cfg.WHITE).move_to([SIDE, 1.2, 0])
    cue(scene, t, 3.4)
    scene.play(FadeIn(none), run_time=0.6)
    glare = lambda: halo(0.4 + 2.4 * cell.extra_light, rgb_hex(pm.RED.nm), 7, 0.13).move_to(stage.screen_point(cell.hit))
    blaze = ghost(scene, glare)
    cue(scene, t, beat_time(scene, 1) - 7.0)
    times = txt("× 100", cfg.FONT["hero"], rgb_hex(pm.RED.nm)).move_to([SIDE, 2.5, 0])
    scene.play(cell.bright.to(stage, 1.0), set_attr(stage, cell, "extra_light", 1.3), blaze.fade_to(1.0), FadeIn(times, scale=0.8), run_time=1.4)
    scene.play(FadeOut(none), run_time=0.3)
    cue(scene, t, beat_time(scene, 1) - 3.3)
    countdown(scene, [SIDE, 0.3, 0], 3)

    # --- 1. still nothing ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    still = result_label("still nothing", cfg.RED).move_to([SIDE, 0.6, 0])
    scene.play(FadeIn(still, shift=UP * 0.1), run_time=0.6)
    scene.play(set_attr(stage, cell, "extra_light", 1.7, rate_func=there_and_back), run_time=1.6)
    cue(scene, t, beat_time(scene, 2) - 0.6)
    scene.play(FadeOut(still), FadeOut(times), run_time=0.5)

    # --- 2. faint light, moving colour -----------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scale = Spectrum([SIDE, 1.9, 0], 5.4, 0.55)
    pointer, wave = ghost(scene, lambda: scale.pointer(cell.nm()), live_number(cell.nm, "nm", [SIDE, 0.75, 0], size=54))
    scene.play(set_attr(stage, cell, "extra_light", 0.0), cell.bright.to(stage, 0.30), blaze.fade_to(0.0), FadeIn(scale.group), pointer.fade_to(1.0), wave.fade_to(1.0), run_time=1.0)
    speed = ghost(scene, lambda: _speed_bar(cell.v0 / pm.k_max(pm.VIOLET.nm)))
    cue(scene, t, beat_time(scene, 2) + 3.6)
    scene.play(cell.nm.to(stage, 605, rate_func=smooth), run_time=1.8)
    cue(scene, t, beat_time(scene, 2) + 6.6)
    scene.play(cell.nm.to(stage, 571, rate_func=linear), speed.fade_to(1.0), run_time=1.6)
    first = txt("first electrons!", cfg.FONT["body"], cfg.ELECTRON).move_to([SIDE, -2.55, 0])
    scene.play(FadeIn(first), run_time=0.5)

    # --- 3. faster and faster ------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(first), run_time=0.3)
    left = (time_left(scene, t, 4) - 0.3) / 3
    for nm in (525, 465, pm.VIOLET.nm):
        scene.play(cell.nm.to(stage, nm), run_time=left)

    # --- 4. the border ----------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    border = scale.border(CS.edge)
    edge = txt(f"{fx(CS.edge)} nm", cfg.FONT["body"], cfg.PRICE).move_to([scale.x(CS.edge), 2.98, 0])
    no = txt("none", cfg.FONT["small"], cfg.MUTED).move_to([(scale.x(scale.LONG) + scale.x(CS.edge)) / 2, 0.98, 0])
    yes = txt("electrons", cfg.FONT["small"], cfg.ELECTRON).move_to([(scale.x(CS.edge) + scale.x(scale.SHORT)) / 2, 0.98, 0])
    scene.play(wave.fade_to(0.0), speed.fade_to(0.0), pointer.fade_to(0.0), Create(border), run_time=0.7)
    scene.play(FadeIn(no), FadeIn(yes), run_time=0.6)
    cue(scene, t, beat_time(scene, 4) + 3.6)
    scene.play(FadeIn(edge), run_time=0.6)
    named = VGroup(txt("threshold frequency", cfg.FONT["body"], cfg.PRICE),
                   eq(rf"\nu_0 = {fx(CS.threshold, 2)}\times 10^{{14}}\ \text{{Hz}}", cfg.FONT["label"], cfg.WHITE)).arrange(DOWN, buff=0.3).move_to([SIDE, -0.6, 0])
    cue(scene, t, beat_time(scene, 4) + 7.2)
    scene.play(FadeIn(named, shift=UP * 0.1), run_time=0.8)

    # --- 5. broken -----------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    card = promise(2, PROMISES[1], width=5.4).move_to([SIDE, -2.6, 0])
    scene.play(FadeIn(card), run_time=0.6)
    scene.play(Create(strike(card.label)), card.back.animate.set_stroke(cfg.RED), run_time=0.7)
    # a blinding red lamp, then a faint violet one
    scene.play(cell.nm.to(stage, pm.RED.nm), cell.bright.to(stage, 1.0), set_attr(stage, cell, "extra_light", 1.0), run_time=1.6)
    play_in(scene, t, 6, cell.nm.to(stage, pm.VIOLET.nm), cell.bright.to(stage, 0.25), set_attr(stage, cell, "extra_light", 0.0), run_time=1.6)
    finish(scene, t, stage, drift=0)


def _speed_bar(level: float) -> VGroup:
    """How fast the fastest electron is (∝ √K), as a green bar."""
    left, y, full = SIDE - 2.2, -1.15, 4.4
    u = float(np.sqrt(np.clip(level, 0, 1)))
    head = txt("top speed", cfg.FONT["small"], cfg.KINETIC).move_to([SIDE, y + 0.62, 0])
    back = RoundedRectangle(width=full + 0.14, height=0.5, corner_radius=0.12, stroke_color=cfg.MUTED, stroke_width=2.5, fill_color=cfg.PANEL, fill_opacity=0.9).move_to([SIDE, y, 0])
    bar = Rectangle(width=max(full * u, 0.01), height=0.34, stroke_width=0, fill_color=cfg.KINETIC, fill_opacity=0.95)
    return VGroup(head, back, bar.move_to([left + full * u / 2, y, 0]))
