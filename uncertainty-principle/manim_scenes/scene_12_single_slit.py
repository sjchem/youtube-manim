"""Scene 12 — Seeing it: the single slit. A projected 3D bench (``SLIT``,
illustrative units: wavelength 1, slit → screen 6): an electron gun on the
left, a wall with a horizontal slit, a dark detector screen on the right.
Incoming pulses reach the slit. Only detections are shown beyond it, as purple dots. The marble
guess: a red ghost stripe the height of the slit ("marbles: one narrow
stripe"). Instead the hits, sampled from the computed single-slit pattern
(sinc², 420 per case, seeded), spread far beyond it: "a diffraction
pattern". The prediction: "narrower slit: shrink or grow?" with a 3-2-1
countdown while the wall closes from 5 to 2 wavelengths. The new hits spread
wider: a muted bracket marks the old first dark bands (±1.22), a gold one the
new (±3.46); "narrower slit → wider spread". Why, flat on screen: wave fronts
arrive at a slit; the teal bracket pins the sideways position; a fan of
arrows shows the directions leaving it, reaching to the first dark band
(sin θ = λ / a). As the slit narrows the fan opens. The chain: "tighter pin →
more sideways wavenumbers → more directions". Close: "a narrower slit confines position sideways", "seen with real electrons, 1961", and a laser
through a thin gap painting a wide striped glow (sinc², illustrative).
"""

from manim_scenes.lesson_flow import *
from manim_scenes.stage3d import Block, Dots, Face, Segment, Stage, Tag

SL = pm.SLIT
WIDE, NARROW = SL.widths
D = SL.distance
W_SCALE = 0.12          # world units per wavelength for the drawn slit gap
GUN_X, WALL_HALF_Z = -6.0, 1.6
SEED = cfg.SEED


class Scene12SingleSlit(Scene):
    def construct(self) -> None:
        play_scene(self)


def hits3d(a: float) -> np.ndarray:
    yh = SL.hits(a, SEED)
    return np.column_stack([np.full(len(yh), D - 0.06), yh[:, 0], yh[:, 1]])


