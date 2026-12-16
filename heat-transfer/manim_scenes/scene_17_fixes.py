"""Scene 17 — Fix the exchanger. "Your turn": the fouled wall's resistance bar
(hot film, deposit, steel, cold film; lengths ∝ R) with "now: U ≈ 142". Three
option cards: A copper wall (k 15 → 400), B double the cold-side h, C clean the
deposit; "Which helps most?" and a countdown. Then each option as its own
resistance bar under the fouled one, at the same scale, with its U from the
model: A — the steel sliver shrinks to almost nothing, U ≈ 143, "the wall was
never the problem"; B — the cold film halves, U ≈ 152, "better, but small";
C — the deposit vanishes, U ≈ 484 (boxed), "attack the biggest resistance
first". Finally a kettle in cross-section, two heating elements side by side in
water (illustrative): a clean one, and one wrapped in amber limescale that glows
hotter while pushing the same heat arrows into the water; "the scale insulates:
the element runs hotter".
"""

from manim_scenes.lesson_flow import *

F = hm.FOULED
FIXES = dict(hm.FIXES)
UNIT = 0.78
X0 = -4.9
CAP_Y = -3.3


class Scene17Fixes(Scene):
    def construct(self) -> None:
        play_scene(self)


def letter(key: str, color: str) -> VGroup:
    ring = Circle(radius=0.36, stroke_color=color, stroke_width=4, fill_color=cfg.PANEL, fill_opacity=1)
    return VGroup(ring, txt(key, cfg.FONT["body"], color).move_to(ring))


def option_card(key: str, words: str, detail: str | None, color: str) -> VGroup:
    head = VGroup(letter(key, color), txt(words, cfg.FONT["body"], cfg.WHITE)).arrange(RIGHT, buff=0.35)
    parts = [head]
    if detail:
        parts.append(eq(detail, cfg.FONT["small"], cfg.MUTED))
    body = VGroup(*parts).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
    frame = RoundedRectangle(width=body.width + 0.6, height=body.height + 0.5, corner_radius=0.18, stroke_color=color,
                             stroke_width=3, fill_color=cfg.PANEL, fill_opacity=0.85).move_to(body)
    return VGroup(frame, body)


def bar_row(wall: hm.Wall, y: float, tag: Mobject) -> VGroup:
    segs = ResistanceBar([X0, y, 0], unit=UNIT, height=0.55).segments(wall)
    tag.move_to([X0 - 0.75, y, 0])
    return VGroup(tag, segs)


