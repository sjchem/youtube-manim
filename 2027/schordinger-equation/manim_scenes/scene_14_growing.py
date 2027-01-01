"""Scene 14 — Growing a colour. A flask on a heater; in a lens, seeds of cadmium selenide
grow and the glow runs blue, green, yellow, orange, red. A second flask is cooled at
green: the growth stops and the colour stays. Then the three names of the 2023 Nobel
Prize, a 3D television, and its separated backlight, quantum-dot film and LCD
filters. A drawn cell closes the chapter.
"""

from manim_scenes.sch_props import *

FX, FY = -4.3, -0.55                  # centre of the flask's bulb
LX, LY, LR = 3.1, 0.55, 2.55          # the lens
HEAT, COLD = "#FF7A3C", "#7FC8FF"


class Scene14Growing(Scene):
    def construct(self) -> None:
        play_scene(self)


def flask(hue: str, shine: float, t: float, heat: float) -> VGroup:
    """A round flask of glowing liquid on a heater."""
    r, level = 1.5, 0.35
    a0 = np.arcsin(level / r)
    a = np.linspace(np.pi - a0, 2 * np.pi + a0, 80)
    x = np.linspace(r * np.cos(a0), -r * np.cos(a0), 40)
    top = np.column_stack([FX + x, FY + level + 0.035 * np.sin(5 * x + 5 * t) * heat, 0 * x])
    liquid = np.vstack([np.column_stack([FX + r * np.cos(a), FY + r * np.sin(a), 0 * a]), top])
    out = VGroup()
    warm = mu.mix(COLD, HEAT, heat)
    for k in range(6):
        out.add(Ellipse(width=3.2 + 0.5 * k, height=0.7 + 0.3 * k, stroke_width=0, fill_color=warm, fill_opacity=0.06).move_to([FX, FY - 1.85, 0]))
    for k in range(7):
        out.add(dots(np.array([[FX, FY - 0.15]]), hue, r * (1.05 + 0.13 * k), 0.055 * shine))
    out.add(VMobject(stroke_width=0, fill_color=mu.mix("#24425A", hue, 0.35 + 0.6 * shine), fill_opacity=0.95).set_points_as_corners([*liquid, liquid[0]]))
    out.add(dots(np.array([[FX, FY - 0.35]]), mu.mix(hue, cfg.WHITE, 0.5), 0.75, 0.16 * shine), dots(np.array([[FX, FY - 0.35]]), mu.mix(hue, cfg.WHITE, 0.6), 0.42, 0.18 * shine))
    if heat > 0.05:                                              # bubbles
        k = np.arange(9)
        rise = (0.23 * t * (1 + 0.13 * (k % 4)) + k * 0.37) % 1
        bx = FX + 0.95 * np.sin(2.4 * k) * (1 - 0.4 * np.abs(rise - 0.5))
        out.add(dots(np.column_stack([bx, FY - 1.15 + rise * 1.4]), cfg.WHITE, 0.055, 0.35 * heat))
    neck = 0.42
    b0 = np.arcsin(neck / 1.62)
    b = np.linspace(np.pi / 2 + b0, 2.5 * np.pi - b0, 90)
    glass = np.vstack([[FX - neck - 0.1, FY + 3.15, 0], [FX - neck, FY + 3.0, 0], np.column_stack([FX + 1.62 * np.cos(b), FY + 1.62 * np.sin(b), 0 * b]), [FX + neck, FY + 3.0, 0], [FX + neck + 0.1, FY + 3.15, 0]])
    out.add(polyline(glass, cfg.ICE_BLUE, 6, 0.75))
    s = np.linspace(2.5, 3.4, 20)
    out.add(polyline(np.column_stack([FX + 1.36 * np.cos(s), FY + 1.36 * np.sin(s), 0 * s]), cfg.WHITE, 7, 0.35))
    out.add(RoundedRectangle(width=3.6, height=0.55, corner_radius=0.12, stroke_width=3, stroke_color="#5C7088", fill_color="#33475D", fill_opacity=1).move_to([FX, FY - 2.0, 0]),
            Line([FX - 1.35, FY - 1.86, 0], [FX + 1.35, FY - 1.86, 0], stroke_color=warm, stroke_width=9))
    return out


