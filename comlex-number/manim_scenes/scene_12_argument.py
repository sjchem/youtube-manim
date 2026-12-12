"""Scene 12 — Direction before trigonometry. A compass-like sweep names
the angle; students then choose between two opposite rays. The calculator
ratio arrives only after the direction is visible. Zero has no direction.
"""
from manim_scenes.lesson_flow import *
M=pm.MODARG
CENTER=np.array([-2.9,-.3,0.]);UNIT=.62;PANEL_X=4.3


class Scene12Argument(Scene):
    def construct(self):play_scene(self)


def make_plane():
    return ComplexPlane(CENTER,UNIT,(-5.7,5.7),(-5.5,5),ticks=(-5,),i_ticks=(-5,))


def play_scene(scene):
    t,_=start(scene,'12','Which way is the arrow pointing?')
    plane=make_plane();angle=ValueTracker(.001)
    arrow=plane.arrow(lambda:cmath.rect(abs(M.z),angle.get_value()),cfg.ZVEC)
    arc=angle_arc(plane,0,angle.get_value,1,cfg.ANGLE)
    panel=words_panel('Direction is an angle',cfg.ANGLE,at=(PANEL_X,.7,0))
    scene.play(FadeIn(plane.group),run_time=.8);scene.add(arrow,arc)
    scene.play(arrow.grow_in(),FadeIn(panel),run_time=.8)
    scene.play(angle.animate.set_value(cmath.phase(M.z)),run_time=2)

    beat(scene,t,1)
    panel=replace_panel(scene,panel,math_panel(rf'\theta\approx{deg_tex(M.arg,2)}',at=(PANEL_X,1.3,0)))
    ratio=math_panel(r'\tan\theta=4/3',cfg.MUTED,size=cfg.FONT['body'],at=(PANEL_X,-.2,0))
    label=eq(ctex(M.z),cfg.FONT['body'],cfg.ZVEC).next_to(plane.p(M.z),UP,buff=.2)
    scene.play(FadeIn(label),FadeIn(ratio),run_time=.8)

    beat(scene,t,2)
    freeze(arrow,arc)
    scene.play(FadeOut(VGroup(arrow,arc,label,ratio)),run_time=.5)
    target=plane.arrow(M.trap,cfg.ZVEC)
    label=eq(ctex(M.trap),cfg.FONT['body'],cfg.ZVEC).next_to(plane.p(M.trap),DOWN,buff=.18)
    scene.add(target);scene.play(target.grow_in(),FadeIn(label),run_time=1)
    panel=replace_panel(scene,panel,words_panel('Same ratio.\nSame direction?',cfg.ANGLE,at=(PANEL_X,.7,0)))
    ray=DashedLine(plane.p(0),plane.p(cmath.rect(5.2,cmath.phase(M.z))),stroke_color=cfg.RED,stroke_width=5,dash_length=.13)
    scene.play(Create(ray),run_time=1)
    countdown(scene,[PANEL_X,-1.8,0],3)

    beat(scene,t,3)
    panel=replace_panel(scene,panel,words_panel('Opposite directions!',cfg.RED,at=(PANEL_X,.7,0)))
    scene.play(Indicate(ray,color=cfg.RED),Indicate(target,color=cfg.ZVEC),run_time=1.5)

    beat(scene,t,4)
    scene.play(FadeOut(ray),run_time=.4)
    true_arc=static_arc(plane,0,np.radians(M.trap_arg),1.25,cfg.ANGLE)
    panel=replace_panel(scene,panel,math_panel(rf'{deg_tex(M.trap_arg,2)}',at=(PANEL_X,1.1,0)))
    direction=words_panel('clockwise from the right\nsketch the point first',cfg.MUTED,size=cfg.FONT['small'],at=(PANEL_X,-.4,0))
    scene.play(Create(true_arc),FadeIn(direction),run_time=1.5)

    beat(scene,t,5)
    freeze(target);clear(scene)
    scene.play(FadeIn(plane.group),run_time=.6)
    zero=plane.dot(0,cfg.RED,.13)
    panel=words_panel('Zero has no direction',cfg.RED,at=(PANEL_X,.7,0))
    scene.play(FadeIn(zero),FadeIn(panel),run_time=.8)
    finish(scene,t,fill=lambda s:[Indicate(zero,color=cfg.RED,scale_factor=1.25)])
