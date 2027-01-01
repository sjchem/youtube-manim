"""Scene 06 — Reading the landscape. One wave with a fixed total energy of 4 eV, solved
over a floor whose right half can be raised. At 0 eV the wave is short everywhere.
At 3 eV less energy is left on the right and the wave there is twice as long. Above the
total energy nothing is left for motion: the wave fades, but reaches a little way in.
"""

from manim_scenes.sch_props import *

S = pm.STEP
X0, X1 = -6.6, 6.6
FLOOR, UNIT = -2.75, 0.70             # screen height of 0 eV; screen units per eV
AMP = 0.95


class Scene06Landscape(Scene):
    def construct(self) -> None:
        play_scene(self)


def sx(x):
    return X0 + (X1 - X0) * np.asarray(x) / S.length


def sy(energy: float) -> float:
    return FLOOR + UNIT * energy


def psi_on(high: float, xs: np.ndarray) -> np.ndarray:
    """ψ for display: the tallest crest anywhere is kept below 1.5 of the left ones."""
    w = S.wave(high, xs)
    return w / max(1.0, np.abs(w).max() / 1.5)


def ground(high: float) -> VGroup:
    """The landscape: a low floor on the left, the floor ``high`` (eV) on the right."""
    e, y0, y1, low = float(sx(S.edge)), sy(0), sy(high), -4.0
    pts = [[X0, low, 0], [X0, y0, 0], [e, y0, 0], [e, y1, 0], [X1, y1, 0], [X1, low, 0]]
    body = VMobject(stroke_width=0, fill_color=cfg.LAND, fill_opacity=0.30).set_points_as_corners([*pts, pts[0]])
    line = pts[1:5]
    return VGroup(body, polyline(line, cfg.LAND, 16, 0.14), polyline(line, cfg.LAND, 6))


def left_over(x: float, high: float, energy: float) -> VGroup:
    """A green arrow from the floor to the total energy: what is left for motion."""
    a, b = sy(high), sy(energy)
    if b - a < 0.12:
        return VGroup()
    return VGroup(Line([x, a, 0], [x, b, 0], stroke_color=cfg.BEND, stroke_width=9),
                  Line([x - 0.22, a + 0.03, 0], [x + 0.22, a + 0.03, 0], stroke_color=cfg.BEND, stroke_width=7),
                  Line([x - 0.22, b - 0.03, 0], [x + 0.22, b - 0.03, 0], stroke_color=cfg.BEND, stroke_width=7))


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "06")
    high = Knob(0.0)
    xs = np.linspace(0, S.length, 700)
    level = sy(S.total)

    # --- 0. a low floor -----------------------------------------------------------------------------------------
    land = ghost(scene, lambda: ground(high()))
    total = dashed_path([X0, level, 0], [X1, level, 0], cfg.TOTAL, 5, 0.9, dash=0.16)
    psi = ghost(scene, lambda: wave(sx(xs), level + AMP * psi_on(high(), xs), level, cfg.ELECTRON, 6, 0.18))
    name = txt("total energy", cfg.FONT["body"], cfg.TOTAL).move_to([-5.0, level + 1.65, 0])
    scene.play(land.fade_to(1.0), run_time=0.7)
    scene.play(Create(total), FadeIn(name), run_time=0.9)
    low = ghost(scene, lambda: left_over(float(sx(0.42)), 0.0, S.total))
    cue(scene, t, 4.6)
    motion = txt("left for motion", cfg.FONT["body"], cfg.BEND).move_to([-2.65, -1.75, 0])
    scene.play(low.fade_to(1.0), FadeIn(motion), run_time=0.7)
    cue(scene, t, 7.4)
    scene.play(psi.fade_to(1.0), run_time=0.9)

    # --- 1. raise the floor -------------------------------------------------------------------------------------
    beat(scene, t, 1)
    right = ghost(scene, lambda: left_over(float(sx(3.18)), high(), S.total))
    scene.play(right.fade_to(1.0), run_time=0.4)
    scene.play(high.to(land, 3.0), run_time=3.2)
    longer = txt("longer wave", cfg.FONT["section"], cfg.ELECTRON).move_to([3.4, 3.15, 0])
    shorter = txt("short wave", cfg.FONT["section"], cfg.ELECTRON).move_to([-3.0, 3.15, 0]).align_to(longer, UP)
    cue(scene, t, beat_time(scene, 1) + 5.8)
    scene.play(FadeIn(longer), FadeIn(shorter), run_time=0.6)
    if time_left(scene, t, 2) > 2.2:
        scene.play(high.to(land, 2.6), rate_func=there_and_back, run_time=1.8)

    # --- 2. higher than the total -------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(longer), FadeOut(shorter), run_time=0.35)
    scene.play(high.to(land, 5.2, rate_func=smooth), right.fade_to(0.0), run_time=1.8)
    scene.play(high.to(land, 7.0), run_time=1.2)
    none = txt("nothing left for motion", cfg.FONT["body"], cfg.BEND).move_to([3.5, 3.15, 0])
    cue(scene, t, beat_time(scene, 2) + 4.4)
    scene.play(FadeIn(none), run_time=0.6)
    fades = txt("it fades", cfg.FONT["section"], cfg.ELECTRON).move_to([3.6, 0.7, 0])
    cue(scene, t, beat_time(scene, 2) + 7.6)
    scene.play(FadeOut(name), FadeIn(fades), run_time=0.6)
    if time_left(scene, t, 3) > 2.4:
        scene.play(high.to(land, 6.0), rate_func=there_and_back, run_time=2.0)

    # --- 3. a little way inside ---------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(none), FadeOut(fades), FadeOut(motion), low.fade_to(0.0), run_time=0.4)
    e = float(sx(S.edge))
    reach = 2.6 * np.sqrt(pm.K0 / (7.0 - S.total))
    pulse = Clock(scene)
    glowing = ghost(scene, lambda: VGroup(Rectangle(width=float(sx(S.edge + reach)) - e, height=2.4, stroke_color=cfg.WHITE, stroke_width=4,
                                                    fill_color=cfg.ELECTRON, fill_opacity=0.16 + 0.10 * np.sin(3 * pulse())).move_to([(e + float(sx(S.edge + reach))) / 2, level, 0])))
    says = txt("it reaches inside", cfg.FONT["section"], cfg.WHITE).move_to([4.0, 3.15, 0])
    cue(scene, t, beat_time(scene, 3) + 2.6)
    scene.play(glowing.fade_to(1.0), FadeIn(says), run_time=0.7)
    finish(scene, t, fill=lambda s: [high.to(land, 5.4, rate_func=there_and_back)])
