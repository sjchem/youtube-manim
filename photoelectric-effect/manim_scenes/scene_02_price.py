"""Scene 02 — The price of leaving. Inside a block of caesium: a tidy lattice of
atoms and a sea of loose electrons that fold back at every wall. One electron
jumps out and is pulled back, twice. A coral sheet of glass marks the price in
energy, the work function φ; a jump that reaches it gets away. Then four metals
as four walls of height φ: caesium 2.14, sodium 2.75, copper 4.65, platinum
5.65 eV.
"""

from manim_scenes.photo_props import *

STEP = 0.72
GRID = slab(8, 3, 5, STEP)
BOX = np.array([3.5 * STEP + 0.25, STEP + 0.22, 2 * STEP + 0.25])
CENTRE = np.array([0, -STEP, 0])
TOP_Y = CENTRE[1] + BOX[1]
SHEET = 2.0                    # drawn height of the caesium price above the surface
HOME = np.array([0.35, TOP_Y, 0.6])


class Scene02PriceOfLeaving(Scene):
    def construct(self) -> None:
        play_scene(self)


def hop(u: float, height: float, reach: float = 1.0) -> np.ndarray:
    """A jump out of the surface that falls back (u from 0 to 1)."""
    return HOME + np.array([reach * u, 4 * height * u * (1 - u), 0])


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "02", "The price of leaving")
    clock = Clock(scene)
    stage = Stage(at=[-2.5, -1.15, 0], zoom=1.3, yaw=0.38, pitch=0.3, distance=20, sway=0.08)
    stage.add_body(Atoms(GRID, cfg.CAESIUM, 0.21))
    crowd = stage.add_body(GlowDots(lambda: CENTRE + sea(70, BOX, clock(), speed=1.1), radius=0.06))
    hidden(crowd)

    # --- 0. atoms and a sea of electrons ----------------------------------------------------------------------------------------
    show(scene, stage, 1.2)
    atoms = txt("atoms", cfg.FONT["body"], cfg.CAESIUM).move_to([5.3, -0.6, 0])
    loose = txt("loose electrons", cfg.FONT["body"], cfg.ELECTRON).move_to([5.3, -1.5, 0])
    scene.play(FadeIn(atoms), run_time=0.6)
    cue(scene, t, 4.0)
    scene.play(stage.fade(crowd, 1.0), FadeIn(loose), run_time=1.0)

    # --- 1. one tries to leave ------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    u = Knob(0.0)
    runner = stage.add_body(GlowDots(lambda: hop(u(), 1.25)[None], radius=0.13))
    trail = stage.add_body(Curve(lambda: np.array([hop(v, 1.25) for v in np.linspace(0, max(u(), 0.02), 24)]), cfg.ELECTRON, width=3.5, opacity=0.6, bias=TOP - 1))
    pull = stage.add_overlay(Vector(lambda: hop(u(), 1.25), lambda: hop(u(), 1.25) - np.array([0, 0.95, 0]), cfg.PRICE, width=0.1))
    hidden(runner, trail, pull)
    scene.play(FadeOut(atoms), FadeOut(loose), stage.fade(runner, 1.0), run_time=0.5)
    trail.presence = 1.0
    back = txt("pulled back", cfg.FONT["body"], cfg.PRICE).move_to([5.3, 0.2, 0])
    scene.play(u.to(stage, 0.45, rate_func=rush_from), stage.fade(pull, 1.0), run_time=1.2)
    scene.play(u.to(stage, 1.0, rate_func=rush_into), FadeIn(back), run_time=1.2)
    u.value = 0.0
    scene.play(u.to(stage, 1.0, rate_func=linear), run_time=1.8)
    trail.presence = pull.presence = 0.0
    play_in(scene, t, 2, stage.fade(runner, 0.0), FadeOut(back), run_time=0.4)

    # --- 2. the price: the work function --------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    w, d = BOX[0] + 0.15, BOX[2] + 0.15
    pane = stage.add_body(Face([[a * w, TOP_Y + SHEET, b * d] for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], cfg.PRICE, 0.18, 0.95))
    pane.bias = BACK
    post = np.array([w, TOP_Y, d])
    ruler = stage.add_overlay(Vector(post, post + np.array([0, SHEET, 0]), cfg.PRICE, width=0.12))
    phi = stage.add_overlay(Tag(eq(r"\phi", cfg.FONT["title"], cfg.PRICE), post + np.array([0, SHEET / 2, 0]), [0.55, 0, 0]))
    hidden(pane, ruler, phi)
    scene.play(stage.fade(pane, 1.0), run_time=0.8)
    scene.play(stage.fade(ruler, 1.0), stage.fade(phi, 1.0), run_time=0.7)
    v = Knob(0.0)
    away = lambda: HOME + np.array([1.5, 3.9, 0.2]) * v()
    free = stage.add_body(GlowDots(lambda: away()[None], radius=0.13))
    wake = stage.add_body(Curve(lambda: np.array([HOME + (away() - HOME) * 0.4, away()]) if v() > 0.02 else np.zeros((0, 3)), cfg.ELECTRON, width=4, bias=TOP - 1))
    scene.play(v.to(stage, 1.0, rate_func=smooth), run_time=1.6)
    free.presence = wake.presence = 0.0
    name = VGroup(txt("work function", cfg.FONT["section"], cfg.PRICE), txt("the price of leaving", cfg.FONT["small"], cfg.WHITE)).arrange(DOWN, buff=0.22).move_to([5.0, 2.1, 0])
    cue(scene, t, beat_time(scene, 2) + 5.6)
    scene.play(FadeIn(name, shift=UP * 0.1), run_time=0.7)

    # --- 3. caesium, 2.14 eV ----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    unit = VGroup(txt("1 electron volt (eV):", cfg.FONT["tiny"], cfg.MUTED), txt("one electron, one volt", cfg.FONT["tiny"], cfg.MUTED)).arrange(DOWN, buff=0.12).move_to([5.2, -2.6, 0])
    scene.play(FadeIn(unit), run_time=0.6)
    price = VGroup(txt("caesium", cfg.FONT["body"], cfg.CAESIUM), boxed(txt(f"{fx(pm.CAESIUM.phi, 2)} eV", cfg.FONT["title"], cfg.PRICE), cfg.PRICE)).arrange(DOWN, buff=0.35).move_to([5.2, -0.4, 0])
    cue(scene, t, beat_time(scene, 3) + 4.6)
    scene.play(FadeIn(price, shift=UP * 0.1), run_time=0.8)

    # --- 4. four metals, four walls -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, clock.motor, run_time=0.5)
    walls = Stage(at=[0, -2.35, 0], zoom=1.0, yaw=0.28, pitch=0.16, distance=26, sway=0.05)
    rise = [Knob(0.0) for _ in pm.METALS]
    k_y, xs = 0.86, np.array([-5.1, -1.7, 1.7, 5.1])
    faces = (cfg.CAESIUM, cfg.SODIUM, cfg.COPPER, cfg.PLATINUM)
    jumps, tags = [], []
    for m, x, face, r in zip(pm.METALS, xs, faces, rise):
        walls.add_body(Block((x, -0.14, 0), (2.1, 0.28, 1.5), face))
        height = lambda r=r, m=m: max(m.phi * k_y * r(), 0.02)
        walls.add_body(Block(lambda h=height, x=x: np.array([x + 0.45, h() / 2, 0]), (0.3, 1.0, 1.3), cfg.PRICE))
        body = walls.bodies[-1]
        body.live_height = height
        _stretchy(body)
        tags.append(walls.add_overlay(Tag(VGroup(txt(m.name, cfg.FONT["small"], face), txt(f"{fx(m.phi, 2)} eV", cfg.FONT["label"], cfg.PRICE)).arrange(DOWN, buff=0.12),
                                          lambda h=height, x=x: np.array([x + 0.45, h(), 0]), [0, 0.68, 0])))
        jumps.append(walls.add_body(GlowDots(lambda x=x, h=height, k=len(jumps): _over(clock(), x, h(), k), radius=0.12)))
    hidden(*tags, *jumps)
    show(scene, walls, 0.6)
    times = (0.7, 2.7, 4.9, 6.7)
    for k, (r, tag, jump, at) in enumerate(zip(rise, tags, jumps, times)):
        cue(scene, t, beat_time(scene, 4) + max(at, 1.2 if k == 0 else 0))
        jump.presence = 1.0
        scene.play(r.to(walls, 1.0), walls.fade(tag, 1.0, rate_func=late(0.5)), run_time=1.1)
    finish(scene, t, walls, drift=0.12)


def _stretchy(block: Block) -> None:
    """A Block whose height follows ``live_height`` every frame."""
    place = block.place

    def placed(stage, R, visibility):
        block.half[1] = block.live_height() / 2
        place(stage, R, visibility)
    block.place = placed


def _over(t: float, x: float, wall: float, k: int) -> np.ndarray:
    """An electron that hops against the wall, too low to pass."""
    u = (t * 0.55 + 0.25 * k) % 1.0
    return np.array([[x - 0.75 + 0.95 * (1 - abs(2 * u - 1)), 0.12 + 0.8 * wall * 4 * u * (1 - u), 0.3]])
