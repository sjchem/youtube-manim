"""Scene 06 — The sliding plate. A film of the process liquid between a
hatched still plate below and a steel plate above; a green pull arrow
waits at the top plate. "Does the whole film start moving at once?" and a
countdown. Then, in slow motion (the real start-up takes about
``PLATE.diffusion_time`` = 0.04 s), the top plate's stripes slide and nine
gold velocity arrows grow from the exact start-up solution
``Plate.u_frac(η, νt/h²)``: only the top layer moves at first, and the
motion soaks downward while orange arrows show momentum diffusing down. The
profile settles to a straight line; a teal Δy and a gold Δu make a slope
triangle named "velocity gradient du/dy". Finally a green force F pulls the
plate, its top face lights up as the area A, and the boxed definition
τ = F/A (τ in orange) arrives.
"""

from manim_scenes.lesson_flow import *

PL = pm.PLATE
VIEW = PlateView([-1.0, 0.45, 0], 9.6, 3.4)
REACH = 4.2                    # screen length of the plate speed V
XF = 0.16


class Scene06Plate(Scene):
    def construct(self) -> None:
        play_scene(self)


def make_view() -> PlateView:
    return VIEW


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "06", "The sliding plate")
    tau = ValueTracker(0.0)            # dimensionless time ν t / h²
    slide, speed = Knob(0.0), Knob(0.0)
    holder = VMobject()
    scene.add(holder)
    drive(holder, slide, speed)

    # --- 0. two plates and a film ---------------------------------------------------------------------------------------------
    film = VIEW.film()
    bottom = VIEW.bottom()
    top = VIEW.top(slide)
    still = txt("still plate", cfg.FONT["small"], cfg.MUTED).next_to(bottom, DOWN, buff=0.2).align_to(bottom, LEFT)
    liquid = txt("liquid film", cfg.FONT["small"], cfg.MUTED).move_to(VIEW.p(0.78, 0.5))
    scene.play(FadeIn(bottom), FadeIn(film), FadeIn(top), run_time=1.2)
    scene.play(FadeIn(still), FadeIn(liquid), run_time=0.7)
    pull = VecArrow(top.get_right() + RIGHT * 0.15, top.get_right() + RIGHT * 1.6, cfg.BAL, width=0.12, live=False)
    pull_tag = txt("pull", cfg.FONT["small"], cfg.BAL).next_to(pull, UP, buff=0.15)
    play_in(scene, t, 1, FadeIn(pull, shift=RIGHT * 0.2), FadeIn(pull_tag), run_time=0.9)

    # --- 1. predict -----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    ask = txt("Does the whole film start moving at once?", cfg.FONT["body"], cfg.ANCHOR).move_to([-0.4, -2.95, 0])
    fit_width(ask, 11.0)
    scene.play(FadeIn(ask, shift=UP * 0.1), FadeOut(liquid), run_time=0.6)
    countdown(scene, [6.3, -2.95, 0], 3)

    # --- 2. slow motion: momentum soaks down ----------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    frac = lambda eta: PL.u_frac(eta, tau.get_value())          # noqa: E731
    arrows = VIEW.arrows(frac, REACH, XF, 9)
    curve = VIEW.curve(frac, REACH, XF)
    slow = chip(f"slow motion: the real start-up takes about {fx(PL.diffusion_time, 2)} s", cfg.MUTED,
                cfg.FONT["small"]).move_to([0.6, -2.95, 0])
    scene.play(FadeOut(ask), run_time=0.4)
    scene.add(arrows, curve)
    scene.play(FadeIn(slow), speed.to(holder, 1.6), tau.animate(rate_func=linear).set_value(0.004), run_time=1.0)
    top_only = txt("only the top layer moves", cfg.FONT["small"], cfg.VEL).move_to(VIEW.p(0.72, 0.82))
    scene.play(FadeIn(top_only), tau.animate(rate_func=linear).set_value(0.008), run_time=1.6)
    soak = VGroup(*[VecArrow(VIEW.p(x, 0.78), VIEW.p(x, 0.4), cfg.FLUX, width=0.1, tip_len=0.28, live=False)
                    for x in (0.55, 0.7, 0.85)])
    soak_tag = txt("momentum diffuses down", cfg.FONT["small"], cfg.FLUX).move_to(VIEW.p(0.7, 0.22))
    scene.play(FadeOut(top_only), FadeIn(soak, shift=DOWN * 0.2), FadeIn(soak_tag), run_time=0.8)
    scene.play(tau.animate(rate_func=linear).set_value(0.05), run_time=4.0)
    play_in(scene, t, 3, tau.animate(rate_func=linear).set_value(0.12), run_time=3.0)

    # --- 3. the straight line and its gradient -------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(soak, soak_tag)), tau.animate(rate_func=smooth).set_value(1.2), run_time=3.0)
    lin = txt("a straight line", cfg.FONT["body"], cfg.VEL).move_to(VIEW.p(0.8, 0.86))
    scene.play(FadeIn(lin), run_time=0.6)
    a, b = 0.25, 0.75
    pa = VIEW.p(XF, a) + RIGHT * REACH * a
    pb = VIEW.p(XF, b) + RIGHT * REACH * b
    corner = np.array([pb[0], pa[1], 0])
    du = Line(pa, corner, stroke_color=cfg.VEL, stroke_width=6)
    dy = Line(corner, pb, stroke_color=cfg.GEOM, stroke_width=6)
    du_tag = eq(r"\Delta u", cfg.FONT["label"], cfg.VEL).next_to(du, DOWN, buff=0.12)
    dy_tag = eq(r"\Delta y", cfg.FONT["label"], cfg.GEOM).next_to(dy, RIGHT, buff=0.12)
    scene.play(Create(du), FadeIn(du_tag), run_time=0.8)
    scene.play(Create(dy), FadeIn(dy_tag), run_time=0.8)
    name = VGroup(txt("velocity gradient", cfg.FONT["body"], cfg.WHITE),
                  eq([r"\frac{du}{dy}"], cfg.FONT["section"], cfg.VEL)).arrange(DOWN, buff=0.25)
    name.move_to(VIEW.p(0.8, 0.45))
    scene.play(FadeOut(lin), run_time=0.35)
    play_in(scene, t, 4, FadeIn(name, shift=UP * 0.1), run_time=0.7)

    # --- 4. the force per area: shear stress ------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(du, dy, du_tag, dy_tag, name, pull_tag)), run_time=0.5)
    f_tag = eq("F", cfg.FONT["section"], cfg.BAL).next_to(pull, UP, buff=0.12)
    glow = glow_frame(top[0], cfg.GEOM, buff=0.06)
    a_tag = txt("area A", cfg.FONT["body"], cfg.GEOM).next_to(top, UP, buff=0.3)
    scene.play(FadeIn(f_tag), Indicate(pull, color=cfg.BAL), run_time=0.9)
    scene.play(Create(glow), FadeIn(a_tag), run_time=0.9)
    law = boxed(eq([r"\tau", "=", r"\frac{F}{A}"], cfg.FONT["section"]), cfg.FLUX)
    paint(law.body, {0: cfg.FLUX})
    law.body[2][0].set_color(cfg.BAL)
    law.body[2][2].set_color(cfg.GEOM)
    law.move_to([1.2, -2.8, 0])
    scene.play(FadeOut(slow), run_time=0.4)
    scene.play(FadeIn(law, scale=1.05), run_time=0.9)
    shear = txt("shear stress", cfg.FONT["body"], cfg.FLUX).next_to(law, RIGHT, buff=0.5)
    scene.play(FadeIn(shear, shift=LEFT * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda s: [Indicate(law.body[0], color=cfg.FLUX, scale_factor=1.15)])
