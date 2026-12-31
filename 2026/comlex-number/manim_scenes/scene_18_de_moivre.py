"""Scene 18 — Powers as repeated actions. Predict a return around a circle,
then compare an outward spiral. One numeric result replaces the symbolic
trigonometric theorem. A final six-step challenge uses length and direction.
"""
from manim_scenes.lesson_flow import *
Dm=pm.DEMOIVRE
PANEL_X=4.2
U_CENTER=np.array([-3.7,-.45,0.]);U_UNIT=2.35
S_CENTER=np.array([-3.3,1.2,0.]);S_UNIT=.56


class Scene18DeMoivre(Scene):
    def construct(self):play_scene(self)


def unit_plane():
    return ComplexPlane(U_CENTER,U_UNIT,(-1.4,1.4),(-1.35,1.35),ticks=(1,),i_ticks=())


def spiral_plane():
    return ComplexPlane(S_CENTER,S_UNIT,(-5,2.6),(-8.6,2.6),ticks=(),i_ticks=())


def play_scene(scene):
    t,_=start(scene,'18','Powers repeat an action')
    plane=unit_plane();ring=plane.circle(1,cfg.UNIT,3,.6)
    panel=words_panel('Keep doing\nthe same turn',cfg.ZVEC,at=(PANEL_X,.7,0))
    scene.play(FadeIn(plane.group),Create(ring),FadeIn(panel),run_time=1)

    beat(scene,t,1)
    panel=replace_panel(scene,panel,words_panel('30° each step\nWhen do we get home?',cfg.ANGLE,at=(PANEL_X,1.5,0)))
    n=ValueTracker(0);arrow=plane.arrow(lambda:cmath.rect(1,n.get_value()*Dm.step_deg*pm.DEG),cfg.ZVEC)
    count=readout('step',n.get_value,0,'',cfg.ZVEC,size=42).move_to([PANEL_X,-.5,0])
    scene.add(arrow);scene.play(arrow.grow_in(),FadeIn(count),run_time=.8)
    for k in range(1,Dm.steps_home+1):
        scene.play(n.animate.set_value(k),run_time=.55)
        scene.play(FadeIn(plane.dot(Dm.unit_power(k),cfg.ZVEC,.08)),run_time=.2)

    beat(scene,t,2)
    freeze(count)
    scene.play(FadeOut(count),run_time=.35)
    panel=replace_panel(scene,panel,VGroup(words_panel('12 steps: back to 1',cfg.OUT,at=(PANEL_X,1.6,0)),words_panel('Powers repeat the turn.\nLength 1 stays 1.',at=(PANEL_X,-.1,0)),words_panel('De Moivre’s idea',cfg.MUTED,size=cfg.FONT['small'],at=(PANEL_X,-1.7,0))))

    beat(scene,t,3);clear(scene)
    plane=spiral_plane();n=ValueTracker(0)
    spin=plane.arrow(lambda:Dm.base**n.get_value(),cfg.ZVEC)
    panel=words_panel('Each step:\nturn 45° and stretch √2',cfg.ZVEC,at=(PANEL_X,1.2,0))
    scene.play(FadeIn(plane.group),FadeIn(panel),run_time=.8);scene.add(spin)
    scene.play(spin.grow_in(),run_time=.6)
    path=VMobject(stroke_color=cfg.ZVEC,stroke_width=3,stroke_opacity=.5).set_points_as_corners([plane.p(Dm.base**s) for s in np.linspace(0,Dm.worked_n,150)])
    scene.play(Create(path),run_time=1.5)
    for k in range(1,Dm.worked_n+1):
        scene.play(n.animate.set_value(k),run_time=.65)
        scene.play(FadeIn(plane.dot(Dm.power(k),cfg.ZVEC,.08)),run_time=.2)

    beat(scene,t,4)
    panel=replace_panel(scene,panel,VGroup(words_panel('Six steps:\nlength 8, pointing down',cfg.OUT,at=(PANEL_X,1.4,0)),math_panel(rf'({ctex(Dm.base)})^{{{Dm.worked_n}}}={ctex(Dm.worked)}',at=(PANEL_X,-.5,0))))

    beat(scene,t,5);clear(scene)
    q=eq(r'(1+\sqrt3\,i)^6\;=\;?',cfg.FONT['hero']).move_to([0,1.3,0])
    hint=txt('Each step: double the length, turn 60°',cfg.FONT['body'],cfg.ZVEC).move_to([0,-.2,0])
    scene.play(FadeIn(q),FadeIn(hint),run_time=.9)
    countdown(scene,[0,-2,0],3)

    beat(scene,t,6)
    clear(scene)
    steps=VGroup(eq(r'2^6=64',cfg.FONT['section'],cfg.OUT),eq(r'6\times60^\circ=360^\circ',cfg.FONT['section'],cfg.ANGLE)).arrange(DOWN,buff=.6).move_to([-2.8,.7,0])
    full=turn_arrow([3.5,.7,0],1,0,2*PI*.97,cfg.ANGLE,7,tip=.3)
    answer=boxed(eq(r'(1+\sqrt3\,i)^6=64',cfg.FONT['section'],cfg.RESULT)).move_to([0,-1.9,0])
    scene.play(FadeIn(steps),Create(full),run_time=1.3);scene.play(FadeIn(answer),run_time=.8)
    finish(scene,t,fill=lambda s:[Indicate(answer,color=cfg.RESULT,scale_factor=1.02)])