def fan(a: float, origin, length: float, count: int = 9) -> VGroup:
    """Arrows leaving the slit, out to the first dark band: sin θ = λ / a."""
    th = SL.angle(a)
    out = VGroup()
    for j, u in enumerate(np.linspace(-1, 1, count)):
        ang = u * th
        tip = np.asarray(origin) + length * np.array([np.cos(ang), np.sin(ang), 0])
        out.add(Arrow(origin, tip, buff=0, stroke_color=cfg.wave_color(j / (count - 1)), stroke_width=5,
                      tip_length=0.22, max_tip_length_to_length_ratio=0.1))
    return out


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "12", "Seeing it: the single slit")
    gap = Knob(WIDE)
    count = Knob(0.0)
    shot = Knob(0.0)
    current = {"pts": hits3d(WIDE), "emitting": False}

    stage = Stage(at=[0.4, -0.3, 0], zoom=0.7, yaw=-0.5, pitch=0.16, distance=40)
    gun = Block(np.array([GUN_X, 0, 0]), (1.3, 0.75, 0.75), cfg.STEEL)
    pieces = [Block((lambda sgn=sgn: np.array([0, sgn * (gap() * W_SCALE / 2 + 1.6), 0])), (0.18, 3.2, 2 * WALL_HALF_Z),
                    cfg.STEEL, opacity=0.95) for sgn in (1, -1)]
    screen = Face([np.array([D, -SL.screen_half, -WALL_HALF_Z]), np.array([D, SL.screen_half, -WALL_HALF_Z]),
                   np.array([D, SL.screen_half, WALL_HALF_Z]), np.array([D, -SL.screen_half, WALL_HALF_Z])],
                  cfg.X_COLOR, opacity=0.08, edge_opacity=0.7)
    dots = Dots(lambda: current["pts"][: int(count())], cfg.PROB, radius=0.07)
    emitter_x = GUN_X + 0.7
    incoming = Dots(lambda: np.array([[emitter_x * (1 - shot()), 0.0, 0.0]]) if current["emitting"]
                    else np.empty((0, 3)), cfg.SKY, radius=0.12)
    bench = Face([[GUN_X - 1, -3.5, -2.3], [D + 0.7, -3.5, -2.3], [D + 0.7, -3.5, 2.3],
                  [GUN_X - 1, -3.5, 2.3]], cfg.STEEL, opacity=0.12, edge_opacity=0.25)
    stage.add_body(bench, gun, *pieces, screen, dots, incoming)
    tags = [Tag(txt("electron gun", cfg.FONT["small"], cfg.MUTED), np.array([GUN_X, -0.6, 0]), DOWN * 0.35),
            Tag(txt("slit", cfg.FONT["small"], cfg.MUTED), np.array([0, 3.4, 0]), UP * 0.3),
            Tag(txt("screen", cfg.FONT["small"], cfg.MUTED), np.array([D, SL.screen_half, 0]), UP * 0.35)]
    for g in tags:
        g.presence = 0.0
    stage.add_overlay(*tags)

    # --- 0. the bench; electrons one at a time ---------------------------------------------------------------------------------
    show(scene, stage, 1.0)
    scene.play(*[stage.fade(g, 1.0) for g in tags], run_time=0.6)
    scene.wait(2.0)
    one = txt("one electron at a time", cfg.FONT["body"], cfg.SKY).move_to([-3.6, -3.1, 0])
    scene.play(FadeIn(one), run_time=0.4)
    for i in range(5):
        current["emitting"] = True
        shot.value = 0.0
        scene.play(shot.to(stage, 1.0, rate_func=linear), run_time=0.55)
        current["emitting"] = False
        count.value = i + 1
        scene.wait(0.25)
    play_in(scene, t, 1, FadeOut(one), run_time=0.4)

    # --- 1. the marble guess: one narrow stripe ------------------------------------------------------------------------------------
    beat(scene, t, 1)
    half = WIDE * W_SCALE / 2
    ghost = Face([np.array([D - 0.03, -half, -SL.beam_half_height]), np.array([D - 0.03, half, -SL.beam_half_height]),
                  np.array([D - 0.03, half, SL.beam_half_height]), np.array([D - 0.03, -half, SL.beam_half_height])],
                 cfg.MISS, opacity=0.55, edge_opacity=0.95)
    lanes = [Segment(np.array([GUN_X + 0.7, y, 0]), np.array([D, y, 0]), cfg.MISS, 2.5, 0.7, dashed=True)
             for y in (-half, half)]
    for b in (ghost, *lanes):
        b.presence = 0.0
    stage.add_body(ghost, *lanes)
    scene.play(*[stage.fade(b, 1.0) for b in lanes], *[stage.fade(g, 0.0) for g in tags], run_time=0.8)
    scene.play(stage.fade(ghost, 1.0), run_time=0.7)
    marbles = chip("marbles: one narrow stripe", cfg.MISS, cfg.FONT["body"]).move_to([-3.4, 3.0, 0])
    play_in(scene, t, 2, FadeIn(marbles, shift=DOWN * 0.1), run_time=0.5)

    # --- 2. instead: a diffraction pattern ---------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(marbles), *[stage.fade(b, 0.0) for b in lanes], run_time=0.4)
    scene.play(count.to(stage, float(SL.hits_per_case), rate_func=rate_functions.ease_in_quad),
               *stage.turn(yaw=-0.69, pitch=0.21), run_time=3.0)
    scene.play(stage.fade(ghost, 0.0), run_time=0.5)
    name = result_label("a diffraction pattern", cfg.PROB, cfg.FONT["section"]).move_to([-3.4, 3.0, 0])
    play_in(scene, t, 3, FadeIn(name, shift=DOWN * 0.1), run_time=0.6)

    # --- 3. predict: narrower slit ---------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    stage.drop(ghost, *lanes)
    old = [Segment(np.array([D + 0.05, y, WALL_HALF_Z + 0.25]), np.array([D + 0.05, y, WALL_HALF_Z + 0.75]), cfg.MUTED,
                   4, 0.95) for y in (-SL.spot(WIDE), SL.spot(WIDE))]
    old.append(Segment(np.array([D + 0.05, -SL.spot(WIDE), WALL_HALF_Z + 0.5]),
                       np.array([D + 0.05, SL.spot(WIDE), WALL_HALF_Z + 0.5]), cfg.MUTED, 4, 0.95))
    for b in old:
        b.presence = 0.0
    stage.add_body(*old)
    scene.play(FadeOut(name), *[stage.fade(b, 1.0) for b in old], run_time=0.6)
    ask = txt("narrower slit: shrink or grow?", cfg.FONT["body"], cfg.WHITE).move_to([-3.4, 3.0, 0])
    scene.play(FadeIn(ask), count.to(stage, 0.0), gap.to(stage, NARROW), run_time=1.4)
    countdown(scene, [-3.4, 1.9, 0], 3)
    play_in(scene, t, 4, FadeOut(ask), run_time=0.3)

    # --- 4. it grows ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    current["pts"] = hits3d(NARROW)
    scene.play(count.to(stage, float(SL.hits_per_case), rate_func=rate_functions.ease_in_quad), run_time=3.0)
    new = [Segment(np.array([D + 0.05, y, WALL_HALF_Z + 1.0]), np.array([D + 0.05, y, WALL_HALF_Z + 1.5]), cfg.GOLD, 5, 1.0)
           for y in (-SL.spot(NARROW), SL.spot(NARROW))]
    new.append(Segment(np.array([D + 0.05, -SL.spot(NARROW), WALL_HALF_Z + 1.25]),
                       np.array([D + 0.05, SL.spot(NARROW), WALL_HALF_Z + 1.25]), cfg.GOLD, 5, 1.0))
    for b in new:
        b.presence = 0.0
    stage.add_body(*new)
    scene.play(*[stage.fade(b, 1.0) for b in new], run_time=0.7)
    grows = chip("narrower slit → wider spread", cfg.GOLD, cfg.FONT["body"]).move_to([-3.4, 3.0, 0])
    play_in(scene, t, 5, FadeIn(grows, shift=DOWN * 0.1), run_time=0.6)

    # --- 5. why: a tighter pin needs more directions ----------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, stage, 0.6, FadeOut(grows))
    wall_x, origin = -1.8, np.array([-1.8, 0.0, 0])
    fronts = VGroup(*[Line([x, -2.0, 0], [x, 2.4, 0], stroke_color=cfg.PSI, stroke_width=3, stroke_opacity=0.6)
                      for x in np.arange(-6.0, wall_x - 0.2, 0.55)])
    scale2d = 0.32

    def wall2d() -> VGroup:
        g = gap() * scale2d / 2
        return VGroup(Line([wall_x, origin[1] + g, 0], [wall_x, 2.8, 0], stroke_color=cfg.STEEL, stroke_width=10),
                      Line([wall_x, origin[1] - g, 0], [wall_x, -2.4, 0], stroke_color=cfg.STEEL, stroke_width=10))

    def pin() -> VGroup:
        g = gap() * scale2d / 2
        a, b = np.array([wall_x - 0.4, origin[1] - g, 0]), np.array([wall_x - 0.4, origin[1] + g, 0])
        line = Line(a, b, stroke_color=cfg.X_COLOR, stroke_width=6)
        ends = VGroup(*[Line(p + LEFT * 0.14, p + RIGHT * 0.14, stroke_color=cfg.X_COLOR, stroke_width=6) for p in (a, b)])
        return VGroup(line, ends)

    gap.value = WIDE
    walls = LiveDraw(lambda: VGroup(wall2d(), pin()))
    rays = LiveDraw(lambda: fan(gap(), origin, 5.4))
    walls.alpha = rays.alpha = 0.0
    scene.add(walls, rays)
    scene.play(FadeIn(fronts), walls.fade_to(1.0), run_time=0.8)
    pin_tag = txt("sideways position pinned", cfg.FONT["small"], cfg.X_COLOR).move_to([-3.6, -2.9, 0])
    scene.play(rays.fade_to(1.0), FadeIn(pin_tag), run_time=0.8)
    scene.wait(0.6)
    scene.play(gap.to(walls, NARROW), run_time=2.4)
    chain = VGroup(txt("tighter pin", cfg.FONT["small"], cfg.X_COLOR), eq(r"\rightarrow", cfg.FONT["small"], cfg.WHITE),
                   txt("more sideways wavenumbers", cfg.FONT["small"], cfg.K_COLOR),
                   eq(r"\rightarrow", cfg.FONT["small"], cfg.WHITE), txt("more directions", cfg.FONT["small"], cfg.GOLD))
    chain.arrange(RIGHT, buff=0.25).move_to([0, 3.1, 0])
    scene.play(FadeIn(chain[0]), run_time=0.4)
    scene.play(FadeIn(chain[1:3]), run_time=0.5)
    play_in(scene, t, 6, FadeIn(chain[3:]), run_time=0.5)

    # --- 6. honest note, 1961, and a laser ---------------------------------------------------------------------------------------
    beat(scene, t, 6)
    stop(walls, rays)
    clear(scene, run_time=0.6)
    honest = txt("a narrower slit confines position sideways", cfg.FONT["body"], cfg.X_COLOR)
    honest.move_to([0, 2.7, 0])
    scene.play(FadeIn(honest), run_time=0.6)
    scene.wait(1.8)
    real = chip(f"seen with real electrons, {SL.year}", cfg.PROB, cfg.FONT["body"]).move_to([0, 1.55, 0])
    scene.play(FadeIn(real, shift=UP * 0.1), run_time=0.6)
    scene.wait(1.6)
    laser = VGroup(RoundedRectangle(width=1.6, height=0.7, corner_radius=0.12, stroke_color=cfg.STEEL, stroke_width=3,
                                    fill_color=cfg.PANEL, fill_opacity=1),
                   txt("laser", cfg.FONT["tiny"], cfg.MUTED)).move_to([-5.6, -1.2, 0])
    laser[1].move_to(laser[0])
    slab = VGroup(Line([-1.0, -1.08, 0], [-1.0, 0.6, 0], stroke_color=cfg.STEEL, stroke_width=10),
                  Line([-1.0, -1.32, 0], [-1.0, -3.0, 0], stroke_color=cfg.STEEL, stroke_width=10))
    beam = Line([-4.8, -1.2, 0], [-1.0, -1.2, 0], stroke_color=cfg.PHOTON, stroke_width=7)
    beam_glow = beam.copy().set_stroke(cfg.PHOTON, 20, 0.2)
    wall_x2 = 5.2
    ys = np.linspace(-3.0, 0.6, 120)
    theta = np.arctan((ys + 1.2) / (wall_x2 + 1.0))     # real geometry: gap → board
    glow = VGroup(*[Rectangle(width=0.5, height=ys[1] - ys[0] + 0.01, stroke_width=0, fill_color=cfg.PHOTON,
                              fill_opacity=float(np.sqrt(SL.intensity(WIDE, th)))).move_to([wall_x2, y, 0])
                    for y, th in zip(ys, theta)])
    spread = VGroup(Line([-1.0, -1.2, 0], [wall_x2 - 0.3, 0.55, 0]), Line([-1.0, -1.2, 0], [wall_x2 - 0.3, -2.95, 0]))
    spread.set_stroke(cfg.PHOTON, 2, 0.35)
    board = Line([wall_x2 + 0.3, -3.1, 0], [wall_x2 + 0.3, 0.7, 0], stroke_color=cfg.STEEL, stroke_width=4)
    scene.play(FadeIn(laser), FadeIn(slab), FadeIn(board), run_time=0.6)
    scene.play(Create(beam), FadeIn(beam_glow), run_time=0.6)
    scene.play(Create(spread), FadeIn(glow), run_time=1.0)
    gap_tag = txt("a thin gap", cfg.FONT["tiny"], cfg.MUTED).move_to([-1.0, -3.4, 0])
    note_tag = note("illustrative").move_to([wall_x2, -3.45, 0])
    scene.play(FadeIn(gap_tag), FadeIn(note_tag), run_time=0.5)
    finish(scene, t, fill=lambda left: [Indicate(glow, color=cfg.PHOTON, scale_factor=1.0)])
