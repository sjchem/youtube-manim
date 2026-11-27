"""Scene 12 — why fast electrons carry no current. "Symmetry." A 2D slice of
the Fermi sea: velocity arrows on the Fermi circle come in matched opposite
pairs, flashing two at a time; then all of them slide head to tail into a
closed loop: ⟨v⟩ = 0. On a 3D stage the Fermi sphere shifts slightly when a
gold field appears; the sliver of newly occupied states on one side glows
gold, the states vacated on the other fade, and a small green net-velocity
arrow appears. v_F / v_d ≈ 2×10^10 puts the shift in scale. Fermi–Dirac and the filled band. The distribution f(E) is
written, then drawn: a sharp step at absolute zero, softening only slightly
as the temperature dial climbs to 300 K (k_BT ≈ 0.026 eV against E_F ≈ 7
eV); a magnified inset around E_F shows the soft edge. A ladder of states:
deep electrons try to move and are blocked (red), electrons near the Fermi
level step into empty states (green) — the thin shell that also explains
Drude's missing heat. Then two cosine bands with their states as dots: a
completely filled band under a field changes nothing (the velocities still
cancel), a half-filled band shifts its occupation and a net green velocity
arrow appears.

Combines original shots 19, 20 without dropping their topics.
"""

from manim import Scene
from manim_scenes.common import end_scene
from manim_scenes.assembly import play_group


def play_scene(scene: Scene) -> None:
    play_group(scene, "12")


class Scene12StatesAndCurrent(Scene):
    def construct(self) -> None:
        play_scene(self)
