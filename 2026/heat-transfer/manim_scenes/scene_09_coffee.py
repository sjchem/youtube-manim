"""Scene 09 — Blowing on coffee. A turning mug steams; the vapor bends as gold
breath arrows sweep across its top. A magnifier box zooms into the surface:
hot coffee along the bottom, air above, "magnified · film model". "Right at the surface, is the
air moving?" and a countdown. Gold velocity arrows grow with height and shrink
to nothing at the surface (no slip). A pale band marks the still film, and
coral arrows cross it upward ("conduction"). Air parcels coloured by their
temperature drift right at u(y): warm ones near the surface are carried off and
cool ones arrive above. A side graph shows the temperature falling from 80 °C
across the film to 20 °C. "Blow harder": the film thins from 2.6 mm to
0.65 mm (live readout from the model), the temperature line steepens and the
heat arrows lengthen four-fold. Closing chip: "motion keeps the film thin;
conduction carries the heat across it".
"""

from manim_scenes.lesson_flow import *

CO = hm.COFFEE
SURF_Y = -2.25
BOX_X0, BOX_X1 = -6.4, 1.6
MM = 0.95                      # screen units per millimetre of film
GRAPH_X0 = 3.0
CAP_Y = -3.3


class Scene09Coffee(Scene):
    def construct(self) -> None:
        play_scene(self)


