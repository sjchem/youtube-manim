"""Scene 01 — Too early. Which beam will free an electron? The same 3D photocell
gets a bright red beam, then a much fainter violet one. Only the violet beam
frees an electron, and the meter responds when it reaches the collector. A
close-up of the metal compares the half-year wave estimate with prompt emission.
"""

from manim_scenes.photo_props import *

RED = rgb_hex(pm.RED.nm)
VIOLET = rgb_hex(pm.VIOLET.nm)
FAINT = 0.075
METER_AT = np.array([4.75, -0.08, 0])
METER_RADIUS = 1.16
STEP = 0.52
HOME = np.array([STEP, 0.36, 0.0])
FLY = mu.unit([0.62, 1.0, 0.25])


class Scene01TooEarly(Scene):
    def construct(self) -> None:
        play_scene(self)


def light_test(scene: Scene, t: float) -> None:
    """Let viewers predict the result, then run both beams through one photocell."""
    cell = Photocell(scene, at=(-2.55, 0.42, 0), zoom=1.34, nm=pm.RED.nm, bright=0.0)
    stage = cell.stage
    stage.yaw, stage.pitch = 0.76, 0.45
    hidden(cell.beam, cell.photons, cell.electrons)
    # Anchor both beams to the same lamp and metal. The violet spot is visibly
    # smaller, and its lower irradiance only drives a small meter deflection.
    red = stage.add_body(Beam(cell.SOURCE, cell.hit, RED, r0=0.16, r1=0.82, normal=RIGHT,
                              strength=0.28))
    violet = stage.add_body(Beam(cell.SOURCE, cell.hit, VIOLET, r0=0.07, r1=0.30, normal=RIGHT,
                                 strength=0.16))
    red_spot = stage.add_body(Disc(cell.hit + RIGHT * 0.025, 0.78, RED, normal=RIGHT, opacity=0.58, soft=True))
    violet_spot = stage.add_body(Disc(cell.hit + RIGHT * 0.025, 0.28, VIOLET, normal=RIGHT, opacity=0.58, soft=True))
    hidden(red, violet, red_spot, violet_spot)

    # Follow one representative electron. Its endpoints are the inner faces
    # of the two plates; the meter waits for it to reach the collector.
    crossing, reading = Knob(0.0), Knob(0.0)
    start_point = cell.hit + np.array([0, 0.12, 0.10])
    finish_point = start_point + RIGHT * 2 * cell.GAP

    def position(progress: float) -> np.ndarray:
        return start_point + (finish_point - start_point) * progress

    electron = stage.add_body(GlowDots(lambda: position(crossing())[None], radius=0.13))
    trail = stage.add_body(Curve(lambda: np.array([position(max(0.0, crossing() - 0.26)), position(crossing())]),
                                 cfg.ELECTRON, width=3.6))
    hidden(electron, trail)

    show(scene, stage, 0.85)
    scene.play(*stage.turn(yaw=0.31, pitch=0.24), run_time=2.25)
    red_label = txt("bright red", cfg.FONT["section"], "#FF777B").move_to([4.75, 2.8, 0])
    violet_label = txt("faint violet", cfg.FONT["section"], cfg.UV).move_to([4.75, 2.0, 0])

    # The circuit is put in after the camera settles so the leads stay on
    # their projected terminals throughout the comparison.
    a, a2, _, _, b2, b = cell.wire_path()
    jack_left = METER_AT + LEFT * METER_RADIUS
    jack_right = METER_AT + RIGHT * METER_RADIUS
    left_lead = np.array([a, a2, [3.15, a2[1], 0], [3.15, jack_left[1], 0], jack_left])
    right_lead = np.array([jack_right, [6.95, jack_right[1], 0], [6.95, -3.0, 0],
                           [b2[0], -3.0, 0], b2, b])
    wire = VGroup(*[polyline(path, color, width) for path in (left_lead, right_lead)
                    for color, width in ((mu.shade(cfg.MUTED, 0.48), 9), (cfg.MUTED, 3.6))])
    meter = ghost(scene, lambda: meter_face(reading(), METER_AT, radius=METER_RADIUS))
    meter_name = txt("current", cfg.FONT["small"], cfg.CURRENT).move_to([4.75, -1.60, 0])
    scene.play(FadeIn(wire), meter.fade_to(1.0), FadeIn(meter_name), FadeIn(red_label), run_time=0.65)
    cue(scene, t, 5.85)
    scene.play(FadeIn(violet_label), run_time=0.45)

    # Bright red on the same caesium plate. The needle stays at zero.
    beat(scene, t, 1)
    scene.play(FadeOut(violet_label), stage.fade(red, 1.0), stage.fade(red_spot, 1.0),
               cell.bright.to(stage, 1.0), run_time=0.65)
    empty = txt("no current", cfg.FONT["body"], cfg.WHITE).move_to([4.75, -2.35, 0])
    cue(scene, t, beat_time(scene, 1) + 2.7)
    scene.play(FadeIn(empty), run_time=0.45)

    # Switch in the dark so the spectrum does not sweep through other colours.
    beat(scene, t, 2)
    scene.play(FadeOut(red_label), FadeOut(empty), stage.fade(red, 0.0),
               stage.fade(red_spot, 0.0), cell.bright.to(stage, 0.0), run_time=0.5)
    cell.nm.value = pm.VIOLET.nm
    violet_label.move_to(red_label)
    cue(scene, t, beat_time(scene, 2) + 1.4)
    scene.play(FadeIn(violet_label), run_time=0.5)
    cue(scene, t, beat_time(scene, 2) + 2.45)
    scene.play(stage.fade(violet, 1.0, rate_func=early(0.18)),
               stage.fade(violet_spot, 1.0, rate_func=early(0.18)),
               cell.bright.to(stage, FAINT, rate_func=early(0.18)),
               stage.fade(electron, 1.0, rate_func=early(0.22)),
               stage.fade(trail, 1.0, rate_func=early(0.45)),
               crossing.to(stage, 1.0, rate_func=linear), run_time=1.4)
    present = txt("current flows", cfg.FONT["body"], cfg.ELECTRON).move_to(empty)
    # This fixed-scale readout follows the same current model as the later experiment.
    level = cell.current() / 0.13
    scene.play(stage.fade(electron, 0.0), stage.fade(trail, 0.0),
               reading.to(meter, level), FadeIn(present), run_time=0.6)


