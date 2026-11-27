"""Scene 11 — the exclusion principle. A disconnected copper bar full of
jittering electrons and a question: why no current by itself? Wolfgang
Pauli's portrait (1925) and his rule. One orbital box takes a spin-up and a
spin-down electron; a third bounces off with a red cross; s = ½. Chips name
what the rule explains. Cooling toward absolute zero: the classical guess
piles every electron at the bottom (red); quantum mechanics stacks them two
per level, rung by rung, up to a gold dashed line: the Fermi energy. the Fermi sea. A turning 3D momentum space: k_x, k_y, k_z axes
and a faint lattice of allowed states. A wireframe sphere marks states of
equal energy. The occupied states fill from the centre outward, two
electrons per point, until a glowing ball (the Fermi sphere) is bounded by a
gold Fermi surface. E_F = ħ²(3π²n)^{2/3}/2m builds term by term and evaluates
to about 7.0 eV for copper; v_F = √(2E_F/m) → 1.57×10^6 m/s ≈ 1570 km/s.
Velocity arrows on the surface keep pointing fast in every direction near
absolute zero: quantum statistics, not heat.

Combines original shots 17, 18 without dropping their topics.
"""

from manim import Scene
from manim_scenes.common import end_scene
from manim_scenes.assembly import play_group


def play_scene(scene: Scene) -> None:
    play_group(scene, "11")


class Scene11PauliAndFermi(Scene):
    def construct(self) -> None:
        play_scene(self)
