"""Original sequence 03 — Newton's invisible force. Two polished masses pull on each other
with glowing blue force arrows. Newton's portrait arrives with a gold 1687
chip. F = GMm/r² is written large; the separation r doubles live and both
arrows shrink to exactly a quarter (computed from the law). On a turning 3D
stage the Sun holds five planets on Keplerian orbits (outer planets slower).
Planet highlights face the Sun. Short orbit arcs sort by depth around a smooth
solar glow; the Neptune marker
has a clear gap in the orbit guides and a separate footer caption;
the outermost lights up as Neptune, predicted in 1846 before it was recognized. The
Sun and the Earth sit far apart across a dashed line labelled with the computed
150 million km, and a gold question mark pulses in the empty space between
them: what carries the pull?

Original sequence 04 — the falling elevator. Einstein's portrait (1907 chip). A closed
elevator cabin hangs in its shaft with a passenger holding an apple. The cable
snaps with a red spark; the shaft's floor markers stream upward faster and
faster (free fall) while the passenger and the released apple float together.
The shaft fades into deep space: stars stand still and the floating is
unchanged. "falling" = "floating". Then a rocket flame ignites beneath the
cabin; the stars stream downward, the apple drops to the floor exactly as it
does in a small Earth inset beside it. A gold boxed "equivalence principle"
and Einstein's "happiest thought" close the scene.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene02FromNewtonToFreefall(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "02")
