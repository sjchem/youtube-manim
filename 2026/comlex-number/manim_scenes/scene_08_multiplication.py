"""Scene 08 — Predict, calculate, then watch the arrow turn and stretch.
The four-term grid occupies its own screen. It leaves before the geometric
reveal, so expansion and diagram never compete for attention.
"""
from manim_scenes.lesson_flow import *
P=pm.PRODUCT
CENTER=np.array([-4.4,-1.6,0.])
UNIT=1.05


class Scene08Multiplication(Scene):
    def construct(self):play_scene(self)


def make_plane():
    return ComplexPlane(CENTER,UNIT,(-1.6,3.8),(-1.2,3.8),ticks=(),i_ticks=())


def multiplication_value(progress):
    return P.z*cmath.rect(abs(P.w)**progress,cmath.phase(P.w)*progress)


def part_color(v):return cfg.IMAG if complex(v).imag else cfg.REAL


def play_scene(scene):
    t,_=start(scene,'08','Where will multiplication take us?')
    plane=make_plane();z=plane.arrow(P.z,cfg.ZVEC)
    tag=eq(ctex(P.z),cfg.FONT['body'],cfg.ZVEC).next_to(plane.p(P.z),UP,buff=.2)
    panel=VGroup(math_panel(rf'\times({ctex(P.w)})',cfg.WVEC,at=(PANEL_X,1.5,0)),words_panel('Where will it land?',at=(PANEL_X,-.2,0)))
    scene.play(FadeIn(plane.group),run_time=.8);scene.add(z)
    scene.play(z.grow_in(),FadeIn(tag),FadeIn(panel),run_time=1)
    countdown(scene,[PANEL_X,-2,0],3)

    beat(scene,t,1);clear(scene)
    product=eq(rf'({ctex(P.z)})({ctex(P.w)})',cfg.FONT['section']).move_to([0,2.95,0])
    cells,texts=VGroup(),VGroup();size=1.55
    for k,label in enumerate([ctex(P.terms[0]),ctex(P.terms[1]),ctex(P.terms[2]),r'i^2']):
        r,c=divmod(k,2);pos=np.array([-.8+c*size,.5-r*size,0])
        cell=Square(side_length=size,stroke_color=cfg.MUTED,stroke_width=2,fill_color=cfg.PANEL,fill_opacity=.7).move_to(pos)
        cells.add(cell);texts.add(eq(label,cfg.FONT['section'],cfg.RED if k==3 else part_color(P.terms[k])).move_to(pos))
    labels=VGroup(eq('2',40,cfg.ZVEC).next_to(cells[0],LEFT,buff=.3),eq('i',40,cfg.ZVEC).next_to(cells[2],LEFT,buff=.3),eq('1',40,cfg.WVEC).next_to(cells[0],UP,buff=.2),eq('i',40,cfg.WVEC).next_to(cells[1],UP,buff=.2))
    scene.play(FadeIn(product),Create(cells),FadeIn(labels),run_time=1)
    for text in texts:scene.play(FadeIn(text),run_time=.6)

    beat(scene,t,2)
    scene.play(Transform(texts[3],eq('-1',cfg.FONT['section'],cfg.REAL).move_to(cells[3])),run_time=1)
    result=eq(rf'2+2i+i-1={ctex(P.value)}',cfg.FONT['section'],cfg.RESULT).move_to([0,-2.8,0])
    scene.play(FadeIn(result),run_time=1)

    beat(scene,t,3);clear(scene)
    z=plane.arrow(P.z,cfg.MUTED);turn=ValueTracker(0)
    moving=plane.arrow(lambda:multiplication_value(turn.get_value()),cfg.OUT)
    panel=VGroup(words_panel('A turn and a stretch',cfg.OUT,at=(PANEL_X,1.8,0)),math_panel(ctex(P.value),at=(PANEL_X,.2,0)))
    scene.play(FadeIn(plane.group),run_time=.7);scene.add(z,moving)
    scene.play(z.grow_in(),moving.grow_in(),run_time=.8)
    scene.play(turn.animate.set_value(1),run_time=3)
    scene.play(FadeIn(panel),run_time=.8)
    out_tag=eq(ctex(P.value),cfg.FONT['label'],cfg.OUT).next_to(plane.p(P.value),UP,buff=.2)
    scene.play(FadeIn(out_tag),run_time=.7)

    beat(scene,t,4)
    panel=replace_panel(scene,panel,words_panel('Why does it turn?',cfg.ANGLE))
    sweep=static_arc(plane,cmath.phase(P.z),cmath.phase(P.value),1.25,cfg.ANGLE)
    scene.play(Create(sweep),run_time=1.2)
    freeze(z,moving);finish(scene,t,fill=lambda s:[Indicate(sweep,color=cfg.ANGLE,scale_factor=1.02)])
