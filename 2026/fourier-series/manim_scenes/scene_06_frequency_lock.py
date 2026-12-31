"""Scene 06 — The frequency lock. The three clocks of the opening sound
(``CHORD.clocks``) turn tip to tail and their tip draws its looping white
path. A teal viewfinder ring surrounds them and a teal dial sets the camera's
speed in turns per cycle; from then on the chain is drawn as the turning
camera sees it (``ClockChain(camera=…)``) while the room's dashed axes wheel
backwards. The camera speed follows the dial continuously. At 1 the indigo
clock freezes (green glow); before the dial moves to 2 the viewer predicts
under a countdown; at 2 nothing freezes (red "none of them": no clock turns
twice per cycle); at 3 the gold clock freezes, at 5 the coral one
(``CHORD.locks``). "the frequency lock" names it: don't chase a motion — move
with it.
"""

from manim_scenes.lesson_flow import *

C = pm.CHORD
P = Plane([-2.9, -0.3, 0], 1.9)
RING_R = 3.15
DIAL = np.array([4.5, 1.5, 0.0])
STATUS = np.array([4.5, -1.6, 0.0])
PERIOD = 3.0                         # video seconds per cycle
T0 = 0.06


class Scene06FrequencyLock(Scene):
    def construct(self) -> None:
        play_scene(self)


class Motor(VMobject):
    """Time (cycles) and the camera's turned angle, both advanced by dt; the
    camera speed follows the dial, so every change of speed is continuous."""

    def __init__(self, dial: Dial) -> None:
        super().__init__()
        self.t, self.cam, self.dial, self.running = T0, 0.0, dial, False
        self.camera_on = False
        self.add_updater(lambda m, dt: m.step(dt))

    def step(self, dt: float) -> None:
        if not self.running:
            return
        dc = dt / PERIOD
        self.t += dc
        if self.camera_on:
            self.cam += TAU * self.dial.value * dc


