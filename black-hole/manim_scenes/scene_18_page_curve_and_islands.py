"""Original sequence 31 — the Page curve and islands. A dark horizon circle sends glowing
quanta outward; each stays tied by a teal dashed thread to a partner inside:
the radiation is entangled with the interior. Axes of radiation entropy
against evaporation time: the computed Hawking curve (red) climbs and keeps
climbing. Don Page (medallion, 1993) and the unitary Page curve (green) rise,
peak at the Page time (dashed marker) and fall back to zero as the black hole
disappears — both schematic. The gap between the curves is shaded red: the
paradox, labelled from the right with a pointer clear of the curves and marker.
Three chips name the 2019–2020 ideas: quantum extremal surfaces,
replica wormholes, islands. An island appears as a teal region inside the
horizon, linked to the cloud of radiation outside. A green chip (strong
theoretical evidence) and an orange one (not yet a complete, tested
description). Finally a jittered teal network relaxes into a smooth cyan
grid: perhaps spacetime emerges from quantum relationships.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene18PageCurveAndIslands(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "18")
