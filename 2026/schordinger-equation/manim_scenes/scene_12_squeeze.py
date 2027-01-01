"""Scene 12 — Size makes colour: the answer. On the left a real crystal, on the right its
electron, resting on the lowest step of a glass box as wide as the crystal. The electron falls
and the dot flashes red (6.2 nm). The dot is squeezed: the wave bends more, the step
climbs, the fall grows and the glow runs through orange, yellow and green to blue
(2.1 nm). E = hc/λ links the larger gap to a shorter wavelength. The bottles
return with their crystals drawn above them, at one scale.
"""

from manim_scenes.sch_props import *

CX, CY = -4.1, 0.35                   # the crystal
BX, LOW, FLOOR = 3.12, -3.0, -0.75     # the box: centre, lower shelf, upper floor (screen heights)
PER_NM, PER_EV = 0.60, 3.1            # box width per nm; height of the step above its floor per eV


DEPTH, GLASS_TOP = 0.68, 3.05


class Scene12Squeeze(Scene):
    def construct(self) -> None:
        play_scene(self)


def step_y(size: float) -> float:
    return FLOOR + PER_EV * pm.squeeze(size)


def plate(size: float, y: float) -> np.ndarray:
    """A horizontal surface spanning the width of the crystal."""
    w = PER_NM * size / 2
    return np.array([[-w, y, -DEPTH], [w, y, -DEPTH], [w, y, DEPTH], [-w, y, DEPTH]])


def sheet(size: float) -> np.ndarray:
    """Extrude the one-dimensional ground-state profile through the box."""
    u, z = np.meshgrid(np.linspace(0, 1, 49), np.linspace(-DEPTH, DEPTH, 7))
    return np.stack([(u - 0.5) * size * PER_NM, step_y(size) + 0.56 * np.sin(np.pi * u), z], axis=-1)


def glass_room(size: Knob, drop: Knob) -> tuple[Stage, GlowDots]:
    stage = Stage(at=[BX, -0.12, 0], yaw=0.40, pitch=0.27, distance=24, sway=0.03)
    stage.add_body(LiveFace(lambda: plate(size(), FLOOR), cfg.WALL, 0.13, 0.62))
    stage.add_body(LiveFace(lambda: plate(size(), step_y(size())), cfg.TOTAL, 0.10, 0.58))
    stage.add_body(LiveFace(plate(pm.RED.size + 1.0, LOW), cfg.MUTED, 0.16, 0.75))

    for sign in (-1, 1):
        def wall_points(sign=sign):
            x = sign * PER_NM * size() / 2
            return np.array([[x, FLOOR, -DEPTH], [x, GLASS_TOP, -DEPTH],
                             [x, GLASS_TOP, DEPTH], [x, FLOOR, DEPTH]])
        stage.add_body(LiveFace(wall_points, cfg.WALL, 0.17, 0.76))

    stage.add_body(Mesh(lambda: sheet(size()), cfg.ELECTRON, width=2.5, opacity=0.82))
    stage.add_body(Curve(lambda: sheet(size())[3], cfg.ELECTRON, width=4.2, bias=0.08))

    def marker():
        lev = step_y(size())
        return np.array([[0, lev + (LOW - lev) * drop(), 0.0]])

    electron = stage.add_body(GlowDots(marker, cfg.WHITE, radius=0.13))
    return stage, electron


