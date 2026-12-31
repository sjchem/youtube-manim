"""Scene 23 — An equation is a rule. Three pictures side by side: a line
(direction), a circle (distance), and both at once with their two meeting points
in magenta. Then the opening page of scattered points returns under the opening
question. A scanning line crosses it again, and now the points that obey y = x
glow blue and the points that obey x² + y² = 9 glow gold, while the rest go
dark: "An equation is a rule. The shape is every point that obeys it." The
Data Alchemist closing card points to Part 2.
"""

from manim_scenes.lesson_flow import *

C, W = pm.HOOK, pm.ROAD
RING = pm.CROSS.circle
P = Plane([0, 0, 0], 1.0, (-8, 8), (-4, 4), names=False)


class Scene23Synthesis(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "23")

    # --- 0. line, circle, both --------------------------------------------------------------------------------------------------------
    planes = [Plane([x, 0.6, 0], 0.56, (-3.7, 3.7), (-3.7, 3.7), grid=False, names=False) for x in (-5.1, 0.0, 5.1)]
    A, B, D = planes
    line, ring = A.line(W.line, cfg.LINE, 7), B.circle(RING, cfg.CIRC, 7)
    both = VGroup(D.line(W.line, cfg.LINE, 7), D.circle(RING, cfg.CIRC, 7))
    hits = VGroup(*[D.dot(p, cfg.SPECIAL, 0.16) for p in RING.meets(W.line)])
    words = VGroup(*[txt(w, cfg.FONT["section"], c).move_to([p.origin[0], -2.5, 0]) for w, c, p in
                     (("direction", cfg.LINE, A), ("distance", cfg.CIRC, B), ("both", cfg.SPECIAL, D))])
    cue(scene, t, 1.6)
    scene.play(Create(line.core), FadeIn(line[0]), FadeIn(words[0]), run_time=0.9)
    cue(scene, t, 3.4)
    q = Knob(0.4)
    arm = ghost(scene, lambda: VGroup(B.seg((0, 0), RING.point(q()), cfg.WHITE, 5), push_pin(B.p(0, 0))))
    scene.play(Create(ring.core), FadeIn(ring[0]), arm.fade_to(1.0), FadeIn(words[1]), run_time=0.9)
    scene.play(q.to(arm, 2.6), run_time=1.0)
    scene.play(FadeIn(both), run_time=0.7)
    scene.play(LaggedStart(*[FadeIn(h, scale=3) for h in hits], lag_ratio=0.4), FadeIn(words[2]), run_time=0.9)

    # --- 1. the page we began with ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    stop(arm)
    clear(scene, run_time=0.5)
    fail = P.many(C.fail_points())
    fail = fail[np.argsort(fail[:, 0])]
    on_line, on_ring = P.many(C.line_points()), P.many(C.circle_points())
    front = Knob(-9.0)

    def page() -> VGroup:
        x = front()
        n = int(np.searchsorted(fail[:, 0], x))
        out = VGroup(dots(fail[:n], cfg.MUTED, 0.035, 0.16), dots(fail[n:], cfg.WHITE, 0.042, 0.8))
        for pts, color in ((on_line, cfg.LINE), (on_ring, cfg.CIRC)):
            asked = pts[:, 0] < x
            out.add(dots(pts[~asked], cfg.WHITE, 0.042, 0.8), glowing_dots(pts[asked], color, 0.062))
        return out
    cloud = ghost(scene, page)
    scene.play(cloud.fade_to(1.0), run_time=1.0)
    question = on_panel(txt("which shape?", cfg.FONT["title"], cfg.WHITE), cfg.GOLD, 0.4, 0.95)
    cue(scene, t, beat_time(scene, 1) + 3.0)
    scene.play(FadeIn(question), run_time=0.6)

    # --- 2. every point that obeys ----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(question), run_time=0.3)
    bar = ghost(scene, lambda: VGroup(Line([front(), -4.3, 0], [front(), 4.3, 0], stroke_color=cfg.WHITE, stroke_width=22, stroke_opacity=0.10),
                                      Line([front(), -4.3, 0], [front(), 4.3, 0], stroke_color=cfg.WHITE, stroke_width=4, stroke_opacity=0.8)))
    front.value = -7.0
    scene.play(bar.fade_to(1.0), run_time=0.2)
    scene.play(front.to(bar, 7.2, rate_func=linear), run_time=3.2)
    scene.play(bar.fade_to(0.0), run_time=0.2)
    law = VGroup(txt("An equation is a rule.", cfg.FONT["title"], cfg.WHITE), txt("The shape is every point that obeys it.", cfg.FONT["section"], cfg.GOLD)).arrange(DOWN, buff=0.25)
    card = on_panel(law, cfg.GOLD, 0.4, 0.95).move_to([0, -0.0, 0])
    cue(scene, t, beat_time(scene, 3) - 3.6)
    scene.play(FadeIn(card, shift=UP * 0.1), cloud.fade_to(0.6), run_time=0.8)

    # --- 3. thank you --------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    stop(cloud, bar)
    clear(scene, run_time=0.6)
    channel = txt(cfg.CHANNEL, cfg.FONT["body"], cfg.MUTED).move_to([0, -3.3, 0])
    end = subscribe_card().move_to([0, 0.35, 0])
    scene.play(FadeIn(end, shift=UP * 0.1), run_time=1.0)
    scene.play(FadeIn(channel), run_time=0.5)
    finish(scene, t, fill=lambda rest: [Indicate(end.subscribe, color=cfg.WHITE, scale_factor=1.05)])
