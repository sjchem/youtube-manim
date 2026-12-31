"""Scene 02 — amber and an invisible fluid. A golden amber rod turns on a 3D
stage while a cloth rubs it; bits of straw on the floor leap up and cling.
The Greek word ἤλεκτρον morphs toward "electricity". William Gilbert's
portrait (1600) beside a big question mark. Two glass vessels exchange a
glowing fluid (labelled as the old idea it was), then Benjamin Franklin's
portrait with "+ excess" and "− deficiency" on the two vessels, and a rose
arrow from + to − that hints at the convention to come. current flows "backwards". A flat circuit diagram: battery,
loop, bulb. Rose arrowheads march round from + to −: conventional current.
Blue electrons fade in and drift the other way. Two equivalent pictures
balance on a line: negative charge moving left equals positive charge moving
right, I the same. A timeline shows the convention (1740s) set long before
the electron (1897).

Combines original shots 03, 04 without dropping their topics.
"""

from manim import Scene
from manim_scenes.common import end_scene
from manim_scenes.assembly import play_group


def play_scene(scene: Scene) -> None:
    play_group(scene, "02")


class Scene02AmberAndCurrent(Scene):
    def construct(self) -> None:
        play_scene(self)
