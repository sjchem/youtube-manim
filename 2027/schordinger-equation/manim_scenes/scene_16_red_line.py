"""Scene 16 — Your turn: the red of hydrogen. In the same ladder, the electron falls from
step three to step two. Subtract the two bound energies to find the photon’s
1.89 eV; a rainbow ruler waits for the answer during a countdown. 1240 ÷ 1.89 = 656 nm: the marker slides to red. Then a large hydrogen cloud,
drawn and labelled as an illustration, glows in exactly this red.
"""

from manim_scenes.sch_props import *

UNIT, ZERO = 1.55, 3.15                # units per eV, screen height of 0 eV
CX = -4.1
R0, R1 = 0.35, 6.75                    # ends of the rainbow ruler
NM0, NM1 = 400, 700


class Scene16RedLine(Scene):
    def construct(self) -> None:
        play_scene(self)


def ey(n: int) -> float:
    return ZERO + UNIT * pm.HYDROGEN.energy(n)


def nx(nm: float) -> float:
    return R0 + (R1 - R0) * (nm - NM0) / (NM1 - NM0)


@lru_cache(maxsize=2)
def cloud(px: int) -> np.ndarray:
    return nebula_pixels(px)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "16")
    clock = Clock(scene)
    upper, lower = pm.HYDROGEN.energy(3), pm.HYDROGEN.energy(2)
    ENERGY = round(upper - lower, 2)
    NM = pm.HYDROGEN.line(3, 2)

    # --- 0. what colour? -----------------------------------------------------------------------------------------
    half = {2: 1.9, 3: 2.6, 4: 2.8, 5: 2.8, 6: 2.8}
    steps = VGroup(*[Line([CX - half[n], ey(n), 0], [CX + half[n], ey(n), 0], stroke_color=cfg.TOTAL, stroke_width=8 if n < 4 else 3.5, stroke_opacity=1 if n < 4 else 0.55) for n in (2, 3, 4, 5, 6)])
    names = VGroup(*[txt(str(n), cfg.FONT["section"], cfg.WHITE).move_to([CX - half[n] - 0.45, ey(n), 0]) for n in (2, 3)])
    scene.play(LaggedStart(*[FadeIn(x) for x in steps], lag_ratio=0.15), FadeIn(names), run_time=1.0)
    drop = Knob(0.0)

    def electron() -> VGroup:
        y = ey(3) + (ey(2) - ey(3)) * drop()
        out = VGroup()
        if drop() > 0.02:
            out.add(Line([CX, ey(3) - 0.05, 0], [CX, y + 0.1, 0], stroke_color=cfg.WHITE, stroke_width=6, stroke_opacity=0.5))
        return out.add(glowing_dots(np.array([[CX + 0.25 * np.sin(1.7 * clock()) * (1 - drop()), y + 0.0, 0]]), cfg.ELECTRON, 0.2))
    ball = ghost(scene, electron)
    scene.play(ball.fade_to(1.0), run_time=0.5)
    high = eq(rf"E_3 = {fx(upper, 2)}\ \text{{eV}}", cfg.FONT["section"], cfg.TOTAL).move_to([3.55, 2.45, 0])
    low = eq(rf"E_2 = {fx(lower, 2)}\ \text{{eV}}", cfg.FONT["section"], cfg.ELECTRON).move_to([3.55, 1.18, 0])
    difference = eq(rf"{fx(upper, 2)} - ({fx(lower, 2)}) \approx {fx(ENERGY, 2)}\ \text{{eV}}",
                    cfg.FONT["label"], cfg.WHITE).move_to([3.55, -0.5, 0])
    cue(scene, t, 5.2)
    scene.play(FadeIn(high), run_time=0.6)
    cue(scene, t, 9.0)
    scene.play(FadeIn(low), drop.to(ball, 1.0, rate_func=rush_into), run_time=0.9)
    cue(scene, t, 13.3)
    scene.play(FadeIn(difference, shift=UP * 0.1), run_time=0.8)
    lost = txt(f"{fx(ENERGY, 2)} eV", cfg.FONT["title"], cfg.TOTAL).move_to([CX + 1.75, (ey(2) + ey(3)) / 2, 0])
    cue(scene, t, 16.8)
    scene.play(FadeIn(lost), run_time=0.6)
    cue(scene, t, 19.8)
    scene.play(FadeOut(high), FadeOut(low), FadeOut(difference), run_time=0.45)
    nms = np.linspace(NM0, NM1, 121)
    rainbow = VGroup(*[Rectangle(width=(R1 - R0) / 120 + 0.02, height=0.85, stroke_width=0, fill_color=light((a + b) / 2), fill_opacity=0.95).move_to([nx((a + b) / 2), -1.9, 0]) for a, b in zip(nms[:-1], nms[1:])])
    marks = VGroup(*[tick_label(f"{n}" + (" nm" if n == 700 else ""), [nx(n) - (0.15 if n == 700 else 0), -2.72, 0], cfg.MUTED) for n in (400, 500, 600, 700)])
    cue(scene, t, 20.25)
    scene.play(FadeIn(rainbow), FadeIn(marks), run_time=0.7)
    rule = VGroup(txt("wavelength", cfg.FONT["body"], cfg.WHITE), eq("=", cfg.FONT["section"]), eq(r"\frac{1240}{E}", cfg.FONT["title"], cfg.WHITE)).arrange(RIGHT, buff=0.3).move_to([3.55, 2.7, 0])
    units = note("nanometres, with E in electron volts", [3.55, 1.3, 0])
    cue(scene, t, 21.3)
    scene.play(FadeIn(rule), FadeIn(units), run_time=0.6)
    cue(scene, t, beat_time(scene, 1) - 5.3)
    countdown(scene, [3.55, 0.1, 0], 5)

    # --- 1. 656 nanometres ---------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(rule), FadeOut(units), run_time=0.3)
    red = light(NM)
    sum_ = paint(eq([r"\frac{1240}{", f"{ENERGY:.2f}", "}", "=", f"{NM:.0f}", r"\ \text{nm}"], cfg.FONT["hero"]), {1: cfg.TOTAL}).move_to([3.55, 2.2, 0])
    scene.play(FadeIn(sum_[:3]), run_time=0.7)
    cue(scene, t, beat_time(scene, 1) + 4.0)
    scene.play(FadeIn(sum_[3:]), run_time=0.6)
    where = Knob(NM0)
    pin = ghost(scene, lambda: VGroup(Line([nx(where()), -2.4, 0], [nx(where()), -0.95, 0], stroke_color=cfg.WHITE, stroke_width=9), glowing_dots(np.array([[nx(where()), -0.85, 0]]), light(where()), 0.2)))
    scene.play(pin.fade_to(1.0), run_time=0.3)
    scene.play(where.to(pin, NM), run_time=1.6)
    name = txt("red", cfg.FONT["title"], red).move_to([nx(NM), -0.1, 0])
    scene.play(FadeIn(name, scale=1.2), sum_[4:].animate.set_color(red), run_time=0.6)
    ray = ghost(scene, lambda: photon_wave(CX - 1.6 + 2.2 * ((clock() * 0.45) % 1) - 0.9, CX - 1.6 + 2.2 * ((clock() * 0.45) % 1) + 0.9, ey(2) - 1.1, NM, clock(), amp=0.3))
    scene.play(ray.fade_to(1.0), run_time=0.5)

    # --- 2. between the stars ------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, clock.motor, run_time=0.6)
    side = Knob(17.6)
    fog = picture(scene, cloud, lambda: side(), [0, 0.1, 0], px=900)
    scene.play(fog.fade_to(1.0), side.to(fog, 17.8, rate_func=linear), run_time=1.4)
    kind = note("hydrogen cloud, illustration", [5.0, -3.35, 0])
    line = txt("656 nm", cfg.FONT["section"], cfg.WHITE).move_to([-5.5, -3.2, 0])
    scene.play(FadeIn(kind), side.to(fog, 17.95, rate_func=linear), run_time=0.8)
    cue(scene, t, beat_time(scene, 2) + 3.4)
    scene.play(FadeIn(line), side.to(fog, 18.1, rate_func=linear), run_time=0.7)
    finish(scene, t, fill=lambda left_: [side.to(fog, 19.8, rate_func=smooth)])
