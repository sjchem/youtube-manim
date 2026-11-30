"""Scene 24 — the Lamb shift. Willis Lamb and Robert Retherford (1947): a
hydrogen atom (a proton bead in a blue cloud) bathed in gold microwave
wiggles. An energy-level diagram: Dirac's theory puts 2S½ and 2P½ on one
line. They separate: the 2S½ line lifts by a hair, a magnifier ring opens
on the gap and the computed numbers appear — Δf ≈ 1058 MHz, ΔE = hΔf ≈
4.37×10⁻⁶ eV. Finally QED's explanation as two Feynman-diagram cartoons
(an electron with a photon loop, a photon with an electron–positron loop)
labelled self-energy and vacuum polarization, and a boxed line: the electron
in hydrogen cannot be separated from the quantum electromagnetic field.

Scene 25 — the Casimir effect. Casimir (1948). Two uncharged metal plates
face each other on a 3D stage, a gap a apart. Between them only a few gold
standing waves fit (n = 1, 2, 3, whole half-wavelengths); outside, a dense
crowd of modes of every wavelength. Inward arrows press on the plates and
the pressure law is boxed: F/A = −π²ħc/240a⁴, attractive. A 2D plot of
|F/A| ∝ 1/a⁴ marks a gap and half that gap; the second point stands
sixteen times higher (ratio computed by the model). Lamoreaux (1997):
a gold sphere above a plate. Finally a struck-out cartoon of particles
popping in the gap, and the boxed conclusion: the quantum electromagnetic
field plus boundaries gives real mechanical forces.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene13VacuumEvidence(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "13")
