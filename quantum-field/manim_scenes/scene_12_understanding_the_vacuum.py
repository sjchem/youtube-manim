"""Scene 22 — the quantum vacuum. A sealed 3D chamber full of seeded gas
molecules and a few dust grains, drifting. The pump runs: molecules and
dust fade away, a shield chip appears and a live thermometer falls toward
absolute zero. Inside the now-empty box a purple field sheet is still
there, breathing gently: no particles is not no fields. Ĥ|0⟩ = E_vac|0⟩
writes itself with "a particular quantum state". A row of small oscillator
ladders (one per mode) lights each ground rung, ½ħω, and the formal sum
E_vac = ½ Σ ħω_k appears. Bars of the summed zero-point energy, cut off at
ever higher frequency (∝ Λ⁴), climb off the top of the frame toward a
purple ∞; then two green chips: energy differences and vacuum correlations
are measurable.

Scene 23 — fluctuations, carefully. ΔxΔp ≥ ħ/2 is shown live: a cyan
position distribution squeezes while the gold momentum distribution
widens, their product pinned at the bound. "φ and its conjugate momentum
π" carry the same rule. Then the vacuum's numbers: a histogram of 4000
seeded samples of the field at one site of the lattice model builds bar by
bar around zero, its mean line sits at ⟨φ⟩ = 0 while its width is the
computed variance G(0) > 0. Next, sample vacuum configurations of the
whole lattice field appear one after another on a 3D stage, each a
different possible shape, labelled snapshots of possibilities, not a movie.
Finally two chips: a stationary vacuum is not literally shaking; the
fluctuations live in statistics and correlations — and a purple question.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene12UnderstandingTheVacuum(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "12")
