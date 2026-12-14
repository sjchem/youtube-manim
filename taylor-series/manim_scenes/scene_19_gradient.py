"""Scene 19 — How AI takes a step. A small neural-network icon (three
columns of nodes) beside a blue loss bar: training means lowering the loss.
Then a projected 3D landscape of an illustrative loss L = ½(x² + κy²)
(``BOWL.loss``) as a wireframe sheet, dark everywhere except a glowing
patch around a gold ball — the fog: the optimizer only knows where it is
and the slopes there. A gold arrow points straight downhill (against the
gradient, ``BOWL.grad``) and a plain-language rule appears, boxed:
take a small step downhill. The first two, largest downhill moves unfold
slowly as the rule is introduced. Later steps ease gently into and out of
each measured position, leaving a stable, surface-following trail while
the loss bar tracks the same position. The path zigzags across the narrow
valley and creeps along it.
Last, the step rule is highlighted and two chips name the two failures, too large:
overshoot, too small: crawl.
"""

from manim_scenes.lesson_flow import *
from manim_scenes.stage3d import Ball, Curve, Mesh, Stage, Vector

Bw = pm.BOWL
X_SPAN, Y_SPAN, LIFT = 3.6, 1.8, 0.13          # landscape extent and height scale (screen units per unit of loss)
STAGE_AT = np.array([-2.5, -1.5, 0.0])
PX = 4.6
BALL_R = 0.2
DESCENT_PATH = Bw.path
LATER_STEP_SECONDS = (0.85, 0.75, 0.65, 0.55, 0.5, 0.45, 0.4, 0.35, 0.3, 0.3, 0.25, 0.25)


class Scene19Gradient(Scene):
    def construct(self) -> None:
        play_scene(self)


def w3(x: float, y: float, h: float | None = None) -> np.ndarray:
    """Setting (x, y) → stage point on the loss surface (or at height h)."""
    h = float(Bw.loss(x, y)) if h is None else h
    return np.array([-x, h * LIFT, -y * 1.15])          # mirrored: the descent runs left to right


def network() -> VGroup:
    cols = [3, 4, 2]
    nodes = [[np.array([-1.0 + 1.0 * i, 0.55 * (j - (n - 1) / 2), 0]) for j in range(n)] for i, n in enumerate(cols)]
    edges = VGroup(*[Line(a, b, stroke_color=cfg.MUTED, stroke_width=2, stroke_opacity=0.6)
                     for left, right in zip(nodes, nodes[1:]) for a in left for b in right])
    dots = VGroup(*[Dot(p, radius=0.13, color=cfg.LOSS) for col in nodes for p in col])
    return VGroup(edges, dots)


def position(k: float) -> np.ndarray:
    """The descent path, read at a fractional step k."""
    path = DESCENT_PATH
    k = float(np.clip(k, 0, len(path) - 1))
    i = min(int(k), len(path) - 2)
    return path[i] + (k - i) * (path[i + 1] - path[i])


def gentle_step(alpha: float) -> float:
    """Quintic easing: zero velocity and acceleration at each measured step."""
    a = float(np.clip(alpha, 0.0, 1.0))
    return a * a * a * (10.0 + a * (-15.0 + 6.0 * a))


