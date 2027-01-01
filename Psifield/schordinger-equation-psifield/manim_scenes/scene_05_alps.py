"""Scene 05 — A wave without an equation. Erwin Schrödinger's portrait beside a wave and an empty line where its
equation should be. A long flight over moonlit, computed Alps for Christmas 1925. A guitar string held at both ends
takes only certain shapes, one after another. Then a thread of light through the first half of 1926, with the four
papers as sparks on it.
"""

from manim_scenes.wave_props import *


class Scene05Alps(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "05")
    clock = Clock(scene)

    # --- 0. Zurich -----------------------------------------------------------------------------------------------
    room = psi_space(scene, at=(2.9, 0.55, 0), zoom=1.0, yaw=-0.10, pitch=0.12)
    wave = Corkscrew(room, lambda x: np.exp(-(x / 2.9) ** 2) * np.exp(1j * (3.6 * x - 3.4 * clock())), -4.6, 4.6, height=1.2, lift=0.0)
    wave.axis.power = 0.06
    face = portrait("schrodinger", "Erwin Schrödinger", "Zurich", 4.3).move_to([-4.9, 0.3, 0])
    scene.play(*room.light(1.0), FadeIn(face), run_time=1.1)
    blank = VGroup(*[RoundedRectangle(width=w, height=0.95, corner_radius=0.12, stroke_color=cfg.MUTED, stroke_width=3, fill_color=cfg.PANEL, fill_opacity=0.8) for w in (2.4, 3.4)])
    row = VGroup(blank[0], eq("=", cfg.FONT["hero"], cfg.MUTED), blank[1]).arrange(RIGHT, buff=0.35).move_to([2.9, -2.1, 0])
    cue(scene, t, 10.5)
    scene.play(FadeIn(row, shift=UP * 0.1), *room.turn(yaw=0.0), run_time=0.9)
    fill_to(scene, t, 1, *room.turn(yaw=0.10, rate_func=linear))

    # --- 1. nobody has one ---------------------------------------------------------------------------------------
    beat(scene, t, 1)
    asks = VGroup(*[txt("?", cfg.FONT["hero"], cfg.GOLD).move_to(b) for b in blank])
    scene.play(FadeIn(asks, scale=1.3), run_time=0.7)
    fill_to(scene, t, 2, *room.turn(yaw=0.2, rate_func=linear))

    # --- 2. the Alps ---------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    sky = Space(scene, ground=1.0, zoom=1.0, sway=0.0)
    alps = Alps(sky)
    dissolve(scene, sky, room, run_time=1.2, others=[FadeOut(face), FadeOut(row), FadeOut(asks), sky.set(alps, "way", 14, rate_func=linear)])
    place = txt("Swiss Alps, Christmas 1925", cfg.FONT["body"], cfg.WHITE).move_to(UP * 3.35)
    kind = note("computed landscape", [5.3, -3.5, 0])
    scene.play(FadeIn(place), FadeIn(kind), sky.set(alps, "way", 26, rate_func=linear), sky.set(alps, "side", 1.5, rate_func=linear), run_time=1.0)
    left = time_left(scene, t, 3) - 0.04
    scene.play(sky.set(alps, "way", 26 + 12 * left, rate_func=linear), sky.set(alps, "side", 22, rate_func=linear), sky.set(alps, "height", 1.14), run_time=left)

    # --- 3. a guitar string --------------------------------------------------------------------------------------
    beat(scene, t, 3)
    gig = psi_space(scene, zoom=1.15, yaw=-0.45, pitch=0.22)
    L = 5.2
    loud, shape = Knob(1.0), Knob(1.0)
    x = np.linspace(-L, L, 420)
    beat_ = lambda: np.cos(7.5 * clock())                                             # noqa: E731

    def string(k: float = 1.0) -> np.ndarray:
        n = shape()
        lo, hi = int(np.floor(n)), int(np.ceil(n))
        f = n - lo
        s = (x + L) / (2 * L)
        y = (1 - f) * np.sin(lo * np.pi * s) + f * np.sin(hi * np.pi * s)
        return np.column_stack([x, 1.15 * k * loud() * y, 0 * x])
    for k, p in ((1.0, 0.16), (-1.0, 0.16), (0.55, 0.08), (-0.55, 0.08)):
        gig.add(Strand(lambda k=k: string(k), cfg.CHANCE, p))
    gig.add(Strand(lambda: string(beat_()), "#FFF1CF", 1.0))
    gig.add(Orb(np.array([[-L, 0, 0], [L, 0, 0]]), cfg.MUTED, 0.16, heat=0.1))
    dissolve(scene, gig, sky, run_time=0.9, others=[FadeOut(place, rate_func=early(0.5)), FadeOut(kind, rate_func=early(0.5))])
    t3 = beat_time(scene, 3)
    tag = txt("1 loop", cfg.FONT["section"], cfg.CHANCE).move_to(DOWN * 3.0)
    cue(scene, t, t3 + 6.0)
    scene.play(FadeIn(tag), *gig.turn(yaw=-0.3, rate_func=linear), run_time=0.6)
    for n, when in ((2, 8.0), (3, 9.8), (4, 11.4)):
        cue(scene, t, t3 + when)
        new = txt(f"{n} loops", cfg.FONT["section"], cfg.CHANCE).move_to(DOWN * 3.0)
        scene.play(shape.to(gig.stage, n), fade_through(tag, new), *gig.turn(yaw=gig.stage.yaw + 0.1), run_time=0.7)
        scene.remove(tag)
        tag = new
    fill_to(scene, t, 4, *gig.turn(yaw=0.25, rate_func=linear))

    # --- 4. six months -------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    desk = psi_space(scene, zoom=1.0, yaw=-0.10, pitch=0.16)
    days = lambda m, d: (m - 1) * 30.4 + d                                            # noqa: E731
    X = lambda m, d: -6.3 + 12.6 * (days(m, d) - 10) / 170                            # noqa: E731
    marks = [X(*p) for p in pm.HISTORY.papers]
    grown = Knob(-6.9)
    curl = lambda q: np.exp(1j * (4.4 * q - 3.0 * clock())) * (q < grown()) * np.clip((grown() - q) / 1.2, 0, 1)    # noqa: E731
    Corkscrew(desk, curl, -7.2, 7.2, height=0.62, samples=1300, ribs=150, power=0.9)
    desk.add(Sparks(np.array([[m, 0, 0] for m in marks]), cfg.CHANCE, 0.15, lambda: np.array([float(grown() > m) for m in marks])))
    dissolve(scene, desk, gig, run_time=0.8, others=[FadeOut(tag, rate_func=early(0.5))])
    t4 = beat_time(scene, 4)
    first = VGroup(txt("27 January 1926", cfg.FONT["body"]), note("first paper arrives")).arrange(DOWN, buff=0.2).move_to([marks[0] + 0.7, 1.9, 0])
    last_ = VGroup(txt("21 June 1926", cfg.FONT["body"]), note("the last of four")).arrange(DOWN, buff=0.2).move_to([marks[3] - 0.9, 1.9, 0])
    cue(scene, t, t4 + 6.3)
    scene.play(grown.to(desk.stage, marks[0] + 0.5), FadeIn(first), run_time=1.0)
    cue(scene, t, t4 + 9.6)
    scene.play(grown.to(desk.stage, 7.6), FadeIn(last_, rate_func=late(0.4)), *desk.turn(yaw=0.12), run_time=2.2)
    finish(scene, t, desk.stage)
