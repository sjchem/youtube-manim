"""Sequence 08 — what is a field? A grid of faint points fills the screen: a
value at every point. A room seen from above turns into a temperature field: a
grid of tiles coloured from a computed temperature (a coral heater on the left,
a cyan window on the right), "warmer" and "cooler" marked. Then direction:
arrows around the Earth point inward and shrink with distance (inverse square,
computed), and arrows around a positive charge point straight out. The Earth
fades away but the charge's field stays; a small test charge drifts into the
empty space and is pushed along the arrows: "a property of space itself".
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene08WhatIsAField(Scene):
    def construct(self) -> None:
        play_scene(self)


def temperature(x: float, y: float) -> float:
    """A schematic room: warm near a heater at the left wall, cool at the window on the right (0..1)."""
    heater = np.exp(-((x + 5.3) ** 2 + (y + 0.4) ** 2) / 9.0)
    window = np.exp(-((x - 5.6) ** 2 + (y - 0.6) ** 2) / 7.0)
    return float(np.clip(0.5 + 0.55 * heater - 0.5 * window, 0, 1))


def radial_arrows(centre, radii: Sequence[float], count: int, *, inward: bool, color: str, strength: float,
                  rmin: float) -> VGroup:
    """Arrows on rings around a centre whose length falls as 1/r² (clipped to stay readable)."""
    centre = np.asarray(centre, dtype=float)
    arrows = VGroup()
    for k, r in enumerate(radii):
        for i in range(count):
            a = 2 * PI * (i + 0.5 * k) / count
            u = np.array([np.cos(a), np.sin(a), 0.0])
            length = float(np.clip(strength * (rmin / r) ** 2, 0.25, 0.9))
            p = centre + u * r
            tail, tip = (p + u * length / 2, p - u * length / 2) if inward else (p - u * length / 2, p + u * length / 2)
            arrows.add(Arrow(tail, tip, buff=0, color=color, stroke_width=4, max_tip_length_to_length_ratio=0.35,
                             max_stroke_width_to_length_ratio=12))
    return arrows


def play_scene(scene: Scene) -> None:
    t = start(scene, "08")

    # --- 0. A value at every point -----------------------------------------------------------------------------------
    xs, ys = np.arange(-6.4, 6.5, 0.8), np.arange(-2.8, 3.0, 0.8)
    points = VGroup(*[Dot([x, y, 0], radius=0.035, color=cfg.MUTED, fill_opacity=0.7) for y in ys for x in xs])
    decorative(points)
    word = result_label("the field", cfg.HIGGS, cfg.FONT["hero"]).move_to(UP * 0.2)
    scene.play(LaggedStart(*[FadeIn(p) for p in points], lag_ratio=0.004), run_time=1.6)
    play_in(scene, t, 1, FadeIn(word, scale=1.1), run_time=1.0)

    # --- 1. Temperature: a value at every point ------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(word), run_time=0.5)
    tiles = VGroup()
    for y in ys:
        for x in xs:
            v = temperature(x, y)
            tiles.add(Square(0.74, stroke_width=0, fill_color=interpolate_color(ManimColor(cfg.CYAN), ManimColor(cfg.CORAL), v),
                             fill_opacity=0.18 + 0.55 * abs(v - 0.5) * 2).move_to([x, y, 0]))
    decorative(tiles)
    heater = RoundedRectangle(width=0.35, height=2.4, corner_radius=0.08, stroke_width=0, fill_color=cfg.CORAL,
                              fill_opacity=1).move_to(LEFT * 7.0 + DOWN * 0.4)
    window = Rectangle(width=0.2, height=2.6, stroke_color=cfg.CYAN, stroke_width=4, fill_color=cfg.CYAN,
                       fill_opacity=0.35).move_to(RIGHT * 7.05 + UP * 0.6)
    scene.play(FadeIn(heater), FadeIn(window), run_time=0.6)
    scene.play(LaggedStart(*[FadeIn(s) for s in tiles], lag_ratio=0.003), FadeOut(points), run_time=2.2)
    warm = chip("warmer", cfg.CORAL, cfg.FONT["label"]).move_to(LEFT * 4.6 + UP * 2.4)
    cool = chip("cooler", cfg.CYAN, cfg.FONT["label"]).move_to(RIGHT * 4.6 + DOWN * 2.4)
    scene.play(FadeIn(warm, shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 2, FadeIn(cool, shift=UP * 0.1), run_time=0.6)

    # --- 2. Some fields have a direction --------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(tiles, heater, window, warm, cool)), run_time=0.7)
    earth_at, charge_at = LEFT * 3.7 + DOWN * 0.3, RIGHT * 3.7 + DOWN * 0.3
    earth = globe_sprite(earth_at, 0.95)
    inward = radial_arrows(earth_at, (1.55, 2.35), 12, inward=True, color=cfg.CYAN, strength=0.9, rmin=1.55)
    charge = VGroup(bead(charge_at, cfg.GOLD, 0.42, glow=0.7), MathTex("+", color=cfg.BG, font_size=60).move_to(charge_at))
    outward = radial_arrows(charge_at, (1.0, 1.75, 2.5), 12, inward=False, color=cfg.GOLD, strength=0.9, rmin=1.0)
    names = VGroup(txt("gravity: points inward", cfg.FONT["label"], cfg.CYAN).move_to(LEFT * 3.7 + UP * 3.0),
                   txt("electric: points out", cfg.FONT["label"], cfg.GOLD).move_to(RIGHT * 3.7 + UP * 3.0))
    scene.play(FadeIn(earth, scale=0.9), run_time=0.8)
    scene.play(LaggedStart(*[GrowArrow(a) for a in inward], lag_ratio=0.03), FadeIn(names[0]), run_time=1.6)
    cue(scene, t, beat_time(scene, 2) + 6.2)
    scene.play(FadeIn(charge, scale=0.8), run_time=0.6)
    play_in(scene, t, 3, LaggedStart(*[GrowArrow(a) for a in outward], lag_ratio=0.02), FadeIn(names[1]), run_time=1.6)

    # --- 3. A property of space itself ----------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(Group(earth, inward, names[0])), names[1].animate.set_opacity(0.0), run_time=0.8)
    scene.play(Group(charge, outward).animate.move_to(LEFT * 1.5 + DOWN * 0.3), run_time=1.0)
    space = caption("a property of space itself", cfg.WHITE)
    scene.play(FadeIn(space, shift=UP * 0.1), run_time=0.7)
    centre = charge.get_center().copy()
    probe = VGroup(bead(ORIGIN, cfg.GOLD, 0.16, glow=0.5), MathTex("+", color=cfg.BG, font_size=34))
    start_at = np.array([5.8, 2.6, 0.0])
    probe.move_to(start_at)
    path = Knob(0.0)

    def drift(m):
        s = path.value
        # coasts in on a straight line, then is pushed away from the charge (1/r² repulsion), schematic
        entry = start_at + (np.array([3.2, 0.9, 0]) - start_at) * min(s, 1.0)
        if s <= 1.0:
            m.move_to(entry)
            return
        away = entry - centre
        away = away / np.linalg.norm(away)
        m.move_to(entry + away * 1.8 * (s - 1.0) ** 2)

    probe.add_updater(drift)
    scene.play(FadeIn(probe), run_time=0.5)
    scene.play(path.to(probe, 1.0, rate_func=smooth), run_time=2.0)
    finish(scene, t, fill=lambda s: [path.to(probe, 2.25, rate_func=rush_into)])
