"""Scene 02 — four pillars, one mystery. A two-armed spiral galaxy turns on a
3D stage with differential rotation; the camera dives into its bright bulge
until the galaxy dissolves and a small lensed black hole is left at the
centre: Sagittarius A*, about four million Suns (computed label). Two dark
spheres spiral together over a wireframe sheet and send out a quadrupole
gravitational-wave pattern (computed from a leading-order inspiral) before
merging. Four short questions — time, light, inside, information — replace each other
in one inset lower caption over a small hole. Einstein, Schwarzschild, Penrose and
Hawking appear in turn as the narration names them. Four glowing pillars rise
(gravity, quantum mechanics, thermodynamics, information) and lean in to meet
at a black hole. The title card fades in over the dimmed hole, then an apple
falls: gravity.
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene02FourPillars(Scene):
    def construct(self) -> None:
        play_scene(self)


def apple(radius: float = 0.32) -> VGroup:
    body = Circle(radius=radius, stroke_width=0, fill_color="#E5484D", fill_opacity=1)
    shine = Circle(radius=radius * 0.28, stroke_width=0, fill_color=cfg.WHITE, fill_opacity=0.35).move_to(
        body.get_center() + UL * radius * 0.4)
    stem = Line(body.get_top(), body.get_top() + UP * radius * 0.45, stroke_color="#7A4A2A", stroke_width=5)
    leaf = Ellipse(width=radius * 0.7, height=radius * 0.32, stroke_width=0, fill_color=cfg.GREEN,
                   fill_opacity=1).move_to(stem.get_end() + RIGHT * radius * 0.32).rotate(0.4)
    return VGroup(body, shine, stem, leaf)


def play_scene(scene: Scene) -> None:
    t = start(scene, "02")
    clock = Knob(0.0)

    # --- 0. Sagittarius A* at the centre of our galaxy ---------------------------------------------------
    galaxy = Stage(ORIGIN, zoom=1.2, yaw=0.2, pitch=0.62, sway=0.03)
    drive(galaxy, clock, 1.0)
    base = galaxy_points(900, cfg.SEED + 2, radius=4.6)
    radius = np.linalg.norm(base[:, [0, 2]], axis=1)
    rng = np.random.default_rng(cfg.SEED + 3)
    bulge = rng.normal(0, 0.45, (260, 3)) * np.array([1.0, 0.35, 1.0])
    arms = GlowDots(lambda: spin_y(base, 0.25 * clock.value / np.sqrt(0.4 + radius)), cfg.CYAN, radius=0.03, reach=2.6)
    core = GlowDots(lambda: spin_y(bulge, 0.3 * clock.value), cfg.GOLD, radius=0.035, reach=3.0)
    galaxy.add_body(arms, core)
    show(scene, galaxy, 1.2)
    scene.play(galaxy.zoom_to(3.4, rate_func=rush_into), *galaxy.turn(pitch=0.9),
               set_attr(galaxy, core, "radius", 0.011, rate_func=rush_into),
               galaxy.fade(arms, 0.0, rate_func=lambda a: smooth(max(a - 0.4, 0) / 0.6)), run_time=4.0)
    hole, _ = hero(scene, UP * 0.2, zoom=0.24, inclination=1.3, stars=False)
    sgr = chip("Sagittarius A*", cfg.GOLD, cfg.FONT["body"]).move_to(UP * 2.6)
    mass = chip(f"≈ {fx(pm.SGR_A_MSUN / 1e6)} million Suns", cfg.WHITE, cfg.FONT["body"]).move_to(DOWN * 2.6)
    scene.play(galaxy.fade(core, 0.0), hole.tween("presence", 1.0), FadeIn(sgr), run_time=1.4)
    play_in(scene, t, 1, FadeIn(mass, shift=UP * 0.15), run_time=0.8)

    # --- 1. Two black holes collide and shake spacetime --------------------------------------------------
    beat(scene, t, 1)
    hide(scene, galaxy, 0.6, FadeOut(sgr), FadeOut(mass), hole.tween("presence", 0.0))
    retire(scene, hole)
    clock2 = Knob(0.0)
    binary = Inspiral(merge_at=6.4, a0=1.6, omega0=1.4)
    stage = Stage(DOWN * 0.3, zoom=0.95, yaw=0.0, pitch=0.5, sway=0.03)
    drive(stage, clock2, 1.0)
    field_sheet(stage, lambda X, Z: spiral_wave(X, Z, binary.phase, clock2.value, amp=0.42), cfg.SPACETIME,
                y0=-0.9, span_x=7.4, span_z=4.2, nx=64, nz=30, heat_scale=0.5, opacity=0.7)

    def body_at(sign: float):
        def where():
            a = binary.separation(clock2.value) / 2
            phi = float(binary.phase(clock2.value))
            return np.array([sign * a * np.cos(phi), 0.25, sign * a * np.sin(phi)])
        return where

    one = Ball(body_at(1), 0.42, "#0A0F1C")
    two = Ball(body_at(-1), 0.36, "#0A0F1C")
    rims = [FacingRing(one.pos, 0.42, cfg.HORIZON, width=3), FacingRing(two.pos, 0.36, cfg.HORIZON, width=3)]
    merged = Ball((0.0, 0.25, 0.0), 0.0, "#0A0F1C")
    merged_rim = FacingRing((0.0, 0.25, 0.0), lambda: merged.radius, cfg.HORIZON, width=3)
    stage.add_body(Halo(one, cfg.HORIZON, reach=2.2), one, Halo(two, cfg.HORIZON, reach=2.2), two, *rims,
                   merged, merged_rim)
    show(scene, stage, 0.9)
    scene.wait(5.2)
    for body in (one, two, *rims):
        body.presence = 0.0
    scene.play(set_attr(stage, merged, "radius", 0.62), run_time=0.6)
    play_in(scene, t, 2, *stage.turn(yaw=0.3), run_time=1.6)

    # --- 2. Four questions --------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, stage, 0.6)
    small, _ = hero(scene, ORIGIN, zoom=0.3, inclination=1.36, stars=False)
    scene.play(small.tween("presence", 1.0), run_time=0.8)
    questions = [("time?", cfg.FAR_CLOCK, UL), ("light?", cfg.LIGHT, UR), ("inside?", cfg.HORIZON, DL),
                 ("information?", cfg.INFO, DR)]
    asked = None
    for word, color, _ in questions:
        tag = chip(word, color, cfg.FONT["section"]).move_to(DOWN * 2.85)
        transition = fade_through(asked, tag) if asked is not None else FadeIn(tag, scale=0.9)
        scene.play(transition, run_time=0.7)
        asked = tag
        scene.wait(1.9)
    play_in(scene, t, 3, Indicate(asked, color=cfg.WHITE, scale_factor=1.05), run_time=0.8)

    # --- 3. The people who asked them ---------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(asked), small.tween("presence", 0.0), run_time=0.8)
    retire(scene, small)
    people = [("einstein", "Albert Einstein", 1915), ("schwarzschild", "Karl Schwarzschild", 1916),
              ("penrose", "Roger Penrose", 1965), ("hawking", "Stephen Hawking", 1974)]
    cards = [portrait(key, name, year, height=2.7) for key, name, year in people]
    for card, x in zip(cards, (-5.4, -1.8, 1.8, 5.4)):
        card.move_to([x, 0.3, 0])
    # Each face arrives as the narration names it (offsets from the words before each name).
    for card, at in zip(cards, (5.4, 7.4, 10.6, 13.6)):
        cue(scene, t, beat_time(scene, 3) + at)
        scene.play(FadeIn(card, shift=UP * 0.2), run_time=0.8)
    play_in(scene, t, 4, *[card.animate.set_opacity(0.85) for card in cards], run_time=0.6)

    # --- 4. Four pillars meet at a black hole -------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(*[FadeOut(card) for card in cards], run_time=0.6)
    pillars_spec = (("gravity", cfg.SPACETIME), ("quantum", cfg.QUANTUM), ("thermodynamics", cfg.ENERGY),
                    ("information", cfg.INFO))
    xs = (-5.1, -1.7, 1.7, 5.1)
    pillars, labels, beams = VGroup(), VGroup(), VGroup()
    apex = UP * 2.6
    for (name, color), x in zip(pillars_spec, xs):
        column = RoundedRectangle(width=1.0, height=3.6, corner_radius=0.12, stroke_color=color, stroke_width=4,
                                  fill_color=color, fill_opacity=0.18).move_to([x, -1.2, 0])
        glow = column.copy().set_fill(opacity=0).set_stroke(color, width=16, opacity=0.14)
        pillars.add(VGroup(glow, column))
        label = txt(name, cfg.FONT["small"], color)
        fit_width(label, 3.1)
        labels.add(label.next_to(column, DOWN, buff=0.2))
        beams.add(Line(column.get_top(), apex, stroke_color=color, stroke_width=4, stroke_opacity=0.7))
    scene.play(LaggedStart(*[GrowFromEdge(p, DOWN) for p in pillars], lag_ratio=0.25),
               LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.25), run_time=2.4)
    top, _ = hero(scene, apex, zoom=0.17, inclination=1.36, stars=False)
    scene.play(LaggedStart(*[Create(b) for b in beams], lag_ratio=0.15), top.tween("presence", 1.0), run_time=1.6)
    mystery = txt("?", 72, cfg.HORIZON).next_to(apex, RIGHT, buff=1.6)
    play_in(scene, t, 5, FadeIn(mystery, scale=1.3), run_time=0.8)

    # --- 5. The title -------------------------------------------------------------------------------------
    beat(scene, t, 5)
    card = title_card("What Is a Black Hole Really?", "Where Space and Time Break Down").move_to(DOWN * 1.9)
    scene.play(FadeOut(VGroup(pillars, labels, beams, mystery)), top.glide(UP * 1.5), top.tween("zoom", 0.5),
               top.tween("presence", 0.6), run_time=1.0)
    play_in(scene, t, 6, FadeIn(card, scale=1.04), run_time=1.4)

    # --- 6. Gravity ---------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(card), top.tween("presence", 0.0), run_time=0.8)
    retire(scene, top)
    ground = Line(LEFT * 3.0 + DOWN * 2.4, RIGHT * 3.0 + DOWN * 2.4, stroke_color=cfg.MUTED, stroke_width=5)
    fruit = apple().move_to(UP * 2.8)
    pull = VecArrow(RIGHT * 1.0 + UP * 1.6, RIGHT * 1.0 + DOWN * 0.4, cfg.SPACETIME, width=0.08)
    word = txt("gravity", cfg.FONT["section"], cfg.SPACETIME).next_to(pull.body, RIGHT, buff=0.3)
    scene.play(Create(ground), FadeIn(fruit), run_time=0.6)
    scene.play(fruit.animate(rate_func=rate_functions.ease_in_quad).move_to(DOWN * 2.08), pull.grow_in(),
               FadeIn(word), run_time=1.2)
    finish(scene, t, fill=lambda s: [Indicate(word, color=cfg.WHITE, scale_factor=1.06, run_time=s)])
