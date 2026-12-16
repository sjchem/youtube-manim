"""Scene 08 — Thermal diffusivity. An analogy, labelled as one: a hot tank
feeds a row of buckets joined by pipes (the pipes play k, the bucket size plays
ρc_p). Two rows with the same pipes fill at once from the model's exact
bucket-chain solution: small buckets fill quickly down the row, big buckets
lag. Then the formula, big and painted: α = k / (ρ c_p), with "how fast a
temperature change spreads" and its units m²/s. Steel and wood chips give
α ≈ 4 × 10⁻⁶ and 1 × 10⁻⁷ m²/s, "×40". Finally two panels side by side, both
in m²/s: Episode 1's ν = μ/ρ spreading gold velocity arrows from a sliding wall,
and α = k/ρc_p spreading coral warmth from a hot wall — the same erfc shape on
one clock — with the chip "same units, same idea".
"""

from manim_scenes.lesson_flow import *

TANK_X = -6.0
ROWS = ((1.1, 0.62, 2.2, "small buckets"), (-1.7, 1.25, 0.55, "big buckets"))   # y, half-width, rate, name


class Scene08Diffusivity(Scene):
    def construct(self) -> None:
        play_scene(self)


def bucket_row(y: float, half: float, rate: float, clock: Knob, n: int = 5) -> VGroup:
    xs = [TANK_X + 1.55 + k * 2.55 for k in range(n)]
    group, fills = VGroup(), []
    height = 1.3
    for x in xs:
        cup_ = VGroup(Line([x - half, y + height / 2, 0], [x - half, y - height / 2, 0]),
                      Line([x - half, y - height / 2, 0], [x + half, y - height / 2, 0]),
                      Line([x + half, y - height / 2, 0], [x + half, y + height / 2, 0]))
        cup_.set_stroke(cfg.WHITE, width=4)
        group.add(cup_)
    pipes = VGroup(*[Line([a + half, y - height / 2 + 0.12, 0], [b - half, y - height / 2 + 0.12, 0],
                          stroke_color=cfg.PROP, stroke_width=9) for a, b in zip(xs[:-1], xs[1:])])
    feed = Line([TANK_X + 0.55, y - height / 2 + 0.12, 0], [xs[0] - half, y - height / 2 + 0.12, 0], stroke_color=cfg.PROP,
                stroke_width=9)

    def fill():
        levels = hm.bucket_chain(n, rate, clock())
        out = VGroup()
        for x, lv in zip(xs, levels):
            h = max(float(lv) * (height - 0.1), 0.01)
            out.add(Rectangle(width=2 * half - 0.08, height=h, stroke_width=0, fill_color=temp_color(float(lv)),
                              fill_opacity=0.85).move_to([x, y - height / 2 + 0.04 + h / 2, 0]))
        return out

    water = live(VGroup(), fill)
    row = VGroup(pipes, feed, water, group)
    row.water = water
    return row


