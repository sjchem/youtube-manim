"""Scene 22 — Stay curious. The channel's closing card (thank you, SUBSCRIBE,
stay curious, keep following the mathematics) over a faint orbit: the ring
and a small ship run round at low opacity while its high-order prediction
(``SINE.orbit_order``, ``ORBIT.predict``) traces the circle with it, never further than it stays
true (``SINE.orbit_turn``).
"""

from manim_scenes.lesson_flow import *

Sn = pm.SINE
VIEW = OrbitView([0.0, 0.0, 0.0], 3.1)


class Scene22Subscribe(Scene):
    def construct(self) -> None:
        play_scene(self)


def faint(mob: Mobject, opacity: float = 0.3) -> Mobject:
    """Stroke-only fade (set_opacity would fill open curves)."""
    for m in mob.family_members_with_points():
        m.set_stroke(opacity=opacity * (m.get_stroke_opacity() or 1))
        if m.get_fill_opacity():
            m.set_fill(opacity=opacity * m.get_fill_opacity())
    return mob


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "22", None)
    ring = VIEW.ring(opacity=0.2)
    clock = ValueTracker(0.0)
    ghost = live(VMobject(), lambda: faint(VIEW.ghost(Sn.orbit_order, clock.get_value, cfg.APPROX, 5), 0.35))
    craft = diagram_ship(VIEW, clock.get_value, size=0.4, opacity=0.4)
    card = subscribe_card()
    card.tagline[1].become(txt("Keep following the mathematics.", 36, cfg.CYAN).move_to(card.tagline[1]))
    scene.add(ring, ghost, craft)
    scene.play(FadeIn(ring), FadeIn(card.thank_you, shift=DOWN * 0.15), clock.animate(rate_func=linear).set_value(Sn.orbit_turn * 0.15),
               run_time=0.8)
    scene.play(FadeIn(card.subscribe, scale=1.12), Create(card.rule), clock.animate(rate_func=linear).set_value(Sn.orbit_turn * 0.3),
               run_time=1.0)
    scene.play(FadeIn(card.tagline, shift=UP * 0.15), clock.animate(rate_func=linear).set_value(Sn.orbit_turn * 0.4), run_time=0.7)
    finish(scene, t, fill=lambda s: [clock.animate(rate_func=linear).set_value(Sn.orbit_turn),
                                     Indicate(card.subscribe, color=cfg.WHITE, scale_factor=1.04)])
