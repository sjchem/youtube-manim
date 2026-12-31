"""Scene 01 — Three sounds, one wave. Cold open: sixty glowing clocks, chained
tip to tail (``DRAWING.clocks(60)``, slowest first), turn at their own steady
speeds while their last tip draws the beamed-quavers symbol ♫ in white. A tilted view eases face-on as the
outline finishes, with the clocks and the ink in the same plane. The
drawing fades and three rows arrive one at a time, each with a speaker icon
and its pitch: a 1× indigo wave (220 Hz), a 3× gold wave (660 Hz) and a 5×
coral wave (1100 Hz), drawn at their sizes in the mix (1, ⅓, ⅕), each tone
played as its wave is traced. The rows slide together onto one axis, their
point-by-point sum is traced in white and the colours drain away, leaving a
single tangled wave. Three empty dashed slots with question marks hover
above it and a red arrow points back: can the process be reversed? The
screen clears for the central question, then the title card with the
channel name.
"""

from manim_scenes.lesson_flow import *

C = pm.CHORD
D = pm.DRAWING
OPEN = Plane([0.0, 0.0, 0.0], 3.1)
OPEN_CLOCKS = D.clocks(60)
ROW_Y = (2.25, 0.35, -1.55)
ROW = dict(x_unit=4.9, y_unit=0.95, x_range=(0, 2), y_range=(-1.1, 1.1), x_label="", arrows=False)
MERGED = dict(x_unit=4.9, y_unit=1.35, x_range=(0, 2), y_range=(-1.3, 1.3), x_label="t", arrows=True)
X0 = -5.2


class OpeningPlane(Plane):
    """Perspective view of the drawing plane, shared by the clocks and ink."""

    def __init__(self, tilt: Callable[[], float]) -> None:
        super().__init__(OPEN.centre, OPEN.unit)
        self.tilt = tilt

    def p(self, z) -> np.ndarray:
        return self.ps([z])[0]

    def ps(self, zs) -> np.ndarray:
        tilt = self.tilt()
        rotation = mu.view_rotation(-0.49 * tilt, 0.72 * tilt)
        points = super().ps(zs) @ rotation.T
        scale = mu.perspective(points[:, 2], 17)
        points[:, :2] *= scale[:, None]
        points[:, 2] = 0
        return points


class Scene01ThreeSounds(Scene):
    def construct(self) -> None:
        play_scene(self)


