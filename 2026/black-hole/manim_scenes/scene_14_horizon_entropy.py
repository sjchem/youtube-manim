"""Original sequence 25 — the entropy of a horizon. The lensed black hole swallows a
stream of glowing matter and gives nothing back. A purple quantum-field sheet
— the picture from our quantum-field film — ripples with faint vacuum
fluctuations: empty space is not nothing; an inertial detector sees calm while
an accelerating one sees particles. Jacob Bekenstein (medallion) and the
second law ΔS ≥ 0. A box of hot, bouncing gas drifts into a small black hole
and vanishes; a red "ΔS < 0?" asks whether the law just broke. The answer: a
purple wireframe horizon sphere — entropy grows with its area, not its volume.
S_BH = k_B c³A/4Għ = k_B A/4ℓ_P² appear while the sphere's cells light up teal
one by one: a quarter of the area, counted in Planck-sized tiles. Finally a
wireframe cube whose interior dims while its faces glow teal: the holographic
principle.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene14HorizonEntropy(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "14")
