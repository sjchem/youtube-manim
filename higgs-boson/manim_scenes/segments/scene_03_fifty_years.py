"""Sequence 03 — forty-eight years of waiting. Peter Higgs' portrait with
"83 years old" and "Edinburgh". A glowing timeline: at 1964 three name chips
(Englert & Brout, Higgs, Guralnik, Hagen & Kibble) and a small chain, a violet
field wave pointing to a violet H token ("a hidden field → a new particle").
A violet bar grows along the timeline to 2012 while a counter climbs to 48
years. The 2013 Nobel Prize: a gold medal with Higgs and Englert, and Robert
Brout's medallion with his dates. Leon Lederman's portrait beside a drawn book,
"The God Particle", 1993; "God" is struck out and a red chip says it is a
nickname, not physics. Three chips (≈ 50 years, thousands of scientists, one
giant machine) and then the question "What is mass?" over a bowling ball.
"""

from manim_scenes.common import *
from manim_scenes.higgs import *
from utils.higgs_data import BROUT_DIED, HIGGS_BORN, ANNOUNCED, age_on


class Scene03FiftyYears(Scene):
    def construct(self) -> None:
        play_scene(self)


def medal(radius: float = 1.3) -> VGroup:
    rim = Circle(radius=radius, stroke_color=mu.shade(cfg.GOLD, 0.6), stroke_width=6, fill_color=cfg.GOLD, fill_opacity=1)
    inner = Circle(radius=radius * 0.8, stroke_color=mu.shade(cfg.GOLD, 0.55), stroke_width=3, fill_color="#F2C14E",
                   fill_opacity=1)
    shine = Ellipse(width=radius * 0.9, height=radius * 0.35, stroke_width=0, fill_color=cfg.WHITE,
                    fill_opacity=0.25).rotate(0.6).shift(UL * radius * 0.35)
    glow = halo(radius * 1.6, cfg.GOLD, layers=6, peak_opacity=0.18)
    return VGroup(glow, rim, inner, shine)


