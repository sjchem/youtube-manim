"""Scene 21 — Three circles find an earthquake. The map shakes and waves spread
from somewhere unseen. The first station's trace gives a distance, 120 km, but no
direction, so a gold circle grows round it and a "?" wanders along it. The second
station's circle (100 km) leaves two magenta places. The third (80 km) passes
through only one: the epicentre. ("illustrative map": a flat map, a shallow
quake, exact distances.) Last, a phone sits at a shared point on three
satellite range spheres, with the full outlines visible.
"""

from manim_scenes.lesson_flow import *

K = pm.QUAKE
P = Plane([-2.5, 0.2, 0], 0.8, (-5, 5), (-4, 4), grid=False, names=False)
SIDE = 5.3
COLORS = (cfg.GOLD, cfg.TEAL, cfg.PERIWINKLE)


class Scene21Earthquake(Scene):
    def construct(self) -> None:
        play_scene(self)


def island() -> VGroup:
    """An invented coastline with a few contour lines."""
    a = np.linspace(0, TAU, 90, endpoint=False)
    out = VGroup()
    for i, (k, color, op) in enumerate(((1.0, "#17404A", 0.75), (0.68, "#1D4F55", 0.6), (0.38, "#256063", 0.55))):
        r = k * (3.55 + 0.32 * np.sin(2 * a + 0.6) + 0.22 * np.sin(5 * a + 1.1 + i) + 0.12 * np.sin(9 * a + i))
        coast = VMobject(stroke_color="#3F7F82", stroke_width=3 if i == 0 else 1.6, stroke_opacity=0.8, fill_color=color, fill_opacity=op)
        pts = np.column_stack([1.35 * r * np.cos(a), 0.93 * r * np.sin(a), 0 * a]) + P.p(0, 0)
        out.add(coast.set_points_smoothly([*pts, pts[0]]))
    return out


