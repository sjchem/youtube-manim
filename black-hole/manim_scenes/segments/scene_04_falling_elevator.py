"""Scene 04 — the falling elevator. Einstein's portrait (1907 chip). A closed
elevator cabin hangs in its shaft with a passenger holding an apple. The cable
snaps with a red spark; the shaft's floor markers stream upward faster and
faster (free fall) while the passenger and the released apple float together.
The shaft fades into deep space: stars stand still and the floating is
unchanged. "falling" = "floating". Then a rocket flame ignites beneath the
cabin; the stars stream downward, the apple drops to the floor exactly as it
does in a small Earth inset beside it. A gold boxed "equivalence principle"
and Einstein's "happiest thought" close the scene.
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene04FallingElevator(Scene):
    def construct(self) -> None:
        play_scene(self)


def cabin(at, width: float = 4.0, height: float = 5.4) -> VGroup:
    at = np.asarray(at, dtype=float)
    back = RoundedRectangle(width=width, height=height, corner_radius=0.18, stroke_width=0, fill_color=cfg.PANEL_2,
                            fill_opacity=1).move_to(at)
    frame = RoundedRectangle(width=width, height=height, corner_radius=0.18, stroke_color=cfg.METAL, stroke_width=6,
                             fill_opacity=0).move_to(at)
    floor = Line(at + np.array([-width / 2 + 0.1, -height / 2 + 0.35, 0]), at + np.array([width / 2 - 0.1, -height / 2 + 0.35, 0]),
                 stroke_color=cfg.METAL, stroke_width=5)
    lamp = Rectangle(width=width * 0.4, height=0.08, stroke_width=0, fill_color=cfg.GOLD, fill_opacity=0.8).move_to(
        at + UP * (height / 2 - 0.2))
    group = VGroup(back, frame, floor, lamp)
    group.floor_y = -height / 2 + 0.35 + at[1]
    group.top = at + UP * height / 2
    group.keep_in_frame = True
    return group


def streaming(knob: Knob, xs: Sequence[float], *, spacing: float = 1.3, span: float = 10.0, color: str = cfg.MUTED,
              width: float = 1.1, stroke: float = 4, dots: bool = False, seed: int = 0) -> VGroup:
    """Floor markers (or stars) whose vertical offset follows ``knob`` (wrapping), for relative motion."""
    rng = np.random.default_rng(seed)
    count = int(span / spacing) + 2
    items = VGroup()
    for x in xs:
        for k in range(count):
            if dots:
                item = Dot([x + rng.uniform(-0.6, 0.6), 0, 0], radius=rng.uniform(0.02, 0.05), color=cfg.WHITE)
            else:
                item = Line([x - width / 2, 0, 0], [x + width / 2, 0, 0], stroke_color=color, stroke_width=stroke)
            item.base_y = -span / 2 + k * spacing + (rng.uniform(0, spacing) if dots else 0)
            items.add(item)

    def place(group):
        for item in group:
            y = (item.base_y + knob.value + span / 2) % span - span / 2
            item.move_to([item.get_center()[0], y, 0])
    place(items)
    items.add_updater(place)
    return items


def play_scene(scene: Scene) -> None:
    t = start(scene, "04")

    # --- 0. Einstein -----------------------------------------------------------------------------------------
    einstein = portrait("einstein", "Albert Einstein", 1907, height=3.6).move_to(UP * 0.2)
    play_in(scene, t, 1, FadeIn(einstein, shift=UP * 0.2), run_time=1.2)

    # --- 1. The cable snaps: free fall ------------------------------------------------------------------------
    beat(scene, t, 1)
    box = cabin(ORIGIN + UP * 0.35)
    person = astronaut(2.5).move_to([-0.65, box.floor_y + 1.25, 0])
    fruit = Circle(radius=0.21, stroke_width=0, fill_color="#E5484D", fill_opacity=1).move_to(person.get_right() + RIGHT * 0.25)
    cable = Line(box.top, box.top + UP * 3.0, stroke_color=cfg.METAL, stroke_width=5)
    offset, speed = Knob(0.0), Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    shaft = streaming(offset, (-3.4, 3.4))
    scene.play(FadeOut(einstein), FadeIn(box), FadeIn(person), FadeIn(fruit), Create(cable), FadeIn(shaft), run_time=1.2)
    scene.wait(0.8)
    spark = glow_dot(box.top + UP * 1.2, cfg.RED, 0.12)
    upper = Line(box.top + UP * 1.25, box.top + UP * 3.0, stroke_color=cfg.METAL, stroke_width=5)
    lower = Line(box.top, box.top + UP * 1.15, stroke_color=cfg.METAL, stroke_width=5)
    scene.remove(cable)
    scene.add(upper, lower)
    scene.play(FadeIn(spark, scale=2.0), run_time=0.3)
    drive(motor, speed, 3.0)                  # the shaft streams up ever faster: free fall
    drive(motor, offset, speed)
    falling = chip("falling", cfg.CYAN, cfg.FONT["body"]).move_to(DOWN * 3.1)
    scene.play(FadeOut(spark), upper.animate.shift(UP * 3.0).set_opacity(0), FadeIn(falling), run_time=1.0)
    # Passenger and apple drift together: nothing presses them to the floor.
    scene.play(person.animate.shift(UP * 0.35).rotate(0.08), fruit.animate.shift(UP * 0.45 + RIGHT * 0.15),
               run_time=3.0, rate_func=smooth)
    play_in(scene, t, 2, fruit.animate.shift(UP * 0.1), person.animate.shift(UP * 0.05), run_time=2.0)

    # --- 2. The same elevator far out in space ---------------------------------------------------------------
    beat(scene, t, 2)
    speed.value = 0.0
    stars = streaming(Knob(0.0), (-6.4, -5.2, -4.0, -2.8, 2.8, 4.0, 5.2, 6.4), spacing=1.4, dots=True, seed=3)
    space = chip("deep space", cfg.CYAN, cfg.FONT["body"]).move_to(DOWN * 3.1)
    shaft.clear_updaters()
    scene.play(FadeOut(shaft), FadeIn(stars), FadeOut(lower), fade_through(falling, space), run_time=1.2)
    play_in(scene, t, 3, person.animate.shift(DOWN * 0.1).rotate(-0.06), fruit.animate.shift(LEFT * 0.08 + DOWN * 0.06),
            run_time=3.0)

    # --- 3. You can't tell the difference ---------------------------------------------------------------------
    beat(scene, t, 3)
    same = VGroup(txt("falling", cfg.FONT["section"], cfg.CYAN), eq("=", cfg.FONT["title"], cfg.GREEN),
                  txt("floating", cfg.FONT["section"], cfg.CYAN)).arrange(RIGHT, buff=0.5).move_to(DOWN * 3.1)
    scene.play(fade_through(space, same), run_time=0.8)
    play_in(scene, t, 4, Indicate(same[1], color=cfg.WHITE, scale_factor=1.3), run_time=1.0)

    # --- 4. A rocket underneath: the apple falls, just as on Earth -------------------------------------------
    beat(scene, t, 4)
    scene.play(VGroup(box, person, fruit).animate.shift(LEFT * 2.6), FadeOut(same), run_time=0.8)
    bottom = box.get_bottom()
    flame = VGroup(Polygon(bottom + LEFT * 0.55, bottom + RIGHT * 0.55, bottom + DOWN * 1.2, stroke_width=0,
                           fill_color=cfg.AMBER, fill_opacity=1),
                   Polygon(bottom + LEFT * 0.25, bottom + RIGHT * 0.25, bottom + DOWN * 0.65, stroke_width=0,
                           fill_color=cfg.WHITE, fill_opacity=1))
    speed_up = Knob(0.0)
    drive(motor, speed_up, -2.5)                # stars stream downward: the cabin accelerates up
    stars_knob = Knob(0.0)
    drive(motor, stars_knob, speed_up)
    stars.clear_updaters()
    scene.remove(stars)
    stars2 = streaming(stars_knob, (-6.6, -5.4, -4.6, 3.4, 4.6), spacing=1.4, dots=True, seed=3)
    scene.add(stars2)
    scene.play(GrowFromEdge(flame, UP), person.animate.rotate(-0.02).move_to([box.get_center()[0] - 0.65, box.floor_y + 1.25, 0]),
               run_time=0.7)
    # Earth inset: the same drop under gravity.
    inset = RoundedRectangle(width=4.0, height=5.4, corner_radius=0.18, stroke_color=cfg.METAL, stroke_width=4,
                             fill_color=cfg.PANEL_2, fill_opacity=1).move_to(RIGHT * 3.4 + UP * 0.35)
    ground = Rectangle(width=3.8, height=0.5, stroke_width=0, fill_color=cfg.EARTH_GREEN, fill_opacity=0.8).move_to(
        inset.get_bottom() + UP * 0.35)
    fruit2 = fruit.copy().move_to(inset.get_center() + UP * 0.7)
    on_earth = txt("on Earth", cfg.FONT["small"], cfg.EARTH_GREEN).next_to(inset, UP, buff=0.15)
    in_rocket = txt("in a rocket", cfg.FONT["small"], cfg.AMBER).next_to(box, UP, buff=0.15)
    scene.play(FadeIn(inset), FadeIn(ground), FadeIn(fruit2), FadeIn(on_earth), FadeIn(in_rocket), run_time=0.8)
    drop = box.floor_y + 0.21 - fruit.get_center()[1]
    drop2 = ground.get_top()[1] + 0.21 - fruit2.get_center()[1]
    scene.play(fruit.animate(rate_func=rate_functions.ease_in_quad).shift(UP * drop),
               fruit2.animate(rate_func=rate_functions.ease_in_quad).shift(UP * drop2), run_time=1.2)
    equal = eq("=", 90, cfg.GREEN).move_to((box.get_right() + inset.get_left()) / 2)
    play_in(scene, t, 5, FadeIn(equal, scale=1.3), run_time=0.6)

    # --- 5. The equivalence principle -------------------------------------------------------------------------
    beat(scene, t, 5)
    stars2.clear_updaters()
    motor.clear_updaters()
    scene.play(FadeOut(VGroup(box, person, fruit, flame, inset, ground, fruit2, on_earth, in_rocket, equal, stars2)),
               run_time=0.8)
    principle = boxed(txt("the equivalence principle", cfg.FONT["section"], cfg.GOLD)).move_to(UP * 1.6)
    meaning = VGroup(txt("gravity", cfg.FONT["section"], cfg.SPACETIME), eq(r"\equiv", cfg.FONT["title"], cfg.WHITE),
                     txt("acceleration", cfg.FONT["section"], cfg.AMBER)).arrange(RIGHT, buff=0.45).move_to(UP * 0.0)
    local = txt("locally", cfg.FONT["small"], cfg.MUTED).next_to(meaning, DOWN, buff=0.25)
    scene.play(FadeIn(principle, scale=1.05), run_time=1.0)
    scene.play(FadeIn(meaning, shift=UP * 0.15), FadeIn(local), run_time=1.0)
    scene.wait(1.6)
    quote = quote_card(["the happiest thought of my life"], "Albert Einstein, 1907", width=8.0).move_to(DOWN * 2.6)
    scene.play(FadeIn(quote, shift=UP * 0.2), run_time=1.0)
    finish(scene, t, fill=lambda s: [Indicate(principle, color=cfg.WHITE, scale_factor=1.02, run_time=s)])
