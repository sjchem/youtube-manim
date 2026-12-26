"""Scene 22 — One cone, four curves. Two pins and one loose string. Pulled tight,
the pencil walks round while a two-colour bar shows the two distances changing
and their total staying 6: an ellipse. Then a steel-grey double cone turns in 3D,
cut by a glass plane, with the back of each cut visible through the cone.
Level: a filled circular section (gold). Tilted 28°: an ellipse (cyan,
like the pencil's).
Along the cone's own side, about 58°: a parabola (green). At 80° it cuts both
halves: a hyperbola (magenta). The cut is computed, and its true shape is drawn
flat on the right all the time. Last, the four curves stand in a row: Part 2.
"""

from manim_scenes.lesson_flow import *
from manim_scenes.stage3d import Body, Stage, _segments_as_points

N, C = pm.PINS, pm.CONE
E = Plane([-3.0, 0.1, 0], 1.1, (-3.6, 3.6), (-3, 3), grid=False, names=False)
SIDE = 4.7
STEEL = "#5F7D98"           # the cone stays grey, so the four cuts carry the colour
HUES = {"circle": cfg.GOLD, "ellipse": cfg.CYAN, "parabola": cfg.GREEN, "hyperbola": cfg.SPECIAL}


class Scene22Cone(Scene):
    def construct(self) -> None:
        play_scene(self)


def slack_string(slack: float) -> VMobject:
    """The loose string between the pins, hanging as a shallow curve; slack 0 is about to be pulled tight."""
    a, b = E.p(-N.half_gap, 0), E.p(N.half_gap, 0)
    x = np.linspace(-1, 1, 40)
    pts = np.column_stack([(a[0] + b[0]) / 2 + x * (b[0] - a[0]) / 2, a[1] - slack * (1 - x ** 2), 0 * x])
    return polyline(pts, cfg.WHITE, 5)


def string_loop(angle: float, start: float) -> VGroup:
    tip = N.point(angle)
    f1, f2 = (-N.half_gap, 0), (N.half_gap, 0)
    out = VGroup()
    if angle - start > 0.01:
        s = np.linspace(start, min(angle, start + TAU), 120)
        pts = np.array([E.p(N.point(v)) for v in s])
        out.add(polyline(pts, HUES["ellipse"], 18, 0.14), polyline(pts, HUES["ellipse"], 6.5))
    return out.add(E.seg(f1, tip, cfg.ORANGE, 5), E.seg(f2, tip, cfg.ROSE, 5), push_pin(E.p(f1)), push_pin(E.p(f2)), pencil(1.0).shift(E.p(tip)))


def total_bar(angle: float) -> VGroup:
    """Distance + distance as one bar: the join moves, the length never changes."""
    d1, d2 = N.lengths(angle)
    left, full, y = SIDE - 2.4, 4.8, 0.6
    cut = left + full * d1 / N.total
    return VGroup(Rectangle(width=max(cut - left, 0.01), height=0.5, stroke_width=0, fill_color=cfg.ORANGE, fill_opacity=0.95).move_to([(left + cut) / 2, y, 0]),
                  Rectangle(width=max(left + full - cut, 0.01), height=0.5, stroke_width=0, fill_color=cfg.ROSE, fill_opacity=0.95).move_to([(cut + left + full) / 2, y, 0]),
                  Rectangle(width=full, height=0.5, stroke_color=cfg.GOLD, stroke_width=5).move_to([SIDE, y, 0]))


def cone_grid(rows: int = 15, cols: int = 33) -> np.ndarray:
    y, a = np.meshgrid(np.linspace(-C.height, C.height, rows), np.linspace(0, TAU, cols), indexing="ij")
    r = C.k * np.abs(y)
    return np.stack([r * np.cos(a), y, r * np.sin(a)], axis=-1)


def sheet_reach(tilt: float) -> tuple[float, float]:
    """How far the glass plane is drawn up and down its own slope."""
    k = tilt / C.hyperbola_tilt
    return -2.1 - 2.0 * k, 2.75 - 1.05 * k


