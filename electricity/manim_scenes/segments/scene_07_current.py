"""Scene 07 — what a current really is. A translucent 3D copper wire with its
electrons drifting; a glowing gold cross-section stands in its middle and
flashes as charge crosses it, while a counter of crossings runs. I = dQ/dt
writes itself beside it; one ampere is one coulomb per second. The electron's
charge (exact SI value) and its reciprocal: 6.24×10^18 electrons per second,
then written out in full. Are they racing? A red "no".
"""

from manim_scenes.common import *

E_COUNT = 160


class Scene07Current(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "07", "What a current really is")
    stage = Stage((0.0, 0.2, 0.0), zoom=1.2, yaw=-0.55, pitch=0.25, sway=0.02)
    swarm = WireSwarm(stage, count=E_COUNT, seed=7, jiggle=0.1)
    swarm.run(1.0)
    drive(stage, swarm.drift, 0.55)
    show(scene, stage, 1.0)
    broad = caption("current: a precise idea", cfg.WHITE)
    scene.play(FadeIn(broad), *stage.turn(yaw=-0.4), run_time=1.6)

    # --- 2. A surface, and charge crossing it -------------------------------------------------------------
    beat(scene, t, 1)
    gate = Disc(ORIGIN, swarm.radius * 1.02, cfg.GOLD, normal=(1, 0, 0), opacity=0.22, stroke=cfg.GOLD)
    gate.bias = 30
    gate.presence = 0.0
    stage.add_body(gate)
    count = Knob(0.0)
    drive(stage, count, 0.55 * E_COUNT / swarm.length)
    counter = VGroup(txt("charges crossed:", cfg.FONT["small"], cfg.MUTED),
                     Integer(0, font_size=cfg.FONT["section"], color=cfg.GOLD)).arrange(RIGHT, buff=0.3)
    counter.move_to(UP * 3.0 + RIGHT * 3.2)
    law = eq(r"I = \frac{dQ}{dt}", cfg.FONT["title"], cfg.WHITE).move_to(DOWN * 2.8)
    scene.play(stage.fade(gate, 1.0), FadeOut(broad), run_time=0.8)
    scene.play(FadeIn(counter), run_time=0.6)
    counter[1].add_updater(lambda m: m.set_value(int(count.value)))
    scene.play(Write(law), run_time=1.4)

    # --- 3. One ampere -----------------------------------------------------------------------------------------
    beat(scene, t, 2)
    amp = eq(r"1\ \text{A} = 1\ \text{C/s}", cfg.FONT["section"], cfg.VALID).move_to(DOWN * 2.8 + RIGHT * 3.8)
    scene.play(law.animate.shift(LEFT * 3.2), FadeIn(amp, shift=LEFT * 0.2), run_time=0.9)

    # --- 4. The electron's charge; electrons per second --------------------------------------------------------
    beat(scene, t, 3)
    counter[1].clear_updaters()
    hide(scene, stage, 0.6, FadeOut(counter), FadeOut(law), FadeOut(amp))
    charge = eq(r"e \approx 1.602\times10^{-19}\ \text{C}", cfg.FONT["section"], cfg.ELECTRON).move_to(UP * 1.8)
    e_dot = electron_dot(LEFT * 5.6 + UP * 1.8, 0.16)
    scene.play(FadeIn(e_dot, scale=1.5), Write(charge), run_time=1.6)
    per = eq([r"1\ \text{A}", r"\;\Rightarrow\;", r"\frac{1\ \text{C/s}}{e}", "=",
              sci(pm.WIRE.electrons_per_second, 2), r"\ \text{electrons/s}"], cfg.FONT["section"], cfg.WHITE)
    per[4].set_color(cfg.GOLD)
    fit_width(per, 14.0)
    per.move_to(DOWN * 0.6)
    scene.play(Write(per[:4]), run_time=1.6)
    scene.play(FadeIn(per[4:], shift=LEFT * 0.2), run_time=1.0)
    scene.play(Circumscribe(per[4], color=cfg.GOLD), run_time=1.2)

    # --- 5. Six billion billion. Racing? ------------------------------------------------------------------------
    beat(scene, t, 4)
    digits = f"{int(round(pm.WIRE.electrons_per_second, -16)):,}".replace(",", " ")
    big = txt(digits, cfg.FONT["title"], cfg.GOLD).move_to(DOWN * 2.6)
    fit_width(big, 13.6)
    scene.play(FadeIn(big, shift=UP * 0.15), run_time=1.0)
    racing = txt("racing through the wire?", cfg.FONT["section"], cfg.WHITE).move_to(UP * 3.1)
    scene.play(FadeIn(racing), run_time=0.7)

    # --- 6. No ----------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    no = result_label("No.", cfg.RED, cfg.FONT["hero"]).move_to(RIGHT * 5.2 + UP * 3.1)
    scene.play(racing.animate.shift(LEFT * 1.4), FadeIn(no, scale=1.3), run_time=0.6)
    finish(scene, t, fill=lambda s: [no.animate.scale(1.08)])
