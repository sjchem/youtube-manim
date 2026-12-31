"""Sequence 04 — the falling Moon. The Moon moves along its orbit beside a
dashed straight line, the path it would take with no gravity; the gap between
them is the Moon's fall, drawn as a short amber drop. Newton's cannon on a
raised, faceted mountain above a texture-lit 3D Earth: four computed
trajectories (GM = 1, fired at 62, 79, 89 and 100 percent of circular speed)
land farther around the Earth until the last closes into an orbit. Short
trail segments sort in depth; a shaded projectile follows each integration. The algebra:
G M m / r² = m a, the two m's cancel in red, and a = G M / r² is boxed. Air
and no air: on Earth a feather lags behind a hammer; on the Moon (Apollo 15,
1971) they fall together and land at the same moment. Newton's successes as
four animated 3D vignettes with green checks: a textured planet on an
elliptical orbit, a textured Moon eclipsing a luminous Sun, a globe within
exaggerated tidal bulges, and a comet with a tapered tail pointing away from
the Sun. Finally the Sun and the Earth far apart
(150 million km): a dashed amber line with a question mark asks what carries
the pull.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *
from manim_scenes.celestial import TexturedGlobe, split_trail, sample_path


class Scene04FallingMoon(Scene):
    def construct(self) -> None:
        play_scene(self)


def hammer(scale: float = 1.0) -> VGroup:
    handle = RoundedRectangle(width=0.12, height=0.9, corner_radius=0.05, stroke_width=0, fill_color="#9C6B3F",
                              fill_opacity=1)
    head = RoundedRectangle(width=0.55, height=0.2, corner_radius=0.05, stroke_width=0, fill_color=cfg.METAL,
                            fill_opacity=1).move_to(handle.get_top() + DOWN * 0.05)
    return VGroup(handle, head).scale(scale)


def feather(scale: float = 1.0) -> VGroup:
    vane = Ellipse(width=0.3, height=1.0, stroke_width=0, fill_color=cfg.WHITE, fill_opacity=0.9)
    shaft = Line(vane.get_bottom() + DOWN * 0.15, vane.get_top(), stroke_color=cfg.MUTED, stroke_width=3)
    return VGroup(vane, shaft).rotate(0.4).scale(scale)


def newton_examples(xs):
    """Four deliberately small models with actual depth and quiet live motion."""
    stages = [Stage(at=[x, .55, 0], yaw=.12, pitch=.48) for x in xs]
    planets, eclipse, tides, comet = stages

    # The star is at a focus of an ellipse; equal-time motion is obtained by
    # solving Kepler's equation, rather than sliding uniformly round a drawing.
    a, e = 1.30, .32
    b = a*np.sqrt(1-e*e)
    def elliptical_point(mean, a=a, e=e, b=b):
        E = mean
        for _ in range(5):
            E -= (E-e*np.sin(E)-mean)/(1-e*np.cos(E))
        return np.array([a*np.cos(E), 0., b*np.sin(E)])
    phase = np.linspace(0, TAU, 161)
    orbit = np.column_stack([a*np.cos(phase), np.zeros(len(phase)), b*np.sin(phase)])
    split_trail(planets, orbit, cfg.SPACETIME, width=2.2, opacity=.65, chunks=24)
    star = TexturedGlobe([a*e, 0, 0], .25, sun=True)
    planets.add_body(Halo(star, cfg.GOLD, reach=2.1, peak=.09), star,
                     TexturedGlobe(lambda: elliptical_point(.45*planets.clock+.5), .18,
                                   spin=lambda: .05*planets.clock))

    # Real lunar surface, dark on the observer's side during a solar eclipse.
    # The two bodies are arranged along the line of sight, not on one plane.
    eclipse.pitch, eclipse.yaw = 0., 0.
    sun = TexturedGlobe(ORIGIN, .72, sun=True)
    eclipse.add_body(Halo(sun, cfg.GOLD, reach=1.65, peak=.055), sun,
                     TexturedGlobe(lambda: [.10+.025*np.sin(.18*eclipse.clock), .025, 1.],
                                   .635, moon=True, light=(0.,0.,-1.)))

    # An exaggerated, transparent 3D tide envelope surrounds a textured globe.
    tides.pitch = .25
    tide_angles = np.linspace(0, TAU, 73)
    for latitude in (-.65, 0., .65):
        ring = np.column_stack([1.01*np.cos(tide_angles)*np.cos(latitude),
                                .60*np.full(len(tide_angles), np.sin(latitude)),
                                .60*np.sin(tide_angles)*np.cos(latitude)])
        split_trail(tides, ring, cfg.CYAN, width=1.5, opacity=.25, chunks=12)
    for longitude in np.linspace(0, PI, 6, endpoint=False):
        ring = np.column_stack([1.01*np.cos(tide_angles), .60*np.sin(tide_angles)*np.cos(longitude),
                                .60*np.sin(tide_angles)*np.sin(longitude)])
        split_trail(tides, ring, cfg.CYAN, width=1.3, opacity=.2, chunks=12)
    tides.add_body(TexturedGlobe(ORIGIN, .49, spin=lambda: .025*tides.clock),
                   TexturedGlobe([1.38,0,0], .115, moon=True))

    # A comet's ion tail points away from its star, not along its orbit.
    comet.pitch = .38
    comet_a, comet_e = 1.20, .67
    comet_b = comet_a*np.sqrt(1-comet_e**2)
    comet_orbit = np.column_stack([comet_a*np.cos(phase), np.zeros(len(phase)), comet_b*np.sin(phase)])
    split_trail(comet, comet_orbit, cfg.SPACETIME, width=1.7, opacity=.40, chunks=24)
    comet_sun = TexturedGlobe([comet_a*comet_e, 0, 0], .135, sun=True)
    comet.add_body(Halo(comet_sun, cfg.GOLD, reach=2., peak=.07), comet_sun)
    def nucleus():
        # Advance mean anomaly monotonically; the comet follows its ellipse
        # in one direction, with the appropriate slower motion near aphelion.
        mean = 2.30 + .16*comet.clock
        angle = mean
        for _ in range(6):
            angle -= (angle-comet_e*np.sin(angle)-mean)/(1-comet_e*np.cos(angle))
        return np.array([comet_a*np.cos(angle), 0., comet_b*np.sin(angle)])
    core = Ball(nucleus, .065, cfg.WHITE)
    comet.add_body(Halo(core, cfg.CYAN, reach=2.4, peak=.09), core)
    for k in range(9):
        fraction = k/9
        def tail(fraction=fraction):
            p = nucleus(); away = p-comet_sun.where(); away /= np.linalg.norm(away)
            return np.array([p+away*(.035+.45*fraction), p+away*(.035+.45*(fraction+1/9))])
        comet.add_body(Curve(tail, cfg.CYAN, width=8*(1-fraction)+1,
                             opacity=.48*(1-fraction), glow=True))
    return stages


def play_scene(scene: Scene) -> None:
    t = start(scene, "04")
    clock = Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    drive(motor, clock, 1.0)

    # --- 0. The Moon is always falling --------------------------------------------------------------------
    centre = LEFT * 3.4 + DOWN * 1.6
    R = 4.2
    earth = earth_globe(centre, 0.9)
    orbit = Arc(radius=R, start_angle=PI / 2 + 0.55, angle=-1.5, stroke_color=cfg.SPACETIME, stroke_width=4).shift(centre)
    top = centre + UP * R
    tangent = DashedLine(top + LEFT * 2.2, top + RIGHT * 5.0, stroke_color=cfg.MUTED, stroke_width=3, dash_length=0.15)
    moon = moon_disc(top, 0.3)
    a = 0.9
    on_orbit = centre + R * np.array([np.cos(PI / 2 - a), np.sin(PI / 2 - a), 0])
    fall = VecArrow(np.array([on_orbit[0], top[1], 0]), on_orbit + UP * 0.12, cfg.FORCE, width=0.08, tip_len=0.24)
    fall_label = txt("falling", cfg.FONT["small"], cfg.FORCE).next_to(fall.body, RIGHT, buff=0.25)
    scene.play(FadeIn(earth), Create(orbit), FadeIn(moon), run_time=1.2)
    scene.play(Create(tangent), run_time=0.8)
    ghost = moon.copy().set_opacity(0.3).move_to([on_orbit[0], top[1], 0])
    scene.play(MoveAlongPath(moon, Arc(radius=R, start_angle=PI / 2, angle=-a).shift(centre)), FadeIn(ghost),
               run_time=2.4, rate_func=linear)
    play_in(scene, t, 1, fall.grow_in(), FadeIn(fall_label), run_time=0.8)

    # --- 1. Newton's cannon --------------------------------------------------------------------------------
    beat(scene, t, 1)
    retire(scene, fall)
    scene.play(FadeOut(Group(earth, orbit, tangent, moon, ghost, fall_label)), run_time=0.7)
    # The deliberately tall mountain separates the launch point from the
    # limb; the smaller globe leaves space around the entire computed orbit.
    unit, launch_radius = 1.95, 1.43
    cannon = Stage(at=UP*.15 + LEFT*.25, yaw=.28, pitch=.16)
    planet = TexturedGlobe(ORIGIN, unit)
    cannon.add_body(planet)
    angles = np.linspace(0, TAU, 9)[:-1]
    lower = np.column_stack([.32*np.cos(angles), np.full(8, unit*.975), .27*np.sin(angles)])
    upper = np.column_stack([.055*np.cos(angles), np.full(8, unit*launch_radius-.045), .055*np.sin(angles)])
    vertices = np.vstack([lower, upper])
    faces = [list(range(8)), list(range(8,16))] + [[k,(k+1)%8,(k+1)%8+8,k+8] for k in range(8)]
    cannon.add_body(Solid(vertices, faces, "#8B949B", edge="#586A78"))
    # A lit cylindrical barrel is tangent to the circular launch orbit.
    cannon.add_body(Drum([-.095, unit*launch_radius, 0], .065, .095,
                         "#A4B5C4", axis=(1,0,0), stripe="#7B8C9C", sectors=2))
    show(scene, cannon, .9)
    paths = []
    for v, colour in ((0.62, cfg.WHITE), (0.79, cfg.WHITE), (0.89, cfg.CYAN), (1.0, cfg.GREEN)):
        pts = pm.cannon_path(v, r0=launch_radius)
        world = unit*np.column_stack([pts, np.zeros(len(pts))])
        progress = Knob(0.)
        trail = split_trail(cannon, world, colour, width=3.5, progress=progress)
        ball = Ball(lambda points=world, knob=progress: sample_path(points, knob()), .065, cfg.WHITE)
        cannon.add_body(ball)
        run = 1.1 if v < .95 else 2.6
        scene.play(progress.to(cannon, 1., rate_func=linear), run_time=run)
        paths.extend(trail)
        if v < .95:
            cannon.drop(ball)
            scene.wait(1.6 if v < .8 else 1.2)
            for arc in trail:
                arc.opacity = .30
        else:
            # Keep the successful projectile in motion during the narration.
            epoch = cannon.clock
            ball.pos = lambda points=world, epoch=epoch: sample_path(points, ((cannon.clock-epoch)/12.) % 1.)
    in_orbit = chip("in orbit", cfg.GREEN, cfg.FONT["body"]).move_to(RIGHT * 5.2 + UP * 2.6)
    play_in(scene, t, 2, FadeIn(in_orbit, shift=UP * 0.15), run_time=0.8)

    # --- 2. The falling mass cancels ---------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, cannon, .7, FadeOut(in_orbit))
    second = eq(["F", "=", "m", "a"], cfg.FONT["title"]).move_to(UP * 2.2)
    paint(second, {0: cfg.FORCE, 2: cfg.MATTER})
    scene.play(Write(second), run_time=1.2)
    scene.wait(1.4)
    combined = eq([r"{G M", "m", r"\over", r"r^2}", "=", "m", "a"], cfg.FONT["title"]).move_to(UP * 0.2)
    paint(combined, {1: cfg.MATTER, 5: cfg.MATTER})
    scene.play(FadeIn(combined, shift=DOWN * 0.15), run_time=1.0)
    scene.wait(1.6)
    cuts = VGroup(cancel(combined[1]), cancel(combined[5]))
    scene.play(Create(cuts), run_time=0.8)
    scene.wait(1.0)
    result = boxed(eq(["a", "=", r"{G M", r"\over", r"r^2}"], cfg.FONT["title"])).move_to(DOWN * 2.3)
    play_in(scene, t, 3, FadeIn(result, scale=1.05), run_time=1.0)

    # --- 3. Hammer and feather -------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(second, combined, cuts, result)), run_time=0.7)
    panels = VGroup(panel(6.4, 5.6), panel(6.4, 5.6)).arrange(RIGHT, buff=0.6).move_to(UP * 0.25)
    titles = VGroup(chip("Earth: with air", cfg.EARTH_GREEN, cfg.FONT["small"]),
                    chip(f"Moon, {pm.HISTORY['apollo15']}", cfg.MUTED, cfg.FONT["small"]))
    for tag, box in zip(titles, panels):
        tag.move_to(box.get_top() + DOWN * 0.45)
    floors = VGroup(*[Line(box.get_corner(DL) + UP * 0.5 + RIGHT * 0.3, box.get_corner(DR) + UP * 0.5 + LEFT * 0.3,
                           stroke_color=col, stroke_width=6) for box, col in zip(panels, (cfg.EARTH_GREEN, "#9AA8B2"))])
    drops = []
    for box in panels:
        h = hammer(1.0).move_to(box.get_center() + LEFT * 1.1 + UP * 1.2)
        f = feather(1.0).move_to(box.get_center() + RIGHT * 1.1 + UP * 1.2)
        drops.append((h, f))
    scene.play(FadeIn(panels), FadeIn(titles), FadeIn(floors), *[FadeIn(VGroup(h, f)) for h, f in drops], run_time=1.0)
    land = floors[0].get_y()
    (h1, f1), (h2, f2) = drops
    fall = rate_functions.ease_in_quad
    scene.play(h1.animate(rate_func=fall).shift(UP * (land + 0.5 - h1.get_y())),
               f1.animate(rate_func=linear).shift(DOWN * 1.0).rotate(0.5), run_time=1.0)
    scene.play(f1.animate(rate_func=linear).shift(UP * (land + 0.3 - f1.get_y())).rotate(-0.9), run_time=2.6)
    scene.wait(1.2)
    scene.play(h2.animate(rate_func=fall).shift(UP * (land + 0.5 - h2.get_y())),
               f2.animate(rate_func=fall).shift(UP * (land + 0.5 - f2.get_y())), run_time=1.6)
    together = chip("same moment", cfg.GREEN, cfg.FONT["body"]).move_to(panels[1].get_center() + UP * 0.6)
    play_in(scene, t, 4, FadeIn(together, scale=1.05), run_time=0.8)

    # --- 4. Newton's successes -------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(panels, titles, floors, together, h1, f1, h2, f2)), run_time=0.7)
    xs = (-5.4, -1.8, 1.8, 5.4)
    vignettes = newton_examples(xs)
    labels, ticks = [], []
    for stage, name, x in zip(vignettes, ("planets", "eclipses", "tides", "comets"), xs):
        label = txt(name, cfg.FONT["small"], cfg.WHITE)
        tick = check_mark(.28)
        caption = VGroup(label, tick).arrange(RIGHT, buff=.20).move_to([x, -1.25, 0])
        show(scene, stage, .9, FadeIn(caption))
        labels.append(caption)
        ticks.append(tick)
        scene.wait(.60)
    play_in(scene, t, 5, *[Indicate(tick, color=cfg.WHITE, scale_factor=1.1) for tick in ticks], run_time=.8)

    # --- 5. How does gravity reach across empty space? -------------------------------------------------------
    beat(scene, t, 5)
    scene.play(*[stage.fade(stage, 0.) for stage in vignettes],
               *[FadeOut(label) for label in labels], run_time=.7)
    retire(scene, *vignettes)
    sun = star_disc(LEFT * 5.6 + UP * 0.3, 1.0)
    home = earth_globe(RIGHT * 5.6 + UP * 0.3, 0.32)
    gap = DashedLine(LEFT * 4.3 + UP * 0.3, RIGHT * 5.0 + UP * 0.3, stroke_color=cfg.FORCE, stroke_width=4,
                     dash_length=0.2)
    distance = txt(f"{fx(pm.sun_distance_million_km())} million km", cfg.FONT["body"], cfg.WHITE).move_to(DOWN * 1.0)
    scene.play(FadeIn(sun), FadeIn(home), run_time=1.0)
    scene.play(Create(gap), FadeIn(distance), run_time=1.4)
    scene.wait(3.0)
    mark = txt("?", 110, cfg.FORCE).move_to(UP * 1.6)
    scene.play(FadeIn(mark, scale=1.3), run_time=0.8)
    scene.wait(1.6)
    carrier = chip("what carries the pull?", cfg.FORCE, cfg.FONT["body"]).move_to(DOWN * 3.1)
    scene.play(FadeIn(carrier, shift=UP * 0.15), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(mark, color=cfg.WHITE, scale_factor=1.1, run_time=s)])
