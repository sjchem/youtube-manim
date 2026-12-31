"""Scene 03 — The price of leaving. A spinning gold coin fills the view and the camera
dives into it, down to a tidy crowd of atoms with a sea of loose electrons between
them. One electron jumps out of the metal and is pulled back, twice. A coral sheet
of glass appears above the surface: the price of leaving. A jump that reaches it
gets away. Then two metals stand side by side as two walls, caesium low, platinum
more than twice as high; and one violet photon lifts an electron over the low one.
"""

from manim_scenes.moon_props import *

STEP = 0.72
GRID = slab(9, 3, 6, STEP)
BOX = np.array([4 * STEP + 0.25, STEP + 0.22, 2.5 * STEP + 0.25])
CENTRE = np.array([0, -STEP, 0])
TOP_Y = CENTRE[1] + BOX[1]
SHEET = 1.9                    # drawn height of the price above the surface
HOME = np.array([0.35, TOP_Y, 0.6])
METAL = "#DDB65C"
TALL = 0.80                    # drawn height of one electron volt, for the two walls


class Scene03Price(Scene):
    def construct(self) -> None:
        play_scene(self)


def coin(stage: Stage) -> None:
    """A thick gold coin with a raised rim and a Ψ struck into both faces."""
    stage.add_body(Drum(ORIGIN, 2.0, 0.17, "#FFD466", axis=OUT, stripe="#FFD466", rim="#FFF0C4"))
    for side in (-1, 1):
        a = np.linspace(0, TAU, 61)
        front = lambda pts, side=side: (lambda: np.asarray(pts) if (stage.rotation() @ np.array([0, 0, side]))[2] > 0.06 else np.zeros((0, 3)))
        z = 0.18 * side
        stage.add_body(Curve(front(np.column_stack([1.72 * np.cos(a), 1.72 * np.sin(a), 0 * a + z])), "#FFE9B8", width=4, glow=False, bias=0.4))
        u = np.linspace(np.pi, TAU, 30)
        cup = np.vstack([[[-0.72, 0.78, z]], np.column_stack([0.72 * np.cos(u), 0.10 + 0.72 * np.sin(u), 0 * u + z]), [[0.72, 0.78, z]]])
        for pts in (cup, [[0, 1.05, z], [0, -1.10, z]]):
            stage.add_body(Curve(front(pts), "#7A5A1E", width=15, glow=False, bias=0.5))
            stage.add_body(Curve(front(pts), "#FFF0C8", width=6, glow=False, bias=0.6))


