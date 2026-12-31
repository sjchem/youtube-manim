"""Scene 10 — Division as undoing a turn and a stretch. A moving arrow
reverses multiplication by 1+i, then multiplying back verifies the result.
The conjugate method is a two-step confirmation on a separate screen.
"""
from manim_scenes.lesson_flow import *
D=pm.DIVISION
CENTER=np.array([-4.1,-.8,0.]);UNIT=1.0


class Scene10Division(Scene):
    def construct(self):play_scene(self)


def make_plane():
    return ComplexPlane(CENTER,UNIT,(-2,3.8),(-2.2,3.2),ticks=(),i_ticks=())


def division_value(progress):
    return D.top/cmath.rect(abs(D.bottom)**progress,cmath.phase(D.bottom)*progress)


def play_scene(scene):
    t,_=start(scene,'10','Division is the undo button')
    plane=make_plane();progress=ValueTracker(0)
    value=lambda:division_value(progress.get_value())
    arrow=plane.arrow(value,cfg.ZVEC)
    ghost=plane.arrow(D.top,cfg.MUTED)
    panel=words_panel('Division\nundoes multiplication',cfg.ZVEC)
    scene.play(FadeIn(plane.group),run_time=.8);scene.add(arrow)
    input_tag=eq(ctex(D.top),cfg.FONT['label'],cfg.ZVEC).next_to(plane.p(D.top),UP,buff=.2)
    factor=math_panel(r'\div(1+i)',cfg.WVEC,at=(PANEL_X,2.1,0))
    scene.play(arrow.grow_in(),FadeIn(panel),FadeIn(input_tag),FadeIn(factor),run_time=1)

    beat(scene,t,1)
    panel=replace_panel(scene,panel,words_panel('Predict the undo:\nwhich way will it turn?',cfg.ANGLE))
    countdown(scene,[PANEL_X,-1.8,0],3)

    beat(scene,t,2)
    panel=replace_panel(scene,panel,words_panel('Turn back 45°\nshrink by √2',cfg.OUT))
    scene.add(ghost);scene.bring_to_front(arrow);scene.play(ghost.grow_in(),run_time=.6)
    scene.play(progress.animate.set_value(1),run_time=3)
    ans=math_panel(ctex(D.quotient,1),at=(PANEL_X,-1.45,0))
    scene.play(FadeIn(ans),run_time=.8)

    beat(scene,t,3)
    panel=replace_panel(scene,panel,words_panel('Multiply back:\ndo we return?',cfg.ZVEC))
    scene.play(FadeOut(ans),run_time=.35)
    scene.play(progress.animate.set_value(0),run_time=2.5)
    check=math_panel(rf'({ctex(D.bottom)})({ctex(D.quotient,1)})={ctex(D.top)}',size=cfg.FONT['body'],at=(PANEL_X,-1.4,0))
    scene.play(FadeIn(check),run_time=.8)

    beat(scene,t,4);clear(scene)
    helper=eq(rf'\frac{{{ctex(D.top)}}}{{{ctex(D.bottom)}}}\cdot\frac{{{ctex(D.helper)}}}{{{ctex(D.helper)}}}',cfg.FONT['section']).move_to([0,.5,0])
    title=txt('same factor above and below: value unchanged',cfg.FONT['small'],cfg.MUTED).move_to([0,-1.5,0])
    scene.play(FadeIn(helper),FadeIn(title),run_time=1)

    beat(scene,t,5)
    clear(scene)
    bottom=eq(rf'({ctex(D.bottom)})({ctex(D.helper)})={fx(D.new_bottom)}',cfg.FONT['section'],cfg.WVEC).move_to([0,1.8,0])
    answer=boxed(eq(rf'\frac{{{ctex(D.new_top)}}}{{{fx(D.new_bottom)}}}={ctex(D.quotient,1)}',cfg.FONT['section'],cfg.RESULT)).move_to([0,-.2,0])
    scene.play(FadeIn(bottom),run_time=.8)
    scene.play(FadeIn(answer),run_time=.8)

    beat(scene,t,6)
    clear(scene)
    plane=make_plane();progress.set_value(1)
    arrow=plane.arrow(value,cfg.OUT)
    panel=words_panel('Undo the turn.\nUndo the stretch.',cfg.OUT)
    guard=words_panel('divisor ≠ 0',cfg.MUTED,size=cfg.FONT['small'],at=(PANEL_X,-1.4,0))
    scene.play(FadeIn(plane.group),FadeIn(panel),FadeIn(guard),run_time=.8);scene.add(arrow)
    scene.play(arrow.grow_in(),run_time=.7)
    finish(scene,t,fill=lambda s:[progress.animate(rate_func=there_and_back).set_value(0)])
