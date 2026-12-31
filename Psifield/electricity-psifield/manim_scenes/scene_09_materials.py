"""Scene 09 — Why copper and not rubber. A 3D cut-away cable turns: a bright
copper core inside a dark rubber sleeve. Then the "floors" of energy (a
labelled metaphor): allowed bands with forbidden gaps between them. Copper's
top band is only partly filled, and electrons hop freely into empty places.
Diamond's band is full, with a huge gap above it (5.5 eV). Silicon's gap is
small (1.1 eV); a few gold impurity electrons appear in its upper band and
blink on and off like a switch. Finally a 3D silicon chip with a grid of
tiny switches pulsing, and the year 1947.
"""

from manim_scenes.common import *
from manim_scenes.electric_props import *


class Scene09Materials(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "09")
    gaps = pm.BAND_GAPS

    # --- 0. Copper core, rubber sleeve -------------------------------------------------------------------------
    stage = Stage((0.0, 0.0, 0.0), zoom=1.25, yaw=-0.7, pitch=0.35, sway=0.03)
    core = Drum((0.0, 0.0, 0.0), 0.55, 4.2, cfg.COPPER, axis=(1, 0, 0), sectors=2, stripe=cfg.COPPER_DARK,
                rim=cfg.COPPER)
    sleeve = Drum((0.9, 0.0, 0.0), 1.1, 3.3, cfg.INSULATOR, axis=(1, 0, 0), opacity=0.32, sectors=2,
                  stripe=cfg.INSULATOR, rim=cfg.INSULATOR)
    sleeve.bias = 5
    stage.add_body(core, sleeve)
    show(scene, stage, 1.0)
    play_in(scene, t, 1, *stage.turn(yaw=-0.25, pitch=0.42), run_time=5.0)

    # --- 1. Floors of allowed energy -----------------------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, stage, 0.7)
    metaphor = chip("metaphor: floors of energy", cfg.MUTED).move_to(UP * 3.45)
    generic = band_column("insulator", ORIGIN + DOWN * 0.2, width=3.2, height=5.4, gap=1.6)
    scene.play(FadeIn(metaphor), FadeIn(generic, shift=UP * 0.2), run_time=1.2)
    gap_mark = Rectangle(width=3.2, height=1.6, stroke_width=0, fill_color=cfg.RED, fill_opacity=0.0).move_to(DOWN * 0.2)
    scene.play(gap_mark.animate.set_fill(opacity=0.12), run_time=1.0)
    play_in(scene, t, 2, Indicate(gap_mark, scale_factor=1.03, color=cfg.RED), run_time=1.5)

    # --- 2. A metal: partly full ------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(generic), FadeOut(gap_mark), FadeOut(metaphor), run_time=0.6)
    xs = (-5.0, 0.0, 5.0)
    metal = band_column("metal", (xs[0], -0.1, 0), width=2.6, height=5.0, name="copper")
    hop = Knob(0.0)
    drive(metal, hop, 1.0)
    band = metal.bands[0]
    top = band.occupied.get_top()[1]
    rng = np.random.default_rng(cfg.SEED + 90)
    base = np.linspace(-1.0, 1.0, 9) + rng.uniform(-0.08, 0.08, 9)
    hoppers = VGroup(*[electron_dot(ORIGIN, 0.1) for _ in base])

    def hopping(m):
        for k, d in enumerate(m):
            lift = 0.35 + 0.35 * np.sin(1.7 * hop.value + 1.3 * k)
            d.move_to([xs[0] + base[k], top - 0.2 + lift, 0])

    hopping(hoppers)
    hoppers.add_updater(hopping)
    scene.play(FadeIn(metal, shift=UP * 0.2), FadeIn(hoppers), run_time=1.2)
    play_in(scene, t, 3, Indicate(metal.tag, color=cfg.COPPER), run_time=1.2)

    # --- 3. Diamond: full, with a huge gap ---------------------------------------------------------------------------
    beat(scene, t, 3)
    scale = 0.42   # screen units per electronvolt (both gaps drawn to the same scale)
    diamond = band_column("insulator", (xs[1], -0.1, 0), width=2.6, height=5.0, gap=gaps["Diamond"] * scale,
                          name="diamond")
    dgap = chip(f"{fx(gaps['Diamond'], 1)} eV", cfg.RED).move_to([xs[1], -0.1, 0])
    scene.play(FadeIn(diamond, shift=UP * 0.2), run_time=1.0)
    play_in(scene, t, 4, FadeIn(dgap, scale=1.1), run_time=0.8)

    # --- 4. Silicon: a small gap, and a switch -----------------------------------------------------------------------
    beat(scene, t, 4)
    silicon = band_column("insulator", (xs[2], -0.1, 0), width=2.6, height=5.0, gap=gaps["Silicon"] * scale,
                          name="silicon")
    sgap = chip(f"{fx(gaps['Silicon'], 1)} eV", cfg.GREEN, cfg.FONT["tiny"]).move_to([xs[2] + 2.1, -0.1, 0])
    scene.play(FadeIn(silicon, shift=UP * 0.2), FadeIn(sgap), run_time=1.0)
    cb = silicon.cb.outline
    blink = Knob(0.0)
    drive(silicon, blink, 1.0)
    dopants = VGroup(*[electron_dot([xs[2] + dx, cb.get_bottom()[1] + 0.35, 0], 0.11, cfg.GOLD)
                       for dx in (-0.8, -0.1, 0.7)])

    def switch(m):
        on = 0.5 + 0.5 * np.sign(np.sin(1.6 * blink.value))
        m.set_opacity(0.15 + 0.85 * on)

    scene.play(FadeIn(dopants, shift=DOWN * 0.3), run_time=1.0)
    dopants.add_updater(switch)
    play_in(scene, t, 5, Indicate(silicon.tag, color=cfg.GREEN), run_time=1.2)

    # --- 5. The transistor: billions on a chip -------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.7)
    chip_stage = Stage((0.0, -0.3, 0.0), zoom=1.35, yaw=-0.4, pitch=0.7, sway=0.03)
    die = Block((0.0, -0.12, 0.0), (5.2, 0.16, 5.2), "#24324A")
    chip_stage.add_body(die)
    pulse = Knob(0.0)
    drive(chip_stage, pulse, 1.0)
    cells = []
    for i in range(8):
        for j in range(8):
            p = np.array([-2.1 + 0.6 * i, 0.04, -2.1 + 0.6 * j])
            g = Disc(p, 0.2, cfg.CYAN, opacity=0.6)
            g.phase = 0.9 * i + 1.7 * j
            cells.append(g)
    chip_stage.add_body(*cells)

    def flicker(_m, dt):
        for g in cells:
            g.presence = 0.35 + 0.65 * (np.sin(3.0 * pulse.value + g.phase) > 0.2)
    chip_stage.add_updater(flicker)
    show(scene, chip_stage, 0.9)
    year = chip(str(pm.HISTORY["transistor"]), cfg.GOLD).move_to(UP * 3.3 + RIGHT * 5.0)
    scene.play(FadeIn(year), *chip_stage.turn(yaw=0.0, pitch=0.6), run_time=1.0)
    finish(scene, t, chip_stage, drift=0.5)