def hop(u: float, height: float, reach: float = 1.0) -> np.ndarray:
    return HOME + np.array([reach * u, 4 * height * u * (1 - u), 0])


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "03")
    clock = Clock(scene)

    # --- 0. from a coin to its atoms ------------------------------------------------------------------------------------------
    gold = Stage(at=ORIGIN, zoom=1.12, yaw=-0.5, pitch=0.16, distance=16, spin=0.55)
    coin(gold)
    show(scene, gold, 0.9)
    stage = Stage(at=[0, -0.4, 0], zoom=0.10, yaw=0.95, pitch=0.22, distance=17, sway=0.10)
    stage.add_body(Atoms(GRID, METAL, 0.21))
    crowd = stage.add_body(GlowDots(lambda: CENTRE + sea(90, BOX, clock(), speed=1.3), radius=0.06))
    hidden(crowd)
    stage.presence = 0.0
    scene.add(stage)
    cue(scene, t, 4.2)
    for body in gold.bodies:
        body.keep_in_frame = False                # the camera flies into it
    # the camera falls into the metal: the coin swells and dissolves while the atoms rush up
    scene.play(gold.zoom_to(15.0, rate_func=rush_into), gold.set_spin(0.0), *gold.turn(yaw=0.0), gold.fade(gold, 0.0, rate_func=late(0.35)), run_time=2.0)
    for m in gold.get_family():
        m.clear_updaters()
    scene.remove(gold)
    scene.play(stage.fade(stage, 1.0, rate_func=early(0.4)), stage.zoom_to(1.42, rate_func=rush_from), *stage.turn(yaw=0.42, pitch=0.30), run_time=2.2)
    word = chip("atoms", cfg.GOLD).move_to([-5.6, 3.1, 0])
    scene.play(FadeIn(word), run_time=0.5)
    cue(scene, t, 10.7)
    loose = chip("loose electrons", cfg.ELECTRON).move_to([5.0, 3.1, 0])
    scene.play(stage.fade(crowd, 1.0), FadeIn(loose), run_time=0.9)
    play_in(scene, t, 1, *stage.turn(yaw=0.20), run_time=3.8)

    # --- 1. anywhere, except out ------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    w, d = BOX[0] + 0.12, BOX[2] + 0.12
    lid = stage.add_body(Face([[a * w, TOP_Y + 0.05, b * d] for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], cfg.PRICE, 0.30, 1.0))
    lid.bias = BACK / 2
    hidden(lid)
    scene.play(FadeOut(word), FadeOut(loose), clock.to(1.9), run_time=0.8)
    cue(scene, t, beat_time(scene, 1) + 2.0)
    play_in(scene, t, 2, stage.fade(lid, 1.0, rate_func=there_and_back), run_time=2.4)
    lid.presence = 0.0

    # --- 2. one tries -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    u = Knob(0.0)
    runner = stage.add_body(GlowDots(lambda: hop(u(), 1.55)[None], radius=0.15))
    trail = stage.add_body(Curve(lambda: np.array([hop(v, 1.55) for v in np.linspace(0, max(u(), 0.02), 24)]), cfg.ELECTRON, width=3.5, opacity=0.6, bias=TOP - 1))
    pull = stage.add_overlay(Vector(lambda: hop(u(), 1.55), lambda: hop(u(), 1.55) - np.array([0, 1.0, 0]), cfg.PRICE, width=0.1))
    hidden(runner, trail, pull)
    scene.play(clock.to(0.8), stage.fade(runner, 1.0), stage.zoom_to(1.55), stage.glide([-0.3, -0.75, 0]), run_time=0.8)
    trail.presence = 1.0
    scene.play(u.to(stage, 0.5, rate_func=rush_from), stage.fade(pull, 1.0, rate_func=late(0.4)), run_time=1.3)
    scene.play(u.to(stage, 1.0, rate_func=rush_into), run_time=1.2)
    cue(scene, t, beat_time(scene, 2) + 5.4)
    for _ in range(2):
        u.value = 0.0
        scene.play(u.to(stage, 1.0, rate_func=linear), run_time=1.9)
    trail.presence = pull.presence = 0.0
    play_in(scene, t, 3, stage.fade(runner, 0.0), run_time=0.5)

    # --- 3. the price ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    pane = stage.add_body(Face([[a * w, TOP_Y + SHEET, b * d] for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], cfg.PRICE, 0.20, 1.0))
    pane.bias = BACK
    post = np.array([w, TOP_Y, d])
    ruler = stage.add_overlay(Vector(post, post + np.array([0, SHEET, 0]), cfg.PRICE, width=0.12))
    hidden(pane, ruler)
    scene.play(stage.fade(pane, 1.0), stage.glide([-3.0, -1.05, 0]), stage.zoom_to(1.20), *stage.turn(yaw=0.36), run_time=1.3)
    v = Knob(0.0)
    away = lambda: HOME + np.array([1.7, 4.6, 0.2]) * v()
    free = stage.add_body(GlowDots(lambda: away()[None], radius=0.15))
    wake = stage.add_body(Curve(lambda: np.array([HOME + (away() - HOME) * 0.4, away()]) if v() > 0.02 else np.zeros((0, 3)), cfg.ELECTRON, width=4, bias=TOP - 1))
    scene.play(v.to(stage, 1.0, rate_func=smooth), stage.fade(ruler, 1.0, rate_func=early(0.4)), run_time=1.7)
    free.presence = wake.presence = 0.0
    cue(scene, t, beat_time(scene, 3) + 4.4)
    price = txt("the price of leaving", cfg.FONT["body"], cfg.WHITE).move_to([5.0, 0.6, 0])
    scene.play(FadeIn(price), run_time=0.6)
    name = result_label("work function", cfg.PRICE).move_to([5.0, -0.4, 0])
    cue(scene, t, beat_time(scene, 3) + 8.4)
    scene.play(FadeIn(name, shift=UP * 0.1), run_time=0.7)
    v.value, free.presence, wake.presence = 0.0, 1.0, 1.0
    play_in(scene, t, 4, v.to(stage, 1.0), run_time=1.7)
    free.presence = wake.presence = 0.0

    # --- 4. a low wall and a high one ----------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, clock.motor, run_time=0.5)
    walls = Stage(at=[0, -2.05, 0], zoom=1.0, yaw=0.42, pitch=0.18, distance=24, sway=0.05)
    walls.add_body(Grid((0, -0.29, 0), (1, 0, 0), (0, 0, 1), (-8, 8), (-3.2, 2.4), step=0.8, opacity=0.45)).bias = BACK
    metals, xs, faces = (pm.CAESIUM, pm.PLATINUM), (-3.4, 3.4), (cfg.CAESIUM, cfg.PLATINUM)
    rise = [Knob(0.0), Knob(0.0)]
    tags, jumps = [], []
    for k, (m, x, face, r) in enumerate(zip(metals, xs, faces, rise)):
        walls.add_body(Block((x, -0.14, 0), (4.6, 0.28, 2.4), face))
        height = lambda r=r, m=m: max(m.phi * TALL * r(), 0.02)
        body = walls.add_body(Block(lambda h=height, x=x: np.array([x + 0.9, h() / 2, 0]), (0.36, 1.0, 2.2), cfg.PRICE, edge="#FFC2B0"))
        _stretchy(body, height)
        body.bias = 0.6
        tags.append(walls.add_overlay(Tag(txt(m.name, cfg.FONT["body"], face), (x - 0.4, 0, 1.2), [0, -0.72, 0])))
        jumps.append(walls.add_body(GlowDots(lambda x=x, h=height, k=k: _hoppers(clock(), x, h(), k), radius=0.10)))
    hidden(*tags, *jumps)
    show(scene, walls, 0.6)
    scene.play(rise[0].to(walls, 1.0), walls.fade(tags[0], 1.0), walls.fade(jumps[0], 1.0, rate_func=late(0.4)), run_time=1.2)
    cue(scene, t, beat_time(scene, 4) + 3.2)
    scene.play(rise[1].to(walls, 1.0), walls.fade(tags[1], 1.0), walls.fade(jumps[1], 1.0, rate_func=late(0.4)), *walls.turn(yaw=0.26), run_time=1.6)
    note_ = psi_note(f"caesium {fx(pm.CAESIUM.phi, 2)} eV  ·  platinum {fx(pm.PLATINUM.phi, 2)} eV").move_to([-3.0, 3.25, 0])
    cue(scene, t, beat_time(scene, 4) + 6.2)
    scene.play(FadeIn(note_), run_time=0.6)

    # light pays: one violet photon, one electron over the low wall
    dive, over = Knob(0.0), Knob(0.0)
    spot = np.array([xs[0] - 0.7, 0.15, 0.3])
    way = mu.unit([0.75, -1.0, -0.1])
    violet = rgb_hex(pm.VIOLET.nm)
    walls.add_body(Packets(lambda: (spot - way * 6.0 * (1 - dive()))[None] if 0.01 < dive() < 0.99 else np.zeros((0, 3)), way, violet, length=1.1, amp=0.20, width=6))
    top = pm.CAESIUM.phi * TALL + 0.9
    path = lambda s: spot + np.array([4.6 * s, top * (1 - (2 * min(s, 0.75) / 1.0 - 1) ** 2) if s < 0.5 else top + 1.4 * (s - 0.5), 0])
    hero = walls.add_body(GlowDots(lambda: path(over())[None], radius=0.17))
    streak = walls.add_body(Curve(lambda: np.array([path(s) for s in np.linspace(max(over() - 0.35, 0), over(), 20)]) if over() > 0.02 else np.zeros((0, 3)), cfg.ELECTRON, width=5, bias=TOP - 1))
    flash = ghost(scene, lambda: halo(1.3, violet, 6, 0.22).move_to(walls.screen_point(spot)))
    cue(scene, t, beat_time(scene, 4) + 11.3)
    scene.play(dive.to(walls, 1.0, rate_func=linear), run_time=0.9)
    flash.alpha = 1.0
    finish(scene, t, fill=lambda s: [over.to(walls, 1.0, rate_func=early(min(1.5 / s, 1))), flash.fade_to(0.0, rate_func=early(min(0.8 / s, 1))),
                                     walls.fade(hero, 0.0, rate_func=late(0.2)), walls.fade(streak, 0.0, rate_func=late(0.4))])


def _stretchy(block: Block, height: Callable[[], float]) -> None:
    """A Block whose height follows ``height()`` every frame."""
    place = block.place

    def placed(stage, R, visibility):
        block.half[1] = height() / 2
        place(stage, R, visibility)
    block.place = placed


def _hoppers(t: float, x: float, wall: float, k: int) -> np.ndarray:
    """Three electrons hopping against the wall, always too low to pass."""
    out = []
    for j, z in enumerate((-0.6, 0.1, 0.7)):
        u = (t * 0.42 + 0.31 * j + 0.2 * k) % 1.0
        out.append([x - 1.5 + 0.25 * j + 1.85 * (1 - abs(2 * u - 1)), 0.13 + min(0.78 * wall, 1.9) * 4 * u * (1 - u), z])
    return np.array(out)