def trace(u: float) -> VMobject:
    """A schematic station record: quiet, the first wave, then the bigger, slower one."""
    x = np.linspace(0, max(u, 0.01), 260)
    wave = 0.04 * np.sin(90 * x) + 0.22 * np.exp(-((x - 0.34) / 0.08) ** 2) * np.sin(150 * x) + 0.62 * np.exp(-((x - 0.68) / 0.12) ** 2) * np.sin(105 * x)
    return polyline(np.column_stack([SIDE - 2.3 + 4.6 * x, 2.6 + wave, 0 * x]), cfg.GOLD, 3.5)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "21", "Three circles find an earthquake")

    # --- 0. a shake: how far, but not which way ------------------------------------------------------------------------------------
    land = island()
    posts = VGroup(*[station_icon(c, 1.0).move_to(P.p(s)) for s, c in zip(K.stations, COLORS)])
    scene.play(FadeIn(land), FadeIn(posts), run_time=0.7)
    small = note("illustrative map", [5.3, -3.5, 0])
    scene.add(small)
    ripple, u = Knob(0.0), Knob(0.0)
    waves = ghost(scene, lambda: VGroup(*[Circle(radius=max((ripple() - 0.45 * i), 0.01) * P.unit, stroke_color=cfg.MISS, stroke_width=4,
                                                stroke_opacity=float(np.clip(0.75 - ripple() / 5.5, 0, 1)) if ripple() > 0.45 * i else 0).move_to(P.p(K.epicentre)) for i in range(4)]))
    scene.play(land.animate(rate_func=lambda a: np.sin(9 * TAU * a) * (1 - a)).shift(RIGHT * 0.12), waves.fade_to(1.0, rate_func=early(0.2)),
               ripple.to(waves, 4.6, rate_func=linear), run_time=2.4)
    scene.play(waves.fade_to(0.0), run_time=0.2)
    record = ghost(scene, lambda: trace(u()))
    scene.play(record.fade_to(1.0), Indicate(posts[0], color=cfg.WHITE), run_time=0.5)
    scene.play(u.to(record, 1.0, rate_func=linear), run_time=1.5)
    far = txt(f"{int(round(K.km[0]))} km away", cfg.FONT["section"], cfg.GOLD).move_to([SIDE, 1.1, 0])
    which = txt("which way?", cfg.FONT["body"], cfg.WHITE).move_to([SIDE, 0.1, 0])
    scene.play(FadeIn(far), run_time=0.4)
    play_in(scene, t, 1, FadeIn(which), run_time=0.4)

    # --- 1. one circle, then two places -----------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    grown = [Knob(0.0) for _ in range(3)]

    def rings() -> VGroup:
        out = VGroup()
        for c, g, color in zip(K.circles, grown, COLORS):
            if g() > 0.01:
                out.add(P.circle(pm.Circle(c.h, c.k, c.r * g()), color, 5.5))
        return out
    loops = ghost(scene, rings)
    loops.alpha = 1.0
    scene.play(grown[0].to(loops, 1.0), FadeOut(which), run_time=1.2)
    first = K.circles[0]
    a = Knob(0.2)
    query = ghost(scene, lambda: VGroup(P.dot(first.point(a()), cfg.SPECIAL, 0.12), eq("?", cfg.FONT["section"], cfg.WHITE).move_to(P.p(first.point(a())) + 0.45 * np.array([np.cos(a()), np.sin(a()), 0]))))
    scene.play(query.fade_to(1.0), run_time=0.3)
    scene.play(a.to(query, 1.5), run_time=1.6)
    stop(record)
    scene.play(query.fade_to(0.0), FadeOut(record), run_time=0.3)
    second = txt(f"{int(round(K.km[1]))} km", cfg.FONT["section"], cfg.TEAL).move_to([SIDE, 0.1, 0])
    scene.play(grown[1].to(loops, 1.0), FadeIn(second), run_time=1.2)
    spots = VGroup(*[P.dot(p, cfg.SPECIAL, 0.16) for p in K.candidates])
    two = txt("two places left", cfg.FONT["body"], cfg.SPECIAL).move_to([SIDE, -2.0, 0])
    scene.play(LaggedStart(*[FadeIn(s, scale=3) for s in spots], lag_ratio=0.4), FadeIn(two), run_time=1.0)

    # --- 2. the third circle decides -----------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    third = txt(f"{int(round(K.km[2]))} km", cfg.FONT["section"], cfg.PERIWINKLE).move_to([SIDE, -0.9, 0])
    scene.play(grown[2].to(loops, 1.0), FadeIn(third), FadeOut(two), run_time=1.4)
    scene.play(FadeOut(spots[1]), Flash(P.p(K.epicentre), color=cfg.SPECIAL, line_length=0.45, flash_radius=0.35, num_lines=16), run_time=0.8)
    name = result_label("epicentre", cfg.SPECIAL, cfg.FONT["title"]).move_to([SIDE, -2.3, 0])
    cue(scene, t, beat_time(scene, 2) + 4.2)
    scene.play(FadeIn(name, scale=1.05), run_time=0.6)

    # --- 3. your phone ------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    stop(loops, query, waves)
    clear(scene, run_time=0.5)
    phone_at = np.array([0.0, -1.08, 0])
    sats = [np.array([-2.61, 0.36, 0]), np.array([-0.41, 0.99, 0]), np.array([2.40, 0.60, 0])]
    phone = VGroup(RoundedRectangle(width=0.62, height=1.1, corner_radius=0.12, stroke_color=cfg.WHITE, stroke_width=4, fill_color="#17324A", fill_opacity=1),
                   Dot(radius=0.11, color=cfg.SPECIAL)).move_to(phone_at)
    fleet = VGroup(*[VGroup(halo(0.55, c, 4, 0.14), *[Rectangle(width=0.5, height=0.26, stroke_color=cfg.WHITE, stroke_width=1.5, fill_color="#2E6BB0", fill_opacity=1).shift(RIGHT * s * 0.5) for s in (-1, 1)],
                            RoundedRectangle(width=0.36, height=0.36, corner_radius=0.06, stroke_width=0, fill_color="#DCE8F2", fill_opacity=1)).move_to(s) for s, c in zip(sats, COLORS)])
    g = Knob(0.02)

    def shells() -> VGroup:
        out = VGroup()
        for s, c in zip(sats, COLORS):
            r = float(np.linalg.norm(phone_at - s)) * g()
            out.add(Circle(radius=r, stroke_color=c, stroke_width=4, fill_color=c, fill_opacity=0.035).move_to(s),
                    Ellipse(width=2 * r, height=0.5 * r, stroke_color=c, stroke_width=2, stroke_opacity=0.5).move_to(s),
                    Ellipse(width=0.5 * r, height=2 * r, stroke_color=c, stroke_width=2, stroke_opacity=0.35).move_to(s))
        return out
    balls = ghost(scene, shells)
    balls.keep_in_frame = True
    scene.play(FadeIn(fleet), FadeIn(phone), run_time=0.6)
    scene.play(balls.fade_to(1.0, rate_func=early(0.2)), g.to(balls, 1.0), run_time=2.2)
    here = on_panel(txt("spheres, not circles", cfg.FONT["body"], cfg.WHITE), cfg.MUTED, 0.22, 0.95).move_to([0, -3.42, 0])
    scene.play(Flash(phone_at, color=cfg.SPECIAL, line_length=0.35, flash_radius=0.75), FadeIn(here), run_time=0.7)
    finish(scene, t, fill=lambda rest: [Indicate(phone[1], color=cfg.WHITE, scale_factor=1.6)])
