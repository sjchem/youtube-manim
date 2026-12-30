"""Scene 16 — Wave or particle? A stream of photons melts into a smooth wave and
back. Then the 1986 test: a half-silvered mirror and two detectors. A wave would
split and set off both; twelve single photons go one way or the other, and never
both. Then two slits: each photon spreads as a wave, lands as one dot, and 2,600
dots draw the stripes. Light travels like a wave and arrives like a particle.
"""

from manim_scenes.photo_props import *
from manim_scenes.scene_10_lumps import lumps

SP, SL = pm.SPLITTER, pm.SLITS
VIOLET = rgb_hex(pm.VIOLET.nm)
ARM = 3.9                      # from the mirror to each detector


class Scene16WaveOrParticle(Scene):
    def construct(self) -> None:
        play_scene(self)


class Table:
    """The mirror table: lamp on the left, mirror in the middle, one detector straight on, one to the back."""

    AHEAD, BACK_ = np.array([ARM, 0, 0]), np.array([0, 0, -ARM])
    LAMP = np.array([-4.4, 0, 0])

    def __init__(self) -> None:
        self.stage = s = Stage(at=[-1.35, -0.55, 0], zoom=1.12, yaw=-0.16, pitch=0.62, distance=24)
        base = s.add_body(Block((0, -0.95, -1.65), (10.3, 0.22, 6.0), "#22394B", edge="#476279"))
        base.bias = BACK
        for at, size in ((self.LAMP, 0.72), (ORIGIN, 0.86), (self.AHEAD, 0.84), (self.BACK_, 0.84)):
            x, _, z = at
            s.add_body(Block((x, -0.72, z), (size, 0.24, size), "#4A6073"))
        s.add_body(Drum(self.LAMP, 0.32, 0.45, cfg.STEEL, axis=RIGHT, stripe=cfg.STEEL))
        s.add_body(Drum(self.LAMP + RIGHT * 0.47, 0.23, 0.025, cfg.ICE_BLUE, axis=RIGHT))
        s.add_body(Block((0, 0, 0), (2.3, 1.3, 0.07), cfg.ICE_BLUE, heading=np.pi / 4, opacity=0.45, edge=cfg.ICE_BLUE))
        s.add_body(Drum(self.AHEAD + [0.3, 0, 0], 0.55, 0.3, cfg.CURRENT, axis=(1, 0, 0), stripe=cfg.CURRENT))
        s.add_body(Drum(self.BACK_ + [0, 0, -0.3], 0.55, 0.3, cfg.CURRENT, axis=(0, 0, 1), stripe=cfg.CURRENT))
        for way in (self.LAMP, self.AHEAD, self.BACK_):
            s.add_body(Segment(way * 0.93, way * 0.08, cfg.MUTED, width=2.0, opacity=0.35))
        self.u = Knob(0.0)          # 0 lamp, 1 mirror, 2 detector
        self.through = True
        self.wave = Knob(0.0)
        x, z = (1, 0, 0), (0, 0, -1)
        gone = np.zeros((0, 3))
        s.add_body(Packets(lambda: self.head(None)[None] if 0 < self.u() <= 1 and self.wave() < 0.5 else gone, x, VIOLET, length=0.85, amp=0.17, width=5))
        s.add_body(Packets(lambda: self.head(True)[None] if 1 < self.u() < 2 and self.through and self.wave() < 0.5 else gone, x, VIOLET, length=0.85, amp=0.17, width=5))
        s.add_body(Packets(lambda: self.head(False)[None] if 1 < self.u() < 2 and not self.through and self.wave() < 0.5 else gone, z, VIOLET, length=0.85, amp=0.17, width=5))
        s.add_body(Packets(lambda: self.head(None)[None] if 0 < self.u() <= 1 and self.wave() > 0.5 else gone, x, cfg.WAVE, length=1.5, amp=0.30, waves=4, width=5))
        for ahead, d in ((True, x), (False, z)):
            s.add_body(Packets(lambda ahead=ahead: self.head(ahead)[None] if 1 < self.u() < 2 and self.wave() > 0.5 else gone, d, cfg.WAVE, length=1.5, amp=0.17, waves=4, width=5))

    def head(self, ahead: bool | None) -> np.ndarray:
        u = self.u()
        if ahead is None:
            return self.LAMP * (1 - u)
        return (self.AHEAD if ahead else self.BACK_) * (u - 1)

    def flash(self, strength: Callable[[bool], float]) -> Callable[[], VGroup]:
        """Halos on the detectors, as bright as ``strength(ahead)``."""
        def build() -> VGroup:
            out = VGroup()
            for ahead, at in ((True, self.AHEAD), (False, self.BACK_)):
                k = strength(ahead)
                if k > 0.02:
                    p = self.stage.screen_point(at)
                    out.add(*[Circle(radius=0.45 + 0.28 * j, stroke_width=0, fill_color=cfg.GOLD, fill_opacity=0.20 * k).move_to(p) for j in range(4)])
            return out
        return build


