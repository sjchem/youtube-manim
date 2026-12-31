"""Original sequence 23 — bending light, ringing spacetime. A black disc of radius r_s
with its purple horizon and a dashed gold photon sphere at 1.5 r_s. Exact
Schwarzschild light rays (u'' + u = 3u²/2) arrive from the left one after
another: wide ones bend and leave, rays inside the critical impact parameter
(3√3/2) r_s spiral into the horizon. A photon circles on the photon sphere;
two rays launched just above and below the critical value wind round and
then split — one escapes, one falls: the orbit is unstable. Then a LIGO chip
(14 September 2015): two black holes spiral together over a wireframe sheet,
radiating a computed quadrupole wave pattern, and merge (≈ 3 Suns of energy
carried away). A gold chirp waveform (leading-order inspiral) is drawn across
the bottom, lasting ≈ 0.2 s.

Original sequence 24 — the first pictures. A turning wireframe Earth with eight glowing
radio dishes linked by golden baselines: one Earth-sized telescope (chip:
10 April 2019). A model of M87* seen nearly face-on — a bright lensed ring
around a dark shadow, labelled "model, not the EHT image" — with chips for
55 million light-years and 6.5 billion Suns. A second model for Sagittarius A*
(12 May 2022, 27,000 light-years). Then one large model ring: a purple dashed
circle marks the horizon deep inside the shadow, whose edge sits at the
computed critical impact parameter, ≈ 2.6 times wider. A green check: it
matches general relativity. Finally a purple ψ rises: quantum mechanics.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene13LightWavesAndFirstImages(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "13")
