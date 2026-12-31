"""Scene 16 — Two ways to reach the same destination. Across/up directions
are compared with distance/heading before sine and cosine name the shadows.
One polar-form equation concludes the experiment; no worked trig derivation.
"""
from manim_scenes.lesson_flow import *
Po=pm.POLAR
CENTER=np.array([-5.7,-2.55,0.]);UNIT=2.;PANEL_X=3.7


class Scene16PolarForm(Scene):
    def construct(self):play_scene(self)


def make_plane():
    return ComplexPlane(CENTER,UNIT,(-.55,2.6),(-.5,2.45),ticks=(2,),i_ticks=(1,))


def play_scene(scene):
    t,_=start(scene,'16','One destination, two instructions')
    plane=make_plane();z=Po.z
    point=plane.dot(z,cfg.ZVEC,.12)
    panel=words_panel('How would you\nreach this point?',cfg.ZVEC,at=(PANEL_X,.7,0))
    scene.play(FadeIn(plane.group),FadeIn(point),FadeIn(panel),run_time=1)

    beat(scene,t,1)
    legs=plane.legs(z)
    panel=replace_panel(scene,panel,words_panel('Across 1\nup √3',at=(PANEL_X,.7,0)))
    scene.play(Create(legs[0]),run_time=1);scene.play(Create(legs[1]),run_time=1)

    beat(scene,t,2)
    arrow=plane.arrow(z,cfg.ZVEC)
    arc=static_arc(plane,0,cmath.phase(z),.7,cfg.ANGLE)
    panel=replace_panel(scene,panel,words_panel('Distance 2\nheading 60°',cfg.ZVEC,at=(PANEL_X,.7,0)))
    scene.add(arrow);scene.play(arrow.grow_in(),Create(arc),run_time=1.5)

    beat(scene,t,3)
    panel=replace_panel(scene,panel,words_panel('cosine: across\nsine: up',cfg.MUTED,at=(PANEL_X,1.3,0)))
    cos_tag=eq(r'r\cos\theta',cfg.FONT['body'],cfg.REAL).next_to(legs[0],DOWN,buff=.25)
    sin_tag=eq(r'r\sin\theta',cfg.FONT['body'],cfg.IMAG).next_to(legs[1],RIGHT,buff=.2)
    scene.play(FadeIn(cos_tag),run_time=.8);scene.play(FadeIn(sin_tag),run_time=.8)

    beat(scene,t,4)
    panel=replace_panel(scene,panel,math_panel(r'z=r(\cos\theta+i\sin\theta)',at=(PANEL_X,1.3,0),width=6.4))
    meaning=words_panel('r: distance\nθ: heading',cfg.ZVEC,size=cfg.FONT['small'],at=(PANEL_X,-.5,0))
    scene.play(FadeIn(meaning),run_time=.8)
    freeze(arrow);finish(scene,t,fill=lambda s:[Indicate(legs,color=cfg.ZVEC,scale_factor=1.02)])
