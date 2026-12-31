"""Scene 20 — Back to the apple. The opening shot returns: the apple turns in
the dark. Coloured field sheets open around it,
and the apple dissolves into ripples running along them, then gathers itself
again: something the fields are doing. A person made of the same glowing dust
looks up, apple in hand, with the sheets running through both. The extra sheets fade as the camera settles on a final ripple. The PsiField closing card ends the film.
"""

from manim_scenes.common import *
from manim_scenes.field_props import *


class Scene20Home(Scene):
    def construct(self) -> None:
        play_scene(self)


def person_points(n: int, rng) -> np.ndarray:
    """Dust filling a simple standing figure (head tipped back, one arm holding something up); height about 4."""
    def capsule(a, b, ra, rb, count):
        a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
        s = rng.random(count)
        frame = mu.frame_from_axis(b - a)
        ang, rad = rng.uniform(0, 2 * np.pi, count), np.sqrt(rng.random(count)) * (ra + (rb - ra) * s)
        return a + np.outer(s, b - a) + np.outer(rad * np.cos(ang), frame[:, 0]) + np.outer(rad * np.sin(ang), frame[:, 1])

    head = rng.normal(size=(int(0.17 * n), 3))
    head = head / np.linalg.norm(head, axis=1, keepdims=True) * 0.34 * rng.random((len(head), 1)) ** (1 / 3)
    parts = [head * [0.92, 1.12, 1.0] + [0.05, 3.62, 0.0],
             capsule([0, 3.1, 0], [0, 3.3, 0], 0.13, 0.13, int(0.03 * n)),
             capsule([0, 1.75, 0], [0, 3.0, 0], 0.33, 0.46, int(0.34 * n)),
             capsule([-0.18, 0, 0], [-0.17, 1.8, 0], 0.13, 0.22, int(0.13 * n)),
             capsule([0.18, 0, 0], [0.17, 1.8, 0], 0.13, 0.22, int(0.13 * n)),
             capsule([-0.52, 2.85, 0], [-0.66, 1.65, 0.05], 0.14, 0.09, int(0.09 * n)),
             capsule([0.48, 2.85, 0], [0.95, 2.2, 0.15], 0.14, 0.10, int(0.05 * n)),
             capsule([0.95, 2.2, 0.15], [1.45, 2.75, 0.3], 0.10, 0.08, int(0.05 * n))]
    return np.vstack(parts)


