"""Scene 09 — signs in every quadrant and allied angles (NCERT Class 11, 3.3).
A unit circle on the left: a gold point sweeps the four quadrants while the
quadrant labels light up (ALL · sin · tan · cos). The point settles at 30°
with its green cosine and cyan sine legs. Four mirrors, one at a time, each a
dashed purple line: the y axis (→150°), the centre (→210°), the x axis
(→−30°) and the line y = x (→60°); the mirrored point is purple and the
matching pair of allied-angle formulas appears on the right. Prediction
challenge: cos 210° with a 3-second countdown, answered from the picture
(−√3/2). Worked example: the point spins two full turns plus 45° (a turn
counter shows 765°) → sin 765° = sin 45° = √2/2. Closing recipe: strip turns,
reference angle, quadrant sign. Values from ``trig_models.ALLIED``.
"""

from manim_scenes.trig_props import *

A = pm.ALLIED
VIEW_CENTER = np.array([-3.9, -0.3, 0.0])
VIEW_R = 2.35


class Scene09AlliedAngles(Scene):
    def construct(self) -> None:
        play_scene(self)


def mirror_targets() -> dict[str, float]:
    """Angle (degrees) where each mirror sends the 30° point — read by the contract audit."""
    m = A.mirrors
    return {"y-axis": m["y-axis"], "origin": m["origin"], "x-axis": -A.base_deg, "y=x": 90 - A.base_deg}


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "09", "Signs in every quadrant")
    view = CircleView(VIEW_CENTER, VIEW_R, reach=1.25)
    theta = ValueTracker(PI / 4)
    ray = view.ray(theta.get_value, cfg.WHITE)
    dot = view.dot(theta.get_value)
    cos_leg, sin_leg = view.projections(theta.get_value)
    labels = VGroup(
        txt("ALL", cfg.FONT["body"], cfg.GOLD),
        eq(r"\sin", cfg.FONT["body"], cfg.SIN),
        eq(r"\tan", cfg.FONT["body"], cfg.TAN),
        eq(r"\cos", cfg.FONT["body"], cfg.COS),
    )
    for k, label in enumerate(labels):
        a = PI / 4 + k * PI / 2
        label.move_to(view.p(a, 1.48))
        label.set_opacity(0.25)
    scene.play(Create(view.group), run_time=1.2)
    scene.add(cos_leg, sin_leg, ray, dot)
    scene.play(FadeIn(VGroup(cos_leg, sin_leg, ray, dot)), labels[0].animate.set_opacity(1), run_time=0.8)

    # --- 0. sign pattern quadrant by quadrant ----------------------------------------------------------------
    for k in range(1, 4):
        scene.play(theta.animate.set_value(PI / 4 + k * PI / 2), labels[k].animate.set_opacity(1), run_time=1.6)
    play_in(scene, t, 1, theta.animate.set_value(PI / 4 + TAU), run_time=1.6)

    # --- 1. the phrase, and the real question -------------------------------------------------------------------
    beat(scene, t, 1)
    phrase = VGroup(*[txt(w, cfg.FONT["body"], c) for w, c in (("All", cfg.GOLD), ("Students", cfg.SIN),
                                                                ("Take", cfg.TAN), ("Calculus", cfg.COS))])
    phrase.arrange(RIGHT, buff=0.3).move_to([3.4, 1.6, 0])
    ask = VGroup(txt("right or left?", cfg.FONT["body"], cfg.COS), txt("up or down?", cfg.FONT["body"], cfg.SIN))
    ask.arrange(DOWN, buff=0.3).move_to([3.4, -0.4, 0])
    scene.play(LaggedStart(*[FadeIn(w, shift=UP * 0.1) for w in phrase], lag_ratio=0.25), run_time=1.4)
    play_in(scene, t, 2, FadeIn(ask, shift=UP * 0.1), run_time=1.0)

    # --- 2. the 30° point ----------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    base = A.base_deg * DEGREES
    coords = eq(r"\left(\tfrac{\sqrt3}{2},\ \tfrac12\right)", cfg.FONT["label"], cfg.GOLD)
    coords.move_to(view.p(base, 1.0) + np.array([1.3, 0.05, 0]))
    scene.play(FadeOut(phrase), FadeOut(ask), labels.animate.set_opacity(0.35), run_time=0.7)
    scene.play(theta.animate.set_value(TAU + base), run_time=1.6)
    theta.set_value(base)
    deg30 = eq(deg_tex(A.base_deg), cfg.FONT["label"], cfg.GOLD).move_to(view.p(base / 2, 0.36))
    play_in(scene, t, 3, FadeIn(coords), FadeIn(deg30), run_time=0.9)

    # --- 3..6. four mirrors ----------------------------------------------------------------------------------------------
    targets = mirror_targets()
    reach = VIEW_R * 1.25
    lines = {
        "y-axis": DashedLine(view.center + DOWN * reach, view.center + UP * reach),
        "origin": VGroup(DashedLine(view.p(base, 1.15), view.p(base + PI, 1.15))),
        "x-axis": DashedLine(view.center + LEFT * reach, view.center + RIGHT * reach),
        "y=x": DashedLine(view.p(PI / 4, -1.2), view.p(PI / 4, 1.2)),
    }
    formulas = {
        "y-axis": (r"\sin(180^\circ-\theta) = \sin\theta", r"\cos(180^\circ-\theta) = -\cos\theta"),
        "origin": (r"\sin(180^\circ+\theta) = -\sin\theta", r"\cos(180^\circ+\theta) = -\cos\theta"),
        "x-axis": (r"\sin(-\theta) = -\sin\theta", r"\cos(-\theta) = \cos\theta"),
        "y=x": (r"\sin(90^\circ-\theta) = \cos\theta", r"\cos(90^\circ-\theta) = \sin\theta"),
    }
    names = {"y-axis": "mirror: y axis", "origin": "mirror: the centre", "x-axis": "mirror: x axis",
             "y=x": "mirror: y = x"}
    shown: list[Mobject] = []
    for step, key in enumerate(("y-axis", "origin", "x-axis", "y=x")):
        beat(scene, t, 3 + step)
        line = lines[key]
        line.set_stroke(cfg.PHASE, width=6, opacity=1.0)
        target = targets[key] * DEGREES
        ghost = glow_dot(view.p(target), cfg.PHASE, 0.11)
        source = glow_dot(view.p(base), cfg.GOLD, 0.11)
        rows = VGroup(*[eq(f, cfg.FONT["body"], cfg.WHITE) for f in formulas[key]]).arrange(DOWN, buff=0.35)
        fit_width(rows, 5.9)
        rows[0].set_color(cfg.SIN)
        rows[1].set_color(cfg.COS)
        title = txt(names[key], cfg.FONT["small"], cfg.PHASE)
        block = VGroup(title, rows).arrange(DOWN, buff=0.4).move_to([4.0, 0.6, 0])
        angle_tag = eq(deg_tex(targets[key]), cfg.FONT["label"], cfg.PHASE)
        # Nudge the tag toward the nearer axis, away from the quadrant names on the diagonals.
        nudge = 0.22 if (targets[key] % 90) > 45 else -0.22
        angle_tag.move_to(view.p(target + nudge, 1.27))
        legs = VGroup(
            Line(view.center, [view.p(target)[0], view.center[1], 0], stroke_color=cfg.COS, stroke_width=6),
            Line([view.p(target)[0], view.center[1], 0], view.p(target), stroke_color=cfg.SIN, stroke_width=6),
        ).set_stroke(opacity=0.8)
        out = [FadeOut(m) for m in shown]
        if out:
            scene.play(*out, run_time=0.45)
        scene.play(Create(line), FadeIn(title), run_time=0.6)
        scene.play(TransformFromCopy(source, ghost, path_arc=-PI / 2 if key != "origin" else PI), FadeIn(legs),
                   FadeIn(angle_tag), run_time=1.6)
        play_in(scene, t, 4 + step, LaggedStart(*[FadeIn(r, shift=LEFT * 0.12) for r in rows], lag_ratio=0.4),
                run_time=1.4)
        shown = [line, ghost, legs, angle_tag, block]

    # --- 7. challenge ----------------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    challenge = eq(r"\cos 210^\circ = \ ?", cfg.FONT["hero"], cfg.GOLD).move_to([3.4, 1.2, 0])
    scene.play(*[FadeOut(m) for m in shown], FadeOut(coords), FadeOut(deg30), run_time=0.8)
    play_in(scene, t, 8, Write(challenge), run_time=1.2)

    # --- 8. think -----------------------------------------------------------------------------------------------------------
    beat(scene, t, 8)
    countdown(scene, [3.4, -1.0, 0], 3)

    # --- 9. answer --------------------------------------------------------------------------------------------------------
    beat(scene, t, 9)
    scene.play(theta.animate.set_value(A.predict_deg * DEGREES), labels[2].animate.set_opacity(1), run_time=1.6)
    steps = VGroup(
        eq(rf"{deg_tex(A.predict_deg)} = 180^\circ + {deg_tex(A.predict_reference)}", cfg.FONT["body"]),
        txt("quadrant III: cosine negative", cfg.FONT["small"], cfg.COS),
    ).arrange(DOWN, buff=0.3).next_to(challenge, DOWN, buff=0.45)
    answer = boxed(eq(r"\cos 210^\circ = -\frac{\sqrt3}{2}", cfg.FONT["section"], cfg.RESULT)).move_to([3.4, -2.2, 0])
    scene.play(FadeIn(steps, shift=UP * 0.1), run_time=1.0)
    play_in(scene, t, 10, FadeIn(answer, scale=1.05), Indicate(cos_leg, color=cfg.WHITE), run_time=1.0)

    # --- 10. sin 765° -------------------------------------------------------------------------------------------------------
    beat(scene, t, 10)
    turns = ValueTracker(0.0)
    counter = always_redraw(lambda: eq(rf"{fx(turns.get_value())}^\circ", cfg.FONT["section"], cfg.GOLD)
                            .move_to(view.center + DOWN * (VIEW_R + 0.55)))
    scene.play(FadeOut(VGroup(challenge, steps, answer)), labels.animate.set_opacity(0.35), run_time=0.7)
    theta.set_value(0.0)
    scene.add(counter)
    split = eq(rf"{A.big_deg}^\circ = {A.big_turns}\times 360^\circ + {deg_tex(A.big_reduced)}", cfg.FONT["body"])
    split.move_to([3.4, 1.3, 0])
    result = boxed(eq(rf"\sin {A.big_deg}^\circ = \sin {deg_tex(A.big_reduced)} = \frac{{\sqrt2}}{{2}}",
                      cfg.FONT["body"], cfg.RESULT)).move_to([3.4, -0.4, 0])
    scene.play(theta.animate.set_value(A.big_deg * DEGREES), turns.animate.set_value(A.big_deg), run_time=4.0,
               rate_func=smooth)
    scene.play(Write(split), run_time=1.2)
    play_in(scene, t, 11, FadeIn(result, scale=1.05), run_time=1.0)

    # --- 11. the recipe ---------------------------------------------------------------------------------------------------
    beat(scene, t, 11)
    counter.clear_updaters()
    recipe = VGroup(chip("1  strip full turns", cfg.GOLD), chip("2  find the reference angle", cfg.PHASE),
                    chip("3  sign from the quadrant", cfg.COS)).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
    recipe.move_to([3.4, 0.3, 0])
    scene.play(FadeOut(VGroup(split, result, counter)), run_time=0.7)
    scene.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in recipe], lag_ratio=0.35), run_time=1.8)
    finish(scene, t, fill=lambda s: [theta.animate(rate_func=linear).set_value(A.big_deg * DEGREES + 0.35 * s)])
