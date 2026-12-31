"""Scene 21 — frame dragging and the ergosphere. Around a spinning black hole
(a* = 0.95) a flat polar grid is dragged round: every spoke turns at the
computed zero-angular-momentum rate ω(r) = 2ar/A, so the inner rings race
ahead and the spokes wind into spirals. A small Earth with a chip for Gravity
Probe B (2011) notes the tiny terrestrial effect in a gold caption with a dark backing. A pumpkin-shaped orange
wireframe — the computed ergosphere r_E(θ) = 1 + √(1 − a² cos²θ) — wraps the
dark horizon. Glowing test particles inside it are all swept along; one
escapes outward in green. The Penrose process: a gold body enters the
ergosphere and splits; a coral fragment (E < 0, on a dark-backed badge) falls into the horizon and a
green one leaves with more energy than came in. A bar shows the computed ≈ 29 %
of the mass-energy extractable at maximal spin. Finally twin jets of glowing
plasma blast from the poles above a swirling accretion disk (Blandford–Znajek).
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene21FrameDragging(Scene):
    def construct(self) -> None:
        play_scene(self)


A_SPIN = 0.95
K = 0.8           # world units per GM/c²


def dragged_grid(stage: Stage, clock: Knob, *, r_in: float, r_out: float = 7.2, rings: int = 14, spokes: int = 32) -> Mesh:
    """A polar grid in the equatorial plane whose points co-rotate at the frame-dragging rate ω(r)."""
    r = np.geomspace(r_in, r_out, rings)
    a0 = np.linspace(0, 2 * np.pi, spokes + 1)
    R, A = np.meshgrid(r, a0, indexing="ij")
    omega = pm.frame_drag_rate(R, A_SPIN)
    start = clock.value

    def grid() -> np.ndarray:
        turn = A + 9.0 * omega * (clock.value - start)
        return np.stack([K * R * np.cos(turn), np.zeros_like(R), K * R * np.sin(turn)], axis=-1)

    heat = np.clip(omega / omega.max(), 0, 1) ** 0.7
    mesh = Mesh(grid, cfg.SPACETIME, heat=lambda: heat, hot=cfg.HORIZON, width=2.0, opacity=0.8)
    stage.add_body(mesh)
    return mesh


def play_scene(scene: Scene) -> None:
    t = start(scene, "21")
    clock = Knob(0.0)
    r_plus = pm.kerr_horizon(A_SPIN)
    stage = Stage(DOWN * 0.3, zoom=0.9, yaw=0.0, pitch=0.5, sway=0.03)
    drive(stage, clock, 1.0)
    grid = dragged_grid(stage, clock, r_in=r_plus * 1.05)
    dark_sphere(stage, (0, 0, 0), K * r_plus)

    # --- 0. Frame dragging ---------------------------------------------------------------------------------------
    show(scene, stage, 1.2)
    drag = chip("frame dragging", cfg.CYAN, cfg.FONT["section"]).move_to(UP * 3.1)
    scene.play(FadeIn(drag, shift=DOWN * 0.15), run_time=0.8)
    play_in(scene, t, 1, *stage.turn(yaw=0.3), run_time=5.0)

    # --- 1. Even the Earth (Gravity Probe B) ----------------------------------------------------------------
    beat(scene, t, 1)
    probe = chip(f"Earth: Gravity Probe B · {pm.HISTORY['gravity_probe_b']}", cfg.EARTH_BLUE, cfg.FONT["body"])
    probe.move_to(DOWN * 3.1)
    tiny = txt("a tiny twist", cfg.FONT["small"], cfg.GOLD).next_to(probe, UP, buff=0.25)
    tiny.add_background_rectangle(color=cfg.BG, opacity=0.97, buff=0.14)
    scene.play(FadeIn(probe, shift=UP * 0.15), FadeIn(tiny), run_time=0.8)
    play_in(scene, t, 2, *stage.turn(yaw=0.6), run_time=4.0)

    # --- 2. The ergosphere ----------------------------------------------------------------------------------------
    beat(scene, t, 2)
    ergo = sphere_mesh(stage, (0, 0, 0), 1.0, cfg.ORANGE, lat=11, lon=26, opacity=0.6,
                       squash=lambda th: K * pm.kerr_ergosphere(th, A_SPIN), spin=lambda: 0.6 * clock.value)
    ergo.presence = 0.0
    ergo_tag = chip("ergosphere", cfg.ORANGE, cfg.FONT["section"]).move_to(UP * 3.1)
    scene.play(FadeOut(VGroup(probe, tiny)), stage.fade(ergo, 1.0), stage.fade(grid, 0.45), fade_through(drag, ergo_tag),
               *stage.turn(pitch=0.3), run_time=1.6)
    play_in(scene, t, 3, *stage.turn(yaw=0.9), run_time=3.0)

    # --- 3. Nothing stands still inside; escape is still possible -----------------------------------------------
    beat(scene, t, 3)
    rng = np.random.default_rng(cfg.SEED + 21)
    rr = rng.uniform(r_plus * 1.1, 1.9, 40)
    ph0 = rng.uniform(0, 2 * np.pi, 40)
    hh = rng.uniform(-0.25, 0.25, 40)
    t0 = clock.value
    swept = GlowDots(lambda: np.column_stack([K * rr * np.cos(ph0 + 9.0 * pm.frame_drag_rate(rr, A_SPIN) * (clock.value - t0)),
                                              hh, K * rr * np.sin(ph0 + 9.0 * pm.frame_drag_rate(rr, A_SPIN) * (clock.value - t0))]),
                     cfg.WHITE, radius=0.045)
    swept.presence = 0.0
    stage.add_body(swept)
    swept_tag = chip("co-rotation required", cfg.WHITE, cfg.FONT["body"]).move_to(DOWN * 3.1)
    scene.play(stage.fade(swept, 1.0), FadeIn(swept_tag), run_time=1.0)
    out = Curve(np.array([[K * r * np.cos(0.6 * (r - 1.9)), 0.0, K * r * np.sin(0.6 * (r - 1.9))]
                          for r in np.linspace(1.9, 8.5, 60)]), cfg.GREEN, width=5)
    out.presence = 0.0
    stage.add_body(out)
    scene.wait(3.0)
    escape = chip("escape remains possible", cfg.GREEN, cfg.FONT["body"]).move_to(DOWN * 3.1)
    play_in(scene, t, 4, stage.fade(out, 1.0), fade_through(swept_tag, escape), run_time=1.6)

    # --- 4. The Penrose process -----------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(stage.fade(swept, 0.0), stage.fade(out, 0.0), FadeOut(escape), FadeOut(ergo_tag), *stage.turn(pitch=1.05),
               run_time=1.0)
    stage.drop(swept, out)
    penrose = portrait("penrose", "Roger Penrose", pm.HISTORY["penrose_process"], height=2.2).move_to(LEFT * 6.0 + UP * 1.6)
    scene.play(FadeIn(penrose), run_time=0.7)
    go = Knob(0.0)
    split = np.array([K * 1.75, 0.0, 0.0])
    start_pt = np.array([K * 6.5, 0.0, K * 4.0])

    def incoming():
        u = min(go.value, 1.0)
        return np.array([start_pt * (1 - s) + split * s for s in np.linspace(0, u, 40)])

    def fall():
        u = float(np.clip(go.value - 1.0, 0, 1))
        return np.array([K * (1.75 - (1.75 - r_plus) * s) * np.array([np.cos(-2.2 * s), 0, np.sin(-2.2 * s)]) for s in np.linspace(0, u, 40)])

    def leave():
        u = float(np.clip(go.value - 1.0, 0, 1))
        return np.array([split + s * np.array([K * 5.0, 0, -K * 4.0]) for s in np.linspace(0, u, 40)])

    paths = [Curve(incoming, cfg.GOLD, width=6), Curve(fall, cfg.CORAL, width=6), Curve(leave, cfg.GREEN, width=7)]
    stage.add_body(*paths)
    negative_energy = eq_chip(r"E < 0", cfg.CORAL, cfg.FONT["section"])
    negative_energy.pill.set_fill(cfg.BG, opacity=1.0)
    e_neg = Tag(negative_energy, lambda: split, DOWN * 0.9 + LEFT * 1.0)
    e_out = Tag(eq(r"E_{\text{out}} > E_{\text{in}}", cfg.FONT["section"], cfg.GREEN), split + np.array([K * 5.0, 0, -K * 4.0]),
                RIGHT * 1.6 + UP * 0.2)
    e_neg.presence = e_out.presence = 0.0
    stage.add_overlay(e_neg, e_out)
    scene.play(go.to(stage, 1.0, rate_func=linear), run_time=3.0)
    flash = glow_dot(stage.screen_point(split), cfg.WHITE, 0.15)
    scene.play(FadeIn(flash, scale=2.5), run_time=0.3)
    scene.play(go.to(stage, 2.0, rate_func=smooth), FadeOut(flash), stage.fade(e_neg, 1.0), run_time=3.0)
    play_in(scene, t, 5, stage.fade(e_out, 1.0), run_time=0.8)

    # --- 5. About 29 percent can be extracted -------------------------------------------------------------
    beat(scene, t, 5)
    frac = pm.extractable_fraction(1.0)
    total = RoundedRectangle(width=8.0, height=0.7, corner_radius=0.12, stroke_color=cfg.MUTED, stroke_width=3,
                             fill_color=cfg.PANEL, fill_opacity=0.9).move_to(DOWN * 3.0)
    part = Rectangle(width=8.0 * frac, height=0.62, stroke_width=0, fill_color=cfg.GOLD, fill_opacity=0.9)
    part.align_to(total, LEFT).shift(RIGHT * 0.04).match_y(total)
    pct = txt(f"≈ {fx(round(100 * frac))}% extractable at maximal spin", cfg.FONT["body"], cfg.GOLD).next_to(total, UP, buff=0.25)
    scene.play(FadeOut(penrose), FadeIn(total), run_time=0.6)
    play_in(scene, t, 6, GrowFromEdge(part, LEFT), FadeIn(pct), run_time=1.4)

    # --- 6. Jets ----------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(VGroup(total, part, pct)), *[stage.fade(p, 0.0) for p in paths], stage.fade(e_neg, 0.0),
               stage.fade(e_out, 0.0), stage.fade(grid, 0.0), *stage.turn(pitch=0.25, yaw=0.2), run_time=1.0)
    disk = disk_swirl(stage, clock, r_in=K * 2.4, r_out=K * 6.0, count=520, radius=0.035)
    rng2 = np.random.default_rng(cfg.SEED + 22)
    seeds = rng2.uniform(0, 1, 160)
    wobble = rng2.normal(0, 0.06, (160, 2))

    def jet(sign: float):
        def pts():
            s = (seeds + 0.35 * clock.value) % 1.0
            h = sign * (K * 1.6 + 3.2 * s)
            width = 0.05 + 0.32 * s
            return np.column_stack([wobble[:, 0] * width * 6, h, wobble[:, 1] * width * 6])
        return pts

    jets = [GlowDots(jet(1.0), cfg.CYAN, radius=0.04, alpha=lambda: 0.9 - 0.7 * ((seeds + 0.35 * clock.value) % 1.0)),
            GlowDots(jet(-1.0), cfg.CYAN, radius=0.04, alpha=lambda: 0.9 - 0.7 * ((seeds + 0.35 * clock.value) % 1.0))]
    for body in (*disk, *jets):
        body.presence = 0.0
    stage.add_body(*jets)
    bz = chip("Blandford–Znajek mechanism", cfg.CYAN, cfg.FONT["body"]).move_to(DOWN * 3.1)
    scene.play(*[stage.fade(b, 1.0) for b in (*disk, *jets)], FadeIn(bz), run_time=1.6)
    play_in(scene, t, 7, *stage.turn(yaw=0.7), run_time=6.0)

    # --- 7. How do we know they exist? -------------------------------------------------------------------
    beat(scene, t, 7)
    question = chip("how can we see it?", cfg.GOLD, cfg.FONT["body"]).move_to(UP * 3.1)
    scene.play(FadeIn(question, shift=DOWN * 0.15), run_time=0.6)
    finish(scene, t, stage)
