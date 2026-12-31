"""Scene 04 — current flows "backwards". A flat circuit diagram: battery,
loop, bulb. Rose arrowheads march round from + to −: conventional current.
Blue electrons fade in and drift the other way. Two equivalent pictures
balance on a line: negative charge moving left equals positive charge moving
right, I the same. A timeline shows the convention (1740s) set long before
the electron (1897).
"""

from manim_scenes.common import *

W, Hh = 5.2, 2.2      # half-size of the loop rectangle
CENTRE = np.array([0.0, -0.3, 0.0])


class Scene04CurrentDirection(Scene):
    def construct(self) -> None:
        play_scene(self)


def loop_point(s: float) -> np.ndarray:
    """Clockwise from the battery's + terminal (top-left corner), s in [0, 1)."""
    corners = [CENTRE + [-W, Hh, 0], CENTRE + [W, Hh, 0], CENTRE + [W, -Hh, 0], CENTRE + [-W, -Hh, 0], CENTRE + [-W, Hh, 0]]
    lengths = [2 * W, 2 * Hh, 2 * W, 2 * Hh]
    d = (s % 1.0) * sum(lengths)
    for a, b, length in zip(corners[:-1], corners[1:], lengths):
        if d <= length:
            return a + (b - a) * d / length
        d -= length
    return corners[0]


