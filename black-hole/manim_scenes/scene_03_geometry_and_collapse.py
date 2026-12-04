"""Original sequence 05 — gravity is geometry. A gold 1915 chip. Four flat wireframe
sheets stacked along a purple time arrow merge into a single sheet:
spacetime. A glowing Sun sinks into the sheet and it dips beneath it; a blue
Earth rolls around the dip on its orbit, trailing a cyan geodesic. The diagram
rises as it deepens and tilts to reveal its interior. The gold mass sits in the
lowest part of the well; the blue body follows its surface, with natural depth
ordering between the two spheres and a wireframe behind the visible markers.
Two chips
flag the picture honestly: it is only an analogy, and time is warped too. A
1919 eclipse diagram follows: the Moon covers the Sun, and starlight grazing
the Sun bends on its way to Earth, so the star is seen shifted outward along
the dashed line of sight (deflection exaggerated). Einstein's field equations
appear with the geometry side in cyan and the energy–momentum side in coral,
each under a labelled brace, and the sheet ripples gently at the end.

Original sequence 06 — squeezing a star. Two idealized spatial embedding diagrams side by side,
each the equatorial *space* slice of a star of the same mass: a gold
spherical cap inside the star (uniform density) joined smoothly to Flamm's
cyan paraboloid outside. A chip says "same mass". Green dashed rings mark the
region outside both stars, where the two geometries are identical. The right
star is squeezed live — its radius shrinks toward the Schwarzschild radius,
its glowing core shrinks and brightens, and its well plunges far deeper than
its twin's. At the critical size the star vanishes into a purple ring at
r = r_s: spacetime has grown a boundary. The pair slowly turns. The shrinking sequence is a compaction illustration,
not a dynamical stellar-collapse simulation. Gold core markers remain visible
over the wireframe. Both wells fit within the frame, with the "deeper" arrow
and label below the right-hand well.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene03GeometryAndCollapse(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "03")
