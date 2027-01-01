"""Scene 11 — What about a cricket ball? A stitched ball flies past. Its wavelength is set
on a logarithmic ruler of size, far below the atom and the proton: 1.5 × 10⁻³⁴ m. Then a
ladder in a box that grows wider: the allowed steps close up until they look like a
smooth ramp. The two pictures end side by side: steps for a dot, a ramp for a room.
"""

from manim_scenes.sch_props import *

BALL = pm.BALL
LEATHER = "#C23B32"
LO, HI = -36, 1                       # powers of ten on the ruler


class Scene11CricketBall(Scene):
    def construct(self) -> None:
        play_scene(self)


def rx(metres: float) -> float:
    return -6.9 + 13.8 * (np.log10(metres) - LO) / (HI - LO)


def cricket(at, spin: float, r: float = 0.7) -> VGroup:
    """A red ball with a turning seam."""
    at = np.asarray(at, dtype=float)
    out = VGroup(bead(at, LEATHER, r))
    R = mu.rotation_about([0.3, 0.2, 1.0], spin) @ mu.rotation_about([1, 0, 0], 0.5)
    for off in (-0.10, 0.0, 0.10):
        a = np.linspace(0, 2 * np.pi, 90)
        ring = np.column_stack([np.sqrt(1 - off ** 2) * np.cos(a), np.full(90, off), np.sqrt(1 - off ** 2) * np.sin(a)]) @ R.T
        front = ring[:, 2] > 0
        k = int(np.argmax(~front)) if not front.all() else 0
        ring, front = np.roll(ring, -k, axis=0), np.roll(front, -k)
        pts = ring[front]
        if len(pts) > 2:
            out.add(polyline(at + r * pts * [1, 1, 0], "#F4E3D0", 4.5 if off == 0 else 2.2, 0.95))
    return out


def ladder(length: float, x0: float, x1: float, foot: float, tall: float, top: float = 9.4) -> VGroup:
    """All steps of a box ``length`` times as long as the first one, up to ``top`` first steps."""
    ys = foot + tall * pm.rungs(length, top) / top
    thick = float(np.clip(220 / len(ys), 1.6, 6))
    pairs = np.array([p for y in ys for p in ([x0, y, 0], [x1, y, 0])], dtype=float)
    lines = VMobject(stroke_color=cfg.TOTAL, stroke_width=thick, fill_opacity=0)
    lines.points = _segments(pairs)
    return VGroup(lines)


