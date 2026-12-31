"""Scene 15 — What nobody knows yet. Five particles stand on 3D columns whose
heights are their measured grips, each step ten times more: nobody knows why. A
bright spiral galaxy turns inside a much larger dark halo. The energy map is
stretched into a landscape: past a ridge lies a deeper valley, and the gold ball
slips through to it. Two ripples start on the ocean at the same moment: what the
upgraded collider will hunt from about 2030.
"""

from manim_scenes.common import *
from manim_scenes.higgs_props import *


class Scene15Unknown(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "15")
    clock = Knob(0.0)
    M = pm.MASS_MEV

    # --- 0. Why these grips? ------------------------------------------------------------------------------------------------
    row = Stage((0.0, -2.2, 0.0), zoom=1.05, yaw=-0.4, pitch=0.24, sway=0.03, distance=22)
    drive(row, clock, 1.0)
    row.add_body(Grid((0, 0, 0), (1, 0, 0), (0, 0, 1), (-6, 6), (-1.8, 1.8), step=1.2, opacity=0.25))
    rise = Knob(0.0)
    looks = {"electron": ("e", cfg.ELECTRON), "muon": ("μ", cfg.ELECTRON), "tau": ("τ", cfg.ELECTRON), "bottom": ("b", cfg.QUARK), "top": ("t", cfg.QUARK)}
    for k, key in enumerate(pm.LADDER):
        symbol, color = looks[key]
        x = -4.8 + 2.4 * k
        tall = 0.35 + 0.68 * np.log10(M[key] / M["electron"])      # one step up = ten times stronger
        def centre(x=x, tall=tall, k=k):
            columns[k].half[1] = max(tall * rise.value / 2, 0.01)
            return np.array([x, tall * rise.value / 2, 0])
        if k == 0:
            columns = []
        columns.append(Block(centre, (1.05, 0.02, 1.05), mu.mix(cfg.HIGGS_DEEP, cfg.HIGGS, 0.6)))
        ball = Ball(lambda x=x, tall=tall: np.array([x, tall * rise.value + 0.46, 0]), 0.42, color, symbol, layers=26)
        ball.bias = 0.8
        row.add_body(columns[-1], ball)
    show(scene, row, 0.9)
    scene.play(rise.to(row, 1.0), *row.turn(yaw=-0.2), run_time=3.0, rate_func=smooth)
    why = tracked("why these grips?", 38, cfg.HIGGS).move_to(UP * 3.45 + LEFT * 2.4)
    scene.play(FadeIn(why), run_time=0.5)
    scale = txt("each step up: 10 × stronger", cfg.FONT["small"], cfg.MUTED).move_to(DOWN * 3.5)
    cue(scene, t, beat_time(scene, 0) + 17 / PACE)
    scene.play(FadeIn(scale), run_time=0.5)
    play_in(scene, t, 1, *row.turn(yaw=0.15), run_time=6.0, rate_func=smooth)

    # --- 1. Dark matter --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, row, 0.5, FadeOut(why), FadeOut(scale))
    space = Stage((0.0, 0.25, 0.0), zoom=1.15, yaw=0.0, pitch=0.5, sway=0.03, distance=18)
    drive(space, clock, 1.0)
    rng = np.random.default_rng(cfg.SEED + 15)
    n = 340
    r, arm = 2.2 * rng.random(n) ** 0.6, rng.integers(0, 2, n) * PI
    a = arm + 1.9 * r + rng.normal(0, 0.24, n)
    disk = np.column_stack([r * np.cos(a), 0.05 * rng.normal(size=n), r * np.sin(a)])
    spiral = GlowDots(lambda: disk @ mu.rotation_y(0.25 * clock.value).T, "#DCE8FF", radius=0.032, reach=3.0)
    core = Halo(Ball((0, 0, 0), 0.34, "#FFE9C0"), "#FFE9C0", reach=2.8, peak=0.45)
    # Dots in the ratio of the masses: about five unseen for every bright one.
    m = round(pm.DARK_TO_ORDINARY * n)
    u = rng.normal(size=(m, 3))
    u /= np.linalg.norm(u, axis=1, keepdims=True)
    halo_pts = u * (3.7 * rng.random(m) ** 0.55)[:, None]
    unseen = GlowDots(lambda: halo_pts @ mu.rotation_y(0.06 * clock.value).T, "#6B7FA8", radius=0.030, reach=2.4, alpha=0.6)
    unseen.bias, unseen.keep_in_frame, unseen.presence = -20, False, 0.0
    space.add_body(unseen, spiral, core)
    show(scene, space, 0.8)
    scene.play(space.fade(unseen, 1.0), run_time=1.4)
    ratio = chip(f"dark matter : ordinary  ≈  {fx(pm.DARK_TO_ORDINARY)} : 1", cfg.WHITE).move_to(DOWN * 3.35)
    cue(scene, t, beat_time(scene, 1) + 13 / PACE)
    scene.play(FadeIn(ratio, shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 2, *space.turn(yaw=0.2, pitch=0.36), run_time=3.6, rate_func=smooth)

    # --- 2. A deeper valley? --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, space, 0.6, FadeOut(ratio))
    # x is the (compressed) field strength; the sheet is the same curve pulled out sideways.
    span, x_of = (0.0, 6.1), lambda f: -5.6 + 1.85 * f  # noqa: E731
    F, Z = np.meshgrid(np.linspace(*span, 84), np.linspace(-1.7, 1.7, 13))

    def profile(f):
        """The model landscape with its ridge pressed down, so both valleys fit in one picture."""
        h = np.asarray(pm.metastable_landscape(f), dtype=float)
        return 1.1 * np.where(h > 0, 1.5 * np.tanh(h / 1.5), h)

    height = profile(F)
    land = Stage((-1.9 * x_of(1.0), 0.2, 0.0), zoom=1.9, yaw=-0.15, pitch=0.3, sway=0.02, distance=22)
    drive(land, clock, 1.0)
    ground = Mesh(np.stack([x_of(F), height, Z], axis=-1), cfg.HIGGS, heat=np.clip(-height / 3.3, 0, 1) * 0.6, width=2.0, opacity=0.8)
    ground.keep_in_frame = False
    spot = Knob(1.0)
    rest = lambda: np.array([x_of(spot.value + 0.02 * np.sin(3 * clock.value)),  # noqa: E731
                             float(profile(spot.value)) + 0.27, 0.0])
    ball = Ball(rest, 0.26, cfg.GOLD, layers=24)
    shine = Halo(ball, cfg.GOLD, reach=3.0, peak=0.36)
    ball.bias, shine.bias = 6, 5
    land.add_body(ground, shine, ball)
    show(scene, land, 0.9)
    ours = chip("our valley", cfg.GOLD).move_to(DOWN * 1.6)
    scene.play(FadeIn(ours, shift=UP * 0.1), run_time=0.5)
    cue(scene, t, beat_time(scene, 2) + 13 / PACE)
    scene.play(FadeOut(ours), land.glide((0.0, 0.75, 0.0)), land.zoom_to(1.12), *land.turn(yaw=0.18), run_time=3.8, rate_func=smooth)
    deep = Tag(txt("deeper?", cfg.FONT["label"], cfg.WARNING), (x_of(pm.FAR_DIP_AT + 0.1), 0.35, 0.0))
    here = Tag(txt("us", cfg.FONT["label"], cfg.GOLD), (x_of(1.0), 0.0, 1.7), offset=DOWN * 0.45)
    hidden(deep, here)
    land.add_overlay(deep, here)
    note = txt("not to scale", cfg.FONT["tiny"], cfg.MUTED).move_to(UP * 3.4 + RIGHT * 5.6)
    scene.play(land.fade(deep, 1.0), land.fade(here, 1.0), FadeIn(note), run_time=0.7)
    play_in(scene, t, 3, *land.turn(yaw=0.0), run_time=3.6, rate_func=smooth)

    # --- 3. Slipping through -----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(land.fade(deep, 0.0), land.fade(here, 0.0), run_time=0.4)
    cue(scene, t, beat_time(scene, 3) + 9 / PACE)
    # A quantum slip: it does not climb the ridge, it goes straight through.
    walls = [float(f) for f in np.linspace(1.0, pm.FAR_DIP_AT, 7)[1:-1]]
    ghosts = Curve(np.array([[x_of(f), 0.27, 0.0] for f in (1.0, *walls, 3.6)]), cfg.GOLD, width=4, opacity=0.8)
    ghosts.bias, ghosts.presence = 5, 0.0
    land.add_body(ghosts)
    scene.play(land.fade(ghosts, 1.0), land.fade(ball, 0.15), land.fade(shine, 0.1), run_time=0.7)
    spot.value = pm.FAR_DIP_AT
    scene.play(land.fade(ghosts, 0.0), land.fade(ball, 1.0), land.fade(shine, 1.0), run_time=0.9)
    cue(scene, t, beat_time(scene, 3) + 23 / PACE)
    calm_down = chip("the wait: vastly longer than the age of the universe", cfg.GREEN).move_to(UP * 3.4)
    scene.play(FadeOut(note), run_time=0.3)
    spot.value = pm.FAR_DIP_AT
    scene.play(FadeIn(calm_down, shift=DOWN * 0.1), run_time=0.6)
    scene.play(land.fade(ball, 0.0), land.fade(shine, 0.0), run_time=0.6)
    spot.value = 1.0
    scene.play(land.fade(ball, 1.0), land.fade(shine, 1.0), run_time=0.6)
    play_in(scene, t, 4, *land.turn(yaw=0.2, pitch=0.38), run_time=6.0, rate_func=smooth)

    # --- 4. Two at once ---------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, land, 0.6, FadeOut(calm_down))
    sea, ocean = ocean_stage((0.0, -2.5, 0.0), pitch=0.28, yaw=-0.1)
    show(scene, sea, 0.8)
    cue(scene, t, beat_time(scene, 4) + 12 / PACE)
    for side in (-1, 1):
        ocean.strike(2.7 * side, 0.4, amp=1.4)
    two = chip("two Higgs bosons at once", cfg.HIGGS).move_to(UP * 3.1)
    scene.play(FadeIn(two, shift=DOWN * 0.1), *sea.turn(yaw=0.02), run_time=1.8, rate_func=smooth)
    cue(scene, t, beat_time(scene, 4) + 27 / PACE)
    for side in (-1, 1):
        ocean.strike(2.7 * side, 0.4, amp=1.2)
    when = chip(f"the upgraded collider: around {pm.HISTORY['hl_lhc']}", cfg.MEASURE).move_to(two)
    swap(scene, two, when, 0.7)
    finish(scene, t, sea, drift=0.14)