def trail_points(k: float) -> np.ndarray:
    """Keep the completed trail fixed and extend just its surface-following tip."""
    k = float(np.clip(k, 0.0, len(DESCENT_PATH) - 1))
    samples = np.r_[np.arange(0.0, k, 1.0 / 24), k]
    if len(samples) < 2:
        samples = np.array([0.0, k])
    return np.array([w3(*position(u)) + np.array([0, 0.03, 0]) for u in samples])


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "19", "How AI takes a step")
    step = ValueTracker(0.0)
    loss_now = lambda: float(Bw.loss(*position(step.get_value())))
    top = float(Bw.loss(*Bw.path[0]))

    # --- 0. training lowers the loss --------------------------------------------------------------------------------------------
    net = network().scale(1.2).move_to([-3.2, 0.4, 0])
    meter = bar_meter(loss_now, top, at=[1.0, 0.4, 0], height=3.0, width=0.7, color=cfg.LOSS, label=r"\text{loss}")
    scene.play(FadeIn(net, shift=UP * 0.1), run_time=1.0)
    arrow = Arrow([-1.6, 0.4, 0], [0.3, 0.4, 0], color=cfg.MUTED, stroke_width=5, buff=0)
    scene.play(GrowArrow(arrow), FadeIn(meter), run_time=0.9)
    wrong = chip("how wrong the model is", cfg.LOSS, cfg.FONT["body"]).move_to([-1.1, -2.4, 0])
    scene.play(FadeIn(wrong, shift=UP * 0.1), run_time=0.7)
    play_in(scene, t, 1, Indicate(meter.frame, color=cfg.LOSS, scale_factor=1.03), run_time=0.8)

    # --- 1. a landscape in the fog -------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    xs, ys = np.linspace(-X_SPAN, X_SPAN, 37), np.linspace(-Y_SPAN, Y_SPAN, 19)
    grid = np.array([[w3(x, y) for x in xs] for y in ys])
    mesh_xy = np.array([[[x, y] for x in xs] for y in ys])

    def fog() -> np.ndarray:
        p = position(step.get_value())
        d2 = np.sum((mesh_xy - p) ** 2, axis=-1)
        return np.exp(-d2 / 0.9)

    stage = Stage(at=STAGE_AT, zoom=1.15, yaw=0.3, pitch=0.5, distance=30)
    sheet = Mesh(grid, "#21364A", heat=fog, hot=cfg.LOSS, bins=5, width=1.8, opacity=0.9)
    ball = Ball(lambda: w3(*position(step.get_value())) + np.array([0, BALL_R, 0]), BALL_R, cfg.GOLD)
    trail = Curve(lambda: trail_points(step.get_value()), cfg.GOLD, width=4)
    stage.add_body(sheet, trail, ball)
    trail.bias = ball.bias = 1e3
    meter.fill.clear_updaters()
    scene.play(FadeOut(VGroup(net, arrow, wrong, meter)), run_time=0.8)
    meter = bar_meter(loss_now, top, at=[6.6, -1.2, 0], height=2.6, width=0.6, color=cfg.LOSS, label=r"\text{loss}")
    show(scene, stage, 1.4, FadeIn(meter))
    dark = VGroup(txt("it only knows:", cfg.FONT["body"], cfg.WHITE),
                  txt("where it is", cfg.FONT["body"], cfg.GOLD),
                  txt("and the slopes there", cfg.FONT["body"], cfg.GOLD)).arrange(DOWN, buff=0.25)
    dark.move_to([PX - 0.9, 2.2, 0])
    scene.play(FadeIn(dark, shift=UP * 0.1), run_time=0.9)
    scene.wait(2.0)
    like = chip("like the ship in the dark", cfg.MUTED, cfg.FONT["small"]).move_to([PX - 0.9, 0.55, 0])
    play_in(scene, t, 2, FadeIn(like), *stage.turn(yaw=0.45), run_time=1.6)

    # --- 2. first-order Taylor: step downhill ----------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    downhill = lambda: -Bw.grad(position(step.get_value()))
    tip = lambda: (lambda p, d: w3(*(p + 0.55 * d / max(np.linalg.norm(d), 1e-6))) + np.array([0, 0.25, 0]))(
        position(step.get_value()), downhill())
    push = Vector(lambda: w3(*position(step.get_value())) + np.array([0, 0.25, 0]), tip, cfg.GOLD, width=0.07, tip=0.22)
    push.presence = 0.0
    stage.add_overlay(push)
    scene.play(FadeOut(VGroup(dark, like)), stage.fade(push, 1.0), run_time=0.8)
    against = txt("against the slope", cfg.FONT["body"], cfg.GOLD).move_to([PX - 0.9, 2.3, 0])
    scene.play(FadeIn(against, shift=UP * 0.1), run_time=0.7)
    rule = txt("take a small step downhill", cfg.FONT["body"], cfg.GOLD)
    fit_width(rule, 4.8)
    rule_box = boxed(rule).move_to([PX - 0.9, 1.0, 0])
    scene.play(FadeIn(rule_box, scale=1.04), run_time=1.0)
    name = txt("gradient descent", cfg.FONT["body"], cfg.RESULT).move_to([PX - 0.9, -0.15, 0])
    scene.play(FadeIn(name, shift=UP * 0.1), run_time=0.8)
    # Give the large initial drop room to be read before the repeated updates.
    # Keep every position on the original gradient-descent path and surface.
    scene.play(step.animate.set_value(1), run_time=3.0, rate_func=gentle_step)
    play_in(scene, t, 3, step.animate.set_value(2), run_time=2.0, rate_func=gentle_step)

    # --- 3. step, measure, step again ------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(against), run_time=0.4)
    for k, seconds in enumerate(LATER_STEP_SECONDS, start=3):
        scene.play(step.animate.set_value(k), run_time=seconds, rate_func=gentle_step)

    # --- 4. the learning rate ----------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(stage.fade(push, 0.0), Indicate(rule_box, color=cfg.ANCHOR, scale_factor=1.04), run_time=1.0)
    eta = txt("learning rate", cfg.FONT["body"], cfg.ANCHOR).next_to(rule_box, DOWN, buff=1.0)
    scene.play(fade_through(name, eta), run_time=0.7)
    fails = VGroup(chip("too large: overshoot", cfg.MISS, cfg.FONT["small"]),
                   chip("too small: crawl", cfg.LAYER[2], cfg.FONT["small"])).arrange(DOWN, buff=0.3)
    fails.next_to(eta, DOWN, buff=0.4)
    scene.play(FadeIn(fails[0], shift=UP * 0.1), run_time=0.6)
    scene.wait(0.6)
    scene.play(FadeIn(fails[1], shift=UP * 0.1), run_time=0.6)
    finish(scene, t, stage=stage)
