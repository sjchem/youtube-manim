"""Scene 24 — the transistor. Bardeen, Brattain and Shockley (1947, Bell
Labs). A 3D field-effect transistor turns on its stage: a p-type silicon
block, blue n-type source and drain wells, a thin glassy oxide and a gold
gate. Gold field arrows grow down from the gate; a sheet of electrons fades
in beneath it (the channel) and streams from source to drain. Off: the
channel fades; on again. The view pulls back to a chip tiled with switches
that flicker. Device chips; "applied quantum physics"; a hot processor and
the next question.
"""

from manim_scenes.common import *


class Scene24Transistor(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "24", "The transistor")
    trio = Group(portrait("bardeen", "John Bardeen", pm.HISTORY["transistor"], height=3.0),
                 portrait("brattain", "Walter Brattain", pm.HISTORY["transistor"], height=3.0),
                 portrait("shockley", "William Shockley", pm.HISTORY["transistor"], height=3.0)).arrange(RIGHT, buff=1.0)
    trio.move_to(DOWN * 0.1)
    scene.play(LaggedStart(*[FadeIn(p, shift=UP * 0.15) for p in trio], lag_ratio=0.3), run_time=1.6)
    labs = chip("Bell Labs · the transistor", cfg.GOLD, cfg.FONT["body"]).move_to(DOWN * 3.3)
    scene.play(FadeIn(labs), run_time=0.6)

    # --- 2. A field-effect transistor in 3D -----------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.5)
    gate_v, flow = Knob(0.0), Knob(0.0)
    stage = Stage((0.0, -0.6, 0.0), zoom=1.05, yaw=-0.45, pitch=0.5, sway=0.02)
    substrate = Block(np.array([0.0, -0.6, 0.0]), (8.0, 1.2, 3.2), "#4A5E7A")
    source = Block(np.array([-2.8, -0.02, 0.0]), (1.8, 0.1, 2.6), "#2F7FD0")
    drain = Block(np.array([2.8, -0.02, 0.0]), (1.8, 0.1, 2.6), "#2F7FD0")
    oxide = Block(np.array([0.0, 0.08, 0.0]), (3.6, 0.16, 2.6), cfg.GLASS, opacity=0.55)
    gate = Block(np.array([0.0, 0.45, 0.0]), (3.4, 0.55, 2.4), cfg.GOLD)
    contacts = [Block(np.array([x, 0.45, 0.0]), (0.6, 0.8, 0.8), cfg.STEEL) for x in (-2.8, 2.8)]
    stage.add_body(substrate, source, drain, oxide, gate, *contacts)
    tags = [Tag(txt(name, cfg.FONT["small"], color), np.array(p)) for name, color, p in
            (("source", cfg.ELECTRON, (-2.8, 1.25, 0.0)), ("gate", cfg.WHITE, (0.0, 2.05, 0.0)), ("drain", cfg.ELECTRON, (2.8, 1.25, 0.0)))]
    stage.add_overlay(*tags)
    rng = np.random.default_rng(cfg.SEED + 24)
    base = np.column_stack([rng.uniform(-1.9, 1.9, 70), rng.uniform(-0.16, -0.06, 70), rng.uniform(-1.1, 1.1, 70)])
    channel = GlowDots(lambda: np.column_stack([(base[:, 0] + flow.value + 1.9) % 3.8 - 1.9, base[:, 1], base[:, 2]]),
                       cfg.ELECTRON, radius=0.05, alpha=lambda: gate_v.value)
    channel.bias = 30
    stage.add_body(channel)
    arrows = [Vector(np.array([x, 0.05, z]), np.array([x, -0.45, z]), cfg.E_FIELD, width=0.05, tip=0.16)
              for x in (-1.2, 0.0, 1.2) for z in (-0.7, 0.7)]
    hidden(*arrows)
    stage.add_overlay(*arrows)
    show(scene, stage, 1.0)
    fet = caption("a field-effect transistor", cfg.WHITE)
    scene.play(FadeIn(fet), *stage.turn(yaw=-0.25), run_time=1.6)

    # --- 3. Gate voltage -> field -> channel -> current ------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(*[stage.fade(a, 1.0) for a in arrows], run_time=0.8)
    scene.play(gate_v.to(stage, 1.0), run_time=1.2)
    drive(stage, flow, 1.0)
    ch = caption("gate field → conducting channel", cfg.ELECTRON)
    scene.play(fade_through(fet, ch), run_time=0.8)
    scene.wait(1.6)
    scene.play(gate_v.to(stage, 0.0), *[stage.fade(a, 0.0) for a in arrows], run_time=1.0)

    # --- 4. On. Off. -------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    on = chip("ON", cfg.VALID, cfg.FONT["title"]).move_to(UP * 3.0 + LEFT * 4.8)
    off = chip("OFF", cfg.RED, cfg.FONT["title"]).move_to(UP * 3.0 + LEFT * 4.8)
    scene.play(FadeIn(off), run_time=0.4)
    scene.play(fade_through(off, on), gate_v.to(stage, 1.0), *[stage.fade(a, 1.0) for a in arrows], run_time=0.8)
    scene.play(fade_through(on, off), gate_v.to(stage, 0.0), *[stage.fade(a, 0.0) for a in arrows], run_time=0.8)
    scene.play(fade_through(off, on), gate_v.to(stage, 1.0), *[stage.fade(a, 1.0) for a in arrows], run_time=0.8)
    switch = caption("a switch with no moving parts", cfg.VALID)
    scene.play(fade_through(ch, switch), run_time=0.6)

    # --- 5. Billions of them -------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stage, 0.5, FadeOut(on), FadeOut(switch))
    die = Square(6.4, stroke_color=cfg.GOLD, stroke_width=5, fill_color="#0B2238", fill_opacity=1).move_to(DOWN * 0.2)
    cells = VGroup()
    for i in range(24):
        for j in range(24):
            cells.add(Square(0.2, stroke_width=0, fill_color=cfg.ELECTRON, fill_opacity=0.25).move_to(
                die.get_corner(UL) + np.array([0.2 + i * 0.25, -0.2 - j * 0.25, 0])))
    pins = VGroup(*[Line(die.get_left() + UP * y + LEFT * 0.0, die.get_left() + UP * y + LEFT * 0.4, stroke_color=cfg.STEEL,
                         stroke_width=5) for y in np.linspace(-2.8, 2.8, 12)],
                  *[Line(die.get_right() + UP * y, die.get_right() + UP * y + RIGHT * 0.4, stroke_color=cfg.STEEL, stroke_width=5)
                    for y in np.linspace(-2.8, 2.8, 12)])
    scene.play(FadeIn(die), FadeIn(cells), FadeIn(pins), run_time=0.8)
    rng2 = np.random.default_rng(cfg.SEED + 25)
    lit = [cells[k] for k in rng2.choice(len(cells), 120, replace=False)]
    scene.play(LaggedStart(*[c.animate.set_fill(cfg.VALID, opacity=0.9) for c in lit], lag_ratio=0.01), run_time=1.4)
    billions = txt("billions of switches", cfg.FONT["section"], cfg.WHITE).move_to(UP * 3.5)
    scene.play(FadeIn(billions), run_time=0.5)

    # --- 6. Everything depends on it --------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    devices = VGroup(chip("smartphones", cfg.STATE, cfg.FONT["body"]), chip("computers", cfg.STATE, cfg.FONT["body"]),
                     chip("graphics processors", cfg.STATE, cfg.FONT["body"]), chip("AI accelerators", cfg.QUANTUM, cfg.FONT["body"]))
    devices[:2].arrange(RIGHT, buff=0.7)
    devices[2:].arrange(RIGHT, buff=0.7)
    VGroup(devices[:2], devices[2:]).arrange(DOWN, buff=0.6).move_to(UP * 0.3)
    scene.play(LaggedStart(*[FadeIn(d, shift=UP * 0.15) for d in devices], lag_ratio=0.3), run_time=1.6)
    quantum = txt("all built on controlling quantum materials", cfg.FONT["body"], cfg.QUANTUM).move_to(DOWN * 2.4)
    scene.play(FadeIn(quantum), run_time=0.7)

    # --- 7. Applied quantum physics -----------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    applied = result_label("applied quantum physics", cfg.QUANTUM, cfg.FONT["title"]).move_to(DOWN * 2.4)
    scene.play(fade_through(quantum, applied), run_time=0.9)

    # --- 8. But: resistance and heat ---------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    clear(scene, run_time=0.5)
    cpu = VGroup(Square(2.6, stroke_color=cfg.STEEL, stroke_width=5, fill_color=cfg.PANEL_2, fill_opacity=1),
                 Square(1.4, stroke_width=0, fill_color=cfg.HEAT, fill_opacity=0.6)).move_to(LEFT * 3.6)
    waves = VGroup(*[wave_curve(lambda x: 0.12 * np.sin(5 * x), -0.6, 0.6, cfg.HEAT, width=4).rotate(PI / 2).move_to(
        LEFT * 3.6 + UP * 2.0 + RIGHT * dx) for dx in (-0.6, 0.0, 0.6)])
    q = VGroup(txt("Why resistance?", cfg.FONT["title"], cfg.WHITE), txt("Why heat?", cfg.FONT["title"], cfg.HEAT))
    q.arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(RIGHT * 2.6)
    scene.play(FadeIn(cpu), FadeIn(waves, shift=UP * 0.2), run_time=0.8)
    scene.play(FadeIn(q, shift=LEFT * 0.15), run_time=0.8)
    finish(scene, t, fill=lambda s: [waves.animate.shift(UP * 0.3).set_opacity(0.4)])
