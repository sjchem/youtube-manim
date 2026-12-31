"""Scene 03 — Newton's invisible force. Two polished masses pull on each other
with glowing blue force arrows. Newton's portrait arrives with a gold 1687
chip. F = GMm/r² is written large; the separation r doubles live and both
arrows shrink to exactly a quarter (computed from the law). On a turning 3D
stage the Sun holds five planets on Keplerian orbits (outer planets slower).
Planet highlights face the Sun. Short orbit arcs sort by depth around a smooth
solar glow; the Neptune marker
has a clear gap in the orbit guides and a separate footer caption;
the outermost lights up as Neptune, predicted in 1846 before it was recognized. The
Sun and the Earth sit far apart across a dashed line labelled with the computed
150 million km, and a gold question mark pulses in the empty space between
them: what carries the pull?
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class _SunlitPlanet(Ball):
    """Turn the material's lit side toward the Sun, rather than screen upper-left."""

    def place(self, stage, R, visibility):
        super().place(stage, R, visibility)
        centre = stage.project(self.where()[None, :], R)[0][0]
        sunlight = stage.project(np.zeros((1, 3)), R)[0][0] - centre
        angle = np.arctan2(sunlight[1], sunlight[0]) - 3 * np.pi / 4
        c, s = np.cos(angle), np.sin(angle)
        rotation = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
        for part in self.parts:
            part.points = (part.points - centre) @ rotation.T + centre


class _OrbitArc(Curve):
    """Short, depth-sorted orbit guide with screen clearance for Neptune's cue."""

    def __init__(self, points, focus, highlighted):
        super().__init__(points, cfg.GRID, width=1.6, glow=False, opacity=0.65)
        self.focus, self.highlighted = focus, highlighted

    def place(self, stage, R, visibility):
        if self.highlighted.value > 0:
            screen, _, _ = stage.project(self.points, R)
            centre, size, _ = stage.project(self.focus.where()[None, :], R)
            # Hide guide pieces under the marker, including neighbouring orbits.
            # Project first: foreshortening makes a fixed angular gap unreliable.
            clearance = 0.53 * size[0]
            distance = np.linalg.norm(screen[:, :2] - centre[0, :2], axis=1).min()
            fade = np.clip((distance - clearance) / 0.10, 0.0, 1.0)
            visibility *= 1.0 - self.highlighted.value * (1.0 - fade)
        super().place(stage, R, visibility)


