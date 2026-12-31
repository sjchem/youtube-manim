"""Scene 23 — Who clapped? A clap sends out a ring of sound past two microphones;
two tracks show when each hears it, with a gold gap between the marks. The
clapper vanishes. Every place with that same difference in distance forms a
magenta hyperbola; the branch around the microphone that heard it first
stays. A third microphone adds a second curve, and the two cross exactly
where the clap was. Then the sea: radio stations on a coast, a chart of
hyperbolas and a ship.
"""

from manim_scenes.conic_props import *

K = pm.CLAP
P = Plane([-3.45, 0.0, 0], 0.98, (-4.2, 4.3), (-3.6, 3.6), grid=False, names=False)
SIDE = 4.7
MIC = (cfg.FOCUS2, cfg.FOCUS, cfg.CYAN)


class Scene23Clap(Scene):
    def construct(self) -> None:
        play_scene(self)


def microphone(i: int) -> VGroup:
    at = P.p(K.mics[i])
    head = Circle(radius=0.2, stroke_color=cfg.WHITE, stroke_width=3, fill_color=MIC[i], fill_opacity=1).move_to(at)
    stem = Line(at + DOWN * 0.2, at + DOWN * 0.6, stroke_color=cfg.MUTED, stroke_width=7)
    return VGroup(halo(0.5, MIC[i], 5, 0.18).move_to(at), stem, head, eq(str(i + 1), 34, cfg.BG).move_to(at))


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "23", "Who clapped?")
    mics = [microphone(i) for i in range(3)]
    far = max(K.far(i) for i in range(2)) + 0.7
    r = Knob(0.0)
    count = [2]

    def sound() -> VGroup:
        out = VGroup()
        for back, op in ((0.0, 0.9), (0.22, 0.45), (0.44, 0.2)):
            rad = r() - back
            if rad > 0.02:
                a = np.linspace(0, TAU, 121)
                out.add(P.curve(np.array(K.clap) + rad * np.column_stack([np.cos(a), np.sin(a)]), cfg.WHITE, 5, glow=False, opacity=op * max(1 - rad / (far + 1.5), 0.15)))
        return out
    x0, long = SIDE - 2.3, 4.8
    lane = lambda i: 1.2 - 1.3 * i

    def tracks() -> VGroup:
        """One track per microphone: the sweep, and a mark when the sound arrives."""
        out = VGroup()
        for i in range(count[0]):
            y = lane(i)
            now = min(r() / far, 1.0)
            out.add(Line([x0, y, 0], [x0 + long, y, 0], stroke_color=cfg.GRID, stroke_width=5), Line([x0, y, 0], [x0 + long * max(now, 1e-3), y, 0], stroke_color=MIC[i], stroke_width=5))
            if r() >= K.far(i):
                x = x0 + long * K.far(i) / far
                out.add(Line([x, y - 0.32, 0], [x, y + 0.32, 0], stroke_color=MIC[i], stroke_width=12))
        return out
    wave, lanes = ghost(scene, sound, tracks)
    clapper = VGroup(glow_dot(P.p(K.clap), cfg.GOLD, 0.17), txt("clap!", cfg.FONT["body"], cfg.GOLD).next_to(P.p(K.clap), UP, buff=0.35))

    # --- 0. two microphones -------------------------------------------------------------------------------------------------------------
    scene.play(FadeIn(mics[0]), FadeIn(mics[1]), run_time=0.7)
    tags = [txt(f"mic {i + 1}", cfg.FONT["small"], MIC[i]).move_to([x0, lane(i) + 0.6, 0], aligned_edge=LEFT) for i in range(3)]
    scene.play(lanes.fade_to(1.0), FadeIn(tags[0]), FadeIn(tags[1]), run_time=0.5)
    cue(scene, t, 2.2)
    scene.play(FadeIn(clapper), wave.fade_to(1.0), run_time=0.3)
    scene.play(r.to(wave, far, rate_func=linear), run_time=5.2)
    late_, first = x0 + long * K.far(0) / far, x0 + long * K.far(1) / far
    gap = VGroup(DoubleArrow([first, lane(1) - 0.75, 0], [late_, lane(1) - 0.75, 0], buff=0, stroke_width=6, tip_length=0.2, color=cfg.GOLD),
                 txt("delay", cfg.FONT["body"], cfg.GOLD).move_to([(first + late_) / 2, lane(1) - 1.25, 0]))
    play_in(scene, t, 1, FadeIn(gap), wave.fade_to(0.0), run_time=0.6)

    # --- 1. somewhere on a hyperbola -------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(clapper), run_time=0.5)
    near, other = K.branch(0, 1, both=True)
    s = Knob(20)

    def guess() -> VGroup:
        p = near[int(np.clip(s(), 0, len(near) - 1))]
        return VGroup(P.seg(p, K.mics[0], MIC[0], 5), P.seg(p, K.mics[1], MIC[1], 5), P.dot(p, cfg.WHITE, 0.13))
    inside = [i for i, p in enumerate(near) if P.x_range[0] < p[0] < P.x_range[1] and P.y_range[0] < p[1] < P.y_range[1]]
    s.value = inside[4]
    trial = ghost(scene, guess)
    further = txt("fixed difference", cfg.FONT["body"], cfg.GOLD).move_to([SIDE, -2.6, 0])
    scene.play(trial.fade_to(1.0), run_time=0.5)
    cue(scene, t, beat_time(scene, 1) + 4.6)
    scene.play(FadeIn(further), run_time=0.5)
    arm = P.curve(near, cfg.HYPE)
    wrong = P.curve(other, cfg.HYPE)
    scene.play(Create(arm.core), FadeIn(arm[0]), Create(wrong.core), FadeIn(wrong[0]), s.to(trial, inside[-5]), run_time=3.2)
    play_in(scene, t, 2, s.to(trial, inside[len(inside) // 2]), run_time=2.4)

    # --- 2. which branch? ----------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    heard = txt("heard it first", cfg.FONT["body"], MIC[1]).move_to([SIDE, -2.6, 0])
    scene.play(FadeOut(further), trial.fade_to(0.0), run_time=0.4)
    cue(scene, t, beat_time(scene, 2) + 2.4)
    scene.play(FadeOut(wrong), FadeIn(heard), Indicate(mics[1], color=cfg.WHITE, scale_factor=1.25), run_time=1.2)

    # --- 3. a third microphone --------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(heard), FadeOut(gap), FadeIn(mics[2]), run_time=0.6)
    count[0] = 3
    scene.play(FadeIn(tags[2]), run_time=0.4)
    second = P.curve(K.branch(1, 2), cfg.CYAN)
    cue(scene, t, beat_time(scene, 3) + 2.0)
    scene.play(Create(second.core), FadeIn(second[0]), run_time=1.8)
    cue(scene, t, beat_time(scene, 3) + 5.4)
    ring = Circle(radius=0.2, stroke_color=cfg.GOLD, stroke_width=8).move_to(P.p(K.clap))
    scene.play(FadeIn(clapper), ring.animate.scale(5).set_stroke(opacity=0), run_time=1.0)
    scene.remove(ring)

    # --- 4. at sea --------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    sea = Plane([0, 0, 0], 1.0, (-7.5, 7.5), (-3.7, 3.4), grid=False, names=False)
    water = Rectangle(width=15.0, height=7.1, stroke_width=0, fill_color="#0B3555", fill_opacity=0.75).move_to([0, -0.15, 0])
    shore_x = np.linspace(-7.5, 7.5, 60)
    shore = -2.55 + 0.22 * np.sin(1.3 * shore_x) + 0.12 * np.sin(3.1 * shore_x + 1)
    land = Polygon([-7.5, -3.7, 0], *[[x, y, 0] for x, y in zip(shore_x, shore)], [7.5, -3.7, 0], stroke_color="#8FBF8A", stroke_width=3, fill_color="#2F5D46", fill_opacity=1)
    stations = [(-5.0, -2.6), (0.0, -2.6), (5.0, -2.6)]
    chart = VGroup()
    for (i, j), color in (((0, 1), cfg.HYPE), ((1, 2), cfg.CYAN)):
        c = pm.distance(stations[i], stations[j]) / 2
        mid = np.array([(stations[i][0] + stations[j][0]) / 2, stations[i][1]])
        for part in (0.2, 0.45, 0.7):
            h = pm.Hyperbola(part * c, c * np.sqrt(1 - part ** 2))
            for side in (1, -1):
                pts = h.branch(side, 3.2) + mid
                chart.add(sea.curve(pts[pts[:, 1] > -2.4], color, 3.5, glow=False, opacity=0.7))
    masts = VGroup()
    for x, y in stations:
        b = np.array([x, y, 0])
        masts.add(VGroup(Line(b + LEFT * 0.18, b + UP * 0.85, stroke_color=cfg.WHITE, stroke_width=5), Line(b + RIGHT * 0.18, b + UP * 0.85, stroke_color=cfg.WHITE, stroke_width=5),
                         glow_dot(b + UP * 0.88, cfg.GOLD, 0.09)))
    scene.play(FadeIn(water), FadeIn(land), FadeIn(masts), run_time=0.8)
    sail = Knob(0.0)
    course = lambda u: np.array([-3.4 + 5.6 * u, 1.0 + 0.9 * np.sin(2.4 * u), 0.0])

    def ship() -> VGroup:
        c = course(sail())
        hull = Polygon(c + [-0.55, 0.0, 0], c + [0.65, 0.0, 0], c + [0.42, -0.3, 0], c + [-0.4, -0.3, 0], stroke_width=0, fill_color=cfg.WHITE, fill_opacity=1)
        house = Rectangle(width=0.42, height=0.26, stroke_width=0, fill_color=cfg.ORANGE, fill_opacity=1).move_to(c + [-0.08, 0.13, 0])
        out = VGroup()
        for x, y in stations:
            out.add(Line([x, y + 0.88, 0], c, stroke_color=cfg.GOLD, stroke_width=2.5, stroke_opacity=0.5))
        return out.add(hull, house)
    boat = ghost(scene, ship)
    scene.play(boat.fade_to(1.0), run_time=0.5)
    cue(scene, t, beat_time(scene, 4) + 5.6)
    scene.play(LaggedStart(*[FadeIn(c) for c in chart], lag_ratio=0.06), run_time=1.6)
    finish(scene, t, fill=lambda left: [sail.to(boat, 1.0, rate_func=smooth)])
