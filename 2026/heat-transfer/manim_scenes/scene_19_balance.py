"""Scene 19 — The engineer's balance. A side cutaway of the shell (schematic):
five steel tubes run its length with blue cold-water dots inside; four baffles
hang alternately from the top and the bottom. Coral shell-side parcels stream
along a zig-zag path, under one baffle and over the next, crossing the bundle
again and again; "baffle" is labelled. "h rises" appears, then "Predict: what
else rises?" with a countdown. Three bars grow from a dashed "before" line for
doubling the velocity in turbulent tube flow (model exponents): h × 1.7,
pressure drop × 3.4 (Episode 1), pumping power × 6.7. Then a balance beam
rocks and settles level between "better heat transfer" and "more friction":
"engineering = finding the right balance". Last, theory meets practice:
"this episode: theory" → eduX (@eduXinsight) with its logo, "heat exchanger
design and simulation".
"""

from manim_scenes.lesson_flow import *

TR = hm.TRADE
SHELL_X = 6.0
SHELL_Y = 1.6
BAFFLE_X = (-3.6, -1.2, 1.2, 3.6)
WINDOW = 0.75          # height of the gap a baffle leaves
TUBES_Y = (-0.9, -0.45, 0.0, 0.45, 0.9)


class Scene19Balance(Scene):
    def construct(self) -> None:
        play_scene(self)


def zigzag_path() -> np.ndarray:
    """Shell-side path: under the first baffle (window at the bottom), over the next, and so on."""
    mid = SHELL_Y - WINDOW / 2
    pts = [(-SHELL_X + 0.2, mid)]
    for k, x in enumerate(BAFFLE_X):
        pts.append((x, -mid if k % 2 == 0 else mid))
    pts.append((SHELL_X - 0.2, -mid))
    return np.array([[x, y, 0.0] for x, y in pts])


