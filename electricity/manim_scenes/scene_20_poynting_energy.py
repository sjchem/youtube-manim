"""Scene 20 — Poynting's discovery. John Henry Poynting (1884) and his
vector, S = (1/μ0) E × B, boxed. A 3D triad turns on a stage: gold E, teal B
and the coral S perpendicular to both, with its units, W/m². Then a 3D
coaxial cable: copper inner wire, translucent insulation, translucent outer
sleeve. Gold E arrows point radially out from the inner wire, teal B rings
circle it, and coral S arrows point along the cable — in the gap. Coral
energy streams through the insulation, not the copper. Integrating S over
the ring-shaped cross-section (done numerically in ``physics_models``) gives
exactly V I: 12 V × 2 A = 24 W.

Combines original shots 32 without dropping their topics.
"""

from manim import Scene
from manim_scenes.common import end_scene
from manim_scenes.assembly import play_group


def play_scene(scene: Scene) -> None:
    play_group(scene, "20")


class Scene20PoyntingEnergy(Scene):
    def construct(self) -> None:
        play_scene(self)
