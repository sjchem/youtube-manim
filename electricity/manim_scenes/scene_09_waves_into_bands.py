"""Scene 09 — electrons are waves. Louis de Broglie's portrait (1924); an
electron dot unfolds into a wave. λ = h/p: a live wave whose wavelength
shrinks as a momentum bar grows. Erwin Schrödinger's portrait and Hψ = Eψ.
On a 3D stage, a little planetary orbit is crossed out and replaced by a
probability cloud of glowing points sampled from the hydrogen-like 1s
density |ψ|². An isolated atom's potential well with its ladder of discrete
levels (E_n ∝ −1/n²). Two wells slide toward each other. from two atoms to a band. Left: atoms with their orbitals;
right: an energy axis. Two atoms far apart share one level. As they close in
(a live separation knob), the level splits into a bonding orbital (same-sign
lobes, lower) and an antibonding orbital (opposite signs with a node,
higher), both computed by ``dimer_levels``. Then columns of computed
tight-binding levels for N = 1, 2, 3, 10 and 60 atoms (``chain_levels``)
fill the same fixed range; at the far right a solid band stands for ~10^23
atoms, with a brace for its width, 4|β|, set by neighbour coupling.

Combines original shots 14, 15 without dropping their topics.
"""

from manim import Scene
from manim_scenes.common import end_scene
from manim_scenes.assembly import play_group


def play_scene(scene: Scene) -> None:
    play_group(scene, "09")


class Scene09WavesIntoBands(Scene):
    def construct(self) -> None:
        play_scene(self)
