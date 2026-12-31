"""Scene 13 — Why the string works. A second, bigger ball sinks into the cone from
above until it rests on the glass: orange ball below, rose ball above, two
touching points, two foci. The tall cone encloses both seated balls, with
front and back arcs locating the slice and the contact rings. From P, the orange way to F₁ equals the orange way
down to the lower ring; the rose way to F₂ equals the rose way up to the upper
ring. On the cone's side the two pieces form one straight line from ring to
ring, and a two-coloured bar of fixed length shows their sum while P runs all
the way round. "Two balls in a cone. No algebra."
"""

from dataclasses import replace

from manim_scenes.conic_props import *

S = pm.SCOOP
TILT = S.ellipse_tilt
F1, F2 = S.focus(TILT), S.focus(TILT, True)
LOW, HIGH = S.ring_height(TILT), S.ring_height(TILT, True)
SIDE = 4.5


class Scene13TwoBalls(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "13", "Why the string works")
    stage = Stage(at=[-3.0, -3.12, 0], zoom=1.10, yaw=0.5, pitch=0.2, distance=26, sway=0.05)
    drop = Knob(0.7)
    lower = TouchBall(lambda: S.ball(TILT), cfg.FOCUS)
    c2, r2 = S.ball(TILT, True)
    shell = replace(S, height=float(c2[1] + r2 + 0.28))
    upper = TouchBall(lambda: (c2 + np.array([0, drop(), 0]), r2), cfg.FOCUS2)
    upper.presence = 0.0
    glass = Glass(S, TILT, lambda _t: (-1.55, 1.95), 1.35, occlusion=(shell, (0.0, shell.height)))
    cut = dandelin_cut(stage, S, TILT, cfg.ELLI)
    rings = [ring_curve(stage, S, LOW, cfg.FOCUS), ring_curve(stage, S, HIGH, cfg.FOCUS2)]
    dots_ = [spot(F1, cfg.FOCUS, 0.13), spot(F2, cfg.FOCUS2, 0.13)]
    hidden(rings[1], *dots_)
    stage.add_body(Shell(shell, False, nappes=(False, True)), lower, upper, glass,
                   Shell(shell, True, nappes=(False, True)))
    stage.add_overlay(*dots_)

    # --- 0. a second ball --------------------------------------------------------------------------------------------------------
    show(scene, stage, 0.8)
    cue(scene, t, 4.0)
    scene.play(stage.fade(upper, 0.85), run_time=0.6)
    play_in(scene, t, 1, drop.to(stage, 0.0, rate_func=smooth), run_time=2.0)

    # --- 1. two foci ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    cue(scene, t, beat_time(scene, 1) + 0.6)
    scene.play(stage.fade(dots_[0], 1.0), run_time=0.6)
    cue(scene, t, beat_time(scene, 1) + 2.4)
    scene.play(stage.fade(dots_[1], 1.0), stage.fade(rings[1], 1.0), run_time=0.6)
    names = VGroup(eq("F_2", cfg.FONT["title"], cfg.FOCUS2), eq("F_1", cfg.FONT["title"], cfg.FOCUS)).arrange(DOWN, buff=0.9).move_to([SIDE - 1.2, 0.5, 0])
    what = VGroup(txt("from above", cfg.FONT["body"], cfg.FOCUS2).next_to(names[0], RIGHT, buff=0.45),
                  txt("from below", cfg.FONT["body"], cfg.FOCUS).next_to(names[1], RIGHT, buff=0.45))
    scene.play(FadeIn(names), FadeIn(what), run_time=0.7)
    play_in(scene, t, 2, *stage.turn(yaw=0.85, rate_func=there_and_back), run_time=3.8)

    # --- 2. two pairs of equal ways ----------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    q = Knob(0.95)
    P = lambda: S.on_ellipse(TILT, q())
    low, high = lambda: S.down_the_side(P(), LOW), lambda: S.down_the_side(P(), HIGH)
    ways = {"f1": way(P, F1, cfg.FOCUS), "t1": way(P, low, cfg.FOCUS), "f2": way(P, F2, cfg.FOCUS2), "t2": way(P, high, cfg.FOCUS2)}
    p_dot = spot(P, cfg.WHITE, 0.13)
    hidden(*ways.values(), p_dot)
    stage.add_body(*ways.values())
    stage.add_overlay(p_dot)
    scene.play(FadeOut(names), FadeOut(what), stage.fade(p_dot, 1.0), run_time=0.5)
    d1, d2 = (lambda: float(np.linalg.norm(P() - F1))), (lambda: float(np.linalg.norm(P() - F2)))
    x0, k = SIDE - 2.65, 1.75
    pairs = [ghost(scene, lambda y=y, d=d, c=c: length_bars([(d(), y, c), (d(), y - 0.6, c)], x0, k)) for y, d, c in ((1.75, d1, cfg.FOCUS), (-0.75, d2, cfg.FOCUS2))]
    heads = [txt("lower focus = lower ring", cfg.FONT["label"], cfg.FOCUS), txt("upper focus = upper ring", cfg.FONT["label"], cfg.FOCUS2)]
    for head, y in zip(heads, (2.5, 0.0)):
        head.move_to([x0, y, 0], aligned_edge=LEFT)
    for name, when in (("f1", 1.4), ("t1", 3.8), ("f2", 8.0), ("t2", 10.4)):
        cue(scene, t, beat_time(scene, 2) + when)
        extra = [pairs[0].fade_to(1.0), FadeIn(heads[0])] if name == "t1" else ([pairs[1].fade_to(1.0), FadeIn(heads[1])] if name == "t2" else [])
        scene.play(stage.fade(ways[name], 1.0), *extra, run_time=0.8)

    # --- 3. ring to ring ------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(*[p.fade_to(0.0) for p in pairs], *[FadeOut(h) for h in heads], stage.fade(ways["f1"], 0.35), stage.fade(ways["f2"], 0.35), run_time=0.6)
    full = float(np.linalg.norm(high() - low()))
    bar = ghost(scene, lambda: split_bar(d1(), d2(), full, [SIDE, 0.6, 0], 5.0, 0.56, cfg.FOCUS, cfg.FOCUS2))
    head = txt("ring to ring", cfg.FONT["section"], cfg.GOLD).move_to([SIDE, 1.6, 0])
    scene.play(bar.fade_to(1.0), FadeIn(head), run_time=0.6)
    cue(scene, t, beat_time(scene, 3) + 4.4)
    scene.play(q.to(stage, 0.95 + TAU, rate_func=smooth), run_time=max(time_left(scene, t, 4) - 1.0, 4.0))
    same = txt("always the same", cfg.FONT["body"], cfg.WHITE).move_to([SIDE, -0.4, 0])
    play_in(scene, t, 4, FadeIn(same), run_time=0.6)

    # --- 4. no algebra ------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    finish(scene, t, stage, drift=0.4, fill=lambda left: [q.to(stage, 0.95 + TAU + 2.4, rate_func=smooth)])
