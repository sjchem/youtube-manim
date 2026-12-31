"""Scene 05 — What a wave would do. Waves of a 3D sea roll up a beach and wash over
every pebble; each one glows a little, all alike. Then the metal as a wave would
treat it: one column of energy for each of 81 atoms, all rising together toward a
coral sheet, the price of leaving. Bright light fills them fast. Under light a
hundred times fainter than a full Moon they creep, while a ring counts the months:
about half a year. Three promises of the wave arrive as cards.
"""

from manim_scenes.moon_props import *

CARD_X = 4.2


class Scene05Wave(Scene):
    def construct(self) -> None:
        play_scene(self)


class Shore:
    """A 3D sea rolling up a beach of pebbles. ``storm`` (0..1) raises the waves; ``hops`` pebbles
    are thrown up, more of them in a storm, but always equally gently."""

    BEND = 0.25

    def __init__(self, clock: Clock, *, at=(0, -0.75, 0), zoom: float = 1.25, yaw: float = 0.30, pitch: float = 0.44, hops: int = 0) -> None:
        self.clock, self.storm, self.thrown = clock, Knob(0.0), Knob(0.0)
        self.stage = s = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=17)
        self.X, self.Z = np.meshgrid(np.linspace(-9.5, 9.5, 42), np.linspace(-11.0, 4.6, 50))
        s.add_body(Mesh(self.water, "#1F5F92", heat=self.foam, hot="#ACD9F0", bins=6, width=1.6, opacity=0.82)).bias = BACK
        rng = np.random.default_rng(cfg.SEED + 50)
        spots: list[np.ndarray] = []
        for c in np.column_stack([rng.uniform(-7.0, 7.0, 900), rng.uniform(1.0, 4.6, 900)]):
            if all(np.hypot(*(c - q)) > 0.71 for q in spots) and len(spots) < 60:
                spots.append(c)
        self.spots = np.array(spots)
        self.rest = np.column_stack([self.spots[:, 0], self.sand(self.spots[:, 0], self.spots[:, 1]) + 0.10, self.spots[:, 1]])
        self.stones = s.add_body(Atoms(self.rest, "#8C9AA8", 0.21, light=lambda: (cfg.WAVE, 0.55 * self.wet(), (0, 0, 2), 40.0)))
        if hops:
            self.order = rng.permutation(len(self.rest))
            self.phase, self.high = rng.uniform(0, 1, len(self.rest)), 0.75 + 0.25 * rng.uniform(0, 1, len(self.rest))
            self.hops, place = hops, self.stones.place

            def placed(stage, R, visibility):
                self.stones.points = self.flying()
                place(stage, R, visibility)
            self.stones.place = placed

    @staticmethod
    def sand(x, z) -> np.ndarray:
        return -0.42 + 0.30 * (np.asarray(z) - 0.6) + 0.03 * np.sin(1.7 * np.asarray(x))

    def wet(self) -> float:
        """How far the last wave has run up the sand, 0..1: the same for every pebble."""
        return float(np.clip(0.5 + 0.5 * np.sin(1.78 - 1.9 * self.clock()), 0, 1))

    def water(self) -> np.ndarray:
        t, X, Z, k = self.clock(), self.X, self.Z, 1 + 1.5 * self.storm()
        deep = np.clip((1.6 - Z) / 5.0, 0.12, 1.0)
        bend = self.BEND * np.sin(0.45 * X + 0.3)
        y = k * deep * (0.46 * np.sin(1.55 * (Z + bend) - 1.9 * t) + 0.12 * np.sin(2.9 * Z + 1.1 * X - 2.6 * t))
        y = y + self.storm() * deep * 0.25 * np.sin(1.3 * X - 0.8 * Z - 3.1 * t)
        y = y + 0.16 * np.sin(1.78 - 1.9 * t) * np.clip((Z + 1) / 3, 0, 1)
        return np.stack([X, np.maximum(y, self.sand(X, Z) + 0.01), Z], axis=-1)

    def foam(self) -> np.ndarray:
        g = self.water()[..., 1]
        return np.where(g <= self.sand(self.X, self.Z) + 0.02, 0.0, np.clip(0.30 + 1.1 * g / (1 + self.storm()), 0, 1))

    def flying(self) -> np.ndarray:
        """Pebbles in the air: ``thrown`` of them, every hop the same modest height."""
        s = (self.clock() / 1.7 + self.phase) % 1.0 / 0.8
        up = np.where((self.order < self.thrown()) & (s < 1), 1.05 * self.high * 4 * s * (1 - s), 0.0)
        return self.rest + np.column_stack([0 * up, up, 0 * up])


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "05")
    clock = Clock(scene)

    # --- 0. the sea and its pebbles ---------------------------------------------------------------------------------------------
    shore = Shore(clock).stage
    show(scene, shore, 1.0)
    scene.play(*shore.turn(yaw=0.10, pitch=0.36), run_time=7.0, rate_func=smooth)
    equal = chip("every pebble gets a small, equal share", cfg.WAVE).move_to([0, 3.4, 0])
    cue(scene, t, 12.2)
    scene.play(FadeIn(equal), *shore.turn(yaw=0.04), run_time=0.7)
    play_in(scene, t, 1, shore.zoom_to(1.38), *shore.turn(yaw=-0.10), run_time=4.6)

    # --- 1. the metal, as a wave would treat it ---------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, clock.motor, run_time=0.6)
    share, nm, sheet = Knob(0.0), Knob(pm.VIOLET.nm), Knob(0.0)
    tint = lambda: rgb_hex(nm())
    stage = Stage(at=[-2.3, -1.9, 0], zoom=1.38, yaw=0.85, pitch=0.40, distance=22, sway=0.06)
    field = stage.add_body(EnergyField(lambda: pm.FIELD.wave(share()), pm.CAESIUM.phi, tint, sheet=sheet))
    half = pm.FIELD.n / 2 * field.step
    waves = stage.add_body(WaveSheet(clock, tint, half, top=3.7, floor=lambda: 0.05 + share() * pm.CAESIUM.phi * field.unit_y))
    hidden(waves)
    share.value = 0.04
    show(scene, stage, 0.8)
    scene.play(share.to(stage, 0.22), *stage.turn(yaw=0.55, pitch=0.36), run_time=4.4)
    each = chip("one column = one atom's energy", mu.mix(tint(), cfg.WHITE, 0.35)).move_to([4.2, 1.4, 0])
    scene.play(FadeIn(each), run_time=0.5)
    cue(scene, t, beat_time(scene, 1) + 7.6)
    price = chip("the price of leaving", cfg.PRICE).move_to([4.8, 1.4, 0])
    scene.play(FadeOut(each), run_time=0.3)
    scene.play(sheet.to(stage, 0.24), FadeIn(price), run_time=0.8)
    cue(scene, t, beat_time(scene, 1) + 11.4)
    scene.play(stage.fade(waves, 1.0), run_time=0.7)
    play_in(scene, t, 2, share.to(stage, 0.62, rate_func=linear), *stage.turn(yaw=0.42), run_time=4.8)

    # --- 2. bright, then very faint ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    out = Knob(0.0)
    lean_rng = np.random.default_rng(cfg.SEED + 2)
    lean = np.column_stack([lean_rng.uniform(-0.25, 0.25, 81), np.ones(81), lean_rng.uniform(-0.25, 0.25, 81)])
    tops = np.array([field.top(i, j, pm.CAESIUM.phi) for i in range(9) for j in range(9)])
    burst = stage.add_body(GlowDots(lambda: tops + lean * 4.4 * out(), radius=0.07))
    hidden(burst)
    scene.play(share.to(stage, 1.0, rate_func=rush_into), clock.to(3.4), FadeOut(price), run_time=1.3)
    burst.presence = 1.0
    scene.play(out.to(stage, 1.0, rate_func=linear), share.to(stage, 0.0, rate_func=early(0.3)), stage.fade(burst, 0.0, rate_func=late(0.3)), run_time=1.1)
    scene.play(clock.to(0.4), stage.fade(waves, 0.35), stage.glide([-3.4, -1.9, 0]), stage.zoom_to(1.28), run_time=1.3)
    moon = _full_moon([4.3, 1.9, 0], 0.85)
    dim = txt("100× fainter than this", cfg.FONT["small"], cfg.WHITE).move_to([4.3, 0.55, 0])
    cue(scene, t, beat_time(scene, 2) + 5.0)
    scene.play(FadeIn(moon), run_time=0.6)
    scene.play(FadeIn(dim), share.to(stage, 0.03, rate_func=linear), run_time=0.6)
    turn = Knob(0.0)
    ring = ghost(scene, waiting_ring([4.3, -0.05, 0], 1.55, turn))
    cue(scene, t, beat_time(scene, 3) - 2.5)
    scene.play(FadeOut(moon), FadeOut(dim), run_time=0.35)
    spinning = time_left(scene, t, 4) - 1.7
    scene.play(ring.fade_to(1.0, rate_func=early(0.15)), turn.to(ring, 1.0, rate_func=linear), share.to(stage, 1.0, rate_func=linear), run_time=spinning)
    half_year = result_label("about half a year", cfg.WAVE).move_to([4.3, -2.75, 0])
    play_in(scene, t, 4, FadeIn(half_year, scale=1.15), run_time=0.6)

    # --- 3. three promises -----------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(ring.fade_to(0.0), FadeOut(half_year), share.to(stage, 0.10), stage.fade(waves, 1.0), clock.to(1.0), run_time=0.7)
    cards = [promise(k + 1, text, width=6.6).move_to([CARD_X, 1.75 - 1.45 * k, 0]) for k, text in enumerate(PROMISES)]
    cue(scene, t, beat_time(scene, 4) + 2.0)
    scene.play(FadeIn(cards[0], shift=LEFT * 0.25), share.to(stage, 0.85, rate_func=there_and_back), clock.to(2.6), run_time=1.6)
    cue(scene, t, beat_time(scene, 4) + 4.3)
    scene.play(FadeIn(cards[1], shift=LEFT * 0.25, rate_func=early(0.35)), nm.to(stage, 640), clock.to(1.0), share.to(stage, 0.45), run_time=2.0)
    cue(scene, t, beat_time(scene, 4) + 7.1)
    scene.play(FadeIn(cards[2], shift=LEFT * 0.25, rate_func=early(0.35)), nm.to(stage, pm.VIOLET.nm), clock.to(0.35), stage.fade(waves, 0.4), share.to(stage, 0.06), run_time=1.6)
    play_in(scene, t, 5, share.to(stage, 0.14, rate_func=linear), run_time=2.0)

    # --- 4. about to break ------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(LaggedStart(*[c.animate(rate_func=wiggle).rotate(0.05) for c in cards], lag_ratio=0.25), *[c.back.animate.set_stroke(cfg.RED) for c in []], run_time=1.8)
    finish(scene, t, stage)


def _full_moon(at, radius: float) -> VGroup:
    """A small full Moon with a few soft dark seas."""
    at = np.asarray(at, dtype=float)
    out = VGroup(*[Circle(radius=radius * k, stroke_width=0, fill_color="#F3EEDC", fill_opacity=o).move_to(at) for k, o in ((1.9, 0.05), (1.5, 0.08), (1.22, 0.12))],
                 Circle(radius=radius, stroke_width=0, fill_color="#E9E3D0", fill_opacity=1).move_to(at))
    for x, y, r, o in ((-0.35, 0.30, 0.30, 0.45), (0.12, 0.42, 0.22, 0.40), (0.38, 0.12, 0.20, 0.42), (-0.45, -0.12, 0.24, 0.35), (0.05, -0.02, 0.16, 0.25), (-0.12, -0.48, 0.17, 0.28), (0.36, -0.42, 0.09, 0.30)):
        out.add(Circle(radius=radius * r, stroke_width=0, fill_color="#9C9789", fill_opacity=o).move_to(at + radius * np.array([x, y, 0])))
    return out
