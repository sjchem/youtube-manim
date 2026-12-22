"""Scene 04 — How easily does an ion move?

Two lanes on the left, "E" and "2E": a K⁺ badge in each drifts right and drops
a faint footprint every second; the lower one (field doubled) covers twice the
distance. On the right, axes |E| → v get two points, the second twice as high
(``cm.DRIFT.v_at``: 1 and 2 V/cm). A line through the origin and the points is
named: its slope is the ionic mobility u, v = u|E|. A shallower Li⁺ line joins
it: in the same field, the more mobile ion drifts faster.

Then real speed, in real time: a shaded cylindrical model of a human hair's cross-section (75 µm,
illustrative) with a K⁺ ion crossing it at 7.6 µm/s (1 V/cm, ``cm.DRIFT``); a
timer runs 0 → 10 s and a distance readout climbs to 76 µm: "average drift
only".

Copper next to salt water (``cm.METAL`` / ``cm.SOLUTION`` in two
``SwarmPanel``s): yellow electrons stream past fixed copper atoms; in the
solution the ions themselves travel, + with the field and − against it.

Electrode handover (schematic): electrons glide along a wire into an electrode;
a glowing strip at its surface marks "a reaction hands the charge over"; in the
solution ions drift, cations toward the electrode. Last: current depends on
"how many ions" × "how easily each moves".
"""

from manim_scenes.lesson_flow import *


