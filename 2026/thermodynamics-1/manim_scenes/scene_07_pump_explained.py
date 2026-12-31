"""Scene 07 — Why the pump gets hot. The pump barrel returns, its piston
about to be pushed quickly ("little time to leak"). Then a 2D close-up,
labelled illustrative: one molecule (a shaded bead) with a gold speed arrow
flies at a steel piston face. With the piston still it bounces back with the
same arrow (``PISTON_HIT``: 3 → 3). "Now the piston moves inward" — a
three-second countdown — and the replay: the molecule meets the advancing
face and leaves with a longer arrow (3 → 5: speed + 2 × piston speed),
marked "faster" in coral. Back in 3D the piston is driven down quickly and
the whole gas reddens as its temperature climbs (quick-compression curve),
with a thermometer beside it. Closing line: no heat in (orange q struck
through with 0), energy in as work (blue) — "no heat transfer ≠ no energy
transfer".
"""

from manim_scenes.lesson_flow import *

HIT = pm.PISTON_HIT
V0 = 2.2
V1 = V0 / pm.PUMP.volume_ratio
X_START, WALL, SCALE = -5.6, 3.0, 0.55      # screen x of the molecule's start and the piston face; arrow units
MOL_R = 0.4                                 # bead radius: it touches the face at the hit


class Scene07PumpExplained(Scene):
    def construct(self) -> None:
        play_scene(self)


