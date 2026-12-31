"""Scene 02 — The Moon is always falling. Public-audience edition.

Six narration-led visual beats; projected 3D geometry with fixed readable
captions, smooth reveals, and a reserved lower caption band. Full choreography
is in manim_scenes.public_visuals.VISUAL_DESCRIPTIONS['02'].
"""
from manim import Scene
from manim_scenes.public_visuals import play_public

class Scene02NewtonsGravity(Scene):
    def construct(self):
        play_scene(self)

def play_scene(scene):
    play_public(scene, '02')