def lens() -> VGroup:
    return VGroup(Circle(radius=LR, stroke_color=cfg.CYAN, stroke_width=22, stroke_opacity=0.13), Circle(radius=LR, stroke_color=cfg.CYAN, stroke_width=6, fill_color="#06233D", fill_opacity=0.55)).move_to([LX, LY, 0])


def feed(size: float, t: float) -> np.ndarray:
    """Loose atoms drifting toward the crystal and joining it (illustrative)."""
    k = np.arange(26)
    u = (t * 0.22 + k * 0.618) % 1
    r0, r1 = LR - 0.12, 0.60 * size / 2 + 0.05
    r = r0 + (r1 - r0) * u ** 1.3
    a = 2.399963 * k + 0.35 * np.sin(t * 0.5 + k)
    return np.column_stack([LX + r * np.cos(a), LY + r * np.sin(a)])


def screen_pixels(px: int) -> np.ndarray:
    """An original twilight landscape for the television screen."""
    y, x = np.mgrid[0:1:px*1j, 0:1:px*1j]
    horizon = np.clip(y * 1.65, 0, 1)[..., None] ** 1.7
    sky = (1 - horizon) * np.array([0.11, 0.21, 0.48]) + horizon * np.array([0.96, 0.52, 0.37])
    radius = np.hypot((x - 0.62) * 1.8, y - 0.47)
    bloom = 0.45 * np.exp(-(radius / 0.17) ** 2) + 0.55 * np.clip((0.082 - radius) * 170, 0, 1)
    sky = (1 - bloom[..., None]) * sky + bloom[..., None] * [1.0, 0.88, 0.57]
    bands = (
        (0.65, 0.30, 0.045, (0.40, 0.44, 0.57)),
        (0.74, 0.73, 0.095, (0.17, 0.33, 0.39)),
        (0.83, 0.15, 0.12, (0.12, 0.28, 0.26)),
        (0.93, 0.88, 0.12, (0.19, 0.28, 0.24)),
    )
    for base, peak, height, colour in bands:
        crest = base - height * np.exp(-((x - peak) / 0.21) ** 2)
        crest += 0.018 * np.sin(x * 29 + peak) + 0.007 * np.sin(x * 73 + peak * 5)
        edge = np.clip((y - crest) * px / 1.5, 0, 1)[..., None]
        shade = 0.88 + 0.3 * np.exp(-9 * np.maximum(y - crest, 0)) + 0.04 * np.sin(x * 154 - y * 24)
        sky = (1 - edge) * sky + edge * shade[..., None] * colour
    grain = np.random.default_rng(cfg.SEED + 82).normal(0, 0.004, (px, px))
    return (np.clip(np.dstack([sky + grain[..., None], np.ones((px, px))]), 0, 1) * 255).astype(np.uint8)


