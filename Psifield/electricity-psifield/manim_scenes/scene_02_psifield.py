"""Scene 02 — This is PsiField. Three glowing tokens float in a slow 3D orbit,
one per journey: a copper wire segment, a single electron with its halo, and a
swirl of gold energy in empty space, each with a tracked caption. They melt
away; the PsiField logo fades in above the film's title, white with a cyan
glow over a gold rule, while the strands of the backdrop drift.
"""

from manim_scenes.common import *
from manim_scenes.electric_props import *


class Scene02PsiField(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    add_background(scene, drift=True)
    t, _ = start(scene, "02")

    # --- 0. Three journeys ----------------------------------------------------------------------------
    stage = Stage((0.0, 0.5, 0.0), zoom=1.3, yaw=-0.2, pitch=0.25, sway=0.04)
    wire = Drum((-4.3, 0.0, 0.0), 0.42, 1.25, cfg.COPPER, axis=(1, 0.25, 0), sectors=2, stripe=cfg.COPPER_DARK,
                rim=cfg.COPPER)
    electron = Ball((0.0, 0.0, 0.0), 0.36, cfg.ELECTRON, layers=16)
    halo = Halo(electron, cfg.ELECTRON, reach=4.2, peak=0.35)
    swirl_t = Knob(0.0)
    rng = np.random.default_rng(cfg.SEED + 2)
    base = rng.random(70)
    radii = 0.4 + 1.1 * rng.random(70)

    def swirl():
        a = 2 * np.pi * base + 0.9 * swirl_t.value / radii
        return np.column_stack([4.3 + radii * np.cos(a), 0.35 * np.sin(3 * a + radii), radii * np.sin(a)])

    energy = GlowDots(swirl, cfg.ENERGY, radius=0.05, reach=2.6)
    drive(stage, swirl_t, 1.0)
    tokens = [wire, halo, electron, energy]
    for body in tokens:
        body.presence = 0.0
    stage.add_body(*tokens)
    stage.presence = 1.0
    scene.add(stage)
    names = [tracked("copper", 32, cfg.COPPER, 1600), tracked("electrons", 32, cfg.ELECTRON, 1600),
             tracked("fields", 32, cfg.ENERGY, 1600)]
    for name, x in zip(names, (-4.9, 0.0, 4.9)):
        name.move_to([x, -2.3, 0])
    beats = [(wire,), (halo, electron), (energy,)]
    for group, name in zip(beats, names):
        play_in(scene, t, 1, *[stage.fade(b, 1.0) for b in group], FadeIn(name, shift=UP * 0.1), run_time=1.2)
        play_in(scene, t, 1, *stage.turn(yaw=stage.yaw + 0.08), run_time=0.85)
    play_in(scene, t, 1, *stage.turn(yaw=0.12, pitch=0.35), run_time=2.0)

    # --- 1. Stranger and more beautiful --------------------------------------------------------------
    beat(scene, t, 1)
    play_in(scene, t, 2, *stage.turn(yaw=0.28, pitch=0.45), stage.zoom_to(1.22), run_time=2.8)
    play_in(scene, t, 2, *[FadeOut(n) for n in names], run_time=1.0)

    # --- 2. This is PsiField ----------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, stage, 0.9)
    logo = psifield_logo(2.5).move_to(UP * 1.9)
    title = title_card(cfg.PROJECT_TITLE, cfg.VIDEO_SUBTITLE).move_to(DOWN * 1.3)
    scene.play(FadeIn(logo, scale=0.92), run_time=1.2)
    scene.play(FadeIn(title, shift=UP * 0.15), run_time=1.2)
    finish(scene, t, fill=lambda s: [logo.animate(rate_func=linear).scale(1.03),
                                     title.animate(rate_func=linear).scale(1.02)])
