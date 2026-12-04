"""Scene 25 — the entropy of a horizon. The lensed black hole swallows a
stream of glowing matter and gives nothing back. A purple quantum-field sheet
— the picture from our quantum-field film — ripples with faint vacuum
fluctuations: empty space is not nothing; an inertial detector sees calm while
an accelerating one sees particles. Jacob Bekenstein (medallion) and the
second law ΔS ≥ 0. A box of hot, bouncing gas drifts into a small black hole
and vanishes; a red "ΔS < 0?" asks whether the law just broke. The answer: a
purple wireframe horizon sphere — entropy grows with its area, not its volume.
S_BH = k_B c³A/4Għ = k_B A/4ℓ_P² appear while the sphere's cells light up teal
one by one: a quarter of the area, counted in Planck-sized tiles. Finally a
wireframe cube whose interior dims while its faces glow teal: the holographic
principle.
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene25HorizonEntropy(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "25")
    clock = Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    drive(motor, clock, 1.0)

    # --- 0. A black hole only takes ---------------------------------------------------------------------------
    hole, stars = hero(scene, UP * 0.3, zoom=0.45, inclination=1.36)
    rng = np.random.default_rng(cfg.SEED + 25)
    starts = rng.uniform(0, 2 * np.pi, 26)
    phase = rng.uniform(0, 1, 26)
    infall = VGroup(*[glow_dot(ORIGIN, cfg.GOLD, 0.06) for _ in starts])

    def pull(group):
        c = hole.centre()
        for dot, a, p in zip(group, starts, phase):
            s = (p + 0.22 * clock.value) % 1.0
            rad = 6.5 * (1 - s) + 0.3
            dot.move_to(c + rad * np.array([np.cos(a + 1.2 * s), np.sin(a + 1.2 * s) * 0.8, 0]))
            dot.set_opacity(min(1.0, 3 * (1 - s)))
    infall.add_updater(pull)
    scene.play(hole.tween("presence", 1.0), stars.tween("presence", 0.6), FadeIn(infall), run_time=1.4)
    takes = chip("classical picture", cfg.MUTED, cfg.FONT["body"]).move_to(DOWN * 3.1)
    play_in(scene, t, 1, FadeIn(takes, shift=UP * 0.15), run_time=0.8)

    # --- 1. But nature follows quantum rules ------------------------------------------------------------------
    beat(scene, t, 1)
    infall.clear_updaters()
    scene.play(FadeOut(infall), FadeOut(takes), hole.tween("presence", 0.0), stars.tween("presence", 0.2), run_time=0.8)
    retire(scene, hole)
    sheet_stage = Stage(DOWN * 0.6, zoom=1.0, yaw=-0.2, pitch=0.42, sway=0.03)
    drive(sheet_stage, clock, 0.0)
    rng2 = np.random.default_rng(cfg.SEED + 251)
    kx, kz, ph = rng2.uniform(0.6, 2.6, 6), rng2.uniform(0.4, 2.2, 6), rng2.uniform(0, 2 * np.pi, 6)
    field_sheet(sheet_stage, lambda X, Z: sum(0.06 * np.sin(a * X + b * Z + c + 1.3 * clock.value) for a, b, c in zip(kx, kz, ph)),
                cfg.QUANTUM, span_x=6.8, span_z=3.2, nx=56, nz=20, heat_scale=0.25, opacity=0.75)
    show(scene, sheet_stage, 1.0)
    quantum = chip("quantum fields", cfg.QUANTUM, cfg.FONT["body"]).move_to(UP * 3.1)
    play_in(scene, t, 2, FadeIn(quantum, shift=DOWN * 0.15), run_time=0.8)

    # --- 2. Empty space is not nothing; particles depend on the observer ------------------------------------
    beat(scene, t, 2)
    nothing = chip("vacuum structure", cfg.QUANTUM, cfg.FONT["body"]).move_to(UP * 3.1)
    scene.play(fade_through(quantum, nothing), run_time=0.8)
    scene.wait(4.4)
    calm_eye = VGroup(Circle(radius=0.3, stroke_color=cfg.CYAN, stroke_width=4),
                      Circle(radius=0.11, stroke_width=0, fill_color=cfg.CYAN, fill_opacity=1)).move_to(LEFT * 4.2 + UP * 1.6)
    busy_eye = calm_eye.copy().set_color(cfg.GOLD).move_to(RIGHT * 4.2 + UP * 1.6)
    calm_tag = txt("sees vacuum", cfg.FONT["small"], cfg.CYAN).next_to(calm_eye, DOWN, buff=0.25)
    busy_tag = txt("sees particles", cfg.FONT["small"], cfg.GOLD).next_to(busy_eye, DOWN, buff=0.25)
    sparks = VGroup(*[glow_dot(busy_eye.get_center() + 0.9 * np.array([np.cos(a), np.sin(a), 0]), cfg.QUANTUM, 0.06)
                      for a in np.linspace(0.15, np.pi - 0.15, 6)])
    scene.play(FadeIn(calm_eye), FadeIn(calm_tag), FadeIn(busy_eye), FadeIn(busy_tag), run_time=0.8)
    play_in(scene, t, 3, LaggedStart(*[FadeIn(s, scale=2) for s in sparks], lag_ratio=0.15), run_time=1.6)

    # --- 3. Bekenstein and the second law -----------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, sheet_stage, 0.6, FadeOut(VGroup(nothing, calm_eye, busy_eye, calm_tag, busy_tag, sparks)))
    bek = portrait("bekenstein", "Jacob Bekenstein", 1972, height=2.8).move_to(LEFT * 4.4 + UP * 0.3)
    law = eq(r"\Delta S_{\text{total}} \ge 0", cfg.FONT["title"], cfg.GREEN).move_to(RIGHT * 2.2 + UP * 0.6)
    second = txt("the second law", cfg.FONT["body"], cfg.MUTED).next_to(law, DOWN, buff=0.4)
    scene.play(FadeIn(bek, shift=RIGHT * 0.2), run_time=0.8)
    play_in(scene, t, 4, Write(law), FadeIn(second), run_time=1.4)

    # --- 4. Throw in a box of hot gas -------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(bek), FadeOut(second), law.animate.scale(0.7).to_corner(UR, buff=0.6), run_time=0.6)
    small, _ = hero(scene, LEFT * 3.0 + DOWN * 0.2, zoom=0.26, inclination=1.36, stars=False)
    box = Square(side_length=1.4, stroke_color=cfg.CORAL, stroke_width=4, fill_color=cfg.PANEL, fill_opacity=0.8)
    box.move_to(RIGHT * 3.6 + UP * 0.4)
    rng3 = np.random.default_rng(cfg.SEED + 252)
    vel = rng3.normal(0, 1, (14, 2))
    pos0 = rng3.uniform(-0.55, 0.55, (14, 2))
    gas = VGroup(*[glow_dot(ORIGIN, cfg.CORAL, 0.05) for _ in range(14)])

    def bounce(group):
        c = box.get_center()
        half = box.width / 2 - 0.08
        for dot, p, v in zip(group, pos0, vel):
            q = p + v * 1.4 * clock.value
            q = half - np.abs((q + half) % (4 * half) - 2 * half)   # reflect inside the box
            dot.move_to(c + np.array([q[0], q[1], 0]) * box.width / 1.4)
    gas.add_updater(bounce)
    scene.play(small.tween("presence", 1.0), FadeIn(box), FadeIn(gas), run_time=0.8)
    target = small.centre()
    scene.play(box.animate(rate_func=rush_into).move_to(target).scale(0.08), run_time=3.2)
    gas.clear_updaters()
    scene.remove(box, gas)
    broken = eq(r"\Delta S < 0\ ?", cfg.FONT["title"], cfg.WARNING).move_to(RIGHT * 2.8 + DOWN * 0.8)
    play_in(scene, t, 5, FadeIn(broken, scale=1.2), run_time=0.8)

    # --- 5. The hole has entropy: it grows with area -------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(broken), FadeOut(law), small.tween("presence", 0.0), run_time=0.6)
    retire(scene, small)
    lit = Knob(0.0)
    cells = np.random.default_rng(cfg.SEED + 253).uniform(0, 1, (14, 29))
    sphere_stage = Stage(LEFT * 2.6 + DOWN * 0.1, zoom=1.0, pitch=0.3, sway=0.03)
    drive(sphere_stage, clock, 0.0)
    sphere_mesh(sphere_stage, (0, 0, 0), 2.3, cfg.HORIZON, lat=14, lon=28, hot=cfg.INFO,
                heat=lambda: (cells < lit.value).astype(float), spin=lambda: 0.25 * clock.value, opacity=0.8)
    show(scene, sphere_stage, 0.8)
    area = VGroup(VGroup(check_mark(0.2), eq(r"S \propto A", cfg.FONT["title"], cfg.INFO)).arrange(RIGHT, buff=0.3),
                  VGroup(cross_mark(0.18), txt("not volume", cfg.FONT["body"], cfg.MUTED)).arrange(RIGHT, buff=0.3))
    area.arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to(RIGHT * 3.8 + UP * 0.2)
    scene.play(FadeIn(area[0], shift=LEFT * 0.2), run_time=0.8)
    play_in(scene, t, 6, FadeIn(area[1], shift=LEFT * 0.2), run_time=0.8)

    # --- 6. S_BH, counted in Planck tiles ------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(area), run_time=0.5)
    s_bh = boxed(eq(r"S_{\mathrm{BH}} = \frac{k_B c^3 A}{4 G \hbar}", cfg.FONT["section"])).move_to(RIGHT * 3.6 + UP * 1.6)
    planck = eq(r"= \frac{k_B\,A}{4\,\ell_P^{\,2}}", cfg.FONT["section"], cfg.INFO).move_to(RIGHT * 3.8 + DOWN * 0.4)
    tiles = chip("Planck area units · schematic", cfg.INFO, cfg.FONT["small"]).move_to(RIGHT * 3.6 + DOWN * 2.3)
    scene.play(Write(s_bh.body), run_time=1.6)
    scene.play(FadeIn(s_bh.frame), lit.to(sphere_stage, 0.25), run_time=1.2)
    scene.wait(2.6)
    scene.play(Write(planck), lit.to(sphere_stage, 0.55), run_time=1.6)
    play_in(scene, t, 7, FadeIn(tiles), lit.to(sphere_stage, 0.9), run_time=1.6)

    # --- 7. The holographic principle -------------------------------------------------------------------------
    beat(scene, t, 7)
    hide(scene, sphere_stage, 0.6, FadeOut(VGroup(s_bh, planck, tiles)))
    cube = Stage(LEFT * 2.4 + DOWN * 0.2, zoom=1.0, yaw=0.5, pitch=0.4, sway=0.03)
    drive(cube, clock, 0.0)
    glow = Knob(0.0)
    h = 1.7
    corners = [np.array(c, dtype=float) * h for c in
               ((-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1), (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1))]
    faces = [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (2, 3, 7, 6), (1, 2, 6, 5), (0, 3, 7, 4)]
    surface = []
    for f in faces:
        face = Face([corners[i] for i in f], cfg.INFO, opacity=0.05, edge_opacity=0.9)
        surface.append(face)
        cube.add_body(face)
    inner = np.random.default_rng(cfg.SEED + 254).uniform(-h * 0.8, h * 0.8, (90, 3))
    bulk = GlowDots(inner, cfg.MUTED, radius=0.035, alpha=lambda: 0.9 - 0.75 * glow.value)
    cube.add_body(bulk)
    cube.add_updater(lambda m, dt: [setattr(f, "opacity", 0.05 + 0.3 * glow.value) for f in surface])
    show(scene, cube, 0.8)
    holo = chip("holographic principle", cfg.INFO, cfg.FONT["section"]).move_to(RIGHT * 3.8 + UP * 0.8)
    note = txt("boundary information", cfg.FONT["body"], cfg.WHITE).next_to(holo, DOWN, buff=0.4)
    scene.play(FadeIn(holo), glow.to(cube, 1.0), *cube.turn(yaw=1.3), run_time=3.0)
    scene.play(FadeIn(note), run_time=0.7)
    finish(scene, t, cube, drift=0.6)