class ConeSection(Body):
    """Project a glass slice between the far and near surfaces of the cone."""

    keep_in_frame = True

    def __init__(self, tilt, glass, reveal, color) -> None:
        super().__init__()
        self.tilt, self.glass, self.reveal, self.color = tilt, glass, reveal, color
        grid = cone_grid()
        rows = np.stack((grid[:, :-1], grid[:, 1:]), axis=2).reshape(-1, 2, 3)
        cols = np.stack((grid[:-1, :], grid[1:, :]), axis=2).reshape(-1, 2, 3)
        self.wire = np.concatenate((rows, cols))
        self.back = VMobject(stroke_color=STEEL, stroke_width=1.6)
        self.plane = VMobject(stroke_color=cfg.MUTED, stroke_width=1.8, fill_color=cfg.MUTED)
        self.inside = VMobject(stroke_width=0)
        self.trace_back = VMobject(stroke_width=4.5)
        self.front = VMobject(stroke_color="#8DAAC2", stroke_width=2.3)
        self.trace_front = VMobject(stroke_width=7)
        self.mob = VGroup(self.back, self.plane, self.inside, self.trace_back, self.front, self.trace_front)

    @staticmethod
    def split(wire, stage, rotation, eye, back, front) -> None:
        mid = wire.mean(axis=1)
        # The gradient of x² + z² − k²y² points outward on both halves.
        normal = mid * np.array([1.0, -C.k ** 2, 1.0])
        near = np.einsum("ij,ij->i", normal, eye - mid) >= 0
        screen = stage.project(wire.reshape(-1, 3), rotation)[0].reshape(-1, 2, 3)
        back.points = _segments_as_points(screen[~near].reshape(-1, 3))
        front.points = _segments_as_points(screen[near].reshape(-1, 3))

    def place(self, stage, rotation, visibility) -> None:
        eye = np.array([0.0, 0.0, stage.distance]) @ rotation
        self.split(self.wire, stage, rotation, eye, self.back, self.front)
        self.back.set_stroke(opacity=0.35 * visibility)
        self.front.set_stroke(opacity=0.75 * visibility)

        tilt = self.tilt()
        lo, hi = sheet_reach(tilt)
        corners = np.array([(lo, -1.9), (hi, -1.9), (hi, 1.9), (lo, 1.9), (lo, -1.9)])
        self.plane.set_points_as_corners(stage.project(C.in_space(corners, tilt), rotation)[0])
        glass = self.glass() * visibility
        self.plane.set_fill(opacity=0.045 * glass).set_stroke(opacity=0.46 * glass)

        trace = self.reveal() * visibility
        self.inside.clear_points()
        if trace <= 0.004:
            self.trace_back.clear_points()
            self.trace_front.clear_points()
            return
        branches = [C.in_space(uv, tilt) for uv in C.branches(tilt)]
        edges = np.concatenate([np.stack((xyz[:-1], xyz[1:]), axis=1) for xyz in branches])
        self.split(edges, stage, rotation, eye, self.trace_back, self.trace_front)
        color = self.color()
        self.trace_back.set_stroke(color=color, opacity=0.57 * trace)
        self.trace_front.set_stroke(color=color, opacity=trace)
        if len(branches) == 1 and np.linalg.norm(branches[0][0] - branches[0][-1]) < 1e-3:
            # Fill the material in a closed cut. Keep the open cuts open.
            self.inside.set_points_as_corners(stage.project(branches[0], rotation)[0])
            self.inside.close_path()
            self.inside.set_fill(color, opacity=0.22 * trace)


