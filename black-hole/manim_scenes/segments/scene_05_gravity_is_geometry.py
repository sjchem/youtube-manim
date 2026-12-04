"""Scene 05 — gravity is geometry. A gold 1915 chip. Four flat wireframe
sheets stacked along a purple time arrow merge into a single sheet:
spacetime. A glowing Sun sinks into the sheet and it dips beneath it; a blue
Earth rolls around the dip on its orbit, trailing a cyan geodesic. The diagram
rises as it deepens and tilts to reveal its interior. The gold mass sits in the
lowest part of the well; the blue body follows its surface, with natural depth
ordering between the two spheres and a wireframe behind the visible markers.
Two chips
flag the picture honestly: it is only an analogy, and time is warped too. A
1919 eclipse diagram follows: the Moon covers the Sun, and starlight grazing
the Sun bends on its way to Earth, so the star is seen shifted outward along
the dashed line of sight (deflection exaggerated). Einstein's field equations
appear with the geometry side in cyan and the energy–momentum side in coral,
each under a labelled brace, and the sheet ripples gently at the end.
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene05GravityIsGeometry(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "05")
    clock, lift, dip = Knob(0.0), Knob(1.0), Knob(0.0)

    # --- 0. Space and time woven together ----------------------------------------------------------------------
    year = chip(str(pm.HISTORY["einstein_gr"]), cfg.GOLD, cfg.FONT["section"]).move_to(UP * 3.5 + LEFT * 5.6)
    stage = Stage(DOWN * 0.4, zoom=0.78, yaw=-0.35, pitch=0.42, sway=0.03)
    drive(stage, clock, 1.0)

    def sheet_height(k: int):
        def height(X, Z):
            R = np.sqrt(X * X + Z * Z)
            well = dip.value * 2.6 * (pm.potential_well(R, 1.0, 0.9) + 1 / np.sqrt(8.0 ** 2 + 0.81))
            return lift.value * 1.1 * (k - 1.5) + well
        return height

    sheets = [field_sheet(stage, sheet_height(k), cfg.SPACETIME, span_x=5.6, span_z=3.6, nx=36, nz=24, heat_scale=2.2,
                          opacity=0.45 if k else 0.8, width=1.8) for k in range(4)]
    time_axis = Vector((-6.4, -2.2, -3.8), (-6.4, 2.6, -3.8), cfg.QUANTUM, width=0.08)
    stage.add_overlay(time_axis)
    time_tag = Tag(txt("time", cfg.FONT["body"], cfg.QUANTUM), (-6.4, 2.6, -3.8), UP * 0.4)
    stage.add_overlay(time_tag)
    show(scene, stage, 1.2, FadeIn(year))
    scene.play(*stage.turn(yaw=-0.05), run_time=3.0)
    woven = chip("spacetime", cfg.CYAN, cfg.FONT["body"]).move_to(DOWN * 3.1)
    scene.play(lift.to(stage, 0.0, rate_func=smooth), *[stage.fade(s, 0.0) for s in sheets[1:]],
               stage.fade(time_axis, 0.0), stage.fade(time_tag, 0.0), FadeIn(woven), run_time=2.6)
    for s in sheets[1:]:
        stage.drop(s)
    sheet = sheets[0]
    sheet.keep_in_frame = True
    sheet.bias = -100.0  # wireframe backdrop for the surface-following markers
    play_in(scene, t, 1, stage.fade(sheet, 1.0), *stage.turn(yaw=-0.15), run_time=0.8)

    # --- 1. Matter bends spacetime ----------------------------------------------------------------------------
    beat(scene, t, 1)
    sun = Ball(lambda: np.array([0.0, sheet_height(0)(np.array([0.0]), np.array([0.0]))[0] + 0.18, 0.0]), 0.55,
               cfg.STAR_SURFACE)
    # Seat the mass marker inside the depression. Both spheres retain their
    # actual projected depth, so the foreground planet can pass in front.
    sun.bias = 0.0
    sun_glow = Halo(sun, cfg.GOLD, reach=2.2, layers=40, peak=0.12)
    sun_glow.bias = -0.01
    sun.presence = sun_glow.presence = 0.0
    stage.add_body(sun_glow, sun)
    scene.play(FadeOut(woven), FadeOut(year), stage.fade(sun, 1.0), stage.fade(sun_glow, 1.0), run_time=0.8)
    play_in(scene, t, 2, dip.to(stage, 1.0, rate_func=smooth), stage.glide(UP * 2.0),
            stage.zoom_to(0.60), *stage.turn(pitch=0.82), run_time=3.2)

    # --- 2. The Earth follows a geodesic --------------------------------------------------------------------
    beat(scene, t, 2)
    a = 3.1
    h_orbit = float(sheet_height(0)(np.array([a]), np.array([0.0]))[0])
    start_clock = clock.value

    def earth_pos(time=None):
        u = 0.9 * ((clock.value if time is None else time) - start_clock)
        return np.array([a * np.cos(u), h_orbit + 0.22, a * np.sin(u)])

    earth = Ball(earth_pos, 0.22, cfg.EARTH_BLUE)
    trail = Curve(lambda: np.array([earth_pos(clock.value - d) for d in np.linspace(0, 4.5, 50)]), cfg.CYAN, width=4)
    earth.bias = 0.0
    trail.bias = -50.0  # above the mesh, below either sphere
    earth.presence = trail.presence = 0.0
    stage.add_body(earth, trail)
    scene.play(stage.fade(earth, 1.0), stage.fade(trail, 1.0), run_time=0.8)
    geo = chip("geodesic", cfg.CYAN, cfg.FONT["body"]).move_to(DOWN * 3.1)
    scene.play(FadeIn(geo, shift=UP * 0.15), *stage.turn(yaw=0.3), run_time=2.4)
    play_in(scene, t, 3, *stage.turn(yaw=0.6), run_time=3.0)

    # --- 3. Only an analogy; time is warped too ----------------------------------------------------------------
    beat(scene, t, 3)
    analogy = chip("only an analogy", cfg.ORANGE, cfg.FONT["body"])
    warped = chip("time is warped too", cfg.QUANTUM, cfg.FONT["body"])
    VGroup(analogy, warped).arrange(RIGHT, buff=0.6).move_to(DOWN * 3.1)
    scene.play(fade_through(geo, analogy), run_time=0.8)
    scene.wait(3.0)
    scene.play(FadeIn(warped, shift=UP * 0.15), run_time=0.8)
    play_in(scene, t, 4, *stage.turn(yaw=0.95), run_time=3.0)

    # --- 4. Light bends: the 1919 eclipse --------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stage, 0.7, FadeOut(analogy), FadeOut(warped))
    sun2 = bead(LEFT * 1.2 + DOWN * 0.4, cfg.STAR_SURFACE, 1.0, glow=1.2)
    moon = Circle(radius=0.98, stroke_width=0, fill_color=cfg.VOID, fill_opacity=1).move_to(sun2.get_center())
    corona = halo(1.9, cfg.GOLD, layers=6, peak_opacity=0.16).move_to(sun2.get_center())
    earth2 = bead(RIGHT * 6.2 + DOWN * 0.4, cfg.EARTH_BLUE, 0.3, glow=0.8)
    star = glow_dot([-6.9, 0.55, 0], cfg.WHITE, 0.1)
    # True path: straight in, bent while grazing the Sun, straight on to Earth (bending exaggerated).
    path = VMobject(stroke_color=cfg.GOLD, stroke_width=5).set_points_smoothly(
        [np.array([-6.9, 0.55, 0]), np.array([-3.6, 0.72, 0]), np.array([-1.2, 0.86, 0]), np.array([1.4, 0.62, 0]),
         np.array([4.0, 0.0, 0]), earth2.get_center() + LEFT * 0.3])
    glow = path.copy().set_stroke(cfg.GOLD, width=16, opacity=0.15)
    scene.play(FadeIn(corona), FadeIn(sun2), FadeIn(earth2), FadeIn(star), run_time=0.8)
    scene.play(FadeIn(moon), run_time=0.8)
    eclipse = chip(f"{pm.HISTORY['eclipse']} eclipse", cfg.GOLD, cfg.FONT["body"]).move_to(UP * 3.3)
    scene.play(Create(glow), Create(path), FadeIn(eclipse), run_time=2.4)
    sight = DashedLine(earth2.get_center() + LEFT * 0.3, [-6.9, 2.35, 0], color=cfg.WHITE, dash_length=0.16, stroke_width=3)
    ghost = glow_dot([-6.9, 2.35, 0], cfg.WHITE, 0.1).set_opacity(0.7)
    seen = txt("seen here", cfg.FONT["small"], cfg.WHITE).next_to(ghost, RIGHT, buff=0.3).shift(UP * 0.2)
    real = txt("really here", cfg.FONT["small"], cfg.MUTED).next_to(star, DOWN, buff=0.3).shift(RIGHT * 0.6)
    scene.play(Create(sight), FadeIn(ghost), FadeIn(seen), FadeIn(real), run_time=1.6)
    exaggerated = txt("bending exaggerated", cfg.FONT["tiny"], cfg.MUTED).move_to(DOWN * 3.1)
    play_in(scene, t, 5, FadeIn(exaggerated), run_time=0.6)

    # --- 5. The field equations ---------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(sun2, moon, corona, earth2, star, path, glow, eclipse, sight, ghost, seen, real, exaggerated)),
               run_time=0.7)
    efe = eq([r"G_{\mu\nu} + \Lambda g_{\mu\nu}", r"=", r"\frac{8\pi G}{c^4}", r"\,T_{\mu\nu}"], 74)
    paint(efe, {0: cfg.SPACETIME, 2: cfg.WHITE, 3: cfg.ENERGY}).move_to(UP * 0.7)
    scene.play(Write(efe), run_time=2.2)
    left_brace = Brace(efe[0], DOWN, color=cfg.SPACETIME, buff=0.2)
    right_brace = Brace(VGroup(efe[2], efe[3]), DOWN, color=cfg.ENERGY, buff=0.2)
    geometry = txt("geometry", cfg.FONT["body"], cfg.SPACETIME).next_to(left_brace, DOWN, buff=0.2)
    content = txt("energy & momentum", cfg.FONT["body"], cfg.ENERGY).next_to(right_brace, DOWN, buff=0.2)
    scene.play(GrowFromCenter(left_brace), FadeIn(geometry), run_time=1.0)
    scene.wait(0.6)
    play_in(scene, t, 6, GrowFromCenter(right_brace), FadeIn(content), run_time=1.0)

    # --- 6. Spacetime responds ------------------------------------------------------------------------------------
    beat(scene, t, 6)
    responds = chip("spacetime responds", cfg.GREEN, cfg.FONT["body"]).move_to(DOWN * 3.1)
    scene.play(FadeIn(responds, shift=UP * 0.15), run_time=0.7)
    finish(scene, t, fill=lambda s: [Indicate(efe, color=cfg.WHITE, scale_factor=1.03, run_time=s)])