class Scene03NewtonsForce(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "03")

    # --- 0. Gravity as a pull between things ------------------------------------------------------------
    sep = Knob(2.4)
    centre = RIGHT * 2.6 + DOWN * 0.4
    big = bead(centre + LEFT * sep.value, cfg.STAR_SURFACE, 0.62, glow=0.6)
    small = bead(centre + RIGHT * sep.value, cfg.EARTH_BLUE, 0.36, glow=0.6)
    big.add_updater(lambda m: m.move_to(centre + LEFT * sep.value))
    small.add_updater(lambda m: m.move_to(centre + RIGHT * sep.value))
    k = 1.7 * 2.4 ** 2

    def pull_len() -> float:
        return k / (2 * sep.value) ** 2 * 2

    on_small = VecArrow(lambda: small.get_center() + LEFT * 0.42, lambda: small.get_center() + LEFT * (0.42 + pull_len()),
                        cfg.SPACETIME, width=0.1)
    on_big = VecArrow(lambda: big.get_center() + RIGHT * 0.68, lambda: big.get_center() + RIGHT * (0.68 + pull_len()),
                      cfg.SPACETIME, width=0.1)
    m_big = eq("M", cfg.FONT["section"]).add_updater(lambda m: m.next_to(big, DOWN, buff=0.3))
    m_small = eq("m", cfg.FONT["section"]).add_updater(lambda m: m.next_to(small, DOWN, buff=0.3))
    scene.play(FadeIn(big, scale=0.8), FadeIn(small, scale=0.8), FadeIn(m_big), FadeIn(m_small), run_time=1.0)
    play_in(scene, t, 1, on_small.grow_in(), on_big.grow_in(), run_time=1.2)

    # --- 1. Newton, 1687 -------------------------------------------------------------------------------------
    beat(scene, t, 1)
    newton = portrait("newton", "Isaac Newton", pm.HISTORY["newton"], height=3.4).move_to(LEFT * 5.0 + UP * 0.2)
    scene.play(FadeIn(newton, shift=RIGHT * 0.2), run_time=1.0)
    scene.wait(4.0)
    # Heavier masses pull harder: the arrows swell and settle.
    scene.play(big.animate.scale(1.15), small.animate.scale(1.15), run_time=1.2, rate_func=there_and_back)
    play_in(scene, t, 2, Indicate(on_small.body, color=cfg.WHITE), run_time=1.0)

    # --- 2. F = GMm/r²; double the distance -----------------------------------------------------------------
    beat(scene, t, 2)
    law = eq(r"F = G\,\frac{M\,m}{r^{2}}", cfg.FONT["title"]).move_to(UP * 2.7 + RIGHT * 2.6)
    scene.play(FadeOut(newton), Write(law), run_time=1.4)
    gap = DoubleArrow(big.get_right(), small.get_left(), buff=0.1, stroke_width=4, color=cfg.MUTED, tip_length=0.2)
    gap.add_updater(lambda m: m.put_start_and_end_on(big.get_right() + RIGHT * 0.1 + DOWN * 1.2,
                                                     small.get_left() + LEFT * 0.1 + DOWN * 1.2))
    r_tag = eq("r", cfg.FONT["section"], cfg.CYAN).add_updater(lambda m: m.next_to(gap, DOWN, buff=0.12))
    scene.play(FadeIn(gap), FadeIn(r_tag), m_big.animate.set_opacity(0), m_small.animate.set_opacity(0), run_time=0.6)
    scene.play(sep.to(big, 4.8, rate_func=smooth), run_time=2.0)
    quarter = chip("2r → F/4", cfg.GOLD, cfg.FONT["body"]).move_to(DOWN * 3.1 + RIGHT * 1.6)
    play_in(scene, t, 3, FadeIn(quarter, shift=UP * 0.15), run_time=0.7)

    # --- 3. Apples, the Moon, the planets — and Neptune -----------------------------------------------------
    beat(scene, t, 3)
    for mob in (big, small, m_big, m_small, gap, r_tag):
        mob.clear_updaters()
    on_small.clear_updaters()
    on_big.clear_updaters()
    scene.play(FadeOut(VGroup(big, small, m_big, m_small, gap, r_tag, quarter, on_small, on_big)),
               law.animate.scale(0.7).to_corner(UL, buff=0.7), run_time=0.8)
    clock = Knob(0.0)
    system = Stage(UP * 0.35, zoom=0.73, yaw=0.3, pitch=0.5, sway=0.03)
    drive(system, clock, 1.0)
    sun = Ball((0, 0, 0), 0.55, cfg.STAR_SURFACE)
    solar_glow = Halo(sun, cfg.GOLD, reach=2.6, layers=40, peak=0.12)
    solar_glow.bias = -20.0  # glow stays behind the orbital geometry and the Sun
    system.add_body(solar_glow, sun)
    orbits = (1.4, 2.2, 3.0, 4.0, 5.3)
    colors = (cfg.MUTED, cfg.CORAL, cfg.EARTH_BLUE, cfg.ORANGE, cfg.BLUE)
    planets = []
    highlighted = Knob(0.0)
    for k_, (a, color) in enumerate(zip(orbits, colors)):
        rate = 1.6 * a ** -1.5           # Kepler: ω ∝ a^(-3/2)
        planet = _SunlitPlanet(lambda a=a, rate=rate, k_=k_: np.array([a * np.cos(rate * clock.value + k_), 0.0,
                                                               a * np.sin(rate * clock.value + k_)]),
                      0.14 + 0.03 * k_, color)
        system.add_body(planet)
        planets.append(planet)
    # Whole ellipses have one average depth and can paint across the Sun.
    # Small arcs instead pass behind/in front of each sphere at their own depth.
    for a in orbits:
        for start_angle in np.linspace(0, 2 * np.pi, 48, endpoint=False):
            angles = np.linspace(start_angle, start_angle + 2 * np.pi / 48, 6)
            points = np.column_stack((a * np.cos(angles), np.zeros(6), a * np.sin(angles)))
            system.add_body(_OrbitArc(points, planets[-1], highlighted))
    show(scene, system, 1.0)
    scene.play(*system.turn(yaw=0.9), run_time=5.0, rate_func=linear)
    neptune_ring = FacingRing(planets[-1].pos, 0.42, cfg.GOLD, width=2.6, glow=False, bias=20.0)
    neptune_ring.presence = 0.0
    system.add_body(neptune_ring)
    neptune = chip(f"Neptune · predicted {pm.HISTORY['neptune']}", cfg.GOLD, cfg.FONT["body"]).move_to(DOWN * 3.1)
    scene.play(FadeIn(neptune, shift=UP * 0.15), system.fade(neptune_ring, 1.0), highlighted.to(system, 1.0),
               *system.turn(yaw=1.4), run_time=2.4)
    play_in(scene, t, 4, *system.turn(yaw=1.9), run_time=3.0)

    # --- 4. Across 150 million km of empty space ------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, system, 0.7, FadeOut(neptune))
    sun2 = bead(LEFT * 5.4 + DOWN * 0.2, cfg.STAR_SURFACE, 0.9, glow=1.0)
    earth = bead(RIGHT * 5.4 + DOWN * 0.2, cfg.EARTH_BLUE, 0.3, glow=0.8)
    span = DashedLine(sun2.get_right() + RIGHT * 0.3, earth.get_left() + LEFT * 0.3, color=cfg.MUTED, dash_length=0.2,
                      stroke_width=4)
    distance = txt(f"{fx(round(pm.AU / 1e9, -1))} million km", cfg.FONT["body"], cfg.MUTED).next_to(span, DOWN, buff=0.4)
    scene.play(FadeIn(sun2, scale=0.8), FadeIn(earth, scale=0.8), run_time=0.8)
    scene.play(Create(span), FadeIn(distance), run_time=1.4)
    puzzle = txt("?", 110, cfg.GOLD).move_to(UP * 1.6)
    play_in(scene, t, 5, FadeIn(puzzle, scale=1.4), run_time=1.0)

    # --- 5. What carries the pull? ----------------------------------------------------------------------------
    beat(scene, t, 5)
    finish(scene, t, fill=lambda s: [Indicate(puzzle, color=cfg.WHITE, scale_factor=1.15, run_time=s),
                                      earth.animate(run_time=s, rate_func=there_and_back).shift(LEFT * 0.25)])
