"""Scene 08 — Drude's pinball machine. Paul Drude's portrait (1900). A box of
faint ion cores; electrons fly in straight lines and scatter in random new
directions, leaving short fading trails (a seeded simulation from
``physics_models.drude_walk``). Switch on a field and the flights bend into
arcs; one gold electron's long trail shows the slow net drift. σ = ne²τ/m
names what Drude linked. The heat-capacity test: the classical bar towers
over the electrons' measured share (about one percent, computed from the
Sommerfeld result). Sommerfeld and Bloch take over; the ball becomes a wave.

Combines original shots 13 without dropping their topics.
"""

from manim import Scene
from manim_scenes.common import end_scene
from manim_scenes.assembly import play_group


def play_scene(scene: Scene) -> None:
    play_group(scene, "08")


class Scene08DrudeAndTheQuantumClue(Scene):
    def construct(self) -> None:
        play_scene(self)
