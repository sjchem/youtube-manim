"""Scene 05 — Freezing a fan. A three-blade fan turning ``FAN.turns_per_s``
times a second is only a soft blur. A strobe lamp reveals shaded blades
and a polished hub as the picture drops into labelled slow motion
(``FAN.slow_motion`` times slower). A faint ghost
shows the true blades; the bright fan is what each flash catches
(``FAN.seen``). Matched flashing (10 per second) catches the coral marker in
the same place every time: frozen. Slower flashing (9.5 per second) makes it
creep forward, and a rose arc measures the creep — half a turn each second
(``FAN.creep``). Then the split view: on the left the room, where the fan and
a teal camera turn together; on the right, inside the teal viewfinder, the
fan stands still while the room's dashed axes wheel backwards
(``FAN.in_camera``). "rotating frame" names it; a gold line says it is the
key to unmixing waves.
"""

from fractions import Fraction

from manim_scenes.lesson_flow import *

F = pm.FAN
BIG = np.array([-2.2, -0.35, 0.0])       # the single fan of beats 0–2
R_BIG = 2.35
LEFT_C = np.array([-3.9, -0.55, 0.0])    # the split view of beats 3–4
RIGHT_C = np.array([3.6, -0.55, 0.0])
R_SPLIT = 1.75
LAMP = np.array([4.3, 0.9, 0.0])


class Scene05FreezingFan(Scene):
    def construct(self) -> None:
        play_scene(self)


def lamp_icon(at) -> VGroup:
    body = RoundedRectangle(width=1.25, height=0.95, corner_radius=0.16, stroke_color=cfg.MUTED, stroke_width=3,
                            fill_color=cfg.PANEL, fill_opacity=1).move_to(at)
    lens = Circle(radius=0.32, stroke_color=cfg.SUM, stroke_width=3, fill_color=cfg.SUM, fill_opacity=0.25)
    lens.move_to(body.get_left() + RIGHT * 0.05).shift(LEFT * 0.1)
    stand = Line(body.get_bottom(), body.get_bottom() + DOWN * 0.55, stroke_color=cfg.MUTED, stroke_width=5)
    foot = Line(stand.get_end() + LEFT * 0.4, stand.get_end() + RIGHT * 0.4, stroke_color=cfg.MUTED, stroke_width=5)
    icon = VGroup(stand, foot, body, lens)
    icon.lens = lens
    return icon


