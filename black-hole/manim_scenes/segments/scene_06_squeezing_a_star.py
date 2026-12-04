"""Scene 06 — squeezing a star. Two idealized spatial embedding diagrams side by side,
each the equatorial *space* slice of a star of the same mass: a gold
spherical cap inside the star (uniform density) joined smoothly to Flamm's
cyan paraboloid outside. A chip says "same mass". Green dashed rings mark the
region outside both stars, where the two geometries are identical. The right
star is squeezed live — its radius shrinks toward the Schwarzschild radius,
its glowing core shrinks and brightens, and its well plunges far deeper than
its twin's. At the critical size the star vanishes into a purple ring at
r = r_s: spacetime has grown a boundary. The pair slowly turns. The shrinking sequence is a compaction illustration,
not a dynamical stellar-collapse simulation. Gold core markers remain visible
over the wireframe. Both wells fit within the frame, with the "deeper" arrow
and label below the right-hand well.
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene06SqueezingAStar(Scene):
    def construct(self) -> None:
        play_scene(self)


R_MAX = 8.0
K = 0.42          # world units per r_s


def star_well(stage: Stage, cx: float, radius: Knob, *, spokes: int = 44) -> SimpleNamespace:
    """Interior cap (gold) and exterior Flamm surface (cyan) of a star whose radius follows ``radius``."""
    a = np.linspace(0, 2 * np.pi, spokes + 1)
    u_out = np.linspace(0, 1, 15) ** 1.7
    u_in = np.linspace(0.04, 1, 7)

    def heights(r: np.ndarray) -> np.ndarray:
        R = radius.value
        return K * (pm.star_embedding(r, R) - pm.star_embedding(np.array([R_MAX]), R)[0])

    def grid(region: str):
        def make() -> np.ndarray:
            R = radius.value
            r = (R + (R_MAX - R) * u_out) if region == "out" else R * u_in
            Rg, A = np.meshgrid(r, a, indexing="ij")
            return np.stack([cx + K * Rg * np.cos(A), heights(Rg), K * Rg * np.sin(A)], axis=-1)
        return make

    def heat() -> np.ndarray:
        R = radius.value
        r = R + (R_MAX - R) * u_out
        h = heights(r)
        return np.repeat(np.clip(-h / 2.6, 0, 1)[:, None] ** 1.3, spokes + 1, axis=1)

    outside = Mesh(grid("out"), cfg.SPACETIME, heat=heat, width=2.0, opacity=0.85)
    inside = Mesh(grid("in"), cfg.STAR_SURFACE, heat=None, width=2.2, opacity=0.9)
    outside.keep_in_frame = inside.keep_in_frame = True
    bottom = lambda: np.array([cx, float(heights(np.array([0.0]))[0]) + 0.16 + 0.07 * radius.value, 0.0])  # noqa: E731
    core = Ball(bottom, 0.3, cfg.STAR_CORE)
    core.bias = 20.0  # visible mass cue in this idealized embedding diagram
    glow = Halo(core, cfg.GOLD, reach=2.6, layers=40, peak=0.12)
    glow.bias = 19.0
    stage.add_body(outside, inside, glow, core)
    return SimpleNamespace(outside=outside, inside=inside, core=core, glow=glow, heights=heights)


def play_scene(scene: Scene) -> None:
    t = start(scene, "06")
    left_R, right_R = Knob(4.0), Knob(4.0)
    stage = Stage(UP * 1.0, zoom=0.94, yaw=0.0, pitch=0.36, sway=0.025)
    big = star_well(stage, -3.9, left_R)
    small = star_well(stage, 3.9, right_R)

    # --- 0. Same mass, different sizes ------------------------------------------------------------------------
    show(scene, stage, 1.2)
    same = chip("same mass", cfg.WHITE, cfg.FONT["section"]).move_to(DOWN * 3.1)
    scene.play(FadeIn(same, shift=UP * 0.15), set_attr(stage, small.core, "radius", 0.22), run_time=1.0)
    play_in(scene, t, 1, right_R.to(stage, 2.6, rate_func=smooth), run_time=2.0)

    # --- 1. Identical outside ----------------------------------------------------------------------------------
    beat(scene, t, 1)
    rings = []
    for cx, knob in ((-3.9, left_R), (3.9, right_R)):
        well = big if cx < 0 else small
        ring = Curve(lambda cx=cx, well=well: np.array([[cx + K * 4.6 * np.cos(u), float(well.heights(np.array([4.6]))[0]),
                                                         K * 4.6 * np.sin(u)] for u in np.linspace(0, 2 * np.pi, 80)]),
                     cfg.GREEN, width=4, dashed=True)
        ring.presence = 0.0
        stage.add_body(ring)
        rings.append(ring)
    same_out = chip("identical outside", cfg.GREEN, cfg.FONT["section"]).move_to(DOWN * 3.1)
    scene.play(*[stage.fade(r, 1.0) for r in rings], fade_through(same, same_out), run_time=1.2)
    play_in(scene, t, 2, *stage.turn(yaw=0.12), run_time=2.0)

    # --- 2. Closer to all that mass -------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(right_R.to(stage, 1.8, rate_func=smooth), set_attr(stage, small.core, "radius", 0.17),
               FadeOut(same_out), run_time=3.0)
    deeper = VecArrow(RIGHT * 6.8 + DOWN * 0.4, RIGHT * 6.8 + DOWN * 2.7, cfg.WARNING, width=0.08)
    deeper_tag = txt("deeper", cfg.FONT["body"], cfg.WARNING).next_to(deeper.body, LEFT, buff=0.25)
    play_in(scene, t, 3, deeper.grow_in(), FadeIn(deeper_tag), run_time=1.0)

    # --- 3. Keep squeezing --------------------------------------------------------------------------------------
    beat(scene, t, 3)
    deeper.clear_updaters()
    scene.play(FadeOut(deeper), FadeOut(deeper_tag), run_time=0.4)
    play_in(scene, t, 4, right_R.to(stage, 1.18, rate_func=smooth), set_attr(stage, small.core, "radius", 0.12),
            stage.fade(rings[1], 0.4), run_time=4.6)

    # --- 4. A boundary appears ------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(right_R.to(stage, 1.02, rate_func=smooth), run_time=1.6)
    horizon = Curve(lambda: np.array([[3.9 + K * np.cos(u), float(small.heights(np.array([1.0]))[0]), K * np.sin(u)]
                                      for u in np.linspace(0, 2 * np.pi, 60)]), cfg.HORIZON, width=6)
    horizon.presence = 0.0
    stage.add_body(horizon)
    scene.play(stage.fade(small.inside, 0.0), stage.fade(small.core, 0.0), stage.fade(small.glow, 0.0),
               stage.fade(horizon, 1.0), run_time=1.4)
    boundary = chip("event horizon", cfg.HORIZON, cfg.FONT["body"]).move_to(DOWN * 3.1)
    play_in(scene, t, 5, FadeIn(boundary, shift=UP * 0.15), run_time=0.8)

    # --- 5. Hidden in Einstein's equations ---------------------------------------------------------------------
    beat(scene, t, 5)
    finish(scene, t, stage, drift=0.5)
