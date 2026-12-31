"""Scene 17 — Two turns make one turn. Start with length 2, turn 30°,
then another 60°, then stretch by 3. The 6i result and the length/angle rule
arrive after the geometry. Reverse the second operation to explain division.
"""
from manim_scenes.lesson_flow import *
PP=pm.POLAR_PRODUCT
CENTER=np.array([-4.4,-1.85,0.]);UNIT=.68;PANEL_X=3.8


class Scene17AnglesAdd(Scene):
    def construct(self):play_scene(self)


def make_plane():
    return ComplexPlane(CENTER,UNIT,(-2.2,4.5),(-1.6,6.6),ticks=(),i_ticks=())


def turn_value(length, angle):
    return cmath.rect(length, angle*pm.DEG)


def play_scene(scene):
    t,_=start(scene,'17','Two turns make one turn')
    plane=make_plane();angle=ValueTracker(0);length=ValueTracker(PP.r1)
    arrow=plane.arrow(lambda:turn_value(length.get_value(),angle.get_value()),cfg.ZVEC)
    arc=angle_arc(plane,0,lambda:max(.001,angle.get_value()*pm.DEG),1,cfg.ANGLE)
    panel=words_panel('Start with length 2',cfg.ZVEC)
    scene.play(FadeIn(plane.group),FadeIn(panel),run_time=.9);scene.add(arrow,arc)
    scene.play(arrow.grow_in(),run_time=.8)

    beat(scene,t,1)
    panel=replace_panel(scene,panel,words_panel('First turn: 30°',cfg.ZVEC))
    scene.play(angle.animate.set_value(PP.alpha),run_time=2)

    beat(scene,t,2)
    ghost=plane.arrow(PP.z1,cfg.MUTED)
    scene.add(ghost);scene.bring_to_front(arrow);scene.play(ghost.grow_in(),run_time=.7)
    panel=replace_panel(scene,panel,words_panel('Another 60°\nWhere will it point?',cfg.ANGLE))
    countdown(scene,[PANEL_X,-1.8,0],3)
    scene.play(angle.animate.set_value(PP.angle),run_time=2)

    beat(scene,t,3)
    panel=replace_panel(scene,panel,words_panel('Now stretch by 3',cfg.WVEC))
    scene.play(length.animate.set_value(PP.r),run_time=2)
    end=eq(ctex(PP.value),cfg.FONT['body'],cfg.OUT).next_to(plane.p(PP.value),RIGHT,buff=.2)
    scene.play(FadeIn(end),run_time=.7)

    beat(scene,t,4)
    panel=replace_panel(scene,panel,VGroup(math_panel(rf'{fx(PP.r1)}\times{fx(PP.r2)}={fx(PP.r)}',at=(PANEL_X,1.8,0)),math_panel(rf'{deg_tex(PP.alpha)}+{deg_tex(PP.beta)}={deg_tex(PP.angle)}',cfg.ANGLE,at=(PANEL_X,.4,0)),words_panel('That is 6i',cfg.OUT,at=(PANEL_X,-1.1,0))))

    beat(scene,t,5)
    panel=replace_panel(scene,panel,words_panel('Lengths multiply.\nAngles add.',cfg.OUT))

    beat(scene,t,6)
    scene.play(FadeOut(end),run_time=.35)
    panel=replace_panel(scene,panel,words_panel('Division reverses it:\nshrink and turn back',cfg.ANGLE))
    scene.play(length.animate.set_value(PP.r1),angle.animate.set_value(PP.alpha),run_time=3)
    freeze(arrow,arc,ghost);finish(scene,t,fill=lambda s:[Indicate(panel,color=cfg.ANGLE,scale_factor=1.02)])
