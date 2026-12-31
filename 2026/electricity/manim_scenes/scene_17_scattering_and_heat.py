"""Scene 17 — where resistance comes from. A 3D block of ions ripples with a
travelling lattice wave: a phonon. An electron glides through and is knocked
off course where the wave is strongest; turning up the temperature turns up
the ripple (more phonons, higher resistivity). A 2D crystal shows the
defects: a vacancy, an impurity atom, a tilted grain boundary. The computed
Bloch–Grüneisen ρ(T) curve for copper rises from a residual floor.
Electron–electron interactions get a chip. Then the energy chain of Joule
heating: P = IV = I²R; field → carriers → lattice vibrations (glowing hot).
Heaters, power lines, processors — and: what if resistance vanished?

Combines original shots 27 without dropping their topics.
"""

from manim import Scene
from manim_scenes.common import end_scene
from manim_scenes.assembly import play_group


def play_scene(scene: Scene) -> None:
    play_group(scene, "17")


class Scene17ScatteringAndHeat(Scene):
    def construct(self) -> None:
        play_scene(self)