def marker(color: str, s_func, sign: int = 1, size: float = 0.22) -> VMobject:
    """A chevron moving round the loop, pointing along +s (sign=1) or -s."""
    head = Polygon(RIGHT * size, LEFT * size * 0.6 + UP * size * 0.7, LEFT * size * 0.6 + DOWN * size * 0.7,
                   stroke_width=0, fill_color=color, fill_opacity=1)

    def place(m):
        s = s_func()
        p = loop_point(s)
        q = loop_point(s + 0.002 * sign)
        d = q - p
        ang = np.arctan2(d[1], d[0])
        m.become(Polygon(RIGHT * size, LEFT * size * 0.6 + UP * size * 0.7, LEFT * size * 0.6 + DOWN * size * 0.7,
                         stroke_width=0, fill_color=color, fill_opacity=1).rotate(ang).move_to(p))

    place(head)
    head.add_updater(place)
    return head


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "04", "Current flows backwards")
    rect = Rectangle(width=2 * W, height=2 * Hh, stroke_color=cfg.COPPER, stroke_width=9).move_to(CENTRE)
    cell = VGroup(Line(LEFT * 0.5, RIGHT * 0.5, stroke_width=9), Line(LEFT * 0.28, RIGHT * 0.28, stroke_width=9).shift(DOWN * 0.3))
    cell.set_stroke(cfg.WHITE).move_to(CENTRE + LEFT * W)
    gap = Rectangle(width=0.4, height=0.5, stroke_width=0, fill_color=cfg.BG, fill_opacity=1).move_to(cell)
    plus = charge_sign("+", CENTRE + LEFT * (W + 0.75) + UP * 0.45, 0.18)
    minus = charge_sign("-", CENTRE + LEFT * (W + 0.75) + DOWN * 0.45, 0.18)
    bulb = VGroup(Circle(radius=0.55, stroke_color=cfg.GOLD, stroke_width=6, fill_color=cfg.FILAMENT, fill_opacity=0.25),
                  halo(1.2, cfg.GOLD, 5, 0.15)).move_to(CENTRE + RIGHT * W)
    bulb_gap = Rectangle(width=0.4, height=1.1, stroke_width=0, fill_color=cfg.BG, fill_opacity=1).move_to(bulb)
    diagram = VGroup(rect, gap, cell, bulb_gap, bulb, plus, minus)
    scene.play(Create(rect), run_time=1.0)
    scene.play(FadeIn(VGroup(gap, cell, bulb_gap, bulb, plus, minus)), run_time=0.7)
    s_conv = Knob(0.0)
    conv = VGroup(*[marker(cfg.CURRENT, lambda k=k: k / 10 + s_conv.value) for k in range(10)])
    drive(conv, s_conv, 0.06)
    label = txt("conventional current:  + to −", cfg.FONT["body"], cfg.CURRENT).move_to(UP * 3.0)
    scene.play(FadeIn(conv), FadeIn(label), run_time=1.0)

    # --- 2. Electrons drift the other way -------------------------------------------------------------------
    beat(scene, t, 1)
    s_e = Knob(0.0)
    rng = np.random.default_rng(cfg.SEED + 40)
    offsets = np.sort(rng.random(36))
    electrons = VGroup(*[electron_dot(ORIGIN, 0.09) for _ in offsets])

    def flow(m):
        for d, o in zip(m, offsets):
            d.move_to(loop_point(o - s_e.value))

    flow(electrons)
    electrons.add_updater(flow)
    drive(electrons, s_e, 0.03)
    e_label = txt("electrons drift:  − to +", cfg.FONT["body"], cfg.ELECTRON).move_to(DOWN * 3.3)
    scene.play(FadeIn(electrons), run_time=1.0)
    scene.play(FadeIn(e_label), run_time=0.8)

    # --- 3. Equivalent pictures ------------------------------------------------------------------------------
    beat(scene, t, 2)
    for m in (conv, electrons):
        m.clear_updaters()
    scene.play(FadeOut(diagram), FadeOut(conv), FadeOut(electrons), FadeOut(label), FadeOut(e_label), run_time=0.7)
    left_arrow = field_arrow(LEFT * 3.0 + UP * 0.6, LEFT * 5.0 + UP * 0.6, cfg.ELECTRON, width=0.1)
    right_arrow = field_arrow(RIGHT * 3.0 + UP * 0.6, RIGHT * 5.0 + UP * 0.6, cfg.CURRENT, width=0.1)
    e_dot = electron_dot(LEFT * 2.6 + UP * 0.6, 0.16)
    p_dot = ion(RIGHT * 2.6 + UP * 0.6, 0.2, cfg.POSITIVE)
    neg = eq(r"(-q)\ \leftarrow", cfg.FONT["section"], cfg.ELECTRON).move_to(LEFT * 3.6 + DOWN * 1.0)
    pos = eq(r"(+q)\ \rightarrow", cfg.FONT["section"], cfg.CURRENT).move_to(RIGHT * 3.6 + DOWN * 1.0)
    same = eq(r"=", cfg.FONT["title"], cfg.WHITE).move_to(DOWN * 1.0)
    scene.play(FadeIn(e_dot), FadeIn(p_dot), left_arrow.grow_in(), right_arrow.grow_in(), run_time=1.0)
    scene.play(FadeIn(neg), FadeIn(pos), run_time=0.8)
    scene.play(FadeIn(same, scale=1.3), run_time=0.6)
    same_i = eq(r"\text{same current } I", cfg.FONT["section"], cfg.VALID).move_to(DOWN * 2.6)
    scene.play(FadeIn(same_i, shift=UP * 0.1), run_time=0.8)

    # --- 4. The convention came first --------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.5)
    line = Line(LEFT * 5.5, RIGHT * 5.5, stroke_color=cfg.MUTED, stroke_width=4).shift(DOWN * 0.2)
    a = glow_dot(LEFT * 4.8 + DOWN * 0.2, cfg.CURRENT, 0.15)
    b = glow_dot(RIGHT * 4.8 + DOWN * 0.2, cfg.ELECTRON, 0.15)
    a_lab = VGroup(txt("1740s", cfg.FONT["section"], cfg.CURRENT), txt("the convention", cfg.FONT["small"], cfg.WHITE))
    b_lab = VGroup(txt(str(pm.HISTORY["thomson"]), cfg.FONT["section"], cfg.ELECTRON), txt("the electron", cfg.FONT["small"], cfg.WHITE))
    for lab, dot in ((a_lab, a), (b_lab, b)):
        lab.arrange(DOWN, buff=0.15).next_to(dot, UP, buff=0.4)
    scene.play(Create(line), FadeIn(a), FadeIn(a_lab), run_time=0.9)
    scene.play(FadeIn(b), FadeIn(b_lab), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(a_lab[0], color=cfg.WHITE, scale_factor=1.05)])
