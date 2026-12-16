"""Scene 11 — Two boundary layers. A long hot plate (coral) lies along the
bottom; cool air (gold arrows, "cool air") enters from the left. Air parcels
drift right at the computed Blasius speed u(η) for their height and position
(illustrative scale, laminar flow), so parcels near the plate crawl and those
above race. Velocity profiles (gold arrows) at two stations show the slowed
region; the velocity boundary layer edge (gold line, δ at u = 0.99 U) is
drawn along the plate and visibly thickens downstream. "Now a second layer":
the parcels warm by the computed temperature θ(Pr = 0.7, η). Question:
"Thermal layer: thicker or thinner?" with a countdown. The thermal edge (dashed
coral, θ = 0.01) is drawn: for air it lies just above the velocity edge,
δ_t ≈ 1.15 δ from the model. Finally the temperature profiles at two stations
(sand curves) and heat arrows from the plate, their lengths from the computed
wall gradient θ'(0)/√x: big near the leading edge where the layer is thin,
small downstream. Caption: "thinner layer → steeper gradient → more heat".
"""

from manim_scenes.lesson_flow import *

B = hm.BLASIUS
PR = hm.AIR.prandtl
PLATE = BoundaryPlate(x0=-6.0, y0=-2.3, length=11.4, scale=0.62)
CAP_Y = -3.35
STATIONS = (0.3, 0.95)


class Scene11BoundaryLayers(Scene):
    def construct(self) -> None:
        play_scene(self)


def legend_row(color: str, words: str, dashed: bool = False) -> VGroup:
    if dashed:
        sample = DashedLine(LEFT * 0.45, RIGHT * 0.45, dash_length=0.12, color=color, stroke_width=6)
    else:
        sample = Line(LEFT * 0.45, RIGHT * 0.45, color=color, stroke_width=6)
    return VGroup(sample, txt(words, cfg.FONT["small"], color)).arrange(RIGHT, buff=0.25)