def _segments(pairs: np.ndarray) -> np.ndarray:
    p, q = pairs[0::2], pairs[1::2]
    return np.stack([p, p + (q - p) / 3, p + 2 * (q - p) / 3, q], axis=1).reshape(-1, 3)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "11")
    clock = Clock(scene)

    # --- 0. a ball flies past -----------------------------------------------------------------------------------
    u, lift = Knob(0.0), Knob(0.0)
    arc = lambda: np.array([-9.0 + 18.0 * u(), -1.3 + 10.4 * u() * (1 - u()) + lift(), 0])
    ball = ghost(scene, lambda: cricket(arc(), 7 * clock(), 0.8))
    ball.alpha = 1.0
    cue(scene, t, 1.4)
    scene.play(u.to(ball, 1.0, rate_func=linear), run_time=3.2)
    no_rings = VGroup(txt("rings?", cfg.FONT["title"], cfg.ELECTRON), txt("steps?", cfg.FONT["title"], cfg.TOTAL)).arrange(RIGHT, buff=2.0).move_to([0, -2.4, 0])
    scene.play(FadeIn(no_rings[0]), run_time=0.5)
    u.value = 0.0
    play_in(scene, t, 1, u.to(ball, 0.5, rate_func=rush_from), FadeIn(no_rings[1], rate_func=late(0.5)), run_time=2.8)

    # --- 1. far below everything --------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(no_rings), u.to(ball, 0.34), lift.to(ball, 0.95), run_time=0.6)
    y = -0.9
    rail = Line([-7.1, y, 0], [7.1, y, 0], stroke_color=cfg.WHITE, stroke_width=5)
    ticks = VGroup(*[Line([rx(10.0 ** d), y - 0.13, 0], [rx(10.0 ** d), y + 0.13, 0], stroke_color=cfg.MUTED, stroke_width=3) for d in range(LO, HI + 1, 3)])
    note_ = note("each mark: 1000 times smaller", [3.6, y - 0.62, 0])
    scene.play(FadeIn(VGroup(rail, ticks)), FadeIn(note_), run_time=0.6)

    def flag(size: float, text: str, color: str, up: float = 1.0) -> VGroup:
        x = rx(size)
        return VGroup(Line([x, y, 0], [x, y + up, 0], stroke_color=color, stroke_width=5), glow_dot([x, y, 0], color, 0.12), txt(text, cfg.FONT["body"], color).move_to([x, y + up + 0.32, 0]))
    flags = [flag(0.072, "ball", "#FF8A7A", 0.9), flag(1e-10, "atom", cfg.CADMIUM, 0.9), flag(BALL.proton, "proton", cfg.LAND, 1.7), flag(BALL.wavelength, "its wave", cfg.ELECTRON, 0.9)]
    for f, at in zip(flags[:3], (1.4, 2.6, 3.8)):
        cue(scene, t, beat_time(scene, 1) + at)
        scene.play(FadeIn(f, shift=DOWN * 0.2), run_time=0.5)
    runner = glow_dot([rx(BALL.proton), y, 0], cfg.ELECTRON, 0.17)
    cue(scene, t, beat_time(scene, 1) + 6.0)
    scene.play(FadeIn(runner), run_time=0.3)
    scene.play(runner.animate(rate_func=smooth).move_to([rx(BALL.wavelength), y, 0]), run_time=2.6)
    scene.play(FadeIn(flags[3]), run_time=0.5)
    value = eq(rf"\lambda \approx {fx(BALL.wavelength * 1e34, 1)} \times 10^{{-34}}\ \text{{m}}", cfg.FONT["section"], cfg.ELECTRON).move_to([-3.7, -2.6, 0])
    scene.play(FadeIn(value), run_time=0.6)

    # --- 2. steps that close up ---------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, clock.motor, run_time=0.5)
    size = Knob(1.0)
    foot, tall = -2.9, 5.6
    half = lambda: 1.0 + 5.2 * (size() - 1) / 23
    steps = ghost(scene, lambda: VGroup(ladder(size(), -half(), half(), foot, tall), Line([-half(), foot, 0], [-half(), foot + tall + 0.4, 0], stroke_color=cfg.WALL, stroke_width=6),
                                        Line([half(), foot, 0], [half(), foot + tall + 0.4, 0], stroke_color=cfg.WALL, stroke_width=6), Line([-half(), foot, 0], [half(), foot, 0], stroke_color=cfg.MUTED, stroke_width=4)))
    scene.play(steps.fade_to(1.0), run_time=0.6)
    bigger = txt("bigger box, heavier thing: closer steps", cfg.FONT["body"], cfg.TOTAL).move_to([0, 3.65, 0])
    cue(scene, t, beat_time(scene, 2) + 3.0)
    scene.play(FadeIn(bigger, rate_func=early(0.2)), size.to(steps, 4.0, rate_func=smooth), run_time=3.2)
    play_in(scene, t, 3, size.to(steps, 24.0, rate_func=smooth), run_time=6.0)

    # --- 3. light, and small ------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, clock.motor, run_time=0.5)
    left = VGroup(ladder(1.0, -5.3, -2.3, -1.9, 4.3), Line([-5.3, -1.9, 0], [-5.3, 2.7, 0], stroke_color=cfg.WALL, stroke_width=6), Line([-2.3, -1.9, 0], [-2.3, 2.7, 0], stroke_color=cfg.WALL, stroke_width=6), Line([-5.3, -1.9, 0], [-2.3, -1.9, 0], stroke_color=cfg.MUTED, stroke_width=4))
    right = VGroup(ladder(40.0, 1.6, 6.0, -1.9, 4.3), Line([1.6, -1.9, 0], [1.6, 2.7, 0], stroke_color=cfg.WALL, stroke_width=6), Line([6.0, -1.9, 0], [6.0, 2.7, 0], stroke_color=cfg.WALL, stroke_width=6))
    n1 = txt("electron in a dot", cfg.FONT["body"], cfg.ELECTRON).move_to([-3.8, -2.6, 0])
    n2 = txt("ball in a room", cfg.FONT["body"], "#FF8A7A").move_to([3.8, -2.6, 0])
    scene.play(FadeIn(right), FadeIn(n2), run_time=0.6)
    scene.play(FadeIn(left), FadeIn(n1), run_time=0.6)
    hop = Clock(scene)
    es = -1.9 + 4.3 * pm.rungs(1.0, 9.4) / 9.4

    def jumping() -> VGroup:
        k = int(hop() / 0.8) % 4
        return glowing_dots(np.array([[-3.8, es[(0, 1, 2, 1)[k]], 0]]), cfg.ELECTRON, 0.17)

    def rolling() -> VGroup:
        return cricket([3.8, -1.15 + 1.6 * (1 - np.cos(0.8 * hop())), 0], 2 * hop(), 0.42)
    movers = ghost(scene, jumping, rolling)
    scene.play(*[m.fade_to(1.0) for m in movers], run_time=0.5)
    words = VGroup(txt("very light", cfg.FONT["section"], cfg.WHITE), txt("+", cfg.FONT["section"]), txt("very small", cfg.FONT["section"], cfg.WALL)).arrange(RIGHT, buff=0.35).move_to([0, 3.5, 0])
    cue(scene, t, beat_time(scene, 3) + 3.0)
    scene.play(FadeIn(words), run_time=0.6)
    finish(scene, t, fill=lambda s: [Indicate(left[0], color=cfg.WHITE, scale_factor=1.03, rate_func=there_and_back)])
