"""Scene 16 — Leave it on. The switch glows over the violet ocean and stays on. The
dust person from the opening stands on the water again while the camera moves
round; glowing threads tie every part of the figure to the field. One last
strike sends a ring to the horizon. The closing line appears over the ocean,
then the PsiField card.
"""

from manim_scenes.common import *
from manim_scenes.higgs_props import *


class Scene16Home(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "16")
    clock = Knob(0.0)

    # --- 0. Leave it on ------------------------------------------------------------------------------------------------------
    sea, ocean = ocean_stage((0.0, -2.65, 0.0), yaw=-0.16, pitch=0.24)
    drive(sea, clock, 1.0)
    person_at = np.array([-2.1, ocean.rise - 0.04, 0.6])
    person_size = 1.08
    person = Person(sea, clock, at=person_at, size=person_size)
    show(scene, sea, 0.8)
    switch = toggle(Knob(1.0), width=2.5).move_to(RIGHT * 3.1 + UP * 2.1)
    scene.play(FadeIn(switch, scale=0.9), run_time=0.7)
    play_in(scene, t, 1, switch.animate(rate_func=there_and_back).scale(1.08), *sea.turn(yaw=0.08), run_time=2.0)

    # --- 1. The sea you never felt ----------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(switch), run_time=1.2)
    play_in(scene, t, 2, *sea.turn(yaw=-0.24, pitch=0.30), sea.zoom_to(1.1),
            sea.glide((2.3, -2.65, 0.0)), run_time=8.0, rate_func=smooth)

    # --- 2. Held --------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    # Threads from all over the figure out to the water around it.
    rng = np.random.default_rng(cfg.SEED + 16)
    points = person_points(1200, rng)
    strand_count = 22
    picks = points[rng.choice(len(points), strand_count, replace=False)] * person_size + person_at
    turn = rng.uniform(0, 2 * PI, strand_count)
    out = rng.uniform(1.8, 4.7, strand_count)
    feet = np.column_stack([picks[:, 0] + out * np.cos(turn), person_at[2] + 0.8 * out * np.sin(turn)])
    s = np.linspace(0, 1, 13)[None, :, None]

    def web():
        q = clock.value
        ends = np.array([[x, ocean.height_at(x, z), z] for x, z in feet])
        line = picks[:, None] * (1 - s) + ends[:, None] * s
        line[:, :, 1] -= (0.55 + 0.08 * np.sin(1.6 * q + turn))[:, None] * np.sin(PI * s[0, :, 0]) * np.minimum(out / 3, 1.2)[:, None]
        pair = np.empty((strand_count, 24, 3))
        pair[:, 0::2], pair[:, 1::2] = line[:, :-1], line[:, 1:]
        return pair.reshape(-1, 3)

    ties = Needles(web, mu.mix(cfg.HIGGS, cfg.WHITE, 0.25), width=2.0, opacity=0.8)
    ties.presence, ties.keep_in_frame, ties.bias = 0.0, False, 39.0
    sea.add_body(ties)
    scene.play(sea.fade(ties, 0.9), sea.zoom_to(1.14), run_time=2.4, rate_func=smooth)
    play_in(scene, t, 3, *sea.turn(yaw=0.0), run_time=5.6, rate_func=smooth)

    # --- 3. It answered -----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(sea.fade(ties, 0.0), *person.show(0.0), sea.zoom_to(1.0), *sea.turn(pitch=0.26),
               sea.glide((0.0, -2.65, 0.0)), run_time=1.8, rate_func=smooth)
    cue(scene, t, beat_time(scene, 3) + 8 / PACE)
    ocean.strike(0.0, 0.2, amp=1.9, core=1.5)
    play_in(scene, t, 4, *sea.turn(yaw=0.12), run_time=7.0, rate_func=smooth)

    # --- 4. Never empty --------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    line = title_card("Empty space\nwas never empty", "it helps hold you together").scale(0.82).move_to(UP * 1.95)
    ocean.strike(-3.0, -1.0, delay=0.6, amp=1.0)
    ocean.strike(3.2, -1.8, delay=1.8, amp=1.0)
    scene.play(FadeIn(line, shift=UP * 0.12), run_time=1.0)
    play_in(scene, t, 5, *sea.turn(yaw=0.02), run_time=5.0, rate_func=smooth)

    # --- 5. PsiField --------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    card = subscribe_card()
    scene.play(FadeOut(line), sea.fade(ocean, 0.32), run_time=0.7)
    scene.play(FadeIn(card, shift=UP * 0.12), run_time=1.0)
    finish(scene, t, sea, drift=0.12, fill=lambda q: [card.subscribe.animate(rate_func=there_and_back).scale(1.03)])
