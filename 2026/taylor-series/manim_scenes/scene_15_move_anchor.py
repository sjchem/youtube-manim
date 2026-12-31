"""Scene 15 — Move the anchor (a challenge). The complex plane seen from
directly above: the two towers are red glowing dots at ±i (``BELL.poles``),
the old disc of radius 1 around 0 is a faint green ring, and a cyan anchor
sits at x = 1 (``BELL.challenge_anchor``). "How far will the series reach
now?" and a countdown. Then dashed green lines run from the anchor to each
tower, each tagged √2 ≈ 1.41 (``BELL.radius(1)``); a green circle of that
radius grows around the anchor until it touches both towers, and its
shadow on the real line glows from −0.41 to 2.41 (``BELL.challenge_reach``).
Finally the towers vanish for eˣ, sin x and cos x: the circle grows past
the edge of the screen, and a boxed "R = ∞".
"""

from manim_scenes.lesson_flow import *

B = pm.BELL
A = B.challenge_anchor
R0, RA = B.radius(0.0), B.radius(A)
LO, HI = B.challenge_reach
U = 1.85
CENTER = np.array([-2.7, -0.25, 0.0])
RE, IM = (-1.05, 2.9), (-1.6, 1.6)
PX = 5.0


class Scene15MoveAnchor(Scene):
    def construct(self) -> None:
        play_scene(self)


