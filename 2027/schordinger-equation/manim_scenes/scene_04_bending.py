"""Scene 04 — Bending is energy. A long, lazy wave and a short, busy one: which electron
has more energy of motion? One wave is squeezed to half its length and its energy bar
grows from one block to four. A circle rolls along each curve and hugs it, wide on the
long wave and tight on the short one (radius = 1/curvature). The rule is named, then a
stick rides along the curve: the second derivative tells how quickly its slope turns.
"""

from manim_scenes.sch_props import *

LONG, SHORT = 5.6, 2.8


class Scene04Bending(Scene):
    def construct(self) -> None:
        play_scene(self)


def shape(x, lam: float, amp: float, shift: float = 0.0):
    return amp * np.sin(2 * np.pi * (np.asarray(x) - shift) / lam)


def hug(x: float, lam: float, amp: float, base: float, shift: float = 0.0):
    """(point, centre, radius) of the circle that fits the curve at ``x``."""
    k = 2 * np.pi / lam
    a = k * (x - shift)
    y, d1, d2 = amp * np.sin(a), amp * k * np.cos(a), -amp * k * k * np.sin(a)
    bend = d2 / (1 + d1 * d1) ** 1.5
    radius = 1 / max(abs(bend), 1e-6)
    normal = np.array([-d1, 1.0, 0]) / np.hypot(1, d1) * np.sign(d2 if d2 else 1)
    p = np.array([x, base + y, 0])
    return p, p + normal * radius, radius


