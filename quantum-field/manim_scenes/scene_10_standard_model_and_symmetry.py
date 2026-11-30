"""Scene 18 — the Standard Model. A purple question mark over a scatter of
"particle zoo" dots; the dots snap into one framework labelled "the
Standard Model". Three interaction chips appear (electromagnetic, weak,
strong) and a fourth, gravity, is struck out in red. The twelve matter
tiles build generation by generation: quarks in apricot, leptons in blue
and cyan, with column heads I, II, III. Three tiles — up, down, electron —
glow as the stuff of ordinary matter. Then a 3D stage: a proton (u, u, d)
and a neutron (u, d, d), colour-charged quarks bound by live wriggling
gluon tubes inside a seething teal sea of seeded virtual activity, both
turning slowly: bound quantum systems of interacting fields.

Scene 19 — symmetry writes the rules. "Gauge fields carry the
interactions." Three rows build: a photon tile for electromagnetism between
charged matter; eight teal gluon tiles for the strong interaction between
colour charges; W⁺, W⁻ and Z⁰ for the weak interaction, with a beta decay
n → p + e⁻ + ν̄. The gauge group SU(3)_C × SU(2)_L × U(1)_Y is boxed, each
factor coloured like its row. Symmetry as a rule-book: the electron–photon
vertex is allowed (green), a vertex where an electron simply vanishes into
two photons is forbidden (red). Noether (1918): three live symmetry rows —
a clock that ticks on (time → energy), a shape that slides (position →
momentum), a shape that turns (direction → angular momentum).
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene10StandardModelAndSymmetry(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "10")
