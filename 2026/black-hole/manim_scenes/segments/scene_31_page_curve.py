"""Scene 31 — the Page curve and islands. A dark horizon circle sends glowing
quanta outward; each stays tied by a teal dashed thread to a partner inside:
the radiation is entangled with the interior. Axes of radiation entropy
against evaporation time: the computed Hawking curve (red) climbs and keeps
climbing. Don Page (medallion, 1993) and the unitary Page curve (green) rise,
peak at the Page time (dashed marker) and fall back to zero as the black hole
disappears — both schematic. The gap between the curves is shaded red: the
paradox, labelled from the right with a pointer clear of the curves and marker.
Three chips name the 2019–2020 ideas: quantum extremal surfaces,
replica wormholes, islands. An island appears as a teal region inside the
horizon, linked to the cloud of radiation outside. A green chip (strong
theoretical evidence) and an orange one (not yet a complete, tested
description). Finally a jittered teal network relaxes into a smooth cyan
grid: perhaps spacetime emerges from quantum relationships.
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene31PageCurve(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "31")
    clock = Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    drive(motor, clock, 1.0)

    # --- 0. Radiation entangled with the interior --------------------------------------------------------------
    centre = LEFT * 3.2 + UP * 0.1
    horizon = Circle(radius=1.4, stroke_color=cfg.HORIZON, stroke_width=6, fill_color=cfg.VOID, fill_opacity=1).move_to(centre)
    scene.play(FadeIn(horizon), run_time=0.8)
    pairs = VGroup()
    for k, a in enumerate(np.linspace(0.4, 2 * np.pi + 0.4, 7, endpoint=False)):
        d = np.array([np.cos(a), np.sin(a), 0])
        inside = glow_dot(centre + d * 0.8, cfg.QUANTUM, 0.06)
        outside = glow_dot(centre + d * 1.6, cfg.GOLD, 0.06)
        thread = DashedLine(inside.get_center(), outside.get_center(), color=cfg.INFO, dash_length=0.08, stroke_width=2.5)
        thread.add_updater(lambda m, i=inside, o=outside: m.put_start_and_end_on(i.get_center(), o.get_center()))
        pairs.add(VGroup(thread, inside, outside))
    scene.play(LaggedStart(*[FadeIn(p) for p in pairs], lag_ratio=0.15), run_time=1.6)
    scene.play(*[p[2].animate.move_to(centre + (p[2].get_center() - centre) * 2.4) for p in pairs], run_time=2.4)
    entangled = chip("interior entanglement", cfg.INFO, cfg.FONT["body"]).move_to(DOWN * 3.1)
    play_in(scene, t, 1, FadeIn(entangled, shift=UP * 0.15), run_time=0.7)

    # --- 1. The radiation's entropy climbs ------------------------------------------------------------------
    beat(scene, t, 1)
    for p in pairs:
        p[0].clear_updaters()
    scene.play(FadeOut(VGroup(horizon, pairs, entangled)), run_time=0.5)
    axes = plot_axes((0, 1, 0.5), (0, 1.0, 0.5), x_length=8.4, y_length=4.4, at=RIGHT * 0.6 + DOWN * 0.4, x_label="t",
                     y_label=r"S_{\text{rad}}", x_color=cfg.MUTED, y_color=cfg.INFO)
    hawking = curve_on(axes, lambda x: float(pm.page_curve(np.array([x]))[0][0]) * 0.92, 0, 1, cfg.WARNING)
    page = curve_on(axes, lambda x: float(pm.page_curve(np.array([x]))[1][0]) * 0.92, 0, 1, cfg.GREEN)
    ends = VGroup(txt("forms", cfg.FONT["tiny"], cfg.MUTED).next_to(axes.c2p(0, 0), DOWN, buff=0.25),
                  txt("disappears", cfg.FONT["tiny"], cfg.MUTED).next_to(axes.c2p(0.9, 0), DOWN, buff=0.25))
    scene.play(Create(axes), FadeIn(ends), run_time=0.8)
    play_in(scene, t, 2, Create(hawking), run_time=2.4)

    # --- 2. Page, 1993: what unitarity demands -------------------------------------------------------------
    beat(scene, t, 2)
    don = portrait("page", "Don Page", pm.HISTORY["page"], height=2.2).move_to(LEFT * 5.9 + UP * 1.7)
    scene.play(FadeIn(don), run_time=0.8)
    scene.wait(3.6)
    scene.play(Create(page), run_time=4.0)
    tp = pm.page_time()
    marker = DashedLine(axes.c2p(tp, 0), axes.c2p(tp, 0.95), color=cfg.MUTED, dash_length=0.12)
    marker_tag = txt("Page time", cfg.FONT["small"], cfg.WHITE).next_to(axes.c2p(tp, 0.95), UP, buff=0.12)
    scene.play(Create(marker), FadeIn(marker_tag), run_time=0.8)
    scene.wait(4.0)
    zero = glow_dot(axes.c2p(1, 0), cfg.GREEN, 0.1)
    labels = VGroup(txt("Hawking", cfg.FONT["small"], cfg.WARNING).next_to(axes.c2p(0.98, 0.92), UP, buff=0.15),
                    txt("unitary", cfg.FONT["small"], cfg.GREEN).next_to(axes.c2p(0.84, 0.32), RIGHT, buff=0.2))
    scheme = txt("schematic", cfg.FONT["tiny"], cfg.MUTED).next_to(axes, DOWN, buff=0.45)
    play_in(scene, t, 3, FadeIn(zero, scale=2), FadeIn(labels), FadeIn(scheme), run_time=1.0)

    # --- 3. The gap is the paradox ---------------------------------------------------------------------------
    beat(scene, t, 3)
    xs = np.linspace(tp, 1, 60)
    top = [axes.c2p(x, float(pm.page_curve(np.array([x]))[0][0]) * 0.92) for x in xs]
    bottom = [axes.c2p(x, float(pm.page_curve(np.array([x]))[1][0]) * 0.92) for x in xs[::-1]]
    gap = Polygon(*top, *bottom, stroke_width=0, fill_color=cfg.WARNING, fill_opacity=0.22)
    # Keep the annotation outside the data: it must not cross the Page-time
    # marker or either curve. The pointer lands midway through the shaded gap.
    word = txt("the paradox", cfg.FONT["small"], cfg.WARNING)
    fit_width(word, 2.8)
    word.move_to(RIGHT * 6.4 + UP * 0.4)
    gap_x = 0.88
    gap_rates = pm.page_curve(np.array([gap_x]))
    gap_mid = 0.46 * float(gap_rates[0][0] + gap_rates[1][0])
    pointer = Arrow(word.get_left() + LEFT * 0.18, axes.c2p(gap_x, gap_mid), buff=0,
                    color=cfg.WARNING, stroke_width=2.5, tip_length=0.16)
    play_in(scene, t, 4, FadeIn(gap), FadeIn(word), GrowArrow(pointer), run_time=1.2)

    # --- 4. 2019–2020: new gravitational contributions -----------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(Group(axes, hawking, page, ends, don, marker, marker_tag, zero, labels, scheme, gap, word, pointer)), run_time=0.7)
    years = chip(f"{pm.HISTORY['islands']}–{pm.HISTORY['islands_2']}", cfg.GOLD, cfg.FONT["section"]).move_to(UP * 2.4)
    ideas = VGroup(*[chip(name, cfg.INFO, cfg.FONT["body"]) for name in
                     ("quantum extremal surfaces", "replica wormholes", "islands")]).arrange(DOWN, buff=0.4).move_to(DOWN * 0.6)
    scene.play(FadeIn(years), run_time=0.6)
    scene.wait(3.4)
    play_in(scene, t, 5, LaggedStart(*[FadeIn(i, shift=UP * 0.15) for i in ideas], lag_ratio=0.5), run_time=2.4)

    # --- 5. An island inside the black hole -------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(years), FadeOut(ideas), run_time=0.5)
    hole = Circle(radius=1.7, stroke_color=cfg.HORIZON, stroke_width=6, fill_color=cfg.VOID, fill_opacity=1).move_to(LEFT * 2.6)
    island = Ellipse(width=1.6, height=1.0, stroke_color=cfg.INFO, stroke_width=4, fill_color=cfg.INFO,
                     fill_opacity=0.3).move_to(LEFT * 2.8 + UP * 0.1)
    rng = np.random.default_rng(cfg.SEED + 31)
    cloud = VGroup(*[glow_dot(RIGHT * 3.0 + np.array([x, y, 0]), cfg.GOLD, 0.06) for x, y in rng.normal(0, 0.9, (26, 2))])
    threads = VGroup(*[DashedLine(island.get_center() + RIGHT * 0.6, d.get_center(), color=cfg.INFO, dash_length=0.1,
                                  stroke_width=2, stroke_opacity=0.6) for d in cloud[::3]])
    island_tag = txt("island", cfg.FONT["section"], cfg.INFO).next_to(hole, DOWN, buff=0.3)
    rad_tag = txt("radiation", cfg.FONT["section"], cfg.GOLD).move_to(RIGHT * 3.0 + DOWN * 2.3)
    scene.play(FadeIn(hole), FadeIn(cloud), FadeIn(rad_tag), run_time=0.8)
    scene.play(GrowFromCenter(island), FadeIn(island_tag), run_time=1.0)
    play_in(scene, t, 6, LaggedStart(*[Create(th) for th in threads], lag_ratio=0.1), run_time=1.6)

    # --- 6. Strong evidence; not yet complete ------------------------------------------------------------------
    beat(scene, t, 6)
    good = VGroup(check_mark(0.2), txt("strong theoretical evidence", cfg.FONT["body"], cfg.GREEN)).arrange(RIGHT, buff=0.25)
    open_ = VGroup(cross_mark(0.16, cfg.ORANGE), txt("not experimentally established", cfg.FONT["body"], cfg.ORANGE))
    open_.arrange(RIGHT, buff=0.25)
    VGroup(good, open_).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(UP * 3.0)
    scene.play(FadeIn(good, shift=DOWN * 0.15), run_time=0.7)
    scene.wait(2.4)
    play_in(scene, t, 7, FadeIn(open_, shift=DOWN * 0.15), run_time=0.7)

    # --- 7. Perhaps spacetime emerges ----------------------------------------------------------------------
    beat(scene, t, 7)
    scene.play(FadeOut(VGroup(hole, island, cloud, threads, island_tag, rad_tag, good, open_)), run_time=0.6)
    blend = Knob(0.0)
    n = 9
    grid_pts = np.array([[x, y, 0.0] for y in np.linspace(-2.2, 2.2, n) for x in np.linspace(-4.4, 4.4, n)])
    jitter = np.random.default_rng(cfg.SEED + 32).normal(0, 0.42, grid_pts.shape) * np.array([1, 1, 0])

    def node_pos():
        return grid_pts + jitter * (1 - blend.value)

    def build() -> VGroup:
        p = node_pos()
        color = mu.mix(cfg.INFO, cfg.SPACETIME, blend.value)
        lines = VGroup()
        for i in range(n):
            for j in range(n):
                k = i * n + j
                if j + 1 < n:
                    lines.add(Line(p[k], p[k + 1], stroke_color=color, stroke_width=2.5))
                if i + 1 < n:
                    lines.add(Line(p[k], p[k + n], stroke_color=color, stroke_width=2.5))
        dots = VGroup(*[Dot(q, radius=0.06 * (1 - blend.value) + 0.01, color=cfg.INFO) for q in p])
        return VGroup(lines, dots)

    web = live(VGroup(), build)
    emerge = chip("emergent spacetime?", cfg.SPACETIME, cfg.FONT["body"]).move_to(DOWN * 3.1)
    scene.play(FadeIn(web), run_time=0.8)
    scene.play(blend.to(web, 1.0, rate_func=smooth), FadeIn(emerge), run_time=3.6)
    finish(scene, t, fill=lambda s: [Indicate(emerge, color=cfg.WHITE, scale_factor=1.03, run_time=s)])
