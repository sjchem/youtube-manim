"""Scene 02 — This is PsiField. Three glowing previews turn in a slow orbit: a
wave of light, a proton churning with gluon energy, and an empty patch of
restless vacuum, each with a tracked caption. They melt away; the PsiField
logo fades in above the film's title while the backdrop strands drift.
"""

from manim_scenes.common import *
from manim_scenes.field_props import *


class Scene02PsiField(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    add_background(scene, drift=True)
    t, _ = start(scene, "02")

    # --- 0. Three previews ---------------------------------------------------------------------------------
    clock = Knob(0.0)
    stage = Stage((0.0, 0.5, 0.0), zoom=1.2, yaw=-0.15, pitch=0.25, sway=0.04, distance=26)
    s = np.linspace(-1.7, 1.7, 90)
    envelope = np.exp(-(s / 0.9) ** 2)
    light = [Curve(lambda: np.column_stack([-4.7 + s, 1.0 * envelope * np.cos(6 * s - 4 * clock.value), 0 * s]),
                   cfg.PHOTON, width=5),
             Curve(lambda: np.column_stack([-4.7 + s, 0 * s, 1.0 * envelope * np.cos(6 * s - 4 * clock.value)]),
                   cfg.B_FIELD, width=4)]
    proton = Proton(stage, clock, size=0.95, sea_dots=120)
    vacuum = pm.VacuumField(cfg.SEED)
    patch = field_sheet(stage, lambda X, Z: 1.1 * vacuum.value(X, Z, clock.value), cfg.HIGGS, span_x=1.6, span_z=1.6,
                        nx=22, nz=22, centre=(4.7, 0.0), heat_scale=1.2)
    stage.add_body(*light)
    everything = [*light, *proton.quarks, *proton.strings, proton.sea, patch]
    hidden(*everything)
    drive(stage, clock, 1.0)
    scene.add(stage)
    names = [tracked("light", 32, cfg.PHOTON, 1600), tracked("weight", 32, cfg.GLUON, 1600),
             tracked("empty space", 32, cfg.HIGGS, 1600)]
    for name, x in zip(names, (-5.1, 0.0, 5.1)):
        name.move_to([x, -2.5, 0])
    cue(scene, t, 0.6)
    scene.play(*[stage.fade(b, 1.0) for b in light], FadeIn(names[0], shift=UP * 0.1), run_time=1.2)
    cue(scene, t, 3.8)
    scene.play(*proton.show(1.0, 1.0), FadeIn(names[1], shift=UP * 0.1), run_time=1.2)
    cue(scene, t, 7.0)
    scene.play(stage.fade(patch, 1.0), FadeIn(names[2], shift=UP * 0.1), run_time=1.2)
    play_in(scene, t, 1, *stage.turn(yaw=0.1, pitch=0.35), run_time=3.8)

    # --- 1. An answer that sounds impossible ----------------------------------------------------------------
    beat(scene, t, 1)
    play_in(scene, t, 2, *stage.turn(yaw=0.25, pitch=0.45), stage.zoom_to(1.12), run_time=4.2)
    play_in(scene, t, 2, *[FadeOut(n) for n in names], run_time=1.0)

    # --- 2. This is PsiField ----------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, stage, 0.9)
    logo = psifield_logo(2.4).move_to(UP * 2.3)
    title = title_card("What Is a Quantum\nField Made Of?", cfg.VIDEO_SUBTITLE).move_to(DOWN * 1.2)
    scene.play(FadeIn(logo, scale=0.92), run_time=1.1)
    scene.play(FadeIn(title, shift=UP * 0.15), run_time=1.1)
    finish(scene, t, fill=lambda s: [logo.animate(rate_func=linear).scale(1.03),
                                     title.animate(rate_func=linear).scale(1.02)])
