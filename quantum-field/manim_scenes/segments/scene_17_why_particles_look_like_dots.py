"""Scene 17 — why particles look like dots. A detector screen clicks: a
single localized flash. Then the double slit: a source on the left, a
barrier with two slits, a screen on the right. Purple wavefronts spread
from the source and from both slits at once. Single blue dots land on the
screen one at a time; then hundreds of seeded detections, sampled from the
computed two-slit intensity, build bright and dark fringes, and the
intensity curve itself glows beside them. Three chips sum up: wave-like
evolution, discrete detections, and — new in quantum field theory —
creation and destruction of particles.
"""

from manim_scenes.common import *

SCREEN_X = 5.4
SLIT_X = -1.2


class Scene17WhyParticlesLookLikeDots(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "17", "Why particles look like dots")
    screen = Rectangle(width=0.35, height=6.4, stroke_color=cfg.MUTED, stroke_width=3, fill_color=cfg.PANEL,
                       fill_opacity=0.9).move_to(RIGHT * SCREEN_X + DOWN * 0.2)
    scene.play(FadeIn(screen), run_time=0.6)
    click = glow_dot(screen.get_center() + UP * 0.8, cfg.ELECTRON, 0.12)
    scene.play(FadeIn(click, scale=3), Flash(click.get_center(), color=cfg.ELECTRON, line_length=0.3), run_time=0.8)
    clicks = txt("a single, localized click", cfg.FONT["body"], cfg.ELECTRON).move_to(LEFT * 1.8 + UP * 0.2)
    play_in(scene, t, 1, FadeIn(clicks), run_time=0.6)

    # --- 1. Two slits: the state spreads like a wave ---------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(clicks), FadeOut(click), run_time=0.4)
    source = VGroup(bead(LEFT * 6.0 + DOWN * 0.2, cfg.ELECTRON, 0.3, glow=0.7),
                    txt("source", cfg.FONT["tiny"], cfg.MUTED).next_to(LEFT * 6.0 + DOWN * 0.2, DOWN, buff=0.45))
    gap, opening = 1.0, 0.24
    y0 = -0.2
    barrier = VGroup(
        Rectangle(width=0.25, height=3.2 - gap / 2 - opening / 2, stroke_width=0, fill_color=cfg.METAL, fill_opacity=0.9)
        .move_to([SLIT_X, y0 + (3.2 + gap / 2 + opening / 2) / 2, 0]),
        Rectangle(width=0.25, height=gap - opening, stroke_width=0, fill_color=cfg.METAL, fill_opacity=0.9).move_to([SLIT_X, y0, 0]),
        Rectangle(width=0.25, height=3.2 - gap / 2 - opening / 2, stroke_width=0, fill_color=cfg.METAL, fill_opacity=0.9)
        .move_to([SLIT_X, y0 - (3.2 + gap / 2 + opening / 2) / 2, 0]))
    scene.play(FadeIn(source), FadeIn(barrier), run_time=0.8)
    phase, front_opacity = Knob(0.0), Knob(1.0)

    def wavefront(index):
        if index < 4:
            radius = 0.6 + (index * 0.95 + phase.value) % 3.9
            start_angle, end_angle = -0.6, 0.6
            centre = [-6.0, y0, 0]
            alpha = 0.7
        else:
            slit, k = divmod(index - 4, 5)
            slit_y = y0 + (gap / 2 if slit == 0 else -gap / 2)
            radius = 0.4 + (k * 1.14 + phase.value) % 5.7
            # Crop the mathematical arc at the diagram's own upper/lower
            # boundaries, rather than letting its ends leave the video frame.
            start_angle = np.arcsin(np.clip((-3.35 - slit_y) / radius, -1.0, 1.0))
            end_angle = np.arcsin(np.clip((3.0 - slit_y) / radius, -1.0, 1.0))
            centre = [SLIT_X, slit_y, 0]
            alpha = 0.65
        arc = Arc(radius=radius, start_angle=start_angle, angle=end_angle-start_angle,
                  arc_center=centre, stroke_color=cfg.FIELD, stroke_width=3.0,
                  stroke_opacity=alpha * front_opacity.value)
        arc.keep_in_frame = True
        return arc

    fronts = VGroup(*[wavefront(k) for k in range(14)])
    scene.play(LaggedStart(*[Create(f) for f in fronts], lag_ratio=0.08), run_time=2.6)
    drive(fronts[0], phase, 0.8)
    for k, arc in enumerate(fronts):
        arc.add_updater(lambda m, k=k: m.become(wavefront(k)))
    both = txt("through both slits", cfg.FONT["body"], cfg.FIELD).move_to(LEFT * 3.6 + UP * 2.6)
    play_in(scene, t, 2, FadeIn(both), run_time=0.6)

    # --- 2. But each detection is a dot -------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scale = 3.2 / 6.0
    hits = pm.double_slit_samples(420, cfg.SEED + 17) * scale + y0
    rng = np.random.default_rng(cfg.SEED + 171)
    dots = [glow_dot([SCREEN_X + rng.uniform(-0.12, 0.12), y, 0], cfg.ELECTRON, 0.05, reach=2.4) for y in hits]
    scene.play(front_opacity.to(fronts[0], 0.28), both.animate.set_opacity(0.4), run_time=0.5)
    for dot in dots[:4]:
        scene.play(FadeIn(dot, scale=3), run_time=0.45)
        scene.wait(0.35)

    # --- 3. The pattern builds ----------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(LaggedStart(*[FadeIn(d, scale=2) for d in dots[4:]], lag_ratio=0.012), run_time=4.0)
    ys = np.linspace(-3.0, 2.6, 300)
    curve = VMobject(stroke_color=cfg.FIELD, stroke_width=5).set_points_smoothly(
        [np.array([SCREEN_X + 0.4 + 1.2 * pm.double_slit((y - y0) / scale), y, 0]) for y in ys])
    scene.play(Create(curve), run_time=1.2)

    # --- 4. Both features, plus creation ------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    summary = VGroup(chip("wave-like evolution", cfg.FIELD, cfg.FONT["body"]), chip("discrete detections", cfg.ELECTRON, cfg.FONT["body"]),
                     chip("+ creation and destruction", cfg.GOLD, cfg.FONT["body"])).arrange(DOWN, buff=0.4)
    summary.move_to(LEFT * 3.6 + DOWN * 0.3)
    for arc in fronts:
        arc.clear_updaters()
    scene.play(FadeOut(fronts), FadeOut(both), FadeOut(source), FadeOut(barrier), run_time=0.6)
    scene.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.2) for c in summary], lag_ratio=0.9), run_time=4.4)
    word = txt('localized detections', cfg.FONT["body"], cfg.WHITE).move_to(DOWN * 3.1 + LEFT * 1.2)
    scene.play(FadeIn(word), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(curve, color=cfg.WHITE, scale_factor=1.0, run_time=s)])
