"""Scene 07 — The wrong colour. Red light on the metal: nothing. A hundred times
brighter, a red glare fills the tube: still nothing. A violet lamp, almost too faint
to see, sets electrons free at once. Then the whole rainbow is laid out as a floor of
light, and the camera flies along it: silence on the red side, a sharp border in the
yellow, and beyond it electrons leap, higher and higher toward violet. The second
promise is struck out over a blazing red strip and a whisper of violet.
"""

from manim_scenes.moon_props import *
from manim_scenes.stage3d import _polys_as_points

RED, VIO, R = pm.RED, pm.VIOLET, pm.RAINBOW
LONG, DEEP = 13.0, 2.1                 # length of the floor, half its depth


class Scene07Colour(Scene):
    def construct(self) -> None:
        play_scene(self)


class Floor(Body):
    """The rainbow floor with a curtain of light behind it. ``power(u)`` (0..1) is the brightness
    of the strip at u; u = 0 is deep red, u = 1 violet."""

    N = 72

    def __init__(self, power) -> None:
        super().__init__()
        self.power, self.bias = power, BACK
        self.u = (np.arange(self.N) + 0.5) / self.N
        self.rgb = np.array([_unit(rgb_hex(nm)) for nm in R.nm(self.u)])
        make = lambda w=0.0: [VMobject(stroke_width=w) for _ in range(self.N)]
        self.tops, self.fronts, self.glow = make(), make(), [make() for _ in range(3)]
        self.mob = VGroup(*[m for layer in self.glow for m in layer], *self.fronts, *self.tops)
        x = (np.arange(self.N + 1) / self.N - 0.5) * LONG
        a, b = x[:-1], x[1:] + 0.012
        quad = lambda p, q: np.stack([np.stack([a, 0 * a + p[0], 0 * a + p[1]], -1), np.stack([b, 0 * b + p[0], 0 * b + p[1]], -1),
                                      np.stack([b, 0 * b + q[0], 0 * b + q[1]], -1), np.stack([a, 0 * a + q[0], 0 * a + q[1]], -1)], axis=1)
        self.shapes = [quad((0, -DEEP), (0, DEEP)), quad((-0.22, DEEP), (0, DEEP)), *[quad((0, -DEEP), (h, -DEEP)) for h in (3.4, 2.2, 1.1)]]

    def place(self, stage, R_, visibility) -> None:
        self.depth_key = 0.0
        p = np.clip(self.power(self.u), 0, 1)
        flat = [stage.project(s.reshape(-1, 3), R_)[0].reshape(-1, 4, 3) for s in self.shapes]
        for k in range(self.N):
            for m, quads, shade, alpha in ((self.tops[k], flat[0], 0.10 + 0.78 * p[k], 1.0), (self.fronts[k], flat[1], 0.06 + 0.40 * p[k], 1.0),
                                           *[(self.glow[j][k], flat[2 + j], 1.0, 0.085 * p[k]) for j in range(3)]):
                m.points = _polys_as_points([quads[k]])
                m.fill_rgbas = np.array([[*(self.rgb[k] * shade), alpha * visibility]])


