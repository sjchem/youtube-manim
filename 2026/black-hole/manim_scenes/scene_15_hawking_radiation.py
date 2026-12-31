"""Original sequence 26 — the temperature of a black hole. Stephen Hawking's portrait
(1974) beside the lensed black hole, which now sheds a faint stream of purple
quanta outward from its shadow. T_H = ħc³/8πGMk_B is boxed in gold; its four
constants light up in turn — G (gravity, cyan), ħ (quantum mechanics,
purple), c (relativity, gold), k_B (thermodynamics, coral). A computed curve
T ∝ 1/M: heavy black holes cold, light ones hot. A logarithmic temperature
axis from 10⁻¹⁸ to 10¹² K receives computed markers for M87*, Sagittarius A*,
one Sun, the Earth and a 10¹² kg black hole (≈ 62 nK for one Sun, ≈ 10⁻¹⁴ K
for Sgr A*, over 10¹¹ K for the small one). The cosmic microwave background
drops in as a line at 2.7 K: everything left of it is colder than the sky, so
stellar black holes absorb more than they radiate — and keep growing.

Original sequence 27 — where the radiation comes from. The popular picture first: a dark
disc with a purple horizon, and pairs of glowing dots popping up beside it —
one partner falls in, the other flies away. An orange "cartoon" stamp marks
it as a heuristic. Then the real story on a computed Eddington–Finkelstein
diagram (radius across, time up): outgoing light rays launched ever closer to
the horizon (each 0.32 times closer) hug the purple horizon line and peel away
one after another at evenly spaced later times — traced back, late outgoing
waves are squeezed exponentially against the horizon. Two panels contrast
"past: vacuum" (a calm purple wave) with "far future: a flow of particles".
A computed Planck spectrum appears with its greybody-filtered version
(dashed purple, schematic), with a separate legend above the curves. Finally the horizon ring with arrows pointing only
inward: nothing escapes from inside.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene15HawkingRadiation(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "15")
