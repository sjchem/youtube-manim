"""Scene 03 — a number at every point. A 3D wireframe room turns slowly: a
blue window on the left wall, an orange heater on the right. Three
thermometer readings pin themselves to the floor (18, 22 and 26 °C, from the
model's room map). The floor then rises into a temperature landscape — a
scalar field drawn as height, cold blue to warm orange — while
T = T(x, y, z, t) writes itself. "Scalar field: one number per point" is
boxed. Then a landscape of live wind arrows swirls (a vector field) beside
v = v(x, y, z, t). Two chips name what each field describes (molecules,
air) and a purple question asks whether a field needs anything underneath.

Scene 04 — Faraday's lines of force. A bar magnet (N red, S blue) tugs a
steel paper clip across a gap: no contact. A red dashed "instant action at
a distance?" spans the gap. Faraday's portrait arrives with a "lines of
force" chip. Then 560 seeded iron filings, scattered at random angles, swing
into alignment with the computed field of the magnet, and teal field lines
trace themselves through them. Finally a charge sets up a gold field that
spreads outward, a test charge sits in it, and the force on it is read off
the local arrow: E = F / q, boxed, with "local" in green.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene02MapsToFields(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "02")