def ripples(t: float, slits, x0: float, reach: float, strength: float, project=None) -> VGroup:
    """Rose arcs spreading from both slits, to the right."""
    out = VGroup()
    gap = 0.42
    a = np.linspace(-1.25, 1.25, 40)
    for y in slits:
        for k in range(int(reach / gap) + 1):
            r = (k + (t * 1.6) % 1.0) * gap
            if not 0.08 < r < reach:
                continue
            pts = np.column_stack([x0 + r * np.cos(a), y + r * np.sin(a), 0 * a])
            pts = pts[(np.abs(pts[:, 1] - 0.15) < 2.6)]
            if len(pts) > 2:
                out.add(polyline(project(pts) if project else pts, cfg.WAVE, 3.2, strength * 0.75 * (1 - r / reach) ** 0.7))
    return out


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "16", "Wave or particle?")
    clock = Clock(scene)

    # --- 0. careful -------------------------------------------------------------------------------------------------------------
    mix = Knob(1.0)
    ray = ghost(scene, lambda: lumps(clock(), mix(), 0.6).shift(LEFT * 2.55))
    scene.play(ray.fade_to(1.0), run_time=0.6)
    ask = txt("just a stream of particles?", cfg.FONT["section"], cfg.WHITE).move_to([0, -1.3, 0])
    scene.play(FadeIn(ask), run_time=0.6)
    cue(scene, t, 4.2)
    no = txt("this effect alone does not prove it", cfg.FONT["body"], cfg.GOLD).move_to([0, -2.4, 0])
    scene.play(FadeIn(no), mix.to(ray, 0.0), run_time=1.6)
    play_in(scene, t, 1, mix.to(ray, 1.0), run_time=1.6)

    # --- 1. a half-silvered mirror ---------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, clock.motor, run_time=0.5)
    table = Table()
    stage = table.stage
    u = table.u
    click = lambda ahead: float(np.clip((u() - 1.88) / 0.08, 0, 1) * np.clip((2.35 - u()) / 0.30, 0, 1)) * (1.0 if table.wave() > 0.5 or ahead == table.through else 0.0)
    flash = ghost(scene, table.flash(click))
    show(scene, stage, 0.8, flash.fade_to(1.0))
    year = txt(str(rd.SPLITTER_YEAR), cfg.FONT["title"], cfg.GOLD).move_to([5.6, 3.1, 0])
    scene.play(FadeIn(year), run_time=0.5)
    half = txt("half-silvered mirror", cfg.FONT["small"], cfg.ICE_BLUE).move_to([-1.55, -2.96, 0])
    cue(scene, t, beat_time(scene, 1) + 4.8)
    scene.play(FadeIn(half), run_time=0.5)
    eyes = VGroup(txt("detector", cfg.FONT["small"], cfg.CURRENT).move_to(stage.screen_point(table.AHEAD + [0.3, 0, 0]) + DOWN * 1.05),
                  txt("detector", cfg.FONT["small"], cfg.CURRENT).move_to(stage.screen_point(table.BACK_) + LEFT * 1.75))
    cue(scene, t, beat_time(scene, 1) + 7.2)
    scene.play(FadeIn(eyes), run_time=0.5)
    table.wave.value = 1.0
    wave_word = txt("a wave: both click", cfg.FONT["body"], cfg.WAVE).move_to([5.0, 1.2, 0])
    cue(scene, t, beat_time(scene, 1) + 10.0)
    scene.play(u.to(stage, 2.0, rate_func=linear), run_time=2.0)
    scene.play(FadeIn(wave_word), u.to(stage, 2.4, rate_func=linear), run_time=0.6)
    u.value = 0.0
    play_in(scene, t, 2, u.to(stage, 2.4, rate_func=linear), run_time=2.0)

    # --- 2. one photon, one click --------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    u.value, table.wave.value = 0.0, 0.0
    scene.play(FadeOut(wave_word), FadeOut(year), FadeOut(half), run_time=0.35)
    counts = {"passed": 0, "reflected": 0}

    def tally() -> VGroup:
        rows = VGroup(*[VGroup(txt(name, cfg.FONT["body"], color), txt(str(n), cfg.FONT["section"], color)).arrange(RIGHT, buff=0.35)
                        for name, n, color in (("straight on:", counts["passed"], cfg.WHITE), ("reflected:", counts["reflected"], cfg.WHITE), ("both:", 0, cfg.GOLD))])
        rows.arrange(DOWN, buff=0.32, aligned_edge=RIGHT).move_to([5.5, 2.05, 0], aligned_edge=ORIGIN)
        return rows
    board = tally()
    scene.play(FadeIn(board), run_time=0.3)
    each = (time_left(scene, t, 3) - 1.5) / SP.count
    for ahead in SP.through:
        table.through, u.value = ahead, 0.0
        scene.play(u.to(stage, 1.93, rate_func=linear), run_time=each * 0.72)
        counts["passed" if ahead else "reflected"] += 1
        scene.remove(board)
        board = tally()
        scene.add(board)
        scene.play(u.to(stage, 2.35, rate_func=linear), run_time=each * 0.28)
    u.value = 0.0
    whole = result_label("a photon does not split", cfg.GOLD, cfg.FONT["body"]).move_to([-1.2, -3.35, 0])
    play_in(scene, t, 3, FadeIn(whole), run_time=0.6)

    # --- 3. two slits ------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, clock.motor, run_time=0.45)
    mid, tall = 0.15, 2.45               # centre and half height of the screen
    x_src, x_wall, x_scr = -3.05, -1.5, 2.85
    slits = (mid + 0.5, mid - 0.5)
    pieces = [(mid + 0.68, mid + tall), (mid - 0.32, mid + 0.32), (mid - tall, mid - 0.68)]
    optical = Stage(at=[-3.98, 0, 0], zoom=1.03, yaw=-0.30, pitch=0.29, distance=22)
    base = optical.add_body(Block((0.05, mid - tall - 0.12, 0), (7.5, 0.24, 2.45), "#243D51", edge="#436073"))
    base.bias = BACK
    optical.add_body(Block((x_src - 0.39, mid - tall + 0.12, 0), (0.74, 0.24, 0.76), "#4A6073"))
    optical.add_body(Drum((x_src - 0.39, mid - tall / 2, 0), 0.115, tall / 2 - 0.16, "#4A6073", axis=UP))
    for low, high in pieces:
        optical.add_body(Block((x_wall, (low + high) / 2, 0), (0.18, high - low, 1.9), "#547289", edge=cfg.STEEL))
    optical.add_body(Block((x_scr + 0.07, mid, 0), (0.14, 2 * tall, 2.2), "#26495E", edge="#93C6DB"))
    optical.add_body(Segment((x_scr, mid - tall, 0), (x_scr, mid + tall, 0), cfg.ICE_BLUE, width=3))
    optical.add_body(Drum((x_src - 0.39, mid, 0), 0.29, 0.37, cfg.STEEL, axis=RIGHT))
    optical.add_body(Drum((x_src, mid, 0), 0.21, 0.035, cfg.UV, axis=RIGHT))
    face = Rectangle(width=6.6, height=2 * tall, stroke_color=cfg.WHITE, stroke_width=3, fill_color="#020B16", fill_opacity=1).move_to([4.0, mid, 0])
    slit_at = optical.screen_point((x_wall, mid + tall, 0))
    marks = VGroup(txt("two slits", cfg.FONT["small"], cfg.MUTED).move_to([slit_at[0], 3.30, 0]),
                   txt("screen, seen from the front", cfg.FONT["small"], cfg.MUTED).move_to([4.0, 3.30, 0]))

    def project(pts):
        return optical.project(pts)[0]

    show(scene, optical, 0.6, FadeIn(face), FadeIn(marks))
    spots = np.column_stack([4.0 + 3.2 * SL.dots[:, 1], mid + 0.96 * tall * SL.dots[:, 0], np.zeros(SL.count)])
    shots, landed, spread, new = Knob(0.0), Knob(0.0), Knob(0.0), Knob(0.0)

    def flight() -> VGroup:
        """One photon at a time: a packet up to the wall, a spreading wave behind it, one dot."""
        v = shots() % 1.0
        out = VGroup()
        if 0 < v < 0.40:
            s = np.linspace(0, 1, 60)
            head = x_src + 0.2 + (x_wall - x_src - 0.3) * v / 0.40
            pts = np.column_stack([head - 0.7 * s, mid + 0.2 * np.sin(np.pi * s) * np.sin(6 * np.pi * s), 0 * s])
            out.add(polyline(project(pts), cfg.UV, 5))
        if v >= 0.40 or spread() > 0:
            grow = 1.0 if spread() > 0 else (v - 0.40) / 0.60
            out.add(ripples(clock() if spread() > 0 else 2.2 * v, slits, x_wall + 0.1, 0.1 + (x_scr - x_wall - 0.25) * grow, 0.9, project))
        return out

    def pattern() -> VGroup:
        n = int(landed())
        out = VGroup(dots(spots[:n], cfg.UV, 0.028 if n > 60 else 0.05, 0.95))
        if 0 < n <= 8 and new() > 0.02:
            out.add(dots(spots[n - 1:n], cfg.UV, 0.30, 0.35 * new()), dots(project(np.array([[x_scr, spots[n - 1, 1], 1.02 * SL.dots[n - 1, 1]]])), cfg.UV, 0.16, new()))
        return out
    wave, screen = ghost(scene, flight, pattern)
    wave.alpha = screen.alpha = 1.0
    for k in range(4):
        shots.value = 0.0
        scene.play(shots.to(wave, 0.999, rate_func=linear), run_time=0.85)
        landed.value, new.value, shots.value = k + 1.0, 1.0, 0.0
        scene.play(new.to(screen, 0.0), run_time=0.35)
    one = txt("one photon: one dot", cfg.FONT["body"], cfg.UV).move_to([4.0, -3.15, 0])
    scene.play(FadeIn(one), run_time=0.4)
    spread.value = 1.0
    many = time_left(scene, t, 4) - 2.0
    stripes = txt("many photons: stripes", cfg.FONT["body"], cfg.WAVE).move_to([4.0, -3.15, 0])
    scene.play(landed.to(screen, SL.count, rate_func=lambda a: a ** 2.6), FadeOut(one, rate_func=early(0.2)), run_time=many)
    scene.play(FadeIn(stripes), run_time=0.6)

    # --- 4. both ----------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(stripes), FadeOut(marks), run_time=0.35)
    left = txt("travels: like a wave", cfg.FONT["body"], cfg.WAVE).move_to([-4.1, -3.15, 0])
    right = txt("arrives: like a particle", cfg.FONT["body"], cfg.UV).move_to([4.0, -3.15, 0])
    scene.play(FadeIn(left), run_time=0.6)
    cue(scene, t, beat_time(scene, 4) + 2.1)
    scene.play(FadeIn(right), run_time=0.6)
    name = result_label("wave–particle duality", cfg.GOLD, cfg.FONT["section"]).move_to([0, 3.45, 0])
    cue(scene, t, beat_time(scene, 4) + 4.2)
    scene.play(FadeIn(name, shift=DOWN * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda s: [name.animate(rate_func=there_and_back).scale(1.06)])
