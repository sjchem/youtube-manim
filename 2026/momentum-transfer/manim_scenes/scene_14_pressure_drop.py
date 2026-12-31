"""Scene 14 — Three pipe gauges fall while the inlet and outlet velocities
stay equal. The diagram gives way to a rotating 3D fluid cylinder. A blue
arrow pushes on the upstream face and orange arrows oppose it along the wall.
Their balance leads to one design equation, ΔP = 4Lτ_w/D. In the example pipe,
a wall stress of 4 Pa accounts for a pressure drop of 16 kPa. A cross-section
coloured by computed viscous dissipation highlights where the fluid warms,
and a thermometer shows the small temperature rise, around 0.008 °C.
"""

from manim_scenes.lesson_flow import *

P = pm.PIPE
V = PipeView([0, 0.3, 0], 12.4, 1.35)


class Scene14PressureDrop(Scene):
    def construct(self) -> None:
        play_scene(self)


def heat_disc(center, radius: float, rings: int = 28) -> VGroup:
    """A cross-section shaded by the computed dissipation μ(du/dr)², normalised at the wall."""
    peak = float(P.dissipation(P.radius))
    group = VGroup()
    for k in range(rings, 0, -1):
        r = k / rings
        level = float(P.dissipation(r * P.radius)) / peak
        group.add(Circle(radius=radius * r, stroke_width=0, fill_color=mu.mix(cfg.PANEL, cfg.HEAT, level),
                         fill_opacity=1).move_to(center))
    rim = Circle(radius=radius, stroke_color=cfg.WALL, stroke_width=10, fill_opacity=0).move_to(center)
    group.add(rim)
    return group


