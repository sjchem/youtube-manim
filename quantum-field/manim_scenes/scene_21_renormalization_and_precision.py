"""Scene 33 — taming infinity. An electron line wrapped in a photon loop:
the field's correction to the electron's own mass and charge. The loop
integral writes itself, and a live bar of the correction climbs without
limit as the momentum cutoff Λ rises, until a red ∞ caps it. Beside it, the
measured electron mass is a calm finite green chip. Four scientists line
up: Feynman, Schwinger, Tomonaga, Dyson. Then m₀ = m_R + δm as bars: a red
divergent counterterm δm is absorbed into the bare mass, leaving the finite
measured mass. "Fix a few quantities by experiment → everything else is a
finite prediction", and the 1965 Nobel chip. Finally Wilson's water: smooth
blue streamlines in a pipe; a lens zooms in to seeded jostling molecules;
"effective field theory" names the idea of describing each scale without
every short-distance detail.

Scene 34 — the most precise prediction. "Interaction strength depends on
the energy scale." α = e²/4πε₀ħc is computed to 1/137.036 at low energy;
a bare charge sits inside a cloud of oriented virtual pairs that screen it,
and a live 1/α readout falls from 137 to the quoted ≈ 128 near the Z mass
as a probe pushes inside the cloud — electromagnetism strengthens at short
distance. Then the strong coupling α_s(Q), computed at one loop with five
flavours (α_s(M_Z) ≈ 0.118), falls along a log energy axis: asymptotic
freedom (1973, Gross, Wilczek, Politzer), with "nearly free up close" and
"confined in protons" chips. A 3D spinning electron with its magnetic
moment arrow; Dirac's g = 2. Schwinger's α/2π computed ≈ 0.00116. The 2023
value of g/2 types itself digit by digit, and "0.13 parts per trillion"
and "≈ 1 part in a trillion" close the scene, with the caveat that α must
be measured independently.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene21RenormalizationAndPrecision(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "21")
