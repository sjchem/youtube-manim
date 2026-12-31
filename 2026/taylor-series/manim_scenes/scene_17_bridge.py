"""Scene 17 — Why bridges have gaps. A steel bridge deck on piers with an
expansion joint (a comb of interlocking teeth) at its right end. A sun
warms it: the deck slides into the joint (growth exaggerated, labelled) and
the chips read 100 m, +30 °C, grows ≈ 3.6 cm (``BRIDGE``). Then two
neighbouring atoms (periwinkle) on the left; on the right the coral energy
curve U(q) of their separation (``BOND.morse``, illustrative units). As the
atoms drift together and apart a dot rides the curve; at the resting
distance a cyan level line shows the flat bottom. The Taylor expansion at
the bottom appears with the constant and slope terms struck out, leaving
the orange square term, which is drawn as a parabola over the curve
(``BOND.spring``), and the atoms are joined by a spring. Heated (energy
``BOND.energies``, motion slowed), the spring swings symmetrically
(``BOND.q_spring``); a countdown asks whether the average separation moves.
A cyan "average" marker stays exactly at the resting distance: a perfect
spring cannot explain expansion.
"""

from manim_scenes.lesson_flow import *

Br, Bd = pm.BRIDGE, pm.BOND
GRAPH = dict(origin=[2.6, -2.55, 0], x_unit=2.3, x_range=(-0.75, 1.75), y_unit=3.0, y_range=(-0.1, 1.15))
ATOM_Y = -0.4
LEFT_ATOM_X = -6.2
REST = 3.0                 # screen distance between the atoms at rest
Q_SCALE = 1.6              # screen units per unit of q in the atom picture
SLOW = 0.55                # model time units per second of screen time (motion slowed)


class Scene17Bridge(Scene):
    def construct(self) -> None:
        play_scene(self)


def make_graph() -> Graph:
    return Graph(**GRAPH, x_label="q", y_label="U", grid=False)


def atom(x: float, color: str = cfg.ATOM) -> VGroup:
    return bead([x, ATOM_Y, 0], color, 0.44, glow=0.5)


def atoms_at(q: float, spring: bool = False) -> VGroup:
    """Two atoms whose separation is the rest distance plus q (in screen units Q_SCALE per unit)."""
    a, b = LEFT_ATOM_X, LEFT_ATOM_X + REST + q * Q_SCALE
    parts = VGroup()
    if spring:
        parts.add(spring_between([a + 0.44, ATOM_Y, 0], [b - 0.44, ATOM_Y, 0], coils=8, amp=0.2, color=cfg.LAYER[2], width=5))
    parts.add(atom(a), atom(b))
    return parts


def average_marker(q: float, color: str = cfg.ANCHOR) -> VGroup:
    x = LEFT_ATOM_X + REST + q * Q_SCALE
    line = DashedLine([x, ATOM_Y - 1.0, 0], [x, ATOM_Y + 1.1, 0], dash_length=0.12, stroke_color=color, stroke_width=4)
    tag = txt("average", cfg.FONT["small"], color).next_to(line, UP, buff=0.12)
    return VGroup(line, tag)


def rest_mark() -> VGroup:
    x = LEFT_ATOM_X + REST
    return VGroup(Line([x, ATOM_Y - 0.75, 0], [x, ATOM_Y - 0.5, 0], stroke_color=cfg.MUTED, stroke_width=4),
                  txt("rest", cfg.FONT["tiny"], cfg.MUTED).move_to([x, ATOM_Y - 1.05, 0]))


