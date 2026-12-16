"""Scene 02 — Data Alchemist visualises the physics and eduX demonstrates
engineering practice. Each channel's logo heads a panel with a pipe cutaway
or a pump flowsheet. A heat transfer teaser sits below the panels as the
episode moves to three animated transport demonstrations and highlights momentum.
The narrator invites viewers to subscribe for the next episode.
"""

from manim_scenes.lesson_flow import *

LEFT_X, RIGHT_X = -4.02, 4.02


class Scene02Collaboration(Scene):
    def construct(self) -> None:
        play_scene(self)


def channel_card(x: float, name: str, role: str, color: str, logo_file: str) -> Group:
    center = np.array([x, 0.50, 0])
    back = panel(5.58, 4.1, color, 0.94).move_to(center)
    accent = Line(center + [-0.75, 2.05, 0], center + [0.75, 2.05, 0], color=color, stroke_width=6)
    tile = RoundedRectangle(width=1.57, height=1.57, corner_radius=0.15,
                            stroke_width=0, fill_color=WHITE, fill_opacity=1)
    tile.move_to([x - 1.76, 1.63, 0])
    logo = ImageMobject(str(cfg.PROJECT_ROOT / "assets" / "images" / logo_file))
    fit_inside(logo, max_width=1.38, max_height=1.38)
    logo.move_to(tile)
    title = fit_width(txt(name, cfg.FONT["section"], color), 3.22)
    subtitle = fit_width(txt(role, 27, cfg.WHITE), 3.22)
    text = VGroup(title, subtitle).arrange(DOWN, buff=0.17, aligned_edge=LEFT)
    text.move_to([x - 0.76, 1.63, 0], aligned_edge=LEFT)
    return Group(back, accent, tile, logo, text)


def process_sketch() -> VGroup:
    center = np.array([RIGHT_X, 0.04, 0])
    run = Line(center + LEFT * 1.73, center + RIGHT * 1.67, color=cfg.WALL, stroke_width=5)
    driver = pump(center + LEFT * 1.34, 0.37)
    driver[3].set_opacity(0)
    valve = VGroup(*[Triangle(stroke_width=0, fill_color=cfg.CYAN, fill_opacity=1).scale(0.19).rotate(s * PI / 2)
                     for s in (-1, 1)]).arrange(RIGHT, buff=0).move_to(center + RIGHT * 1.18)
    return VGroup(run, driver, valve)