@lru_cache(maxsize=2)
def cell_pixels(px: int) -> np.ndarray:
    """A drawn cell: nucleus in blue, fibres in green, small stores in red (illustrative)."""
    from scipy.ndimage import gaussian_filter

    rng = np.random.default_rng(cfg.SEED + 14)
    y, x = np.mgrid[-1:1:px * 1j, -1:1:px * 1j]
    a = np.arctan2(y, x)
    edge = 0.80 + 0.07 * np.sin(3 * a + 0.5) + 0.05 * np.sin(5 * a + 2)
    r = np.hypot(x, y)
    inside = np.clip((edge - r) * 14, 0, 1)
    green = np.zeros((px, px))
    for _ in range(95):
        th, bend = rng.uniform(0, 2 * np.pi), rng.normal(0, 0.5)
        s = np.linspace(0.16, 0.98, 500)
        ang = th + bend * (s - 0.16) + 0.06 * np.sin(9 * s + th * 5)
        reach = 0.80 + 0.07 * np.sin(3 * ang + 0.5) + 0.05 * np.sin(5 * ang + 2)
        cx, cy = s * reach * np.cos(ang), s * reach * np.sin(ang)
        i, j = ((cy + 1) / 2 * (px - 1)).astype(int), ((cx + 1) / 2 * (px - 1)).astype(int)
        green[i, j] += 1
    green = gaussian_filter(green, px / 260)
    green = np.clip(green / np.quantile(green, 0.985), 0, 1.3)
    red = np.zeros((px, px))
    for _ in range(150):
        th, q = rng.uniform(0, 2 * np.pi), rng.uniform(0.34, 0.86)
        red[int((q * 0.82 * np.sin(th) + 1) / 2 * (px - 1)), int((q * 0.82 * np.cos(th) + 1) / 2 * (px - 1))] += 1
    red = gaussian_filter(red, px / 95)
    red = np.clip(red / red.max() * 1.5, 0, 1)
    core = np.clip((0.27 - np.hypot(x + 0.04, (y - 0.02) * 1.15)) * 16, 0, 1) * (0.75 + 0.25 * np.sin(23 * x) * np.sin(19 * y + 1))
    g, rd_, b = _rgb(light(pm.GREEN.nm)), _rgb(light(pm.RED.nm)), _rgb(light(pm.BLUE.nm))
    img = green[..., None] * g * 0.85 * inside[..., None] * (1 - 0.8 * core[..., None]) + red[..., None] * rd_ * inside[..., None] + core[..., None] * b
    alpha = np.clip(img.max(axis=2) * 1.3 + 0.16 * inside, 0, 1)
    return (np.clip(np.dstack([img / np.maximum(alpha, 1e-3)[..., None], alpha]), 0, 1) * 255).astype(np.uint8)


def show_tv(scene: Scene, t: float) -> None:
    """A generic television with a projected picture on its front face."""
    tv = Stage(at=[-2.1, 0.4, 0], yaw=0.47, pitch=0.19, distance=35)
    tv.add_body(Block((0, 0, 0), (7.55, 4.32, 0.32), "#243240", edge="#7A8EA2"))
    for x in (-2.32, 2.32):
        upright = tv.add_body(Block((x, -2.27, 0), (0.18, 0.32, 0.19), "#566C83"))
        foot = tv.add_body(Block((x, -2.46, 0.12), (0.46, 0.13, 0.95), "#3C5269", edge="#6C8298"))
        upright.bias = foot.bias = -0.5
    status = tv.add_body(Ball((3.45, -2.06, 0.17), 0.03, cfg.CYAN, layers=6))
    status.bias = 0.25
    show(scene, tv, 0.9)
    scene.play(*tv.turn(yaw=0.18, pitch=0.085), run_time=2.2)
    art = ImageMobject(screen_pixels(picture_px(520)))
    art.points = tv.project(np.array([[-3.61, 2.01, 0.18], [3.61, 2.01, 0.18],
                                      [-3.61, -2.01, 0.18], [3.61, -2.01, 0.18]]))[0]
    name = VGroup(txt("QLED TV", cfg.FONT["title"], cfg.WHITE),
                  txt("quantum-dot LCD", cfg.FONT["label"], cfg.CYAN)).arrange(DOWN, buff=0.23).move_to([4.75, 0.85, 0])
    scene.play(FadeIn(art), FadeIn(name, shift=UP * 0.12), run_time=0.9)
    cue(scene, t, beat_time(scene, 4) + 6.0)
    caption = txt("start with blue light", cfg.FONT["body"], light(pm.BLUE.nm)).move_to([4.75, -1.05, 0])
    scene.play(FadeIn(caption), run_time=0.6)


