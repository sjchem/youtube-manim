"""Scene 11 — Gone before you can look. A huge 3D crowd of grey crashes with one
violet one hidden in it. A Higgs boson flares and is gone; beside a whole atom,
the light it could have sent has moved less than a hundredth of the radius. The
ATLAS detector opens like an onion, layer by layer, next to a person for scale.
Two yellow flashes fly out; their energies and the angle between them give the
mass, 125 GeV. Then dozens of ordinary pairs fill the picture.
"""

from manim_scenes.common import *
from manim_scenes.higgs_props import *


class Scene11Detector(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "11")
    clock = Knob(0.0)

    # --- 0. One in three billion ---------------------------------------------------------------------------------------
    crowd = Stage((0.0, 0.0, 0.0), zoom=1.0, yaw=-0.5, pitch=0.32, sway=0.04, distance=16)
    drive(crowd, clock, 1.0)
    rng = np.random.default_rng(cfg.SEED + 11)
    spots = rng.uniform(-1, 1, (1250, 3)) * [8.2, 4.4, 5.5]
    phase = rng.uniform(0, 2 * PI, len(spots))
    for part in np.array_split(np.arange(len(spots)), 3):
        dots = GlowDots(lambda part=part: spots[part] + 0.10 * np.column_stack([np.sin(0.9 * clock.value + phase[part]),
                                                                                 np.cos(0.8 * clock.value + 2 * phase[part]), 0 * part]),
                        cfg.MUTED, radius=0.034, reach=2.0, alpha=0.65)
        dots.keep_in_frame = False
        crowd.add_body(dots)
    rare = Ball((1.5, 0.5, 1.0), 0.15, cfg.HIGGS, layers=20)
    shine = Halo(rare, cfg.HIGGS, reach=6.0, layers=16, peak=0.4)
    rare.bias, shine.bias = 6, 5
    hidden(rare, shine)
    crowd.add_body(shine, rare)
    show(scene, crowd, 1.0)
    cue(scene, t, beat_time(scene, 0) + 7 / PACE)
    odds = chip(f"1 in {fx(pm.collisions_per_higgs() / 1e9)} billion", cfg.HIGGS).move_to(DOWN * 3.35)
    scene.play(crowd.fade(rare, 1.0), crowd.fade(shine, 1.0), FadeIn(odds, shift=UP * 0.1), run_time=0.8)
    play_in(scene, t, 1, *crowd.turn(yaw=0.25), crowd.zoom_to(1.35), run_time=8.0, rate_func=smooth)

    # --- 1. Gone ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, crowd, 0.5, FadeOut(odds))
    blink = Stage((0.0, 0.2, 0.0), zoom=1.5, yaw=0.0, pitch=0.15, sway=0.05, distance=16)
    drive(blink, clock, 1.0)
    boson = Ball((0, 0, 0), 0.62, cfg.HIGGS, "H", layers=36)
    aura = Halo(boson, cfg.HIGGS, reach=3.4, layers=18, peak=0.34)
    blink.add_body(aura, boson)
    show(scene, blink, 0.5)
    scene.play(blink.fade(boson, 0.0), blink.fade(aura, 0.0, rate_func=rate_functions.ease_in_quad), run_time=0.7)
    hide(scene, blink, 0.2)
    near = Stage((0.0, 0.25, 0.0), zoom=1.75, yaw=-0.3, pitch=0.2, sway=0.03, distance=16)
    drive(near, clock, 1.0)
    atom = Atom(near, clock, size=1.4, dots=420, protons=1, neutrons=0, dot_radius=0.03)
    show(scene, near, 0.8)
    cue(scene, t, beat_time(scene, 1) + 21 / PACE)
    # The nucleus is at the origin; light from it covers this share of the atom's radius (drawn as a dot there).
    share = pm.light_crossing_of_atom()
    flash = Ball(lambda: np.array([1.4 * share, 0.0, 0.0]), 0.035, cfg.PHOTON, layers=12)
    ping = Halo(flash, cfg.PHOTON, reach=4.0, layers=14, peak=0.5)
    flash.bias, ping.bias = 60, 59
    hidden(flash, ping)
    near.add_body(ping, flash)
    pointer = VecArrow(lambda: near.screen_point([1.4 * share, 0, 0]) + UP * 0.05 + RIGHT * 2.2 + UP * 1.5,
                       lambda: near.screen_point([1.4 * share, 0, 0]) + RIGHT * 0.22 + UP * 0.2, cfg.PHOTON, width=0.09, tip_len=0.3)
    scene.add(pointer)
    reach = chip("light gets no further than this", cfg.PHOTON).move_to(DOWN * 3.35)
    scene.play(near.fade(flash, 1.0), near.fade(ping, 1.0), pointer.grow_in(), FadeIn(reach, shift=UP * 0.1), run_time=0.8)
    play_in(scene, t, 2, near.zoom_to(1.95), *near.turn(yaw=0.0), run_time=4.4, rate_func=smooth)

    # --- 2. A detector like an onion ----------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.remove(pointer)
    hide(scene, near, 0.5, FadeOut(reach))
    hall = Stage((0.3, 0.08, 0.0), zoom=1.02, yaw=-0.75, pitch=0.22, sway=0.03, distance=17)
    drive(hall, clock, 1.0)
    onion = Onion(hall, half=3.2)
    beam = Tube(np.array([[-4.2, 0, 0], [4.2, 0, 0]]), cfg.STEEL, width=5, opacity=0.65)
    beam.bias = 1.0
    hall.add_body(beam)
    # 25 m tall drawn as 4.5 units: a 1.8 m person is 0.32 units.
    metre = 2 * DETECTOR_LAYERS[-1][1] / pm.ATLAS_HEIGHT_M
    visitor = Pawn(hall, lambda: np.array([-3.2, -DETECTOR_LAYERS[-1][1], 1.9]), cfg.PERSON, tall=1.65 * metre)
    visitor.fade_in_place(0.0)
    show(scene, hall, 0.6)
    gap = (beat_time(scene, 2) + 20 / PACE - (float(scene.time) - t)) / 4
    for k in reversed(range(4)):
        scene.play(*onion.open(k), run_time=max(gap - 0.05, 0.6), rate_func=smooth)
    tall = chip(f"ATLAS cutaway  ·  {fx(pm.ATLAS_HEIGHT_M)} m tall", cfg.MEASURE).move_to(UP * 3.25)
    scene.play(FadeIn(tall, shift=UP * 0.1), *visitor.show(1.0), run_time=0.7)
    # Each layer lights up in turn as its kind of particle arrives.
    layer_label = None
    for k, (name, _, tint, _) in enumerate(DETECTOR_LAYERS):
        shell = onion.shells[k]
        if time_left(scene, t, 3) > 1.6:
            label = chip(name, tint).move_to(DOWN * 3.25)
            layer_label = swap(scene, layer_label, label, 0.32)
            scene.play(*[hall.fade(b, 0.12) for j in range(4) if j != k for b in onion.shells[j]], *[hall.fade(b, 1.0) for b in shell],
                       *hall.turn(yaw=-0.75 + 0.1 * (k + 1)), run_time=0.95)

    # --- 3. Two flashes ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(*[hall.fade(b, v) for k, v in enumerate((0.25, 0.75, 0.10, 0.30)) for b in onion.shells[k]], FadeOut(tall),
               *([FadeOut(layer_label)] if layer_label is not None else []),
               *visitor.show(0.0), hall.fade(beam, 0.5), run_time=0.6)
    angle = 2.4
    e1 = 60.0
    e2 = pm.partner_energy(e1, angle)
    # Both flashes lie in one plane that faces the viewer once the hall has turned.
    ways = [np.array([np.sin(s * angle / 2), np.cos(s * angle / 2), 0.0]) for s in (-1, 1)]
    run = Knob(0.0)
    out = DETECTOR_LAYERS[1][1] / np.cos(angle / 2)
    rays = [Curve(lambda w=w: flash_path(w, max(out * run.value, 0.02), waves=9, amp=0.10), cfg.PHOTON, width=6) for w in ways]
    spark = Ball((0, 0, 0), 0.24, cfg.HIGGS, layers=20)
    halo_ = Halo(spark, cfg.HIGGS, reach=4.5, layers=16, peak=0.4)
    for r in rays:
        r.bias = 30
    spark.bias, halo_.bias = 32, 31
    hidden(spark, halo_)
    hall.add_body(halo_, spark, *rays)
    scene.play(hall.fade(spark, 1.0), hall.fade(halo_, 1.0), *hall.turn(yaw=-0.25), run_time=0.8)
    scene.play(run.to(hall, 1.0, rate_func=rate_functions.ease_out_quad), hall.fade(spark, 0.0), hall.fade(halo_, 0.35), run_time=1.1)
    rare_note = chip(f"about {fx(1000 * pm.BR_GAMMA_GAMMA)} in 1000", cfg.PHOTON).move_to(DOWN * 3.35)
    cue(scene, t, beat_time(scene, 3) + 12 / PACE)
    scene.play(FadeIn(rare_note, shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 4, *hall.turn(yaw=-0.12), run_time=3.2, rate_func=smooth)

    # --- 4. Work back to the mass ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(rare_note), *[hall.fade(b, 0.0) for k in (0, 2, 3) for b in onion.shells[k]], *[hall.fade(b, 0.16) for b in onion.shells[1]],
               hall.fade(beam, 0.0), *hall.turn(yaw=0.0, pitch=0.08), hall.zoom_to(1.5), hall.glide((0.0, -0.55, 0.0)), run_time=0.9)
    fill = Knob(0.0)
    names = []
    for w, e in zip(ways, (e1, e2)):
        tower = Curve(lambda w=w, e=e: np.array([w * out, w * (out + max(e / 75 * fill.value, 0.01))]), cfg.GLUON, width=26, glow=True)
        tower.bias = 33
        hall.add_body(tower)
        tag = Tag(txt(f"{fx(e)} GeV", cfg.FONT["label"], cfg.GLUON), w * out, offset=RIGHT * (1.55 * np.sign(w[0])) + DOWN * 0.75)
        tag.presence = 0.0
        hall.add_overlay(tag)
        names.append(tag)
    scene.play(fill.to(hall, 1.0), *[hall.fade(n, 1.0) for n in names], run_time=1.0)
    sweep = Knob(0.02)
    arc = Curve(lambda: 0.75 * np.column_stack([np.sin(np.linspace(-1, 1, 40) * angle / 2 * sweep.value),
                                               np.cos(np.linspace(-1, 1, 40) * angle / 2 * sweep.value), np.zeros(40)]), cfg.WHITE, width=4)
    arc.bias = 34
    hall.add_body(arc)
    scene.play(sweep.to(hall, 1.0), run_time=0.9)
    cue(scene, t, beat_time(scene, 4) + 24 / PACE)
    answer = boxed(txt(f"mass  ≈  {fx(pm.invariant_mass(e1, e2, angle))} GeV", cfg.FONT["section"], cfg.HIGGS), cfg.HIGGS, buff=0.28).move_to(DOWN * 2.75)
    scene.play(FadeIn(answer, shift=UP * 0.1), hall.fade(halo_, 1.0), run_time=0.8)
    play_in(scene, t, 5, *hall.turn(yaw=0.18), run_time=3.6, rate_func=smooth)

    # --- 5. Which one? ------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(answer), hall.fade(hall, 0.0), run_time=0.5)
    retire_stage(scene, hall)
    many = Stage((0.0, 0.1, 0.0), zoom=0.95, yaw=-0.3, pitch=0.3, sway=0.04, distance=18)
    pairs = []
    pair_count = 20
    for i in range(pair_count):
        d = rng.normal(size=3)
        e = -d + 0.9 * rng.normal(size=3)
        at = rng.uniform(-1, 1, 3) * [5.0, 1.8, 2.6]
        for way in (d, e):
            c = Curve(at + flash_path(way, rng.uniform(0.8, 1.5), waves=4, amp=0.06), cfg.PHOTON, width=3.6)
            c.presence = 0.0
            pairs.append(c)
            many.add_body(c)
    scene.add(many)
    left = time_left(scene, t, 6)
    scene.play(LaggedStart(*[AnimationGroup(many.fade(pairs[2 * i], 0.8), many.fade(pairs[2 * i + 1], 0.8))
                             for i in range(pair_count)], lag_ratio=0.10),
               *many.turn(yaw=0.0), run_time=min(5.2, left - 2.2))
    ask = title_card("Which one?", "all of them look the same").scale(0.82)
    shade = decorative(Rectangle(width=11, height=3.6, stroke_width=0, fill_color=cfg.BG, fill_opacity=0.82).move_to(ask))
    shade.set_z_index(20)
    ask.set_z_index(21)
    scene.play(*[many.fade(ray, 0.22) for ray in pairs], FadeIn(shade), FadeIn(ask), run_time=0.8)
    finish(scene, t, many, drift=0.2)
