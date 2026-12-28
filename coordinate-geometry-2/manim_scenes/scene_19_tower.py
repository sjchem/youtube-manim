"""Scene 19 — A tower of straight sticks. Two rings joined by 36 upright sticks
look like a cylinder. The rings twist by 120° in opposite directions; every
stick keeps its length and stays straight, one of them glowing gold, yet a
waist appears. A magenta curve traces the outline: a hyperbola, both branches.
The same shape is then a cooling tower with a slow cloud above it.
"""

from manim_scenes.conic_props import *

W = pm.TOWER
SIDE = 4.7


class Scene19Tower(Scene):
    def construct(self) -> None:
        play_scene(self)


class Sticks(Body):
    """All the sticks of one half (near or far), as straight segments between the two rings."""

    keep_in_frame = True

    def __init__(self, twist, near: bool) -> None:
        super().__init__()
        self.twist, self.near, self.bias = twist, near, FRONT if near else BACK
        self.lines = VMobject(stroke_color="#D7E7F4" if near else cfg.STEEL_BLUE, stroke_width=5 if near else 3.5)
        self.mob = VGroup(self.lines)

    def place(self, stage, R, visibility) -> None:
        self.depth_key = 0.0
        lo, hi = W.ends(self.twist())
        depth = ((lo + hi) / 2 @ R.T)[:, 2]
        keep = (depth >= 0) == self.near
        pairs = np.stack([lo[keep], hi[keep]], axis=1).reshape(-1, 3)
        self.lines.points = _segments_as_points(stage.project(pairs, R)[0]) if len(pairs) else np.zeros((0, 3))
        self.lines.set_stroke(opacity=(0.95 if self.near else 0.5) * visibility)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "19", "A tower of straight sticks")
    twist = Knob(0.0)
    stage = Stage(at=[-2.6, -0.3, 0], zoom=1.24, yaw=0.3, pitch=0.24, distance=26, spin=0.10)
    a = np.linspace(0, TAU, 73)

    def ring(sign: float) -> Curve:
        return Curve(lambda: np.column_stack([W.radius * np.cos(a), np.full(73, sign * W.height(twist()) / 2), W.radius * np.sin(a)]), cfg.STEEL_BLUE, width=8, bias=TOP if sign > 0 else FRONT)
    stage.add_body(Sticks(twist, False), Sticks(twist, True), ring(1), ring(-1))
    one = [lambda i=i: W.ends(twist())[i][7] for i in (0, 1)]
    gold = stage.add_body(on_top(Segment(one[0], one[1], cfg.GOLD, 10, 1.0)))
    hidden(gold)

    # --- 0. upright sticks ---------------------------------------------------------------------------------------------------------
    show(scene, stage, 0.9)
    word = txt("a cylinder?", cfg.FONT["section"], cfg.WHITE).move_to([SIDE, 0.6, 0])
    cue(scene, t, 6.2)
    play_in(scene, t, 1, FadeIn(word), run_time=0.6)

    # --- 1. twist --------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    straight = txt("still straight", cfg.FONT["section"], cfg.GOLD).move_to([SIDE, 0.6, 0])
    scene.play(FadeOut(word), stage.fade(gold, 1.0), run_time=0.5)
    scene.play(FadeIn(straight, rate_func=early(0.15)), twist.to(stage, W.twist, rate_func=smooth), run_time=6.4)
    play_in(scene, t, 2, *stage.turn(pitch=0.05), run_time=1.6)

    # --- 2. the outline ------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)

    def edge(side: int) -> np.ndarray:
        """The outline, held square to the eye while the tower turns."""
        o = W.outline(twist())
        ex = stage.rotation().T @ np.array([1.0, 0.0, 0.0])
        return side * o[:, :1] * ex[None, :] + o[:, 1:] * np.array([[0.0, 1.0, 0.0]])
    outline = [Curve(lambda s=s: edge(s), cfg.HYPE, width=9, bias=TOP + 5) for s in (1, -1)]
    hidden(*outline)
    stage.add_body(*outline)
    name = curve_name("hyperbola", [SIDE, 0.6, 0])
    scene.play(FadeOut(straight), stage.fade(gold, 0.0), run_time=0.4)
    scene.play(*[stage.fade(o, 1.0) for o in outline], FadeIn(name), run_time=1.0)
    clock = Knob(0.0)
    top = lambda: stage.screen_point((0, W.height(twist()) / 2, 0))
    rng = np.random.default_rng(cfg.SEED)
    puffs = [(rng.uniform(0, 1), rng.uniform(-1.5, 1.5), rng.uniform(0.35, 0.75)) for _ in range(34)]

    def cloud() -> VGroup:
        out = VGroup()
        for start_, x, size in puffs:
            u = (start_ + 0.16 * clock()) % 1.0
            out.add(Circle(radius=size * (0.45 + 0.6 * u), stroke_width=0, fill_color="#DCE8F2", fill_opacity=0.10 * np.sin(PI * u))
                    .move_to(top() + np.array([x * (0.9 + 0.5 * u) + 0.7 * u, 0.1 + 1.0 * u, 0])))
        return out
    steam = ghost(scene, cloud)
    cue(scene, t, beat_time(scene, 2) + 4.4)
    label = txt("cooling tower", cfg.FONT["body"], cfg.WHITE).move_to([SIDE, -0.5, 0])
    scene.play(steam.fade_to(1.0), FadeIn(label), clock.to(steam, 1.0, rate_func=linear), run_time=1.0)
    finish(scene, t, fill=lambda left: [clock.to(steam, 1.0 + left, rate_func=linear)])
