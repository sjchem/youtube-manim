"""Scene 09 — The reckless idea. Einstein in 1905. Light pours from a tap in one smooth
stream; then the stream breaks into separate drops. A lamp's beam, seen from far
away, is smooth too; the camera flies into it until there is nothing but single
photons. A red photon and a violet one stand beside their energies. Ripples pass two
bobbing beads, slow for red, quick for violet, and the first equation gets its name.
Brighter light is more drops, never bigger ones. Last, the words of an American who
called it reckless, and his portrait.
"""

from manim_scenes.moon_props import *

RED, VIO = pm.RED, pm.VIOLET
LIGHT = "#CDBBFF"


class Scene09Reckless(Scene):
    def construct(self) -> None:
        play_scene(self)


def stream(t: float, broken: float, top: float = 2.05, floor: float = -2.75) -> VGroup:
    """Light pouring from the tap: a smooth column (broken = 0) that pinches into drops (broken = 1)."""
    y = np.linspace(top, floor, 260)
    fall = (top - y) / (top - floor)
    gap = 1.15
    phase = ((top - y) - 3.4 * t) / gap % 1.0
    drop = np.clip(1 - ((phase - 0.5) / 0.25) ** 2, 0, 1)                 # a round drop
    smooth_w = 0.40 - 0.13 * fall ** 0.5 + 0.018 * np.sin(5 * y + 9 * t)
    start = np.clip(broken * 1.7 - 0.7 * (1 - fall), 0, 1)               # it breaks from the bottom up
    w = smooth_w * (1 - start) + start * 0.27 * np.sqrt(drop)
    out = VGroup()
    edges = np.flatnonzero(np.diff(np.concatenate([[0], (w > 0.012).astype(int), [0]])))
    for a, b in zip(edges[::2], edges[1::2]):
        if b - a < 3:
            continue
        yy, ww = y[a:b], w[a:b]
        for k, colour, o in ((2.3, cfg.UV, 0.10), (1.6, cfg.UV, 0.16), (1.0, LIGHT, 0.95), (0.42, cfg.WHITE, 0.55)):
            ring = np.vstack([np.column_stack([-ww * k, yy, 0 * yy]), np.column_stack([ww * k, yy, 0 * yy])[::-1]])
            out.add(VMobject(stroke_width=0, fill_color=colour, fill_opacity=o).set_points_as_corners([*ring, ring[0]]))
    for k in range(3):                                                    # rings where it lands
        s = (t * 0.9 + k / 3) % 1.0
        out.add(Ellipse(width=0.8 + 6.2 * s, height=0.16 + 1.15 * s, stroke_color=cfg.UV, stroke_width=5 * (1 - s) + 0.5, stroke_opacity=0.75 * (1 - s)).move_to([0, floor - 0.05, 0]))
    return out


def tap() -> Stage:
    """A brass tap whose spout ends above the middle of the picture."""
    s = Stage(at=[0, 2.55, 0], zoom=1.15, yaw=0.30, pitch=0.14, distance=20)
    s.add_body(Drum((-2.6, 0.42, 0), 0.62, 0.10, cfg.STEEL, axis=RIGHT, stripe=cfg.STEEL))
    s.add_body(Drum((-1.55, 0.42, 0), 0.27, 1.0, cfg.BRASS, axis=RIGHT, stripe=cfg.BRASS))
    s.add_body(Drum((-0.85, 0.74, 0), 0.20, 0.18, cfg.BRASS, axis=UP, stripe=cfg.BRASS))
    s.add_body(Drum((-0.85, 0.98, 0), 0.07, 0.72, "#C04A3A", axis=RIGHT, stripe="#C04A3A"))
    s.add_body(Ball((-0.36, 0.42, 0), 0.31, cfg.BRASS, layers=16))
    s.add_body(Drum((0, 0.06, 0), 0.26, 0.40, cfg.BRASS, axis=UP, stripe=cfg.BRASS))
    s.add_body(Drum((0, -0.34, 0), 0.31, 0.06, "#F0CC8A", axis=UP, stripe="#F0CC8A"))
    for body in s.bodies:
        body.keep_in_frame = False
    return s