def wall_gradient(xf: float) -> float:
    """|∂θ/∂y| at the wall in screen units: θ'(0) / (scale √x)."""
    d = 1e-3
    slope = (1.0 - float(B.theta(PR, d))) / d
    return slope / (PLATE.scale * math.sqrt(xf))


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "11", "Two boundary layers")
    clock = Knob(0.0)
    warm = Knob(0.0)
    plate = PLATE.plate()
    hot = txt("hot plate", cfg.FONT["small"], cfg.HOT).move_to([-0.3, CAP_Y, 0])
    inflow = VGroup(*[VecArrow([-7.4, y, 0], [-6.3, y, 0], cfg.VEL, width=0.07, tip_len=0.22)
                      for y in (-1.6, -0.6, 0.4, 1.4)])
    cool = txt("cool air", cfg.FONT["small"], cfg.COLD).next_to(inflow, UP, buff=0.2)

    rng = np.random.default_rng(cfg.SEED + 111)
    n = 70
    px = rng.uniform(0, 1, n)
    py = rng.uniform(0.12, 4.0, n)
    state = {"t": 0.0}

    def parcels_build():
        now = clock()
        dt, state["t"] = now - state["t"], now
        xf = np.maximum(px, 0.02)
        eta = py / (PLATE.scale * np.sqrt(xf))
        px[:] = (px + 0.11 * dt * B.u(eta)) % 1.0
        theta = B.theta(PR, eta) * warm()
        group = VGroup()
        for x, y, th in zip(px, py, theta):
            group.add(Dot([PLATE.x0 + x * PLATE.length, PLATE.y0 + y, 0], radius=0.075,
                          color=temp_color(float(th)), fill_opacity=0.9))
        return group

    parcels = live(VGroup(), parcels_build)
    drive(parcels, clock, 1.0)
    scene.add(parcels)
    scene.play(FadeIn(plate), FadeIn(hot), *[a.grow_in() for a in inflow], FadeIn(cool), FadeIn(parcels), run_time=1.2)
    cue(scene, t, beat_time(scene, 1) - 0.01)

    # --- 1. the velocity boundary layer thickens downstream ------------------------------------------------------------------------------
    beat(scene, t, 1)
    profiles = VGroup()
    for xf in STATIONS:
        top = 1.25 * PLATE.scale * B.eta99 * math.sqrt(xf)
        base = PLATE.p(xf, 0)
        rows = VGroup()
        for k in range(1, 7):
            y = top * k / 6
            u = float(B.u(y / (PLATE.scale * math.sqrt(xf))))
            rows.add(VecArrow(base + UP * y, base + UP * y + RIGHT * 0.95 * max(u, 0.02), cfg.VEL, width=0.045,
                              tip_len=0.16, glow=False))
        stem = Line(base, base + UP * top, color=cfg.MUTED, stroke_width=2)
        profiles.add(VGroup(stem, rows))
    for prof in profiles:
        scene.play(Create(prof[0]), *[a.grow_in() for a in prof[1]], run_time=1.0)
    v_edge = PLATE.edge(B.eta99, cfg.VEL, 6)
    legend_v = legend_row(cfg.VEL, "velocity layer").move_to([3.9, 2.75, 0], aligned_edge=LEFT).shift(LEFT * 1.0)
    scene.play(Create(v_edge), FadeIn(legend_v), run_time=2.2)
    thick = caption("the slowed region grows thicker downstream", cfg.VEL, cfg.FONT["body"], CAP_Y)
    scene.play(FadeOut(hot), run_time=0.3)
    scene.play(FadeIn(thick), run_time=0.5)
    cue(scene, t, beat_time(scene, 2) - 0.01)

    # --- 2. the thermal layer: predict thicker or thinner -----------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(thick), FadeOut(profiles), run_time=0.6)
    second = caption("the air warmed by the plate", cfg.TEMP, cfg.FONT["body"], CAP_Y)
    scene.play(warm.to(parcels, 1.0), FadeIn(second), run_time=3.0)
    ask = txt("thicker or thinner?", cfg.FONT["section"], cfg.GOLD).move_to([-2.4, 2.7, 0])
    sub = txt("thermal layer vs velocity layer", cfg.FONT["small"], cfg.MUTED).next_to(ask, DOWN, buff=0.2)
    scene.play(FadeIn(ask), FadeIn(sub), run_time=0.7)
    countdown(scene, [3.0, 1.75, 0], 3)
    cue(scene, t, beat_time(scene, 3) - 0.01)

    # --- 3. for air, almost the same -------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    t_edge = PLATE.edge(B.eta_t99(PR), cfg.HOT, 6, dashed=True)
    legend_t = legend_row(cfg.HOT, "thermal layer", dashed=True).next_to(legend_v, DOWN, buff=0.25, aligned_edge=LEFT)
    scene.play(FadeOut(ask), FadeOut(sub), FadeOut(second), run_time=0.5)
    bands = thermal_bands(PLATE, PR)
    scene.add(bands)
    scene.bring_to_front(parcels, v_edge)
    scene.play(FadeIn(bands), Create(t_edge), FadeIn(legend_t), run_time=2.0)
    same = boxed(eq(rf"\text{{air:}}\ \ \delta_t \approx {fx(B.thickness_ratio(PR), 2)}\,\delta", cfg.FONT["label"], cfg.RESULT))
    same.move_to([-3.2, 2.6, 0])
    scene.play(FadeIn(same, scale=1.05), run_time=0.7)
    alike = caption("momentum and heat spread at similar rates in air", cfg.WHITE, cfg.FONT["body"], CAP_Y)
    play_in(scene, t, 4, FadeIn(alike), run_time=0.6)

    # --- 4. thinner layer → steeper wall gradient → more heat --------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(alike), parcels.animate.set_opacity(0.3), run_time=0.6)
    g_ref = wall_gradient(STATIONS[0])
    heats = VGroup(*[heat_arrow(PLATE.p(xf, 0), PLATE.p(xf, 0) + UP * min(1.3 * wall_gradient(xf) / g_ref, 1.7), 0.09)
                     for xf in (0.08, 0.2, 0.35, 0.5, 0.65, 0.8, 0.95)])
    scene.add(*heats)
    scene.play(*[h.grow_in() for h in heats], run_time=1.4)
    rule = caption("thinner layer → steeper gradient → more heat", cfg.HEAT, cfg.FONT["body"], CAP_Y)
    scene.play(FadeIn(rule), run_time=0.6)
    finish(scene, t, fill=lambda s: [Indicate(heats[0], color=cfg.HEAT, scale_factor=1.05)])
