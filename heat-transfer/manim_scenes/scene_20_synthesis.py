"""Scene 20 — One pattern, three transports. The opening exchanger returns
(projected 3D, amber deposit on every tube) under the question "How can 1 mm
cripple a heat exchanger?". The answer is retold in three panels, one at a
time: a jiggling lattice, hot on the left and cold on the right, with
q'' = −k dT/dx ("Fourier"); a wall with a thin still film and its h; then the
fouled wall's resistance bar (lengths ∝ R from the model), the deposit
segment glowing, "the largest resistance controls". Step back: three rows
arrive one at a time, each with a small falling profile: momentum down a
velocity gradient, τ = −μ du/dy (Newton); heat down a temperature gradient,
q'' = −k dT/dy (Fourier); a dissolved substance down a concentration
gradient, J = −D dc/dy (Fick). Next episode: a drop of dye spreads through
water as a seeded random cloud (illustrative), with "Next: Mass Transfer" and
chips for diffusion, absorption and distillation. Finally "Understand the
theory. Master the practice." with Data Alchemist × eduX.
"""

from manim_scenes.lesson_flow import *

F = hm.FOULED


class Scene20Synthesis(Scene):
    def construct(self) -> None:
        play_scene(self)


def profile_icon(color: str, at) -> VGroup:
    """A small falling profile: high on the left, low on the right, with a downhill arrow."""
    at = np.asarray(at, dtype=float)
    box = RoundedRectangle(width=1.5, height=0.9, corner_radius=0.1, stroke_color=cfg.MUTED, stroke_width=2).move_to(at)
    xs = np.linspace(-0.6, 0.6, 30)
    pts = [at + np.array([x, 0.32 * float(hm.erfc(1.6 * (x + 0.6))) * 2 - 0.3, 0]) for x in xs]
    line = polyline(pts, color, 5)
    return VGroup(box, line)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "20", "One pattern, three transports")
    dep = Knob(0.32)
    # Match the fouled view in the hook and keep the near tube sheet visible.
    stage = exchanger_stage(at=[0, 0.1, 0], zoom=1.05, yaw=0.65, pitch=0.43, deposit=dep)
    show(scene, stage, 1.0)
    question = txt("How can 1 mm cripple a heat exchanger?", cfg.FONT["body"], cfg.FOUL).move_to([0, -3.1, 0])
    fit_width(question, 12.0)
    scene.play(FadeIn(question, shift=UP * 0.1), *stage.turn(yaw=0.58), run_time=1.2)
    play_in(scene, t, 1, *stage.turn(yaw=0.52), run_time=3.0)

    # --- 1. molecules → Fourier; the film sets h -------------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, stage, 0.7, FadeOut(question))
    clock = Knob(0.0)
    lattice = Lattice([-4.3, 0.6, 0], 7, 4, 0.56, lambda xf: 1 - xf, clock, radius=0.12, amp=0.12, seed=201)
    drive(lattice, clock, 1.0)
    fourier = eq(r"q'' = -k\,\frac{dT}{dx}", cfg.FONT["label"], cfg.HEAT).next_to(lattice, DOWN, buff=0.45)
    step1 = txt("molecules pass energy", cfg.FONT["small"], cfg.WHITE).next_to(lattice, UP, buff=0.35)
    scene.add(lattice)
    scene.play(FadeIn(lattice), FadeIn(step1), run_time=0.8)
    scene.play(FadeIn(fourier), run_time=0.6)
    scene.wait(1.6)
    wall = Rectangle(width=0.45, height=2.6, stroke_width=0, fill_color=cfg.HOT, fill_opacity=0.95).move_to([1.6, 0.6, 0])
    film = Rectangle(width=0.5, height=2.6, stroke_width=0, fill_color=MID_WARM, fill_opacity=0.55).next_to(wall, RIGHT, buff=0)
    flow = VGroup(*[Arrow([3.0, y, 0], [4.4, y, 0], buff=0, color=cfg.VEL, stroke_width=5,
                          max_tip_length_to_length_ratio=0.22) for y in (-0.2, 0.6, 1.4)])
    step2 = txt("a thin film sets h", cfg.FONT["small"], cfg.WHITE).move_to([2.9, 2.35, 0])
    h_law = eq(r"q'' = h\,(T_s - T_\infty)", cfg.FONT["label"], cfg.ROSE).move_to([2.9, -1.3, 0])
    arrow = Arrow([-2.0, 0.6, 0], [1.0, 0.6, 0], buff=0.1, color=cfg.MUTED, stroke_width=4, max_tip_length_to_length_ratio=0.1)
    scene.play(GrowArrow(arrow), run_time=0.5)
    scene.play(FadeIn(wall), FadeIn(film), FadeIn(flow), FadeIn(step2), run_time=0.8)
    play_in(scene, t, 2, FadeIn(h_law), run_time=0.7)

    # --- 2. resistances add; the deposit was the largest ---------------------------------------------------------------
    beat(scene, t, 2)
    lattice.atoms.clear_updaters()
    lattice.clear_updaters()
    clear(scene, run_time=0.6)
    segs = ResistanceBar([-5.6, 0.6, 0], unit=1.58, height=0.8).segments(F)
    names = VGroup()
    for seg in segs:
        name = txt(LAYER_SHORT[seg.layer], cfg.FONT["small"], LAYER_COLORS[seg.layer])
        names.add(name)
    names[0].next_to(segs[0], DOWN, buff=0.25)
    names[1].next_to(segs[1], UP, buff=0.25)
    names[2].next_to(segs[2], DOWN, buff=0.25).shift(RIGHT * 0.3)
    names[3].next_to(segs[3], UP, buff=0.25)
    head = txt("resistances in series add", cfg.FONT["body"], cfg.RES).move_to([0, 2.4, 0])
    scene.play(FadeIn(head), LaggedStart(*[GrowFromEdge(s, LEFT) for s in segs], lag_ratio=0.3), FadeIn(names), run_time=1.6)
    deposit = segs[1]
    glow = glow_frame(deposit, cfg.FOUL)
    scene.play(Create(glow), Indicate(deposit, color=cfg.FOUL, scale_factor=1.03), run_time=0.9)
    largest = txt("the largest resistance controls", cfg.FONT["body"], cfg.FOUL).move_to([0, -1.6, 0])
    play_in(scene, t, 3, FadeIn(largest), run_time=0.7)

    # --- 3. Newton, Fourier, Fick ---------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.6)
    rows = (("momentum", "velocity gradient", r"\tau = -\mu\,\frac{du}{dy}", "Newton", cfg.VEL),
            ("heat", "temperature gradient", r"q'' = -k\,\frac{dT}{dy}", "Fourier", cfg.HEAT),
            ("matter", "concentration gradient", r"J = -D\,\frac{dc}{dy}", "Fick", cfg.CONC))
    table = VGroup()
    for k, (what, grad, law, who, color) in enumerate(rows):
        y = 1.9 - 1.75 * k
        icon = profile_icon(color, [-5.6, y, 0])
        name = VGroup(txt(what, cfg.FONT["body"], color), txt(grad, cfg.FONT["small"], cfg.MUTED))
        name.arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to([-4.6, y, 0], aligned_edge=LEFT)
        law_mob = eq(law, cfg.FONT["label"], color).move_to([2.6, y, 0])
        who_mob = txt(who, cfg.FONT["body"], cfg.WHITE).move_to([5.9, y, 0])
        table.add(VGroup(icon, name, law_mob, who_mob))
    for row in table:
        scene.play(FadeIn(row, shift=RIGHT * 0.1), run_time=0.7)
        scene.wait(2.2)
    pattern = txt("one pattern: flux = − (property) × gradient", cfg.FONT["small"], cfg.RESULT).move_to([0, -3.3, 0])
    play_in(scene, t, 4, FadeIn(pattern), run_time=0.6)

    # --- 4. next: mass transfer -----------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.6)
    glass = RoundedRectangle(width=3.6, height=3.6, corner_radius=0.2, stroke_color=cfg.WHITE, stroke_width=4,
                             fill_color=cfg.COLD, fill_opacity=0.12).move_to([-3.6, -0.2, 0])
    rng = np.random.default_rng(cfg.SEED + 202)
    z = rng.standard_normal((90, 2))
    spread = Knob(0.05)

    def dye():
        s = spread()
        pts = np.clip(z * s, -1.6, 1.6)
        return VGroup(*[Dot(glass.get_center() + np.array([px, py, 0]), radius=0.06, color=cfg.CONC, fill_opacity=0.85)
                        for px, py in pts])

    cloud = live(VGroup(), dye)
    illus = txt("a drop of dye spreading · illustrative", cfg.FONT["tiny"], cfg.MUTED).next_to(glass, DOWN, buff=0.2)
    scene.play(FadeIn(glass), FadeIn(cloud), FadeIn(illus), run_time=0.6)
    nxt = txt("Next: Mass Transfer", cfg.FONT["section"], cfg.CONC).move_to([3.2, 1.4, 0])
    chips = VGroup(chip("diffusion", cfg.CONC, cfg.FONT["small"]), chip("absorption", cfg.CYAN, cfg.FONT["small"]),
                   chip("distillation", cfg.GOLD, cfg.FONT["small"])).arrange(DOWN, buff=0.3).move_to([3.2, -0.7, 0])
    scene.play(spread.to(cloud, 0.55), FadeIn(nxt), run_time=2.0, rate_func=lambda a: a)
    scene.play(spread.to(cloud, 0.85), LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in chips], lag_ratio=0.4),
               run_time=2.4, rate_func=lambda a: a)
    play_in(scene, t, 5, spread.to(cloud, 1.05), run_time=2.0, rate_func=lambda a: a)

    # --- 5. understand the theory, master the practice -------------------------------------------------------------------------------
    beat(scene, t, 5)
    cloud.clear_updaters()
    clear(scene, run_time=0.6)
    motto = VGroup(txt("Understand the theory.", cfg.FONT["section"], cfg.WHITE),
                   txt("Master the practice.", cfg.FONT["section"], cfg.CYAN)).arrange(DOWN, buff=0.3).move_to([0, 0.5, 0])
    partners = txt(f"{cfg.CHANNEL}  ×  {cfg.PARTNER}", cfg.FONT["body"], cfg.MUTED).next_to(motto, DOWN, buff=0.6)
    scene.play(FadeIn(motto[0], shift=UP * 0.1), run_time=0.6)
    scene.play(FadeIn(motto[1], shift=UP * 0.1), FadeIn(partners), run_time=0.7)
    finish(scene, t, fill=lambda s: [Indicate(motto[1], color=cfg.CYAN, scale_factor=1.03)])
