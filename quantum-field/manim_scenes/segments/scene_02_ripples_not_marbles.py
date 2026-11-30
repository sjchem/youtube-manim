"""Scene 02 — ripples, not marbles. A polished electron sphere and a gold
"ball of light" turn on a 3D stage, then both are struck out. A field sheet
spreads beneath the electron: the sphere melts into the sheet and becomes a
glowing travelling ripple, a quantized excitation. Five sheets stack in 3D —
electron, electromagnetic, quark, gluon and Higgs fields — each carrying its
own ripple. Three short prompts appear one at a time over the moving sheets, then a short journey strip, and
the title card rises over a calm sheet.
"""

from manim_scenes.common import *

FIELDS = (("electron field", cfg.ELECTRON), ("electromagnetic field", cfg.PHOTON), ("quark fields", cfg.QUARK),
          ("gluon fields", cfg.GLUON), ("Higgs field", cfg.HIGGS))


class Scene02RipplesNotMarbles(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "02", "Ripples, not marbles")

    # --- 0-1. Not a sphere, not a ball of light ---------------------------------------------------------------------
    duo = Stage((0.0, -0.1, 0.0), zoom=1.0, yaw=0.0, pitch=0.2, sway=0.08)
    e_ball = Ball((-2.8, 0, 0), 1.0, cfg.ELECTRON, "e⁻")
    g_ball = Ball((2.8, 0, 0), 1.0, cfg.PHOTON, "γ")
    duo.add_body(Halo(e_ball, cfg.ELECTRON, reach=2.2), e_ball, Halo(g_ball, cfg.PHOTON, reach=2.2), g_ball)
    hidden(g_ball, *[b for b in duo.bodies if isinstance(b, Halo) and b.ball is g_ball])
    show(scene, duo, 1.2)
    beat(scene, t, 1)
    scene.play(*[duo.fade(b, 1.0) for b in duo.bodies if b.presence == 0], run_time=0.8)
    names = VGroup(txt('A solid sphere?', cfg.FONT["body"], cfg.ELECTRON).move_to(LEFT * 3.6 + DOWN * 2.6),
                   txt('A ball of light?', cfg.FONT["body"], cfg.PHOTON).move_to(RIGHT * 3.6 + DOWN * 2.6))
    scene.play(FadeIn(names[0], shift=UP * 0.2), run_time=0.7)
    scene.wait(1.6)
    scene.play(FadeIn(names[1], shift=UP * 0.2), run_time=0.7)
    scene.wait(1.2)
    crosses = VGroup(strike(names[0]), strike(names[1]))
    play_in(scene, t, 2, Create(crosses[0]), Create(crosses[1]), run_time=0.8)

    # --- 2. Excitations of fields --------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, duo, 0.6, FadeOut(names), FadeOut(crosses))
    clock, centre, amp = Knob(0.0), Knob(-3.0), Knob(0.0)
    stage = Stage((0.0, -0.7, 0.0), zoom=1.05, yaw=-0.35, pitch=0.42, sway=0.03)
    field_sheet(stage, lambda x, z: calm(x, z, clock.value) + packet(x, z, centre.value, amp.value), cfg.ELECTRON)
    ball = Ball((-3.0, 1.3, 0.0), 0.7, cfg.ELECTRON, "e⁻")
    stage.add_body(ball)
    drive(stage, clock, 1.0)
    show(scene, stage, 0.9)
    scene.play(stage.fade(ball, 0.0), amp.to(stage, 1.0), run_time=1.4)
    label = VGroup(txt('particles', cfg.FONT["body"], cfg.WHITE),
                   result_label('quantized field excitations', cfg.FIELD, cfg.FONT["body"])).arrange(DOWN, buff=0.18)
    label.move_to(UP * 2.9)
    scene.play(FadeIn(label, shift=DOWN * 0.15), centre.to(stage, 0.5, rate_func=linear), run_time=1.6)
    play_in(scene, t, 3, centre.to(stage, 3.5, rate_func=linear), run_time=1.1)

    # --- 3. Five fields fill space ------------------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, stage, 0.6, FadeOut(label))
    clock2 = Knob(0.0)
    tower = Stage((1.8, 0.45, 0.0), zoom=0.62, yaw=-0.25, pitch=0.27, sway=0.02, distance=60.0)
    tags = VGroup()
    for k, (name, color) in enumerate(FIELDS):
        y0 = 4.0 - 2.0 * k
        speed, start_x = 0.9 + 0.25 * k, -5.0 + 2.3 * k
        field_sheet(tower, lambda x, z, k=k, s=speed, x0=start_x: calm(x, z, clock2.value + k, 0.04)
                    + packet(x, z, (x0 + s * clock2.value) % 11.0 - 5.5, 0.55, k=3.0 + 0.5 * k, width=0.7),
                    color, y0=y0, nx=46, nz=7, span_x=5.2, span_z=1.4, width=1.8, opacity=0.75, glow=False)
        # A dedicated label column keeps the moving field sheets separate.
        label = txt(name.replace("electromagnetic field", "electromagnetic\nfield"), cfg.FONT["tiny"], color)
        tags.add(fit_width(label, 3.8))
    drive(tower, clock2, 1.0)
    show(scene, tower, 0.8)
    for k, tag in enumerate(tags):
        tag.move_to([-4.6, tower.screen_point((-5.2, 4.0 - 2.0 * k, 0.5))[1], 0])
        tag.align_to(LEFT * 6.45, LEFT)
    scene.play(LaggedStart(*[FadeIn(tag, shift=RIGHT * 0.2) for tag in tags], lag_ratio=0.35), run_time=3.0)
    play_in(scene, t, 4, *tower.turn(yaw=-0.15), run_time=4.0)

    # --- 4. Three questions ---------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(tags), tower.zoom_to(0.46), run_time=0.6)
    questions = VGroup(chip('Excitations?', cfg.FIELD, cfg.FONT["body"]),
                       chip('The vacuum?', cfg.FIELD, cfg.FONT["body"]),
                       chip('Different observers?', cfg.FIELD, cfg.FONT["body"]))
    for question in questions:
        question.move_to(DOWN * 2.75)
    fit_width(questions, 13.4)
    previous = None
    for q, wait in zip(questions, (2.6, 3.0, 0.0)):
        transition = fade_through(previous, q) if previous is not None else FadeIn(q, shift=UP * 0.2)
        scene.play(transition, run_time=0.8)
        scene.wait(wait)
        previous = q
    play_in(scene, t, 5, Indicate(questions[2], color=cfg.WHITE, scale_factor=1.04), run_time=1.2)

    # --- 5. The journey -------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    stops = VGroup(chip("magnets", cfg.B_FIELD, cfg.FONT["body"]), chip("light", cfg.PHOTON, cfg.FONT["body"]),
                   chip("quantum fields", cfg.FIELD, cfg.FONT["body"]),
                   chip("1 in a trillion", cfg.VALID, cfg.FONT["body"])).arrange(RIGHT, buff=0.7)
    fit_width(stops, 14.0)
    stops.move_to(UP * 0.2)
    links = VGroup(*[Arrow(stops[i].get_right(), stops[i + 1].get_left(), buff=0.1, color=cfg.MUTED, stroke_width=4)
                     for i in range(3)])
    hide(scene, tower, 0.6, FadeOut(previous))
    scene.play(LaggedStart(*[FadeIn(s, shift=RIGHT * 0.2) for s in stops], lag_ratio=0.4),
               LaggedStart(*[GrowArrow(a) for a in links], lag_ratio=0.4), run_time=3.2)
    welcome = txt('Quantum field theory', cfg.FONT["section"], cfg.WHITE).move_to(DOWN * 2.2)
    play_in(scene, t, 6, FadeIn(welcome, shift=UP * 0.15), run_time=0.9)

    # --- 6. Title card --------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    clock3 = Knob(0.0)
    under = Stage((0.0, -1.85, 0.0), zoom=0.75, yaw=-0.2, pitch=0.5, sway=0.02)
    field_sheet(under, lambda x, z: calm(x, z, clock3.value, 0.08) + packet(x, z, -4.0 + 1.6 * clock3.value, 0.5),
                cfg.FIELD, nx=60, nz=12, span_z=2.2, opacity=0.5, glow=False)
    drive(under, clock3, 1.0)
    card = title_card("What Is a Quantum Field Really?", "The Hidden Foundation of Reality").move_to(UP * 1.2)
    scene.play(FadeOut(stops), FadeOut(links), FadeOut(welcome), run_time=0.5)
    show(scene, under, 0.6, FadeIn(card, scale=1.06))
    finish(scene, t)