def frozen_index(m: float) -> int | None:
    for k, n in enumerate(C.harmonics):
        if abs(n - m) < 0.02:
            return k
    return None


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "06", "The frequency lock")
    dial = Dial(DIAL, top=max(C.locks), radius=1.2, label="camera speed")
    motor = Motor(dial)
    scene.add(motor)

    # --- 0. the three clocks and their looping path -------------------------------------------------------------------
    chain_ = ClockChain(P, C.clocks, lambda: motor.t, camera=lambda: motor.cam, arm_width=0.085)
    chain_.alpha = 0.0
    chain_.refresh()
    path = Trail(P, lambda ts: pm.tip(C.clocks, ts), lambda: motor.t, cfg.SUM, start=T0, width=4, per_cycle=700)
    scene.add(path, chain_)
    scene.play(chain_.fade_to(1.0), run_time=0.8)
    motor.running = True
    scene.wait(2.0)
    hidden_word = VGroup(txt("the hidden motion", cfg.FONT["body"], cfg.SUM),
                         txt("behind our sound", cfg.FONT["body"], cfg.MUTED)).arrange(DOWN, buff=0.2).move_to([4.3, 0.2, 0])
    scene.play(FadeIn(hidden_word, shift=UP * 0.1), run_time=0.7)
    beat(scene, t, 1)

    # --- 1. a camera that turns at a speed we choose ------------------------------------------------------------------
    view = CameraRing(P.centre, RING_R)
    walls = world_compass(P, (RING_R - 0.2) / P.unit, lambda: motor.cam)
    scene.play(FadeOut(path), FadeOut(hidden_word), run_time=0.6)
    freeze(path)
    scene.remove(path)
    scene.play(FadeIn(view, scale=1.05), FadeIn(walls), FadeIn(dial, shift=LEFT * 0.2), run_time=1.0)
    motor.camera_on = True
    scene.bring_to_front(chain_)
    pick = txt("we choose its speed", cfg.FONT["small"], cfg.CAMERA).move_to(STATUS)
    play_in(scene, t, 2, FadeIn(pick), run_time=0.6)

    # --- glow on whichever clock is frozen ----------------------------------------------------------------------------
    def frozen_glow():
        k = frozen_index(dial.value)
        if k is None:
            return VGroup()
        joints = chain_.joints()
        color = cfg.harmonic_color(C.harmonics[k])
        ring = Circle(radius=float(C.sizes[k]) * P.unit, stroke_color=color, stroke_width=7).move_to(P.p(joints[k]))
        arm = Line(P.p(joints[k]), P.p(joints[k + 1]), stroke_color=cfg.GREEN, stroke_width=22, stroke_opacity=0.35)
        return VGroup(ring.set_stroke(opacity=0.9), ring.copy().set_stroke(color, width=20, opacity=0.18), arm)

    glow = live(VGroup(), frozen_glow)
    scene.add(glow)
    scene.bring_to_front(chain_)

    def status_for(m: int) -> VGroup:
        k = frozen_index(m)
        if k is None:
            return VGroup(txt("none of them", cfg.FONT["section"], cfg.MISS),
                          txt(f"no clock turns {fx(m)}× per cycle", cfg.FONT["small"], cfg.MUTED)) \
                .arrange(DOWN, buff=0.25).move_to(STATUS)
        n = C.harmonics[k]
        return VGroup(txt(f"the {fx(n)}× clock", cfg.FONT["body"], cfg.harmonic_color(n)),
                      result_label("freezes", cfg.GREEN, cfg.FONT["section"])).arrange(DOWN, buff=0.2).move_to(STATUS)

    # --- 2. camera at 1 -----------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    m1 = C.locks[0]
    scene.play(dial.turn_to(m1), FadeOut(pick), run_time=1.2)
    status = status_for(m1)
    scene.play(FadeIn(status, shift=UP * 0.1), run_time=0.6)
    beat(scene, t, 3)

    # --- 3. predict: which clock at 2? --------------------------------------------------------------------------------
    m2 = C.locks[1]
    ask = VGroup(txt(f"at {fx(m2)}:", cfg.FONT["body"], cfg.CAMERA), txt("which clock freezes?", cfg.FONT["body"], cfg.GOLD)) \
        .arrange(DOWN, buff=0.2).move_to(STATUS)
    scene.play(FadeOut(status), run_time=0.4)
    scene.play(FadeIn(ask, shift=UP * 0.1), run_time=0.6)
    scene.wait(1.6)
    countdown(scene, STATUS + DOWN * 1.5, 3)
    beat(scene, t, 4)

    # --- 4. none of them ----------------------------------------------------------------------------------------------
    scene.play(FadeOut(ask), dial.turn_to(m2), run_time=1.1)
    status = status_for(m2)
    play_in(scene, t, 5, FadeIn(status, shift=UP * 0.1), run_time=0.7)

    # --- 5. three, then five ------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    for m in C.locks[2:]:
        scene.play(FadeOut(status), dial.turn_to(m), run_time=1.3)
        status = status_for(m)
        scene.play(FadeIn(status, shift=UP * 0.1), run_time=0.6)
        scene.wait(2.6)
    beat(scene, t, 6)

    # --- 6. name it ---------------------------------------------------------------------------------------------------
    name = result_label("the frequency lock", cfg.CAMERA, cfg.FONT["section"])
    motto = VGroup(txt("don't chase it:", cfg.FONT["small"], cfg.MUTED), txt("move with it", cfg.FONT["body"], cfg.GOLD)) \
        .arrange(DOWN, buff=0.2)
    VGroup(name, motto).arrange(DOWN, buff=0.35).move_to(STATUS + DOWN * 0.75)
    scene.play(FadeOut(status), run_time=0.4)
    scene.play(FadeIn(name, shift=UP * 0.1), run_time=0.7)
    scene.play(FadeIn(motto, shift=UP * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda left: [motto[1].animate(rate_func=there_and_back).scale(1.08)])
