"""Scene 10 — a mass on a spring. On a 3D stage a polished mass swings on a
live coil spring from a wall, over a ruled floor. Its energy equation
appears with two live bars trading kinetic and potential energy. Then the
picture flattens into the potential: a parabola, with a classical energy
line gliding smoothly up and down ("any energy"). Quantum mechanics replaces
the line by a ladder of evenly spaced rungs, E_n = ħω(n + ½), rung by rung;
a brace measures one step, ħω = hf. The lowest rung lifts off the floor by
half a step — zero-point energy — and the oscillator eigenfunctions ψ0, ψ1,
ψ2 (computed) sit on their rungs, ψ0 spreading: never perfectly sharp. A
big purple ½ closes the scene.

Scene 11 — a field is many oscillators. A 3D chain of fourteen polished
masses joined by live coil springs. One end is nudged and a wave runs down
the chain: the motion is the exact superposition of the chain's computed
normal modes. The beads crowd together into a continuous glowing string,
φ(x, t), and then φ(r, t). A guitar string shows its first three standing
modes, each wobbling at its own frequency, and their sum makes a shape. The
Fourier expansion writes itself with chips for wavelength, momentum and
frequency; beside each mode a small purple energy ladder appears ("each
mode is an oscillator"), and "quantize every mode" is boxed. A red line
crosses a grid of springs: an analogy for the mathematics, not literal
springs in space.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene06OscillatorsToModes(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "06")