class Curtain:
    """A beam of 2,600 photons. From far away their glows overlap into one smooth beam;
    ``near`` (log2 of the magnification) brings the camera close enough to see each one."""

    def __init__(self, clock) -> None:
        rng = np.random.default_rng(cfg.SEED + 95)
        n = 2600
        self.clock, self.x, self.y = clock, rng.uniform(-1, 1, n), rng.uniform(0, 1, n)
        self.near = Knob(0.0)
        self.tint = rgb_hex(VIO.nm)

    def draw(self) -> VGroup:
        k = 2.0 ** self.near()
        s = (self.y + self.clock() * 0.10 / k ** 0.75) % 1.0             # the fall slows down as we come closer
        X = self.x * (0.25 + 1.45 * s) - 0.4 * self.near() / 5
        Y = 3.1 - 6.6 * s
        p = np.column_stack([X, Y - 0.1, 0 * X]) * k
        on = (np.abs(p[:, 0]) < 9) & (np.abs(p[:, 1]) < 5.4)
        p = p[on]
        out = VGroup()
        if k < 9:
            a = float(np.clip((9 - k) / 5, 0, 1))
            out.add(dots(p, self.tint, 0.16, 0.10 * a), dots(p, mu.mix(self.tint, cfg.WHITE, 0.25), 0.035, 0.85 * a))
        if k > 4:
            a = float(np.clip((k - 4) / 5, 0, 1))
            s1 = np.linspace(0, 1, 26)
            for q in p[(np.abs(p[:, 1]) < 5.0)][:70]:
                wig = q + np.column_stack([0.13 * np.sin(np.pi * s1) * np.sin(6 * np.pi * s1), 0.75 * s1, 0 * s1])
                out.add(polyline(wig, self.tint, 13, 0.16 * a), polyline(wig, mu.mix(self.tint, cfg.WHITE, 0.3), 4.2, a))
        return out


