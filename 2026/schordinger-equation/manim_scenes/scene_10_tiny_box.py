"""Scene 10 — Your turn: a tiny box. A box one nanometre long with its first two waves at
0.38 and 1.50 eV, to scale; the jump of 1.13 eV sends out an infrared wave. Then a box
half as long and a countdown. Its first wave rises to 1.50 eV, exactly level with the
second step of the big box: half the length, four times the energy.
"""

from manim_scenes.sch_props import *

B, HB = pm.BOX, pm.HALF_BOX
FLOOR, UNIT = -2.45, 2.55              # screen height of 0 eV; units per eV
X0, PER = -6.4, 5.4                    # left wall of the big box; units per nm
HX = 2.6                               # left wall of the half box
INFRARED = "#B4576A"


class Scene10TinyBox(Scene):
    def construct(self) -> None:
        play_scene(self)


def sy(energy: float) -> float:
    return FLOOR + UNIT * energy


def step(box: pm.Box, n: int, x0: float, amp: float = 0.42) -> VGroup:
    """Level and wave ``n`` of ``box`` whose left wall stands at ``x0``."""
    x = np.linspace(0, box.length, 220)
    y = sy(box.energy(n))
    level = Line([x0, y, 0], [x0 + PER * box.length, y, 0], stroke_color=cfg.TOTAL, stroke_width=6)
    return VGroup(level, wave(x0 + PER * x, y + amp * np.sin(n * np.pi * x / box.length), y, cfg.ELECTRON, 6, 0.2))


def crate(box: pm.Box, x0: float, top: float = 3.0) -> VGroup:
    x1 = x0 + PER * box.length
    floor = Line([x0, FLOOR, 0], [x1, FLOOR, 0], stroke_color=cfg.MUTED, stroke_width=5)
    return VGroup(wall(x0, FLOOR, top, -1, thick=0.22), wall(x1, FLOOR, top, 1, thick=0.22), floor)


