"""Scene 34 — what a black hole really is. The film's black hole returns, large,
in its lensed starfield, the camera slowly tilting around it. Five short prompts
replace each other in one inset lower caption: cause & effect (gold), time (cyan),
information (teal), quantum + gravity (purple), spacetime itself (white). The last prompt fades;
the hole remains, the meeting point of our best theories. A teal network
spreads behind it and relaxes into a smooth spacetime grid — perhaps
spacetime emerges from quantum information. Finally the camera falls toward
the shadow — the glowing disk falls away — until darkness fills the frame, and
the film's title returns as the closing question.
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene34Synthesis(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "34")

    # --- 0. The black hole returns ------------------------------------------------------------------------
    hole, stars = hero(scene, UP * 0.2, zoom=0.46, inclination=1.45)
    scene.play(stars.tween("presence", 1.0), hole.tween("presence", 1.0), run_time=2.0)
    play_in(scene, t, 1, hole.tween("inclination", 1.3), run_time=5.0)

    # --- 1–5. What it challenges --------------------------------------------------------------------------
    spec = (("cause & effect", cfg.LIGHT), ("time", cfg.FAR_CLOCK),
            ("information", cfg.INFO), ("quantum + gravity", cfg.QUANTUM),
            ("spacetime itself", cfg.WHITE))
    chips = None
    for k, (name, color) in enumerate(spec):
        beat(scene, t, k + 1)
        tag = chip(name, color, cfg.FONT["body"]).move_to(DOWN * 2.85)
        transition = fade_through(chips, tag) if chips is not None else FadeIn(tag, scale=0.9)
        play_in(scene, t, k + 2, transition, run_time=0.9)
        chips = tag

    # --- 6. Where our theories meet their limits ------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(chips), run_time=0.8)
    limits = chip("the limits of our theories", cfg.GOLD, cfg.FONT["body"]).move_to(DOWN * 3.1)
    scene.play(FadeIn(limits, shift=UP * 0.15), hole.tween("zoom", 0.52), run_time=1.4)
    play_in(scene, t, 7, hole.tween("inclination", 1.42), run_time=4.0)

    # --- 7. Perhaps spacetime emerges from quantum information ------------------------------------------------
    beat(scene, t, 7)
    blend = Knob(0.0)
    n = 11
    grid_pts = np.array([[x, y, 0.0] for y in np.linspace(-3.6, 3.6, n) for x in np.linspace(-7.2, 7.2, n)])
    jitter = np.random.default_rng(cfg.SEED + 340).normal(0, 0.45, grid_pts.shape) * np.array([1, 1, 0])

    def build() -> VGroup:
        p = grid_pts + jitter * (1 - blend.value)
        color = mu.mix(cfg.INFO, cfg.SPACETIME, blend.value)
        lines = VGroup()
        for i in range(n):
            for j in range(n):
                k = i * n + j
                if j + 1 < n:
                    lines.add(Line(p[k], p[k + 1], stroke_color=color, stroke_width=2, stroke_opacity=0.35))
                if i + 1 < n:
                    lines.add(Line(p[k], p[k + n], stroke_color=color, stroke_width=2, stroke_opacity=0.35))
        return lines

    web = live(VGroup(), build)
    web.set_z_index(-5)
    emerge = chip("emergent spacetime?", cfg.INFO, cfg.FONT["body"]).move_to(DOWN * 3.1)
    scene.play(FadeIn(web), fade_through(limits, emerge), stars.tween("presence", 0.3), run_time=1.2)
    play_in(scene, t, 8, blend.to(web, 1.0, rate_func=smooth), run_time=5.0)

    # --- 8. It may reveal what the universe itself is made of -------------------------------------------------
    beat(scene, t, 8)
    web.clear_updaters()
    scene.play(FadeOut(web), FadeOut(emerge), run_time=1.0)
    scene.wait(4.0)
    scene.play(hole.tween("zoom", 3.4, rate_func=rate_functions.ease_in_cubic), hole.tween("inclination", 1.5),
               hole.tween("disk", 0.0, rate_func=lambda a: smooth(max(a - 0.35, 0) / 0.65)),
               stars.tween("presence", 0.0), run_time=6.0)
    card = title_card("What Is a Black Hole Really?", "Where Space and Time Break Down").move_to(UP * 0.2)
    scene.play(FadeIn(card, scale=1.04), run_time=1.6)
    finish(scene, t, fill=lambda s: [card.animate(run_time=s).scale(1.03)])
