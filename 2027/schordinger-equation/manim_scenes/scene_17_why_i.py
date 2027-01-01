"""Scene 17 — Why is there an i? In 3D, a guitar string swings up and down while the
electron's wave turns like a skipping rope. On a dial, multiplying by i makes a quarter
turn, and the full equation appears with its i. Two ropes show that a higher step turns
four times faster while width and chance stay fixed. Last, two steps are mixed: the
chance rocks from side to side, in step with the infrared light that leaves.
"""

from manim_scenes.sch_props import *

HALF = 4.3                             # half length of the box on the stage
GUITAR = "#D9A066"
INFRARED = "#B4576A"
X = np.linspace(0, 1, 121)


class Scene17WhyI(Scene):
    def construct(self) -> None:
        play_scene(self)


def rope(n: int, angle: float, amp: float = 1.0, y: float = 0.0, half: float = HALF) -> np.ndarray:
    """ψₙ turned by ``angle``: real part up, imaginary part toward the viewer; energy makes it turn as e^(−iEt/ħ)."""
    psi = amp * np.sin(n * np.pi * X) * np.exp(-1j * angle)
    return np.column_stack([half * (2 * X - 1), y + psi.real, psi.imag])


def skin(n: int, amp: float, y: float = 0.0, half: float = HALF) -> np.ndarray:
    """The surface the turning rope sweeps out."""
    x = np.linspace(0, 1, 37)
    a = np.linspace(0, 2 * np.pi, 25)
    r = amp * np.abs(np.sin(n * np.pi * x))
    return np.dstack([np.repeat(half * (2 * x - 1)[None], 25, 0), y + np.cos(a)[:, None] * r, np.sin(a)[:, None] * r])


