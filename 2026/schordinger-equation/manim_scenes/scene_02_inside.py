"""Scene 02 — Inside the bottle. The name quantum dots appears over two cadmium selenide
crystals, drawn atom by atom at the same scale: 6.2 nm (about 4,600 atoms) and 2.1 nm (about 180).
Then the glow: an ultraviolet wave reaches a dot and lifts an electron to a higher shelf
of energy; it falls back and the dot shines. A small fall sends a red wave, a big fall a blue one.
The two crystals return with the question: why should size change the fall?
"""

from manim_scenes.sch_props import *

BIG, SMALL = pm.RED, pm.BLUE
HALF = 3.9                      # nm, half the width of each picture


class Scene02Inside(Scene):
    def construct(self) -> None:
        play_scene(self)


def turning(size: float, clock, *, tilt: float = 0.35, half: float = HALF, glow=None, shine=lambda: 0.0):
    return lambda px: crystal_pixels(size, mu.view_rotation(0.35 * clock() + 0.4, tilt), px, half, glow=glow, shine=shine())


def ruler(x: float, y: float, width: float, text: str) -> VGroup:
    line = VGroup(Line([x - width / 2, y, 0], [x + width / 2, y, 0]), Line([x - width / 2, y - 0.14, 0], [x - width / 2, y + 0.14, 0]),
                  Line([x + width / 2, y - 0.14, 0], [x + width / 2, y + 0.14, 0])).set_stroke(cfg.WALL, 5)
    return VGroup(line, txt(text, cfg.FONT["label"], cfg.WALL).next_to(line, DOWN, buff=0.18))


