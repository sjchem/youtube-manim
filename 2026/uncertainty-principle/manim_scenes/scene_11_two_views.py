"""Scene 11 — One state, two views. A projected 3D stage (``HELIX``: σ = 1.2,
k0 = 3.2). Along a grey axis, nine cyan arrows stand at nine places, each
turned to a different angle: "a turning arrow at each place". A gold arrow
sweeps along the axis, turning as it goes, and its tip draws the white spiral
(ψ: height = Re ψ, depth = Im ψ). The camera turns side-on: the spiral is
exactly the wave drawn so far ("from the side: the wave"); then straight
down: its partner, a quarter turn behind ("from above: the partner"). Back to
three-quarter view, slightly from above: teal rings show the spiral's
thickness at each place, and beneath, on the same axis, the purple hill
|ψ|² grows from it ("position view"). The stage slides left; on the right a
"momentum view" lists the waves that build this spiral, one coloured bar per
wave, height = how much (gold outline: the spread). A double arrow names the
link: "Fourier transform". The knob squeezes σ from 1.2 to 0.6: the spiral,
rings and hill tighten while the bars spread ("squeeze one, the other
spreads").
"""

from manim_scenes.lesson_flow import *
from manim_scenes.stage3d import Curve, Segment, Stage, Vector

H = pm.HELIX
SX = 1.05           # world units per model x
AMP = 1.75          # world radius of the spiral at its centre
HILL_BASE, HILL_H = -3.75, 1.6
XS = np.linspace(-H.half, H.half, 900)
SPOKES = np.linspace(-3.0, 3.0, 9)
RINGS = np.linspace(-4.5, 4.5, 21)
K_GRID = np.linspace(-2.1, 2.1, 15)
MOM_G = Graph([4.75, -1.35, 0], x_unit=0.8, y_unit=2.2, x_range=(-2.4, 2.4), y_range=(0, 1.1), x_label="p",
              y_axis=False)


def helix_points(P, xs) -> np.ndarray:
    """World points of the spiral: along = x, height = Re ψ, depth = −Im ψ (so the top view shows +Im ψ)."""
    xs = np.asarray(xs, dtype=float)
    return np.column_stack([xs * SX, AMP * P.wave(xs), -AMP * P.partner(xs)])


