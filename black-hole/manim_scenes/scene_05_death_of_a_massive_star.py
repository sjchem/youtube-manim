"""Original sequence 09 — a star's balancing act. A large limb-darkened star breathes
gently. Blue arrows of gravity press inward on its surface while coral
pressure arrows push outward from inside; they settle into balance under a
"hydrostatic equilibrium" chip, and a second chip notes the Sun has balanced
for about 4.5 billion years. dP/dr = −GM(r)ρ(r)/r² appears with a computed
pressure profile (an n = 3 polytrope from the Lane–Emden equation) falling to
zero at the surface. In the core, four blue protons fuse into a gold helium
nucleus with a flash, again and again. A fuel gauge drains: no star has an
infinite supply.

Original sequence 10 — the iron catastrophe. A massive star's cross-section builds up
like an onion as the narration names each fuel: hydrogen, helium, carbon,
neon, oxygen, silicon, each a shell with its symbol, and finally a grey iron
core. Two chips give quoted burn times for a 25-solar-mass star: hydrogen for
millions of years, silicon for about a day. On the right a computed
liquid-drop binding-energy curve rises and peaks in the iron group: fusion
up to iron releases energy, beyond it costs energy (red). e⁻ + p → n + ν
appears while neutrinos stream out of the core. Then every shell plunges
inward in under a second, and the star detonates: a white flash and an
expanding shell of glowing debris — a supernova.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene05DeathOfAMassiveStar(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "05")
