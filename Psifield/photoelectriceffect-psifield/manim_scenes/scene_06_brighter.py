"""Scene 06 — Brighter isn't harder. A glass tube in 3D: light falls on the first
plate, electrons fly across, and a meter counts them. The light is turned up and the
stream thickens. Then a race on two 3D tracks, a few electrons freed by faint light
and a crowd freed by bright light: the two leaders reach the finish side by side.
Back to the sea, now in a storm: many more pebbles jump, each as gently as before.
The first promise is struck out.
"""

from manim_scenes.scene_05_wave import Shore
from manim_scenes.moon_props import *

LOW, HIGH = 0.22, 1.0
V0 = pm.TUBE.v0
START, END = -5.6, 5.4


class Scene06Brighter(Scene):
    def construct(self) -> None:
        play_scene(self)


class Runners:
    """``count`` electrons released together; the fastest reaches END at u = 1. Speeds follow √K."""

    def __init__(self, count: int, z: float, u: Knob) -> None:
        q = pm.TUBE.energies(count) / V0
        self.v = np.sqrt(q / q.max())
        rng = np.random.default_rng(cfg.SEED + count)
        self.z = z + rng.uniform(-0.95, 0.95, count)
        self.lead = int(np.argmax(q))
        self.z[self.lead] = z
        self.u = u

    def points(self) -> np.ndarray:
        return np.column_stack([START + (END - START) * self.v * self.u(), np.full(len(self.v), 0.16), self.z])

    def crowd(self) -> np.ndarray:
        return np.delete(self.points(), self.lead, axis=0)

    def first(self) -> np.ndarray:
        return self.points()[self.lead][None]


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "06")
    cell = Photocell(scene, at=(0, 0.45, 0), zoom=1.34, bright=0.0)
    cell.lamp.keep_in_frame = False
    stage = cell.stage
    hidden(cell.beam, cell.photons, cell.electrons, cell.lamp, cell.lens)
    stage.yaw, stage.pitch = 0.75, 0.40

    # --- 0. the tube ------------------------------------------------------------------------------------------------------------
    show(scene, stage, 0.9)
    scene.play(*stage.turn(yaw=0.36, pitch=0.24), run_time=3.2)
    scene.play(*[stage.fade(b, 1.0) for b in (cell.lamp, cell.lens, cell.beam, cell.photons)], cell.bright.to(stage, LOW), run_time=0.9)
    cell.clock.t = 3.0
    cue(scene, t, 6.8)
    cell.electrons.presence = 1.0
    cue(scene, t, 8.9)
    circuit = cell.circuit(3.05)
    beads, meter = ghost(scene, circuit.beads, circuit.meter)
    scene.play(FadeIn(circuit.wire), beads.fade_to(1.0), meter.fade_to(1.0), run_time=0.9)
    scene.bring_to_front(beads, meter)

    # --- 1. Lenard turns it up -----------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    who = chip("Philipp Lenard  ·  1902", cfg.TEAL).move_to([-4.7, 3.45, 0])
    knob = ghost(scene, dial("brightness", cell.bright, cfg.WHITE, [5.7, -1.0, 0], 2.6))
    scene.play(FadeIn(who), knob.fade_to(1.0), run_time=0.7)
    ask = txt("harder?", cfg.FONT["section"], cfg.WAVE).move_to([5.7, 2.9, 0])
    cue(scene, t, beat_time(scene, 1) + 5.6)
    scene.play(FadeIn(ask, scale=1.15), run_time=0.6)
    play_in(scene, t, 2, ask.animate(rate_func=wiggle).rotate(0.05), run_time=2.0)

    # --- 2. more, not faster -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    more = txt("more", cfg.FONT["section"], cfg.ELECTRON).move_to([5.7, 2.9, 0])
    scene.play(cell.bright.to(stage, HIGH), FadeOut(ask, rate_func=early(0.3)), FadeIn(more, rate_func=late(0.5)), run_time=1.6)
    cue(scene, t, beat_time(scene, 2) + 3.4)
    same = txt("not faster", cfg.FONT["body"], cfg.KINETIC).move_to([5.7, 2.1, 0])
    play_in(scene, t, 3, FadeIn(same), *stage.turn(yaw=0.24), run_time=1.6)

    # --- 3. the race ---------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    for b in (knob,):
        b.clear_updaters()
    clear(scene, run_time=0.5)
    clock = Clock(scene)
    u = Knob(0.0)
    track = Stage(at=[0, -0.45, 0], zoom=1.08, yaw=0.34, pitch=0.62, distance=22)
    lanes = {"faint light": (-1.75, 7, 0.35), "bright light": (1.75, 60, 1.0)}
    violet = rgb_hex(pm.VIOLET.nm)
    for name, (z, count, power) in lanes.items():
        track.add_body(Block((0, -0.12, z), (12.4, 0.16, 2.6), "#22344A", edge="#4B6785")).bias = BACK
        track.add_body(Block((START - 0.35, 0.45, z), (0.24, 1.1, 2.3), cfg.CAESIUM)).bias = -2
        track.add_body(Beam((START + 0.9, 2.5, z), (START - 0.2, 0.4, z), violet, r1=0.8, normal=(1, 0, 0), strength=0.05 + 0.24 * power))
        for x in (-3, 0, 3):
            track.add_body(Segment((x, 0, z - 1.2), (x, 0, z + 1.2), cfg.MUTED, width=2, opacity=0.4)).bias = BACK / 2
        run = Runners(count, z, u)
        track.add_body(GlowDots(run.crowd, radius=0.085))
        track.add_body(GlowDots(run.first, cfg.KINETIC, radius=0.19))
        track.add_body(Curve(lambda run=run: np.array([run.first()[0] - [min(1.6, 11 * u()), 0, 0], run.first()[0]]) if u() > 0.02 else np.zeros((0, 3)), cfg.KINETIC, width=5, bias=TOP - 1))
    for k in range(12):                                          # a chequered finish line across both tracks
        z = -3.05 + 0.555 * k
        if abs(z) > 0.45:
            track.add_body(Block((END, -0.02, z), (0.26, 0.05, 0.5), cfg.WHITE if k % 2 else "#33475F")).bias = BACK / 2
    for body in track.bodies:
        body.keep_in_frame = False
    show(scene, track, 0.7)
    tags = [chip(name, cfg.UV) for name in lanes]
    tags[0].move_to([-5.3, 3.45, 0])
    tags[1].move_to([-5.3, -3.35, 0])
    cue(scene, t, beat_time(scene, 3) + 2.0)
    scene.play(FadeIn(tags[0]), run_time=0.5)
    cue(scene, t, beat_time(scene, 3) + 3.4)
    scene.play(FadeIn(tags[1]), run_time=0.5)
    scene.play(u.to(track, 1.0, rate_func=linear), *track.turn(yaw=0.10, pitch=0.56, rate_func=linear), run_time=5.2)
    flash = ghost(scene, lambda: VGroup(*[halo(0.8, cfg.KINETIC, 6, 0.2).move_to(track.screen_point((END, 0.16, z))) for z, *_ in lanes.values()]))
    flash.alpha = 1.0
    tie = result_label("the fastest finish together", cfg.KINETIC).move_to([1.2, 3.35, 0])
    play_in(scene, t, 4, FadeIn(tie), flash.fade_to(0.25), run_time=0.9)

    # --- 4. a storm that throws gently -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, clock.motor, run_time=0.5)
    sea_ = Shore(clock, zoom=1.38, yaw=-0.25, pitch=0.34, hops=40)
    sea_.thrown.value = 4
    show(scene, sea_.stage, 0.6)
    scene.play(sea_.storm.to(sea_.stage, 1.0), sea_.thrown.to(sea_.stage, 40), clock.to(1.35), *sea_.stage.turn(yaw=0.0), run_time=3.6)
    card = promise(1, PROMISES[0]).move_to([0, 3.35, 0])
    cue(scene, t, beat_time(scene, 4) + 6.6)
    scene.play(FadeIn(card, shift=DOWN * 0.15), run_time=0.6)
    cue(scene, t, beat_time(scene, 4) + 8.9)
    scene.play(Create(strike(card.label)), card.back.animate.set_stroke(cfg.RED), run_time=0.6)
    finish(scene, t, sea_.stage, drift=0.15)