def shelves(x: float, fall: float, unit: float, base: float, half: float = 1.45) -> VGroup:
    """Two energy levels ``fall`` eV apart, ``unit`` screen units per eV."""
    low = Line([x - half, base, 0], [x + half, base, 0], stroke_color=cfg.MUTED, stroke_width=7)
    high = Line([x - half, base + fall * unit, 0], [x + half, base + fall * unit, 0], stroke_color=cfg.TOTAL, stroke_width=7)
    return VGroup(low, high)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "02")
    clock = Clock(scene)

    # --- 0. two crystals ----------------------------------------------------------------------------------------
    side = 7.0
    unit = side / (2 * HALF)
    xb, xs, y0 = -3.6, 3.6, 0.15
    big = picture(scene, turning(BIG.size, clock), side, [xb, y0, 0], px=560)
    small = picture(scene, turning(SMALL.size, clock), side, [xs, y0, 0], px=560)
    name = txt("quantum dots", cfg.FONT["section"], cfg.WHITE).move_to([0, 3.75, 0])
    scene.play(big.fade_to(1.0), small.fade_to(1.0), run_time=1.2)
    cue(scene, t, 2.4)
    scene.play(FadeIn(name), run_time=0.6)
    r1 = ruler(xb, -3.0, BIG.size * unit, f"about {fx(BIG.size)} nm")
    r2 = ruler(xs, -3.0, SMALL.size * unit, f"about {fx(SMALL.size)} nm")
    cue(scene, t, 5.0)
    scene.play(FadeIn(r1), run_time=0.6)
    cue(scene, t, 8.0)
    scene.play(FadeIn(r2), run_time=0.6)

    # --- 1. the same atoms --------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(name), run_time=0.4)
    legend = VGroup(VGroup(bead(ORIGIN, cfg.CADMIUM, 0.2), txt("cadmium", cfg.FONT["body"], cfg.CADMIUM)).arrange(RIGHT, buff=0.25),
                    VGroup(bead(ORIGIN, cfg.SELENIUM, 0.2), txt("selenium", cfg.FONT["body"], cfg.SELENIUM)).arrange(RIGHT, buff=0.25)).arrange(RIGHT, buff=0.9).move_to([0, 3.75, 0])
    cue(scene, t, beat_time(scene, 1) + 5.4)
    scene.play(FadeIn(legend), run_time=0.7)

    # --- 2. up and down -----------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(big.fade_to(0.0), small.fade_to(0.0), FadeOut(r1), FadeOut(r2), FadeOut(legend), run_time=0.6)
    scene.remove(big, small)
    per, base = 1.75, -2.2
    mid = (pm.BLUE.gap + pm.RED.gap) / 2
    nm, sx, cx = pm.HC / mid, 4.5, -2.7
    levels = shelves(sx, mid, per, base, 2.0)
    top = base + mid * per
    height = Knob(0.0)              # electron: 0 = lower level, 1 = upper level
    uv, out = Knob(0.0), Knob(0.0)
    shine = lambda: float(np.clip(1.25 * np.sin(np.pi * np.clip(out(), 0, 1)) ** 0.6, 0, 1)) if out() > 0 else 0.0
    dot = picture(scene, turning(pm.dot_size(nm), clock, half=2.6, glow=light(nm), shine=shine), 7.4, [cx, 0, 0], px=480)
    hole = Circle(radius=0.17, stroke_color=cfg.ELECTRON, stroke_width=4, fill_opacity=0).move_to([sx, base, 0])
    ball = ghost(scene, lambda: glowing_dots(np.array([[sx, base + (top - base) * height(), 0]]), cfg.ELECTRON, 0.19))
    beam_in = ghost(scene, lambda: curve(*uv_packet(-8.9 + 5.0 * uv(), 0.0, clock()), cfg.UV, 6) if 0.01 < uv() < 0.99 else VGroup())
    beam_out = ghost(scene, lambda: photon_wave(-1.2 + 1.9 * out(), 0.8 + 1.9 * out(), 0.0, nm, clock()) if 0.05 < out() < 0.95 else VGroup())
    beam_in.alpha = beam_out.alpha = 1.0
    scene.play(FadeIn(levels), ball.fade_to(1.0), dot.fade_to(1.0), run_time=0.6)
    lamp = txt("ultraviolet", cfg.FONT["body"], cfg.UV).move_to([-6.1, 2.5, 0])
    scene.play(FadeIn(lamp, rate_func=early(0.4)), uv.to(ball, 1.0, rate_func=linear), run_time=1.5)
    scene.play(height.to(ball, 1.0), FadeIn(hole, rate_func=early(0.3)), run_time=0.8)
    cue(scene, t, beat_time(scene, 2) + 6.0)
    glow_word = txt("light", cfg.FONT["body"], light(nm)).move_to([1.05, 1.0, 0])
    scene.play(height.to(ball, 0.0, rate_func=rush_into), FadeOut(hole, rate_func=late(0.2)), run_time=0.7)
    scene.play(out.to(ball, 1.0, rate_func=linear), FadeIn(glow_word, rate_func=early(0.3)), run_time=1.9)

    def again(upto: int) -> None:
        while time_left(scene, t, upto) > 4.0:
            uv.value = out.value = 0.0
            scene.play(uv.to(ball, 1.0, rate_func=linear), run_time=1.0)
            scene.play(height.to(ball, 1.0), run_time=0.5)
            scene.play(height.to(ball, 0.0, rate_func=rush_into), run_time=0.6)
            scene.play(out.to(ball, 1.0, rate_func=linear), run_time=1.5)
    again(3)

    # --- 3. small fall, big fall --------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, clock.motor, run_time=0.5)
    falls, exits = [Knob(1.0), Knob(1.0)], [Knob(0.0), Knob(0.0)]
    spots = (-3.7, 3.7)
    parts = []
    for x, dot, drop, leave, word in zip(spots, (BIG, SMALL), falls, exits, ("small fall", "big fall")):
        # drawn with a broken axis: only the difference between the two falls is exaggerated
        gap = 1.55 if dot is BIG else 3.6
        lines = VGroup(Line([x - 1.5, base, 0], [x + 1.5, base, 0], stroke_color=cfg.MUTED, stroke_width=7),
                       Line([x - 1.5, base + gap, 0], [x + 1.5, base + gap, 0], stroke_color=cfg.TOTAL, stroke_width=7))
        title = txt(word, cfg.FONT["body"], cfg.WHITE).move_to([x, 2.45, 0])
        e = ghost(scene, lambda x=x, gap=gap, drop=drop: glowing_dots(np.array([[x, base + gap * drop(), 0]]), cfg.ELECTRON, 0.19))
        w = ghost(scene, lambda x=x, gap=gap, leave=leave, nm=dot.nm: photon_wave(x + 0.2 + 1.7 * leave(), x + 2.4 + 1.7 * leave(), base + gap / 2, nm, clock()) if 0.02 < leave() < 0.98 else VGroup())
        w.alpha = 1.0
        parts.append((lines, title, e))
    scene.play(*[FadeIn(p[0]) for p in parts], *[p[2].fade_to(1.0) for p in parts], run_time=0.5)
    for k, dot in enumerate((BIG, SMALL)):
        cue(scene, t, beat_time(scene, 3) + (1.05, 3.4)[k])
        scene.play(FadeIn(parts[k][1], rate_func=early(0.5)), falls[k].to(parts[k][2], 0.0, rate_func=rush_into), run_time=0.6)
        scene.play(exits[k].to(parts[k][2], 1.0, rate_func=linear), run_time=1.5)
    if time_left(scene, t, 4) > 2.0:
        for f, e in zip(falls, exits):
            f.value, e.value = 1.0, 0.0
        scene.play(*[f.to(parts[0][2], 0.0, rate_func=rush_into) for f in falls], run_time=0.6)
        play_in(scene, t, 4, *[e.to(parts[0][2], 1.0, rate_func=linear) for e in exits], run_time=1.6)

    # --- 4. the real question -----------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, clock.motor, run_time=0.5)
    grow = Knob(0.0)
    zoom = lambda: side + 0.7 * grow()
    big = picture(scene, turning(BIG.size, clock), zoom, [-3.6, -0.6, 0], px=560)
    small = picture(scene, turning(SMALL.size, clock), zoom, [3.6, -0.6, 0], px=560)
    ask = txt("Why should size change the fall?", cfg.FONT["section"], cfg.GOLD).move_to([0, 3.45, 0])
    scene.play(big.fade_to(1.0), small.fade_to(1.0), FadeIn(ask), run_time=0.9)
    finish(scene, t, fill=lambda s: [grow.to(big, 1.0, rate_func=linear)])


def uv_packet(x: float, y: float, t: float):
    s = np.linspace(-1, 1, 130)
    xs = x + 1.0 * s
    return xs, y + 0.3 * np.cos(np.pi * s / 2) * np.sin(2 * np.pi * (xs / 0.26 - 1.5 * t))
