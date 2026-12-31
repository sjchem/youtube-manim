"""Scene 04 — Try it with a torch. A dark 3D wall and a torch whose beam is a real
cone (half-angle 24°). Straight on, the lit patch is a circle with a gold
edge. The torch leans back and the edge stretches into a cyan ellipse. When
the beam's top edge runs parallel to the wall the patch never closes: a green
parabola. A little further, and the edge is one branch of a magenta hyperbola.
A lampshade beside a wall ends the scene, with the two hyperbolas its light
leaves above and below.
"""

from manim_scenes.conic_props import *

W = pm.TORCH
SIDE = 5.0
LIGHT = "#FFD873"


class Scene04Torch(Scene):
    def construct(self) -> None:
        play_scene(self)


def edge_colour(lean: float) -> str:
    """The colour of the kind of patch: gold, cyan, green at parallel, magenta beyond."""
    e = np.sin(lean * DEG) / np.sin((90 - W.half) * DEG)
    return hue(float(e))


class Patch(Body):
    """The lit part of the wall and its bright edge (only where it is a real edge, not the wall's border)."""

    def __init__(self, lean) -> None:
        super().__init__()
        self.lean, self.bias = lean, -40.0
        self.area = VMobject(stroke_width=0, fill_color=LIGHT)
        self.glow, self.core = VMobject(stroke_width=22, fill_opacity=0), VMobject(stroke_width=7.5, fill_opacity=0)
        self.mob = VGroup(self.area, self.glow, self.core)

    def place(self, stage, R, visibility) -> None:
        self.depth_key = 0.0
        lean = self.lean()
        poly = W.patch(lean)
        xyz = np.column_stack([poly, np.zeros(len(poly))])
        screen = stage.project(xyz, R)[0]
        self.area.set_points_as_corners([*screen, screen[0]])
        self.area.set_fill(opacity=0.62 * visibility)
        color = edge_colour(lean)
        for mob, op in ((self.glow, 0.2), (self.core, 1.0)):
            mob.clear_points()
            for piece in pm.clip_curve(W.edge(lean), W.wall):
                p = stage.project(np.column_stack([piece, np.zeros(len(piece))]), R)[0]
                mob.start_new_path(p[0])
                mob.add_points_as_corners(p[1:])
            mob.set_stroke(color, opacity=op * visibility)


def beam_faces(stage, lean) -> list[Body]:
    """The beam as a few faint rays from the lamp to the edge of the patch."""
    def end(k: int) -> np.ndarray:
        v = W.edge_rays(lean(), 25)[k]
        far = 7.0 if v[2] > -0.02 else min(W.reach / -v[2], 7.0)
        y1 = W.wall[3]
        q = W.lamp + v * far
        if q[1] > y1 and v[1] > 1e-9:
            q = W.lamp + v * (y1 - W.y) / v[1]
        return q
    return [on_top(Segment(W.lamp, lambda k=k: end(k), LIGHT, 2.4, 0.4), 5) for k in range(24)]


