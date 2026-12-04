"""Scene 12 — a zoo of black holes. A logarithmic mass axis from a hundredth of
a Sun to ten billion Suns. Glowing bands rise in turn: stellar-mass (a few to
about a hundred Suns, gold), intermediate-mass (hundreds to hundreds of
thousands, cyan) and supermassive (hundreds of thousands to billions, purple),
each crowned by its own small lensed black hole, bigger for heavier classes.
An orange chip asks how supermassive ones grew so big so early. A dashed teal
band labelled "primordial — hypothetical" spans a wide range. Finally every
icon swells together under one purple chip: an event horizon.
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene12BlackHoleZoo(Scene):
    def construct(self) -> None:
        play_scene(self)


LO, HI, LENGTH, Y = -2, 10, 13.0, -1.5


def x_of(m: float) -> float:
    return -LENGTH / 2 + (np.log10(m) - LO) / (HI - LO) * LENGTH


def play_scene(scene: Scene) -> None:
    t = start(scene, "12")

    # --- 0. An astonishing range ----------------------------------------------------------------------------------
    axis = log_axis(LO, HI, LENGTH, at=[0, Y, 0], tick_every=2, label_size=30)
    unit = txt("mass (Suns)", cfg.FONT["small"], cfg.MUTED).move_to([-5.2, Y + 0.5, 0])
    scene.play(Create(axis[0]), FadeIn(axis[1]), FadeIn(unit), run_time=1.4)
    play_in(scene, t, 1, Wait(0.1), run_time=0.1)

    classes = []

    def add_class(name: str, lo: float, hi: float, color: str, zoom: float, upto: int) -> None:
        band = Rectangle(width=x_of(hi) - x_of(lo), height=0.6, stroke_color=color, stroke_width=3, fill_color=color,
                         fill_opacity=0.3).move_to([(x_of(lo) + x_of(hi)) / 2, Y + 0.45, 0])
        mid = np.sqrt(lo * hi)
        hole, _ = hero(scene, [x_of(mid), 1.6, 0], zoom=zoom, inclination=1.34, stars=False)
        label = txt(name, cfg.FONT["small"], color).move_to([x_of(mid), Y + 1.25, 0])
        fit_width(label, 3.2)
        scene.play(GrowFromEdge(band, LEFT), FadeIn(label), hole.tween("presence", 1.0), run_time=1.4)
        classes.append((band, label, hole))

    # --- 1. Stellar-mass ---------------------------------------------------------------------------------------
    beat(scene, t, 1)
    add_class("stellar", *pm.BH_CLASSES["stellar"], cfg.GOLD, 0.07, 2)
    play_in(scene, t, 2, Wait(0.1), run_time=0.1)

    # --- 2. Intermediate-mass ---------------------------------------------------------------------------------
    beat(scene, t, 2)
    add_class("intermediate", *pm.BH_CLASSES["intermediate"], cfg.CYAN, 0.1, 3)
    play_in(scene, t, 3, Wait(0.1), run_time=0.1)

    # --- 3. Supermassive; how so big, so early? -----------------------------------------------------------------
    beat(scene, t, 3)
    add_class("supermassive", *pm.BH_CLASSES["supermassive"], cfg.HORIZON, 0.16, 4)
    early = chip("so big, so early?", cfg.ORANGE, cfg.FONT["body"]).move_to([x_of(1e7), 3.4, 0])
    scene.wait(3.6)
    play_in(scene, t, 4, FadeIn(early, shift=DOWN * 0.15), run_time=0.8)

    # --- 4. Primordial: hypothetical ----------------------------------------------------------------------------
    beat(scene, t, 4)
    span = (10 ** -1.8, 10 ** 4.5)
    dashed = DashedVMobject(Rectangle(width=x_of(span[1]) - x_of(span[0]), height=0.42, stroke_color=cfg.INFO,
                                      stroke_width=3).move_to([(x_of(span[0]) + x_of(span[1])) / 2, Y - 1.05, 0]),
                            num_dashes=60)
    prim = txt("primordial — hypothetical", cfg.FONT["small"], cfg.INFO).next_to(dashed, DOWN, buff=0.18)
    scene.play(FadeOut(early), Create(dashed), FadeIn(prim), run_time=1.4)
    play_in(scene, t, 5, Indicate(prim, color=cfg.WHITE, scale_factor=1.04), run_time=1.0)

    # --- 5. One defining feature: an event horizon --------------------------------------------------------------
    beat(scene, t, 5)
    horizon = chip("event horizon", cfg.HORIZON, cfg.FONT["body"]).move_to(UP * 3.4)
    scene.play(FadeIn(horizon, shift=UP * 0.15),
               *[hole.tween("zoom", hole.zoom * 1.35, rate_func=there_and_back) for _, _, hole in classes], run_time=1.6)
    finish(scene, t, fill=lambda s: [hole.tween("inclination", 1.2, run_time=s) for _, _, hole in classes])