def play_scene(scene: Scene) -> None:
    add_background(scene, drift=True)
    t, _ = start(scene, "20")
    clock = Knob(0.0)

    # --- 0. The opening shot again ----------------------------------------------------------------------------------------------
    stage = Stage((0.0, -0.1, 0.0), zoom=1.15, yaw=-0.4, pitch=0.30, sway=0.03, distance=30)
    drive(stage, clock, 1.0)
    colors = (cfg.ELECTRON, cfg.QUARK, cfg.GLUON, cfg.PHOTON)
    levels = (-1.5, -0.5, 0.5, 1.5)
    reach = Knob(0.05)
    sheets = []
    for i, (color, y) in enumerate(zip(colors, levels)):
        X, Z = np.meshgrid(np.linspace(-1, 1, 46), np.linspace(-1, 1, 11))
        store = {}

        def grid(i=i, y=y, X=X, Z=Z, store=store):
            x, z = X * 6.15 * reach.value, Z * 2.6 * min(1.0, 2.5 * reach.value)
            c = clock.value
            h = calm(x, z, c + 2 * i, 0.06) + 0.30 * np.exp(-(x * x + z * z) / 4) * np.cos(3.2 * np.hypot(x, z) - 3 * c - i)
            store["h"] = h
            return np.stack([x, y + h, z], axis=-1)

        mesh = Mesh(grid, color, heat=lambda store=store: np.abs(store["h"]) / 0.34, width=1.5, opacity=0.41)
        mesh.presence = 0.0
        mesh.keep_in_frame = True
        sheets.append(mesh)
        stage.add_body(mesh)
    apple = Apple(stage, size=1.9, dots=650, sheet_y=-1.5, span=(5.9, 2.25))
    apple.spin(0.45)
    # Dust settles on all four sheets, not just one.
    which = np.random.default_rng(cfg.SEED + 20).integers(0, len(levels), len(apple._delay))
    base_cloud = apple.cloud_points

    def spread_cloud():
        pts = base_cloud()
        k = np.clip((apple.dust.value * 1.7 - apple._delay), 0, 1)
        k = k * k * (3 - 2 * k)
        pts[:, 1] += k * np.array(levels)[which] - k * levels[0]
        return pts

    apple.cloud.points = spread_cloud
    show(scene, stage, 1.4)
    play_in(scene, t, 1, *stage.turn(yaw=-0.3, pitch=0.36), run_time=4.6)

    # --- 1. Fields through everything -----------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(*[stage.fade(b, 0.45) for b in apple.solid], apple.show_cloud(1.0), run_time=1.6)
    cue(scene, t, beat_time(scene, 1) + 10 / PACE)
    scene.play(*[stage.fade(m, 0.9) for m in sheets], reach.to(stage, 0.45), run_time=2.4)
    play_in(scene, t, 2, reach.to(stage, 1.0), *stage.turn(yaw=-0.12, pitch=0.24), run_time=6.0, rate_func=smooth)

    # --- 2. Something the fields are doing ---------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(*apple.show_solid(0.0), run_time=0.6)
    scene.play(apple.dust.to(stage, 1.0), run_time=2.8, rate_func=smooth)
    play_in(scene, t, 3, apple.dust.to(stage, 0.0), run_time=3.0, rate_func=smooth)

    # --- 3. And so are you ------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    rng = np.random.default_rng(cfg.SEED + 21)
    figure = person_points(1020, rng)
    start_at = np.column_stack([rng.uniform(-5.65, 5.65, len(figure)), np.array(levels)[rng.integers(0, 4, len(figure))],
                                rng.uniform(-2.2, 2.2, len(figure))])
    gather, delay = Knob(0.0), 0.5 * rng.random(len(figure))

    def dust():
        k = np.clip(gather.value * 1.5 - delay, 0, 1)
        k = (k * k * (3 - 2 * k))[:, None]
        there = figure * 1.12 + [-0.9, -2.55, 0] + 0.02 * np.sin(5 * clock.value + 9 * figure[:, ::-1])
        return start_at * (1 - k) + there * k

    person = GlowDots(dust, "#BFE3FF", radius=0.033, reach=2.8)
    person.presence, person.bias = 0.0, 4
    person.keep_in_frame = True
    stage.add_body(person)
    hand = np.array([-0.9 + 1.12 * 1.52, -2.55 + 1.12 * 3.02, 0.35])
    scene.play(apple.size.to(stage, 0.36), apple.move(hand), *[stage.fade(m, 0.22) for m in sheets],
               run_time=1.6, rate_func=smooth)
    scene.play(gather.to(stage, 1.0), stage.fade(person, 0.9), *apple.show_solid(1.0), apple.show_cloud(0.0), run_time=3.4, rate_func=smooth)
    play_in(scene, t, 4, *stage.turn(yaw=0.1), run_time=4.4)

    # --- 4. Beneath -------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    play_in(scene, t, 5, *stage.turn(yaw=-0.18, pitch=0.35), stage.glide((0.0, 0.65, 0.0)), stage.zoom_to(1.10),
            stage.fade(person, 0.0), *[stage.fade(b, 0.0) for b in apple.solid], *[stage.fade(m, 0.0) for m in sheets[1:]],
            stage.fade(sheets[0], 0.7), run_time=5.8, rate_func=smooth)

    # --- 5. This was PsiField -----------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, stage, 0.6)
    card = subscribe_card()
    scene.play(FadeIn(card, shift=UP * 0.15), run_time=1.0)
    finish(scene, t, fill=lambda q: [card.animate(rate_func=linear).scale(1.02)])