def stopwatch_replay(scene: Scene, t: float) -> None:
    """Move from the meter to an enlarged view of the same emission event."""
    stage = Stage(at=[-3.0, -1.2, 0], zoom=1.15, yaw=0.66, pitch=0.51, distance=20, sway=0.045)
    lit, shared, gone = Knob(1.0), Knob(0.0), Knob(0.0)

    def lighting():
        return VIOLET, 0.24 * lit() + 0.62 * shared(), (0, 0, 0), 2.0 + 7.0 * shared()

    stage.add_body(Atoms(slab(9, 3, 9, STEP), cfg.CAESIUM, 0.25, light=lighting))
    stage.add_body(Beam((-2.4, 4.0, 0.6), (0, 0.2, 0), VIOLET, r1=1.65,
                        strength=lambda: 0.13 * lit()))
    path = lambda: HOME + FLY * 4.4 * gone()
    electron = stage.add_body(GlowDots(lambda: path()[None], radius=0.13))
    trail = stage.add_body(Curve(lambda: np.array([HOME + FLY * 4.4 * max(gone() - 0.45, 0), path()]),
                                 cfg.ELECTRON, width=4, bias=TOP - 1))
    hidden(trail)

    turns, days, observed = Knob(0.0), Knob(0.0), Knob(0.0)
    clock = ghost(scene, stopwatch([4.7, 1.5, 0], 1.6, turns, lambda: mu.mix(cfg.WAVE, cfg.ELECTRON, observed())))
    counter = ghost(scene, live_number(days, "days", [4.6, -0.95, 0], color=cfg.WHITE, size=62))
    model = txt("simple wave estimate", cfg.FONT["small"], cfg.WAVE).move_to([4.6, -1.85, 0])
    half = result_label("about half a year", cfg.WAVE).move_to([4.6, -2.65, 0])

    show(scene, stage, 0.85)
    scene.play(*stage.turn(yaw=0.45, pitch=0.42), stage.zoom_to(1.22),
               clock.fade_to(1.0), counter.fade_to(1.0), FadeIn(model), run_time=1.5)
    cue(scene, t, beat_time(scene, 3) + 4.0)
    scene.play(turns.to(clock, 9.0), days.to(counter, pm.WAIT.days),
               shared.to(stage, 1.0), run_time=4.0)
    scene.play(FadeIn(half), run_time=0.65)

    beat(scene, t, 4)
    scene.play(FadeOut(half), FadeOut(model), turns.to(clock, 0.0), days.to(counter, 0.0),
               shared.to(stage, 0.0), lit.to(stage, 0.0), run_time=1.15)
    measured = txt("observed emission", cfg.FONT["small"], cfg.ELECTRON).move_to(model)
    cue(scene, t, beat_time(scene, 4) + 1.8)
    flash = Circle(radius=0.12, stroke_color=cfg.WHITE, stroke_width=5).move_to(stage.screen_point(HOME))
    trail.presence = 1.0
    scene.play(lit.to(stage, 1.0, rate_func=early(0.2)), gone.to(stage, 1.0, rate_func=rush_from),
               observed.to(clock, 1.0, rate_func=early(0.35)), FadeIn(measured, rate_func=early(0.35)),
               flash.animate(rate_func=early(0.5)).scale(8).set_stroke(opacity=0), run_time=1.5)
    scene.remove(flash)
    early_label = result_label("half a year too early", cfg.GOLD).move_to(half)
    cue(scene, t, beat_time(scene, 4) + 4.8)
    scene.play(FadeIn(early_label, shift=UP * 0.12), run_time=0.7)

    beat(scene, t, 5)
    scene.play(FadeOut(early_label), FadeOut(measured), counter.fade_to(0.0), run_time=0.5)
    why = VGroup(txt("Why didn't it", cfg.FONT["section"], cfg.WHITE),
                 txt("have to wait?", cfg.FONT["section"], cfg.WHITE))
    why.arrange(DOWN, buff=0.15).move_to([4.6, -1.7, 0])
    scene.play(FadeIn(why, shift=UP * 0.10), *stage.turn(yaw=0.34, pitch=0.37), run_time=1.4)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "01")
    light_test(scene, t)

    beat(scene, t, 3)
    clear(scene, run_time=0.45)
    stopwatch_replay(scene, t)

    beat(scene, t, 6)
    clear(scene, run_time=0.6)
    card = title_card("The Photoelectric Effect", cfg.VIDEO_SUBTITLE).move_to(UP * 0.3)
    series = txt(f"{cfg.CHANNEL}  ·  {cfg.SERIES_LABEL}", cfg.FONT["label"], cfg.MUTED).next_to(card, DOWN, buff=0.7)
    scene.play(FadeIn(card, scale=0.96), run_time=1.0)
    scene.play(FadeIn(series), run_time=0.6)
    finish(scene, t, fill=lambda seconds: [card.animate(rate_func=linear).scale(1.03)])