def _unit(colour: str) -> np.ndarray:
    return np.array(mu._hex_to_rgb(colour))


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "07")

    # --- 0. red ---------------------------------------------------------------------------------------------------------------------
    cell = Photocell(scene, at=(0, 0.45, 0), zoom=1.34, nm=RED.nm, bright=0.16)
    cell.lamp.keep_in_frame = False
    cell.clock.t = 4.0
    stage = cell.stage
    circuit = cell.circuit(3.05)
    glare = ghost(scene, lambda: halo(0.5 + 3.6 * cell.extra_light, rgb_hex(RED.nm), 12, 0.045 * min(cell.extra_light + 0.2, 1.4)).move_to(stage.screen_point(cell.hit)))
    beads, meter = ghost(scene, circuit.beads, circuit.meter)
    show(scene, stage, 0.8, FadeIn(circuit.wire), beads.fade_to(1.0), meter.fade_to(1.0))
    scene.bring_to_front(beads, meter)
    red = rgb_hex(RED.nm)
    cue(scene, t, 3.7)
    none = txt("no electrons escape", cfg.FONT["small"], cfg.WHITE).move_to([4.9, 3.4, 0])
    scene.play(FadeIn(none), run_time=0.4)
    cue(scene, t, 5.0)
    times = txt("× 100", cfg.FONT["hero"], red).move_to([-5.9, 2.9, 0])
    glare.alpha = 1.0
    scene.play(cell.bright.to(stage, 1.0), set_attr(stage, cell, "extra_light", 1.3), FadeIn(times, scale=0.8), FadeOut(none), run_time=1.4)
    still = txt("still no electrons escape", cfg.FONT["small"], cfg.WHITE).move_to(none)
    cue(scene, t, 7.9)
    scene.play(FadeIn(still), *stage.turn(yaw=0.18), run_time=1.0)
    play_in(scene, t, 1, set_attr(stage, cell, "extra_light", 1.6, rate_func=there_and_back), *stage.turn(yaw=0.26), run_time=2.8)

    # --- 1. a whisper of violet ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(cell.bright.to(stage, 0.0), set_attr(stage, cell, "extra_light", 0.0), FadeOut(times), FadeOut(still), run_time=0.9)
    cue(scene, t, beat_time(scene, 1) + 2.1)
    cell.nm.value = VIO.nm
    faint = chip("very faint violet", cfg.UV).move_to([-5.3, 3.2, 0])
    scene.play(cell.bright.to(stage, 0.16), FadeIn(faint), run_time=0.8)
    go = txt("electrons escape", cfg.FONT["body"], cfg.ELECTRON).move_to(none)
    cue(scene, t, beat_time(scene, 1) + 6.4)
    play_in(scene, t, 2, FadeIn(go, scale=1.15), *stage.turn(yaw=0.40), run_time=2.0)

    # --- 2. a floor of colours ----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    glare.clear_updaters()
    clear(scene, run_time=0.5)
    clock = Clock(scene)
    clock.t = 0.0
    sweep, jump, focus = Knob(0.0), Knob(0.0), Knob(0.0)

    def power(u: np.ndarray) -> np.ndarray:
        lit = np.clip((sweep() * 1.25 - u) / 0.12, 0, 1)
        lone = 1.25 * np.exp(-((u - 0.10) / 0.07) ** 2) + 0.42 * np.exp(-((u - 0.95) / 0.045) ** 2)
        return lit * ((1 - focus()) * 0.92 + focus() * lone)
    floor = Stage(at=[0.35, -1.65, 0], zoom=0.88, yaw=0.48, pitch=0.30, distance=27)
    floor.add_body(Floor(power))
    x_of = lambda u: (np.asarray(u) - 0.5) * LONG
    border_x = float(x_of(R.border))
    wall = floor.add_body(Face([[border_x, 0, -DEEP], [border_x, 0, DEEP], [border_x, 2.6, DEEP], [border_x, 2.6, -DEEP]], cfg.PRICE, 0.14, 1.0))
    wall.bias = -4
    hidden(wall)

    def leaping(lo: float, hi: float) -> Callable[[], np.ndarray]:
        def at() -> np.ndarray:
            if jump() < 0.02:
                return np.zeros((0, 3))
            u, depth, y = R.leaps(clock())
            on = (u >= lo) & (u < hi) & (u < R.border + 1.02 * (1 - R.border) * jump())
            if focus() > 0.5:
                on &= u > 0.90
            return np.column_stack([x_of(u), y + 0.06, depth * DEEP * 0.94])[on]
        return at
    floor.add_body(GlowDots(leaping(0, 1.01), radius=0.075))
    show(scene, floor, 0.4)
    scene.play(sweep.to(floor, 1.0, rate_func=linear), run_time=2.6)
    cue(scene, t, beat_time(scene, 2) + 5.0)
    quiet = txt("no electrons escape", cfg.FONT["body"], cfg.WHITE).move_to([-4.25, 2.95, 0])
    scene.play(FadeIn(quiet), run_time=0.5)
    cue(scene, t, beat_time(scene, 2) + 6.6)
    scene.play(floor.fade(wall, 1.0), floor.glide([0, -1.75, 0]), *floor.turn(yaw=0.30), FadeOut(quiet, rate_func=early(0.4)), run_time=1.6)
    clock.t = 5.0
    scene.play(jump.to(floor, 1.0, rate_func=linear), run_time=3.0)
    scene.play(*floor.turn(yaw=-0.30, pitch=0.24), run_time=3.2, rate_func=smooth)
    note_ = psi_note(f"caesium's cutoff: {fx(pm.CAESIUM.edge)} nm (yellow)").move_to([0, 3.5, 0])
    play_in(scene, t, 3, FadeIn(note_), run_time=0.6)

    # --- 3. a blinding red loses ----------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(focus.to(floor, 1.0), FadeOut(note_), floor.fade(wall, 0.0), *floor.turn(yaw=0.0, pitch=0.30), run_time=2.0)
    a = txt("bright red", cfg.FONT["body"], red).move_to([-4.8, 2.4, 0])
    b = txt("faint violet", cfg.FONT["body"], cfg.UV).move_to([4.8, 2.4, 0])
    scene.play(FadeIn(a), FadeIn(b), run_time=0.6)
    card = promise(2, PROMISES[1], width=5.6).move_to([0, 3.4, 0])
    cue(scene, t, beat_time(scene, 3) + 5.8)
    scene.play(FadeIn(card, shift=DOWN * 0.15), run_time=0.6)
    scene.play(Create(strike(card.label)), card.back.animate.set_stroke(cfg.RED), run_time=0.6)
    finish(scene, t, floor, drift=0.12)
