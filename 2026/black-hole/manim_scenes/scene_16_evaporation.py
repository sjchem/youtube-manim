"""Original sequence 28 — evaporation. E = mc² sits above the lensed black hole, which
sheds purple quanta and slowly shrinks. A feedback loop of three glowing
nodes — mass ↓, temperature ↑, radiation ↑ — with a bright pulse racing round
it faster and faster. "Negative heat capacity". The evaporation time
t ≈ 5120πG²M³/ħc⁴ ∝ M³, with "×10 mass → ×1000 longer". A logarithmic
time axis in years carries the computed age of the universe (13.8 billion)
far to the left and a Sun-mass black hole's ≈ 10⁶⁷ years far to the right.
Computed curves M(t) = M₀(1 − t)^⅓ and T ∝ 1/M run to the end, where the
black hole shrinks to a point, flashes, and leaves a purple question mark:
quantum gravity. Chips: never detected from a real black hole; and the
question that opens the next chapter — what happens to the information?
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene16Evaporation(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "16")