def p(z: complex) -> np.ndarray:
    return CENTER + U * np.array([z.real, z.imag, 0.0])


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "15", "Move the anchor")

    # --- 0. the plane from above, a new anchor --------------------------------------------------------------------------------------
    lines = VGroup()
    for a in np.arange(np.ceil(RE[0] * 2) / 2, RE[1] + 1e-9, 0.5):
        lines.add(Line(p(complex(a, IM[0])), p(complex(a, IM[1])), stroke_color=cfg.GRID, stroke_width=1.4, stroke_opacity=0.45))
    for b in np.arange(np.ceil(IM[0] * 2) / 2, IM[1] + 1e-9, 0.5):
        lines.add(Line(p(complex(RE[0], b)), p(complex(RE[1], b)), stroke_color=cfg.GRID, stroke_width=1.4, stroke_opacity=0.45))
    real = Line(p(complex(RE[0], 0)), p(complex(RE[1], 0)), stroke_color=cfg.TRUE, stroke_width=4, stroke_opacity=0.9)
    imag = Line(p(complex(0, IM[0])), p(complex(0, IM[1])), stroke_color=cfg.MUTED, stroke_width=3)
    zero = eq("0", cfg.FONT["small"], cfg.MUTED).next_to(p(0), DL, buff=0.1)
    towers = VGroup(*[glow_dot(p(z), cfg.MISS, 0.16, 4) for z in B.poles])
    tower_tags = VGroup(*[eq(n, cfg.FONT["section"], cfg.MISS).next_to(p(z), LEFT, buff=0.42)
                          for z, n in zip(B.poles, ("i", "-i"))])
    old = DashedVMobject(Circle(radius=U * R0, stroke_color=cfg.APPROX, stroke_width=3, stroke_opacity=0.5)
                         .move_to(p(0)), num_dashes=40)
    scene.play(FadeIn(lines), Create(real), Create(imag), FadeIn(zero), run_time=1.0)
    scene.play(FadeIn(towers, scale=1.4), FadeIn(tower_tags), Create(old), run_time=1.0)
    anchor = glow_dot(p(A), cfg.ANCHOR, 0.14)
    a_tag = eq(rf"a = {fx(A)}", cfg.FONT["body"], cfg.ANCHOR).next_to(p(A), UR, buff=0.2)
    scene.play(FadeIn(anchor, scale=1.5), FadeIn(a_tag), run_time=0.7)
    ask = VGroup(txt("How far will", cfg.FONT["body"], cfg.WHITE), txt("the series reach?", cfg.FONT["body"], cfg.WHITE))
    ask.arrange(DOWN, buff=0.2).move_to([PX, 1.8, 0])
    play_in(scene, t, 1, FadeIn(ask, shift=UP * 0.1), run_time=0.8)

    # --- 1. think about distances ------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    hint = VGroup(txt("think:", cfg.FONT["body"], cfg.ANCHOR), txt("distances", cfg.FONT["body"], cfg.ANCHOR))
    hint.arrange(DOWN, buff=0.2).move_to([PX, 0.3, 0])
    scene.play(FadeIn(hint, shift=UP * 0.1), run_time=0.6)
    countdown(scene, [PX, -1.6, 0], 3)

    # --- 2. root two away ------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(hint), FadeOut(a_tag), run_time=0.4)
    spokes = VGroup(*[DashedLine(p(A), p(z), dash_length=0.14, stroke_color=cfg.APPROX, stroke_width=5) for z in B.poles])
    scene.play(LaggedStart(*[Create(s) for s in spokes], lag_ratio=0.3), run_time=1.2)
    dist = eq(rf"\sqrt2 \approx {fx(RA, 2)}", cfg.FONT["section"], cfg.APPROX).move_to([PX, 0.2, 0])
    scene.play(FadeIn(dist, shift=UP * 0.1), Indicate(spokes, color=cfg.APPROX, scale_factor=1.0), run_time=1.0)
    scene.wait(1.0)
    grow = ValueTracker(0.0)
    circle = live(VMobject(), lambda: Circle(radius=max(U * RA * grow.get_value(), 1e-3), stroke_color=cfg.APPROX,
                                             stroke_width=5, fill_color=cfg.APPROX, fill_opacity=0.12).move_to(p(A)))
    scene.add(circle)
    scene.bring_to_front(towers, anchor)
    scene.play(grow.animate.set_value(1.0), run_time=2.2)
    circle.clear_updaters()
    reach = Line(p(LO), p(HI), stroke_color=cfg.APPROX, stroke_width=10)
    ends = VGroup(eq(fx(LO, 2), cfg.FONT["body"], cfg.APPROX).next_to(p(LO), DL, buff=0.15),
                  eq(fx(HI, 2), cfg.FONT["body"], cfg.APPROX).next_to(p(HI), DR, buff=0.15))
    scene.play(Create(reach), run_time=1.0)
    scene.play(FadeIn(ends, shift=UP * 0.1), run_time=0.7)
    works = VGroup(txt("works from", cfg.FONT["body"], cfg.APPROX),
                   eq(rf"{fx(LO, 2)} \text{{ to }} {fx(HI, 2)}", cfg.FONT["section"], cfg.APPROX)).arrange(DOWN, buff=0.3)
    works.move_to([PX, -1.6, 0])
    play_in(scene, t, 3, FadeIn(works, shift=UP * 0.1), run_time=0.8)

    # --- 3. no towers at all ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(ask, dist, works, ends, reach, old)), FadeOut(towers, scale=0.4), FadeOut(tower_tags),
               FadeOut(spokes), run_time=0.8)
    names = eq(r"e^x,\ \ \sin x,\ \ \cos x", cfg.FONT["section"], cfg.TRUE).move_to([PX, 2.0, 0])
    none = txt("no towers anywhere", cfg.FONT["body"], cfg.MUTED).move_to([PX, 1.0, 0])
    scene.play(FadeIn(names, shift=UP * 0.1), run_time=0.7)
    scene.play(FadeIn(none), run_time=0.6)
    big = Circle(radius=U * RA, stroke_color=cfg.APPROX, stroke_width=5, fill_color=cfg.APPROX, fill_opacity=0.12).move_to(p(A))
    scene.remove(circle)
    scene.add(big)
    scene.bring_to_front(anchor, names, none)
    scene.play(big.animate.scale(9.0), run_time=3.0)
    infinite = boxed(eq(r"R = \infty", cfg.FONT["hero"], cfg.APPROX)).move_to([PX, -1.3, 0])
    scene.play(FadeIn(infinite, scale=1.05), run_time=0.9)
    finish(scene, t, fill=lambda s: [Indicate(infinite.body, color=cfg.APPROX, scale_factor=1.06)])