def photon(light: pm.Light, at, t: float, size: float = 1.0) -> VGroup:
    """One wave packet, rippling on the spot; its wavelength on screen is in proportion to the light's."""
    at = np.asarray(at, dtype=float)
    s = np.linspace(-1, 1, 180)
    pts = np.column_stack([at[0] + 1.5 * size * s, at[1] + 0.62 * size * np.exp(-(s / 0.42) ** 2) * np.sin(2 * np.pi * (1.5 * s / (0.42 * light.nm / VIO.nm) - 1.4 * t)), 0 * s])
    hue = rgb_hex(light.nm)
    return VGroup(polyline(pts, hue, 22, 0.13), polyline(pts, hue, 12, 0.22), polyline(pts, mu.mix(hue, cfg.WHITE, 0.3), 5.5))


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "09")
    clock = Clock(scene)

    # --- 0. the clerk --------------------------------------------------------------------------------------------------------------
    year = txt(str(pm.HISTORY.einstein), 150, cfg.GOLD).move_to([0, 0.2, 0])
    cue(scene, t, 1.4)
    scene.play(FadeIn(year, scale=0.85), run_time=1.0)
    cue(scene, t, 4.4)
    face = portrait("einstein", "Albert Einstein", "photo: 1947", 4.2, [-3.4, 0.0, 0])
    scene.play(year.animate.move_to([3.6, 0.9, 0]).scale(0.85), FadeIn(face, scale=0.94), run_time=1.2)
    job = VGroup(txt("clerk, patent office", cfg.FONT["body"], cfg.WHITE), txt(f"age {pm.HISTORY.age(pm.HISTORY.einstein_born, pm.HISTORY.einstein_paper)}", cfg.FONT["body"], cfg.MUTED)).arrange(DOWN, buff=0.2).move_to([3.6, -0.75, 0])
    scene.play(FadeIn(job), run_time=0.6)
    play_in(scene, t, 1, face[0].animate.scale(1.04), run_time=5.0)

    # --- 1. a tap of light --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, clock.motor, run_time=0.5)
    faucet = tap()
    broken = Knob(0.0)
    pour = ghost(scene, lambda: stream(clock(), broken()))
    show(scene, faucet, 0.6)
    scene.play(pour.fade_to(1.0), run_time=0.7)
    a = txt("like water?", cfg.FONT["section"], cfg.WAVE).move_to([4.6, 0.4, 0])
    cue(scene, t, beat_time(scene, 1) + 4.0)
    scene.play(FadeIn(a), run_time=0.5)
    cue(scene, t, beat_time(scene, 1) + 6.4)
    scene.play(FadeOut(a), run_time=0.3)
    b = txt("or like rain?", cfg.FONT["section"], cfg.UV).move_to([4.6, 0.4, 0])
    scene.play(broken.to(pour, 1.0, rate_func=linear), FadeIn(b, rate_func=late(0.4)), run_time=2.2)
    play_in(scene, t, 2, *faucet.turn(yaw=0.12), run_time=2.6)

    # --- 2. closer -------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, clock.motor, run_time=0.45)
    curtain = Curtain(clock)
    rain = ghost(scene, curtain.draw)
    lamp = Stage(at=[0, 3.45, 0], zoom=1.0, yaw=0.0, pitch=0.12, distance=20)
    lamp.add_body(Drum((0, 0.25, 0), 0.42, 0.42, "#55677D", axis=UP, stripe=cfg.STEEL)).keep_in_frame = False
    lamp.add_body(Drum((0, -0.20, 0), 0.33, 0.04, cfg.ICE_BLUE, axis=UP)).keep_in_frame = False
    show(scene, lamp, 0.4, rain.fade_to(1.0))
    far = txt("from far away: smooth", cfg.FONT["body"], cfg.WHITE).move_to([4.7, 1.6, 0])
    scene.play(FadeIn(far), run_time=0.5)
    cue(scene, t, beat_time(scene, 2) + 4.9)
    scene.play(FadeOut(far), run_time=0.25)
    scene.play(curtain.near.to(rain, 4.6), lamp.glide([0, 9.0, 0], rate_func=rush_into), lamp.zoom_to(3.0), run_time=3.0, rate_func=smooth)
    scene.remove(lamp)
    play_in(scene, t, 3, curtain.near.to(rain, 4.75, rate_func=linear), run_time=1.6)

    # --- 3. red and violet photons -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, clock.motor, run_time=0.5)
    word = result_label("photon", cfg.UV, cfg.FONT["title"]).move_to([0, 3.2, 0])
    scene.play(FadeIn(word, scale=1.1), run_time=0.5)
    pair = [ghost(scene, lambda light=light, x=x: photon(light, [x, 0.75, 0], clock())) for light, x in ((RED, -3.7), (VIO, 3.7))]
    bars = Stage(at=[0, -3.0, 0], zoom=1.0, yaw=0.22, pitch=0.16, distance=24)
    grow = [Knob(0.0), Knob(0.0)]
    for light, x, g in ((RED, -3.7, grow[0]), (VIO, 3.7, grow[1])):
        bar = bars.add_body(Block(lambda x=x, g=g, e=light.photon: np.array([x, e * 0.78 * g() / 2, 0]), (1.7, 1.0, 1.3), rgb_hex(light.nm)))
        _tall(bar, lambda g=g, e=light.photon: max(e * 0.78 * g(), 0.02))
        bars.add_body(Block((x, -0.08, 0), (2.5, 0.12, 2.0), "#2A3C55", edge="#4B6785")).bias = -2
    bars.presence = 0.0
    scene.add(bars)
    single = ghost(scene, lambda: photon(VIO, [0, 0.0, 0], clock(), 1.6))
    scene.play(single.fade_to(1.0), run_time=0.7)
    cue(scene, t, beat_time(scene, 3) + 4.3)
    scene.play(single.fade_to(0.0), run_time=0.4)
    scene.remove(single)
    scene.play(pair[0].fade_to(1.0), bars.fade(bars, 1.0, rate_func=early(0.3)), grow[0].to(bars, 1.0), run_time=1.2)
    cue(scene, t, beat_time(scene, 3) + 7.2)
    scene.play(pair[1].fade_to(1.0), grow[1].to(bars, 1.0), run_time=1.2)
    values = chip(f"{fx(RED.photon, 1)} eV  <  {fx(VIO.photon, 1)} eV", cfg.WHITE).move_to([0, -0.95, 0])
    play_in(scene, t, 4, FadeIn(values), run_time=0.6)

    # --- 4. E = h nu -------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(word), FadeOut(values), *[p.fade_to(0.0) for p in pair], bars.fade(bars, 0.0), run_time=0.5)
    scene.remove(bars)
    law = boxed(paint(eq(["E", "=", "h", r"\nu"], 96), {0: cfg.GOLD, 3: cfg.CYAN}), cfg.GOLD).move_to([0, 2.65, 0])
    scene.play(FadeIn(law, shift=UP * 0.1), run_time=0.8)
    waves = ghost(scene, lambda: _ripples(clock()))
    scene.play(waves.fade_to(1.0), run_time=0.6)
    freq = txt("frequency: how fast it ripples", cfg.FONT["body"], cfg.CYAN).move_to([0, -3.3, 0])
    cue(scene, t, beat_time(scene, 4) + 3.6)
    scene.play(FadeIn(freq), run_time=0.5)
    cue(scene, t, beat_time(scene, 4) + 7.4)
    scene.play(FadeOut(freq), run_time=0.3)
    planck = txt("h: Planck's constant, a tiny number", cfg.FONT["body"], cfg.GOLD).move_to([0, -3.3, 0])
    play_in(scene, t, 5, FadeIn(planck), law[1][2].animate(rate_func=there_and_back).scale(1.35) if len(law) > 1 and len(law[1]) > 2 else FadeIn(planck), run_time=1.2)

    # --- 5. brighter is more drops ----------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, clock.motor, run_time=0.45)
    stage = Stage(at=[0, -2.25, 0], zoom=1.14, yaw=0.45, pitch=0.32, distance=20)
    stage.add_body(Atoms(slab(13, 1, 7, 0.52), cfg.CAESIUM, 0.25))
    much = Knob(0.10)
    rng = np.random.default_rng(cfg.SEED + 96)
    n = 33
    spots, phase, rank = np.column_stack([rng.uniform(-3.1, 3.1, n), rng.uniform(-1.5, 1.5, n)]), rng.uniform(0, 1, n), (np.arange(n) + 0.5) / n

    def falling() -> np.ndarray:
        s = (clock() * 0.62 + phase) % 1.0
        on = rank < much()
        return np.column_stack([spots[:, 0], 0.25 + 3.0 * (1 - s), spots[:, 1]])[on]
    stage.add_body(Packets(falling, [0, -1, 0], rgb_hex(VIO.nm), length=0.8, amp=0.13, width=4.5))
    show(scene, stage, 0.5)
    more = result_label("brighter = more photons", cfg.UV).move_to([0, 3.5, 0])
    cue(scene, t, beat_time(scene, 5) + 2.3)
    scene.play(much.to(stage, 1.0), FadeIn(more, rate_func=late(0.4)), run_time=2.0)
    play_in(scene, t, 6, *stage.turn(yaw=0.30), run_time=2.4)

    # --- 6. reckless ----------------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, clock.motor, run_time=0.5)
    calm = ghost(scene, lambda: _everybody_knew(clock()))
    scene.play(calm.fade_to(1.0), run_time=0.7)
    knew = txt("light is a wave", cfg.FONT["section"], cfg.WAVE).move_to([0, 2.4, 0])
    cue(scene, t, beat_time(scene, 6) + 2.4)
    scene.play(FadeIn(knew), run_time=0.6)
    cue(scene, t, beat_time(scene, 6) + 5.0)
    scene.play(FadeOut(knew), calm.fade_to(0.18), run_time=0.5)
    quote = VGroup(txt("“the bold, not to say", cfg.FONT["title"], cfg.WHITE), txt("the reckless, hypothesis”", cfg.FONT["title"], cfg.GOLD)).arrange(DOWN, buff=0.28).move_to([2.2, 0.35, 0])
    who = portrait("millikan", "Robert Millikan", "1916", 3.3, [-5.0, 0.1, 0])
    scene.play(FadeIn(quote[0], shift=UP * 0.1), run_time=0.7)
    cue(scene, t, beat_time(scene, 6) + 8.3)
    scene.play(FadeIn(quote[1], shift=UP * 0.1), run_time=0.7)
    cue(scene, t, beat_time(scene, 6) + 11.0)
    scene.play(FadeIn(who, shift=RIGHT * 0.3), run_time=1.0)
    finish(scene, t, fill=lambda s: [quote.animate(rate_func=linear).scale(1.03)])


