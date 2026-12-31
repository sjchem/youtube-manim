"""Scene 15 — The whispering room. The plan of a room with an elliptical wall;
one person stands at each focus. A whisper leaves the left one as a ring of 28
pulses, and a countdown asks where it will gather. The pulses bounce off the
wall and close in on the other person, all in the same instant. The same
picture then becomes a clinic: shock waves from one focus gather on a kidney
stone at the other, and it breaks into pieces.
"""

from manim_scenes.conic_props import *

R = pm.ROOM
E = R.ellipse
P = Plane([-1.85, -0.1, 0], 1.08, (-5.2, 5.2), (-3.2, 3.2), grid=False, names=False)
F1, F2 = E.foci
SIDE = 5.75


class Scene15Whisper(Scene):
    def construct(self) -> None:
        play_scene(self)


def sound(s: float) -> VGroup:
    """The whisper after each part has travelled a distance s."""
    s = max(s, 1e-3)
    out = VGroup()
    for angle in R.angles:
        w = R.wall(angle)
        pts = [F1] + ([w] if s > pm.distance(F1, w) else []) + [R.front(angle, s)]
        out.add(polyline(P.many(np.array(pts)), cfg.WHITE, 2.4, 0.22))
    fine = np.linspace(0, TAU, 145)
    out.add(polyline(P.many(np.array([R.front(a, s) for a in fine])), cfg.CYAN, 5, 0.75))
    return out.add(glowing_dots(P.many(np.array([R.front(a, s) for a in R.angles])), cfg.WHITE, 0.07))


def kidney() -> VGroup:
    body = VMobject(stroke_color="#D98A8A", stroke_width=4, fill_color="#8E3F4A", fill_opacity=0.9)
    pts = [(-0.15, 0.95), (0.5, 0.8), (0.78, 0.0), (0.5, -0.8), (-0.15, -0.95), (-0.42, -0.55), (-0.12, 0.0), (-0.42, 0.55), (-0.15, 0.95)]
    return VGroup(body.set_points_smoothly([np.array([x, y, 0]) for x, y in pts]))


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "15", "The whispering room")
    wall = P.curve(E.points(), cfg.ELLI, 9)
    floor = Polygon(*P.many(E.points(90)), stroke_width=0, fill_color="#0C2C48", fill_opacity=0.75)

    # --- 0. a room ----------------------------------------------------------------------------------------------------------------
    scene.play(FadeIn(floor), Create(wall.core), FadeIn(wall[0]), run_time=1.6)
    you = friend(cfg.CYAN, 1.15).move_to(P.p(F1) + DOWN * 0.1)
    pal = friend(cfg.ROSE, 1.15).move_to(P.p(F2) + DOWN * 0.1)
    cue(scene, t, 4.6)
    scene.play(FadeIn(you), run_time=0.6)
    s = Knob(0.0)
    wave = ghost(scene, lambda: sound(s()))

    # --- 1. where will it gather? ---------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(wave.fade_to(1.0), run_time=0.2)
    scene.play(s.to(wave, 1.0, rate_func=linear), run_time=1.6)
    ask = txt("where?", cfg.FONT["section"], cfg.WHITE).move_to([SIDE, 1.2, 0])
    scene.play(FadeIn(ask), run_time=0.4)
    cue(scene, t, beat_time(scene, 2) - 3.3)
    countdown(scene, [SIDE, -0.3, 0], 3)

    # --- 2. at the other focus ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(ask), FadeIn(pal), run_time=0.5)
    scene.play(s.to(wave, E.total, rate_func=linear), run_time=6.2)
    ring = Circle(radius=0.2, stroke_color=cfg.WHITE, stroke_width=8).move_to(P.p(F2))
    same = VGroup(txt("every path:", cfg.FONT["small"], cfg.WHITE), txt("one string", cfg.FONT["body"], cfg.GOLD)).arrange(DOWN, buff=0.2).move_to([SIDE, 0.4, 0])
    scene.play(ring.animate.scale(6).set_stroke(opacity=0), FadeIn(same), run_time=0.8)
    scene.remove(ring)

    # --- 3. a friend, and a clinic ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    s.value = 0.0
    scene.play(s.to(wave, E.total, rate_func=linear), FadeOut(same), run_time=3.0)
    cue(scene, t, beat_time(scene, 3) + 4.3)
    organ = kidney().scale(1.15).move_to(P.p(F2))
    centre = P.p(F2)
    rng = np.random.default_rng(cfg.SEED)
    bits = [centre + np.array([0.15 * np.cos(a), 0.15 * np.sin(a), 0]) for a in np.arange(7) * TAU / 7]
    kick = [np.array([np.cos(a), np.sin(a), 0]) * rng.uniform(0.15, 0.38) for a in np.arange(7) * TAU / 7]
    s.value = 0.0
    wave.alpha = 0.0
    scene.play(FadeOut(you), FadeOut(pal), FadeIn(organ), run_time=0.4)
    broken = Knob(0.0)
    stone = ghost(scene, lambda: VGroup(*[RegularPolygon(5, radius=0.17 * (1 - 0.45 * broken()), stroke_width=1.5, stroke_color="#8A7A55", fill_color="#EBD9A8", fill_opacity=1)
                                          .rotate(i).move_to(p + d * broken()) for i, (p, d) in enumerate(zip(bits, kick))]))
    label = VGroup(txt("shock", cfg.FONT["body"], cfg.WHITE), txt("waves", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.14).move_to([SIDE, 0.4, 0])
    source = glow_dot(P.p(F1), cfg.GOLD, 0.17)
    scene.play(stone.fade_to(1.0), FadeIn(source), FadeIn(label), run_time=0.4)
    scene.play(wave.fade_to(1.0), run_time=0.15)
    scene.play(s.to(wave, E.total, rate_func=linear), run_time=2.4)
    scene.play(broken.to(stone, 0.35), wave.fade_to(0.0), run_time=0.4)
    s.value = 0.0
    scene.play(wave.fade_to(1.0), run_time=0.1)
    scene.play(s.to(wave, E.total, rate_func=linear), run_time=1.9)
    finish(scene, t, fill=lambda left: [broken.to(stone, 1.0, rate_func=early(0.4)), wave.fade_to(0.0, rate_func=early(0.4))])