def along(path: np.ndarray, s: float) -> np.ndarray:
    seg = np.linalg.norm(np.diff(path, axis=0), axis=1)
    target = (s % 1.0) * seg.sum()
    for k, length in enumerate(seg):
        if target <= length:
            return path[k] + (path[k + 1] - path[k]) * target / length
        target -= length
    return path[-1]


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "19", "The engineer's balance")
    clock = Knob(0.0)
    shell = RoundedRectangle(width=2 * SHELL_X + 0.4, height=2 * SHELL_Y + 0.2, corner_radius=0.5, stroke_color=cfg.WALL,
                             stroke_width=5, fill_color=cfg.PANEL, fill_opacity=0.6)
    tubes = VGroup(*[Line([-SHELL_X - 0.6, y, 0], [SHELL_X + 0.6, y, 0], stroke_color=cfg.STEEL, stroke_width=9) for y in TUBES_Y])
    baffles = VGroup()
    for k, x in enumerate(BAFFLE_X):
        if k % 2 == 0:       # hangs from the top, window at the bottom
            y0, y1 = SHELL_Y, -SHELL_Y + WINDOW
        else:
            y0, y1 = -SHELL_Y, SHELL_Y - WINDOW
        baffles.add(Line([x, y0, 0], [x, y1, 0], stroke_color=cfg.WHITE, stroke_width=10))
    path = zigzag_path()
    rng = np.random.default_rng(cfg.SEED + 191)
    offsets = rng.uniform(-0.22, 0.22, 36)

    def shell_flow():
        group = VGroup()
        for k, off in enumerate(offsets):
            s = (k / len(offsets) + 0.045 * clock()) % 1.0
            p = along(path, s) + np.array([0, off, 0])
            group.add(Dot(p, radius=0.07, color=cfg.HOT))
        return group

    def tube_flow():
        return VGroup(*[Dot([-SHELL_X - 0.5 + ((k / 7 + 0.07 * clock() + 0.13 * j) % 1.0) * (2 * SHELL_X + 1.0), y, 0],
                            radius=0.045, color=cfg.COLD) for j, y in enumerate(TUBES_Y) for k in range(7)])

    hot_dots = live(VGroup(), shell_flow)
    cold_dots = live(VGroup(), tube_flow)
    drive(hot_dots, clock, 1.0)
    scene.play(FadeIn(shell), FadeIn(tubes), run_time=0.8)
    scene.add(cold_dots)
    scene.play(FadeIn(cold_dots), run_time=0.4)
    scene.play(LaggedStart(*[Create(b) for b in baffles], lag_ratio=0.25), run_time=1.2)
    tag = txt("baffle", cfg.FONT["small"], cfg.WHITE).move_to([BAFFLE_X[0] - 1.2, SHELL_Y + 0.6, 0])
    pointer = Arrow(tag.get_right(), [BAFFLE_X[0], SHELL_Y - 0.4, 0], buff=0.1, color=cfg.WHITE, stroke_width=3,
                    max_tip_length_to_length_ratio=0.15)
    scene.play(FadeIn(tag), GrowArrow(pointer), run_time=0.6)
    scene.add(hot_dots)
    scene.bring_to_front(baffles)
    scene.play(FadeIn(hot_dots), run_time=0.6)
    route = caption("the shell-side fluid zig-zags across the tubes", cfg.HOT, cfg.FONT["body"], -3.05)
    note = txt("schematic cutaway", cfg.FONT["tiny"], cfg.MUTED).move_to([5.4, SHELL_Y + 0.6, 0])
    play_in(scene, t, 1, FadeIn(route), FadeIn(note), run_time=0.7)

    # --- 1. h rises; predict what else rises -----------------------------------------------------------------------------
    beat(scene, t, 1)
    h_up = chip("h rises", cfg.ROSE, cfg.FONT["body"]).move_to([-2.4, 2.75, 0])
    scene.play(FadeOut(route), FadeIn(h_up, shift=UP * 0.1), run_time=0.7)
    scene.wait(2.2)
    ask = txt("What else rises?", cfg.FONT["section"], cfg.GOLD).move_to([0, -3.05, 0])
    scene.play(FadeIn(ask), run_time=0.6)
    countdown(scene, [2.6, 2.75, 0], 3)
    cue(scene, t, beat_time(scene, 2) - 0.01)

    # --- 2. h ×1.7, ΔP ×3.4, power ×6.7 ------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hot_dots.clear_updaters()
    cold_dots.clear_updaters()
    clear(scene, run_time=0.6)
    base_y, unit = -2.2, 0.68
    before = DashedLine([-6.0, base_y + unit, 0], [1.9, base_y + unit, 0], dash_length=0.14, color=cfg.MUTED, stroke_width=3)
    before_lab = txt("before", cfg.FONT["small"], cfg.MUTED).next_to(before, LEFT, buff=0.15)
    floor = Line([-6.0, base_y, 0], [1.9, base_y, 0], color=cfg.MUTED, stroke_width=3)
    head = VGroup(txt("double the velocity", cfg.FONT["body"], cfg.VEL),
                  txt("turbulent tube flow", cfg.FONT["small"], cfg.MUTED)).arrange(DOWN, buff=0.15).move_to([4.7, 1.9, 0])
    scene.play(FadeIn(head), Create(floor), Create(before), FadeIn(before_lab), run_time=0.8)
    specs = ((TR.h_gain, "h", cfg.ROSE), (TR.dp_gain, "pressure drop", cfg.CYAN), (TR.power_gain, "pumping power", cfg.GOLD))
    for k, (gain, name, color) in enumerate(specs):
        x = -4.2 + 2.6 * k
        bar = Rectangle(width=1.1, height=unit * gain, stroke_width=0, fill_color=color, fill_opacity=0.85)
        bar.move_to([x, base_y + unit * gain / 2, 0])
        value = eq(rf"\times {fx(gain, 1)}", cfg.FONT["label"], color).next_to(bar, UP, buff=0.15)
        label = VGroup(*[txt(w, cfg.FONT["small"], color) for w in name.split(" ")]).arrange(DOWN, buff=0.08)
        label.next_to(floor, DOWN, buff=0.15).set_x(x)
        scene.play(GrowFromEdge(bar, DOWN), FadeIn(label), run_time=1.0)
        scene.play(FadeIn(value, scale=1.1), run_time=0.5)
        scene.wait(1.6 if k < 2 else 0.6)
    ep1 = txt("pressure drop: Episode 1", cfg.FONT["small"], cfg.CYAN).move_to([4.7, -0.2, 0])
    play_in(scene, t, 3, FadeIn(ep1), run_time=0.6)

    # --- 3. the balance -------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.6)
    tilt = Knob(0.22)
    pivot = np.array([0, -0.6, 0])
    stand = Polygon(pivot, pivot + [-0.7, -1.6, 0], pivot + [0.7, -1.6, 0], stroke_width=0, fill_color=cfg.WALL, fill_opacity=1)
    left_pan = chip("better heat transfer", cfg.HEAT, cfg.FONT["body"])
    right_pan = chip("more friction", cfg.RED, cfg.FONT["body"])

    def beam():
        a = tilt()
        d = np.array([math.cos(a), math.sin(a), 0])
        lp, rp = pivot - 4.2 * d, pivot + 4.2 * d
        bar = Line(lp, rp, stroke_color=cfg.WHITE, stroke_width=8)
        l_str = Line(lp, lp + DOWN * 0.7, stroke_color=cfg.MUTED, stroke_width=3)
        r_str = Line(rp, rp + DOWN * 0.7, stroke_color=cfg.MUTED, stroke_width=3)
        left = left_pan.copy().next_to(lp + DOWN * 0.7, DOWN, buff=0.0)
        right = right_pan.copy().next_to(rp + DOWN * 0.7, DOWN, buff=0.0)
        return VGroup(bar, l_str, r_str, left, right)

    scale_mob = live(VGroup(), beam)
    scene.play(FadeIn(stand), FadeIn(scale_mob), run_time=0.7)
    scene.play(tilt.to(scale_mob, -0.14), run_time=1.1, rate_func=smooth)
    scene.play(tilt.to(scale_mob, 0.07), run_time=1.0, rate_func=smooth)
    scene.play(tilt.to(scale_mob, 0.0), run_time=0.9, rate_func=smooth)
    lesson = txt("engineering: finding the right balance", cfg.FONT["section"], cfg.RESULT).move_to([0, 2.5, 0])
    fit_width(lesson, 12.0)
    play_in(scene, t, 4, FadeIn(lesson, shift=DOWN * 0.1), run_time=0.8)

    # --- 4. eduX: design and simulation --------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scale_mob.clear_updaters()
    clear(scene, run_time=0.6)
    theory = VGroup(txt("theory", cfg.FONT["section"], cfg.HEAT), txt("this episode", cfg.FONT["small"], cfg.MUTED))
    theory.arrange(DOWN, buff=0.2).move_to([-4.4, 0.6, 0])
    tile = RoundedRectangle(width=1.5, height=1.5, corner_radius=0.15, stroke_width=0, fill_color=WHITE, fill_opacity=1)
    logo = ImageMobject(str(cfg.PROJECT_ROOT / "assets" / "images" / "edux.png"))
    fit_inside(logo, max_width=1.32, max_height=1.32)
    names = VGroup(txt(cfg.PARTNER, cfg.FONT["section"], cfg.ANCHOR), txt("@eduXinsight", cfg.FONT["small"], cfg.WHITE))
    names.arrange(DOWN, buff=0.15, aligned_edge=LEFT)
    tile.move_to([2.2, 0.6, 0])
    logo.move_to(tile)
    names.next_to(tile, RIGHT, buff=0.35)
    link = VecArrow([-2.6, 0.6, 0], [0.9, 0.6, 0], cfg.RESULT, width=0.12)
    topic = txt("heat exchanger design and simulation", cfg.FONT["body"], cfg.WHITE).move_to([0, -1.9, 0])
    scene.play(FadeIn(theory, shift=RIGHT * 0.2), run_time=0.6)
    scene.add(link)
    scene.play(link.grow_in(), run_time=0.5)
    scene.play(FadeIn(tile), FadeIn(logo), FadeIn(names), run_time=0.7)
    scene.play(FadeIn(topic, shift=UP * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda s: [Indicate(names[0], color=cfg.ANCHOR, scale_factor=1.04)])
