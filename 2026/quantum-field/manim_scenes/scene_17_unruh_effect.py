"""Scene 29 — the Unruh effect. A spacetime diagram (space across, time up)
with 45° light lines. Two detectors set out from the same event: a cyan one
drifting at constant velocity along a straight worldline, and a gold one
accelerating forever along a hyperbola (computed Rindler worldline). The
inertial detector's counter stays at zero; the accelerated detector
flickers with seeded clicks and glows warm. Unruh (1976), with Fulling and
Davies; T_U = ħa/(2πck_B) boxed. A table computed by the model: 9.81 m/s²
→ 3.98×10⁻²⁰ K, 10⁶ → 4.05×10⁻¹⁵ K, 10¹⁵ → 4.05×10⁻⁶ K, and the
acceleration for 1 K, 2.47×10²⁰ m/s², highlighted with "hard to observe".
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene17UnruhEffect(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "17")
