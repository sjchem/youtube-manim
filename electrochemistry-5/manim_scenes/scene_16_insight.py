"""Scene 16 — The final insight (series finale).

Three chips: "charge", "energy", "matter" — what five episodes followed.

A timeline of the five parts as glowing nodes on a gold line; each lights in
turn with its one-line idea: "Part 1 · reactions push electrons through a wire",
"Part 2 · free energy sets the voltage", "Part 3 · ions carry the current",
"Part 4 · electricity drives chemistry uphill; Faraday counts", "Part 5 ·
batteries, fuel cells, and rust".

The rule, as motion: a coral "oxidation" half and a cyan "reduction" half sit
apart, joined by a gold wire through a bulb (electrons running): "halves apart
+ a wire = a battery". Then the wire fades and the two halves slide together
onto one iron bar; the electrons now loop inside the metal and a red heat glow
rises: "halves on one surface = corrosion".

"From a single electron to an electric car or a steel bridge": an electron
bead, the car plate and the rusting bridge in a row; "the same rules hold".

"Understand electron transfer, and you begin to understand the chemistry of the
modern world", large.

The end card: the subscribe card and "Data Alchemist"; note "thanks for
following the charge through the whole series".
"""

from manim_scenes.lesson_flow import *
from manim_scenes.scene_01_hook import steel_bridge


class Scene16Insight(Scene):
    def construct(self) -> None:
        play_scene(self)


