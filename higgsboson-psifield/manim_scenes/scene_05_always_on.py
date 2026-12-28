"""Scene 05 — The field that never rests at zero. A bar magnet with its field
lines wrapped round it in 3D. A blue field sheet over a zero grid is stirred,
ripples, and settles back to zero. Stars, an atom and light vanish one by one;
two ordinary sheets lie flat at zero and one violet sheet stays high above.
Then the whole violet ocean: a house, the Moon and a galaxy float over it, all
at the same height. The ocean streams past faster and faster and never
changes. A photon skims over it untouched; an electron is tied to it by threads.
"""

from manim_scenes.common import *
from manim_scenes.higgs_props import *


class Scene05AlwaysOn(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "05")
    clock = Knob(0.0)

    # --- 0. A field you can feel ---------------------------------------------------------------------------------
    first = Stage((0.0, 0.0, 0.0), zoom=1.0, yaw=-0.45, pitch=0.35, sway=0.04, distance=20)
    magnet = Magnet(first, angles=(1.15, 1.5, 1.85), wraps=6, unit=0.93)
    magnet.reach.value = 0.05
    show(scene, first, 0.9)
    scene.play(*magnet.show_slice(1.0), *magnet.show_lines(0.42), magnet.reach.to(first, 1.0), run_time=3.2, rate_func=smooth)
    play_in(scene, t, 1, *first.turn(yaw=0.35, pitch=0.5), run_time=8.0, rate_func=smooth)

    # --- 1. Stir it, and it settles -------------------------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, first, 0.6)
    room = Stage((0.0, -0.4, 0.0), zoom=1.06, yaw=-0.35, pitch=0.34, sway=0.03, distance=32)
    drive(room, clock, 1.0)
    room.add_body(Grid((0, -1.45, 0), (1, 0, 0), (0, 0, 1), (-6, 6), (-2.4, 2.4), step=1.2, opacity=0.35))
    stir = Knob(0.0)

    def blue_height(X, Z):
        return calm(X, Z, clock.value, 0.03) + stir.value * (packet(X, Z, -1.6, 0.75, z0=0.3, phase=5 * clock.value)
                                                             + packet(X, Z, 2.3, 0.6, z0=-0.6, phase=-5 * clock.value))
    blue = field_sheet(room, blue_height, cfg.ELECTRON, y0=-1.4, span_x=5.8, span_z=2.3, nx=64, nz=17)
    zero = Tag(txt("zero", cfg.FONT["small"], cfg.MUTED), (5.6, -1.45, -2.4), offset=UP * 0.4)
    room.add_overlay(zero)
    show(scene, room, 0.8)
    scene.play(stir.to(room, 1.0), run_time=1.6, rate_func=smooth)
    scene.play(*room.turn(yaw=-0.2), run_time=2.6, rate_func=smooth)
    play_in(scene, t, 2, stir.to(room, 0.0), run_time=3.4, rate_func=smooth)

    # --- 2. Take everything away ---------------------------------------------------------------------------------------
    beat(scene, t, 2)
    level = Knob(1.0)
    yellow = field_sheet(room, lambda X, Z: calm(X, Z, clock.value + 3, 0.03) + stir.value * packet(X, Z, 0.4, 0.7, phase=5 * clock.value), cfg.PHOTON,
                         y0=lambda: -1.4 + 0.75, span_x=5.8, span_z=2.3, nx=64, nz=17, presence=0.0, opacity=0.6)
    violet = field_sheet(room, lambda X, Z: calm(X, Z, clock.value + 7, 0.035), cfg.HIGGS, y0=lambda: -1.4 + 3.2 * level.value,
                         span_x=5.8, span_z=2.3, nx=64, nz=17, presence=0.0, heat=lambda X, Z: 0.25 + 0 * X)
    stars = sky(room, count=170, span=(17, 9, 10), depth=-6)
    stars.presence = 0.0
    scene.play(room.fade(violet, 1.0), room.fade(stars, 0.9), stir.to(room, 0.9), room.fade(yellow, 0.8), run_time=1.6)
    scene.play(room.fade(stars, 0.0), run_time=1.5)
    scene.play(stir.to(room, 0.0), room.fade(yellow, 0.0), run_time=2.4, rate_func=smooth)
    gap = Curve(lambda: np.array([[5.0, -1.4, 2.3], [5.0, -1.4 + 3.2 * level.value, 2.3]]), cfg.HIGGS, width=5)
    gap.presence = 0.0
    room.add_body(gap)
    stay = Tag(txt("never zero", cfg.FONT["label"], cfg.HIGGS), (5.0, 0.2, 2.3), offset=LEFT * 1.55)
    stay.presence = 0.0
    room.add_overlay(stay)
    scene.play(room.fade(zero, 0.0), room.fade(gap, 1.0), room.fade(stay, 1.0), run_time=0.9)
    play_in(scene, t, 3, *room.turn(yaw=-0.05, pitch=0.26), run_time=4.6, rate_func=smooth)

    # --- 3. The same everywhere -------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, room, 0.6)
    sea, ocean = ocean_stage((0.0, -2.6, 0.0), pitch=0.24, yaw=-0.1)
    drive(sea, clock, 1.0)
    height = ocean.rise
    spots = ((-4.6, 0.8), (0.0, -0.6), (4.9, -1.6))
    house = np.array([spots[0][0], height + 1.75, spots[0][1]])
    walls = Block(house, (1.15, 0.8, 0.9), "#C9D6EA", heading=0.75)
    pose = mu.rotation_y(0.75)
    ridge = [np.array(p) for p in ([-0.68, 0.4, 0.55], [0.68, 0.4, 0.55], [0.68, 0.4, -0.55], [-0.68, 0.4, -0.55], [-0.68, 0.98, 0], [0.68, 0.98, 0])]
    roof = PrismFaces([np.array([ridge[i] for i in f]) for f in ((0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5))], cfg.CORAL,
                      house, lambda: pose, 1.0)
    roof.bias = 2
    moon_at = np.array([spots[1][0], height + 2.2, spots[1][1]])
    moon = LitSurface(posed(sphere_grid(rows=26, cols=52), moon_at, lambda: mu.rotation_y(0.2 * clock.value), 0.72), "#C5CAD3", bands=30, gloss=0.2)
    rng = np.random.default_rng(cfg.SEED + 5)
    n = 420
    r, arm = 1.45 * rng.random(n) ** 0.6, rng.integers(0, 2, n) * PI
    a = arm + 2.6 * r + rng.normal(0, 0.28, n)
    disk = np.column_stack([r * np.cos(a), 0.05 * rng.normal(size=n), r * np.sin(a)]) @ mu.rotation_x(-0.55).T
    galaxy_at = np.array([spots[2][0], height + 2.3, spots[2][1]])
    galaxy = GlowDots(lambda: galaxy_at + disk @ mu.rotation_about(mu.rotation_x(-0.55) @ UP, 0.3 * clock.value).T, "#DCD6FF", radius=0.022, reach=3.2)
    core = Halo(Ball(galaxy_at, 0.22, "#FFE9C0"), "#FFE9C0", reach=2.6, peak=0.4)
    items = ((walls, roof), (moon,), (galaxy, core))
    beams, tags = [], []
    for (x, z), name in zip(spots, ("your kitchen", "the Moon", "a far galaxy")):
        beam = Curve(np.array([[x, 0.0, z], [x, height + 0.02, z]]), cfg.WHITE, width=5)
        ring = np.linspace(0, 2 * PI, 40)
        mark = Curve(np.column_stack([x + 0.42 * np.cos(ring), np.full(40, height + 0.06), z + 0.42 * np.sin(ring)]), cfg.WHITE, width=3.5)
        tag = Tag(txt(name, cfg.FONT["small"], cfg.WHITE), (x, height + 2.2, z), offset=UP * 1.55)
        beam.bias = mark.bias = 1
        beams.append((beam, mark))
        tags.append(tag)
    for group, beam, tag in zip(items, beams, tags):
        hidden(*group, *beam, tag)
        sea.add_body(*group, *beam)
        sea.add_overlay(tag)
    show(scene, sea, 0.8)
    for k, (group, beam, tag) in enumerate(zip(items, beams, tags)):
        cue(scene, t, beat_time(scene, 3) + (2.0, 3.6, 4.9)[k])
        scene.play(*[sea.fade(b, 1.0) for b in (*group, *beam)], sea.fade(tag, 1.0), run_time=0.8)
    note = psi_note(f"field strength  ≈  {fx(pm.vev_gev())} GeV, everywhere", y=-3.3)
    cue(scene, t, beat_time(scene, 3) + 20 / PACE)
    scene.play(*[sea.fade(tag, 0.0) for tag in tags], run_time=0.4)
    scene.play(FadeIn(note, shift=UP * 0.1), run_time=0.7)
    play_in(scene, t, 4, *sea.turn(yaw=0.08), run_time=4.4, rate_func=smooth)

    # --- 4. However fast you move ---------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(note), *[sea.fade(b, 0.0) for group, beam in zip(items, beams) for b in (*group, *beam)], run_time=0.8)
    travel, speed = Knob(0.0), Knob(0.0)
    drive(sea, travel, speed)
    still = ocean.height
    ocean.height = lambda X, Z: still(X, Z - travel.value)
    streaks = np.random.default_rng(cfg.SEED + 55).uniform([-7, 1.9, -30], [7, 6.0, 0], (90, 3))

    def rushing():
        p = streaks.copy()
        p[:, 2] = (p[:, 2] + travel.value * 1.6) % 34 - 28
        ends = np.empty((180, 3))
        ends[0::2], ends[1::2] = p, p - [0, 0, 0.05 + 0.16 * speed.value]
        return ends
    dust = Needles(rushing, cfg.PERSON, width=2.2, opacity=0.6)
    dust.keep_in_frame = False
    dust.presence = 0.0
    sea.add_body(dust)
    scene.play(sea.fade(dust, 1.0), speed.to(sea, 3.0), run_time=2.0, rate_func=smooth)
    play_in(scene, t, 5, speed.to(sea, 11.0), *sea.turn(yaw=0.0), run_time=6.0, rate_func=smooth)

    # --- 5. Some feel it, some don't ---------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    run = Knob(0.0)
    s = np.linspace(-1.1, 1.1, 80)
    env = np.exp(-(s / 0.5) ** 2)
    light = Curve(lambda: np.column_stack([-10 + 22 * run.value + s, height + 2.0 + 0.45 * env * np.cos(9 * s - 7 * clock.value), 0 * s - 1.5]),
                  cfg.PHOTON, width=5)
    e_at = lambda: np.array([-1.2 + 1.6 * run.value, height + 1.5, 1.4])  # noqa: E731
    e = Ball(e_at, 0.34, cfg.ELECTRON, "e", layers=28)
    e_glow = Halo(e, cfg.ELECTRON, reach=2.6, peak=0.25)
    ties = field_threads(ocean, e_at, 0.34, strands=7)
    light.keep_in_frame = False
    hidden(light, e, e_glow, ties)
    sea.add_body(light, ties, e_glow, e)
    scene.play(speed.to(sea, 0.0), sea.fade(dust, 0.0), sea.fade(light, 1.0), sea.fade(e, 1.0), sea.fade(e_glow, 1.0), run_time=1.0)
    scene.play(sea.fade(ties, 1.0), run.to(sea, 0.4, rate_func=linear), run_time=2.0)
    finish(scene, t, sea, drift=0.12, fill=lambda q: [run.to(sea, 1.0, rate_func=linear)])