def ends(s: Stage, y: float, size: float = 1.25, half: float = HALF) -> list:
    return [s.add_body(LiveFace(np.array([[d * half, y - size, -size], [d * half, y + size, -size], [d * half, y + size, size], [d * half, y - size, size]]), cfg.WALL, 0.17, 0.75)) for d in (-1, 1)]


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "17")
    clock = Clock(scene)

    # --- 0. what about time? --------------------------------------------------------------------------------------
    s = Stage(at=[0, -0.2, 0], zoom=1.2, yaw=-0.5, pitch=0.22, distance=20)
    angle, swing, lift = Knob(0.0), Knob(0.0), Knob(0.0)
    turning = Clock(scene, rate=0.0)
    faces = ends(s, 0)
    axis = s.add_body(Segment(np.array([-HALF, 0, 0]), np.array([HALF, 0, 0]), cfg.MUTED, width=3, opacity=0.6))
    line = s.add_body(Curve(lambda: rope(1, 1.9 * turning()), cfg.ELECTRON, width=9, bias=20))
    show(scene, s, 0.9)
    ask = txt("time?", cfg.FONT["title"], cfg.GOLD).move_to([0, 3.4, 0])
    cue(scene, t, 2.0)
    scene.play(FadeIn(ask), run_time=0.5)
    play_in(scene, t, 1, *s.turn(yaw=-0.3, rate_func=linear), run_time=6.0)

    # --- 1. a skipping rope ---------------------------------------------------------------------------------------
    beat(scene, t, 1)
    shell = s.add_body(Mesh(skin(1, 1.0), cfg.ELECTRON, width=1.3, opacity=0.22, glow=False))
    hidden(shell)
    guitar = Stage(at=[0, 2.1, 0], zoom=0.95, yaw=-0.3, pitch=0.22, distance=20)
    guitar.add_body(Curve(lambda: rope(1, 0.0, amp=np.cos(5.2 * clock())), GUITAR, width=8))
    posts = [guitar.add_body(Segment(np.array([d * HALF, -0.75, 0]), np.array([d * HALF, 0.75, 0]), "#8A6B4A", width=16, opacity=1.0)) for d in (-1, 1)]
    scene.play(FadeOut(ask), turning.to(1.0), s.glide([0, -1.55, 0]), s.zoom_to(1.05), run_time=0.8)
    show(scene, guitar, 0.6)
    up = txt("up and down", cfg.FONT["body"], GUITAR).move_to([0, 3.75, 0])
    scene.play(FadeIn(up), run_time=0.4)
    cue(scene, t, beat_time(scene, 1) + 5.8)
    round_ = txt("round and round", cfg.FONT["body"], cfg.ELECTRON).move_to([0, 0.45, 0])
    scene.play(FadeIn(round_), s.fade(shell, 1.0), run_time=0.6)
    play_in(scene, t, 2, *s.turn(yaw=0.35), *guitar.turn(yaw=0.0), run_time=5.0)

    # --- 2. a quarter turn ----------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, clock.motor, run_time=0.6)
    centre, r = np.array([-3.9, 1.15, 0]), 1.8
    dial = VGroup(Circle(radius=r, stroke_color=cfg.MUTED, stroke_width=4, stroke_opacity=0.7).move_to(centre),
                  Line(centre + LEFT * (r + 0.35), centre + RIGHT * (r + 0.35), stroke_color=cfg.MUTED, stroke_width=3), Line(centre + DOWN * (r + 0.35), centre + UP * (r + 0.35), stroke_color=cfg.MUTED, stroke_width=3))
    places = [eq(name, cfg.FONT["section"], c).move_to(centre + (r + 0.72) * np.array([np.cos(k * PI / 2), np.sin(k * PI / 2), 0])) for k, (name, c) in enumerate((("1", cfg.WHITE), ("i", cfg.TURN), ("-1", cfg.WHITE), ("-i", cfg.TURN)))]
    quarter = Knob(0.0)
    tip = lambda: centre + r * np.array([np.cos(quarter() * PI / 2), np.sin(quarter() * PI / 2), 0])
    hand = ghost(scene, lambda: VGroup(Line(centre, tip(), stroke_color=cfg.ELECTRON, stroke_width=11), glowing_dots(np.array([tip()]), cfg.ELECTRON, 0.15)))
    scene.play(FadeIn(dial), FadeIn(places[0]), hand.fade_to(1.0), run_time=0.8)
    times = eq(r"\times\, i", cfg.FONT["hero"], cfg.TURN).move_to([2.7, 1.95, 0])
    cue(scene, t, beat_time(scene, 2) + 3.4)
    scene.play(FadeIn(times), run_time=0.5)
    for k in (1, 2, 3):
        cue(scene, t, beat_time(scene, 2) + 3.4 + 1.5 * k)
        scene.play(quarter.to(hand, k), FadeIn(places[k], rate_func=late(0.4)), Indicate(times, color=cfg.WHITE, scale_factor=1.08), run_time=0.9)
    word = txt("a quarter turn", cfg.FONT["body"], cfg.TURN).move_to([2.7, 0.75, 0])
    scene.play(FadeIn(word), run_time=0.4)
    full = paint(eq([r"i", r"\;\hbar", r"\frac{\partial \psi}{\partial t}", "=", r"-\frac{\hbar^2}{2m}\frac{\partial^2 \psi}{\partial x^2}", "+", "V", r"\psi"], cfg.FONT["title"]), {0: cfg.TURN, 2: cfg.ELECTRON, 4: cfg.BEND, 6: cfg.LAND, 7: cfg.ELECTRON}).move_to([0.4, -2.65, 0])
    cue(scene, t, beat_time(scene, 2) + 10.0)
    scene.play(LaggedStart(*[FadeIn(p, shift=UP * 0.15) for p in full], lag_ratio=0.1), run_time=1.2)
    ring = glow_frame(full[0], cfg.TURN, buff=0.12)
    scene.play(FadeIn(ring), run_time=0.5)
    play_in(scene, t, 3, quarter.to(hand, 4.0, rate_func=smooth), run_time=2.2)

    # --- 3. faster, but quiet -------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, clock.motor, run_time=0.5)
    spin = Clock(scene, rate=1.0)
    two = Stage(at=[-1.9, 0.0, 0], zoom=0.92, yaw=-0.35, pitch=0.2, distance=20)
    ends(two, 1.95, 1.05)
    ends(two, -1.75, 1.05)
    for n, y in ((2, 1.95), (1, -1.75)):
        two.add_body(Mesh(skin(n, 0.9, y), cfg.ELECTRON, width=1.2, opacity=0.2, glow=False))
        two.add_body(Curve(lambda n=n, y=y: rope(n, 1.3 * n * n * spin(), 0.9, y), cfg.ELECTRON, width=8, bias=20))
    show(scene, two, 0.7)
    speed = [txt(w, cfg.FONT["body"], cfg.TOTAL).move_to([5.1, y, 0]) for w, y in (("step 2: faster", 3.55), ("step 1: slower", -0.05))]
    scene.play(FadeIn(speed[0]), FadeIn(speed[1]), run_time=0.6)
    hx = lambda x: 3.55 + 3.1 * x
    chance = []
    for n, foot in ((2, 1.25), (1, -2.35)):
        p = pm.BOX.wave(n, X) ** 2 / 2
        chance.append(VGroup(area(hx(X), foot + 1.35 * p, foot, cfg.CHANCE, 0.45), curve(hx(X), foot + 1.35 * p, cfg.CHANCE, 6), Line([hx(0), foot, 0], [hx(1), foot, 0], stroke_color=cfg.MUTED, stroke_width=4)))
    cue(scene, t, beat_time(scene, 3) + 5.0)
    scene.play(*[FadeIn(c) for c in chance], *two.turn(yaw=-0.15, rate_func=linear), run_time=0.9)
    still = txt("chance: steady", cfg.FONT["body"], cfg.CHANCE).move_to([hx(0.5), -3.05, 0])
    scene.play(FadeIn(still), *two.turn(yaw=-0.05, rate_func=linear), run_time=0.6)
    play_in(scene, t, 4, *two.turn(yaw=0.35, rate_func=smooth), run_time=7.4)

    # --- 4. mixed, it rocks ---------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, clock.motor, run_time=0.5)
    beat_ = Clock(scene, rate=0.42)                                     # rocks per second: slow motion
    both = Stage(at=[-3.5, 1.7, 0], zoom=0.78, yaw=-0.25, pitch=0.2, distance=20)
    ends(both, 0, 1.55)

    def mixed() -> np.ndarray:
        psi = pm.SLOSH.wave(X * pm.BOX.length, beat_()) * 0.62
        return np.column_stack([HALF * (2 * X - 1), psi.real, psi.imag])
    both.add_body(Curve(mixed, cfg.ELECTRON, width=8, bias=20))
    show(scene, both, 0.6)
    mix = txt("step 1 + step 2", cfg.FONT["body"], cfg.TOTAL).move_to([-3.5, 3.72, 0])
    scene.play(FadeIn(mix), run_time=0.4)
    bx0, bw, foot = -6.85, 6.7, -2.75

    def rocking() -> VGroup:
        p = pm.SLOSH.chance(X * pm.BOX.length, beat_())
        m = pm.SLOSH.middle(beat_())
        xs = bx0 + bw * X
        return VGroup(wall(bx0, foot, foot + 2.3, -1, thick=0.2), wall(bx0 + bw, foot, foot + 2.3, 1, thick=0.2), Line([bx0, foot, 0], [bx0 + bw, foot, 0], stroke_color=cfg.MUTED, stroke_width=5),
                      area(xs, foot + 0.55 * p, foot, cfg.CHANCE, 0.45), curve(xs, foot + 0.55 * p, cfg.CHANCE, 7), glowing_dots(np.array([[bx0 + bw * m, foot, 0]]), cfg.WHITE, 0.14))
    cloud = ghost(scene, rocking)
    cue(scene, t, beat_time(scene, 4) + 3.4)
    scene.play(cloud.fade_to(1.0), run_time=0.7)
    front = Knob(0.0)
    lx0, lx1, ly, lam = 0.75, 7.1, -1.65, 2.3

    def leaving() -> VGroup:
        xs = np.linspace(lx0, lx0 + (lx1 - lx0) * max(front(), 0.02), 220)
        y = -0.75 * np.cos(2 * np.pi * (beat_() - (xs - lx0) / lam))    # at the box, light and chance move together
        return VGroup(curve(xs, ly + y * soft_edge(xs, lx0 - 0.5, xs[-1], 1.4), INFRARED, 8))
    ray = ghost(scene, leaving)
    cue(scene, t, beat_time(scene, 4) + 9.0)
    ray.alpha = 1.0
    scene.play(front.to(ray, 1.0, rate_func=linear), run_time=2.4)
    same = txt("same rhythm", cfg.FONT["section"], cfg.WHITE).move_to([4.0, 0.35, 0])
    scene.play(FadeIn(same), run_time=0.5)
    slow = note("extreme slow motion", [4.0, -3.35, 0])
    scene.play(FadeIn(slow), run_time=0.4)
    finish(scene, t, both, drift=0.12)
