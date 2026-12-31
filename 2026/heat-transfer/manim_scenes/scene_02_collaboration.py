"""Scene 02 — Theory meets practice, again. The two channel cards (logos,
"Visualising the physics" and "Practical chemical engineering") return; the eduX
card lists equipment design and Aspen HYSYS · DWSIM. A recap panel replays
Episode 1: a sliding wall spreads gold velocity arrows into a fluid (momentum
diffusion, the erfc profile) with "Episode 1 · momentum". Then three live
pillars — momentum, heat, mass — spread from a wall; the heat pillar is framed
"Episode 2" while the others dim, and a path chip reads
"molecules → conduction & convection → heat exchangers".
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
    subtitle = fit_width(txt(role, 30, cfg.WHITE), 3.3)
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
                length = 1.7 * float(hm.erfc(x / (2.9 * spread)))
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
                                  fill_opacity=0.85 * alpha.get_value() * float(hm.erfc(frac / spread))).move_to(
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
    why = txt("Why the equations work", cfg.FONT["small"], cfg.GOLD)
    fit_width(why, 4.85)
    why.move_to([LEFT_X, -0.3, 0])
    play_in(scene, t, 1, FadeIn(why, shift=UP * 0.1), run_time=0.8)

    # --- 1. eduX: how engineers use them ---------------------------------------------------------------------
    beat(scene, t, 1)
    equipment = txt("Equipment design · Calculations", cfg.FONT["small"], cfg.WHITE)
    fit_width(equipment, 4.85)
    equipment.move_to([RIGHT_X, -0.3, 0])
    platforms = txt("Aspen HYSYS · DWSIM", cfg.FONT["small"], cfg.CYAN)
    fit_width(platforms, 4.85)
    platforms.move_to([RIGHT_X, -0.9, 0])
    scene.play(FadeIn(equipment, shift=UP * 0.1), run_time=0.6)
    scene.wait(1.4)
    scene.play(FadeIn(platforms, shift=UP * 0.1), run_time=0.6)

    # --- 2. episode one recap: momentum spreads from a sliding wall --------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.6)
    pulse = ValueTracker(0.0)
    holder = VMobject()
    scene.add(holder)
    holder.add_updater(lambda m, dt: pulse.increment_value(1.1 * dt))
    recap = pillar_icon("momentum", pulse)
    recap.scale(1.6).move_to([0, 0.1, 0])
    label = txt("Episode 1 · momentum transfer", cfg.FONT["body"], cfg.VEL).next_to(recap, UP, buff=0.35)
    scene.add(recap[2])
    scene.play(FadeIn(label, shift=DOWN * 0.1), FadeIn(recap.frame), recap.alpha.animate.set_value(1.0), run_time=0.9)
    scene.bring_to_front(recap[2])
    words = txt("fast layers hand momentum to slow ones", cfg.FONT["small"], cfg.WHITE).next_to(recap, DOWN, buff=0.4)
    fit_width(words, 9)
    scene.wait(1.2)
    scene.play(FadeIn(words, shift=UP * 0.1), run_time=0.7)
    outcomes = txt("viscosity · velocity profiles · pressure drop", cfg.FONT["small"], cfg.MUTED)
    fit_width(outcomes, 9)
    outcomes.move_to(words)
    scene.wait(2.6)
    scene.play(fade_through(words, outcomes), run_time=0.8)
    scene.remove(words)

    # --- 3. today: the second pillar ------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(label), FadeOut(outcomes), FadeOut(recap.frame), recap.alpha.animate.set_value(0.0), run_time=0.6)
    scene.remove(recap)
    names = (("momentum", cfg.VEL), ("heat", cfg.HEAT), ("mass", cfg.CONC))
    columns = VGroup()
    for name, color in names:
        icon = pillar_icon(name, pulse)
        title = txt(f"{name.title()} transfer", cfg.FONT["body"], color)
        columns.add(VGroup(title, icon).arrange(DOWN, buff=0.27))
    columns.arrange(RIGHT, buff=0.95).move_to([0, 0.55, 0])
    for col in columns:
        scene.add(col[1][2])
        scene.play(FadeIn(col[0], shift=UP * 0.1), FadeIn(col[1].frame), col[1].alpha.animate.set_value(1.0),
                   run_time=0.7)
        scene.bring_to_front(col[1][2])
        scene.wait(0.4)
    focus = glow_frame(columns[1], cfg.HEAT, buff=0.22)
    episode = txt("Episode 2", cfg.FONT["small"], cfg.HEAT).next_to(focus, UP, buff=0.19)
    others = [columns[0], columns[2]]
    dim = [m.animate.set_opacity(0.55) for col in others for m in (col[0], col[1].frame)]
    scene.play(Create(focus), FadeIn(episode), *dim, *[col[1].alpha.animate.set_value(0.5) for col in others],
               run_time=1.0)
    path = txt("molecules → conduction & convection → heat exchangers", cfg.FONT["small"], cfg.WHITE)
    fit_width(path, 13)
    path.move_to([0, -2.75, 0])
    scene.play(FadeIn(path, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(columns[1][0], color=cfg.HEAT, scale_factor=1.05)])