def row_graph(k: int) -> Graph:
    return Graph([X0, ROW_Y[k], 0], **ROW)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "01")

    # --- 0. cold open: clocks draw ♫ -----------------------------------------------------------------------------
    clock = ValueTracker(0.0)
    tilt = ValueTracker(1.0)
    drawing_plane = OpeningPlane(tilt.get_value)
    chain_ = ClockChain(drawing_plane, OPEN_CLOCKS, clock.get_value, base=D.centre, arrows=False, circle_opacity=0.56,
                        circle_width=1.6, arm_color=cfg.SKY)
    trail = Trail(drawing_plane, lambda s: D.rebuild(OPEN_CLOCKS, s), clock.get_value, cfg.SUM, width=5, per_cycle=1400)
    scene.add(chain_, trail)
    scene.play(clock.animate(rate_func=lambda a: smooth(a) * 0.15 + 0.85 * a).set_value(1.0),
               tilt.animate(rate_func=smootherstep).set_value(0.0), run_time=6.4)
    freeze(chain_, trail)
    play_in(scene, t, 1, FadeOut(chain_), trail.animate.set_stroke(opacity=0.0), run_time=0.9)
    scene.remove(trail)

    # --- 1–2. three tones, one row each ----------------------------------------------------------------------------
    beat(scene, t, 1)
    rows = []
    for k, n in enumerate(C.harmonics):
        g = row_graph(k)
        color = cfg.harmonic_color(n)
        base = g.hline(0, cfg.MUTED, 2, 0.35, dashed=False)
        icon = speaker(color, 0.5).move_to([X0 - 1.15, ROW_Y[k], 0])
        pitch = VGroup(harmonic_tag(n, cfg.FONT["small"]), txt(f"{fx(C.hz(k))} Hz", cfg.FONT["small"], color))
        pitch.arrange(RIGHT, buff=0.18).next_to(g.p(2, 0), RIGHT, buff=0.35)
        wave = g.curve(lambda s, k=k: C.part(k, s), 0, 2, color, 5, samples=900)
        rows.append(SimpleNamespace(g=g, base=base, icon=icon, pitch=pitch, wave=wave, n=n, color=color))

    def show_row(r, upto: int) -> None:
        scene.play(FadeIn(r.base), FadeIn(r.icon, shift=RIGHT * 0.1), FadeIn(r.pitch, shift=LEFT * 0.1), run_time=0.6)
        play_tone(scene, f"tone_{r.n}")
        play_in(scene, t, upto, Create(r.wave), pulse(r.icon), run_time=2.0, rate_func=linear)

    scene.play(FadeIn(rows[0].base), FadeIn(rows[0].icon), FadeIn(rows[0].pitch), run_time=0.6)
    cue(scene, t, 12.6)
    play_tone(scene, "tone_1")
    play_in(scene, t, 2, Create(rows[0].wave), pulse(rows[0].icon), run_time=2.2, rate_func=linear)

    beat(scene, t, 2)
    show_row(rows[1], 3)
    scene.wait(0.5)
    show_row(rows[2], 3)

    # --- 3. play them together: one wave ------------------------------------------------------------------------------
    beat(scene, t, 3)
    merged = Graph([X0, -0.35, 0], **MERGED)
    moved = [merged.curve(lambda s, k=k: C.part(k, s), 0, 2, r.color, 4, samples=900, glow=False)
             for k, r in enumerate(rows)]
    scene.play(*[FadeOut(VGroup(r.icon, r.pitch, r.base)) for r in rows], run_time=0.6)
    scene.play(*[Transform(r.wave, m) for r, m in zip(rows, moved)], FadeIn(merged.axes), run_time=1.8)
    total = merged.curve(C.wave, 0, 2, cfg.SUM, 6.5, samples=1200)
    mix_icon = speaker(cfg.SUM, 0.55).move_to([X0 - 1.15, -0.35, 0])
    play_tone(scene, "mix", gain=-7.0)
    scene.play(Create(total), FadeIn(mix_icon), run_time=2.4, rate_func=linear)
    play_in(scene, t, 4, *[r.wave.animate.set_stroke(opacity=0.0) for r in rows], pulse(mix_icon), run_time=1.6)
    for r in rows:
        scene.remove(r.wave)

    # --- 4. could you reverse it? -------------------------------------------------------------------------------------
    beat(scene, t, 4)
    slots = VGroup()
    for k, x in enumerate((-3.4, 0.0, 3.4)):
        box = DashedVMobject(RoundedRectangle(width=2.2, height=1.25, corner_radius=0.2, stroke_color=cfg.MUTED,
                                              stroke_width=3.5), num_dashes=28)
        mark = txt("?", cfg.FONT["title"], cfg.MUTED).move_to(box)
        slots.add(VGroup(box, mark).move_to([x, 2.95, 0]))
    back = Arrow([0.0, 1.0, 0], [0.0, 2.25, 0], buff=0, stroke_color=cfg.MISS, stroke_width=10,
                 max_tip_length_to_length_ratio=0.35)
    scene.play(FadeOut(mix_icon), run_time=0.4)
    scene.play(LaggedStart(*[FadeIn(s, shift=DOWN * 0.15) for s in slots], lag_ratio=0.25), run_time=1.4)
    reverse = txt("reverse it?", cfg.FONT["section"], cfg.MISS).next_to(back, RIGHT, buff=0.35)
    scene.play(GrowArrow(back), FadeIn(reverse, shift=UP * 0.1), run_time=1.0)
    play_in(scene, t, 5, Indicate(total, color=cfg.WHITE, scale_factor=1.02), run_time=1.4)

    # --- 5. the central question ---------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.7)
    question = VGroup(txt("Can we find the simple motions", cfg.FONT["title"], cfg.WHITE),
                      txt("hiding inside a complicated pattern,", cfg.FONT["title"], cfg.WHITE),
                      txt("and use them to rebuild it?", cfg.FONT["title"], cfg.AMBER)).arrange(DOWN, buff=0.32)
    fit_width(question, 13.6)
    question.move_to([0, 0.3, 0])
    for line in question:
        scene.play(FadeIn(line, shift=UP * 0.12), run_time=0.8)
    play_in(scene, t, 6, Indicate(question[2], color=cfg.AMBER, scale_factor=1.03), run_time=1.2)

    # --- 6. title -------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(question), run_time=0.6)
    ghost = OPEN.path(D.rebuild(D.clocks(60), np.linspace(0, 1, 900)), cfg.SKY, 3, opacity=0.22, closed=True)
    ghost.scale(0.4).move_to([0, -2.55, 0])
    card = title_card(cfg.PROJECT_TITLE, cfg.VIDEO_SUBTITLE).move_to([0, 1.25, 0])
    channel = txt(f"{cfg.CHANNEL}  ·  {cfg.SERIES_LABEL}", cfg.FONT["small"], cfg.MUTED)
    channel.next_to(card, DOWN, buff=0.45)
    scene.play(FadeIn(card, scale=1.04), FadeIn(ghost), run_time=1.3)
    scene.play(FadeIn(channel, shift=UP * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda s: [ghost.animate.rotate(0.06).set_stroke(opacity=0.35)])