def bridge(extend: float) -> VGroup:
    """Deck, piers and an expansion joint; the deck's right end slides by ``extend`` screen units."""
    left, right, y = -6.2, 4.1 + extend, 0.2
    deck = Rectangle(width=right - left, height=0.42, stroke_color=cfg.MUTED, stroke_width=2,
                     fill_color="#5B6B7C", fill_opacity=1).move_to([(left + right) / 2, y, 0])
    piers = VGroup(*[Rectangle(width=0.4, height=2.0, stroke_width=0, fill_color="#3A4756", fill_opacity=1)
                     .move_to([x, y - 1.21, 0]) for x in (-5.4, -1.0, 3.4)])
    teeth_deck = VGroup(*[Rectangle(width=0.5, height=0.1, stroke_width=0, fill_color="#8FA3B5", fill_opacity=1)
                          .move_to([right + 0.2, y - 0.15 + 0.15 * k, 0]) for k in range(3)])
    abut = Rectangle(width=1.5, height=0.42, stroke_color=cfg.MUTED, stroke_width=2, fill_color="#46535F",
                     fill_opacity=1).move_to([5.75, y, 0])
    teeth_abut = VGroup(*[Rectangle(width=0.5, height=0.08, stroke_width=0, fill_color="#8FA3B5", fill_opacity=1)
                          .move_to([4.85, y - 0.075 + 0.15 * k, 0]) for k in range(2)])
    ground = Rectangle(width=13.4, height=0.5, stroke_width=0, fill_color="#20303F", fill_opacity=1).move_to([0, y - 2.45, 0])
    return VGroup(ground, piers, abut, teeth_abut, deck, teeth_deck)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "17", "Why bridges have gaps")

    # --- 0. a bridge grows in the sun ---------------------------------------------------------------------------------------------
    grow = ValueTracker(0.0)
    deck = live(VGroup(), lambda: bridge(0.55 * grow.get_value()))
    scene.play(FadeIn(deck, shift=UP * 0.2), run_time=1.0)
    sun = VGroup(Circle(radius=0.45, stroke_width=0, fill_color=cfg.GOLD, fill_opacity=1),
                 *[Line(UP * 0.6, UP * 0.85, stroke_color=cfg.GOLD, stroke_width=5).rotate(k * TAU / 10, about_point=ORIGIN)
                   for k in range(10)]).move_to([-4.8, 2.6, 0])
    facts = VGroup(chip(f"{fx(Br.length_m)} m of steel", cfg.MUTED, cfg.FONT["body"]),
                   chip(f"+{fx(Br.warming_c)} °C", cfg.ENERGY, cfg.FONT["body"])).arrange(RIGHT, buff=0.4)
    facts.move_to([1.4, 2.6, 0])
    scene.play(FadeIn(facts[0], shift=UP * 0.1), run_time=0.7)
    scene.play(FadeIn(sun, scale=0.6), FadeIn(facts[1], shift=UP * 0.1), run_time=0.9)
    scene.play(grow.animate.set_value(1.0), Rotate(sun, PI / 5), run_time=3.0)
    deck.clear_updaters()
    growth = result_label(f"grows ≈ {fx(Br.growth_cm, 1)} cm", cfg.RESULT, cfg.FONT["section"]).move_to([1.4, 1.5, 0])
    scene.play(FadeIn(growth, shift=UP * 0.1), run_time=0.8)
    joint = VGroup(txt("expansion joint", cfg.FONT["body"], cfg.ANCHOR), txt("(gap exaggerated)", cfg.FONT["tiny"], cfg.MUTED))
    joint.arrange(DOWN, buff=0.12).move_to([4.6, -1.3, 0])
    pointer = Arrow(joint.get_top() + UP * 0.05, [4.75, 0.0, 0], buff=0.08, color=cfg.ANCHOR, stroke_width=4)
    play_in(scene, t, 1, FadeIn(joint), GrowArrow(pointer), run_time=0.9)

    # --- 1. two atoms and their energy curve -------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.6)
    g = make_graph()
    morse = g.curve(Bd.morse, *GRAPH["x_range"], cfg.ENERGY, 6, samples=300)
    q = ValueTracker(0.0)
    pair = live(VGroup(), lambda: atoms_at(q.get_value()))
    rider = live(VGroup(), lambda: g.dot(q.get_value(), float(Bd.morse(q.get_value())), cfg.ATOM, 0.12))
    sep = live(VGroup(), lambda: VGroup(
        DoubleArrow([LEFT_ATOM_X, ATOM_Y + 0.75, 0], [LEFT_ATOM_X + REST + q.get_value() * Q_SCALE, ATOM_Y + 0.75, 0],
                    buff=0, stroke_width=4, tip_length=0.2, color=cfg.MUTED),
        eq("r", cfg.FONT["body"], cfg.MUTED).move_to([LEFT_ATOM_X + (REST + q.get_value() * Q_SCALE) / 2, ATOM_Y + 1.2, 0])))
    note = txt("illustrative units", cfg.FONT["tiny"], cfg.MUTED).move_to(g.p(1.0, -0.3))
    scene.play(FadeIn(pair), FadeIn(sep), run_time=0.8)
    scene.play(FadeIn(g.group), Create(morse), FadeIn(rider), FadeIn(note), run_time=1.4)
    for target in (Bd.turning(Bd.energies[1])[0] * 0.9, Bd.turning(Bd.energies[1])[1], 0.0):
        scene.play(q.animate.set_value(target), run_time=1.6)
    level = Line(g.p(-0.45, 0), g.p(0.45, 0), stroke_color=cfg.ANCHOR, stroke_width=6)
    flat_tag = VGroup(txt("force = 0", cfg.FONT["body"], cfg.ANCHOR), txt("flat bottom", cfg.FONT["body"], cfg.ANCHOR))
    flat_tag.arrange(DOWN, buff=0.15).move_to(g.p(1.15, 1.0))
    play_in(scene, t, 2, Create(level), FadeIn(flat_tag, shift=UP * 0.1), run_time=1.0)

    # --- 2. Taylor at the bottom: the square term is a spring --------------------------------------------------------------------------------
    beat(scene, t, 2)
    for m in (pair, rider, sep):
        m.clear_updaters()
    expand = eq([r"U \approx", r"c_0", r"+\,c_1 q", r"+\,c_2\,q^2"], cfg.FONT["section"], cfg.WHITE).move_to([3.4, 2.75, 0])
    expand[3].set_color(cfg.LAYER[2])
    scene.play(FadeOut(flat_tag), FadeIn(expand, shift=DOWN * 0.1), run_time=0.9)
    marks = VGroup(strike(expand[1]), strike(expand[2]))
    scene.play(Create(marks[0]), run_time=0.6)
    scene.wait(0.6)
    scene.play(Create(marks[1]), run_time=0.6)
    scene.wait(0.5)
    bowl = g.curve(Bd.spring, -0.75, 0.75, cfg.LAYER[2], 6, samples=200)
    scene.play(Create(bowl), Indicate(expand[3], color=cfg.LAYER[2], scale_factor=1.08), run_time=1.4)
    springy = atoms_at(0.0, spring=True)
    perfect = txt("a perfect spring", cfg.FONT["body"], cfg.LAYER[2]).move_to([LEFT_ATOM_X + REST / 2, ATOM_Y + 2.1, 0])
    play_in(scene, t, 3, FadeOut(sep), FadeOut(pair), FadeIn(springy), FadeIn(perfect, shift=UP * 0.1), run_time=1.0)

    # --- 3. heat it: symmetric swings; predict ------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    E = Bd.energies[0]
    clock = ValueTracker(0.0)
    scene.remove(springy)
    swing = live(VGroup(), lambda: atoms_at(float(Bd.q_spring(E, clock.get_value())), spring=True))
    rider = live(VGroup(), lambda: g.dot(float(Bd.q_spring(E, clock.get_value())),
                                         float(Bd.spring(Bd.q_spring(E, clock.get_value()))), cfg.LAYER[2], 0.12))
    scene.add(swing, rider)
    scene.play(FadeOut(VGroup(expand, marks, level)), FadeOut(morse), FadeIn(rest_mark()), run_time=0.6)
    heat = chip("heated (slowed down)", cfg.ENERGY, cfg.FONT["small"]).move_to([3.4, 3.25, 0])
    scene.play(FadeIn(heat), clock.animate(rate_func=linear).set_value(SLOW * 1.6), run_time=1.6)
    ask = txt("average separation?", cfg.FONT["body"], cfg.ANCHOR).move_to([LEFT_ATOM_X + REST / 2 + 0.3, 2.1, 0])
    scene.play(fade_through(perfect, ask), clock.animate(rate_func=linear).set_value(SLOW * 3.2), run_time=1.6)
    span = time_left(scene, t, 4) - 0.1
    scene.play(clock.animate(rate_func=linear).set_value(SLOW * (3.2 + span)), run_time=span)

    # --- 4. it doesn't -----------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    mark = average_marker(0.0)
    # Stack the conclusion beneath the heat label with room for its entrance.
    stays = chip("perfect spring: no expansion", cfg.MISS, cfg.FONT["body"]).next_to(heat, DOWN, buff=0.35)
    scene.play(FadeIn(mark), clock.animate(rate_func=linear).set_value(clock.get_value() + SLOW * 1.2), run_time=1.2)
    scene.play(FadeIn(stays, shift=UP * 0.1), clock.animate(rate_func=linear).set_value(clock.get_value() + SLOW),
               run_time=1.0)
    finish(scene, t, fill=lambda s: [clock.animate(rate_func=linear).set_value(clock.get_value() + SLOW * s)])