def bounce(piston_speed: float) -> SimpleNamespace:
    """A molecule (speed HIT.speed) running at a piston face moving left at ``piston_speed`` (illustrative units)."""
    clock = ValueTracker(0.0)
    v_in, v_out = HIT.speed, pm.bounce_speed(HIT.speed, piston_speed)
    t_hit = (WALL - MOL_R - X_START) / (v_in + piston_speed)

    def x_mol() -> float:
        s = clock.get_value()
        if s <= t_hit:
            return X_START + v_in * s
        return X_START + v_in * t_hit - v_out * (s - t_hit)

    def x_wall() -> float:
        s = clock.get_value()
        return WALL - piston_speed * min(s, t_hit + 0.6)

    def velocity() -> float:
        return v_in if clock.get_value() <= t_hit else -v_out

    face = Rectangle(width=0.5, height=3.2, stroke_color=mu.mix(cfg.STEEL, cfg.WHITE, 0.4), stroke_width=3,
                     fill_color=cfg.STEEL, fill_opacity=1)
    face.add_updater(lambda m: m.move_to([x_wall() + 0.25, 0.0, 0]))
    rod = Rectangle(width=2.6, height=0.36, stroke_width=0, fill_color="#9DB2C2", fill_opacity=1)
    rod.add_updater(lambda m: m.move_to([x_wall() + 0.5 + 1.3, 0.0, 0]))
    mol = bead([X_START, 0, 0], cfg.WARM_GAS, radius=MOL_R, glow=0.6)
    mol.add_updater(lambda m: m.move_to([x_mol(), 0.0, 0]))
    arrow = VecArrow(lambda: np.array([x_mol(), 0.0, 0.0]) + UP * 0.75,
                     lambda: np.array([x_mol() + SCALE * velocity(), 0.0, 0.0]) + UP * 0.75, cfg.GOLD, width=0.12)
    return SimpleNamespace(clock=clock, t_hit=t_hit, face=face, rod=rod, mol=mol, arrow=arrow, v_out=v_out,
                           total=t_hit + (t_hit * v_in - (SCALE * v_out + 0.9)) / v_out)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "07", "Why the pump gets hot")

    # --- 0. back to the pump: push quickly ----------------------------------------------------------------------------
    stage, cyl = cylinder_stage(at=[-3.6, -1.0, 0], zoom=1.2, yaw=0.35, pitch=0.28, litres=V0, pump=True,
                                glass_top=height_of(V0) + PISTON_T + 0.25)
    show(scene, stage, 0.8)
    quick = chip("push quickly: little time to leak", cfg.WORK, cfg.FONT["body"]).move_to([3.4, 1.8, 0])
    fit_width(quick, 7.2)
    scene.play(FadeIn(quick, shift=DOWN * 0.1), run_time=0.7)
    play_in(scene, t, 1, *stage.turn(yaw=0.6), run_time=3.0)

    # --- 1. one molecule, a still piston: same speed back ----------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, stage, 0.5, FadeOut(quick))
    still = bounce(0.0)
    floor = Line([-7.0, -1.8, 0], [WALL + 0.5, -1.8, 0], stroke_color=cfg.MUTED, stroke_width=2, stroke_opacity=0.4)
    tag = note("one molecule · illustrative speeds", cfg.MUTED, cfg.FONT["small"]).move_to([-1.6, 2.9, 0])
    scene.play(FadeIn(still.face), FadeIn(still.rod), FadeIn(floor), FadeIn(tag), run_time=0.6)
    scene.add(still.mol, still.arrow)
    speed_in = txt(f"speed {fx(HIT.speed)}", cfg.FONT["body"], cfg.GOLD).move_to([-4.2, -2.6, 0])
    scene.play(FadeIn(speed_in), run_time=0.4)
    scene.play(still.clock.animate(rate_func=linear).set_value(still.total), run_time=3.2)
    speed_out = txt(f"back at {fx(HIT.still)}", cfg.FONT["body"], cfg.GOLD).move_to([0.2, -2.6, 0])
    play_in(scene, t, 2, FadeIn(speed_out), run_time=0.5)

    # --- 2. the piston moves inward: predict --------------------------------------------------------------------------------
    beat(scene, t, 2)
    for m in (still.face, still.rod, still.mol, still.arrow):
        m.clear_updaters()
    scene.play(FadeOut(still.face), FadeOut(still.rod), FadeOut(still.mol), FadeOut(still.arrow), FadeOut(speed_in),
               FadeOut(speed_out), run_time=0.5)
    moving = bounce(HIT.piston)
    scene.add(moving.face, moving.rod, moving.mol, moving.arrow)
    inward = flow_arrow([WALL + 2.4, 2.2, 0], [WALL + 0.6, 2.2, 0], cfg.WORK, None)
    ask = result_label("faster or slower?", cfg.GOLD, cfg.FONT["section"]).move_to([-1.6, 1.8, 0])
    scene.play(FadeIn(inward), FadeIn(ask, shift=DOWN * 0.1), run_time=0.6)
    countdown(scene, [-1.6, 0.3, 0], 3)

    # --- 3. faster: the piston hands it extra speed --------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(ask), run_time=0.3)
    speed_in = txt(f"speed {fx(HIT.speed)}", cfg.FONT["body"], cfg.GOLD).move_to([-4.2, -2.6, 0])
    scene.play(FadeIn(speed_in), run_time=0.3)
    # same clock rate as the still case (≈ 1.4 per second), so the faster bead visibly moves faster
    scene.play(moving.clock.animate(rate_func=linear).set_value(moving.total), run_time=1.8)
    scene.wait(0.8)
    faster = result_label(f"faster: {fx(HIT.pushed)}", cfg.HOT, cfg.FONT["section"]).move_to([0.6, -2.6, 0])
    scene.play(FadeIn(faster, shift=UP * 0.1), run_time=0.5)
    play_in(scene, t, 4, Wait(), run_time=1.0)

    # --- 4. countless collisions later: the gas warms --------------------------------------------------------------------------
    beat(scene, t, 4)
    for m in (moving.face, moving.rod, moving.mol, moving.arrow):
        m.clear_updaters()
    clear(scene, run_time=0.4)
    stage2, gas = cylinder_stage(at=[-3.6, -1.0, 0], zoom=1.2, yaw=0.5, pitch=0.28, litres=V0, pump=True,
                                 glass_top=height_of(V0) + PISTON_T + 0.25)
    gas.couple(lambda litres: pm.PUMP.temperature((V0 - litres) / (V0 - V1)))
    push = hidden(work_vector(gas, down=True, length=1.0))
    stage2.add_overlay(push)
    therm = Thermometer(lambda: gas.temp(), at=[0.4, -0.2, 0], height=3.2)
    illus = note("illustrative temperatures", cfg.MUTED, cfg.FONT["tiny"]).move_to([-3.6, 3.0, 0])
    show(scene, stage2, 0.5, FadeIn(therm), FadeIn(illus))
    scene.play(stage2.fade(push, 1.0), run_time=0.3)
    scene.play(gas.to_litres(V1, rate_func=rush_into), run_time=1.6)
    rises = result_label("temperature rises", cfg.HOT, cfg.FONT["section"]).move_to([4.4, 1.0, 0])
    play_in(scene, t, 5, FadeIn(rises, shift=UP * 0.1), run_time=0.6)

    # --- 5. no heat in, but energy in as work ----------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(rises), run_time=0.3)
    q0 = eq_chip(r"q = 0", cfg.HEAT, cfg.FONT["section"]).move_to([4.4, 1.6, 0])
    w_in = chip("energy in as work", cfg.WORK, cfg.FONT["body"]).move_to([4.4, 0.3, 0])
    scene.play(FadeIn(q0), run_time=0.5)
    scene.play(FadeIn(w_in, shift=LEFT * 0.1), run_time=0.5)
    line1 = txt("no heat transfer", cfg.FONT["body"], cfg.WHITE)
    line2 = txt("≠ no energy transfer", cfg.FONT["body"], cfg.RESULT)
    lines = VGroup(line1, line2).arrange(DOWN, buff=0.2).move_to([4.4, -1.6, 0])
    scene.wait(1.0)
    scene.play(FadeIn(lines, shift=UP * 0.1), run_time=0.7)
    finish(scene, t, stage2)
