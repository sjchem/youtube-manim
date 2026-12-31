"""Scene 28 — correlation is not a signal. A chip: nothing travels faster
than light. On a 3D spacetime stage (time vertical) two events glow, each
wrapped in its light cone; the cones do not reach one another. The
condition |Δr| > c|Δt| is boxed: spacelike. Chips separate correlation
from causation. The commutator [φ̂(x), φ̂(y)] = 0 (microcausality) sits
beside a nonzero G(x, y). The 2022 experiment as a spacetime sketch: two
gold sampling pulses (195 fs each) side by side, their 45° light lines
falling short of each other across a 470 fs light-travel separation
(numbers from the brief, stored in the model). Three verdict chips: no
message faster than light; not by itself a Bell test; correlations
detected. Finally Reeh–Schlieder (1961): a small region on a field sheet,
operators A(O) acting on |0⟩, and a dense spray of dots filling a large
circle labelled ℋ — with "no faster-than-light signalling" in green.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene16CorrelationsAndCausality(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "16")