def _tall(block: Block, height: Callable[[], float]) -> None:
    place = block.place

    def placed(stage, R, visibility):
        block.half[1] = height() / 2
        place(stage, R, visibility)
    block.place = placed


def _ripples(t: float) -> VGroup:
    """Red and violet light running past a bead each: the bead bobs at the light's own frequency (slowed down)."""
    out = VGroup()
    xs = np.linspace(-6.9, 6.9, 420)
    fade = np.clip((6.9 - np.abs(xs)) / 1.4, 0, 1)
    speed = 1.15
    for light, y in ((RED, 0.75), (VIO, -1.45)):
        wave = 1.9 * light.nm / RED.nm
        f = lambda x: 0.62 * np.sin(2 * np.pi * (x - speed * t) / wave)
        pts = np.column_stack([xs, y + fade * f(xs), 0 * xs])
        hue = rgb_hex(light.nm)
        out.add(polyline(pts, hue, 18, 0.13), polyline(pts, mu.mix(hue, cfg.WHITE, 0.2), 5))
        out.add(polyline([[0, y - 0.85, 0], [0, y + 0.85, 0]], cfg.WHITE, 2.5, 0.35), dots([[0, y + f(0.0), 0]], cfg.WHITE, 0.34, 0.18), dots([[0, y + f(0.0), 0]], cfg.WHITE, 0.16))
    return out


def _everybody_knew(t: float) -> VGroup:
    """Three calm rose waves, one behind the other."""
    out = VGroup()
    xs = np.linspace(-8.7, 8.7, 220)
    for k, (y, a) in enumerate(((-0.9, 0.9), (-1.7, 0.55), (-2.5, 0.3))):
        pts = np.column_stack([xs, y + 0.55 * np.sin(1.25 * xs - (1.7 - 0.2 * k) * t + k), 0 * xs])
        out.add(polyline(pts, cfg.WAVE, 20, 0.12 * a), polyline(pts, cfg.WAVE, 5.5, a))
    return out
