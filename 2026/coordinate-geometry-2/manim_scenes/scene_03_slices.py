"""Scene 03 — Four ways to slice. The same cone, the same glass, one knob: the
tilt. The true shape of the cut is drawn face-on at the right all the time. At
28° the circle has stretched into an ellipse (cyan). A guess with a countdown,
then the glass runs parallel to the cone's own side (both lines glow with
matching arrows): a parabola (green) that never closes. At 80° the glass cuts
both halves: a hyperbola (magenta), two pieces. The four true shapes stand in
a row: conic sections. Last, the glass drops onto the tip itself: one point,
one line, two crossing lines. The glass outline dims behind the cone wall
throughout, and the lines through the tip are drawn at their surface depth.
"""

from manim_scenes.conic_props import *
from manim_scenes.conic_props import _add_shell_trace

C = pm.CONE
SIDE = 4.7
TIP = pm.Cone(pivot=(0.0, 0.0))          # the same cone, with the glass through its tip


class Scene03Slices(Scene):
    def construct(self) -> None:
        play_scene(self)


def tip_cut(tilt: float) -> list[np.ndarray]:
    """What the glass and the cone share when the glass goes through the tip: (u, w) segments."""
    s, c = np.sin(tilt * DEG), np.cos(tilt * DEG)
    k2 = C.k ** 2 * s * s - c * c
    if k2 < -1e-9:
        return []
    u = C.height / s
    w = u * np.sqrt(max(k2, 0.0))
    lines = [np.array([(-u, -w), (u, w)])]
    return lines if w < 1e-6 else lines + [np.array([(-u, w), (u, -w)])]


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "03", "Four ways to slice")
    stage = Stage(at=[-3.0, -0.35, 0], zoom=1.16, yaw=0.55, pitch=0.36, distance=26, sway=0.05)
    tilt = Knob(0.0)
    now = lambda: hue(C.e(tilt()))
    parts = cone_stage(stage, C, tilt, sheet_reach, now, depth=True)
    parts.glass.presence = parts.cut.presence = 1.0
    show(scene, stage, 0.7)
    flat = ghost(scene, lambda: flat_cut(C, tilt(), now(), [SIDE, 0.9, 0], 0.95))
    face = note("the cut, face-on", [SIDE, -3.1, 0], cfg.FONT["small"])
    scene.play(flat.fade_to(1.0), FadeIn(face), run_time=0.6)

    # --- 0. a little: an ellipse ------------------------------------------------------------------------------------------
    scene.play(tilt.to(stage, C.ellipse_tilt), run_time=2.6)
    label = curve_name("ellipse", [SIDE, -2.0, 0])
    cue(scene, t, 5.0)
    play_in(scene, t, 1, FadeIn(label), run_time=0.5)

    # --- 1. parallel to the side? ---------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(label), run_time=0.3)
    side = hidden(on_top(Segment((-C.k * C.height, -C.height, 0), (C.k * C.height, C.height, 0), cfg.PERIWINKLE, 9, 1.0)))
    stage.add_body(side)
    ask = VGroup(txt("parallel to the side:", cfg.FONT["body"], cfg.PERIWINKLE), txt("what shape?", cfg.FONT["section"], cfg.WHITE)).arrange(DOWN, buff=0.22).move_to([SIDE, 2.75, 0])
    cue(scene, t, beat_time(scene, 1) + 2.4)
    scene.play(stage.fade(side, 1.0), flat.fade_to(0.0), FadeOut(face), run_time=0.5)
    scene.play(FadeIn(ask), run_time=0.5)
    cue(scene, t, beat_time(scene, 2) - 3.9)
    countdown(scene, [SIDE, 0.2, 0], 3)

    # --- 2. a parabola ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(ask), flat.fade_to(1.0), run_time=0.4)
    scene.play(tilt.to(stage, C.parabola_tilt), *stage.turn(yaw=0.12, pitch=0.16), run_time=2.2)
    label = curve_name("parabola", [SIDE, -1.6, 0])
    cue(scene, t, beat_time(scene, 2) + 5.2)
    scene.play(FadeIn(label), run_time=0.5)
    play_in(scene, t, 3, *stage.turn(yaw=0.55, pitch=0.34), run_time=1.9)

    # --- 3. a hyperbola -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(label), stage.fade(side, 0.0), run_time=0.4)
    scene.play(tilt.to(stage, C.hyperbola_tilt), run_time=2.6)
    cue(scene, t, beat_time(scene, 3) + 6.6)
    label = curve_name("hyperbola", [SIDE, 0.75, 0], cfg.FONT["section"])
    scene.play(FadeIn(label), run_time=0.5)
    play_in(scene, t, 4, *stage.turn(yaw=0.95), run_time=3.0)

    # --- 4. conic sections -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    stop(flat)
    hide(scene, stage, 0.5, FadeOut(flat), FadeOut(label))
    row = family_row()
    scene.play(LaggedStart(*[FadeIn(r, shift=UP * 0.12) for r in row], lag_ratio=0.45), run_time=2.4)
    name = result_label("conic sections", cfg.GOLD, cfg.FONT["title"]).move_to([0, -3.15, 0])
    cue(scene, t, beat_time(scene, 5) - 4.2)
    scene.play(FadeIn(name), run_time=0.6)

    # --- 5. through the tip ----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(row), FadeOut(name), run_time=0.5)
    stage = Stage(at=[-3.0, -0.2, 0], zoom=1.16, yaw=0.6, pitch=0.34, distance=26, sway=0.04)
    tip = Knob(0.0)
    wide = lambda _t: (-2.9, 2.9)
    glass = Glass(TIP, tip, wide, occlusion=(C, (-C.height, C.height)))
    stage.add_body(Shell(C, False), glass, Shell(C, True))
    shared = [_add_shell_trace(stage, C, lambda i=i: tip_trace(tip(), i), cfg.WHITE, 8) for i in (0, 1)]
    stage.add_overlay(spot((0, 0, 0), cfg.WHITE, 0.15))
    hidden(*shared)
    show(scene, stage, 0.7)
    words = None
    for word, angle, when, count in (("one point", 0.0, 3.2, 0), ("one line", C.parabola_tilt, 5.6, 1), ("two crossing lines", C.hyperbola_tilt, 8.0, 2)):
        cue(scene, t, beat_time(scene, 5) + when)
        if words is not None:
            scene.play(FadeOut(words), *[stage.fade(s, 0.0) for s in shared], run_time=0.3)
        if angle:
            scene.play(tip.to(stage, angle), run_time=1.0)
        words = txt(word, cfg.FONT["section"], cfg.WHITE).move_to([SIDE, 0.6, 0])
        scene.play(FadeIn(words), *[stage.fade(s, 1.0) for s in shared[:count]], run_time=0.5)
    finish(scene, t, stage)


def tip_trace(tilt: float, index: int) -> list[np.ndarray]:
    """Split each generator at the tip so the two halves can be depth-sorted."""
    return [TIP.in_space(np.linspace(a, b, 3), tilt) for a, b in tip_cut(tilt)[index:index + 1]]
