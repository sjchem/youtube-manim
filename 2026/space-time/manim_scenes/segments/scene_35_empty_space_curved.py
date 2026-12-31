"""Sequence 35 — empty space can be curved. A star with the space around it
shaded and labelled T_μν = 0: no matter there. Without Λ the equations read
R_μν = 0; a chip asks "flat?" and a red "No" answers. Two balls of free
particles, computed from the tidal tensor: inside matter every direction
shrinks (Ricci); in empty space a turning 3D cloud stretches toward the star
and squeezes in both transverse directions, with zero initial volume response
(Weyl). The three-dimensional clouds use the same tidal model as the narration. A ring of
such stretched balls around the star, then a gravitational wave crossing
empty space (a ring of masses breathing plus-shaped, exaggerated). The field
equations with "stress-energy ↔ geometry" and δS = 0, the principle of
stationary action. Last: a question mark over a grainy quantum texture
(schematic), the rubber-sheet picture struck out, and the boxed line: a law
connecting contents and geometry.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *
from manim_scenes.segments.scene_31_field_equations import field_equation


class Scene35EmptySpaceCurved(Scene):
    def construct(self) -> None:
        play_scene(self)


def ring_points(n: int = 16) -> np.ndarray:
    a = np.linspace(0, 2 * PI, n, endpoint=False)
    return np.column_stack([np.cos(a), np.sin(a), np.zeros(n)])


def play_scene(scene: Scene) -> None:
    t = start(scene, "35")

    # --- 0. Outside a star: no matter ---------------------------------------------------------------------------
    star_at = LEFT * 3.0 + DOWN * 0.3
    star = star_disc(star_at, 0.9, glow=0.7)
    space = Annulus(inner_radius=1.25, outer_radius=3.2, stroke_width=0, fill_color=cfg.SPACETIME, fill_opacity=0.08)
    space.move_to(star_at)
    edge = DashedVMobject(Circle(radius=1.25, stroke_color=cfg.MUTED, stroke_width=2).move_to(star_at), num_dashes=40)
    zero = eq(r"T_{\mu\nu} = 0", cfg.FONT["title"], cfg.MATTER).move_to(RIGHT * 3.4 + UP * 1.0)
    outside = txt("outside: no matter", cfg.FONT["small"], cfg.MUTED).next_to(zero, DOWN, buff=0.3)
    scene.play(FadeIn(star), run_time=0.8)
    scene.play(FadeIn(space), Create(edge), run_time=1.0)
    scene.play(Write(zero), FadeIn(outside), run_time=1.2)
    play_in(scene, t, 1, Indicate(zero, color=cfg.WHITE), run_time=1.0)

    # --- 1. R_μν = 0: flat? No -------------------------------------------------------------------------------
    beat(scene, t, 1)
    ricci = eq(r"R_{\mu\nu} = 0", cfg.FONT["title"], cfg.SPACETIME).move_to(RIGHT * 3.4 + UP * 1.0)
    no_lambda = txt("ignoring Λ", cfg.FONT["small"], cfg.MUTED).next_to(ricci, DOWN, buff=0.3)
    scene.play(FadeOut(VGroup(zero, outside)), run_time=0.5)
    scene.play(FadeIn(ricci), FadeIn(no_lambda), run_time=0.9)
    flat = chip("flat?", cfg.WHITE, cfg.FONT["body"]).move_to(RIGHT * 2.4 + DOWN * 1.6)
    scene.play(FadeIn(flat), run_time=0.6)
    scene.wait(1.6)
    no = txt("No", cfg.FONT["title"], cfg.RED).move_to(RIGHT * 4.6 + DOWN * 1.6)
    play_in(scene, t, 2, FadeIn(no, scale=1.3), run_time=0.7)

    # --- 2. Ricci and Weyl: shrink versus stretch ---------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(star, space, edge, ricci, no_lambda, flat, no)), run_time=0.7)
    # A genuinely three-dimensional cloud is needed: Weyl tides preserve the
    # initial volume response, not the area of an arbitrary 2D cross-section.
    count = 48
    index = np.arange(count)
    vertical = 1 - 2 * (index + 0.5) / count
    azimuth = index * np.pi * (3 - np.sqrt(5))
    radial = np.sqrt(1 - vertical * vertical)
    base = np.stack([radial * np.cos(azimuth), vertical, radial * np.sin(azimuth)], axis=-1)
    left_c, right_c = LEFT * 3.4 + DOWN * 0.1, RIGHT * 3.4 + DOWN * 0.1
    strength = Knob(0.0)
    radius = 1.3

    def ball(centre, kind, colour):
        stage = Stage(centre, zoom=1.0, yaw=0.5, pitch=0.35, sway=0.02)
        cloud = GlowDots(lambda: pm.tidal_ball(base * radius, strength.value, kind), colour,
                         radius=0.055, reach=2.0)
        cloud.keep_in_frame = True
        stage.add_body(cloud)
        angle = np.linspace(0, 2 * PI, 65)
        for plane in ((0, 1), (0, 2), (1, 2)):
            ring = np.zeros((len(angle), 3))
            ring[:, plane[0]], ring[:, plane[1]] = radius * np.cos(angle), radius * np.sin(angle)
            wire = Curve(lambda ring=ring: pm.tidal_ball(ring, strength.value, kind), colour,
                         width=2.0, opacity=0.50, glow=False, bias=-0.01)
            stage.add_body(wire)
        return stage

    inside = ball(left_c, "matter", cfg.SPACETIME)
    vacuum = ball(right_c, "vacuum", cfg.GEOMETRY)
    ghosts = VGroup(*[DashedVMobject(Circle(radius=radius, stroke_color=cfg.MUTED, stroke_width=2).move_to(c), num_dashes=30)
                      for c in (left_c, right_c)])
    heads = VGroup(txt("inside matter", cfg.FONT["body"], cfg.SPACETIME).move_to(left_c + UP * 2.5),
                   txt("in empty space", cfg.FONT["body"], cfg.GEOMETRY).move_to(right_c + UP * 2.5))
    to_star = VGroup(Arrow(right_c + RIGHT * 2.3, right_c + RIGHT * 3.2, buff=0, stroke_color=cfg.MUTED, stroke_width=3,
                           tip_length=0.16),
                     txt("star", cfg.FONT["tiny"], cfg.MUTED).move_to(right_c + RIGHT * 2.75 + UP * 0.3))
    scene.play(FadeIn(ghosts), FadeIn(heads), FadeIn(to_star), run_time=0.8)
    inside.presence = vacuum.presence = 0.0
    inside.refresh()
    vacuum.refresh()
    scene.add(inside, vacuum)
    scene.play(inside.fade(inside, 1.0), vacuum.fade(vacuum, 1.0),
               strength.to(inside, 0.22, rate_func=smooth), run_time=3.0)
    area = VGroup(txt("shrinks: Ricci", cfg.FONT["small"], cfg.SPACETIME).move_to(left_c + DOWN * 2.3),
                  txt("stretched and squeezed: Weyl", cfg.FONT["small"], cfg.GEOMETRY).move_to(right_c + DOWN * 2.3))
    scene.play(FadeIn(area[0]), run_time=0.8)
    scene.wait(2.4)
    scene.play(FadeIn(area[1]), run_time=0.8)
    same = txt("volume response: zero initially", cfg.FONT["tiny"], cfg.MUTED).next_to(area[1], DOWN, buff=0.3)
    scene.play(FadeIn(same), run_time=0.6)
    play_in(scene, t, 3, Indicate(vacuum, color=cfg.WHITE, scale_factor=1.0), run_time=1.4)

    # --- 3. Around stars and black holes; waves across empty space -------------------------------------------------
    beat(scene, t, 3)
    inside.clear_updaters()
    vacuum.clear_updaters()
    scene.play(FadeOut(VGroup(ghosts, heads, to_star, area, same)), inside.fade(inside, 0.0), vacuum.fade(vacuum, 0.0), run_time=0.7)
    retire(scene, inside, vacuum)
    star = star_disc(LEFT * 3.4 + DOWN * 0.2, 0.55, glow=0.6)
    balls = VGroup()
    for k in range(8):
        a = 2 * PI * k / 8
        d = np.array([np.cos(a), np.sin(a), 0])
        rot = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]])
        pts = pm.tidal_ball(ring_points(16) * 0.36, 0.22, "vacuum") @ rot.T
        balls.add(VMobject(stroke_color=cfg.GEOMETRY, stroke_width=3).set_points_as_corners(
            [LEFT * 3.4 + DOWN * 0.2 + d * 1.9 + p for p in np.vstack([pts, pts[:1]])]).make_smooth())
    scene.play(FadeIn(star), LaggedStart(*[Create(b) for b in balls], lag_ratio=0.1), run_time=1.6)
    phase = Knob(0.0)
    wave_c = RIGHT * 3.4 + DOWN * 0.2
    angles = np.linspace(0, 2 * PI, 16, endpoint=False)
    masses = always_redraw(lambda: VGroup(*[glow_dot(wave_c + np.array([x, y, 0]), cfg.GEOMETRY, 0.07)
                                            for x, y in pm.plus_ring(angles, 0.5, phase.value, 1.4)]))
    wave_tag = txt("a gravitational wave in empty space", cfg.FONT["small"], cfg.GEOMETRY).move_to(wave_c + DOWN * 2.4)
    fit_width(wave_tag, 6.4)
    note = txt("exaggerated", cfg.FONT["tiny"], cfg.MUTED).move_to(UP * 3.2 + RIGHT * 5.4)
    scene.add(masses)
    scene.play(phase.to(masses, 4 * PI, rate_func=linear), FadeIn(wave_tag), FadeIn(note), run_time=4.0)
    play_in(scene, t, 4, phase.to(masses, 6 * PI, rate_func=linear), run_time=1.8)

    # --- 4. The law, and stationary action ----------------------------------------------------------------------
    beat(scene, t, 4)
    masses.clear_updaters()
    scene.play(FadeOut(VGroup(star, balls, masses, wave_tag, note)), run_time=0.6)
    law = field_equation(cfg.FONT["title"]).move_to(UP * 1.6)
    fit_width(law, 11.0)
    couple = txt("stress-energy ↔ geometry, precisely", cfg.FONT["body"], cfg.WHITE).next_to(law, DOWN, buff=0.5)
    scene.play(FadeIn(law), run_time=0.9)
    scene.play(FadeIn(couple), run_time=0.8)
    scene.wait(2.0)
    action = eq(r"\delta S = 0", cfg.FONT["title"], cfg.GOLD).move_to(LEFT * 2.4 + DOWN * 2.2)
    stationary = txt("stationary action", cfg.FONT["body"], cfg.GOLD).next_to(action, RIGHT, buff=0.5)
    scene.play(Write(action), FadeIn(stationary), run_time=1.2)
    play_in(scene, t, 5, Indicate(action, color=cfg.WHITE), run_time=1.0)

    # --- 5. An open question; a law, not a fabric -----------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(law, couple, action, stationary)), run_time=0.6)
    rng = np.random.default_rng(31)
    foam = VGroup(*[Circle(radius=r, stroke_width=0, fill_color=cfg.PURPLE, fill_opacity=0.14).move_to(
        LEFT * 3.4 + DOWN * 0.2 + np.array([x, y, 0])) for x, y, r in
        zip(rng.uniform(-2.2, 2.2, 70), rng.uniform(-1.8, 1.8, 70), rng.uniform(0.08, 0.32, 70))])
    question = txt("?", cfg.FONT["hero"] * 2, cfg.GOLD).move_to(LEFT * 3.4 + DOWN * 0.2)
    underneath = txt("something quantum underneath?", cfg.FONT["small"], cfg.PURPLE).move_to(LEFT * 3.4 + DOWN * 2.6)
    sketch = txt("schematic", cfg.FONT["tiny"], cfg.MUTED).move_to(LEFT * 3.4 + UP * 2.4)
    scene.play(LaggedStart(*[FadeIn(f) for f in foam], lag_ratio=0.01), FadeIn(question, scale=1.2), run_time=1.6)
    scene.play(FadeIn(underneath), FadeIn(sketch), run_time=0.8)
    scene.wait(2.4)
    fabric = txt("matter pressing on a fabric", cfg.FONT["small"], cfg.WHITE).move_to(RIGHT * 3.4 + UP * 1.4)
    scene.play(FadeIn(fabric), run_time=0.6)
    scene.play(Create(strike(fabric)), run_time=0.6)
    verdict = boxed(VGroup(txt("a law connecting", cfg.FONT["body"], cfg.GOLD),
                           txt("contents and geometry", cfg.FONT["body"], cfg.GOLD)).arrange(DOWN, buff=0.15))
    verdict.move_to(RIGHT * 3.4 + DOWN * 0.6)
    scene.play(FadeIn(verdict, scale=1.04), run_time=1.0)
    finish(scene, t, fill=lambda s: [Indicate(verdict.body, color=cfg.WHITE, scale_factor=1.02, run_time=s)])
