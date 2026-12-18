"""Scene 03 — Open, closed, isolated. One kind of system at a time, each a
projected 3D prop on the left with its crossings drawn as arrows and a
two-row card on the right (matter ✓/✗, energy ✓/✗ from ``SYSTEM_KINDS``):

* open — a steel pot of boiling water with no lid; a flame glow under it,
  an orange heat arrow in through the base and purple steam rising out;
* closed — the hero cylinder on the hot plate, heat arrows in, the piston
  moving, the molecules staying inside;
* isolated — a vacuum flask, nothing crossing; "an idealisation".

The trap: the cylinder in a bronze insulating jacket, "isolated now?" with a
countdown. Then the piston is pushed in (blue work arrow) while a heat arrow
stops at the jacket under a red cross — energy still crosses as work, so the
word "isolated" is struck out (``INSULATED_PISTON.isolated`` is False). The
scene ends on "closed system" with the two doors to come: q and w.
"""

from manim_scenes.lesson_flow import *

KINDS = {k.name: k for k in pm.SYSTEM_KINDS}


class Scene03Kinds(Scene):
    def construct(self) -> None:
        play_scene(self)


def card(kind: pm.SystemKind) -> VGroup:
    name = result_label(kind.name, cfg.BOUNDARY, cfg.FONT["title"])
    rows = VGroup()
    for word, ok, color in (("matter", kind.matter, cfg.MATTER), ("energy", kind.energy, cfg.HEAT)):
        mark = check_mark(0.26) if ok else cross_mark(0.22)
        rows.add(VGroup(txt(word, cfg.FONT["section"], color), mark).arrange(RIGHT, buff=0.45))
    rows.arrange(DOWN, buff=0.45, aligned_edge=LEFT)
    group = VGroup(name, rows).arrange(DOWN, buff=0.55)
    group.move_to([3.9, 0.5, 0])
    group.name, group.rows = name, rows
    return group


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "03", "Open, closed, isolated")

    # --- 0. sorted by what crosses ------------------------------------------------------------------------------
    question = txt("what can cross the boundary?", cfg.FONT["section"], cfg.WHITE).move_to([0, 0.3, 0])
    scene.play(FadeIn(question, shift=UP * 0.1), run_time=0.8)

    # --- 1. open: a pot with no lid -------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(question), run_time=0.4)
    stage = Stage(at=[-3.4, -1.0, 0], zoom=1.25, yaw=0.3, pitch=0.42, distance=16)
    pot = pot_bodies(stage, at=(0.0, -0.4, 0.0))
    heat_in = hidden(Vector(pot.bottom + np.array([0.0, -1.0, 0.9]), pot.bottom + np.array([0.0, 0.2, 0.9]), cfg.HEAT,
                            width=0.12))
    steam_out = hidden(Vector(pot.top + np.array([1.0, 0.5, 0.0]), pot.top + np.array([1.6, 2.4, 0.0]), cfg.MATTER,
                              width=0.12))
    stage.add_overlay(heat_in, steam_out)
    show(scene, stage, 1.0)
    c_open = card(KINDS["open"])
    scene.play(FadeIn(c_open.name, shift=DOWN * 0.1), run_time=0.6)
    scene.wait(1.4)
    scene.play(stage.fade(heat_in, 1.0), FadeIn(c_open.rows[1]), run_time=0.8)
    scene.wait(0.8)
    play_in(scene, t, 2, stage.fade(steam_out, 1.0), FadeIn(c_open.rows[0]), run_time=0.8)

    # --- 2. closed: the sealed cylinder ------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, stage, 0.6, FadeOut(c_open))
    stage2, cyl = cylinder_stage(at=[-3.4, -0.6, 0], zoom=1.2, yaw=0.35, pitch=0.3, litres=1.8, plate=True,
                                 boundary=True)
    arrows = hidden(*heat_vectors(cyl))
    stage2.add_overlay(*arrows)
    show(scene, stage2, 0.8)
    c_closed = card(KINDS["closed"])
    scene.play(FadeIn(c_closed.name, shift=DOWN * 0.1), run_time=0.6)
    scene.play(*[stage2.fade(a, 1.0) for a in arrows], cyl.to_temp(340), FadeIn(c_closed.rows[1]), run_time=1.2)
    scene.play(cyl.to_litres(2.4), run_time=1.6)
    play_in(scene, t, 3, FadeIn(c_closed.rows[0]), run_time=0.7)

    # --- 3. isolated: a vacuum flask ---------------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, stage2, 0.6, FadeOut(c_closed))
    stage3 = Stage(at=[-3.4, -0.6, 0], zoom=1.25, yaw=0.3, pitch=0.25, distance=16)
    flask = flask_bodies(stage3)
    show(scene, stage3, 0.8)
    c_iso = card(KINDS["isolated"])
    scene.play(FadeIn(c_iso.name, shift=DOWN * 0.1), FadeIn(c_iso.rows), run_time=0.8)
    ideal = note("a perfect one is an idealisation", cfg.MUTED, cfg.FONT["small"]).move_to([3.9, -2.4, 0])
    fit_width(ideal, 6.8)
    scene.wait(1.6)
    play_in(scene, t, 4, FadeIn(ideal), *stage3.turn(yaw=0.9), run_time=2.0)
    del flask

    # --- 4. the trap: insulated cylinder — isolated now? ------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stage3, 0.6, FadeOut(c_iso), FadeOut(ideal))
    stage4, wrap = cylinder_stage(at=[-3.4, -0.7, 0], zoom=1.2, yaw=0.35, pitch=0.3, litres=2.4, jacket=True,
                                  pump=True, glass_top=height_of(2.4) + PISTON_T + 0.2)
    show(scene, stage4, 0.7)
    ask = result_label("isolated now?", cfg.GOLD, cfg.FONT["title"]).move_to([3.9, 1.4, 0])
    wrapped = chip("wrapped in insulation", cfg.INSULATION, cfg.FONT["body"]).move_to([3.9, 0.1, 0])
    scene.play(FadeIn(ask, shift=DOWN * 0.1), FadeIn(wrapped), run_time=0.7)
    countdown(scene, [3.9, -1.7, 0], 3)

    # --- 5. no: work still crosses ------------------------------------------------------------------------------------
    beat(scene, t, 5)
    push = hidden(work_vector(wrap, down=True, length=1.0))
    blocked = hidden(Vector([-2.45, -0.4, 0.5], [-1.55, -0.4, 0.5], cfg.HEAT, width=0.11))
    stop = hidden(Tag(cross_mark(0.24), [-1.45, -0.4, 0.5], offset=[0.0, 0.42, 0]))
    stage4.add_overlay(push, blocked, stop)
    scene.play(FadeOut(wrapped), stage4.fade(push, 1.0), stage4.fade(blocked, 1.0), run_time=0.6)
    scene.play(stage4.fade(stop, 1.0), run_time=0.3)
    scene.play(wrap.to_litres(1.6, rate_func=rush_into), wrap.to_temp(345), run_time=1.3)
    rows = VGroup(VGroup(txt("heat", cfg.FONT["section"], cfg.HEAT), cross_mark(0.22)).arrange(RIGHT, buff=0.45),
                  VGroup(txt("work", cfg.FONT["section"], cfg.WORK), check_mark(0.26)).arrange(RIGHT, buff=0.45))
    rows.arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to([3.9, -0.2, 0])
    scene.play(FadeIn(rows[0]), run_time=0.5)
    scene.play(FadeIn(rows[1]), run_time=0.5)
    no = strike(ask.label)
    play_in(scene, t, 6, Create(no), run_time=0.6)

    # --- 6. our story: a closed system, two ways in ---------------------------------------------------------------------
    beat(scene, t, 6)
    hide(scene, stage4, 0.6, FadeOut(ask), FadeOut(no), FadeOut(rows))
    stage5, gas = cylinder_stage(at=[-3.4, -0.6, 0], zoom=1.2, yaw=0.3, pitch=0.3, litres=2.0, boundary=True)
    show(scene, stage5, 0.7)
    closed = result_label("closed system", cfg.BOUNDARY, cfg.FONT["title"]).move_to([3.9, 1.6, 0])
    stay = txt("molecules stay in", cfg.FONT["body"], cfg.WHITE).move_to([3.9, 0.5, 0])
    scene.play(FadeIn(closed, shift=DOWN * 0.1), run_time=0.7)
    scene.play(FadeIn(stay), run_time=0.6)
    scene.wait(1.2)
    doors = VGroup(eq_chip("q", cfg.HEAT, cfg.FONT["section"]), eq_chip("w", cfg.WORK, cfg.FONT["section"]))
    doors.arrange(RIGHT, buff=1.0).move_to([3.9, -1.0, 0])
    two = txt("energy: two ways in", cfg.FONT["body"], cfg.GOLD).move_to([3.9, -2.4, 0])
    scene.play(LaggedStart(*[FadeIn(d, scale=1.1) for d in doors], lag_ratio=0.4), FadeIn(two), run_time=1.2)
    finish(scene, t, stage5)