def ruler(x0: float, length: float, text: str) -> VGroup:
    x1, y = x0 + PER * length, FLOOR - 0.42
    marks = VGroup(Line([x0, y, 0], [x1, y, 0]), Line([x0, y - 0.13, 0], [x0, y + 0.13, 0]), Line([x1, y - 0.13, 0], [x1, y + 0.13, 0])).set_stroke(cfg.WALL, 5)
    return VGroup(marks, txt(text, cfg.FONT["body"], cfg.WALL).move_to([(x0 + x1) / 2, y - 0.48, 0]))


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "10")
    clock = Clock(scene)

    # --- 0. the first step --------------------------------------------------------------------------------------
    big = crate(B, X0)
    scene.play(FadeIn(big), FadeIn(ruler(X0, B.length, "1 nm")), run_time=0.8)
    one = step(B, 1, X0)
    rise = one.copy()
    cue(scene, t, 4.2)
    scene.play(FadeIn(one, shift=UP * 0.3), run_time=0.8)
    e1 = txt(f"{fx(B.energy(1), 2)} eV", cfg.FONT["section"], cfg.TOTAL).move_to([X0 + PER + 1.85, sy(B.energy(1)), 0])
    cue(scene, t, 6.4)
    scene.play(FadeIn(e1), run_time=0.6)

    # --- 1. the second step and the jump ------------------------------------------------------------------------
    beat(scene, t, 1)
    two = step(B, 2, X0)
    e2 = txt(f"{fx(B.energy(2), 1)} eV", cfg.FONT["section"], cfg.TOTAL).move_to([X0 + PER + 1.85, sy(B.energy(2)), 0])
    scene.play(FadeIn(two, shift=UP * 0.3), run_time=0.8)
    cue(scene, t, beat_time(scene, 1) + 2.8)
    scene.play(FadeIn(e2), run_time=0.5)
    mid = X0 + PER + 0.52
    jump = Arrow([mid - 0.12, sy(B.energy(2)) - 0.12, 0], [mid - 0.12, sy(B.energy(1)) + 0.12, 0], buff=0, color=cfg.WHITE, stroke_width=8, max_tip_length_to_length_ratio=0.12)
    j = txt(f"{fx(B.jump(2, 1), 1)} eV", cfg.FONT["section"], cfg.WHITE).move_to([mid + 1.33, (sy(B.energy(1)) + sy(B.energy(2))) / 2, 0])
    cue(scene, t, beat_time(scene, 1) + 5.4)
    scene.play(GrowArrow(jump), FadeIn(j), run_time=0.7)
    go = Knob(0.0)

    def infrared() -> VGroup:
        if not 0.02 < go() < 0.98:
            return VGroup()
        x = 2.2 + 2.6 * go()
        s = np.linspace(0, 1, 140)
        xs = x + 2.5 * s
        y = j.get_center()[1]
        return curve(xs, y + 0.34 * np.sin(np.pi * s) ** 0.8 * np.sin(2 * np.pi * (xs / 0.84 - 1.3 * clock())), INFRARED, 6)
    ray = ghost(scene, infrared)
    ray.alpha = 1.0
    ir = txt("infrared", cfg.FONT["section"], INFRARED).move_to([5.3, j.get_center()[1] + 1.15, 0])
    cue(scene, t, beat_time(scene, 1) + 8.4)
    scene.play(go.to(ray, 1.0, rate_func=linear), FadeIn(ir, rate_func=early(0.3)), run_time=2.2)

    # --- 2. your turn -------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(jump), FadeOut(j), FadeOut(ir), FadeOut(e1), run_time=0.4)
    half = crate(HB, HX)
    scene.play(FadeIn(half), FadeIn(ruler(HX, HB.length, "½ nm")), run_time=0.7)
    ask = txt("first step?", cfg.FONT["section"], cfg.GOLD).move_to([HX + PER * 0.25, 3.5, 0])
    cue(scene, t, beat_time(scene, 2) + 3.4)
    scene.play(FadeIn(ask), run_time=0.5)
    cue(scene, t, beat_time(scene, 3) - 4.4)
    countdown(scene, [HX + PER * 0.25, 0.2, 0], 4)

    # --- 3. four times ------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(ask), run_time=0.3)
    lift = Knob(0.0)
    x = np.linspace(0, HB.length, 160)

    def climbing() -> VGroup:
        y = sy(HB.energy(1) * (0.02 + 0.98 * lift()))
        return VGroup(Line([HX, y, 0], [HX + PER * HB.length, y, 0], stroke_color=cfg.TOTAL, stroke_width=6),
                      wave(HX + PER * x, y + 0.42 * np.sin(np.pi * x / HB.length), y, cfg.ELECTRON, 6, 0.2))
    new = ghost(scene, climbing)
    new.alpha = 1.0
    scene.play(lift.to(new, 1.0), run_time=1.8)
    y = sy(HB.energy(1))
    link = dashed_path([X0 + PER + 0.3, y, 0], [HX - 0.3, y, 0], cfg.TOTAL, 4, 0.8)
    answer = boxed(txt(f"{fx(HB.energy(1), 1)} eV", cfg.FONT["section"], cfg.TOTAL), cfg.GOLD).move_to([HX + PER * 0.25, 3.35, 0])
    four = stacked(eq(r"\tfrac{1}{2}\,L", cfg.FONT["title"], cfg.WALL), eq(r"\Downarrow", cfg.FONT["section"]), eq(r"4\,E", cfg.FONT["title"], cfg.TOTAL), buff=0.16, aligned=ORIGIN).move_to([0.8, -0.85, 0])
    cue(scene, t, beat_time(scene, 3) + 2.4)
    scene.play(FadeOut(e2), run_time=0.3)
    scene.play(FadeIn(answer), Create(link), run_time=0.8)
    scene.play(FadeIn(four), run_time=0.6)
    finish(scene, t, fill=lambda s: [Indicate(answer.body, color=cfg.WHITE, scale_factor=1.1, rate_func=there_and_back)])
