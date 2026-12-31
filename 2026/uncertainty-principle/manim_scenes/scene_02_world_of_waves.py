"""Scene 02 — A world built from waves. A piano keyboard; middle C lights gold
and the piano tone plays (``NOTE``: 262 Hz, three simple waves with sizes 1,
½, 0.3, illustrative). Its white vibration (three cycles) is drawn on the
right, then splits into three simple waves that slide down into their own
lanes (indigo, sky, amber) with plus signs between. One sky wave alone, live:
its frequency doubles and returns, its amplitude grows and returns, its phase
slides a quarter turn and returns, each named by a chip as it moves. The three
waves slide back together into the white note while the tone plays again:
"mix the settings, mix the sound — Fourier". The new question: a wave runs
off both edges ("forever"); a gold dashed target bump sits in one place with
a question mark: can waves build that? "We can" — and the simplest case, one
perfect wave, glides in.
"""

from manim_scenes.lesson_flow import *

N = pm.NOTE
WIDE = Graph([-6.3, 2.3, 0], x_unit=4.2, y_unit=0.52, x_range=(0, 3.0), y_range=(-1.9, 1.9), x_label="", y_axis=False,
             arrows=False)
LANES = [Graph([-6.3, y, 0], x_unit=4.2, y_unit=0.55, x_range=(0, 3.0), y_range=(-1.1, 1.1), x_label="", y_axis=False,
               arrows=False) for y in (0.65, -0.75, -2.0)]
COLORS = (cfg.INDIGO, cfg.SKY, cfg.AMBER)


class Scene02WorldOfWaves(Scene):
    def construct(self) -> None:
        play_scene(self)


