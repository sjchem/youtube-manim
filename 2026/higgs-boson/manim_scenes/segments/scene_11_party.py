"""Sequence 11 — a celebrity at a party (an analogy, labelled as one). A room
seen from above, full of guests drawn as small dots. An unknown guest (grey)
walks straight across and the guests ignore them. Then a gold celebrity
enters: nearby guests are drawn in and crowd around (a live simulation in which
each guest within reach is pulled toward a spot beside the celebrity and drifts
home once left behind). The celebrity's path bends only gently: "hard to start,
stop and turn". The guests turn violet ("guests ↔ Higgs field"), and the
celebrity is "a strongly coupled particle". A red chip closes it: every analogy
breaks down if pushed too far.
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene11Party(Scene):
    def construct(self) -> None:
        play_scene(self)


class Crowd(VGroup):
    """Guests that crowd around a moving celebrity: each one inside ``reach`` springs toward its own seat on
    a ring around the celebrity; the others relax back to their home spot (all schematic)."""

    def __init__(self, homes: np.ndarray, rng: np.random.Generator, star: Callable[[], np.ndarray | None],
                 reach: float = 1.7) -> None:
        super().__init__()
        self.homes = homes
        self.pos = homes.copy()
        self.seats = rng.uniform(0, 2 * PI, len(homes))
        self.rings = rng.uniform(0.45, 0.95, len(homes))
        self.star, self.reach = star, reach
        self.phase = rng.uniform(0, 2 * PI, len(homes))
        self.clock = 0.0
        self.presence, self.violet = Knob(0.0), Knob(0.0)   # tween these; never .animate a live group
        tints = [cfg.WHITE, cfg.CYAN, cfg.ROSE, cfg.GOLD, cfg.MUTED]
        self.tints = [ManimColor(tints[k % len(tints)]) for k in range(len(homes))]
        for k, p in enumerate(homes):
            self.add(Dot([p[0], p[1], 0], radius=0.11, color=self.tints[k], fill_opacity=0.0))
        self.add_updater(Crowd.step)

    def step(self, dt: float) -> None:
        self.clock += dt
        s = self.star()
        jiggle = 0.03 * np.stack([np.sin(1.7 * self.clock + self.phase), np.cos(1.3 * self.clock + self.phase)], axis=1)
        target = self.homes + jiggle
        if s is not None:
            d = np.linalg.norm(self.homes - s[:2], axis=1)
            near = d < self.reach
            seat = s[:2] + self.rings[:, None] * np.stack([np.cos(self.seats), np.sin(self.seats)], axis=1)
            target = np.where(near[:, None], seat, target)
        self.pos += (target - self.pos) * min(1.0, 3.2 * dt)
        violet = ManimColor(cfg.HIGGS)
        for dot, p, tint in zip(self.submobjects, self.pos, self.tints):
            dot.move_to([p[0], p[1], 0])
            dot.set_fill(interpolate_color(tint, violet, self.violet.value), opacity=0.9 * self.presence.value)


def play_scene(scene: Scene) -> None:
    t = start(scene, "11")

    # --- 0. A crowded room ---------------------------------------------------------------------------------------------------
    note = chip("an analogy", cfg.MUTED, cfg.FONT["label"]).move_to(UP * 3.55 + RIGHT * 5.2)
    floor = RoundedRectangle(width=13.6, height=5.5, corner_radius=0.3, stroke_color=cfg.STEEL, stroke_width=3,
                             fill_color=cfg.PANEL, fill_opacity=0.5).move_to(UP * 0.05)
    rng = np.random.default_rng(cfg.SEED + 11)
    cols, rows = 15, 6
    homes = np.array([[-6.1 + 12.2 * (i + 0.5) / cols + rng.uniform(-0.25, 0.25),
                       -2.5 + 5.0 * (j + 0.5) / rows + rng.uniform(-0.2, 0.2)] for j in range(rows) for i in range(cols)])
    star_at = {"p": None}
    crowd = Crowd(homes, rng, lambda: star_at["p"])
    scene.play(FadeIn(floor), FadeIn(note), run_time=0.8)
    scene.add(crowd)
    play_in(scene, t, 1, crowd.presence.to(crowd, 1.0), run_time=1.6)

    # --- 1. An unknown guest crosses easily ----------------------------------------------------------------------------------
    beat(scene, t, 1)
    walker = token("", 0.24, glow=0.3, color=cfg.STEEL).move_to(LEFT * 7.0 + DOWN * 0.6)
    walk = Knob(0.0)
    walker.add_updater(lambda m: m.move_to([-7.0 + 14.0 * walk.value, -0.6, 0]))
    unknown = txt("unknown guest", cfg.FONT["label"], cfg.STEEL).move_to(UP * 3.55 + LEFT * 4.2)
    scene.add(walker)
    scene.play(FadeIn(unknown), walk.to(walker, 0.45, rate_func=linear), run_time=2.2)
    play_in(scene, t, 2, walk.to(walker, 1.0, rate_func=linear), run_time=2.4)

    # --- 2. A celebrity arrives ------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    walker.clear_updaters()
    scene.remove(walker)
    star = token("★", 0.36, glow=0.8, symbol=r"\star", color=cfg.GOLD)
    go = Knob(0.0)

    def star_path(u: float) -> np.ndarray:
        x = -6.6 + 9.6 * u
        y = 0.2 + 1.2 * np.clip(u - 0.55, 0, 1) ** 2   # tries to turn upward: a very gentle bend
        return np.array([x, y, 0.0])

    def follow(m):
        star_at["p"] = star_path(go.value)
        m.move_to(star_at["p"])

    star.add_updater(follow)
    celeb = txt("a celebrity", cfg.FONT["label"], cfg.GOLD).move_to(UP * 3.55 + LEFT * 4.2)
    scene.play(fade_through(unknown, celeb), FadeIn(star), run_time=0.8)
    scene.remove(unknown)
    scene.play(go.to(star, 0.45, rate_func=smooth), run_time=4.2)
    hard = chip("hard to start, stop and turn", cfg.GOLD, cfg.FONT["label"]).move_to(DOWN * 3.2)
    scene.play(FadeIn(hard, shift=UP * 0.1), go.to(star, 0.6, rate_func=linear), run_time=1.6)
    play_in(scene, t, 3, go.to(star, 0.8, rate_func=smooth), run_time=3.0)

    # --- 3. Guests ↔ field, celebrity ↔ strongly coupled particle -----------------------------------------------------------
    beat(scene, t, 3)
    field = txt("guests ↔ the Higgs field", cfg.FONT["label"], cfg.HIGGS).move_to(UP * 3.55 + LEFT * 3.4)
    scene.play(FadeOut(celeb), FadeOut(hard), crowd.violet.to(crowd, 1.0), run_time=1.0)
    scene.play(FadeIn(field, shift=DOWN * 0.1), run_time=0.7)
    coupled = chip("celebrity ↔ a strongly coupled particle", cfg.GOLD, cfg.FONT["label"]).move_to(DOWN * 3.2)
    play_in(scene, t, 4, FadeIn(coupled, shift=UP * 0.1), go.to(star, 0.92, rate_func=smooth), run_time=1.6)

    # --- 4. Every analogy breaks somewhere -------------------------------------------------------------------------------------
    beat(scene, t, 4)
    breaks = chip("useful, but it breaks if pushed too far", cfg.RED, cfg.FONT["label"]).move_to(DOWN * 3.2)
    scene.play(fade_through(coupled, breaks), run_time=0.9)
    scene.remove(coupled)
    finish(scene, t, fill=lambda s: [go.to(star, 1.0, rate_func=smooth)])
    star.clear_updaters()
    crowd.clear_updaters()