def spread_panel(center, kind: str, clock: Knob) -> VGroup:
    center = np.asarray(center, dtype=float)
    box = RoundedRectangle(width=5.6, height=3.0, corner_radius=0.16, stroke_color=cfg.MUTED, stroke_width=2,
                           fill_color=cfg.PANEL, fill_opacity=0.9).move_to(center)
    wall_color = cfg.STEEL if kind == "momentum" else cfg.HOT
    wall = Rectangle(width=0.22, height=3.0, stroke_width=0, fill_color=wall_color, fill_opacity=1)
    wall.next_to(box, LEFT, buff=0)
    x0 = box.get_left()[0] + 0.15
    width = 5.2

    def theta(s):
        return hm.erfc(np.asarray(s) * 2.6 / max(math.sqrt(clock()), 1e-3))

    if kind == "momentum":
        xs = np.linspace(0.04, 0.96, 12)

        def arrows():
            out = VGroup()
            for s, th in zip(xs, theta(xs)):
                length = 2.4 * float(th)
                if length > 0.12:
                    x = x0 + s * width
                    out.add(Arrow([x, center[1] - length / 2, 0], [x, center[1] + length / 2, 0], buff=0, color=cfg.VEL,
                                  stroke_width=7, tip_length=0.2, max_tip_length_to_length_ratio=0.4))
            return out
        body = live(VGroup(), arrows)
        slide = VecArrow(wall.get_bottom() + LEFT * 0.4 + UP * 0.6, wall.get_top() + LEFT * 0.4 + DOWN * 0.6, cfg.VEL,
                         width=0.08, live=False)
        extra = VGroup(slide)
    else:
        body = Strip([x0, center[1], 0], width, 2.6, theta, cells=48, outline=cfg.PANEL)
        extra = VGroup()
    group = VGroup(box, body, wall, extra)
    group.body = body
    return group


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "08", "Thermal diffusivity")
    clock = Knob(0.0)
    tank_top = ROWS[0][0] + 0.8
    tank = Rectangle(width=1.0, height=tank_top - (ROWS[1][0] - 0.65), stroke_color=cfg.WHITE, stroke_width=4,
                     fill_color=cfg.HOT, fill_opacity=0.8).move_to([TANK_X, (tank_top + ROWS[1][0] - 0.65) / 2, 0])
    tank_lab = txt("heat", cfg.FONT["small"], cfg.WHITE).move_to(tank)
    rows = [bucket_row(y, half, rate, clock) for y, half, rate, _ in ROWS]
    names = VGroup(*[txt(name, cfg.FONT["small"], cfg.MUTED).next_to(row, UP, buff=0.22).align_to(row, RIGHT)
                     for row, (_, _, _, name) in zip(rows, ROWS)])
    tag_line = eq(r"\text{analogy: pipes} \leftrightarrow k \qquad \text{bucket size} \leftrightarrow \rho\, c_p",
                  cfg.FONT["small"], cfg.PROP).move_to([0.6, -3.25, 0])
    scene.play(FadeIn(tank), FadeIn(tank_lab), *[FadeIn(r) for r in rows], FadeIn(names), run_time=1.0)
    scene.play(FadeIn(tag_line), run_time=0.6)
    scene.play(clock.to(tank, 7.0), run_time=7.5, rate_func=linear)
    play_in(scene, t, 1, clock.to(tank, 8.0), run_time=1.0, rate_func=linear)

    # --- 1. alpha = k / (rho c_p) -----------------------------------------------------------------------------------
    beat(scene, t, 1)
    for row in rows:
        row.water.clear_updaters()
    clear(scene, run_time=0.6)
    law = eq([r"\alpha", r"=", r"\frac{k}{\rho\, c_p}"], cfg.FONT["hero"], cfg.WHITE)
    paint(law, {0: cfg.PROP})
    law[2][0].set_color(cfg.PROP)
    box = boxed(law).move_to([0, 1.55, 0])
    scene.play(FadeIn(box, scale=1.05), run_time=0.9)
    parts = VGroup(txt("k: how easily heat passes", cfg.FONT["small"], cfg.PROP),
                   eq(r"\rho\, c_p:\ \text{heat to warm } 1\ \mathrm{m^3}\ \text{by } 1\ \mathrm{K}", cfg.FONT["small"],
                      cfg.WHITE)).arrange(DOWN, buff=0.22)
    parts.next_to(box, DOWN, buff=0.4)
    scene.play(FadeIn(parts[0]), run_time=0.6)
    scene.wait(0.8)
    scene.play(FadeIn(parts[1]), run_time=0.6)
    scene.wait(1.6)
    meaning = txt("how fast a temperature change spreads", cfg.FONT["body"], cfg.HEAT).move_to([0, -2.45, 0])
    units = eq(r"\mathrm{m^2/s}", cfg.FONT["section"], cfg.GEOM).next_to(box, RIGHT, buff=0.5)
    scene.play(FadeIn(meaning, shift=UP * 0.1), run_time=0.7)
    play_in(scene, t, 2, FadeIn(units), run_time=0.6)

    # --- 2. steel versus wood ----------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(parts, meaning, units)), box.animate.scale(0.7).move_to([0, 2.4, 0]), run_time=0.7)
    chips = VGroup(eq_chip(r"\alpha_{\text{steel}} \approx 4\times10^{-6}\ \mathrm{m^2/s}", cfg.STEEL, cfg.FONT["label"]),
                   eq_chip(r"\alpha_{\text{wood}} \approx 1\times10^{-7}\ \mathrm{m^2/s}", mu.mix(cfg.WOOD, cfg.WHITE, 0.35),
                           cfg.FONT["label"])).arrange(DOWN, buff=0.45).move_to([-1.6, -0.2, 0])
    times = boxed(eq(rf"\times\,{fx(round(hm.SPOONS.alpha_ratio, -1))}", cfg.FONT["section"], cfg.RESULT)).next_to(chips, RIGHT, buff=0.8)
    scene.play(FadeIn(chips[0], shift=RIGHT * 0.1), run_time=0.6)
    scene.play(FadeIn(chips[1], shift=RIGHT * 0.1), run_time=0.6)
    scene.play(FadeIn(times, scale=1.1), run_time=0.7)
    play_in(scene, t, 3, Indicate(chips[0], color=cfg.STEEL, scale_factor=1.04), run_time=1.0)

    # --- 3. the same units as Episode 1's nu ------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.6)
    spread = Knob(0.02)
    left = spread_panel([-3.7, -0.4, 0], "momentum", spread)
    right = spread_panel([3.7, -0.4, 0], "heat", spread)
    nu = eq(r"\nu = \frac{\mu}{\rho}", cfg.FONT["section"], cfg.VEL).next_to(left, UP, buff=0.3)
    al = eq(r"\alpha = \frac{k}{\rho\, c_p}", cfg.FONT["section"], cfg.PROP).next_to(right, UP, buff=0.3)
    tags = VGroup(txt("Episode 1: momentum", cfg.FONT["small"], cfg.VEL).next_to(left, DOWN, buff=0.25),
                  txt("Episode 2: heat", cfg.FONT["small"], cfg.HEAT).next_to(right, DOWN, buff=0.25))
    scene.add(left[1], right[1])
    scene.play(FadeIn(left[0]), FadeIn(left[2]), FadeIn(left[3]), FadeIn(nu), FadeIn(tags[0]), run_time=0.8)
    scene.bring_to_front(left[1], left[2])
    scene.play(FadeIn(right[0]), FadeIn(right[2]), FadeIn(al), FadeIn(tags[1]), run_time=0.8)
    scene.bring_to_front(right[1], right[2])
    scene.play(spread.to(left, 1.0), run_time=5.0, rate_func=linear)
    both = eq(r"\text{both in}\ \mathrm{m^2/s}", cfg.FONT["label"], cfg.GEOM).move_to([0, 2.75, 0])
    play_in(scene, t, 4, FadeIn(both, shift=DOWN * 0.1), run_time=0.7)

    # --- 4. same units, same idea: the first bridge -------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(spread.to(left, 0.02), run_time=0.8)
    scene.play(spread.to(left, 1.0), run_time=4.5, rate_func=linear)
    bridge = chip("same units, same idea", cfg.RESULT, cfg.FONT["body"]).move_to([0, -3.3, 0])
    scene.play(FadeOut(tags), FadeIn(bridge, scale=1.05), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(bridge, color=cfg.RESULT, scale_factor=1.04)])
