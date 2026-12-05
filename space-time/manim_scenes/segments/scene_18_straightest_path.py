"""Sequence 18 — the straightest path. A puck glides across a flat panel
leaving equally spaced strobe marks: straight, constant speed. A wireframe
globe turns to show London and Tokyo; the computed great-circle route
between them glows gold over the top of the world. The globe moves aside
and a Mercator map shows the same route as a curve, next to a dashed
straight line between the cities. Two measured lengths: the great circle
≈ 9,600 km (gold) and the map's straight line ≈ 11,300 km (muted), both
computed on the globe. Boxed: geodesics. A spacetime diagram finishes:
a timelike geodesic inside the light cone (falling objects) and a null
geodesic along it (light).
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene18StraightestPath(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "18")

    # --- 0. Straight lines at constant speed ---------------------------------------------------------------
    table = panel(13.0, 3.6).move_to(UP * 0.3)
    puck = Circle(radius=0.3, stroke_color=cfg.WHITE, stroke_width=3, fill_color=cfg.STEEL, fill_opacity=1)
    puck.move_to(LEFT * 5.6 + DOWN * 0.5)
    end = RIGHT * 5.6 + UP * 1.1
    scene.play(FadeIn(table), FadeIn(puck), run_time=0.8)
    marks = VGroup()
    for k in range(1, 8):
        p = puck.get_center()
        marks.add(Dot(p, radius=0.07, color=cfg.MEASURE))
        scene.add(marks[-1])
        scene.play(puck.animate(rate_func=linear).move_to(LEFT * 5.6 + DOWN * 0.5 + (end - (LEFT * 5.6 + DOWN * 0.5)) * k / 7),
                   run_time=0.7)
    no_force = chip("no force: straight, steady", cfg.MEASURE, cfg.FONT["body"]).move_to(DOWN * 2.6)
    scene.play(FadeIn(no_force, shift=UP * 0.15), run_time=0.8)
    play_in(scene, t, 1, FadeIn(chip("straight, on a curved world?", cfg.WHITE, cfg.FONT["body"]).move_to(UP * 3.1)),
            run_time=0.8)

    # --- 1. London to Tokyo on the globe -------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.6)
    Rg = 2.7
    stage = Stage(UP * 0.0, zoom=1.15, yaw=-2.25, pitch=0.8, sway=0.0)
    stage.add_body(TexturedGlobe((0.,0.,0.), Rg, longitude_offset=.5, graticule=True, perspective=True,
                                  light=(-.35,.65,1.25)))
    london, tokyo = pm.CITIES["London"], pm.CITIES["Tokyo"]
    route_ll = pm.great_circle(london, tokyo, 120)
    # Convert the model's longitude convention into a right-handed camera
    # frame: east is -z when Greenwich is +x and the north pole is +y.
    def globe_point(lat, lon):
        return pm.sphere_point(np.radians(lat), np.radians(lon), Rg*1.02)*np.array([1.,1.,-1.])
    route = np.array([globe_point(la, lo) for la, lo in route_ll])
    city_pts = [globe_point(*c) for c in (london, tokyo)]
    dots = [Ball(p, 0.1, cfg.CORAL) for p in city_pts]
    for d in dots:
        d.bias = 9.0
    path = Curve(route, cfg.GOLD, width=6.0)
    path.bias = 8.0
    path.presence = 0.0
    stage.add_body(*dots, path)
    names = [Tag(txt(n, cfg.FONT["small"], cfg.CORAL), p, off) for n, p, off in
             (("London", city_pts[0], LEFT * 1.1 + DOWN * 0.55), ("Tokyo", city_pts[1], LEFT * 0.35 + UP * 0.70))]
    stage.add_overlay(*names)
    show(scene, stage, 1.0)
    scene.play(*stage.turn(yaw=-2.55), run_time=2.0)
    play_in(scene, t, 2, stage.fade(path, 1.0, rate_func=linear), run_time=2.4)

    # --- 2. On a flat map the route looks curved ----------------------------------------------------------
    beat(scene, t, 2)
    scene.play(stage.glide(LEFT * 4.6 + UP * 0.4), stage.zoom_to(0.62), run_time=1.0)
    world = map_panel(9.0, 4.5, RIGHT * 2.6 + UP * 0.2)
    map_route = VMobject(stroke_color=cfg.GOLD, stroke_width=6).set_points_smoothly(
        [world.to_screen(la, lo) for la, lo in route_ll])
    a, b = world.to_screen(*london), world.to_screen(*tokyo)
    straight = DashedLine(a, b, stroke_color=cfg.MUTED, stroke_width=4, dash_length=0.15)
    pins = VGroup(Dot(a, radius=0.1, color=cfg.CORAL), Dot(b, radius=0.1, color=cfg.CORAL))
    scene.play(FadeIn(world), FadeIn(pins), run_time=0.8)
    scene.play(Create(map_route), run_time=1.6)
    scene.play(Create(straight), run_time=1.0)
    play_in(scene, t, 3, Indicate(map_route, color=cfg.WHITE), run_time=1.4)

    # --- 3. The lengths, measured on the globe -------------------------------------------------------------------
    beat(scene, t, 3)
    gc = pm.great_circle_km(london, tokyo)
    rh = pm.rhumb_km(london, tokyo)
    gc_tag = txt(f"≈ {round(gc, -2):,.0f} km", cfg.FONT["body"], cfg.GOLD)
    rh_tag = txt(f"≈ {round(rh, -2):,.0f} km", cfg.FONT["body"], cfg.MUTED)
    gc_tag.move_to(RIGHT * 2.6 + DOWN * 2.6)
    rh_tag.next_to(gc_tag, RIGHT, buff=0.8)
    gc_row = VGroup(Line(LEFT * 0.4, RIGHT * 0.4, stroke_color=cfg.GOLD, stroke_width=6), gc_tag).arrange(RIGHT, buff=0.2)
    rh_row = VGroup(DashedLine(LEFT * 0.4, RIGHT * 0.4, stroke_color=cfg.MUTED, stroke_width=5), rh_tag).arrange(RIGHT,
                                                                                                                 buff=0.2)
    rows = VGroup(gc_row, rh_row).arrange(RIGHT, buff=0.9).move_to(RIGHT * 2.6 + DOWN * 2.8)
    scene.play(FadeIn(gc_row, shift=UP * 0.15), run_time=0.8)
    scene.wait(3.0)
    scene.play(FadeIn(rh_row, shift=UP * 0.15), run_time=0.8)
    play_in(scene, t, 4, Indicate(gc_tag, color=cfg.WHITE), run_time=1.2)

    # --- 4. Geodesics ---------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stage, 0.6, FadeOut(VGroup(world, map_route, straight, pins, rows)))
    word = boxed(txt("geodesics", cfg.FONT["title"], cfg.GOLD)).move_to(UP * 0.3)
    sub = txt("the straightest possible paths", cfg.FONT["body"], cfg.WHITE).next_to(word, DOWN, buff=0.4)
    play_in(scene, t, 5, FadeIn(word, scale=1.05), FadeIn(sub), run_time=1.0)

    # --- 5. Timelike and null geodesics -------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(word), FadeOut(sub), run_time=0.6)
    d = Diagram(LEFT * 2.8 + DOWN * 3.0, unit=1.0, x_range=(-4.0, 4.0), t_range=(0, 5.6), x_label="x", t_label="ct")
    cone = d.light_cone((0.0, 0.0), 4.8, opacity=0.1)
    timelike = d.path([(0, 0), (1.5, 4.8)], cfg.SPACETIME, 6)
    null = d.path([(0, 0), (4.8, 4.8)], cfg.LIGHT, 6)
    scene.play(FadeIn(d), FadeIn(cone), run_time=0.8)
    scene.play(Create(timelike), run_time=1.0)
    t1 = chip("timelike: falling objects", cfg.SPACETIME, cfg.FONT["small"]).move_to(RIGHT * 4.9 + UP * 1.6)
    scene.play(FadeIn(t1, shift=LEFT * 0.2), run_time=0.6)
    scene.wait(1.0)
    scene.play(Create(null), run_time=1.0)
    t2 = chip("null: light", cfg.LIGHT, cfg.FONT["small"]).move_to(RIGHT * 4.9 + UP * 0.6)
    scene.play(FadeIn(t2, shift=LEFT * 0.2), run_time=0.6)
    finish(scene, t, fill=lambda s: [Indicate(timelike, color=cfg.WHITE, run_time=s)])