def flat_cut(tilt: float, color: str, at, size: float = 0.85) -> VGroup:
    """The cut seen face-on: its true shape."""
    middle = sum(sheet_reach(tilt)) / 2
    out = VGroup()
    for loop in C.branches(tilt):
        pts = np.column_stack([loop[:, 1], loop[:, 0] - middle, 0 * loop[:, 0]]) * size + np.asarray(at, dtype=float)
        out.add(polyline(pts, color, 18, 0.14), polyline(pts, color, 6.5))
    return out


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "22", "One cone, four curves")

    # --- 0. two pins, one loose string ------------------------------------------------------------------------------------------------
    pins = VGroup(push_pin(E.p(-N.half_gap, 0)), push_pin(E.p(N.half_gap, 0)))
    scene.play(LaggedStart(*[FadeIn(p, scale=2) for p in pins], lag_ratio=0.5), run_time=1.0)
    sag = Knob(0.0)
    rope = ghost(scene, lambda: slack_string(1.5 + 0.25 * np.sin(sag())))
    scene.bring_to_front(pins)
    cue(scene, t, 2.8)
    scene.play(rope.fade_to(1.0), run_time=0.5)
    play_in(scene, t, 1, sag.to(rope, 2.2 * TAU / 2, rate_func=linear), run_time=2.6)

    # --- 1. the total stays fixed ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    a0 = -PI / 2
    q = Knob(a0)
    tool = ghost(scene, lambda: string_loop(q(), a0))
    bar = ghost(scene, lambda: total_bar(q()))
    scene.play(rope.fade_to(0.0), tool.fade_to(1.0), bar.fade_to(1.0), FadeOut(pins), run_time=0.6)
    fixed = txt("total: always the same", cfg.FONT["small"], cfg.GOLD).move_to([SIDE, -0.3, 0])
    scene.play(FadeIn(fixed), run_time=0.4)
    scene.play(q.to(tool, a0 + TAU), run_time=max(time_left(scene, t, 2) - 1.0, 4.0))
    name = txt("ellipse", cfg.FONT["title"], HUES["ellipse"]).move_to([SIDE, 2.2, 0])
    play_in(scene, t, 2, FadeIn(name), run_time=0.5)

    # --- 2. inside one object ------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    stop(tool, bar, rope)
    clear(scene, run_time=0.5)
    stage = Stage(at=[-3.3, 0.0, 0], zoom=1.08, yaw=-0.55, pitch=0.46, distance=26, sway=0.06)
    tilt, glass, trace = Knob(0.0), Knob(0.0), Knob(0.0)
    current = {"name": "circle"}
    stage.add_body(ConeSection(tilt, glass, trace, lambda: HUES[current["name"]]))
    show(scene, stage, 1.2)
    one = txt("one cone", cfg.FONT["title"], cfg.WHITE).move_to([SIDE, 0.6, 0])
    cue(scene, t, beat_time(scene, 3) - 3.6)
    scene.play(FadeIn(one), *stage.turn(yaw=0.35), run_time=1.6)

    # --- 3. four slices -----------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(one), glass.to(stage, 1.0), run_time=0.4)
    flat = ghost(scene, lambda: flat_cut(tilt(), HUES[current["name"]], [SIDE, 0.6, 0]))
    label = None
    for kind, angle, when in zip(C.names, C.tilts, (0.5, 3.6, 6.6, 11.2)):
        cue(scene, t, beat_time(scene, 3) + when)
        fresh = txt(kind, cfg.FONT["title"], HUES[kind]).move_to([SIDE, -3.0, 0])
        if label is None:
            scene.play(trace.to(stage, 1.0), flat.fade_to(1.0), run_time=0.6)
        else:
            scene.play(FadeOut(label), run_time=0.25)
            current["name"] = kind
            scene.play(tilt.to(stage, angle), run_time=1.5)
        scene.play(FadeIn(fresh), run_time=0.4)
        label = fresh
    spare = time_left(scene, t, 4) - 0.2
    if spare > 0.5:
        scene.play(*stage.turn(yaw=0.25), run_time=spare)

    # --- 4. one family ----------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    stop(flat)
    hide(scene, stage, 0.5, FadeOut(flat), FadeOut(label))
    row = VGroup()
    for kind, angle, x in zip(C.names, C.tilts, (-5.7, -1.95, 1.95, 5.7)):
        shape = flat_cut(angle, HUES[kind], ORIGIN, 1.0)
        reach = max(shape.width / 2.5, shape.height / 3.4)
        shape = flat_cut(angle, HUES[kind], ORIGIN, 1.0 / reach).move_to([x, 0.7, 0])      # each at its own scale
        row.add(VGroup(shape, txt(kind, cfg.FONT["body"], HUES[kind]).move_to([x, -1.9, 0])))
    scene.play(LaggedStart(*[FadeIn(r, shift=UP * 0.12) for r in row], lag_ratio=0.3), run_time=1.6)
    two = chip("Part 2", cfg.GOLD, cfg.FONT["body"]).move_to([0, -3.1, 0])
    scene.play(FadeIn(two), run_time=0.5)
    finish(scene, t, fill=lambda rest: [LaggedStart(*[Indicate(r[1], color=cfg.WHITE) for r in row], lag_ratio=0.3)])