def steam(stage: Stage, base, wind: Knob) -> tuple[Curve, ...]:
    height = np.linspace(0, 1, 38)

    def ribbon(offset, phase):
        x = offset + 0.21 * height * np.sin(5 * height - 2.4 * stage.clock + phase)
        z = 0.25 * np.sin(phase + 2.5 * height)
        return base + np.column_stack((x + wind() * height**2, 1.65 * height, z))

    return tuple(
        Curve(lambda x=x, k=k: ribbon(x, k), cfg.WHITE, width=3, opacity=0.55, glow=True)
        for k, x in enumerate((-0.42, 0.0, 0.42))
    )


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "09", "Blowing on coffee")
    clock = Knob(0.0)
    stage = Stage(at=[0.6, -0.65, 0], zoom=1.48, yaw=-0.28, pitch=0.46, distance=24)
    wind = Knob(0.0)
    stage.add_body(*mug_bodies([0, -0.55, 0], 1.20, 1.9, "#68402B"))
    stage.add_body(*steam(stage, np.array([0, 0.47, 0]), wind))
    show(scene, stage, 0.85)
    scene.play(*stage.turn(yaw=-0.07, pitch=0.52), run_time=2.6)
    breath = VGroup(*[VecArrow([-5.55, y, 0], [-1.7, y, 0], cfg.VEL, width=0.07, live=False) for y in (0.52, 1.06)])
    blow = txt("blow", cfg.FONT["small"], cfg.VEL).next_to(breath, UP, buff=0.2)
    scene.play(FadeIn(breath, shift=RIGHT * 0.3), FadeIn(blow), wind.to(stage, 1.48), run_time=1.6)
    play_in(scene, t, 1, *stage.turn(yaw=0.06, pitch=0.55), stage.zoom_to(1.68), run_time=3.0)

    # --- 1. zoom into the surface; predict -----------------------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, stage, 0.6, FadeOut(breath), FadeOut(blow))
    delta = Knob(CO.film_still_mm)         # film thickness in mm
    coffee = Rectangle(width=BOX_X1 - BOX_X0, height=0.5, stroke_width=0, fill_color=cfg.HOT, fill_opacity=0.9)
    coffee.move_to([(BOX_X0 + BOX_X1) / 2, SURF_Y - 0.25, 0])
    frame = Rectangle(width=BOX_X1 - BOX_X0, height=5.4, stroke_color=cfg.MUTED, stroke_width=2).move_to(
        [(BOX_X0 + BOX_X1) / 2, SURF_Y + 2.45, 0])
    lab = VGroup(txt("coffee", cfg.FONT["tiny"], cfg.WHITE).move_to(coffee), txt("air", cfg.FONT["tiny"], cfg.MUTED)
                 .move_to([BOX_X0 + 0.5, SURF_Y + 4.6, 0]))
    note = txt("magnified · film model", cfg.FONT["tiny"], cfg.MUTED).next_to(frame, UP, buff=0.12).align_to(frame, RIGHT)
    scene.play(FadeIn(frame), FadeIn(coffee), FadeIn(lab), FadeIn(note), run_time=0.8)
    ask = VGroup(txt("At the surface,", cfg.FONT["body"], cfg.ANCHOR),
                 txt("is the air moving?", cfg.FONT["body"], cfg.ANCHOR)).arrange(DOWN, buff=0.2).move_to([4.6, 1.6, 0])
    scene.play(FadeIn(ask, shift=UP * 0.1), run_time=0.7)
    cue(scene, t, beat_time(scene, 2) - 3.08)
    countdown(scene, [4.6, -0.3, 0], 3)

    # --- 2. no slip: still air at the surface; conduction crosses it ---------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(ask), run_time=0.4)
    heights = np.linspace(0.25, 4.6, 9)

    def u_frac(y):
        return math.tanh(1.3 * y / max(delta() * MM, 0.05))

    def vel_arrows():
        group = VGroup()
        for y in heights:
            length = 2.4 * u_frac(y)
            if length > 0.1:
                a = np.array([BOX_X0 + 0.5, SURF_Y + y, 0])
                group.add(Arrow(a, a + RIGHT * length, buff=0, color=cfg.VEL, stroke_width=6, tip_length=0.18,
                                max_tip_length_to_length_ratio=0.35))
        return group

    arrows = live(VGroup(), vel_arrows)
    scene.add(arrows)
    scene.play(FadeIn(arrows), run_time=0.9)
    zero = caption("u = 0 at the surface: no slip", cfg.VEL, cfg.FONT["body"], CAP_Y)
    scene.play(FadeIn(zero), run_time=0.6)

    def film_band():
        h = delta() * MM
        return Rectangle(width=BOX_X1 - BOX_X0 - 0.04, height=h, stroke_width=0, fill_color=MID_WARM,
                         fill_opacity=0.22).move_to([(BOX_X0 + BOX_X1) / 2, SURF_Y + h / 2, 0])

    band = live(VMobject(), film_band)

    def heat_up():
        group = VGroup()
        length = min(0.55 * CO.film_still_mm / delta(), 2.4)
        for x in (-0.8, 0.6):
            a = np.array([x, SURF_Y + 0.05, 0])
            group.add(VecArrow(a, a + UP * length, cfg.HEAT, width=0.1, tip_len=0.25, live=False))
        return group

    heat = live(VGroup(), heat_up)
    scene.add(band)
    scene.play(FadeIn(band), run_time=0.6)
    scene.bring_to_front(arrows)
    scene.add(heat)
    cond = caption("heat crosses the still film by conduction", cfg.HEAT, cfg.FONT["body"], CAP_Y)
    scene.play(FadeIn(heat), fade_through(zero, cond), run_time=0.8)
    scene.remove(zero)
    play_in(scene, t, 3, Indicate(cond, color=cfg.HEAT, scale_factor=1.04), run_time=1.0)

    # --- 3. moving air sweeps warm air away; the gradient stays steep ------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(cond), run_time=0.4)
    rng = np.random.default_rng(cfg.SEED + 91)
    n = 46
    px = rng.uniform(0, 1, n)
    py = rng.uniform(0.08, 4.5, n)

    def t_frac(y):
        return max(0.0, 1.0 - y / max(delta() * MM, 1e-3))

    def parcels_build():
        group = VGroup()
        for x0, y in zip(px, py):
            x = BOX_X0 + 0.2 + ((x0 + 0.16 * u_frac(y) * clock()) % 1.0) * (BOX_X1 - BOX_X0 - 0.4)
            group.add(Dot([x, SURF_Y + y, 0], radius=0.07, color=temp_color(t_frac(y)), fill_opacity=0.9))
        return group

    parcels = live(VGroup(), parcels_build)
    drive(parcels, clock, 1.0)
    scene.add(parcels)
    scene.play(FadeIn(parcels), arrows.animate.set_opacity(0.45), run_time=0.8)
    g = Graph(origin=[GRAPH_X0, SURF_Y, 0], x_unit=0.04, y_unit=1.0, x_range=(0, 100), y_range=(0, 4.6),
              x_label="T", y_label="y", grid=False, x_ticks=(20, 80), tick_size=30,
              tick_tex={20: r"20^{\circ}\mathrm{C}", 80: r"80^{\circ}\mathrm{C}"})

    def t_profile():
        h = delta() * MM
        pts = [g.p(CO.surface, 0), g.p(CO.air, h), g.p(CO.air, 4.5)]
        return VGroup(polyline(pts, cfg.TEMP, 6), polyline(pts, cfg.TEMP, 16, 0.14))

    prof = live(VGroup(), t_profile)
    scene.play(FadeIn(g.group), run_time=0.6)
    scene.add(prof)
    scene.play(FadeIn(prof), run_time=0.7)
    steep = caption("warm air swept away · the gradient stays steep", cfg.TEMP, cfg.FONT["body"], CAP_Y)
    play_in(scene, t, 4, FadeIn(steep), run_time=0.6)

    # --- 4. blow harder: the film thins -------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    film = readout(r"\text{film} \approx", delta, 2, "mm", cfg.GEOM, 44).move_to([-3.6, CAP_Y, 0])
    harder = txt("blow harder", cfg.FONT["body"], cfg.VEL).move_to([0.6, CAP_Y, 0])
    scene.play(FadeOut(steep), run_time=0.4)
    scene.play(FadeIn(film), FadeIn(harder), run_time=0.6)
    scene.play(delta.to(scene.mobjects[0], CO.film_blow_mm), run_time=5.0, rate_func=smooth)
    four = boxed(eq(rf"\text{{gradient}}\ \times {fx(CO.ratio)}", cfg.FONT["label"], cfg.RESULT)).move_to([4.6, CAP_Y, 0])
    play_in(scene, t, 5, FadeIn(four, scale=1.08), run_time=0.8)

    # --- 5. motion keeps the film thin; conduction does the crossing ----------------------------------------------------------------------
    beat(scene, t, 5)
    film.clear_updaters()
    scene.play(FadeOut(VGroup(film, harder, four)), run_time=0.5)
    take = VGroup(txt("motion keeps the film thin ·", cfg.FONT["body"], cfg.VEL),
                  txt("conduction carries heat across", cfg.FONT["body"], cfg.HEAT)).arrange(RIGHT, buff=0.25)
    fit_width(take, 13.6)
    take.move_to([0, CAP_Y, 0])
    scene.play(FadeIn(take[0], shift=UP * 0.1), run_time=0.7)
    scene.wait(0.8)
    scene.play(FadeIn(take[1], shift=UP * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda s: [Indicate(take[1], color=cfg.HEAT, scale_factor=1.03)])
