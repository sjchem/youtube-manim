"""Scene 10 — why band gaps appear. A row of ion cores with the periodic
potential V(x) dipping at each one; V(r + R) = V(r) with R drawn as one
lattice step. A purple travelling wave slides across the lattice. When its
wavelength fits (λ = 2a) it becomes two standing waves, drawn as |ψ|²: one
piles charge on the ions (blue, lower energy), the other between them (gold,
higher energy). The computed nearly-free-electron E(k) curve: the free
parabola (dashed) splits at k = ±π/a and a red gap opens; E_g = E_C − E_V
marked on it. Then a Bloch-like state spreads over a dozen atoms (a hopping
ball is crossed out), and a half-filled band asks which states are full.

Combines original shots 16 without dropping their topics.
"""

from manim import Scene
from manim_scenes.common import end_scene
from manim_scenes.assembly import play_group


def play_scene(scene: Scene) -> None:
    play_group(scene, "10")


class Scene10BandGaps(Scene):
    def construct(self) -> None:
        play_scene(self)