def pressure_forces():
    """The net pressure force acts at the end, while shear acts along the skin."""
    stage = Stage(at=[0.35, 0.1, 0], yaw=0.46, pitch=0.16, distance=24)
    left, right, radius = -3.2, 4.1, 1.12
    axis = (1, 0, 0)
    angles = np.linspace(0, TAU, 25)

    def point(x, angle, r=radius):
        return [x, r * np.cos(angle), r * np.sin(angle)]

    shell = [Face([point(left, a), point(right, a), point(right, b), point(left, b)],
                  cfg.GEOM, opacity=0.18, edge_opacity=0)
             for a, b in zip(angles[:-1], angles[1:])]
    rim = [Hoop([x, 0, 0], radius, color, axis=axis, width=8, stripes=0)
           for x, color in ((left, cfg.PRESSURE), (right, cfg.WALL))]
    skin = [Segment(point(left, a), point(right, a), cfg.GEOM, 1.4, 0.35)
            for a in angles[:-1:3]]
    face = Disc([left - 0.015, 0, 0], radius, cfg.PRESSURE, normal=axis, opacity=0.43)
    stage.add_body(*shell, *skin, *rim, face)
    push = Vector([left - 2.15, 0, 0], [left, 0, 0], cfg.PRESSURE, width=0.20, tip=0.47)
    drag = [Vector(point(x + 0.82, a, radius + 0.02), point(x - 0.46, a, radius + 0.02),
                   cfg.FLUX, width=0.12, tip=0.30)
            for x in (-1.9, 0.25, 2.38) for a in (0.50, 2.04)]
    for arrow in (push, *drag):
        arrow.presence = 0
    stage.add_overlay(push, *drag)
    return stage, push, drag


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "14", "The physics of pressure drop")
    clock = Knob(0.0)
    holder = VMobject()
    drive(holder, clock, 1.0)
    scene.add(holder)

    # --- 0. the puzzle: same speed in and out, yet pressure falls ---------------------------------------------------------------------
    body = V.body()
    scene.play(FadeIn(body), run_time=0.6)
    dots = V.tracers(clock, parabola, 1.6, rows=7, per_row=10, seed=14)
    scene.add(dots)
    speeds = VGroup(*[VecArrow(V.p(xf, 0) + LEFT * 0.7, V.p(xf, 0) + RIGHT * 0.7, cfg.VEL, width=0.12, live=False)
                      for xf in (0.09, 0.91)])
    same = txt("same speed in and out", cfg.FONT["body"], cfg.VEL).move_to([0, -1.75, 0])
    scene.play(FadeIn(speeds), FadeIn(same), run_time=0.8)
    scene.wait(1.6)
    gauges = VGroup()
    for xf in (0.15, 0.45, 0.75):
        g = Gauge(V.p(xf, 1) + UP * 0.95, lambda xf=xf: P.pressure_drop * (1 - xf) + 0.12 * P.pressure_drop,
                  1.12 * P.pressure_drop, radius=0.6)
        stem = Line(V.p(xf, 1), V.p(xf, 1) + UP * 0.35, stroke_color=cfg.WALL, stroke_width=6)
        gauges.add(VGroup(stem, g))
    scene.play(LaggedStart(*[FadeIn(g) for g in gauges], lag_ratio=0.3), run_time=1.2)
    falls = txt("pressure falls", cfg.FONT["body"], cfg.PRESSURE).next_to(gauges[2], RIGHT, buff=0.3)
    scene.play(FadeIn(falls), run_time=0.5)
    ask = txt("Where does it go?", cfg.FONT["section"], cfg.ANCHOR).move_to([0, -2.75, 0])
    scene.wait(1.4)
    play_in(scene, t, 1, FadeIn(ask, shift=UP * 0.1), run_time=0.7)

    # --- 1. pressure on the end face, drag on the curved wall
    beat(scene, t, 1)
    dots.clear_updaters()
    for g in gauges:
        g[1].needle.clear_updaters()
    clear(scene, holder, run_time=0.6)
    stage, push, drag = pressure_forces()
    show(scene, stage, 0.8)
    push_label = txt("Pressure pushes the end face", cfg.FONT["body"], cfg.PRESSURE).move_to([-3.95, 2.7, 0])
    drag_label = txt("The wall drags all along the pipe", cfg.FONT["body"], cfg.FLUX).move_to([3.5, 2.7, 0])
    fit_width(push_label, 5.5)
    fit_width(drag_label, 6.1)
    scene.wait(1.2)
    scene.play(stage.fade(push, 1.0), FadeIn(push_label), run_time=0.8)
    scene.wait(2.6)
    scene.play(*[stage.fade(arrow, 1.0) for arrow in drag], FadeIn(drag_label), run_time=1.0)
    play_in(scene, t, 2, *stage.turn(yaw=0.70, pitch=0.26), run_time=2.9)

    # --- 2. the balanced forces and the design relation
    beat(scene, t, 2)
    steady = txt("Steady flow · The forces balance", cfg.FONT["section"], cfg.BAL).move_to([0, 2.8, 0])
    scene.play(FadeOut(push_label), FadeOut(drag_label), run_time=0.4)
    scene.play(FadeIn(steady), *stage.turn(yaw=0.54, pitch=0.20), run_time=1.8)
    result = boxed(eq([r"\Delta P", "=", r"\frac{4 L\, \tau_w}{D}"], cfg.FONT["section"])).move_to([0, -2.35, 0])
    paint(result.body, {0: cfg.PRESSURE, 2: cfg.FLUX})
    scene.wait(1.5)
    play_in(scene, t, 3, FadeIn(result, shift=UP * 0.1), run_time=0.9)

    # --- 3. our pipe: 16 kPa over 100 m → 4 Pa on a very large wall ------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, stage, 0.6, FadeOut(steady), FadeOut(result))
    pipe = V.body()
    scene.play(FadeIn(pipe), run_time=0.5)
    dimensions = txt(f"{fx(P.length)} m long · {fx(P.diameter * 100)} cm diameter", cfg.FONT["body"], cfg.GEOM)
    dimensions.move_to([0, -1.85, 0])
    pressure = txt(f"{fx(P.kpa)} kPa pressure drop", cfg.FONT["section"], cfg.PRESSURE).move_to([0, 2.6, 0])
    scene.play(FadeIn(pressure), FadeIn(dimensions), run_time=0.8)
    answer = boxed(txt(f"{fx(P.wall_stress)} Pa at the wall", cfg.FONT["section"], cfg.FLUX), cfg.FLUX)
    answer.move_to([0, -2.95, 0])
    scene.wait(0.8)
    scene.play(FadeIn(answer, scale=1.05), run_time=0.8)
    glow = VGroup(*[glow_frame(slab, cfg.FLUX, buff=0.05) for slab in pipe.walls[::2]])
    large = txt("a small stress on a very large wall", cfg.FONT["body"], cfg.FLUX).move_to([0, 0.3, 0])
    scene.wait(0.6)
    play_in(scene, t, 4, FadeIn(glow), FadeIn(large), run_time=0.8)

    # --- 4. the energy: heating strongest near the wall ----------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.6)
    disc = heat_disc([-3.6, 0.1, 0], 2.3)
    scene.play(FadeIn(disc[-1]), run_time=0.5)
    scene.play(LaggedStart(*[FadeIn(c) for c in disc[:-1]], lag_ratio=0.03), run_time=1.6)
    scene.bring_to_front(disc[-1])
    words_ = VGroup(txt("friction", cfg.FONT["section"], cfg.FLUX), txt("↓", cfg.FONT["section"], cfg.MUTED),
                    txt("internal energy", cfg.FONT["section"], cfg.HEAT)).arrange(DOWN, buff=0.2).move_to([3.4, 1.3, 0])
    scene.play(FadeIn(words_, shift=UP * 0.1), run_time=0.8)
    near = txt("heating strongest near the wall", cfg.FONT["body"], cfg.HEAT).move_to([3.4, -1.0, 0])
    centre = txt("none at the centre", cfg.FONT["small"], cfg.MUTED).move_to([3.4, -1.65, 0])
    section = txt("cross-section, computed", cfg.FONT["tiny"], cfg.MUTED).next_to(disc, DOWN, buff=0.25)
    scene.wait(1.0)
    scene.play(FadeIn(near), FadeIn(section), run_time=0.6)
    play_in(scene, t, 5, FadeIn(centre), run_time=0.5)

    # --- 5. only a tiny warming --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(words_, near, centre)), run_time=0.5)
    warm = Knob(0.0)
    tube = RoundedRectangle(width=0.4, height=3.0, corner_radius=0.2, stroke_color=cfg.WHITE, stroke_width=3,
                            fill_color=cfg.PANEL, fill_opacity=1).move_to([0.6, 0.95, 0])
    bulb = Circle(radius=0.34, stroke_color=cfg.WHITE, stroke_width=3, fill_color=cfg.HEAT, fill_opacity=1)
    bulb.move_to(tube.get_bottom() + DOWN * 0.15)
    mercury = live(VGroup(), lambda: Rectangle(width=0.2, height=0.35 + 0.12 * warm(), stroke_width=0, fill_color=cfg.HEAT,
                                               fill_opacity=1).move_to(tube.get_bottom() + UP * (0.175 + 0.06 * warm())))
    scene.play(FadeIn(tube), FadeIn(bulb), run_time=0.5)
    scene.add(mercury)
    value = readout(r"\Delta T \approx", lambda: P.warming * warm(), 3, "°C", cfg.HEAT, size=48)
    value.move_to([4.3, 1.7, 0])
    scene.play(FadeIn(value), run_time=0.4)
    scene.play(warm.to(holder, 1.0, rate_func=linear), run_time=3.4)
    scene.wait(1.2)
    mercury.clear_updaters()
    closing = boxed(VGroup(txt("Mechanical energy", cfg.FONT["body"], cfg.PRESSURE),
                           txt("↓", cfg.FONT["body"], cfg.MUTED),
                           txt("Internal energy", cfg.FONT["body"], cfg.HEAT)).arrange(DOWN, buff=0.15))
    fit_width(closing, 6.2)
    closing.move_to([4.3, -1.3, 0])
    scene.play(FadeIn(closing, scale=1.04), run_time=0.8)
    finish(scene, t, fill=lambda s_: [Indicate(closing, color=cfg.HEAT, scale_factor=1.03)])