def camera_icon(centre, radius: float, angle: float) -> VGroup:
    """A small teal camera on the fan's rim, looking at the hub, turned by ``angle``."""
    d = np.array([np.cos(angle), np.sin(angle), 0.0])
    side = np.array([-d[1], d[0], 0.0])
    p = centre + d * (radius + 0.42)
    body = Polygon(p + side * 0.26 + d * 0.2, p - side * 0.26 + d * 0.2, p - side * 0.26 - d * 0.14,
                   p + side * 0.26 - d * 0.14, stroke_width=0, fill_color=cfg.CAMERA, fill_opacity=1)
    q = p - d * 0.14
    lens = Polygon(q + side * 0.12, q - side * 0.12, q - d * 0.2 - side * 0.2, q - d * 0.2 + side * 0.2,
                   stroke_width=0, fill_color=cfg.CAMERA, fill_opacity=1)
    return VGroup(body, lens)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "05", "Freezing a fan")
    sec = ValueTracker(0.0)           # real seconds of fan time
    strobe = {"rate": F.flashes_matched}
    slow = F.slow_motion

    def run(seconds: float, upto: int | None = None) -> None:
        anim = sec.animate(rate_func=linear).set_value(sec.get_value() + seconds)
        if upto is None:
            scene.play(anim, run_time=seconds * slow)
        else:
            play_in(scene, t, upto, anim, run_time=seconds * slow)

    # --- 0. too fast to follow ----------------------------------------------------------------------------------------
    blur = fan_blur(BIG, R_BIG)
    speed = chip(f"{fx(F.turns_per_s)} turns every second", cfg.SUM, cfg.FONT["body"]).move_to([3.6, 1.7, 0])
    scene.play(FadeIn(blur, scale=0.9), run_time=1.0)
    spin = live(VGroup(), lambda: VGroup(*[Line(BIG + R_BIG * 0.3 * np.array([np.cos(a), np.sin(a), 0]),
                                                BIG + R_BIG * 0.95 * np.array([np.cos(a), np.sin(a), 0]),
                                                stroke_color=cfg.SUM, stroke_width=2, stroke_opacity=0.12)
                                           for a in np.linspace(0, TAU, 24, endpoint=False)
                                           + 7.3 * scene.time]))
    scene.add(spin)
    scene.play(FadeIn(speed, shift=LEFT * 0.15), run_time=0.7)
    blur_word = txt("a blur", cfg.FONT["section"], cfg.MUTED).next_to(speed, DOWN, buff=0.6)
    play_in(scene, t, 1, FadeIn(blur_word), run_time=0.6)

    # --- 1. a strobe at the same rate: frozen -----------------------------------------------------------------------
    beat(scene, t, 1)
    lamp = lamp_icon(LAMP)
    rate_chip = lambda r, d: chip(f"flashes {fx(r, d)} times a second", cfg.SUM, cfg.FONT["small"]).move_to([3.7, 2.45, 0])
    flashes = rate_chip(F.flashes_matched, 0)
    slowmo = note(f"slow motion: {fx(slow)}× slower than life").move_to([3.75, -3.45, 0])
    ghost = live(VGroup(), lambda: fan_blades(BIG, R_BIG, float(F.angle(sec.get_value())), opacity=0.16))

    def seen_fan():
        return fan_blades(BIG, R_BIG, F.seen(sec.get_value(), strobe["rate"]))

    def flash_glow():
        s = sec.get_value()
        since = (s * strobe["rate"] - np.floor(s * strobe["rate"] + 1e-9)) / strobe["rate"] * slow
        a = float(np.exp(-since / 0.18))
        disc = Circle(radius=R_BIG * 1.25, stroke_width=0, fill_color=cfg.SUM, fill_opacity=0.16 * a).move_to(BIG)
        beam = Polygon(lamp.lens.get_center() + UP * 0.25, lamp.lens.get_center() + DOWN * 0.25,
                       BIG + DOWN * R_BIG * 0.9, BIG + UP * R_BIG * 0.9, stroke_width=0, fill_color=cfg.SUM,
                       fill_opacity=0.07 * a)
        bulb = Circle(radius=0.32, stroke_width=0, fill_color=cfg.SUM, fill_opacity=0.9 * a).move_to(lamp.lens)
        return VGroup(beam, disc, bulb)

    seen = live(VGroup(), seen_fan)
    glow = live(VGroup(), flash_glow)
    scene.play(FadeOut(blur_word), FadeOut(speed), FadeIn(lamp, shift=LEFT * 0.2), run_time=0.7)
    freeze(spin)
    scene.play(FadeOut(spin), FadeOut(blur), FadeIn(ghost), FadeIn(seen), FadeIn(glow), FadeIn(flashes),
               FadeIn(slowmo), run_time=0.8)
    run(0.75)
    frozen = result_label("seems frozen", cfg.GREEN, cfg.FONT["section"]).move_to([3.7, -1.35, 0])
    scene.play(FadeIn(frozen, shift=UP * 0.1), run_time=0.6)
    run(time_left(scene, t, 2) / slow - 0.01, upto=2)

    # --- 2. a little slower: it creeps forward -----------------------------------------------------------------------
    beat(scene, t, 2)
    slower = rate_chip(F.flashes_slow, 1)
    scene.play(FadeOut(frozen), FadeTransform(flashes, slower), run_time=0.5)
    sec.set_value(0.0)
    strobe["rate"] = F.flashes_slow
    marker_r = R_BIG * 0.62

    def creep_arc():
        sweep = F.seen(sec.get_value(), strobe["rate"]) % TAU
        if sweep < 0.05:
            return VGroup()
        return turn_arrow(BIG, marker_r + 0.42, 0.0, sweep, cfg.ANGLE, 6, 0.26)

    arc = live(VGroup(), creep_arc)
    amount = {Fraction(1, 2): "half a turn", Fraction(1, 4): "a quarter turn"}[rd.frac(F.creep(F.flashes_slow))]
    creep = chip(f"creeps {amount} each second", cfg.ANGLE, cfg.FONT["small"]).move_to([3.7, -1.35, 0])
    scene.add(arc)
    run(0.55)
    scene.play(FadeIn(creep, shift=UP * 0.1), run_time=0.5)
    run(time_left(scene, t, 3) / slow - 0.06, upto=3)

    # --- 3. the turning camera: the fan stands still -----------------------------------------------------------------
    beat(scene, t, 3)
    freeze(arc, seen, glow, ghost)
    scene.play(*[FadeOut(m) for m in (arc, seen, glow, ghost, lamp, slower, creep)], run_time=0.6)
    sec.set_value(0.0)
    room = live(VGroup(), lambda: VGroup(fan_blades(LEFT_C, R_SPLIT, float(F.angle(sec.get_value()))),
                                         camera_icon(LEFT_C, R_SPLIT, float(F.angle(sec.get_value())) + PI / 6)))
    rim = Circle(radius=R_SPLIT + 0.42, stroke_color=cfg.CAMERA, stroke_width=2, stroke_opacity=0.35).move_to(LEFT_C)
    room_name = txt("the room", cfg.FONT["body"], cfg.MUTED).move_to(LEFT_C + UP * (R_SPLIT + 1.15))
    scene.play(FadeIn(room), FadeIn(rim), FadeIn(room_name), slowmo.animate.move_to([0, 3.4, 0]), run_time=0.7)
    run(0.3)
    view = CameraRing(RIGHT_C, R_SPLIT + 0.55)
    plane = Plane(RIGHT_C, 1.0)
    walls = world_compass(plane, R_SPLIT + 0.4, lambda: float(F.angle(sec.get_value())))
    still = live(VGroup(), lambda: fan_blades(RIGHT_C, R_SPLIT, float(F.in_camera(sec.get_value(), F.turns_per_s))))
    view_name = txt("the turning camera's view", cfg.FONT["body"], cfg.CAMERA).move_to(RIGHT_C + UP * (R_SPLIT + 1.15))
    scene.play(FadeIn(view), FadeIn(walls), FadeIn(still), FadeIn(view_name), run_time=0.8)
    run(0.2)
    stands = result_label("stands still", cfg.GREEN, cfg.FONT["section"]).move_to(RIGHT_C + DOWN * (R_SPLIT + 0.95))
    scene.play(FadeIn(stands, shift=UP * 0.1), run_time=0.6)
    run(time_left(scene, t, 4) / slow - 0.01, upto=4)

    # --- 4. name it -------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    name = result_label("a rotating frame", cfg.CAMERA, cfg.FONT["title"]).move_to([0, 2.55, 0])
    key = txt("the key to unmixing waves", cfg.FONT["body"], cfg.GOLD).move_to(LEFT_C + DOWN * (R_SPLIT + 0.95))
    scene.play(FadeOut(room_name), FadeOut(view_name), run_time=0.4)
    scene.play(FadeIn(name, shift=DOWN * 0.1), run_time=0.7)
    scene.play(FadeIn(key, shift=UP * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda left: [sec.animate(rate_func=linear).set_value(sec.get_value() + left / slow)])