def pillar_icon(kind: str, clock: ValueTracker) -> VGroup:
    """A small live picture for each transport: what is carried from a wall."""
    box = RoundedRectangle(width=3.4, height=2.2, corner_radius=0.16, stroke_color=cfg.MUTED, stroke_width=2,
                           stroke_opacity=0.6, fill_color=cfg.PANEL, fill_opacity=0.9)
    wall = Line(box.get_corner(UL) + RIGHT * 0.12 + DOWN * 0.15, box.get_corner(DL) + RIGHT * 0.12 + UP * 0.15,
                stroke_color=cfg.WALL, stroke_width=8)
    group = VGroup(box, wall)
    alpha = ValueTracker(0.0)      # the live picture's own fade (never FadeIn a live group)
    def x0() -> float:
        return box.get_left()[0] + 0.25

    def cy() -> float:
        return box.get_center()[1]

    if kind == "momentum":
        # the wall slides upward; velocity (parallel to the wall) fades with distance from it
        xs = np.linspace(0.12, 2.7, 8)

        def arrows():
            spread = 0.35 + 0.65 * (0.5 + 0.5 * np.sin(clock.get_value()))
            out = VGroup()
            for x in xs:
                length = 1.7 * float(pm.DIFF.profile(x / (2.9 * spread)))
                if length > 0.12:
                    out.add(Arrow([x0() + x, cy() - length / 2, 0], [x0() + x, cy() + length / 2, 0], buff=0,
                                  stroke_width=8, color=cfg.VEL, max_tip_length_to_length_ratio=0.35,
                                  tip_length=0.18))
            return out.set_opacity(alpha.get_value())
        group.add(live(VGroup(), arrows))
    elif kind == "heat":
        strips = 14

        def glow():
            spread = 0.35 + 0.65 * (0.5 + 0.5 * np.sin(clock.get_value()))
            out = VGroup()
            for k in range(strips):
                frac = (k + 0.5) / strips
                w = 2.9 / strips
                out.add(Rectangle(width=w, height=1.6, stroke_width=0, fill_color=cfg.HEAT,
                                  fill_opacity=0.85 * alpha.get_value() * float(pm.DIFF.profile(frac / spread))).move_to(
                    [x0() + w * (k + 0.5), cy(), 0]))
            return out
        group.add(live(VGroup(), glow))
    else:
        rng = np.random.default_rng(cfg.SEED + 2)
        base = rng.uniform(0, 1, 40) ** 2
        ys = rng.uniform(-0.7, 0.7, 40)

        def dots():
            spread = 0.35 + 0.65 * (0.5 + 0.5 * np.sin(clock.get_value()))
            return VGroup(*[Dot([x0() + 2.9 * b * spread, cy() + 1.25 * y, 0], radius=0.055, color=cfg.CONC,
                                fill_opacity=alpha.get_value()) for b, y in zip(base, ys)])
        group.add(live(VGroup(), dots))
    group.frame, group.alpha = VGroup(box, wall), alpha
    return group


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "02", "Theory meets practice")

    ours = channel_card(LEFT_X, cfg.CHANNEL, "Visualising the physics", cfg.GOLD, "data_alchemist.png")
    theirs = channel_card(RIGHT_X, cfg.PARTNER, "Practical chemical engineering", cfg.CYAN, "edux.png")
    times = txt("×", cfg.FONT["section"], cfg.MUTED).move_to([0, 1.63, 0])
    scene.play(FadeIn(ours, shift=RIGHT * 0.18), FadeIn(theirs, shift=LEFT * 0.18), FadeIn(times), run_time=1.0)
    view = PipeView([LEFT_X, 0.04, 0], 4.2, 0.48, wall=0.09)
    cutaway = view.body()
    schematic = process_sketch()
    play_in(scene, t, 1, FadeIn(cutaway), FadeIn(schematic), run_time=0.8)

    beat(scene, t, 1)
    equipment = txt("Equipment design · Calculations", cfg.FONT["small"], cfg.WHITE)
    fit_width(equipment, 4.85)
    equipment.move_to([RIGHT_X, -0.55, 0])
    platforms = txt("Aspen HYSYS · DWSIM", cfg.FONT["small"], cfg.CYAN)
    fit_width(platforms, 4.85)
    platforms.move_to([RIGHT_X, -1.13, 0])
    scene.play(FadeIn(equipment, shift=UP * 0.1), run_time=0.6)
    scene.wait(1.6)
    scene.play(FadeIn(platforms, shift=UP * 0.1), run_time=0.6)

    beat(scene, t, 2)
    profile = view.profile(parabola, 1.8, 0.28, 7)
    link = VecArrow([-1.0, 0.04, 0], [1.0, 0.04, 0], cfg.GOLD, width=0.09, live=False)
    physics = txt("Viscosity to pressure drop", cfg.FONT["small"], cfg.GOLD)
    fit_width(physics, 4.85)
    physics.move_to([LEFT_X, -0.85, 0])
    scene.play(Create(profile[0]), LaggedStart(*[FadeIn(a) for a in profile.arrows], lag_ratio=0.09),
               run_time=1.1)
    scene.play(Create(profile[2]), FadeIn(link, shift=RIGHT * 0.15), FadeIn(physics), run_time=0.8)
    teaser = txt("Next episode · Heat Transfer", cfg.FONT["small"], cfg.HEAT).move_to([0, -3.42, 0])
    scene.wait(1.2)
    play_in(scene, t, 3, FadeIn(teaser, shift=UP * 0.1), run_time=0.8)

    beat(scene, t, 3)
    clear(scene, teaser, run_time=0.6)
    pulse = ValueTracker(0.0)
    holder = VMobject()
    scene.add(holder)
    holder.add_updater(lambda m, dt: pulse.increment_value(1.3 * dt))
    names = (("momentum", cfg.VEL), ("heat", cfg.HEAT), ("mass", cfg.CONC))
    columns = VGroup()
    for name, color in names:
        icon = pillar_icon(name, pulse)
        title = txt(f"{name.title()} transfer", cfg.FONT["body"], color)
        col = VGroup(title, icon).arrange(DOWN, buff=0.27)
        columns.add(col)
    columns.arrange(RIGHT, buff=0.95).move_to([0, 0.4, 0])
    for col in columns:
        scene.add(col[1][2])
        scene.play(FadeIn(col[0], shift=UP * 0.1), FadeIn(col[1].frame), col[1].alpha.animate.set_value(1.0),
                   run_time=0.8)
        scene.bring_to_front(col[1][2])      # the filled box must not cover its own picture
        scene.wait(0.9)
    focus = glow_frame(columns[0], cfg.VEL, buff=0.22)
    episode = txt("Episode 1", cfg.FONT["small"], cfg.GOLD).next_to(focus, UP, buff=0.19)
    dim = [m.animate.set_opacity(0.6) for col in columns[1:] for m in (col[0], col[1].frame)]
    scene.play(Create(focus), FadeIn(episode), *dim, *[col[1].alpha.animate.set_value(0.6) for col in columns[1:]],
               run_time=1.0)
    finish(scene, t, fill=lambda s: [Indicate(columns[0][0], color=cfg.VEL, scale_factor=1.05)])
