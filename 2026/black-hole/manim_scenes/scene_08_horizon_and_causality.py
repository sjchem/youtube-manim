"""Original sequence 14 — the Schwarzschild metric. A purple dashed horizon circle with a
question mark: what makes this radius special? The Schwarzschild metric is
written large; a clock (time term, cyan), a ruler pointing inward (radial
term, blue) and an angle arc (angular term, muted) light up above the three
terms in turn. The full metric clears before a compact two-item legend and a computed plot of the two factors (1 − r_s/r) and
(1 − r_s/r)⁻¹ against r/r_s: far out both settle on 1 (green dashed line,
flat spacetime); at r = r_s one drops to zero (purple) and the other shoots
up (red arrow). Then a turning wireframe globe: longitude lines crowd at the
North Pole, yet a glowing walker crosses the pole smoothly — a coordinate
artefact. Chips name the better coordinates (Eddington–Finkelstein,
Kruskal–Szekeres) and the horizon is re-labelled: not a surface, not a wall of
matter — a causal boundary.

Original sequence 15 — light cones tip over. A 3D spacetime diagram in ingoing
Eddington–Finkelstein coordinates: radius runs left toward the hole, time
runs up, and a translucent purple wall stands at r = r_s. A computed
worldline of free fall from rest at infinity (white) descends smoothly through
the wall. Exact future light cones sit along it: far out the cone is upright,
with gold in- and outward edges; nearer the hole the cones lean inward; at the
horizon the outward edge stands vertical, and an outgoing ray launched there
(gold) hovers on the wall forever; inside, the whole cone points inward and a
ray aimed outward still falls to r = 0. A ray launched outside escapes. A
green chip notes that every falling observer still measures light at c. The
camera swings round the cones, and a purple chip closes: escaping would be
like travelling into your own past. A screen-vertical time-direction arrow
stays clear of the separate clock at the right during the closing camera drift.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene08HorizonAndCausality(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "08")