def hug_mob(x: float, lam: float, amp: float, base: float, cap: float = 1.35) -> VGroup:
    p, c, r = hug(x, lam, amp, base)
    see = float(np.clip((cap - r) / (0.35 * cap), 0, 1))
    out = VGroup(glowing_dots(p[None], cfg.WHITE, 0.09))
    if see > 0.01:
        out.add(Circle(radius=r, stroke_color=cfg.BEND, stroke_width=5, stroke_opacity=see, fill_color=cfg.BEND, fill_opacity=0.22 * see).move_to(c))
    return out


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "04")
    clock = Clock(scene, 0.35)
    xs = np.linspace(-6.4, 6.4, 640)
    edge = soft_edge(xs, -6.4, 6.4, 1.3)

    # --- 0. lazy or busy? ---------------------------------------------------------------------------------------
    lazy = ghost(scene, lambda: curve(xs, 1.9 + edge * shape(xs, LONG, 0.95, clock()), cfg.ELECTRON, 6))
    busy = ghost(scene, lambda: curve(xs, -1.15 + edge * shape(xs, LONG / 4, 0.95, 4 * clock()), cfg.ELECTRON, 6))
    cue(scene, t, 0.3)
    scene.play(lazy.fade_to(1.0), run_time=0.7)
    cue(scene, t, 4.0)
    scene.play(busy.fade_to(1.0), run_time=0.7)
    ask = txt("Which has more energy of motion?", cfg.FONT["section"], cfg.GOLD).move_to([0, -3.15, 0])
    cue(scene, t, 6.2)
    scene.play(FadeIn(ask), run_time=0.6)
    cue(scene, t, beat_time(scene, 1) - 3.1)
    countdown(scene, [6.6, 0.45, 0], 3)

    # --- 1. half as long, four times the energy -----------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(ask), lazy.fade_to(0.25), run_time=0.4)
    tick = check_mark(0.4).move_to([6.9, -1.15, 0])
    scene.play(FadeIn(tick), run_time=0.4)
    cue(scene, t, beat_time(scene, 1) + 1.6)
    clear(scene, clock.motor, run_time=0.4)
    lam = Knob(LONG)
    x1 = np.linspace(-6.9, 2.9, 520)
    e1 = soft_edge(x1, -6.9, 2.9, 1.2)
    one = ghost(scene, lambda: curve(x1, 0.4 + e1 * shape(x1, lam(), 1.15, -2.0), cfg.ELECTRON, 7))
    ratio = lambda: pm.kinetic(lam()) / pm.kinetic(LONG)
    unit = 1.25

    def blocks() -> VGroup:
        e = ratio()
        out = VGroup(Rectangle(width=1.1, height=unit * e, stroke_width=0, fill_color=cfg.BEND, fill_opacity=0.88).move_to([5.4, -2.55 + unit * e / 2, 0]))
        for k in range(1, int(np.ceil(e - 1e-6))):
            out.add(Line([4.85, -2.55 + unit * k, 0], [5.95, -2.55 + unit * k, 0], stroke_color=cfg.BG, stroke_width=5))
        return out
    tower = ghost(scene, blocks)
    name = txt("energy of motion", cfg.FONT["small"], cfg.BEND).move_to([5.4, -3.05, 0])
    scene.play(one.fade_to(1.0), tower.fade_to(1.0), FadeIn(name), run_time=0.5)
    scene.play(lam.to(one, SHORT), run_time=2.4)
    four = eq(r"\times 4", cfg.FONT["title"], cfg.BEND).move_to([5.4, 3.1, 0])
    half = eq(r"\tfrac{1}{2}\,\lambda", cfg.FONT["title"], cfg.ELECTRON).move_to([-2.0, -2.2, 0])
    scene.play(FadeIn(four), FadeIn(half), run_time=0.6)

    # --- 2. the circle that fits --------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, clock.motor, run_time=0.5)
    top = curve(xs, 1.75 + shape(xs, LONG, 1.0), cfg.ELECTRON, 6)
    low = curve(xs, -1.55 + shape(xs, SHORT, 1.0), cfg.ELECTRON, 6)
    scene.play(FadeIn(top), FadeIn(low), run_time=0.6)
    at = Knob(-6.0)
    wide = ghost(scene, lambda: hug_mob(at(), LONG, 1.0, 1.75))
    tight = ghost(scene, lambda: hug_mob(at(), SHORT, 1.0, -1.55))
    scene.play(wide.fade_to(1.0), tight.fade_to(1.0), run_time=0.4)
    cue(scene, t, beat_time(scene, 2) + 2.6)
    # end on crests of both waves
    play_in(scene, t, 3, at.to(wide, 1.25 * LONG - LONG, rate_func=linear), run_time=9.0)

    # --- 3. the key ---------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(at.to(wide, 0.25 * SHORT + SHORT), run_time=1.6)
    cue(scene, t, beat_time(scene, 3) + 2.7)
    clear(scene, clock.motor, run_time=0.4)
    key = VGroup(txt("more bending", cfg.FONT["title"], cfg.ELECTRON), eq("=", cfg.FONT["title"]), txt("more energy of motion", cfg.FONT["title"], cfg.BEND)).arrange(RIGHT, buff=0.4)
    fit_width(key, 13.6).move_to([0, 2.6, 0])
    squash = Knob(LONG)
    demo = ghost(scene, lambda: curve(xs, -0.6 + edge * shape(xs, squash(), 1.1), cfg.ELECTRON, 6 + 2 * (LONG / squash() - 1) / 3))
    scene.play(FadeIn(key), demo.fade_to(1.0), run_time=0.7)
    play_in(scene, t, 4, squash.to(demo, 1.2), run_time=3.2)

    # --- 4. the second derivative -------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, clock.motor, run_time=0.5)
    ride = Knob(-5.9)
    path = curve(xs, -0.9 + shape(xs, 4.4, 1.35), cfg.ELECTRON, 6)

    def stick() -> VGroup:
        k = 2 * np.pi / 4.4
        x = ride()
        slope = 1.35 * k * np.cos(k * x)
        p = np.array([x, -0.9 + shape(x, 4.4, 1.35), 0])
        d = np.array([1, slope, 0]) / np.hypot(1, slope)
        return VGroup(Line(p - 1.25 * d, p + 1.25 * d, stroke_color=cfg.BEND, stroke_width=9), glowing_dots(p[None], cfg.WHITE, 0.1))
    rod = ghost(scene, stick)
    scene.play(FadeIn(path), rod.fade_to(1.0), run_time=0.6)
    sign = boxed(paint(eq([r"\frac{d^2", r"y", r"}{dx^2}"], cfg.FONT["hero"]), {0: cfg.BEND, 1: cfg.ELECTRON, 2: cfg.BEND}), cfg.GOLD, buff=0.25).move_to([0, 2.75, 0])
    scene.play(ride.to(rod, -2.6, rate_func=linear), run_time=2.3)
    scene.play(FadeIn(sign, rate_func=early(0.3)), ride.to(rod, 1.2, rate_func=linear), run_time=2.7)
    says = txt("how quickly the slope turns", cfg.FONT["body"], cfg.BEND).move_to([0, -3.15, 0])
    scene.play(FadeIn(says, rate_func=early(0.3)), ride.to(rod, 3.6, rate_func=linear), run_time=1.8)
    finish(scene, t, fill=lambda s: [ride.to(rod, 5.9, rate_func=linear)])