def u_label(wall: hm.Wall, color: str) -> MathTex:
    return eq(rf"U \approx {fx(wall.u)}", cfg.FONT["label"], color)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "17", "Fix the exchanger")
    turn = txt("Your turn", cfg.FONT["section"], cfg.GOLD).move_to([0, 2.6, 0])
    now = bar_row(F, 3.0, txt("now", cfg.FONT["small"], cfg.FOUL))
    now_u = u_label(F, cfg.FOUL).next_to(now[1], RIGHT, buff=0.35)
    scene.play(FadeIn(turn, scale=1.05), run_time=0.7)
    scene.play(FadeOut(turn), run_time=0.4)
    play_in(scene, t, 1, FadeIn(now), FadeIn(now_u), run_time=0.8)

    # --- 1. three options; which helps most? -------------------------------------------------------------------------
    beat(scene, t, 1)
    cards = VGroup(
        option_card("A", "copper wall", rf"k:\ {fx(hm.STEEL.k)} \to {fx(hm.COPPER.k)}\ \mathrm{{W/(m\,K)}}", cfg.STEEL),
        option_card("B", "double the cold-side h", None, cfg.COLD),
        option_card("C", "clean the deposit", None, cfg.FOUL),
    ).arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to([0, -0.15, 0])
    for card in cards:
        scene.play(FadeIn(card, shift=RIGHT * 0.15), run_time=0.6)
        scene.wait(1.7)
    ask = txt("Which helps most?", cfg.FONT["section"], cfg.GOLD).move_to([0, -3.15, 0])
    scene.play(FadeIn(ask), run_time=0.5)
    scene.wait(1.0)
    countdown(scene, [5.6, -0.2, 0], 3)
    cue(scene, t, beat_time(scene, 2) - 0.01)

    # --- 2. A: copper — 142 → 143 -------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(cards), FadeOut(ask), run_time=0.5)
    rows = {}
    specs = (("copper wall", "A", cfg.STEEL, 1.7), ("double the cold-side h", "B", cfg.COLD, 0.4),
             ("clean the deposit", "C", cfg.FOUL, -0.9))
    notes = ("the wall was never the problem", "better, but small", "attack the biggest resistance first")
    current_note = None
    for (name, key, color, y), note, nxt in zip(specs, notes, (3, 4, 5)):
        if key != "A":
            beat(scene, t, nxt - 1)
        wall = FIXES[name]
        row = bar_row(wall, y, letter(key, color))
        value = u_label(wall, cfg.RESULT if key == "C" else cfg.WHITE).next_to(row[1], RIGHT, buff=0.35)
        if key == "C":
            value.move_to([X0 + UNIT * wall.total * 1000 + 0.35, y, 0], aligned_edge=LEFT)
            value = boxed(value)
        scene.play(FadeIn(row[0]), LaggedStart(*[GrowFromEdge(s, LEFT) for s in row[1]], lag_ratio=0.25), run_time=1.3)
        scene.play(FadeIn(value, scale=1.06), run_time=0.6)
        caption_mob = caption(note, color if key != "C" else cfg.RESULT, cfg.FONT["body"], CAP_Y)
        if current_note is not None:
            scene.play(FadeOut(current_note), run_time=0.3)
        play_in(scene, t, nxt, FadeIn(caption_mob), run_time=0.6)
        current_note = caption_mob
        rows[key] = VGroup(row, value)

    # --- 5. the kettle: limescale makes the element run hotter -------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.6)
    heads = VGroup(txt("clean element", cfg.FONT["body"], cfg.HOT), txt("with limescale", cfg.FONT["body"], cfg.FOUL))
    kettles = VGroup()
    glow_hot = mu.mix(cfg.HOT, cfg.WHITE, 0.55)
    for k, cx in enumerate((-3.4, 3.4)):
        body = tub([cx, -0.6, 0], width=5.2, height=3.4)
        element = Circle(radius=0.42, stroke_width=0, fill_color=cfg.HOT if k == 0 else glow_hot, fill_opacity=1).move_to([cx, -0.9, 0])
        parts = VGroup(body, element)
        if k == 1:
            scale_ring = Annulus(inner_radius=0.42, outer_radius=0.72, stroke_width=0, fill_color=cfg.FOUL, fill_opacity=0.9)
            parts.add(scale_ring.move_to(element))
            parts.add(halo(0.9, glow_hot, layers=5, peak_opacity=0.18).move_to(element))
        r_out = 0.78 if k == 1 else 0.5
        arrows = VGroup(*[heat_arrow(element.get_center() + r_out * np.array([math.cos(a), math.sin(a), 0]),
                                     element.get_center() + (r_out + 0.75) * np.array([math.cos(a), math.sin(a), 0]), 0.08)
                          for a in np.linspace(0, TAU, 8, endpoint=False)])
        kettles.add(VGroup(parts, arrows))
        heads[k].next_to(body, UP, buff=0.25)
    scene.play(FadeIn(kettles[0][0]), FadeIn(heads[0]), run_time=0.7)
    scene.add(*kettles[0][1])
    scene.play(*[a.grow_in() for a in kettles[0][1]], run_time=0.8)
    scene.play(FadeIn(kettles[1][0]), FadeIn(heads[1]), run_time=0.7)
    scene.add(*kettles[1][1])
    scene.play(*[a.grow_in() for a in kettles[1][1]], run_time=0.8)
    same = txt("same heat into the water", cfg.FONT["small"], cfg.HEAT).move_to([0, 2.6, 0])
    hotter = txt("the scale insulates: the element runs hotter", cfg.FONT["body"], glow_hot).move_to([0, CAP_Y, 0])
    fit_width(hotter, 12.0)
    illus = txt("illustrative", cfg.FONT["tiny"], cfg.MUTED).move_to([5.9, 2.6, 0])
    scene.play(FadeIn(same), FadeIn(illus), run_time=0.6)
    scene.play(FadeIn(hotter), run_time=0.7)
    finish(scene, t, fill=lambda s: [Indicate(kettles[1][0][1], color=cfg.WHITE, scale_factor=1.06)])
