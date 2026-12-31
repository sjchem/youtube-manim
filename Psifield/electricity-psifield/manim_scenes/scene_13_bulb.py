"""Scene 13 — The bulb drinks from space. An isolated 3D glass bulb shows three gold
arrows pointing into separate points along the glowing coil. A side label
connects a 100 W rating with 100 joules of energy per second. The camera pulls back to the whole circuit, its
electrons circling in place while the bulb keeps drinking: "electricity gets
used up" is struck out in red and replaced in green. A labelled analogy: two long copper rails recede into the
distance while gold energy glides through the space between them. A power
line at dusk: cables sag between pylons and the gold flow runs through the
air between them. Maxwell's portrait (1865) closes the chapter.
"""

from manim_scenes.common import *
from manim_scenes.electric_props import *


class Scene13Bulb(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "13")

    # --- 0. Energy pours in sideways -------------------------------------------------------------------------
    detail = Stage((-2.65, -1.8, 0.0), zoom=3.5, yaw=-0.66, pitch=0.08, sway=0.02)
    bulb = Bulb3D(detail)
    # Keep the coil visible as the source of light in the close-up.
    detail.drop(bulb.glow_ball)
    # A few representative arrows point in through the side of the filament.
    # Each points at its own position along the coil rather than at one dot.
    coil = bulb.coil
    arrows = []
    for index, direction, length in [(12, (0, 0.60, 0.80), 0.72), (37, (0, -1.0, 0), 0.48),
                                     (60, (0, 0.60, -0.80), 0.72)]:
        target = coil[index]
        outward = np.array(direction, dtype=float)
        arrows.append(Vector(target + length * outward, target + 0.11 * outward,
                             cfg.ENERGY, width=0.075, tip=0.21))
    for arrow in arrows:
        arrow.presence = 0.0
    detail.add_overlay(*arrows)
    title = tracked("energy into the filament", 34, cfg.ENERGY).move_to(RIGHT * 3.6 + UP * 1.0)
    fit_width(title, 5.5)
    show(scene, detail, 1.0)
    scene.play(FadeIn(title), *[detail.fade(arrow, 1.0) for arrow in arrows], *bulb.light(0.45), run_time=1.5)
    play_in(scene, t, 1, *detail.turn(yaw=-0.54), run_time=4.0)

    # --- 1. It shakes the atoms; the filament glows --------------------------------------------------------------
    beat(scene, t, 1)
    note = chip(f"{fx(pm.BULB_W)} W  =  {fx(pm.BULB_W)} joules per second", cfg.GOLD).move_to(RIGHT * 3.6)
    scene.play(FadeIn(note), *bulb.light(1.0), run_time=1.3)
    play_in(scene, t, 2, *detail.turn(yaw=-0.46, pitch=0.17), run_time=7.0)

    # --- 2. The charge stays in the circuit ----------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, detail, 0.6, FadeOut(title), FadeOut(note))
    stage = Stage((0.0, -0.45, 0.0), zoom=1.2, yaw=-0.4, pitch=0.58, sway=0.03)
    circuit = Circuit3D(stage, electrons=54)
    circuit.closed.value = 1.0
    circuit.bulb.glow_ball.presence = circuit.bulb.halo.presence = 1.0
    drive(stage, circuit.flow, 0.004)
    show(scene, stage, 0.7)
    wrong = chip("electricity gets used up", cfg.RED, cfg.FONT["body"]).move_to(UP * 3.4)
    right = chip("the electrons stay · the bulb takes energy", cfg.GREEN, cfg.FONT["body"]).move_to(UP * 3.4)
    cross = strike(wrong)
    scene.play(FadeIn(wrong, shift=DOWN * 0.1), run_time=0.7)
    scene.play(Create(cross), run_time=0.5)
    scene.play(FadeOut(wrong), FadeOut(cross), run_time=0.4)
    scene.play(FadeIn(right, shift=DOWN * 0.1), run_time=0.6)
    play_in(scene, t, 3, *stage.turn(yaw=-0.15, pitch=0.5), run_time=5.5)

    # --- 3. Rails, not delivery trucks (analogy) -------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, stage, 0.6, FadeOut(right))
    rails = Stage((0.0, -0.6, 0.0), zoom=1.2, yaw=-0.72, pitch=0.28, sway=0.02)
    rail_end = 5.5
    for z in (-1.1, 1.1):
        tube = Tube(np.array([[-rail_end, 0.0, z], [rail_end, 0.0, z]]), cfg.COPPER, width=14)
        tube.keep_in_frame = True
        rails.add_body(tube)
    glide = Knob(0.0)
    rng = np.random.default_rng(cfg.SEED + 31)
    lanes = np.column_stack([rng.uniform(-rail_end, rail_end, 40), rng.uniform(0.12, 0.65, 40), rng.uniform(-0.65, 0.65, 40)])

    def gliding():
        p = lanes.copy()
        p[:, 0] = (p[:, 0] + glide.value + rail_end) % (2 * rail_end) - rail_end
        return p

    energy = GlowDots(gliding, cfg.ENERGY, radius=0.045, reach=2.4, alpha=0.9)
    energy.bias = 8
    rails.add_body(energy)
    drive(rails, glide, 2.2)
    tag = chip("analogy: rails that guide", cfg.MUTED).move_to(UP * 3.4)
    show(scene, rails, 0.8)
    scene.play(FadeIn(tag), run_time=0.6)
    play_in(scene, t, 4, *rails.turn(yaw=-0.53, pitch=0.22), run_time=6.5)

    # --- 4. A power line ------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, rails, 0.6, FadeOut(tag))
    line = Stage((0.0, -0.25, 0.0), zoom=0.92, yaw=-0.55, pitch=0.12, sway=0.02)
    for x in (-6.0, 6.0):
        mast = Block((x, -0.15, 0.0), (0.22, 4.0, 0.22), cfg.STEEL)
        arm = Block((x, 1.85, 0.0), (0.16, 0.14, 3.4), cfg.STEEL)
        line.add_body(mast, arm)
    xs = np.linspace(-6.0, 6.0, 40)
    sag = 0.9 * (1 - (xs / 6.0) ** 2)
    for z in (-1.4, 0.0, 1.4):
        cable = Tube(np.column_stack([xs, 1.75 - sag, np.full_like(xs, z)]), cfg.STEEL, width=6)
        cable.keep_in_frame = True
        line.add_body(cable)
    air = Knob(0.0)
    rng = np.random.default_rng(cfg.SEED + 32)
    lanes2 = np.column_stack([rng.uniform(-6, 6, 48), rng.uniform(0.65, 1.6, 48), rng.uniform(-1.1, 1.1, 48)])

    def flowing():
        p = lanes2.copy()
        p[:, 0] = (p[:, 0] + air.value + 6) % 12 - 6
        p[:, 1] -= 0.9 * (1 - (p[:, 0] / 6.0) ** 2) * 0.8
        return p

    air_flow = GlowDots(flowing, cfg.ENERGY, radius=0.04, reach=2.4, alpha=0.85)
    air_flow.bias = 8
    line.add_body(air_flow)
    drive(line, air, 1.6)
    show(scene, line, 0.8)
    play_in(scene, t, 5, *line.turn(yaw=-0.25, pitch=0.18), run_time=7.5)

    # --- 5. Maxwell, 1865 -------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, line, 0.6)
    maxwell = portrait("maxwell", "James Clerk Maxwell", pm.HISTORY["maxwell"], height=3.8)
    scene.play(FadeIn(maxwell, shift=UP * 0.15), run_time=1.0)
    finish(scene, t, fill=lambda s: [maxwell.animate(rate_func=linear).scale(1.04)])