def half(color: str, words: str, at) -> VGroup:
    body = RoundedRectangle(width=2.2, height=1.5, corner_radius=0.25, stroke_color=color, stroke_width=4,
                            fill_color=color, fill_opacity=0.22)
    return VGroup(body, txt(words, cfg.FONT["small"], color).move_to(body)).move_to(at)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "16", "The final insight")

    # --- 0. charge, energy, matter ------------------------------------------------------------------------------
    trio = VGroup(chip("charge", cfg.ELECTRON, cfg.FONT["body"]), chip("energy", cfg.ENERGY_WH, cfg.FONT["body"]),
                  chip("matter", cfg.RUST, cfg.FONT["body"])).arrange(RIGHT, buff=0.7).scale(1.5).move_to([0, 0.3, 0])
    scene.play(FadeOut(head), LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in trio], lag_ratio=0.3), run_time=1.4)
    play_in(scene, t, 1, Indicate(trio, scale_factor=1.03), run_time=0.8)

    # --- 1–2. the five parts ------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(trio), run_time=0.4)
    ideas = ("reactions push electrons through a wire", "free energy sets the voltage", "ions carry the current",
             "electricity drives chemistry uphill", "batteries, fuel cells, and rust")
    xs = np.linspace(-5.6, 5.6, 5)
    line = Line([xs[0], 1.2, 0], [xs[-1], 1.2, 0], stroke_color=cfg.GOLD, stroke_width=4, stroke_opacity=0.6)
    nodes = VGroup(*[bead([x, 1.2, 0], cfg.GOLD, 0.2, glow=1.2) for x in xs])
    parts = VGroup(*[txt(f"Part {k + 1}", cfg.FONT["small"], cfg.GOLD).move_to([x, 2.0, 0]) for k, x in enumerate(xs)])
    scene.play(Create(line), FadeIn(nodes), FadeIn(parts), run_time=0.9)
    cards = VGroup()
    for k, words in enumerate(ideas):
        y = -0.4 if k % 2 == 0 else -1.9
        card = lines(*_wrap(words), color=cfg.WHITE if k < 4 else cfg.GREEN, size=cfg.FONT["tiny"], buff=0.08)
        card.move_to([xs[k], y, 0])
        tick = Line([xs[k], 1.0, 0], card.get_top() + UP * 0.12, stroke_color=cfg.MUTED, stroke_width=2)
        cards.add(VGroup(tick, card))
    for k in range(3):
        scene.play(Indicate(nodes[k], color=cfg.GOLD, scale_factor=1.4), FadeIn(cards[k]), run_time=0.8)
        scene.wait(2.0)
    beat(scene, t, 2)
    scene.play(Indicate(nodes[3], color=cfg.GOLD, scale_factor=1.4), FadeIn(cards[3]), run_time=0.8)
    faraday = note("Part 4 · and Faraday counts the atoms").move_to([0, -3.25, 0])
    scene.play(FadeIn(faraday), run_time=0.4)
    scene.wait(2.6)
    scene.play(Indicate(nodes[4], color=cfg.GREEN, scale_factor=1.5), FadeIn(cards[4]), run_time=0.9)
    never = note("Part 5 · rust: a cell we never asked for").move_to([0, -3.25, 0])
    scene.play(FadeOut(faraday), run_time=0.3)
    play_in(scene, t, 3, FadeIn(never), run_time=0.5)

    # --- 3. the rule, as motion: apart → battery; together → corrosion ------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.5)
    ox = half(cfg.ANODIC, "oxidation", [-4.0, -0.6, 0])
    red = half(cfg.CATHODIC, "reduction", [4.0, -0.6, 0])
    wire_pts = [[-4.0, 0.15, 0], [-4.0, 1.9, 0], [4.0, 1.9, 0], [4.0, 0.15, 0]]
    wire = VMobject(stroke_color="#9FB3C2", stroke_width=5).set_points_as_corners(wire_pts)
    bulb = device_plate("bulb", [0, 2.45, 0], 2.1, powered=True)
    scene.play(FadeIn(ox), FadeIn(red), Create(wire), FadeIn(bulb), run_time=0.9)
    ph = ValueTracker(0.0)
    train = bead_train(PolyPath(wire_pts), ph, 8)
    scene.add(train)
    bat = chip("halves apart + a wire = a battery", cfg.GREEN, cfg.FONT["small"]).move_to([0, -2.6, 0])
    scene.play(FadeIn(bat, shift=UP * 0.1), ph.animate.set_value(1.2), run_time=2.6, rate_func=linear)
    scene.play(ph.animate.set_value(1.8), run_time=1.3, rate_func=linear)
    train.clear_updaters()
    bar = Rectangle(width=6.4, height=0.7, stroke_width=0, fill_color=cfg.IRON_METAL, fill_opacity=1).move_to([0, -1.75, 0])
    scene.play(FadeOut(train), FadeOut(wire), FadeOut(bulb), FadeOut(bat), FadeIn(bar), run_time=0.6)
    scene.play(ox.animate.move_to([-1.15, -0.6, 0]), red.animate.move_to([1.15, -0.6, 0]), run_time=1.2,
               rate_func=smooth)
    loop_pts = [[-1.6, -1.75, 0], [1.6, -1.75, 0]]
    ph2 = ValueTracker(0.0)
    inner = bead_train(PolyPath(loop_pts), ph2, 5)
    heat = VGroup(*[ParametricFunction(lambda u, x0=x0: np.array([x0 + 0.13 * np.sin(5.5 * u), 0.35 + u, 0]),
                                       t_range=[0, 1.5], stroke_color=cfg.HOT, stroke_width=5, stroke_opacity=0.85)
                    for x0 in (-0.9, 0.0, 0.9)])
    heat.add(txt("heat", cfg.FONT["small"], cfg.HOT).move_to([1.95, 1.2, 0]))
    scene.add(inner)
    cor = chip("halves on one surface = corrosion", cfg.RED, cfg.FONT["small"]).move_to([0, -3.0, 0])
    scene.play(FadeIn(cor, shift=UP * 0.1), ph2.animate.set_value(1.5), run_time=1.6, rate_func=linear)
    play_in(scene, t, 4, LaggedStart(*[Create(a) for a in heat], lag_ratio=0.3), ph2.animate.set_value(3.0),
            run_time=2.0, rate_func=linear)

    # --- 4. from a single electron to a car or a bridge ------------------------------------------------------------
    beat(scene, t, 4)
    inner.clear_updaters()
    clear(scene, run_time=0.5)
    e = bead([-4.6, 0.2, 0], cfg.ELECTRON, 0.3, glow=1.6)
    car = device_plate("car", [0, 0.2, 0], 2.6, powered=True)
    bridge = steel_bridge([4.5, 0.20, 0], zoom=0.39)
    names = [txt(w, cfg.FONT["small"], c).move_to([x, -1.45, 0]) for w, c, x in
             (("one electron", cfg.ELECTRON, -4.6), ("an electric car", cfg.GREEN, 0.0), ("a steel bridge", cfg.RUST, 4.6))]
    for thing, name in zip((e, car), names[:2]):
        scene.play(FadeIn(thing, scale=0.8), FadeIn(name, shift=UP * 0.1), run_time=0.6)
    show(scene, bridge, 0.6, FadeIn(names[2], shift=UP * 0.1))
    rules = txt("the same rules hold", cfg.FONT["body"], cfg.GOLD).move_to([0, -2.4, 0])
    play_in(scene, t, 5, FadeIn(rules, shift=UP * 0.1), bridge.turn(yaw=0.25), run_time=0.9)

    # --- 5. the insight ----------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    insight = lines("understand electron transfer,", "and you begin to understand", "the chemistry of the modern world",
                    color=cfg.WHITE, size=cfg.FONT["section"], buff=0.3).move_to([0, 0.3, 0])
    insight[0].set_color(cfg.ELECTRON)
    scene.play(LaggedStart(*[FadeIn(r, shift=UP * 0.1) for r in insight], lag_ratio=0.45), run_time=2.2)
    play_in(scene, t, 6, Indicate(insight[0], color=cfg.ELECTRON, scale_factor=1.04), run_time=0.8)

    # --- 6. thanks: the end card -----------------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.5)
    end = subscribe_card().scale(0.85).move_to([0, 0.3, 0])
    brand = txt(cfg.CHANNEL, cfg.FONT["small"], cfg.MUTED).move_to([0, -3.0, 0])
    thanks = note("thanks for following the charge through the whole series").move_to([0, 3.3, 0])
    scene.play(FadeIn(end, scale=1.03), FadeIn(brand), run_time=1.0)
    scene.play(FadeIn(thanks), run_time=0.5)
    finish(scene, t, fill=lambda s: [end.subscribe.animate(rate_func=there_and_back).scale(1.04)])


def _wrap(words: str, width: int = 18) -> list[str]:
    """Break a short idea into lines of about ``width`` characters (never one long shrunken line)."""
    out, line = [], ""
    for w in words.split():
        if line and len(line) + 1 + len(w) > width:
            out.append(line)
            line = w
        else:
            line = f"{line} {w}".strip()
    out.append(line)
    return out
