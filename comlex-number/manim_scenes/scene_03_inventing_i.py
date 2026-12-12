"""Scene 03 — Inventing i. One new rule, two solutions, then a short
historical puzzle. Opposite imaginary pieces cancel while the real pieces
combine into 4. No Cardano formula or cubic expansion is required. A final
square-root warning is shown as one worked line at a time.
"""
from manim_scenes.lesson_flow import *
B, R, L = pm.BOMBELLI, pm.ROOT_TRAP, pm.LADDER
RA, RB = int(np.sqrt(-R.a)), int(np.sqrt(-R.b))
G = int(B.guess.real)


class Scene03InventingI(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    t, _ = start(scene, '03', 'Inventing i')
    rule = boxed(eq(r'i^2=-1', cfg.FONT['hero'], cfg.IMAG)).move_to([0, .6, 0])
    scene.play(FadeIn(rule), run_time=1)
    beat(scene, t, 1)
    solutions = eq(r'x^2=-1\quad\Rightarrow\quad x=\pm i', cfg.FONT['section'], cfg.RESULT).move_to([0,-1.3,0])
    scene.play(FadeIn(solutions), run_time=1)

    beat(scene, t, 2)
    clear(scene)
    who = chip(f'Bombelli · {B.year}', cfg.ZVEC, cfg.FONT['small']).move_to([0,2.4,0])
    cubic = eq(rf'x^3={B.p}x+{B.q}', cfg.FONT['section']).move_to([0,1.1,0])
    puzzle = txt('Could imaginary pieces\nlead to a real answer?', cfg.FONT['body'], cfg.IMAG).move_to([0,-.8,0])
    scene.play(FadeIn(who), FadeIn(cubic), run_time=1)
    scene.play(FadeIn(puzzle), run_time=.8)

    beat(scene, t, 3)
    clear(scene, who)
    left = VGroup(eq(str(G),cfg.FONT['hero'],cfg.REAL),eq('+i',cfg.FONT['hero'],cfg.IMAG)).arrange(RIGHT,buff=.25).move_to([-2.7,.6,0])
    right = VGroup(eq(str(G),cfg.FONT['hero'],cfg.REAL),eq('-i',cfg.FONT['hero'],cfg.IMAG)).arrange(RIGHT,buff=.25).move_to([2.7,.6,0])
    paint(left,{0:cfg.REAL,1:cfg.IMAG});paint(right,{0:cfg.REAL,1:cfg.IMAG})
    cap = txt('opposite imaginary parts', cfg.FONT['small'], cfg.IMAG).move_to([0,-1.8,0])
    scene.play(FadeIn(left),FadeIn(right),run_time=1)
    scene.play(left[1].animate.shift(DOWN*1.1),right[1].animate.shift(DOWN*1.1),run_time=.7)
    scene.play(left[1].animate.move_to([-.8,-.5,0]),right[1].animate.move_to([.8,-.5,0]),FadeIn(cap),run_time=1.2)
    scene.play(FadeOut(left[1]),FadeOut(right[1]),run_time=.7)
    scene.play(left[0].animate.move_to([-1,.6,0]),right[0].animate.move_to([1,.6,0]),run_time=.8)
    answer = boxed(eq(rf'{G}+{G}={fx(B.answer)}',cfg.FONT['hero'],cfg.RESULT)).move_to([0,.6,0])
    scene.play(FadeOut(VGroup(left[0],right[0])),run_time=.35)
    scene.play(FadeIn(answer),run_time=.8)

    beat(scene,t,4)
    clear(scene)
    check = eq(rf'{fx(B.answer)}^3={fx(B.lhs)}={B.p}\cdot {fx(B.answer)}+{B.q}',cfg.FONT['section'],cfg.RESULT).move_to([0,.7,0])
    note = txt('“imaginary” is a name',cfg.FONT['body'],cfg.IMAG).move_to([0,-1.2,0])
    scene.play(FadeIn(check),run_time=1)
    scene.play(FadeIn(note),run_time=.8)

    beat(scene,t,5)
    clear(scene)
    question = eq(rf'\sqrt{{{R.a}}}\,\sqrt{{{R.b}}}\;=\;?',cfg.FONT['hero']).move_to([0,.6,0])
    scene.play(FadeIn(question),run_time=.8)
    countdown(scene,[0,-1.5,0],3)

    beat(scene,t,6)
    scene.play(FadeOut(question),run_time=.35)
    answer = boxed(eq(rf'{RA}i\cdot {RB}i={RA*RB}i^2={fx(R.right.real)}',cfg.FONT['section'],cfg.RESULT)).move_to([0,.6,0])
    habit=txt('write the i first',cfg.FONT['body'],cfg.ZVEC).move_to([0,-1.2,0])
    scene.play(FadeIn(answer),FadeIn(habit),run_time=1)
    finish(scene,t,fill=lambda s:[Indicate(answer,color=cfg.RESULT,scale_factor=1.02)])
