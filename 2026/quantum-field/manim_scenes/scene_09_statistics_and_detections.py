"""Scene 16 — fermions and bosons. Two columns open: fermions (blue, spin
½) and bosons (gold, integer spin), each filling with example tiles. Under
them the operator rules: [a, a†] = 1 and {b, b†} = 1, the minus and plus
signs glowing. Then (b†)² = 0 (checked numerically in the model): one
fermion drops into a quantum-state box, a second is refused and bounces off
with a red cross. Atomic shells fill 2, then 8, from the Pauli rule, under
chips for the periodic table, bonds and stable matter. Bosons do the
opposite: gold photons pile into one box without limit and pour out as a
laser beam. Finally the two signs, − and +, face each other: one sign, two
worlds.

Scene 17 — why particles look like dots. A detector screen clicks: a
single localized flash. Then the double slit: a source on the left, a
barrier with two slits, a screen on the right. Purple wavefronts spread
from the source and from both slits at once. Single blue dots land on the
screen one at a time; then hundreds of seeded detections, sampled from the
computed two-slit intensity, build bright and dark fringes, and the
intensity curve itself glows beside them. Three chips sum up: wave-like
evolution, discrete detections, and — new in quantum field theory —
creation and destruction of particles.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene09StatisticsAndDetections(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "09")
