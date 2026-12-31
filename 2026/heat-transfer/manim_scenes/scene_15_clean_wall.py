"""Scene 15 — Adding up the wall. One square metre of exchanger wall, drawn
edge-on (schematic widths): hot fluid, hot-side film, steel wall, cold-side
film, cold fluid, each named. Beside it a resistance bar is built segment by
segment, lengths ∝ R in m²·K/kW (from the model): hot film 1, cold film 1,
then the steel, a sliver of 0.07 ("thin metal: almost no obstacle"). On a
clean screen the bar moves up and the sum lands: R_total ≈ 2.07 m²·K/kW, so
U = 1/R_total ≈ 484 W/(m²·K), boxed. Then 1/U = ΣR (boxed) above the wall
again, with the temperature staircase from 80 °C to 20 °C drawn through it
(the model's interface temperatures): the drop in each film is labelled
(29 K each) and the steel's is tiny (1.9 K); "almost all of the drop is in the
films". A solid-walled hollow tube turns from nearly end-on to an angled
view. Leaders identify the inside and outside surfaces. For the same tube
length, the outside surface has more area.
"""

from manim_scenes.lesson_flow import *

C = hm.CLEAN
UNIT_TXT = r"\mathrm{m^2\,K/kW}"
BAR_Y = 0.2


class Scene15CleanWall(Scene):
    def construct(self) -> None:
        play_scene(self)


class HollowTube(Body):
    """Opaque curved walls and annular ends around an open bore."""

    def __init__(self) -> None:
        super().__init__()
        self.half_length = 1.48
        self.outer_radius, self.inner_radius = 1.49, 1.08
        angles = np.linspace(0, TAU, 49)
        radial = np.column_stack((np.zeros_like(angles), np.cos(angles), np.sin(angles)))
        self.normals = radial[:-1] + radial[1:]
        self.normals /= np.linalg.norm(self.normals, axis=1, keepdims=True)
        ends = np.array([-self.half_length * RIGHT, self.half_length * RIGHT])
        radii = np.array([self.outer_radius, self.inner_radius])
        self.rings = ends[None, :, None, :] + radii[:, None, None, None] * radial
        self.walls = [[VMobject(stroke_width=0.7) for _ in self.normals] for _ in range(2)]
        self.ends = [VMobject(stroke_color="#C5D6E4", stroke_width=2.2) for _ in range(2)]
        self.colors = np.array([ManimColor("#6C8BA9").to_rgb(), ManimColor("#4EB6DB").to_rgb()])
        self.light = mu.unit([-0.5, 0.8, 0.56])
        self.keep_in_frame = True

    def place(self, stage: Stage, R: np.ndarray, visibility: float) -> None:
        projected = stage.project(self.rings.reshape(-1, 3), R)[0].reshape(self.rings.shape)
        eye = stage.distance * R[2]
        facing = self.normals @ eye
        surfaces = []
        # Draw the bore first so the opaque outer wall can cover its far edge.
        for side in (1, 0):
            faces, rings = self.walls[side], projected[side]
            outside = side == 0
            normals = self.normals if outside else -self.normals
            visible = facing > self.outer_radius if outside else facing < self.inner_radius
            brightness = (0.50 if outside else 0.31) + 0.50 * np.maximum((normals @ R.T) @ self.light, 0)
            for i, face in enumerate(faces):
                if not visible[i]:
                    continue
                a, b = rings[0, i], rings[0, i + 1]
                c, d = rings[1, i + 1], rings[1, i]
                color = ManimColor(self.colors[side] * brightness[i])
                face.set_points_as_corners([a, b, c, d, a])
                face.set_fill(color, opacity=visibility).set_stroke(color, opacity=visibility)
                surfaces.append(face)

        for i, rim in enumerate(self.ends):
            outer, bore = projected[:, i]
            rim.set_points_as_corners(outer)
            # Reverse the inner contour to leave a hole in the annular end.
            rim.start_new_path(bore[-1])
            rim.add_points_as_corners(bore[-2::-1])
            rim.set_fill("#A7BFCF", opacity=visibility).set_stroke(opacity=visibility)
        near = int(eye[0] >= 0)
        self.depth_key = 0.0
        self.mob.submobjects = [self.ends[1 - near], *surfaces, self.ends[near]]


