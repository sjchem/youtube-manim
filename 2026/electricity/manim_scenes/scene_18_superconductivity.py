"""Scene 18 — resistance vanishes. Heike Kamerlingh Onnes (1911) and liquid
helium. Mercury's resistance is traced as the temperature falls: a gentle
slope, then a cliff to zero near 4.2 K (schematic curve, the drop at the
measured T_c). "Superconductivity." Walther Meissner (1933, with Robert
Ochsenfeld): field lines from ``meissner_line`` pass straight through a
sample in the normal state and bend round it once it is cooled — the field
is expelled. Then a 3D stage: a frosted superconducting disc with a magnet
hovering and bobbing above it. Cooper pairs. John Bardeen's portrait with medallions for Leon
Cooper and Robert Schrieffer (1957, BCS). On a 3D stage, a sheet of ion cores:
a passing electron tugs the ions toward its path, leaving a lingering pucker
of positive charge (a decaying wake), and a second electron is drawn along
behind it. The two are joined by a purple bond: a Cooper pair. An energy
gap opens around E_F while pairs move in step (one arrow for all). Pauli's
rule still holds per electron. A superconducting ring carries a current that
circulates without fading. Caveats as chips; then the original mystery
returns: slow electrons, fast energy.

Combines original shots 28, 29 without dropping their topics.
"""

from manim import Scene
from manim_scenes.common import end_scene
from manim_scenes.assembly import play_group


def play_scene(scene: Scene) -> None:
    play_group(scene, "18")


class Scene18Superconductivity(Scene):
    def construct(self) -> None:
        play_scene(self)
