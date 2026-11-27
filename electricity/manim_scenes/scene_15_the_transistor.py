"""Scene 15 — the transistor. Bardeen, Brattain and Shockley (1947, Bell
Labs). A 3D field-effect transistor turns on its stage: a p-type silicon
block, blue n-type source and drain wells, a thin glassy oxide and a gold
gate. Gold field arrows grow down from the gate; a sheet of electrons fades
in beneath it (the channel) and streams from source to drain. Off: the
channel fades; on again. The view pulls back to a chip tiled with switches
that flicker. Device chips; "applied quantum physics"; a hot processor and
the next question.

Combines original shots 24 without dropping their topics.
"""

from manim import Scene
from manim_scenes.common import end_scene
from manim_scenes.assembly import play_group


def play_scene(scene: Scene) -> None:
    play_group(scene, "15")


class Scene15TheTransistor(Scene):
    def construct(self) -> None:
        play_scene(self)