def tube_callout(stage: Stage, title: str, color: str, at, attach, target) -> VGroup:
    label = txt(title, cfg.FONT["small"], color).move_to(at)
    origin = label.get_edge_center(attach) + attach * 0.12

    def pointer():
        tip = stage.screen_point(target)
        return VGroup(Line(origin, tip, color=color, stroke_width=2.5), Dot(tip, radius=0.06, color=color))

    return VGroup(label, live(VGroup(), pointer))


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "15", "Adding up the wall")
    stack = WallStack(C, left=-6.6, bottom=-2.5, height=4.0)
    bands = stack.bands()
    names = layer_names(stack)
    fluids = VGroup(txt("hot", cfg.FONT["small"], cfg.HOT).move_to(stack.p(stack.bulk / 2, 50) + UP * 0.0),
                    txt("cold", cfg.FONT["small"], cfg.COLD).move_to(stack.p(stack.width - stack.bulk / 2, 50)))
    area = txt("1 m² of wall", cfg.FONT["body"], cfg.GEOM).move_to([stack.left + stack.width / 2, 2.6, 0])
    scene.play(FadeIn(bands), run_time=0.9)
    scene.play(FadeIn(fluids), LaggedStart(*[FadeIn(n) for n in names], lag_ratio=0.3), run_time=1.2)
    play_in(scene, t, 1, FadeIn(area), run_time=0.6)

    # --- 1. hot film 1 unit, cold film 1 unit -----------------------------------------------------------------------
    beat(scene, t, 1)
    rb = ResistanceBar([0.9, BAR_Y, 0], unit=2.85, height=0.7)
    segs = rb.segments(C)
    by_name = {s.layer: s for s in segs}
    r_head = eq(r"R\ \ (" + UNIT_TXT + ")", cfg.FONT["label"], cfg.RES).move_to([3.9, 2.4, 0])
    scene.play(FadeIn(r_head), run_time=0.5)

    def value_label(name: str, decimals: int) -> MathTex:
        seg = by_name[name]
        lab = eq(fx(C.r(name) * 1000, decimals), cfg.FONT["label"], LAYER_COLORS[name])
        return lab.next_to(seg, DOWN, buff=0.25)

    labels = {}
    for name in ("hot film", "cold film"):
        labels[name] = value_label(name, 0)
        scene.play(GrowFromEdge(by_name[name], LEFT), FadeIn(labels[name]), run_time=0.9)
        scene.wait(1.6)
    play_in(scene, t, 2, Indicate(names[0], color=cfg.HOT, scale_factor=1.05), run_time=0.8)

    # --- 2. the steel: seven hundredths --------------------------------------------------------------------------------
    beat(scene, t, 2)
    labels["steel wall"] = value_label("steel wall", 2).next_to(by_name["steel wall"], UP, buff=0.25)
    scene.play(GrowFromEdge(by_name["steel wall"], LEFT), FadeIn(labels["steel wall"]), run_time=0.9)
    sliver = txt("thin metal: almost no obstacle", cfg.FONT["body"], cfg.STEEL).move_to([3.9, -1.6, 0])
    fit_width(sliver, 6.4)
    play_in(scene, t, 3, FadeIn(sliver), run_time=0.7)

    # --- 3. total 2.07 → U ≈ 484 ------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    bar_group = VGroup(segs, *labels.values())
    scene.play(FadeOut(VGroup(bands, names, fluids, area, sliver, r_head)), run_time=0.6)
    scene.play(bar_group.animate.move_to([0, 1.9, 0]), run_time=0.8)
    total = eq(rf"R_{{\text{{total}}}} \approx {fx(C.total * 1000, 2)}\ " + UNIT_TXT, cfg.FONT["section"], cfg.RES)
    total.move_to([0, 0.3, 0])
    scene.play(FadeIn(total), run_time=0.7)
    scene.wait(1.6)
    u_eq = eq([r"U", r"=", r"\frac{1}{R_{\text{total}}}", r"\approx", rf"{fx(C.u)}\ \mathrm{{W/(m^2\,K)}}"],
              cfg.FONT["section"], cfg.WHITE)
    u_eq[0].set_color(cfg.RESULT)
    u_box = boxed(u_eq).move_to([0, -1.6, 0])
    scene.play(FadeIn(u_box, scale=1.05), run_time=0.9)
    u_name = txt("overall heat transfer coefficient", cfg.FONT["small"], cfg.MUTED).next_to(u_box, DOWN, buff=0.3)
    play_in(scene, t, 4, FadeIn(u_name), run_time=0.6)

    # --- 4. 1/U = ΣR; the temperature staircase ------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.6)
    stack2 = WallStack(C, left=-6.0, bottom=-2.3, height=4.3, bulk=1.4)
    bands2 = stack2.bands()
    names2 = layer_names(stack2)
    law = boxed(eq(r"\frac{1}{U} = \sum R", cfg.FONT["section"], cfg.WHITE)).move_to([4.4, 1.7, 0])
    scene.play(FadeIn(bands2), FadeIn(names2), FadeIn(law), run_time=0.9)
    hot_t = eq(rf"{fx(C.hot)}^{{\circ}}\mathrm{{C}}", cfg.FONT["label"], cfg.HOT).next_to(stack2.p(0, C.hot), LEFT, buff=0.1)
    cold_t = eq(rf"{fx(C.cold)}^{{\circ}}\mathrm{{C}}", cfg.FONT["label"], cfg.COLD).next_to(stack2.p(stack2.width, C.cold), RIGHT, buff=0.12)
    stairs = stack2.staircase()
    scene.play(FadeIn(hot_t), Create(stairs), run_time=2.4)
    scene.play(FadeIn(cold_t), run_time=0.4)
    drops = VGroup()
    for name, drop in C.drops():
        top, bottom = stack2.drop_span(name)
        value = eq(rf"{fx(drop, 1 if drop < 10 else 0)}\ \mathrm{{K}}", cfg.FONT["label"], cfg.TEMP)
        if name == "steel wall":
            xs = stack2.edges()
            value.move_to([stack2.left + (xs[2] + xs[3]) / 2, stack2.bottom - 0.95, 0])
        elif name == "hot film":
            xs = stack2.edges()
            value.move_to([stack2.left + (xs[1] + xs[2]) / 2 - 0.15, (top[1] + bottom[1]) / 2 - 0.75, 0])
        else:
            value.next_to(Line(top, bottom), RIGHT, buff=0.15)
        drops.add(value)
    scene.play(LaggedStart(*[FadeIn(d) for d in drops], lag_ratio=0.3), run_time=1.2)
    most = VGroup(txt("almost all of the drop", cfg.FONT["body"], cfg.TEMP),
                  txt("is in the films", cfg.FONT["body"], cfg.TEMP)).arrange(DOWN, buff=0.15).move_to([4.4, -0.6, 0])
    play_in(scene, t, 5, FadeIn(most), run_time=0.7)

    # --- 5. real tubes: geometry corrections ------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.6)
    stage = Stage(at=[-2.85, -0.13, 0], zoom=1.43, yaw=1.43, pitch=0.12, distance=24)
    tube = HollowTube()
    stage.add_body(tube)
    show(scene, stage, 0.75)
    scene.play(*stage.turn(yaw=1.12, pitch=0.21), run_time=1.65)

    inner = tube.inner_radius * np.array([0, 0.58, -math.sqrt(1 - 0.58**2)]) - 0.69 * RIGHT
    outer = tube.outer_radius * np.array([0, 0.68, math.sqrt(1 - 0.68**2)]) + 0.86 * RIGHT
    in_lab = tube_callout(stage, "Inside surface", cfg.COLD, [-4.65, 2.67, 0], DOWN, inner)
    out_lab = tube_callout(stage, "Outside surface", cfg.STEEL, [1.71, 1.60, 0], LEFT, outer)
    scene.play(FadeIn(in_lab), run_time=0.7)
    scene.play(FadeIn(out_lab), run_time=0.7)
    note = VGroup(txt("Same tube length", cfg.FONT["small"], cfg.MUTED),
                  txt("More area on the outside", cfg.FONT["body"], cfg.RESULT))
    note.arrange(DOWN, buff=0.27, aligned_edge=LEFT).move_to([3.55, -0.69, 0])
    scene.play(FadeIn(note, shift=UP * 0.12), run_time=0.75)
    finish(scene, t, stage=stage, drift=0.10)