def play_scene(scene: Scene) -> None:
    t = start(scene, "03")
    H = pm.HISTORY

    # --- 0. Peter Higgs in the audience -----------------------------------------------------------------------------
    higgs = portrait("higgs", "Peter Higgs", f"{H['higgs_born']}–{H['higgs_died']}", height=4.3).move_to(LEFT * 3.0 + UP * 0.2)
    age = txt(f"{age_on(HIGGS_BORN, ANNOUNCED)} years old", cfg.FONT["section"], cfg.GOLD).move_to(RIGHT * 3.2 + UP * 0.7)
    town = txt("Edinburgh", cfg.FONT["body"], cfg.MUTED).next_to(age, DOWN, buff=0.4)
    scene.play(FadeIn(higgs, shift=UP * 0.2), run_time=1.2)
    play_in(scene, t, 1, FadeIn(age, shift=LEFT * 0.2), FadeIn(town, shift=LEFT * 0.2), run_time=1.2)

    # --- 1. 1964: a hidden field, and a new particle ---------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(VGroup(age, town)), higgs.animate.scale(0.62).move_to(LEFT * 5.6 + UP * 1.75), run_time=1.0)
    line = timeline([H["papers"], H["announcement"][2]], x0=-6.6, x1=6.6, y=-2.0, xs=(-4.6, 4.6))
    scene.play(Create(line[1]), FadeIn(line[0]), FadeIn(line.nodes[0]), FadeIn(line.labels[0]), run_time=1.0)
    names = VGroup(txt("Englert & Brout", cfg.FONT["label"], cfg.WHITE), txt("Higgs", cfg.FONT["label"], cfg.GOLD),
                   txt("Guralnik, Hagen & Kibble", cfg.FONT["label"], cfg.WHITE)).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
    names.move_to(LEFT * 1.3 + DOWN * 0.3)
    scene.play(LaggedStart(*[FadeIn(n, shift=RIGHT * 0.2) for n in names], lag_ratio=0.35), run_time=1.6)
    wave = wave_curve(lambda x: 0.3 * np.sin(4 * x), 1.9, 3.9, cfg.HIGGS, y0=0.6, width=7)
    arrow = Arrow(RIGHT * 4.05 + UP * 0.6, RIGHT * 4.95 + UP * 0.6, buff=0, color=cfg.MUTED, stroke_width=5,
                  max_tip_length_to_length_ratio=0.3)
    boson = token("H", 0.62).move_to(RIGHT * 5.75 + UP * 0.6)
    field_tag = txt("a hidden field", cfg.FONT["small"], cfg.HIGGS).next_to(wave, DOWN, buff=0.3)
    particle_tag = txt("a new particle", cfg.FONT["small"], cfg.HIGGS).next_to(boson, DOWN, buff=0.3)
    scene.play(Create(wave), FadeIn(field_tag), run_time=1.2)
    play_in(scene, t, 2, GrowArrow(arrow), FadeIn(boson, scale=1.3), FadeIn(particle_tag), run_time=1.2)

    # --- 2. Forty-eight years -----------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(names, wave, arrow, boson, field_tag, particle_tag)), run_time=0.6)
    years = Knob(0.0)
    x0, x1 = line.xs
    bar = always_redraw(lambda: Line([x0, -2.0, 0], [x0 + (x1 - x0) * years.value, -2.0, 0], stroke_color=cfg.HIGGS,
                                     stroke_width=12))
    counter = always_redraw(lambda: txt(f"{int(round(years.value * pm.years_waited()))} years", cfg.FONT["section"],
                                        cfg.HIGGS).move_to(UP * 0.4))
    scene.add(bar, counter)
    scene.play(years.to(bar, 1.0, rate_func=smooth), run_time=4.0)
    scene.play(FadeIn(line.nodes[1], scale=1.5), FadeIn(line.labels[1]), run_time=0.6)
    play_in(scene, t, 3, Indicate(higgs, scale_factor=1.06, color=cfg.GOLD), run_time=1.2)

    # --- 3. The Nobel Prize, 2013 ---------------------------------------------------------------------------------------
    beat(scene, t, 3)
    bar.clear_updaters()
    counter.clear_updaters()
    scene.play(FadeOut(VGroup(bar, counter, line)), FadeOut(Group(higgs)), run_time=0.7)
    gold = medal(0.85).move_to(LEFT * 4.4 + UP * 2.65)
    prize = txt(f"Nobel Prize in Physics {H['nobel']}", cfg.FONT["section"], cfg.GOLD).next_to(gold, RIGHT, buff=0.6)
    scene.play(FadeIn(gold, scale=0.8), FadeIn(prize), run_time=1.0)
    laureates = Group(portrait("englert", "François Englert", H["nobel"], height=3.3),
                      portrait("higgs", "Peter Higgs", H["nobel"], height=3.3)).arrange(RIGHT, buff=1.2)
    laureates.move_to(LEFT * 1.3 + DOWN * 0.75)
    scene.play(LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in laureates], lag_ratio=0.4), run_time=1.4)
    cue(scene, t, beat_time(scene, 3) + 5.6)
    brout = portrait("brout", "Robert Brout", f"1928–{BROUT_DIED}", height=2.4).move_to(RIGHT * 5.0 + DOWN * 0.9)
    play_in(scene, t, 4, FadeIn(brout, shift=LEFT * 0.2), run_time=1.0)

    # --- 4. Lederman's book ------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(Group(gold, prize, laureates, brout)), run_time=0.7)
    lederman = portrait("lederman", "Leon Lederman", H["lederman_book"], height=5.0).move_to(LEFT * 3.2 + UP * 0.1)
    book = book_cover(["THE", "GOD", "PARTICLE"], "Leon Lederman", H["lederman_book"], height=5.2).move_to(RIGHT * 3.0 + UP * 0.4)
    scene.play(FadeIn(lederman, shift=UP * 0.2), run_time=1.0)
    play_in(scene, t, 5, FadeIn(book, shift=LEFT * 0.3), run_time=1.2)

    # --- 5. A nickname, not physics --------------------------------------------------------------------------------------
    beat(scene, t, 5)
    god_word = book[2][1]
    scene.play(Indicate(god_word, color=cfg.WHITE, scale_factor=1.15), run_time=1.0)
    cue(scene, t, beat_time(scene, 5) + 5.0)
    cross = strike(god_word, cfg.RED, 9)
    nick = chip("a nickname, not physics", cfg.RED, cfg.FONT["label"]).move_to(DOWN * 3.15 + RIGHT * 3.0)
    scene.play(Create(cross), run_time=0.6)
    play_in(scene, t, 6, FadeIn(nick, shift=UP * 0.15), run_time=0.8)

    # --- 6. Why so long? What is mass? ---------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(Group(lederman, book, cross, nick)), run_time=0.7)
    facts = VGroup(chip(f"≈ {fx(10 * round(pm.years_waited() / 10))} years", cfg.HIGGS, cfg.FONT["label"]),
                   chip("thousands of scientists", cfg.CYAN, cfg.FONT["label"]),
                   chip("one giant machine", cfg.MEASURE, cfg.FONT["label"])).arrange(RIGHT, buff=0.45)
    fit_width(facts, 14.0)
    facts.move_to(UP * 0.4)
    scene.play(LaggedStart(*[FadeIn(f, shift=UP * 0.2) for f in facts], lag_ratio=0.5), run_time=2.2)
    cue(scene, t, beat_time(scene, 6) + 9.5)
    question = result_label("What is mass?", cfg.WHITE, cfg.FONT["hero"]).move_to(UP * 1.2)
    ball = bowling_ball(0.85).move_to(DOWN * 1.7)
    scene.play(FadeOut(facts, shift=UP * 0.2), run_time=0.6)
    scene.play(FadeIn(question, scale=1.08), FadeIn(ball, shift=UP * 0.3), run_time=1.2)
    finish(scene, t, fill=lambda s: [Rotate(ball, angle=-0.8, rate_func=smooth)])
