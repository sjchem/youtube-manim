"""Scene 08 — Two clocks on a mountain. Public-audience edition.

Six narration-led visual beats; projected 3D geometry with fixed readable
captions, smooth reveals, and a reserved lower caption band. Full choreography
is in manim_scenes.public_visuals.VISUAL_DESCRIPTIONS['08'].
"""
from manim import Scene
from manim_scenes.public_visuals import play_public

class Scene08CurvatureFromInside(Scene):
    def construct(self):
        play_scene(self)

def play_scene(scene):
    play_public(scene, '08')
