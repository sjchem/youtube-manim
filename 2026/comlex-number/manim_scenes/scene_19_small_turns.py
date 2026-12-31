"""Scene 19 — A numerical experiment in making turns smaller. Only the
current walk and its step count are shown; the target circle stays visible.
No limit calculation is required. Euler's notation arrives after the picture.
"""
from manim_scenes.lesson_flow import *
EL=pm.EULER_LIMIT
CENTER=np.array([-3.,-.95,0.]);UNIT=1.55;PANEL_X=4.25


class Scene19SmallTurns(Scene):
    def construct(self):play_scene(self)


def make_plane():
    return ComplexPlane(CENTER,UNIT,(-2.75,1.5),(-1.3,1.95),ticks=(1,),i_ticks=(1,))


def walk(plane,n,color=cfg.ZVEC):
    pts=[plane.p(z) for z in EL.path(n)]
    line=VMobject(stroke_color=color,stroke_width=5 if n<=16 else 4).set_points_as_corners(pts)
    dots=VGroup(*[Dot(p,radius=.055,color=color) for p in pts[1:]]) if n<=16 else VGroup()
    return VGroup(line,dots)


def play_scene(scene):
    t,_=start(scene,'19','Can tiny turns draw a circle?')
    plane=make_plane();circle=DashedVMobject(plane.circle(1,cfg.UNIT,3,.5),num_dashes=60)
    panel=words_panel('Can tiny turns\ndraw a circle?',cfg.ZVEC,at=(PANEL_X,.8,0))
    scene.play(FadeIn(plane.group),Create(circle),FadeIn(panel),run_time=1)

    beat(scene,t,1)
    base=plane.arrow(1,cfg.ZVEC);stepped=plane.arrow(EL.factor(EL.steps[1]),cfg.OUT)
    nudge=Line(plane.p(1),plane.p(EL.factor(EL.steps[1])),stroke_color=cfg.IMAG,stroke_width=6)
    panel=replace_panel(scene,panel,words_panel('A tiny turn.\nA tiny stretch.',cfg.IMAG,at=(PANEL_X,.8,0)))
    scene.add(base,stepped);scene.play(base.grow_in(),run_time=.6);scene.play(Create(nudge),stepped.grow_in(),run_time=1)

    beat(scene,t,2)
    freeze(base,stepped);scene.play(FadeOut(VGroup(base,stepped,nudge)),run_time=.5)
    current=walk(plane,EL.steps[0])
    panel=replace_panel(scene,panel,words_panel('4 large steps:\ntoo far outside',cfg.RED,at=(PANEL_X,.8,0)))
    scene.play(Create(current[0]),FadeIn(current[1]),run_time=2)

    beat(scene,t,3)
    for n in EL.steps[1:]:
        panel=replace_panel(scene,panel,words_panel(f'{n} smaller steps',cfg.ZVEC,at=(PANEL_X,1.4,0)))
        following=walk(plane,n)
        scene.play(FadeOut(current),run_time=.4)
        scene.play(Create(following[0]),FadeIn(following[1]),run_time=1.8)
        current=following
    near=words_panel(f'length ≈ {fx(EL.end_mod(EL.steps[-1]),2)}',cfg.MUTED,size=cfg.FONT['small'],at=(PANEL_X,-.2,0))
    scene.play(FadeIn(near),run_time=.7)

    beat(scene,t,4)
    scene.play(FadeOut(VGroup(current,near)),run_time=.5)
    half=Arc(radius=UNIT,start_angle=0,angle=EL.angle,arc_center=plane.p(0),stroke_color=cfg.OUT,stroke_width=6)
    target=plane.dot(-1,cfg.OUT,.12)
    m1=eq('-1',cfg.FONT['body'],cfg.OUT).next_to(plane.p(-1),DOWN,buff=.25)
    panel=replace_panel(scene,panel,words_panel('The path approaches\na half circle',cfg.OUT,at=(PANEL_X,1.4,0)))
    scene.play(Create(half),FadeIn(target),FadeIn(m1),run_time=1.5)
    e_name=math_panel(rf'e\approx{fx(pm.E,3)}',cfg.MUTED,size=cfg.FONT['body'],at=(PANEL_X,-.3,0))
    scene.play(FadeIn(e_name),run_time=.7)

    beat(scene,t,5)
    clear(scene)
    theta=ValueTracker(0);runner=plane.arrow(lambda:cmath.exp(1j*theta.get_value()),cfg.ZVEC)
    panel=VGroup(words_panel('A compact name\nfor a turn',cfg.ZVEC,at=(PANEL_X,1.8,0)),math_panel(r'e^{i\theta}',cfg.ZVEC,size=cfg.FONT['hero'],at=(PANEL_X,-.1,0)))
    scene.play(FadeIn(plane.group),Create(circle),FadeIn(panel),run_time=.9);scene.add(runner)
    scene.play(runner.grow_in(),run_time=.6);scene.play(theta.animate.set_value(PI),run_time=2.5)

    beat(scene,t,6)
    panel=replace_panel(scene,panel,VGroup(words_panel('Euler’s formula',cfg.RESULT,at=(PANEL_X,2,0)),math_panel(r'e^{i\theta}=\cos\theta+i\sin\theta',at=(PANEL_X,.5,0)),words_panel('visual intuition\nproof in another lesson',cfg.MUTED,size=cfg.FONT['small'],at=(PANEL_X,-1.5,0))))
    finish(scene,t,fill=lambda s:[theta.animate(rate_func=linear).set_value(2*PI)])