class Scene04Mobility(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "04", "How easily does an ion move?")
    D = cm.DRIFT
    e1, e2 = D.fields
    v1, v2 = D.v_at("K", e1), D.v_at("K", e2)

    # --- 0. double the field: twice the drift -----------------------------------------------------------------------------
    clock = ValueTracker(0.0)
    k_screen = 0.52 / e1                    # screen units per second per V/cm (slowed, scaled cartoon)
    lanes, ions, feet = VGroup(), VGroup(), VGroup()
    for row, (y, field) in enumerate([(2.0, e1), (0.2, e2)]):
        lane = RoundedRectangle(width=5.8, height=1.15, corner_radius=0.3, stroke_color=cfg.MUTED, stroke_width=2.5,
                                fill_color=cfg.PANEL, fill_opacity=0.7).move_to([-3.6, y, 0])
        arrows = VGroup(*[Arrow([-6.2, y + 0.75 + 0.16 * j, 0], [-1.0, y + 0.75 + 0.16 * j, 0], buff=0,
                                color=cfg.FIELD, stroke_width=4, max_tip_length_to_length_ratio=0.04)
                          for j in range(int(round(field / e1)))])
        name = eq(r"\vec E" if row == 0 else r"2\vec E", cfg.FONT["body"], cfg.FIELD).next_to(lane, LEFT, buff=0.12)
        start_x = lane.get_left()[0] + 0.45
        ion = ion_badge(1, 0.24).move_to([start_x, y, 0])
        ion.add_updater(lambda m, x0=start_x, yy=y, f=field: m.move_to([x0 + k_screen * f * clock.get_value(), yy, 0]))
        steps = VGroup(*[Dot([start_x + k_screen * field * s, y, 0], radius=0.06, color=cfg.CATION).set_opacity(0.0)
                         for s in range(1, 6)])
        steps.add_updater(lambda m: [d.set_opacity(0.55 if clock.get_value() >= i + 1 else 0.0) for i, d in enumerate(m)])
        decorative(steps)
        lanes.add(VGroup(lane, arrows, name))
        ions.add(ion)
        feet.add(steps)
    k_tag = VGroup(chem("K^{+}", cfg.FONT["small"], cfg.POTASSIUM), note("slowed down", cfg.MUTED, cfg.FONT["small"]))
    k_tag.arrange(RIGHT, buff=0.35).move_to([-3.6, -1.0, 0])
    scene.play(FadeIn(lanes), FadeIn(feet), FadeIn(ions), FadeIn(k_tag), run_time=0.8)

    axes = plot_axes((0, 2.5), (0, 20), x_length=4.6, y_length=4.2, at=[3.9, 0.3, 0], x_label=r"|\vec E|",
                     y_label="v", x_color=cfg.FIELD, y_color=cfg.MOBILITY, x_ticks=(1, 2))
    scene.play(FadeIn(axes), clock.animate.set_value(1.4), run_time=1.4,
               rate_func=linear)
    scene.play(clock.animate.set_value(3.8), run_time=2.4, rate_func=linear)
    p1 = bead(axes.c2p(e1, v1), cfg.MOBILITY, 0.13)
    p2 = bead(axes.c2p(e2, v2), cfg.MOBILITY, 0.13)
    guide = DashedLine(axes.c2p(e2, v1), axes.c2p(e2, v2), color=cfg.GOLD, stroke_width=3)
    twice = txt("×2", cfg.FONT["body"], cfg.GOLD).next_to(guide, RIGHT, buff=0.15)
    play_in(scene, t, 1, FadeIn(p1, scale=0.6), FadeIn(p2, scale=0.6), Create(guide), FadeIn(twice), run_time=0.8)

    # --- 1. the constant in between: mobility -----------------------------------------------------------------------------
    beat(scene, t, 1)
    for m in (*ions, *feet):
        m.clear_updaters()
    scene.play(FadeOut(VGroup(lanes, ions, feet, k_tag)), FadeOut(guide), FadeOut(twice), run_time=0.6)
    scene.play(VGroup(axes, p1, p2).animate.shift(LEFT * 4.6), run_time=0.8)
    x_end = 2.35
    k_line = curve_on(axes, lambda e: D.v_at("K", e), 0, x_end, cfg.MOBILITY, samples=2)
    k_name = chem("K^{+}", cfg.FONT["body"], cfg.MOBILITY).next_to(axes.c2p(x_end, D.v_at("K", x_end)), RIGHT, buff=0.15)
    scene.play(Create(k_line), run_time=1.0)
    scene.play(FadeIn(k_name), run_time=0.4)
    slope = lines("slope =", "ionic mobility, u", color=cfg.MOBILITY, size=cfg.FONT["body"]).move_to([4.9, 2.3, 0])
    law = eq_chip(r"v = u\,|\vec E|", cfg.MOBILITY, cfg.FONT["section"]).move_to([4.9, 0.7, 0])
    scene.play(FadeIn(slope, shift=LEFT * 0.1), run_time=0.6)
    scene.play(FadeIn(law, shift=UP * 0.1), run_time=0.8)
    scene.wait(1.8)
    li_line = curve_on(axes, lambda e: D.v_at("Li", e), 0, x_end, cfg.LITHIUM, samples=2)
    li_name = chem("Li^{+}", cfg.FONT["body"], cfg.LITHIUM).next_to(axes.c2p(x_end, D.v_at("Li", x_end)), RIGHT, buff=0.15)
    scene.play(Create(li_line), run_time=1.0)
    scene.play(FadeIn(li_name), run_time=0.4)
    probe = DashedLine(axes.c2p(e1, 0), axes.c2p(e1, v1), color=cfg.FIELD, stroke_width=3)
    faster = lines("same field:", "the more mobile ion", "drifts faster", color=cfg.WHITE, size=cfg.FONT["small"])
    faster.move_to([4.9, -1.2, 0])
    scene.play(Create(probe), run_time=0.6)
    play_in(scene, t, 2, FadeIn(faster, shift=UP * 0.1), run_time=0.7)

    # --- 2. real speed, real time: a hair's width in ten seconds ----------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.5)
    radius = D.hair_um / 24
    sample = Stage(at=[0, .35, 0], yaw=.12, pitch=.12, distance=35)
    strand = Drum(ORIGIN, radius, 1.84, "#8B5D37", axis=(0, 1, 0),
                  stripe="#A77447", rim="#B08158", sectors=8)
    sample.add_body(strand)
    hair = sample.world
    um = hair.width / D.hair_um
    x_curve = np.linspace(-.9 * radius, .9 * radius, 36)
    z_curve = np.sqrt(radius**2 - x_curve**2) + .008
    scales = VGroup()
    for y in np.linspace(-1.52, 1.52, 9):
        xyz = np.column_stack([x_curve, y + .24 * (x_curve / radius)**2, z_curve])
        edge = VMobject(stroke_color="#D7A577", stroke_width=2.0, stroke_opacity=.3)
        edge.set_points_smoothly(sample.project(xyz)[0])
        scales.add(edge)
    decorative(scales)
    hair_tag = note(f"a human hair: about {D.hair_um:.0f} µm across (illustrative)", "#E7C9A0",
                    cfg.FONT["small"]).next_to(hair, UP, buff=0.18)
    x0 = hair.get_left()[0]
    trip = ValueTracker(0.0)
    k_ion = ion_badge(1, 0.3).move_to([x0, 0.35, 0])
    k_ion.add_updater(lambda m: m.move_to([x0 + D.v_um_s * trip.get_value() * um, 0.35, 0]))
    path = always_redraw(lambda: Line([x0, 0.35, 0], [x0 + D.v_um_s * trip.get_value() * um + 1e-4, 0.35, 0],
                                      stroke_color=cfg.POTASSIUM, stroke_width=5, stroke_opacity=0.6))
    speed = VGroup(chem("K^{+}", cfg.FONT["body"], cfg.POTASSIUM),
                   txt(f"at {e1:.0f} V/cm:  {D.v_um_s:.1f} µm/s", cfg.FONT["body"], cfg.WHITE)).arrange(RIGHT, buff=0.3)
    speed.move_to([0, -2.53, 0])

    def live(name: str, fn, decimals: int, unit: str, color: str, at) -> VGroup:
        num = DecimalNumber(fn(), num_decimal_places=decimals, font_size=72, color=color)
        unit_m = txt(unit, cfg.FONT["body"], color)
        row = VGroup(num, unit_m).arrange(RIGHT, buff=0.18, aligned_edge=DOWN)
        head = txt(name, cfg.FONT["small"], cfg.MUTED)
        group = VGroup(head, row).arrange(DOWN, buff=0.2).move_to(at)
        anchor = row.get_left()

        def follow(m: VGroup) -> None:
            m[0].set_value(fn())
            m.arrange(RIGHT, buff=0.18, aligned_edge=DOWN).move_to(anchor, aligned_edge=LEFT)

        row.add_updater(follow)
        return group

    timer = live("time", trip.get_value, 1, "s", cfg.GOLD, [-5.2, 0.35, 0])
    dist = live("distance", lambda: D.v_um_s * trip.get_value(), 0, "µm", cfg.POTASSIUM, [5.2, 0.35, 0])
    real = note("real time · average drift only", cfg.MUTED, cfg.FONT["small"]).move_to([0, -3.2, 0])
    scene.play(FadeIn(hair), FadeIn(scales), FadeIn(hair_tag), run_time=0.7)
    scene.play(FadeIn(k_ion), FadeIn(path), FadeIn(speed), FadeIn(timer), FadeIn(dist), FadeIn(real), run_time=0.7)
    scene.play(trip.animate.set_value(D.seconds), run_time=D.seconds, rate_func=linear)
    play_in(scene, t, 3, Indicate(dist, color=cfg.GOLD, scale_factor=1.08), run_time=0.8)

    # --- 3. a metal versus salt water -------------------------------------------------------------------------------------
    beat(scene, t, 3)
    for m in (k_ion, path, *timer[1], timer[1], *dist[1], dist[1]):
        m.clear_updaters()
    clear(scene, run_time=0.5)
    flow = ValueTracker(0.0)
    flow.add_updater(lambda m, dt: m.increment_value(dt))
    scene.add(flow)
    cu = SwarmPanel(cm.METAL, flow.get_value, at=[-3.55, 0.55, 0], unit=1.25, metal=True)
    sw = SwarmPanel(cm.SOLUTION, flow.get_value, at=[3.55, 0.55, 0], unit=1.25, waters=14, ion_r=0.15)
    cu_tag = lines("copper: electrons flow,", "the atoms stay put", color=cfg.ELECTRON, size=cfg.FONT["small"])
    sw_tag = lines("salt water:", "the ions themselves travel", color=cfg.CATION, size=cfg.FONT["small"])
    cu_tag.next_to(cu.box, DOWN, buff=0.35)
    sw_tag.next_to(sw.box, DOWN, buff=0.35)
    on = lambda: 1.0                                     # noqa: E731
    fa, fb = field_arrows(cu, on, rows=(1.15,)), field_arrows(sw, on, rows=(1.15,))
    schematic = note("schematic · slowed down", cfg.MUTED, cfg.FONT["small"]).move_to([0, 3.35, 0])
    scene.play(FadeIn(cu), FadeIn(fa), run_time=0.7)
    scene.play(FadeIn(cu_tag), FadeIn(schematic), run_time=0.5)
    scene.wait(2.0)
    scene.play(FadeIn(sw), FadeIn(fb), run_time=0.7)
    play_in(scene, t, 4, FadeIn(sw_tag), run_time=0.5)

    # --- 4. the handover at the electrode ---------------------------------------------------------------------------------
    beat(scene, t, 4)
    for m in (cu, sw, fa, fb):
        m.clear_updaters()
    flow.clear_updaters()
    clear(scene, run_time=0.5)
    run = ValueTracker(0.0)
    run.add_updater(lambda m, dt: m.increment_value(dt))
    scene.add(run)
    ex = -1.6
    wire = VMobject(stroke_color=cfg.COPPER, stroke_width=14).set_points_as_corners(
        [[-6.8, 2.35, 0], [ex, 2.35, 0], [ex, 1.1, 0]])
    rod = RoundedRectangle(width=0.5, height=3.9, corner_radius=0.08, stroke_width=0, fill_color=cfg.COPPER,
                           fill_opacity=0.95).move_to([ex, -0.4, 0])
    bath = RoundedRectangle(width=7.4, height=3.3, corner_radius=0.25, stroke_color=cfg.WATER_O, stroke_width=3,
                            fill_color=cfg.WATER_O, fill_opacity=0.12).move_to([2.0, -0.95, 0])
    surface = Rectangle(width=0.16, height=2.7, stroke_width=0, fill_color=cfg.GOLD,
                        fill_opacity=0.5).move_to([ex + 0.33, -1.0, 0])
    surface.add_updater(lambda m: m.set_fill(opacity=0.35 + 0.3 * np.sin(5.0 * run.get_value()) ** 2))
    decorative(surface)
    corners = np.array([[-6.8, 2.35], [ex, 2.35], [ex, 1.1], [ex, -1.4]])
    seg = np.linalg.norm(np.diff(corners, axis=0), axis=1)
    total = float(seg.sum())

    def on_wire(s: float) -> np.ndarray:
        for (a, b), L in zip(zip(corners[:-1], corners[1:]), seg):
            if s <= L:
                p = a + (b - a) * s / L
                return np.array([p[0], p[1], 0.0])
            s -= L
        return np.array([*corners[-1], 0.0])

    starts = np.linspace(0, total, 12, endpoint=False)
    electrons = VGroup(*[bead(ORIGIN, cfg.ELECTRON, 0.11, glow=0.5) for _ in starts])
    decorative(electrons)

    def glide(m: VGroup) -> None:
        for e, s0 in zip(m, starts):
            s = (s0 + 1.3 * run.get_value()) % total
            e.move_to(on_wire(s) + (RIGHT * 0.0))
            set_alpha(e, 1.0 if s < total - 1.4 else max(0.0, (total - s) / 1.4))

    electrons.add_updater(glide)
    glide(electrons)
    S = cm.SOLUTION
    sol_ions = VGroup(*[ion_badge(int(sg), 0.17) for sg in S.signs])
    sx0, sy0 = bath.get_right()[0] - 0.3, bath.get_bottom()[1] + 0.35

    def swim(m: VGroup) -> None:
        p = S.at(run.get_value() + 2.0)
        span = bath.width - 1.2
        for b, (x, y) in zip(m, p):
            m_x = sx0 - (x / S.width) * span            # cations drift toward the electrode (left)
            b.move_to([m_x, sy0 + y * (bath.height - 0.7) / S.height, 0])

    sol_ions.add_updater(swim)
    swim(sol_ions)
    e_tag = txt("electrons in the wire", cfg.FONT["small"], cfg.ELECTRON).move_to([-4.3, 2.95, 0])
    i_tag = txt("ions in the solution", cfg.FONT["small"], cfg.WATER_O).next_to(bath, DOWN, buff=0.25)
    scene.play(FadeIn(wire), FadeIn(rod), FadeIn(bath), FadeIn(electrons), run_time=0.8)
    scene.play(FadeIn(e_tag), run_time=0.5)
    scene.wait(2.5)
    scene.play(FadeIn(sol_ions), FadeIn(i_tag), run_time=0.7)
    scene.wait(2.0)
    scene.play(FadeIn(surface), run_time=0.5)
    hand = lines("a reaction at", "the surface hands", "the charge over", color=cfg.GOLD, size=cfg.FONT["body"])
    hand.move_to([-4.7, -0.5, 0])
    pointer = Arrow(hand.get_right() + RIGHT * 0.05, surface.get_left() + LEFT * 0.35, buff=0.05, color=cfg.GOLD,
                    stroke_width=5, max_tip_length_to_length_ratio=0.25)
    tag = note("schematic", cfg.MUTED, cfg.FONT["small"]).move_to([4.6, 2.35, 0])
    play_in(scene, t, 5, FadeIn(hand), GrowArrow(pointer), FadeIn(tag), run_time=0.8)

    # --- 5. what the current depends on -----------------------------------------------------------------------------------
    beat(scene, t, 5)
    for m in (electrons, sol_ions, surface):
        m.clear_updaters()
    run.clear_updaters()
    clear(scene, run_time=0.5)
    crowd = VGroup(*[ion_badge(1 if i % 2 == 0 else -1, 0.32) for i in range(9)]).arrange_in_grid(3, 3, buff=0.26)
    crowd.move_to([-4.6, 0.6, 0])
    mover = VGroup(ion_badge(1, 0.3), Arrow(ORIGIN, RIGHT * 1.6, buff=0, color=cfg.MOBILITY, stroke_width=7,
                                              max_tip_length_to_length_ratio=0.25)).arrange(RIGHT, buff=0.15)
    mover.move_to([0.4, 0.6, 0])
    times = eq(r"\times", cfg.FONT["title"], cfg.WHITE).move_to([-2.0, 0.6, 0])
    gives = eq(r"\rightarrow", cfg.FONT["title"], cfg.WHITE).move_to([2.55, 0.6, 0])
    amps = txt("current", cfg.FONT["section"], cfg.CURRENT).move_to([4.6, 0.6, 0])
    many = lines("how many", "ions", color=cfg.WHITE, size=cfg.FONT["body"]).next_to(crowd, DOWN, buff=0.4)
    easy = lines("how easily", "each moves", color=cfg.MOBILITY, size=cfg.FONT["body"]).next_to(mover, DOWN, buff=0.4)
    scene.play(FadeIn(crowd, lag_ratio=0.1), FadeIn(many), run_time=1.0)
    scene.play(FadeIn(times), FadeIn(mover, shift=RIGHT * 0.2), FadeIn(easy), run_time=0.9)
    scene.play(FadeIn(gives), FadeIn(amps, shift=LEFT * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda left_s: [Indicate(amps, color=cfg.GOLD, scale_factor=1.06)])
