"""Scene 26 — sampling the vacuum. Two earlier probes (hydrogen levels and
Casimir plates) shrink to icons: the vacuum seen through matter. Konstanz,
2015. An electro-optic sampling setup builds: a short gold probe pulse
travels into a pale crystal, the local electric field tilts its
polarization arrow by a hair, and a detector records the tilt. Repeated
shots build a histogram; a second, narrower grey outline shows the spread
expected without the vacuum contribution, so the measured spread is visibly
wider ("extra spread: vacuum field fluctuations"; widths are schematic).
Then a popping-pairs picture is framed red as a cartoon, replaced by a
boxed statement: virtual particles are internal pieces of calculations, and
the deeper story is fields, states and correlations.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene14SamplingTheVacuum(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "14")
