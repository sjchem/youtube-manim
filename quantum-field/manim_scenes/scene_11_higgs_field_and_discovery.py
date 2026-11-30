"""Scene 20 — the Higgs field. A puzzle: a long gold photon line reaches
across the frame while a cyan W line dies out within a short range — "as if
heavy". Three medallions (Brout, Englert, Higgs, 1964) and "and others".
The potential V(H) writes itself, then rises in 3D as a magenta polar mesh
shaped like the punt of a wine bottle, turning slowly. A ball balanced on
the central hump rolls off and settles in the trough; a gold ring marks the
trough with v ≈ 246 GeV (computed from the Fermi constant). The Yukawa
relation m_f = y_f v/√2 is followed by a log-scale bar chart of couplings
computed from measured masses: the top quark near 1, the electron near
3×10⁻⁶. W and Z tiles light up "massive", the photon stays "massless". A
struck-out syrup picture gives way to the boxed statement that the mass
terms in the equations change.

Scene 21 — July 4, 2012. A timeline arrow runs from 1964 (prediction) to
2012 (discovery), its length counted out in years. Two chips, ATLAS and
CMS at CERN, and the date. An ILLUSTRATIVE diphoton mass spectrum (labelled
as such: shape only, not data) builds point by point; a small bump rises at
125 GeV and m_H ≈ 125 GeV is boxed. Finally a 3D Higgs sheet floats at a
constant height above a dashed "zero" plane, with no ripples at all: a
nonzero field value with no particles present. "So what does empty mean?"
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene11HiggsFieldAndDiscovery(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "11")