def lampshade_view() -> VGroup:
    """A lampshade by a wall: its light leaves the shade in two cones; the wall cuts them parallel to their axis."""
    at = np.array([-0.2, -0.3, 0])
    H = pm.Hyperbola(0.95, 1.15)
    out = VGroup()
    for s in (1, -1):
        br = H.branch(1, 1.75, 90)
        pts = np.array([at + [y, s * x, 0] for x, y in br])
        out.add(Polygon(*pts, stroke_width=0, fill_color=LIGHT, fill_opacity=0.55), glow_path([pts], cfg.HYPE))
    shade = Polygon(at + [-0.75, 0.62, 0], at + [0.75, 0.62, 0], at + [1.0, -0.62, 0], at + [-1.0, -0.62, 0], stroke_color="#E8D2A6", stroke_width=3, fill_color="#C9A66B", fill_opacity=1)
    pole = Line(at + [0, -0.62, 0], at + [0, -3.2, 0], stroke_color="#8FA6B8", stroke_width=9)
    return VGroup(out[0], out[1], pole, out[2], out[3], shade)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "04", "Try it with a torch")
    lean = Knob(W.leans[0])
    stage = Stage(at=[-2.3, -0.6, 0], zoom=1.12, yaw=0.62, pitch=0.13, distance=22, sway=0.04)
    x0, x1, y0, y1 = W.wall
    wall = Grid((0, 0, 0), (1, 0, 0), (0, 1, 0), (x0, x1), (y0, y1), step=0.9, major=0, color="#33597A", width=1.6, opacity=0.55, fill="#0C2C48", fill_opacity=0.9)
    lit = hidden(Patch(lean))
    rays = beam_faces(stage, lean)
    hidden(*rays)

    def back(length: float) -> Callable[[], np.ndarray]:
        return lambda: W.lamp - W.axis(lean()) * length
    head = on_top(Rod(SimpleNamespace(where=lambda: W.lamp, radius=0.0), SimpleNamespace(where=back(0.42), radius=0.0), width=50, dark="#46586A", light="#DCE8F2"), 8)
    grip = on_top(Rod(SimpleNamespace(where=back(0.36), radius=0.0), SimpleNamespace(where=back(1.35), radius=0.0), width=30, dark="#2B3947", light="#93A8BA"), 7)
    stage.add_body(wall, lit, *rays, grip, head)
    lamp = stage.add_overlay(spot(lambda: W.lamp, LIGHT, 0.13))
    hidden(lamp)

    # --- 0. a cone of light ---------------------------------------------------------------------------------------------
    show(scene, stage, 0.9)
    cue(scene, t, 2.4)
    scene.play(stage.fade(lamp, 1.0), *[stage.fade(r, 1.0) for r in rays], run_time=0.6)
    scene.play(stage.fade(lit, 1.0), run_time=0.7)
    names = VGroup(txt("light: a cone", cfg.FONT["body"], LIGHT), txt("wall: the glass", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([SIDE + 0.1, 1.4, 0])
    play_in(scene, t, 1, FadeIn(names, lag_ratio=0.5), run_time=1.2)

    # --- 1..3. lean it ------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(names), run_time=0.3)
    label = curve_name("circle", [SIDE, 1.2, 0], cfg.FONT["section"])
    cue(scene, t, beat_time(scene, 1) + 2.0)
    scene.play(FadeIn(label), run_time=0.4)
    cue(scene, t, beat_time(scene, 1) + 4.0)
    for kind, angle, index, when, move in (("ellipse", W.leans[1], 1, 4.0, 2.4), ("parabola", W.leans[2], 2, 0.4, 3.0), ("hyperbola", W.leans[3], 3, 0.3, 2.2)):
        cue(scene, t, beat_time(scene, index) + when)
        scene.play(FadeOut(label), run_time=0.3)
        scene.play(lean.to(stage, angle), run_time=move)
        label = curve_name(kind, [SIDE, 1.2, 0], cfg.FONT["section"])
        if kind == "parabola":
            top = [on_top(Segment(W.lamp, lambda: W.lamp + np.array([0, 3.9, 0]), cfg.PERIWINKLE, 7, 1.0), 9)]
            stage.add_body(hidden(top[0]))
            hint = VGroup(txt("top edge", cfg.FONT["small"], cfg.PERIWINKLE), txt("parallel to the wall", cfg.FONT["small"], cfg.PERIWINKLE)).arrange(DOWN, buff=0.12).move_to([SIDE, -0.2, 0])
            scene.play(stage.fade(top[0], 1.0), FadeIn(hint), run_time=0.6)
            cue(scene, t, beat_time(scene, 3) - 3.6)
            scene.play(FadeIn(label), run_time=0.5)
            cue(scene, t, beat_time(scene, 3) - 0.6)
            play_in(scene, t, 3, stage.fade(top[0], 0.0), FadeOut(hint), run_time=0.4)
        else:
            scene.play(FadeIn(label), run_time=0.5)

    # --- 4. a lampshade -------------------------------------------------------------------------------------------------------
    cue(scene, t, beat_time(scene, 3) + 4.6)
    hide(scene, stage, 0.6, FadeOut(label))
    lamp_ = lampshade_view().shift(LEFT * 1.6)
    scene.play(FadeIn(lamp_[2]), FadeIn(lamp_[5]), run_time=0.5)
    scene.play(FadeIn(VGroup(lamp_[0], lamp_[3])), Create(lamp_[1].core), Create(lamp_[4].core), FadeIn(lamp_[1][0]), FadeIn(lamp_[4][0]), run_time=1.3)
    label = curve_name("hyperbola", [SIDE - 0.2, 0.6, 0], cfg.FONT["section"])
    scene.play(FadeIn(label), run_time=0.4)
    finish(scene, t, fill=lambda left: [Indicate(label, color=cfg.WHITE)])
