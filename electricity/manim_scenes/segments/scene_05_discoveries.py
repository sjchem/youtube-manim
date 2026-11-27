"""Scene 05 — from sparks to a steady current. A timeline runs along the
bottom (1800 → 1900) with a glowing marker that walks to each discovery.
Portraits come in on the left; each discovery plays on the right:
Volta's pile builds disc by disc on a 3D stage (zinc, brine felt, copper);
a spark spike gives way to a steady current trace; Ørsted's compass needle
swings when the wire carries current; Ohm's V = IR; Faraday's magnet plunges
into a coil and a meter needle kicks only while it moves; Maxwell's
electromagnetic wave travels on a 3D stage, then his own 1865 sentence;
Poynting's name glows as a promise. The scene ends on the open question.
"""

from manim_scenes.common import *

TL_Y = -3.35
YEARS = (1795, 1905)
PORTRAIT_AT = LEFT * 4.6 + UP * 0.55
RIGHT_AT = RIGHT * 2.6 + UP * 0.5


class Scene05Discoveries(Scene):
    def construct(self) -> None:
        play_scene(self)


def year_x(year: float) -> float:
    return mu.linear_map(year, YEARS, (-6.6, 6.6))


def timeline() -> VGroup:
    line = Line([-6.8, TL_Y, 0], [6.8, TL_Y, 0], stroke_color=cfg.MUTED, stroke_width=3)
    ticks = VGroup()
    for y in range(1800, 1901, 20):
        x = year_x(y)
        ticks.add(Line([x, TL_Y - 0.1, 0], [x, TL_Y + 0.1, 0], stroke_color=cfg.MUTED, stroke_width=2.5))
    decorative(ticks)
    return VGroup(line, ticks)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "05", "From sparks to a steady current")
    tl = timeline()
    pin = glow_dot([year_x(pm.HISTORY["volta"]), TL_Y, 0], cfg.GOLD, 0.12)
    year_tag = txt(str(pm.HISTORY["volta"]), cfg.FONT["small"], cfg.GOLD).next_to(pin, UP, buff=0.2)
    scene.play(Create(tl), FadeIn(pin), FadeIn(year_tag), run_time=0.8)

    def advance(year: int | str, x_year: float) -> list[Animation]:
        target = np.array([year_x(x_year), TL_Y, 0.0])
        new_tag = txt(str(year), cfg.FONT["small"], cfg.GOLD).next_to(target, UP, buff=0.2)
        old = year_tag.copy()
        year_tag.become(new_tag)
        year_tag.set_opacity(0)
        return [pin.animate.move_to(target), FadeOut(old, rate_func=lambda a: smooth(min(a / 0.45, 1.0))),
                year_tag.animate(rate_func=lambda a: smooth(max((a - 0.55) / 0.45, 0.0))).set_opacity(1)]

    # --- 1. Volta's pile ----------------------------------------------------------------------------------
    volta = portrait("volta", "Alessandro Volta", pm.HISTORY["volta"], height=3.3).move_to(PORTRAIT_AT)
    scene.play(FadeIn(volta, shift=RIGHT * 0.2), run_time=0.8)
    stage = Stage(RIGHT_AT + DOWN * 1.5, zoom=1.15, yaw=-0.5, pitch=0.35, sway=0.03)
    layers = []
    colours = [cfg.ZINC, cfg.FELT, cfg.COPPER]
    for k in range(15):
        d = Drum(np.array([0.0, 0.1 + k * 0.2, 0.0]), 0.8, 0.07, colours[k % 3], axis=(0, 1, 0), sectors=2)
        d.presence = 0.0
        layers.append(d)
    stage.add_body(*layers)
    scene.add(stage)
    stage.presence = 1.0
    scene.play(LaggedStart(*[stage.fade(d, 1.0) for d in layers], lag_ratio=0.25, suspend_mobject_updating=False), *stage.turn(yaw=-0.1), run_time=3.2)
    key = VGroup(*[VGroup(Square(0.3, stroke_width=0, fill_color=c, fill_opacity=1), txt(n, cfg.FONT["tiny"], cfg.WHITE))
                   .arrange(RIGHT, buff=0.15) for c, n in zip(colours, ["zinc", "brine cloth", "copper"])])
    key.arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 5.9 + UP * 1.4)
    pile = txt("voltaic pile: a battery", cfg.FONT["body"], cfg.WHITE).move_to(RIGHT_AT + UP * 2.5)
    scene.play(FadeIn(key), FadeIn(pile), run_time=0.8)

    # --- 2. Sparks vs steady ---------------------------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, stage, 0.6, FadeOut(key), FadeOut(pile))
    axes = plot_axes((0, 10), (0, 3), x_length=6.2, y_length=2.8, at=RIGHT_AT + DOWN * 0.2, x_label="t", y_label="I")
    spark = curve_on(axes, lambda x: 2.8 * np.exp(-((x - 1.0) / 0.12) ** 2), 0, 3, cfg.RED, samples=200)
    steady = curve_on(axes, lambda x: 1.4 * (1 - np.exp(-(x - 3.2) / 0.15)) if x > 3.2 else 0.0, 3.2, 10, cfg.VALID)
    scene.play(FadeIn(axes), run_time=0.5)
    scene.play(Create(spark), run_time=0.6)
    scene.play(Create(steady), run_time=1.4)
    s_lab = VGroup(txt("spark", cfg.FONT["small"], cfg.RED).next_to(axes.c2p(1.0, 2.8), RIGHT, buff=0.15),
                   txt("steady current", cfg.FONT["small"], cfg.VALID).next_to(axes.c2p(7, 1.4), UP, buff=0.2))
    scene.play(FadeIn(s_lab), run_time=0.6)

    # --- 3. Ørsted's compass -----------------------------------------------------------------------------------
    beat(scene, t, 2)
    oersted = portrait("oersted", "Hans Christian Ørsted", pm.HISTORY["oersted"], height=3.3).move_to(PORTRAIT_AT)
    scene.play(FadeOut(VGroup(axes, spark, steady, s_lab)), fade_through(volta, oersted),
               *advance(pm.HISTORY["oersted"], pm.HISTORY["oersted"]), run_time=0.9)
    wire = Line(RIGHT_AT + LEFT * 3.0 + UP * 0.9, RIGHT_AT + RIGHT * 3.0 + UP * 0.9, stroke_color=cfg.COPPER, stroke_width=14)
    turn = Knob(0.0)
    centre = RIGHT_AT + DOWN * 0.9
    dial = Circle(radius=1.45, stroke_color=cfg.MUTED, stroke_width=4, fill_color=cfg.PANEL, fill_opacity=0.9).move_to(centre)

    def needle():
        a = turn.value
        d = np.array([np.cos(a), np.sin(a), 0.0])
        side = np.array([-d[1], d[0], 0.0]) * 0.16
        north = Polygon(centre + d * 1.3, centre + side, centre - side, stroke_width=0, fill_color=cfg.MAGNET_N, fill_opacity=1)
        south = Polygon(centre - d * 1.3, centre + side, centre - side, stroke_width=0, fill_color=cfg.MAGNET_S, fill_opacity=1)
        return VGroup(north, south, Dot(centre, radius=0.07, color=cfg.WHITE))

    hand = live(VGroup(), needle)
    scene.play(Create(wire), FadeIn(dial), FadeIn(hand), run_time=0.8)
    on = Knob(0.0)
    charges = VGroup(*[electron_dot(ORIGIN, 0.07) for _ in range(10)])

    def slide(m):
        for k, d in enumerate(m):
            d.move_to(RIGHT_AT + UP * 0.9 + RIGHT * (((k * 0.6 - on.value) % 6.0) - 3.0))

    slide(charges)
    charges.add_updater(slide)
    scene.add(charges)
    drive(charges, on, 1.6)
    scene.play(turn.to(hand, PI / 2, rate_func=rate_functions.ease_out_back), run_time=1.4)
    linked = txt("electricity  ↔  magnetism", cfg.FONT["body"], cfg.B_FIELD).next_to(dial, DOWN, buff=0.4)
    scene.play(FadeIn(linked), run_time=0.6)

    # --- 4. Ohm ---------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    hand.clear_updaters()
    charges.clear_updaters()
    ohm = portrait("ohm", "Georg Ohm", pm.HISTORY["ohm"], height=3.3).move_to(PORTRAIT_AT)
    law = eq("V = I R", cfg.FONT["hero"], cfg.WHITE)
    law[0][0].set_color(cfg.VOLTAGE)
    law.move_to(RIGHT_AT)
    scene.play(FadeOut(VGroup(wire, dial, hand, charges, linked)), fade_through(oersted, ohm),
               *advance(pm.HISTORY["ohm"], pm.HISTORY["ohm"]), run_time=0.9)
    scene.play(Write(law), run_time=1.0)

    # --- 5. Faraday ------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    faraday = portrait("faraday", "Michael Faraday", pm.HISTORY["faraday"], height=3.3).move_to(PORTRAIT_AT)
    scene.play(FadeOut(law), fade_through(ohm, faraday), *advance(pm.HISTORY["faraday"], pm.HISTORY["faraday"]), run_time=0.9)
    coil_c = RIGHT_AT + RIGHT * 0.9 + UP * 0.3
    coil = VGroup(*[Ellipse(width=0.75, height=2.3, stroke_color=cfg.COPPER, stroke_width=7).move_to(coil_c + RIGHT * (k - 3) * 0.42)
                    for k in range(7)])
    pos = Knob(-3.9)
    magnet = VGroup(Rectangle(width=1.3, height=0.8, stroke_width=0, fill_color=cfg.MAGNET_N, fill_opacity=1),
                    Rectangle(width=1.3, height=0.8, stroke_width=0, fill_color=cfg.MAGNET_S, fill_opacity=1)).arrange(LEFT, buff=0)
    magnet.add(txt("N", cfg.FONT["small"], cfg.WHITE).move_to(magnet[0]), txt("S", cfg.FONT["small"], cfg.WHITE).move_to(magnet[1]))
    magnet.add_updater(lambda m: m.move_to(coil_c + RIGHT * pos.value))
    meter_c = RIGHT_AT + DOWN * 2.35 + RIGHT * 0.9
    meter_arc = Arc(radius=1.1, start_angle=PI / 6, angle=2 * PI / 3, stroke_color=cfg.MUTED, stroke_width=5, arc_center=meter_c)
    last = {"x": pos.value, "kick": 0.0}

    def meter_needle():
        speed = (pos.value - last["x"])
        last["x"] = pos.value
        last["kick"] = 0.7 * last["kick"] + 0.3 * float(np.clip(speed * 9, -1, 1))
        a = PI / 2 - last["kick"] * 0.9
        return Line(meter_c, meter_c + 1.05 * np.array([np.cos(a), np.sin(a), 0.0]), stroke_color=cfg.GOLD, stroke_width=6)

    needle2 = live(VGroup(), meter_needle)
    scene.play(FadeIn(coil), FadeIn(magnet), Create(meter_arc), FadeIn(needle2), run_time=0.7)
    scene.play(pos.to(magnet, 1.2, rate_func=smooth), run_time=1.4)
    scene.play(pos.to(magnet, -3.9, rate_func=smooth), run_time=1.4)
    induce = txt("a changing field drives a current", cfg.FONT["small"], cfg.VALID).move_to(RIGHT_AT + UP * 2.4)
    scene.play(FadeIn(induce), run_time=0.6)

    # --- 6. Maxwell ------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    magnet.clear_updaters()
    needle2.clear_updaters()
    maxwell = portrait("maxwell", "James Clerk Maxwell", "1860s", height=3.3).move_to(PORTRAIT_AT)
    scene.play(FadeOut(VGroup(coil, magnet, meter_arc, needle2, induce)), fade_through(faraday, maxwell),
               *advance("1860s", pm.HISTORY["maxwell"]), run_time=0.9)
    phase = Knob(0.0)
    wave = Stage(RIGHT_AT + UP * 0.1, zoom=1.0, yaw=-0.75, pitch=0.3, sway=0.02)
    zs = np.linspace(-3.4, 3.4, 90)

    def e_curve():
        e, _ = pm.em_wave(zs, phase.value, wavelength=3.4)
        return np.column_stack([zs, 1.1 * e, np.zeros_like(zs)])

    def b_curve():
        _, b = pm.em_wave(zs, phase.value, wavelength=3.4)
        return np.column_stack([zs, np.zeros_like(zs), 1.1 * b])

    axis = Segment([-3.6, 0, 0], [3.6, 0, 0], cfg.MUTED, width=2.5, opacity=0.6)
    e_line = Curve(e_curve, cfg.E_FIELD, width=5)
    b_line = Curve(b_curve, cfg.B_FIELD, width=5)
    wave.add_body(axis, e_line, b_line)
    drive(wave, phase, 1.2)
    show(scene, wave, 0.8)
    tags = VGroup(eq(r"\vec E", cfg.FONT["section"], cfg.E_FIELD), eq(r"\vec B", cfg.FONT["section"], cfg.B_FIELD),
                  eq(r"\to\ c", cfg.FONT["section"], cfg.WHITE)).arrange(RIGHT, buff=0.7).move_to(RIGHT_AT + UP * 2.5)
    scene.play(FadeIn(tags), *wave.turn(yaw=-0.55), run_time=2.0)

    # --- 7. Light itself -------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    quote = quote_card(["…light is an electromagnetic disturbance…"], "J. C. Maxwell, 1865", width=8.4)
    quote.move_to(RIGHT_AT + DOWN * 0.3)
    hide(scene, wave, 0.5, FadeOut(tags))
    scene.play(FadeIn(quote, shift=UP * 0.15), run_time=0.9)

    # --- 8. Poynting -----------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    poynting = portrait("poynting", "John Henry Poynting", pm.HISTORY["poynting"], height=3.3).move_to(PORTRAIT_AT)
    scene.play(FadeOut(quote), fade_through(maxwell, poynting), *advance(pm.HISTORY["poynting"], pm.HISTORY["poynting"]),
               run_time=0.9)
    flowword = result_label("how energy moves", cfg.ENERGY, cfg.FONT["title"]).move_to(RIGHT_AT + UP * 0.4)
    later = txt("remember this name", cfg.FONT["body"], cfg.MUTED).next_to(flowword, DOWN, buff=0.5)
    scene.play(FadeIn(flowword, scale=1.1), run_time=0.8)
    scene.play(FadeIn(later), Indicate(poynting.frame, color=cfg.ENERGY, scale_factor=1.03), run_time=1.0)

    # --- 9. The open question --------------------------------------------------------------------------------------
    beat(scene, t, 8)
    q = VGroup(txt("What carries charge", cfg.FONT["title"], cfg.WHITE), txt("through matter?", cfg.FONT["title"], cfg.ELECTRON))
    q.arrange(DOWN, buff=0.25).move_to(UP * 0.4)
    clear(scene, run_time=0.5)
    scene.play(FadeIn(q, shift=UP * 0.15), run_time=0.6)
    finish(scene, t, fill=lambda s: [q.animate.scale(1.04)])
