"""Original sequence 16 — clocks near a black hole. Two identical cyan clocks tick in step.
Then a lensed black hole sits inside the left margin, with the comparison
shifted right for clearance: a rocket hovers close to it with
its engine blazing, another floats far away; above each, a clock — purple
near the hole, cyan far away — and the near one visibly runs slow (rate
computed for r = 1.25 r_s). dτ = dt √(1 − r_s/r) is written with τ purple and
t cyan. A computed bar chart of hovering clock rates rises bar by bar for
10, 3, 2, 1.1, 1.01 and 1.0001 Schwarzschild radii (94.9 % down to 1.0 %).
At 1.0001 r_s, live counters show 1 second on the near clock against 100 on
the far one while the far hand whirls. Same clocks, same physics, different
amounts of time.

Original sequence 17 — the astronaut who never arrives. A computed curve of the thrust
needed to hover (log scale) climbs without limit toward the horizon's red
dashed asymptote: no ship can hover on it. An astronaut falls toward a lensed
black hole, sending a gold flash at regular ticks of their own clock. Along
the bottom, a "seen far away" timeline receives the flashes at the computed
arrival times of radial free fall from rest at infinity: ever wider apart,
shifting from gold to coral to deep red and fading with the computed
redshift, while the astronaut dims. Two clocks follow: the astronaut's own
(purple) ticks steadily; the far view of it (cyan) slows toward a standstill.
"Both are right." Then GPS: a satellite circles a 3D Earth, with the orbit
split into depth-sorted arcs in front of and behind the planet; computed chips
show +46 μs/day from weaker gravity, −7 μs/day from speed, and the ≈ 12 km
per day position error if uncorrected. Black holes take it to the extreme.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene09ClocksAndFallingObservers(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "09")
