"""Scene 06 — Knob one: brightness. The photocell in violet light. The brightness
doubles after a countdown: twice as many electrons cross, and the current climbs
a straight line through zero. Then two lanes, faint light and bright light: many
more electrons in the second, but the leaders of both cross the finish together.
"""

from manim_scenes.photo_props import *

SIDE = 4.75
LOW, HIGH = 0.45, 0.90
V0 = pm.TUBE.v0


class Scene06KnobBrightness(Scene):
    def construct(self) -> None:
        play_scene(self)


def lane(y: float, count: int, u: float, x0: float = -5.6, x1: float = 4.8) -> VGroup:
    """``count`` electrons released together; the fastest reaches x1 at u = 1. Speeds follow √K."""
    q = pm.TUBE.energies(count) / V0
    q = q / q.max()
    rng = np.random.default_rng(cfg.SEED + count)
    pts = np.column_stack([x0 + (x1 - x0) * np.sqrt(q) * u, y + rng.uniform(-0.62, 0.62, count), np.zeros(count)])
    lead = int(np.argmax(q))
    pts[lead, 1] = y
    rest = np.delete(pts, lead, axis=0)
    return VGroup(glowing_dots(rest, cfg.ELECTRON, 0.075, 0.75), dots(pts[lead:lead + 1], cfg.KINETIC, 0.42, 0.16), dots(pts[lead:lead + 1], cfg.KINETIC, 0.16))


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "06", "Knob one: brightness", x=4.0)
    cell = Photocell(scene, at=(-2.9, 0.85, 0), zoom=1.12, bright=LOW)
    cell.clock.t = 4.0
    stage = cell.stage
    circuit = cell.circuit(2.8)
    beads, meter = ghost(scene, circuit.beads, circuit.meter)
    scene.add(circuit.wire)
    scene.bring_to_front(beads, meter)
    show(scene, stage, 0.8, FadeIn(circuit.wire), beads.fade_to(1.0), meter.fade_to(1.0))

    # --- 0. what will change? -------------------------------------------------------------------------------------------------
    knob = ghost(scene, dial("brightness", cell.bright, cfg.WHITE, [SIDE, 2.5, 0]))
    cue(scene, t, 3.8)                   # after the heading has gone
    scene.play(knob.fade_to(1.0), run_time=0.6)
    choice = VGroup(txt("how many?", cfg.FONT["body"], cfg.CURRENT), txt("or how fast?", cfg.FONT["body"], cfg.KINETIC)).arrange(DOWN, buff=0.35).move_to([SIDE, 0.9, 0])
    cue(scene, t, beat_time(scene, 1) - 8.2)
    scene.play(FadeIn(choice[0]), run_time=0.6)
    cue(scene, t, beat_time(scene, 1) - 6.3)
    scene.play(FadeIn(choice[1]), run_time=0.6)
    cue(scene, t, beat_time(scene, 1) - 3.3)
    countdown(scene, [SIDE, -1.1, 0], 3)

    # --- 1. how many -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(cell.bright.to(stage, HIGH), FadeOut(choice[1]), run_time=1.2)
    twice = txt("twice as many", cfg.FONT["section"], cfg.CURRENT).move_to([SIDE, 0.9, 0])
    scene.play(FadeOut(choice[0]), run_time=0.3)
    scene.play(FadeIn(twice, shift=UP * 0.1), run_time=0.6)

    # --- 2. a straight line ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(twice), run_time=0.3)
    axes = plot_axes((0, 1.12), (0, 1.12), x_length=4.0, y_length=3.0, at=[SIDE - 0.1, -0.75, 0], x_label="", y_label="")
    x_name = txt("brightness", cfg.FONT["tiny"], cfg.WHITE).next_to(axes.x_axis, DOWN, buff=0.2)
    y_name = txt("current", cfg.FONT["tiny"], cfg.CURRENT).next_to(axes.y_axis.get_end(), RIGHT, buff=0.25)
    top = pm.TUBE.current(0, 1.0)
    scene.play(FadeIn(axes), FadeIn(x_name), FadeIn(y_name), run_time=0.6)
    line = curve_on(axes, lambda b: pm.TUBE.current(0, b) / top, 0, 1.0, cfg.CURRENT, 6, samples=20)
    mark = ghost(scene, lambda: glow_dot(axes.c2p(cell.bright(), cell.current() / top), cfg.CURRENT, 0.13))
    scene.play(mark.fade_to(1.0), run_time=0.3)
    scene.play(cell.bright.to(stage, 0.08), run_time=1.1)
    play_in(scene, t, 3, cell.bright.to(stage, 1.0, rate_func=linear), Create(line, rate_func=linear), run_time=2.2)

    # --- 3. how fast ----------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    mark.clear_updaters()
    clear(scene, cell.clock.motor, run_time=0.5)
    u = Knob(0.0)
    names = VGroup(txt("faint light", cfg.FONT["body"], cfg.UV).move_to([-4.6, 3.35, 0]), txt("bright light", cfg.FONT["body"], cfg.UV).move_to([-4.6, 0.15, 0]))
    lines = VGroup(*[Line([x, 2.9, 0], [x, 1.1, 0], stroke_color=c, stroke_width=w) for x, c, w in ((-5.6, cfg.CAESIUM, 12), (4.8, cfg.WHITE, 4))],
                   *[Line([x, -0.4, 0], [x, -2.6, 0], stroke_color=c, stroke_width=w) for x, c, w in ((-5.6, cfg.CAESIUM, 12), (4.8, cfg.WHITE, 4))])
    race = ghost(scene, lambda: VGroup(lane(2.0, 7, u()), lane(-1.5, 28, u())))
    scene.play(FadeIn(names), FadeIn(lines), race.fade_to(1.0), run_time=0.6)
    scene.play(u.to(race, 1.0, rate_func=linear), run_time=4.0)
    same = txt("the fastest: same speed", cfg.FONT["body"], cfg.KINETIC).move_to([0.6, 0.35, 0])
    link = dashed_path([4.8, 2.0, 0], [4.8, -1.5, 0], cfg.KINETIC, 5, 0.9)
    play_in(scene, t, 4, FadeIn(same), FadeIn(link), run_time=0.7)

    # --- 4. broken ----------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    card = promise(1, PROMISES[0]).move_to([0, -3.15, 0])
    scene.play(FadeIn(card), run_time=0.6)
    cut = strike(card.label)
    scene.play(Create(cut), card.back.animate.set_stroke(cfg.RED), run_time=0.7)
    finish(scene, t, fill=lambda s: [u.to(race, 0.0, rate_func=there_and_back)] if s > 1.5 else [])
