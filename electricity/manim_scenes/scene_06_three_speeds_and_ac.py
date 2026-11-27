"""Scene 06 — three very different speeds. A powers-of-ten axis spans
10^-5 to 10^9 m/s. Four glowing markers drop onto it one by one, each with a
stem and a name: the drift speed (blue), copper's Fermi velocity (cyan), a
cable signal (gold), light (white). A purple brace spans nearly thirteen
orders of magnitude. Then the 3D circuit returns, its loop already full of
electrons. The switch closes, and a gold front races away from it in both
directions along the wires; when it reaches the bulb the bulb blooms, while
the electrons have hardly moved. "fast, but never faster than light". alternating current goes nowhere. Two lanes of electrons: DC
drifts steadily one way; AC sloshes back and forth. I = I0 sin ωt is drawn
as a live sine whose zero crossings flash: at 50 Hz, 100 reversals per
second. Then a zoom to the micrometre scale: one electron's average position
swings through ±0.23 µm (computed) beside the outline of a 2 µm bacterium at
the same scale. A city skyline lights up: energy delivered, not electrons.
The scene ends on the next question.

Combines original shots 09, 10 without dropping their topics.
"""

from manim import Scene
from manim_scenes.common import end_scene
from manim_scenes.assembly import play_group


def play_scene(scene: Scene) -> None:
    play_group(scene, "06")


class Scene06ThreeSpeedsAndAc(Scene):
    def construct(self) -> None:
        play_scene(self)
