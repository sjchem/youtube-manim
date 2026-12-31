"""Scene 07 — into the copper. A copper bar swells and dissolves into a
polished-section mosaic of crystal grains (computed Voronoi cells); one grain
swells into a neat array of ion cores. A schematic copper atom: nucleus 29+
and shells holding 2, 8, 18 and 1 electrons, all turning. Its configuration
[Ar] 3d10 4s1 with the lone 4s electron in gold, far out, wrapped in a soft
purple cloud. Then a row of atoms closes in: their outer clouds overlap and
merge into one glowing band that runs the whole length of the crystal. the copper crystal. A face-centred cubic cell builds on a
turning 3D stage: twelve edges, eight corner atoms, then six face atoms in a
brighter copper. A gold dimension bar names the lattice constant
a = 0.3615 nm. The cell gives way to one gold atom with its twelve nearest
neighbours (a cuboctahedron, bonds drawn). Counting atoms per cube,
8 × 1/8 + 6 × 1/2 = 4, gives n = 4/a³ = 8.5×10^28 m^-3, the n used for the
drift speed (green check). A 2×2×2 block of ion cores fills with a haze of
electrons: metallic bonding. "Electron sea" is handled with care: marbles
are crossed out and a purple wave runs through the lattice. Finally 4s, 4p
and 3d chips merge: one free electron per atom is an approximation.

Combines original shots 11, 12 without dropping their topics.
"""

from manim import Scene
from manim_scenes.common import end_scene
from manim_scenes.assembly import play_group


def play_scene(scene: Scene) -> None:
    play_group(scene, "07")


class Scene07InsideCopper(Scene):
    def construct(self) -> None:
        play_scene(self)
