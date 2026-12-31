"""Scene 16 — what resistance really is. V = IR and R = ρL/A. A 3D copper
wire stretches and thickens while a live R bar answers (R ∝ L/r²). These
laws describe, they don't explain: two questions. Drude's σ = ne²τ/m and the
chain "more scattering → shorter τ → lower σ → higher ρ". From copper's
measured resistivity τ comes out at 2.5×10^-14 s, and the mean free path
ℓ = v_F τ ≈ 40 nm: an electron glides past more than a hundred lattice
spacings along a long row of ions. A ball that crashes into every atom is
crossed out: what lets them slip through? Bloch waves. Felix Bloch's portrait (1928) and his theorem,
ψ_nk(r) = e^{ik·r} u_nk(r), its two factors coloured. Three stacked live
curves above a row of ions: a travelling plane wave (purple), a
lattice-periodic u(x) (copper), and their product — a wave that carries the
crystal's pattern with it as it moves (computed by ``bloch_wave``). The
product slides through the perfect lattice untouched; the crashing-ball
picture is struck out. Then the lattice starts to tremble and one ion goes
missing: real crystals are neither perfect nor still.

Combines original shots 25, 26 without dropping their topics.
"""

from manim import Scene
from manim_scenes.common import end_scene
from manim_scenes.assembly import play_group


def play_scene(scene: Scene) -> None:
    play_group(scene, "16")


class Scene16ResistanceAndBloch(Scene):
    def construct(self) -> None:
        play_scene(self)