def show_light_path(scene: Scene, clock: Clock, t: float) -> None:
    """Separate the backlight, dot film and LCD to show where each colour comes from."""
    stage = Stage(at=[0, 0.26, 0], zoom=1.07, yaw=-0.69, pitch=0.25, distance=28)
    led_x, film_x, lcd_x = -4.65, 0.0, 4.65
    blue, red, green = (light(d.nm) for d in (pm.BLUE, pm.RED, pm.GREEN))
    stage.add_body(Block((led_x, 0, 0), (0.24, 2.7, 2.55), "#304961", edge="#5981AA"))
    stage.add_body(Block((film_x, 0, 0), (0.075, 2.7, 2.55), "#78ACC5", edge=cfg.ICE_BLUE, opacity=0.24))
    stage.add_body(Block((lcd_x, 0, 0), (0.30, 2.7, 2.55), "#273A4B", edge="#658498"))

    yz = np.array([(y, z) for y in np.linspace(-1.0, 1.0, 5) for z in np.linspace(-0.96, 0.96, 5)])
    led_spots = np.column_stack([np.full(len(yz), led_x + 0.14), yz])
    diodes = stage.add_body(Atoms(led_spots, "#496EA7", 0.092))
    diodes.bias = 0.2
    lit = stage.add_body(GlowDots(lambda: led_spots, blue, radius=0.083, bias=0.25))
    dots_yz = np.array([(y, z) for y in np.linspace(-1.11, 1.11, 7) for z in np.linspace(-1.05, 1.05, 6)])
    for k, colour in enumerate((green, red)):
        positions = dots_yz[k::2]
        grains = stage.add_body(Atoms(np.column_stack([np.full(len(positions), 0.055), positions]), colour, 0.073))
        grains.bias = 0.12

    colours = (red, green, blue)
    filters = []
    for k, z in enumerate(np.linspace(-1.04, 1.04, 9)):
        face = np.array([[lcd_x + 0.157, -1.12, z - 0.108], [lcd_x + 0.157, -1.12, z + 0.108],
                         [lcd_x + 0.157, 1.12, z + 0.108], [lcd_x + 0.157, 1.12, z - 0.108]])
        colour_filter = stage.add_body(LiveFace(face, colours[k % 3], 0.78, 0.78))
        colour_filter.bias = 0.2
        filters.append(colour_filter)

    lanes = np.array([[0.80, 0.22], [0.0, 0.03], [-0.80, -0.18]])

    def travel(lo: float, hi: float, spots: np.ndarray, delay: float = 0.0) -> np.ndarray:
        phase = (0.88 * clock() + np.arange(2) * 0.5 + delay) % 1.0
        xs = np.tile(lo + (hi - lo) * phase, len(spots))
        return np.column_stack([xs, np.repeat(spots, len(phase), axis=0)])

    incoming = stage.add_body(Packets(lambda: travel(led_x + 0.78, film_x, lanes), RIGHT, blue,
                                      length=0.62, amp=0.10, width=4.2))
    outgoing = [
        stage.add_body(Packets(lambda k=k: travel(film_x + 0.62, lcd_x - 0.13, lanes[k:k+1], delay=0.12*k),
                               RIGHT, colour, length=0.56, amp=0.12, width=4.6))
        for k, colour in enumerate(colours)
    ]
    hidden(lit, incoming, *outgoing, *filters)
    show(scene, stage, 0.9)
    labels = VGroup(*[txt(text, cfg.FONT["label"], cfg.WHITE).move_to([x, 2.92, 0])
                      for text, x in (("Blue backlight", -4.4), ("Quantum-dot film", 0),
                                      ("LCD and filters", 4.4))])
    scene.play(LaggedStart(*[FadeIn(label, shift=UP * 0.08) for label in labels], lag_ratio=0.27), run_time=0.9)
    cue(scene, t, beat_time(scene, 5) + 2.6)
    scene.play(stage.fade(lit, 1.0), stage.fade(incoming, 1.0), run_time=0.85)
    cue(scene, t, beat_time(scene, 5) + 5.15)
    scene.play(*stage_fade(stage, outgoing, 1.0), run_time=0.9)
    reading = VGroup(txt("red and green from the dots", cfg.FONT["body"], cfg.WHITE),
                     txt("some blue passes through", cfg.FONT["small"], blue)).arrange(DOWN, buff=0.11).move_to([-0.65, -2.83, 0])
    cue(scene, t, beat_time(scene, 5) + 7.5)
    scene.play(FadeIn(reading), run_time=0.7)
    cue(scene, t, beat_time(scene, 5) + 12.35)
    scene.play(*stage_fade(stage, filters, 1.0), FadeOut(reading), run_time=0.8)
    pixel = txt("three colour channels per pixel", cfg.FONT["body"], cfg.WHITE).move_to([-0.65, -2.88, 0])
    cue(scene, t, beat_time(scene, 5) + 14.35)
    scene.play(FadeIn(pixel), run_time=0.7)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "14")
    clock = Clock(scene)
    u, shine, heat = Knob(0.0), Knob(0.0), Knob(0.0)
    size = lambda: pm.GROWTH.size(u())
    hue = lambda: light(pm.dot_wavelength(size()))

    # --- 0. a hot flask ------------------------------------------------------------------------------------------
    pot = ghost(scene, lambda: flask(hue(), shine(), clock(), heat()))
    scene.play(pot.fade_to(1.0), run_time=0.8)
    cue(scene, t, 4.6)
    time_ = txt("time", cfg.FONT["title"], cfg.GOLD).move_to([LX, 3.55, 0])
    scene.play(FadeIn(time_), run_time=0.5)
    cue(scene, t, 6.2)
    scene.play(heat.to(pot, 1.0), run_time=1.0)
    ring = lens()
    cone = VGroup(*[Line([FX + 0.35, FY - 0.3 + 0.14 * d, 0], [LX + LR * np.cos(np.pi / 2 * (1 + 0.62)) , LY + d * LR * np.sin(np.pi / 2 * (1 + 0.62)), 0], stroke_color=cfg.CYAN, stroke_width=3, stroke_opacity=0.5) for d in (-1, 1)])
    drift = ghost(scene, lambda: dots(feed(size(), clock()), cfg.CADMIUM, 0.055, 0.85 * min(1.0, 2 * heat())))
    scene.play(FadeIn(ring), FadeIn(cone), run_time=0.5)
    gem = picture(scene, lambda px: crystal_pixels(size(), mu.view_rotation(0.35 * clock(), 0.35), px, 4.3, glow=hue(), shine=0.25 + 0.65 * shine()), 2 * 4.3 * 0.60, [LX, LY, 0], px=420)
    scene.play(gem.fade_to(1.0), drift.fade_to(1.0), run_time=0.8)
    play_in(scene, t, 1, shine.to(pot, 1.0), run_time=1.6)

    # --- 1. watch the glow ---------------------------------------------------------------------------------------
    beat(scene, t, 1)
    grow = lambda d: next(v for v in np.linspace(0, 1, 2001) if pm.GROWTH.size(v) >= d.size - 1e-9)
    strip = VGroup(*[RoundedRectangle(width=1.05, height=0.34, corner_radius=0.1, stroke_width=0, fill_color=light(d.nm), fill_opacity=1).move_to([LX + 1.2 * (k - 2), -2.75, 0]) for k, d in enumerate(pm.DOTS)])
    small = note("sped up, illustrative", [FX, -3.4, 0])
    scene.play(FadeIn(strip[0]), FadeIn(small), run_time=0.6)
    for k, at in ((1, 2.6), (2, 4.2), (3, 5.5), (4, 7.2)):
        cue(scene, t, beat_time(scene, 1) + at)
        run = (1.35, 1.1, 1.3, 2.4)[k - 1]
        play_in(scene, t, 2, u.to(pot, grow(pm.DOTS[k]) if k < 4 else 1.0, rate_func=smooth), FadeIn(strip[k], rate_func=late(0.5)), run_time=run)

    # --- 2. stop at the right moment -----------------------------------------------------------------------------
    beat(scene, t, 2)
    others = [FadeOut(strip[k]) for k in (0, 2, 3, 4)]
    scene.play(pot.fade_to(0.0), gem.fade_to(0.0), drift.fade_to(0.0), FadeOut(small), FadeOut(time_), *others, run_time=0.5)
    u.value = grow(pm.GREEN) - 0.06
    scene.play(pot.fade_to(1.0), gem.fade_to(1.0), drift.fade_to(1.0), run_time=0.5)
    cool = txt("cool it down", cfg.FONT["section"], COLD).move_to([LX, 3.55, 0])
    scene.play(heat.to(pot, 0.0), u.to(pot, grow(pm.GREEN)), FadeIn(cool), drift.fade_to(0.25), run_time=1.5)
    cue(scene, t, beat_time(scene, 2) + 5.6)
    keep = glow_frame(strip[1], cfg.WHITE, buff=0.12)
    locked = txt("locked in", cfg.FONT["body"], light(pm.GREEN.nm)).move_to([LX + 1.0, -2.75, 0])
    scene.play(FadeIn(keep), FadeIn(locked), run_time=0.6)

    # --- 3. three names ------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, clock.motor, run_time=0.5)
    medal = VGroup(Circle(radius=0.78, stroke_color=cfg.GOLD, stroke_width=26, stroke_opacity=0.16), Circle(radius=0.78, stroke_color="#FFF0B8", stroke_width=5, fill_color="#C9972B", fill_opacity=1),
                   Circle(radius=0.62, stroke_color="#FFE79A", stroke_width=3, fill_opacity=0), txt("2023", 40, "#3C2A05")).move_to([0, 2.75, 0])
    people = (("Moungi Bawendi", "dots of exact size", pm.RED, -4.75), ("Louis Brus", "dots in a liquid", pm.GREEN, 0.0), ("Alexei Ekimov", "dots in glass", pm.BLUE, 4.75))
    trio = [picture(scene, lambda px, d=d: crystal_pixels(d.size, mu.view_rotation(0.35 * clock() + d.nm, 0.35), px, 4.3, glow=light(d.nm), shine=0.8), 4.0, [x, 0.25, 0], px=260) for _, _, d, x in people]
    scene.play(LaggedStart(*[g.fade_to(1.0) for g in trio], lag_ratio=0.3), run_time=1.4)
    for k, (name, what, d, x) in enumerate(people):
        label = VGroup(txt(name, cfg.FONT["body"], cfg.WHITE), txt(what, cfg.FONT["small"], light(d.nm))).arrange(DOWN, buff=0.18).move_to([x, -2.35, 0])
        cue(scene, t, beat_time(scene, 3) + (3.2, 4.3, 5.3)[k])
        scene.play(FadeIn(label), run_time=0.6)
    prize = txt("Nobel Prize in Chemistry", cfg.FONT["body"], cfg.GOLD).next_to(medal, RIGHT, buff=0.4)
    VGroup(medal, prize).move_to([0, 2.95, 0])
    cue(scene, t, beat_time(scene, 3) + 6.6)
    scene.play(FadeIn(medal, scale=0.8), FadeIn(prize), run_time=0.7)

    # --- 4. the television ---------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, clock.motor, run_time=0.5)
    show_tv(scene, t)

    # --- 5. the path through a QLED LCD ---------------------------------------------
    beat(scene, t, 5)
    clear(scene, clock.motor, run_time=0.5)
    show_light_path(scene, clock, t)

    # --- 6. another application ----------------------------------------------------
    beat(scene, t, 6)
    clear(scene, clock.motor, run_time=0.5)
    zoom_ = Knob(7.6)
    cell = picture(scene, cell_pixels, lambda: zoom_(), [0, 0.35, 0], px=620)
    drawn = note("a drawn cell, lit by dots", [5.2, -3.2, 0])
    scene.play(cell.fade_to(1.0), FadeIn(drawn), run_time=0.8)
    finish(scene, t, fill=lambda left_: [zoom_.to(cell, 8.6, rate_func=linear)])