class Scene11TwoViews(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "11", "One state, two views")
    sig = Knob(H.sigma)
    prog = Knob(-H.half)
    packet = lambda: H.packet(sig())

    def point(x: float) -> np.ndarray:
        return helix_points(packet(), [x])[0]

    def spiral():
        xs = XS[XS <= prog() + 1e-9]
        if len(xs) < 2:
            return np.zeros((0, 3))
        return helix_points(packet(), xs)

    def ring(x: float):
        def pts():
            r = AMP * float(packet().envelope(x))
            a = np.linspace(0, TAU, 48)
            return np.column_stack([np.full_like(a, x * SX), r * np.cos(a), r * np.sin(a)])
        return pts

    def hill():
        d = packet().density(XS)
        top = np.column_stack([XS * SX, HILL_BASE + HILL_H * d, np.zeros_like(XS)])
        return np.vstack([[XS[0] * SX, HILL_BASE, 0], top, [XS[-1] * SX, HILL_BASE, 0]])

    stage = Stage(at=[0, 0.3, 0], zoom=0.88, yaw=-0.6, pitch=0.32, distance=60)
    axis = Segment(np.array([-H.half * SX - 0.3, 0, 0]), np.array([H.half * SX + 0.4, 0, 0]), cfg.MUTED, 2.6, 0.7)
    spokes = [Segment(np.zeros(3), (lambda x=x: point(x)), cfg.ANGLE, 5.5, 0.95) for x in SPOKES]
    curve = Curve(spiral, cfg.PSI, width=4)
    pen = Vector(lambda: np.array([prog() * SX, 0, 0]), lambda: point(prog()), cfg.GOLD, width=0.07, tip=0.22)
    for s in spokes:
        s.a = np.array([s.b()[0], 0, 0])
        s.presence = 0.0
    pen.presence = 0.0
    stage.add_body(axis, curve, *spokes)
    stage.add_overlay(pen)

    # --- 0. a turning arrow at each place; together a spiral ------------------------------------------------------------------
    show(scene, stage, 0.8)
    scene.play(LaggedStart(*[stage.fade(s, 1.0) for s in spokes], lag_ratio=0.12), run_time=1.6)
    each = txt("a turning arrow at each place", cfg.FONT["body"], cfg.ANGLE).move_to([0, -2.9, 0])
    scene.play(FadeIn(each, shift=UP * 0.1), run_time=0.5)
    scene.wait(0.8)
    scene.play(stage.fade(pen, 1.0), run_time=0.3)
    scene.play(prog.to(stage, H.half, rate_func=linear), *[stage.fade(s, 0.35) for s in spokes], run_time=4.2)
    scene.play(stage.fade(pen, 0.0), run_time=0.3)
    name = result_label("a spiral", cfg.PSI, cfg.FONT["section"]).move_to([0, -2.9, 0])
    scene.play(FadeOut(each), run_time=0.3)
    play_in(scene, t, 1, FadeIn(name), run_time=0.5)

    # --- 1. side view = the wave; top view = its partner ----------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(name), *[stage.fade(s, 0.0) for s in spokes], *stage.turn(yaw=0.0, pitch=0.0), run_time=1.8)
    side = txt("from the side: the wave", cfg.FONT["body"], cfg.PSI).move_to([0, -2.6, 0])
    scene.play(FadeIn(side, shift=UP * 0.1), run_time=0.5)
    ghost = faint(curve.mob.copy(), 0.35)
    ghost.clear_updaters()
    scene.add(ghost)
    scene.wait(1.4)
    scene.play(FadeOut(side), *stage.turn(pitch=PI / 2), run_time=2.0)
    above = txt("from above: its partner, a quarter turn behind", cfg.FONT["body"], cfg.ANGLE).move_to([0, -2.6, 0])
    play_in(scene, t, 2, FadeIn(above, shift=UP * 0.1), run_time=0.5)

    # --- 2. thickness → the probability hill (position view) -----------------------------------------------------------------
    beat(scene, t, 2)
    rings = [Curve(ring(x), cfg.X_COLOR, width=2.2, glow=False, opacity=0.6) for x in RINGS]
    floor = Curve(hill, cfg.PROB, width=4, fill=cfg.PROB, fill_opacity=0.3)
    for b in (*rings, floor):
        b.presence = 0.0
    stage.add_body(*rings, floor)
    scene.play(FadeOut(above), FadeOut(ghost), *stage.turn(yaw=-0.3, pitch=0.22), stage.glide([0, 1.15, 0]), run_time=1.6)
    scene.play(*[stage.fade(r, 1.0) for r in rings], run_time=0.9)
    scene.play(stage.fade(floor, 1.0), run_time=1.0)
    pos_name = txt("position view", cfg.FONT["body"], cfg.X_COLOR).move_to([0, -3.2, 0])
    law = eq(r"|\psi|^2", cfg.FONT["body"], cfg.PROB).move_to([3.4, -1.0, 0])
    play_in(scene, t, 3, FadeIn(pos_name), FadeIn(law), run_time=0.6)

    # --- 3. the momentum view: the waves that build it ------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(law), FadeOut(pos_name), stage.glide([-3.1, 1.0, 0]), stage.zoom_to(0.5), run_time=1.3)
    bars = LiveDraw(lambda: VGroup(
        spectrum_bars(MOM_G, H.k0 + K_GRID, packet().spectrum(H.k0 + K_GRID), k0=H.k0, top=1.0, height=1.0,
                      bar_width=0.2),
        MOM_G.curve(lambda u: packet().spectrum(u + H.k0), cfg.P_COLOR, 3, samples=200, glow=False)))
    bars.alpha = 0.0
    scene.add(bars)
    heads = VGroup(txt("position view", cfg.FONT["body"], cfg.X_COLOR).move_to([-3.1, -2.55, 0]),
                   txt("momentum view", cfg.FONT["body"], cfg.P_COLOR).move_to([4.75, 1.75, 0]))
    scene.play(FadeIn(MOM_G.group), FadeIn(heads), run_time=0.6)
    scene.play(bars.fade_to(1.0), run_time=1.2)
    which = txt("which waves, and how much", cfg.FONT["small"], cfg.MUTED).move_to([4.75, -2.3, 0])
    play_in(scene, t, 4, FadeIn(which), run_time=0.5)

    # --- 4. linked by the Fourier transform: squeeze one, the other spreads --------------------------------------------------
    beat(scene, t, 4)
    link = DoubleArrow([0.2, -0.6, 0], [2.6, -0.6, 0], buff=0, stroke_color=cfg.WHITE, stroke_width=5, tip_length=0.25)
    ft = txt("Fourier transform", cfg.FONT["small"], cfg.WHITE).next_to(link, UP, buff=0.2)
    scene.play(GrowFromCenter(link), FadeIn(ft), FadeOut(which), run_time=0.7)
    scene.wait(1.6)
    scene.play(sig.to(stage, H.squeezed), run_time=3.0)
    rule = chip("squeeze one, the other spreads", cfg.GOLD, cfg.FONT["body"]).move_to([0, -3.3, 0])
    scene.play(FadeIn(rule, shift=UP * 0.1), run_time=0.6)
    finish(scene, t, stage=stage, drift=0.15)