def keyboard(at, key_w: float = 0.62, key_h: float = 2.5) -> VGroup:
    whites = VGroup(*[RoundedRectangle(width=key_w, height=key_h, corner_radius=0.05, stroke_color=cfg.BG, stroke_width=2,
                                       fill_color="#E8EEF3", fill_opacity=1) for _ in range(8)]).arrange(RIGHT, buff=0.02)
    blacks = VGroup()
    for k in (0, 1, 3, 4, 5):
        b = Rectangle(width=key_w * 0.6, height=key_h * 0.6, stroke_width=0, fill_color="#14202B", fill_opacity=1)
        b.move_to(whites[k].get_right() + UP * key_h * 0.2)
        blacks.add(b)
    kb = VGroup(whites, blacks).move_to(at)
    kb.whites = whites
    return kb


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "02", "A world built from waves")

    # --- 0. a piano note ---------------------------------------------------------------------------------------------------
    kb = keyboard([-3.0, -0.7, 0])
    scene.play(FadeIn(kb, shift=UP * 0.15), run_time=0.8)
    c_key = kb.whites[0]
    spk = speaker(cfg.WHITE, 0.55).next_to(kb, UP, buff=0.5)
    play_tone(scene, "piano")
    scene.play(c_key.animate.set_fill(cfg.GOLD), FadeIn(spk), run_time=0.4)
    scene.play(pulse(spk, cfg.GOLD), c_key.animate.set_fill("#E8EEF3"), run_time=0.9)
    middle_c = txt("middle C", cfg.FONT["small"], cfg.GOLD).next_to(kb, DOWN, buff=0.35)
    play_in(scene, t, 1, FadeIn(middle_c), run_time=0.5)

    # --- 1. complicated, but a few simple waves underneath --------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(VGroup(kb, middle_c)), spk.animate.scale(0.8).move_to([-6.9, 2.3, 0]), run_time=0.6)
    note = WIDE.curve(N.wave, cfg.SUM, 5, samples=900)
    scene.play(Create(note), run_time=1.6)
    vib = txt("a vibration in the air", cfg.FONT["small"], cfg.MUTED).move_to([0, 0.75, 0])
    scene.play(FadeIn(vib), run_time=0.4)
    scene.wait(0.8)
    parts = VGroup(*[lane.curve(lambda x, k=k: N.part(k, x), c, 4.5, samples=700) for k, (lane, c) in
                     enumerate(zip(LANES, COLORS))])
    scene.play(FadeOut(vib), run_time=0.3)
    scene.play(*[TransformFromCopy(note, p) for p in parts], Transform(note, faint(note.copy(), 0.45)), run_time=1.8)
    plus = VGroup(*[txt("+", cfg.FONT["section"], cfg.MUTED).move_to([-6.85, (a + b) / 2, 0])
                    for a, b in ((0.65, -0.75), (-0.75, -2.0))])
    simple = txt("a few simple waves, added", cfg.FONT["body"], cfg.WHITE).move_to([0, -3.25, 0])
    play_in(scene, t, 2, FadeIn(plus), FadeIn(simple), run_time=0.6)

    # --- 2. three settings: frequency, amplitude, phase ------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.5)
    ONE = Graph([-5.6, 0.6, 0], x_unit=3.75, y_unit=1.05, x_range=(0, 3.0), y_range=(-1.9, 1.9), x_label="", y_axis=False,
                arrows=False)
    f, a, ph = Knob(1.0), Knob(1.0), Knob(0.0)
    live_wave = LiveDraw(lambda: ONE.curve(lambda x: a() * np.sin(TAU * f() * x + ph()), cfg.SKY, 5, samples=600))
    live_wave.alpha = 0.0
    scene.add(live_wave)
    scene.play(FadeIn(ONE.axes), live_wave.fade_to(1.0), run_time=0.6)
    names = [("frequency", "how fast it wiggles"), ("amplitude", "how tall it is"), ("phase", "where it starts")]
    knobs = [(f, 2.0, 1.0), (a, 1.6, 1.0), (ph, -PI / 2 * 1.0, 0.0)]
    chip_ = None
    for (name, meaning), (knob, to, back) in zip(names, knobs):
        new_chip = VGroup(txt(name, cfg.FONT["section"], cfg.GOLD), txt(meaning, cfg.FONT["small"], cfg.MUTED)) \
            .arrange(DOWN, buff=0.15).move_to([0, -2.45, 0])
        if chip_ is not None:
            scene.play(FadeOut(chip_), run_time=0.3)
        scene.play(FadeIn(new_chip, shift=UP * 0.1), run_time=0.5)
        scene.play(knob.to(live_wave, to), run_time=1.4)
        scene.play(knob.to(live_wave, back), run_time=1.0)
        chip_ = new_chip
    play_in(scene, t, 3, FadeOut(chip_), run_time=0.3)

    # --- 3. mix the settings, mix the sound -------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(live_wave.fade_to(0.0), FadeOut(ONE.axes), run_time=0.4)
    stop(live_wave)
    scene.remove(live_wave)
    parts = VGroup(*[lane.curve(lambda x, k=k: N.part(k, x), c, 4.5, samples=700) for k, (lane, c) in
                     enumerate(zip(LANES, COLORS))])
    scene.play(LaggedStart(*[Create(p) for p in parts], lag_ratio=0.25), run_time=1.2)
    note = WIDE.curve(N.wave, cfg.SUM, 5, samples=900)
    play_tone(scene, "piano")
    scene.play(*[Transform(p, note.copy()) for p in parts], run_time=1.6)
    scene.remove(*parts)
    scene.add(note)
    idea = chip("mix the settings, mix the sound: Fourier", cfg.GOLD, cfg.FONT["body"]).move_to([0, -1.2, 0])
    play_in(scene, t, 4, FadeIn(idea, shift=UP * 0.1), run_time=0.6)

    # --- 4. can waves build something in one place? ---------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    FAR = Graph([-7.3, 1.6, 0], x_unit=1.0, y_unit=0.8, x_range=(0, 14.6), y_range=(-1.1, 1.1), x_label="", y_axis=False,
                arrows=False)
    endless = FAR.curve(lambda x: np.sin(2.4 * x), cfg.SKY, 4, samples=900)
    forever = VGroup(txt("← forever", cfg.FONT["small"], cfg.MUTED).move_to([-5.6, 2.85, 0]),
                     txt("forever →", cfg.FONT["small"], cfg.MUTED).move_to([5.6, 2.85, 0]))
    scene.play(Create(endless), run_time=1.4)
    scene.play(FadeIn(forever), run_time=0.5)
    scene.wait(1.0)
    T = Graph([0, -1.9, 0], x_unit=1.0, y_unit=1.6, x_range=(-6.0, 6.0), y_range=(-0.2, 1.1), x_label="", y_axis=False,
              arrows=False)
    target = T.path(lambda x: np.exp(-x ** 2 / 0.9), samples=300)
    target = DashedVMobject(target.set_stroke(cfg.GOLD, 5), num_dashes=70)
    floor = T.hline(0, cfg.MUTED, 2.5, 0.5)
    scene.play(FadeIn(floor), Create(target), run_time=1.6)
    labels = VGroup(txt("big here", cfg.FONT["small"], cfg.GOLD).move_to(T.p(2.4, 1.0)),
                    txt("almost nothing", cfg.FONT["small"], cfg.MUTED).move_to(T.p(-4.4, 0.45)),
                    txt("almost nothing", cfg.FONT["small"], cfg.MUTED).move_to(T.p(4.4, 0.45)))
    scene.play(LaggedStart(*[FadeIn(lbl) for lbl in labels], lag_ratio=0.3), run_time=1.0)
    ask = txt("?", 96, cfg.GOLD).move_to(T.p(0, 1.0) + UP * 0.55)
    play_in(scene, t, 5, FadeIn(ask, scale=1.3), run_time=0.6)

    # --- 5. we can; first, one perfect wave -------------------------------------------------------------------------------
    beat(scene, t, 5)
    yes = result_label("we can", cfg.RESULT, cfg.FONT["section"]).move_to(ask)
    scene.play(FadeOut(ask), run_time=0.3)
    scene.play(FadeIn(yes, scale=1.1), run_time=0.6)
    scene.wait(1.0)
    first = chip("first: one perfect wave", cfg.SKY, cfg.FONT["body"]).move_to([0, -3.3, 0])
    scene.play(FadeIn(first, shift=UP * 0.1), FadeOut(labels), run_time=0.6)
    finish(scene, t, fill=lambda left: [Indicate(endless, color=cfg.SKY, scale_factor=1.0)])
