"""Sequence 02 — July fourth, 2012. A gold date chip over a drawn lecture
hall: a glowing screen and curved rows of seats filling with people as the
queue comes in. The Large Hadron Collider in 3D: a green ground grid with a
dashed France–Switzerland border, and below it the lit 27 km ring, with a
dashed depth marker (about 100 m) and coral and rose proton bunches
counter-rotating. ATLAS and CMS are named in a fixed row above the raised collider, with fine
guide lines following their detectors. Other experiment names stay hidden; the
border fades away during this emphasis, leaving the lower caption clear. Two side-by-side diphoton spectra (simulated,
flagged) fill with data and both show the same bump. The result: "a new
particle", a boxed ≈ 125 GeV/c², and a violet Higgs token beside a block of
133 coral proton dots (≈ 130 × a proton, computed). Gold confetti falls as
the room erupts.
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene02JulyFourth(Scene):
    def construct(self) -> None:
        play_scene(self)


def lecture_hall(fill: Knob, *, seed: int = 3) -> VGroup:
    """Front view of a lecture hall: a glowing screen and curved rows of seats that fill with heads."""
    screen = RoundedRectangle(width=6.2, height=2.0, corner_radius=0.1, stroke_color=cfg.MEASURE, stroke_width=3,
                              fill_color=cfg.PANEL_2, fill_opacity=1).move_to(UP * 2.2)
    glow = screen.copy().set_fill(opacity=0).set_stroke(cfg.MEASURE, width=16, opacity=0.15)
    rows = VGroup()
    seats = []
    for k in range(5):
        radius = 6.6 + 0.62 * k
        span = 0.5 + 0.03 * k
        arc = Arc(radius=radius, start_angle=-PI / 2 - span, angle=2 * span, arc_center=[0, 6.0, 0],
                  stroke_color=cfg.STEEL, stroke_width=3, stroke_opacity=0.6)
        rows.add(arc)
        for u in np.linspace(0.04, 0.96, 15 + 2 * k):
            seats.append(arc.point_from_proportion(u) + UP * 0.2)
    rng = np.random.default_rng(cfg.SEED + seed)
    order = rng.permutation(len(seats))
    tints = [cfg.WHITE, cfg.CYAN, cfg.GOLD, cfg.ROSE, cfg.MUTED]

    def heads() -> VGroup:
        n = int(round(fill.value * len(seats)))
        g = VGroup()
        for i in order[:n]:
            g.add(Circle(radius=0.13, stroke_width=0, fill_color=tints[i % len(tints)], fill_opacity=0.9).move_to(seats[i]))
        return g

    crowd = always_redraw(heads)
    group = VGroup(glow, screen, rows, crowd)
    group.screen, group.crowd = screen, crowd
    return group


def confetti(seed: int, count: int = 70) -> VGroup:
    rng = np.random.default_rng(cfg.SEED + seed)
    colors = [cfg.GOLD, cfg.ROSE, cfg.CYAN, cfg.HIGGS, cfg.GREEN, cfg.WHITE]
    pieces = VGroup()
    for k in range(count):
        piece = Rectangle(width=0.14, height=0.07, stroke_width=0, fill_color=colors[k % len(colors)], fill_opacity=0.95)
        piece.move_to([rng.uniform(-7.4, 7.4), rng.uniform(4.6, 7.5), 0]).rotate(rng.uniform(0, PI))
        piece.v = rng.uniform(1.6, 3.0)
        piece.spin = rng.uniform(-4, 4)
        piece.sway = rng.uniform(0, 2 * PI)
        pieces.add(piece)

    def fall(group, dt):
        for p in group:
            p.shift(DOWN * p.v * dt + RIGHT * 0.4 * np.sin(p.sway + 2 * p.get_y()) * dt)
            p.rotate(p.spin * dt)
    pieces.add_updater(fall)
    for p in pieces:
        p._is_decorative = True
    return pieces


class ExperimentCallout(Tag):
    """Keep the experiment name above the model; follow its detector with a leader."""

    def __init__(self, name, detector, position):
        super().__init__(chip(name, cfg.MEASURE, cfg.FONT["label"]), detector.centre)
        self.detector = detector
        self.position = np.asarray(position, dtype=float)
        self.leader = Line(ORIGIN, UP, stroke_color=cfg.MEASURE, stroke_width=2.4)
        self.mob = VGroup(self.leader, self.content)
        self.keep_in_frame = True

    def place(self, stage, R, visibility):
        projected = stage.project(np.asarray(self.point)[None, :], R)[0][0]
        self.offset = self.position - projected
        super().place(stage, R, visibility)
        target = np.asarray(self.detector.centre) + np.array([0., self.detector.radius + .16, 0.])
        tip = stage.project(target[None, :], R)[0][0]
        self.leader.put_start_and_end_on(self.content.get_bottom() + DOWN*.10, tip)
        self.leader.set_stroke(opacity=.65*visibility)


def play_scene(scene: Scene) -> None:
    t = start(scene, "02")

    # --- 0. Geneva, the queue ----------------------------------------------------------------------------------------
    month, day, year = pm.HISTORY["announcement"]
    date = chip(f"Geneva · {day} {month} {year}", cfg.GOLD, cfg.FONT["label"]).move_to(UP * 3.55 + LEFT * 4.2)
    fill = Knob(0.0)
    hall = lecture_hall(fill).shift(DOWN * 0.4)
    scene.play(FadeIn(date, shift=DOWN * 0.15), FadeIn(hall[:3]), run_time=1.2)
    scene.add(hall.crowd)
    play_in(scene, t, 1, fill.to(hall.crowd, 1.0, rate_func=linear), run_time=7.5)

    # --- 1. The ring under the border ---------------------------------------------------------------------------------
    beat(scene, t, 1)
    hall.crowd.clear_updaters()
    scene.play(FadeOut(hall), FadeOut(date), run_time=0.7)
    stage = Stage(UP * 1.0, zoom=1.0, yaw=0.35, pitch=0.6, sway=0.03, distance=26)
    clock = Knob(0.0)
    depth = -1.3
    ring = lhc_ring(stage, clock, radius=3.4, depth=depth)
    drive(stage, clock, 1.0)
    experiment_names = (
        ExperimentCallout("ATLAS", ring.detectors["ATLAS"], LEFT*4.2 + UP*3.1),
        ExperimentCallout("CMS", ring.detectors["CMS"], RIGHT*4.2 + UP*3.1),
    )
    hidden(*experiment_names)
    stage.add_overlay(*experiment_names)
    border = Curve(np.array([[x, 0.01, 0.9 * np.sin(0.45 * x + 0.6) - 0.2] for x in np.linspace(-5.0, 5.0, 60)]),
                   cfg.AMBER, width=3.0, glow=False, dashed=True)
    stage.add_body(border)
    fr = Tag(txt("FRANCE", cfg.FONT["tiny"], cfg.MUTED), np.array([-5.0, 0.0, -1.2]))
    ch = Tag(txt("SWITZERLAND", cfg.FONT["tiny"], cfg.MUTED), np.array([4.4, 0.0, -2.2]))
    drop_x = 3.4 * np.cos(-0.25)
    drop_z = 3.4 * np.sin(-0.25)
    shaft = Segment(np.array([drop_x, 0.0, drop_z]), np.array([drop_x, depth, drop_z]), cfg.WHITE, width=3, opacity=0.9,
                    dashed=True)
    stage.add_body(shaft)
    deep = Tag(txt("≈ 100 m down", cfg.FONT["small"], cfg.WHITE), np.array([drop_x, depth / 2, drop_z]), RIGHT * 1.6)
    stage.add_overlay(fr, ch, deep)
    for tag in ring.tags.values():
        tag.presence = 0.0
    hidden(shaft, deep)
    show(scene, stage, 1.6)
    km = chip(f"{fx(pm.LHC_CIRCUMFERENCE_M / 1000)} km around", cfg.MEASURE, cfg.FONT["label"]).move_to(DOWN * 3.35)
    scene.play(FadeIn(km, shift=UP * 0.15), *stage.turn(yaw=0.6), run_time=1.6)
    scene.play(stage.fade(shaft, 1.0), stage.fade(deep, 1.0), run_time=1.0)
    play_in(scene, t, 2, *stage.turn(yaw=0.95, pitch=0.5), run_time=5.0, rate_func=smooth)

    # --- 2. ATLAS and CMS, working separately -------------------------------------------------------------------------
    beat(scene, t, 2)
    early = lambda a: smooth(min(a / .45, 1.0))
    late = lambda a: smooth(max((a - .55) / .45, 0.0))
    scene.play(*[stage.fade(tag, 1.0, rate_func=late) for tag in experiment_names],
               stage.fade(deep, 0.0, rate_func=early), stage.fade(shaft, 0.0),
               stage.fade(fr, 0.0, rate_func=early), stage.fade(ch, 0.0, rate_func=early),
               stage.fade(border, 0.0), stage.fade(ring.ground, 0.45), run_time=1.0)
    teams = chip("two independent teams", cfg.MEASURE, cfg.FONT["label"]).move_to(DOWN * 3.35)
    scene.play(fade_through(km, teams), *stage.turn(yaw=1.25), run_time=1.6)
    scene.remove(km)
    play_in(scene, t, 3, *stage.turn(yaw=1.7, pitch=0.62), run_time=6.0, rate_func=smooth)

    # --- 3. Both said the same thing ----------------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, stage, 0.8, FadeOut(teams))
    left = MassHistogram(at=LEFT * 3.8 + DOWN * 0.35, width=5.2, height=3.5, seed=31)
    right = MassHistogram(at=RIGHT * 3.3 + DOWN * 0.35, width=5.2, height=3.5, seed=47)
    names = VGroup(txt("ATLAS", cfg.FONT["label"], cfg.MEASURE).next_to(left.axes, UP, buff=0.35),
                   txt("CMS", cfg.FONT["label"], cfg.MEASURE).next_to(right.axes, UP, buff=0.35))
    flag = schematic("simulated data", DOWN * 3.3)
    scene.play(FadeIn(left), FadeIn(right), FadeIn(names), FadeIn(flag), run_time=0.8)
    play_in(scene, t, 4, left.tween("fraction", 1.0, rate_func=smooth), right.tween("fraction", 1.0, rate_func=smooth),
            run_time=3.4)

    # --- 4. A new particle near 125 GeV ---------------------------------------------------------------------------------
    beat(scene, t, 4)
    for h in (left, right):
        h.clear_updaters()
    scene.play(FadeOut(VGroup(left, right, names, flag)), run_time=0.6)
    new = txt("a new particle", cfg.FONT["section"], cfg.WHITE).move_to(UP * 2.9)
    mass = boxed(eq(rf"\approx {fx(pm.MASS_MEV['higgs'] / 1000)}\ \text{{GeV}}/c^2", cfg.FONT["section"], cfg.GOLD))
    mass.move_to(UP * 1.45)
    scene.play(FadeIn(new, shift=UP * 0.15), run_time=0.7)
    scene.play(FadeIn(mass, scale=1.06), run_time=0.9)
    higgs = token("H", 0.85).move_to(LEFT * 4.2 + DOWN * 1.35)
    count = int(round(pm.higgs_in_proton_masses()))
    cols = 15
    dots = VGroup(*[Dot(radius=0.085, color=cfg.MATTER) for _ in range(count)])
    for k, d in enumerate(dots):
        r, c = divmod(k, cols)
        d.move_to([0.6 + 0.24 * c, -0.25 - 0.24 * r, 0])
    equals = eq(r"=", cfg.FONT["section"]).move_to(LEFT * 1.9 + DOWN * 1.35)
    times = txt(f"≈ {fx(nearest_ten(pm.higgs_in_proton_masses()))} × a proton", cfg.FONT["label"], cfg.MATTER)
    times.next_to(dots, DOWN, buff=0.3)
    scene.play(FadeIn(higgs, scale=1.2), run_time=0.8)
    scene.play(FadeIn(equals), LaggedStart(*[FadeIn(d, scale=1.6) for d in dots], lag_ratio=0.012), run_time=2.4)
    play_in(scene, t, 5, FadeIn(times, shift=UP * 0.1), run_time=0.8)

    # --- 5. Applause ------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    rain = confetti(5)
    scene.add(rain)
    scene.play(Indicate(mass, color=cfg.WHITE, scale_factor=1.06), run_time=1.2)
    finish(scene, t, fill=lambda s: [higgs.animate(rate_func=there_and_back).scale(1.12)])


def nearest_ten(value: float) -> float:
    return 10 * round(value / 10)
