"""Scene 03 — a number at every point. A 3D wireframe room turns slowly: a
blue window on the left wall, an orange heater on the right. Three
thermometer readings pin themselves to the floor (18, 22 and 26 °C, from the
model's room map). The floor then rises into a temperature landscape — a
scalar field drawn as height, cold blue to warm orange — while
T = T(x, y, z, t) writes itself. A short scalar-field label sits above the caption safe area. A turning 3D
plane of live wind vectors follows beside
v = v(x, y, z, t). Two chips name what each field describes (molecules,
air) and a purple question asks whether a field needs anything underneath.
"""

from manim_scenes.common import *

HALF = 3.2      # half-width of the room floor (scene units); model x = -1 .. 1 maps onto it


class Scene03ANumberAtEveryPoint(Scene):
    def construct(self) -> None:
        play_scene(self)


def room_temp(x: np.ndarray, z: np.ndarray) -> np.ndarray:
    return pm.room_temperature(x / HALF, z / HALF)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "03", "A number at every point")
    rise = Knob(0.0)
    stage = Stage((0.0, -0.4, 0.0), zoom=0.88, yaw=-0.45, pitch=0.42, sway=0.03)
    corners = [np.array([x, y, z]) for x in (-HALF, HALF) for y in (0.0, 3.0) for z in (-HALF, HALF)]
    edges = [(a, b) for a in corners for b in corners if np.sum(np.abs(a - b) > 1e-9) == 1 and tuple(a) < tuple(b)]
    room = [Segment(a, b, cfg.MUTED, width=2.5, opacity=0.55) for a, b in edges]
    window = Face([(-HALF, 0.8, -1.3), (-HALF, 2.4, -1.3), (-HALF, 2.4, 1.3), (-HALF, 0.8, 1.3)], cfg.BLUE, opacity=0.35,
                  edge_opacity=0.9)
    heater = Block((HALF - 0.25, 0.6, 0.0), (0.4, 1.2, 2.2), cfg.ORANGE)
    stage.add_body(*room, window, heater)
    field_sheet(stage, lambda x, z: rise.value * (room_temp(x, z) - pm.ROOM["window"]) / 8 * 1.8,
                             cfg.BLUE, span_x=HALF, span_z=HALF, nx=34, nz=34, hot=cfg.ORANGE,
                             heat=lambda x, z: (room_temp(x, z) - pm.ROOM["window"]) / (pm.ROOM["heater"] - pm.ROOM["window"]),
                             width=1.8, opacity=0.65, glow=False)
    show(scene, stage, 1.2)
    scene.play(*stage.turn(yaw=-0.3), run_time=2.5)

    # --- 1. Three readings ---------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    readings = []
    for x_model, key, color in ((-1.0, "window", cfg.BLUE), (0.0, "middle", cfg.WHITE), (1.0, "heater", cfg.ORANGE)):
        point = (x_model * HALF * 0.88, 0.0, 0.0)
        label = chip(f"{qd.fixed(pm.ROOM[key], 0)} °C", color, cfg.FONT["body"])
        tag = Tag(label, lambda p=point: (p[0], rise.value * (room_temp(np.array(p[0]), np.array(0.0)) - pm.ROOM["window"])
                                          / 8 * 1.8 + 0.9, p[2]))
        tag.presence = 0.0
        stage.add_overlay(tag)
        readings.append(tag)
    for tag, wait in zip(readings, (2.2, 1.6, 0.0)):
        scene.play(stage.fade(tag, 1.0), run_time=0.7)
        scene.wait(wait)

    # --- 2. A number at every point: the landscape ------------------------------------------------------------------------
    beat(scene, t, 2)
    law = eq(r"T = T(x, y, z, t)", cfg.FONT["section"], cfg.WHITE).move_to(UP * 3.2)
    scene.play(rise.to(stage, 1.0), run_time=2.6)
    scene.play(Write(law), run_time=1.4)
    play_in(scene, t, 3, *stage.turn(yaw=-0.1, pitch=0.55), run_time=4.0)

    # --- 3. Scalar field ------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    tag = boxed(txt("scalar field", cfg.FONT["section"], cfg.CYAN), cfg.CYAN)
    tag.move_to(DOWN * 2.75)
    scene.play(FadeIn(tag, shift=UP * 0.15), run_time=0.8)

    # --- 4. Wind: a vector field -----------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stage, 0.7, FadeOut(law), FadeOut(tag))
    clock = Knob(0.0)
    wind_stage = Stage((0.0, 0.5, 0.0), zoom=0.9, yaw=-0.12, pitch=0.72, sway=0.025)
    wind_stage.add_body(Grid((0, 0, 0), (1, 0, 0), (0, 0, 1), (-5.8, 5.8), (-2.6, 2.6),
                             step=1.0, color=cfg.GRID, opacity=0.22, width=1.1))

    def wind(p):
        x, _, z = p
        phase = clock.value
        return np.array([1.0 + 0.55 * np.sin(0.7 * z + 0.6 * phase), 0.0,
                         0.6 * np.sin(0.8 * x - 0.5 * phase) + 0.25 * np.cos(z)])

    for x in np.linspace(-5.0, 5.0, 7):
        for z in np.linspace(-2.1, 2.1, 5):
            base = np.array([x, 0.12, z])
            wind_stage.add_overlay(Vector(base, lambda b=base: b + 0.65 * wind(b),
                                          cfg.CYAN, width=0.055, tip=0.19, glow=False))
    drive(wind_stage, clock, 1.0)
    show(scene, wind_stage, 2.0)
    law2 = eq(r"\mathbf{v} = \mathbf{v}(x, y, z, t)", cfg.FONT["section"], cfg.WHITE).move_to(UP * 3.0)
    scene.play(Write(law2), run_time=1.2)
    vtag = boxed(txt("vector field", cfg.FONT["section"], cfg.CYAN), cfg.CYAN).move_to(DOWN * 2.75)
    scene.play(FadeIn(vtag, shift=UP * 0.15), run_time=0.8)

    # --- 5. Does a field need a substance? ---------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, wind_stage, 0.7, FadeOut(law2), FadeOut(vtag))
    pairs = VGroup(
        VGroup(txt("temperature", cfg.FONT["body"], cfg.ORANGE), eq(r"\to", cfg.FONT["body"], cfg.MUTED),
               txt("moving molecules", cfg.FONT["body"], cfg.MUTED)).arrange(RIGHT, buff=0.35),
        VGroup(txt("wind", cfg.FONT["body"], cfg.CYAN), eq(r"\to", cfg.FONT["body"], cfg.MUTED),
               txt("moving air", cfg.FONT["body"], cfg.MUTED)).arrange(RIGHT, buff=0.35),
    ).arrange(DOWN, buff=0.5).move_to(UP * 1.2)
    scene.play(LaggedStart(*[FadeIn(p, shift=RIGHT * 0.2) for p in pairs], lag_ratio=0.5), run_time=1.8)
    ask = chip('A fundamental field?', cfg.FIELD, cfg.FONT["section"]).move_to(DOWN * 1.8)
    scene.play(FadeIn(ask, scale=1.08), run_time=0.9)
    finish(scene, t, fill=lambda s: [Indicate(ask, color=cfg.WHITE, scale_factor=1.04, run_time=s)])