def gap_arrow(stage: Stage, size: float) -> VGroup:
    """Follow the level in screen space while the glass walls move."""
    x = 6.12
    start = stage.screen_point([PER_NM * size / 2, step_y(size), 0])
    low = stage.screen_point([PER_NM * size / 2, LOW, 0])[1]
    y = start[1]
    tint = light(pm.dot_wavelength(size))
    guide = dashed_path(start, [x + 0.20, y, 0], cfg.TOTAL, 3, 0.70, count=8)
    spine = Line([x, y - 0.08, 0], [x, low + 0.30, 0], stroke_color=tint, stroke_width=10)
    tip = Polygon([x, low + 0.05, 0], [x - 0.20, low + 0.39, 0], [x + 0.20, low + 0.39, 0],
                  stroke_width=0, fill_color=tint, fill_opacity=1)
    # The lower part of the gap is schematic.
    split = low + 0.92
    breaks = VGroup(*[Line([x - 0.24, split + d - 0.075, 0], [x + 0.24, split + d + 0.075, 0],
                            stroke_color=cfg.WHITE, stroke_width=3.5) for d in (-0.08, 0.08)])
    return VGroup(guide, spine, tip, breaks)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "12")
    clock = Clock(scene)
    size, shine, drop = Knob(pm.RED.size), Knob(0.15), Knob(0.0)
    hue = lambda: light(pm.dot_wavelength(size()))
    dot = picture(scene, lambda px: crystal_pixels(size(), mu.view_rotation(0.3 * clock() + 0.4, 0.35), px, 4.3, glow=hue(), shine=shine()), 7.6, [CX, CY, 0], px=520)

    # --- 0. the dot and its electron ----------------------------------------------------------------------------
    room, electron = glass_room(size, drop)
    scene.play(dot.fade_to(1.0), run_time=0.8)
    cue(scene, t, 3.2)
    show(scene, room, 0.8)
    glow = ghost(scene, lambda: gap_arrow(room, size()))
    scene.play(glow.fade_to(1.0), *room.turn(yaw=0.27, pitch=0.23), run_time=1.1)
    name = txt("lowest step", cfg.FONT["body"], cfg.TOTAL).move_to([BX, 3.5, 0])
    cue(scene, t, 6.6)
    scene.play(FadeIn(name), run_time=0.5)

    def fall(run: float = 0.7) -> None:
        scene.play(drop.to(dot, 1.0, rate_func=rush_into), run_time=run)
        scene.play(shine.to(dot, 1.0, rate_func=rush_from), run_time=0.35)
        scene.play(shine.to(dot, 0.55), room.fade(electron, 0.0, rate_func=early(0.4)), run_time=0.8)
        drop.value = 0.0
        scene.play(room.fade(electron, 1.0), run_time=0.35)
    cue(scene, t, 9.0)
    fall()
    if time_left(scene, t, 1) > 2.6:
        fall()

    # --- 1. squeeze ---------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(name), run_time=0.3)
    squeeze = [Arrow([CX + d * 3.7, CY, 0], [CX + d * 2.95, CY, 0], buff=0, color=cfg.WALL, stroke_width=12, max_tip_length_to_length_ratio=0.5) for d in (-1, 1)]
    scene.play(*[FadeIn(a) for a in squeeze], run_time=0.4)
    words = [txt("less room", cfg.FONT["body"], cfg.WALL), txt("more bending", cfg.FONT["body"], cfg.BEND), txt("higher step", cfg.FONT["body"], cfg.TOTAL)]
    for w in words:
        w.move_to([BX, 3.5, 0])
    scene.play(FadeIn(words[0], rate_func=early(0.3)), size.to(dot, 5.4), shine.to(dot, 0.7), *room.turn(yaw=0.36), run_time=2.4)
    scene.play(FadeOut(words[0]), run_time=0.3)
    scene.play(FadeIn(words[1], rate_func=early(0.3)), size.to(dot, 5.0), run_time=2.3)
    scene.play(FadeOut(words[1]), run_time=0.3)
    scene.play(FadeIn(words[2], rate_func=early(0.3)), size.to(dot, pm.ORANGE.size), run_time=2.2)

    # --- 2. the fall gets bigger --------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(words[2]), *[FadeOut(a) for a in squeeze], shine.to(dot, 1.0), run_time=0.5)
    label = ghost(scene, live_number(lambda: size(), "nm", [CX, -3.25, 0], decimals=1, color=cfg.WALL, size=cfg.FONT["section"]))
    scene.play(label.fade_to(1.0), run_time=0.4)
    for d, at, run in ((pm.YELLOW, 2.0, 1.2), (pm.GREEN, 3.6, 1.3), (pm.BLUE, 5.3, 1.4)):
        cue(scene, t, beat_time(scene, 2) + at)
        play_in(scene, t, 3, size.to(dot, d.size), run_time=run)
    law = eq(r"E_{\mathrm{photon}}=\frac{hc}{\lambda}", cfg.FONT["section"], cfg.TOTAL).move_to([CX, 3.35, 0])
    cue(scene, t, beat_time(scene, 2) + 8.2)
    scene.play(FadeIn(law), run_time=0.7)
    shorter = txt("higher energy · shorter wavelength", cfg.FONT["small"], cfg.ELECTRON).move_to([CX, -2.35, 0])
    cue(scene, t, beat_time(scene, 2) + 12.35)
    scene.play(FadeIn(shorter, shift=UP * 0.1), run_time=0.65)
    beat(scene, t, 3)

    # --- 3. the smallest are blue -------------------------------------------------------------------------------
    clear(scene, clock.motor, run_time=0.5)
    row = Bottles(at=(0, -2.75, 0), zoom=1.02, yaw=0.0, pitch=0.13)
    for k in row.shine:
        k.value = 1.0
    row.lamp.value = 1.0
    show(scene, row.stage, 0.7)
    gems = []
    for k, d in enumerate(pm.DOTS):
        x = row.above(k)[0]
        gems.append(picture(scene, lambda px, d=d: crystal_pixels(d.size, mu.view_rotation(0.3 * clock() + d.nm, 0.35), px, 3.9, glow=light(d.nm), shine=0.75), 3.1, [x, 1.95, 0], px=230))
    scene.play(*[g.fade_to(1.0) for g in gems], run_time=0.9)
    tiny = result_label("the smallest are blue", cfg.GOLD, cfg.FONT["section"]).move_to([0, 3.72, 0])
    scene.play(FadeIn(tiny), run_time=0.6)

    # --- 4. why -------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(tiny), run_time=0.3)
    chain = VGroup(txt("smaller room", cfg.FONT["body"], cfg.WALL), eq(r"\rightarrow", cfg.FONT["body"]), txt("more bending", cfg.FONT["body"], cfg.BEND), eq(r"\rightarrow", cfg.FONT["body"]), txt("bluer light", cfg.FONT["body"], light(pm.BLUE.nm))).arrange(RIGHT, buff=0.35).move_to([0, 3.72, 0])
    cue(scene, t, beat_time(scene, 4) + 2.6)
    scene.play(FadeIn(chain[0]), run_time=0.5)
    cue(scene, t, beat_time(scene, 4) + 4.6)
    scene.play(FadeIn(chain[1:3]), run_time=0.5)
    cue(scene, t, beat_time(scene, 4) + 6.8)
    scene.play(FadeIn(chain[3:]), run_time=0.5)
    finish(scene, t, row.stage, drift=0.06)
