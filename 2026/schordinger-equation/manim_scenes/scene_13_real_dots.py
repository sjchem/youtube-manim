"""Scene 13 — Real quantum dots. A lump of cadmium selenide falls by 1.74 eV, deep red.
A dot shrinks beside a column: the deep-red part stays, the part added by squeezing
grows. Then the absorption-based sizing curve, with real crystals at 6.2 nm (red) and 2.1 nm
(blue). The simple box, dashed, runs too high for the smallest dots; in the inset the
wave leaks a little way into walls that are not perfect.
"""

from manim_scenes.sch_props import *

FOOT, PER_EV = -2.75, 2.15             # the column: 0 eV, units per eV
BULK_RED = pm.colour(700)              # the 1.74 eV light (713 nm) at the edge of sight
SX, SY = 1.95, 1.90                    # the graph: units per nm, units per eV
X0, Y0 = -8.4, -5.70                   # screen place of 0 nm and 0 eV


class Scene13RealDots(Scene):
    def construct(self) -> None:
        play_scene(self)


def gx(size) -> np.ndarray:
    return X0 + SX * np.asarray(size, dtype=float)


def gy(energy) -> np.ndarray:
    return Y0 + SY * np.asarray(energy, dtype=float)


def lump() -> tuple[np.ndarray, list]:
    """A rough, many-sided piece of crystal."""
    a = np.linspace(0, 2 * np.pi, 7, endpoint=False)
    r = np.array([1.5, 1.75, 1.35, 1.65, 1.8, 1.4, 1.6])
    ring = lambda y, k, turn, dx: np.column_stack([k * r * np.cos(a + turn) + dx, np.full(7, y), k * r * np.sin(a + turn)])
    rings = [ring(-1.15, 0.55, 0.0, -0.1), ring(-0.25, 1.0, 0.12, 0.0), ring(0.55, 0.86, 0.2, 0.05), ring(1.15, 0.42, 0.3, 0.2)]
    faces = [[7 * j + k, 7 * j + (k + 1) % 7, 7 * j + 7 + (k + 1) % 7, 7 * j + 7 + k] for j in range(3) for k in range(7)]
    return np.vstack(rings), faces + [list(range(7)), list(range(21, 28))]


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "13")
    clock = Clock(scene)

    # --- 0. a fall of its own, and the rest ----------------------------------------------------------------------
    s = Stage(at=[-3.9, 0.35, 0], zoom=1.25, yaw=0.2, pitch=0.35, distance=18, spin=0.0)
    s.add_body(Solid(*lump(), "#7A3038"))
    aura = picture(scene, lambda px: glow_pixels(BULK_RED, px, 2.0, 0.55), 8.4, [-3.9, 0.35, 0], px=300)
    show(scene, s, 0.8, *s.turn(yaw=0.5, rate_func=linear))
    cue(scene, t, 3.2)
    big = txt("a big piece", cfg.FONT["body"], cfg.MUTED).move_to([-3.9, -3.2, 0])
    scene.play(FadeIn(big), *s.turn(yaw=0.9, rate_func=linear), run_time=1.6)
    size, rest = Knob(pm.RED.size), Knob(0.0)
    cx = 2.6

    def column() -> VGroup:
        top = FOOT + PER_EV * pm.BULK_GAP
        extra = PER_EV * pm.squeeze(size()) * rest()
        out = VGroup(Line([cx - 1.5, FOOT, 0], [cx + 1.5, FOOT, 0], stroke_color=cfg.MUTED, stroke_width=7),
                     Rectangle(width=1.3, height=top - FOOT, stroke_width=0, fill_color=BULK_RED, fill_opacity=0.62).move_to([cx, (FOOT + top) / 2, 0]),
                     Line([cx - 0.65, top, 0], [cx + 0.65, top, 0], stroke_color=BULK_RED, stroke_width=6))
        if extra > 0.01:
            hue = light(pm.dot_wavelength(size()))
            out.add(Rectangle(width=1.3, height=extra, stroke_width=0, fill_color=hue, fill_opacity=0.92).move_to([cx, top + extra / 2, 0]))
        return out
    bar = ghost(scene, column)
    cue(scene, t, 5.6)
    scene.play(bar.fade_to(1.0), aura.fade_to(1.0), *s.turn(yaw=1.3, rate_func=linear), run_time=1.0)
    own = VGroup(txt("its own fall", cfg.FONT["body"], cfg.WHITE), txt(f"{fx(pm.BULK_GAP, 2)} eV", cfg.FONT["section"], BULK_RED)).arrange(DOWN, buff=0.2).move_to([5.6, FOOT + PER_EV * pm.BULK_GAP / 2, 0])
    scene.play(FadeIn(own), *s.turn(yaw=1.6, rate_func=linear), run_time=0.8)
    cue(scene, t, 9.9)
    hide(scene, s, 0.6, FadeOut(big), aura.fade_to(0.0))
    hue = lambda: light(pm.dot_wavelength(size()))
    dot = picture(scene, lambda px: crystal_pixels(size(), mu.view_rotation(0.3 * clock(), 0.35), px, 4.3, glow=hue(), shine=0.8), 7.4, [-3.9, 0.35, 0], px=460)
    added = txt("squeezing", cfg.FONT["body"], cfg.WALL).move_to([5.6, FOOT + PER_EV * (pm.BULK_GAP + 0.45), 0])
    scene.play(dot.fade_to(1.0), rest.to(bar, 1.0), FadeIn(added, rate_func=late(0.5)), run_time=1.0)
    play_in(scene, t, 1, size.to(dot, pm.BLUE.size, rate_func=smooth), run_time=3.8)

    # --- 1. measured in the laboratory ---------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, clock.motor, run_time=0.5)
    left, low = gx(1.5), gy(1.55)
    frame = VGroup(Arrow([left, low, 0], [gx(7.3), low, 0], buff=0, color=cfg.MUTED, stroke_width=5, max_tip_length_to_length_ratio=0.03),
                   Arrow([left, low, 0], [left, gy(4.75), 0], buff=0, color=cfg.MUTED, stroke_width=5, max_tip_length_to_length_ratio=0.05))
    marks = VGroup(*[VGroup(Line([gx(n), low - 0.1, 0], [gx(n), low + 0.1, 0], stroke_color=cfg.MUTED, stroke_width=4), tick_label(str(n), [gx(n), low - 0.42, 0], cfg.WALL)) for n in (2, 4, 6)])
    names = VGroup(txt("size (nm)", cfg.FONT["small"], cfg.WALL).move_to([gx(7.0) + 0.1, low + 0.42, 0]), txt("fall", cfg.FONT["body"], cfg.TOTAL).move_to([left - 0.75, gy(4.6), 0]))
    scene.play(FadeIn(frame), FadeIn(marks), FadeIn(names), run_time=0.7)
    sizes = np.linspace(6.9, 1.95, 90)
    pieces = VGroup(*[Line([gx(a), gy(pm.dot_gap(a)), 0], [gx(b), gy(pm.dot_gap(b)), 0], stroke_color=light(pm.dot_wavelength(a)), stroke_width=13) for a, b in zip(sizes[:-1], sizes[1:])])
    scene.play(LaggedStart(*[FadeIn(p) for p in pieces], lag_ratio=0.06), run_time=2.6)
    measured = txt("absorption fit", cfg.FONT["small"], cfg.WHITE).move_to([gx(5.0), gy(1.78), 0])
    scene.play(FadeIn(measured), run_time=0.4)
    gems = [picture(scene, lambda px, d=d: crystal_pixels(d.size, mu.view_rotation(0.3 * clock() + d.nm, 0.35), px, 4.3, glow=light(d.nm), shine=0.75), 3.5, [gx(d.size) + dx, gy(d.gap) + dy, 0], px=240)
            for d, dx, dy in ((pm.RED, 0.0, 1.55), (pm.BLUE, 1.35, 0.55))]
    spots = [glow_dot([gx(d.size), gy(d.gap), 0], light(d.nm), 0.15) for d in (pm.RED, pm.BLUE)]
    tags = [txt(f"about {round(d.size)} nm", cfg.FONT["body"], light(d.nm)).move_to(at) for d, at in ((pm.RED, [gx(6.2), gy(pm.RED.gap) + 3.5, 0]), (pm.BLUE, [gx(2.1) + 3.6, gy(pm.BLUE.gap) + 0.55, 0]))]
    for k, at in enumerate((4.4, 6.3)):
        cue(scene, t, beat_time(scene, 1) + at)
        play_in(scene, t, 2, gems[k].fade_to(1.0), FadeIn(spots[k]), FadeIn(tags[k]), run_time=0.7)

    # --- 2. the simple box exaggerates ---------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(*[g.fade_to(0.0) for g in gems], *[FadeOut(x) for x in tags], run_time=0.5)
    fine = np.linspace(6.9, 2.1, 150)
    box = DashedVMobject(polyline(np.column_stack([gx(fine), gy([pm.brus(v) for v in fine]), 0 * fine]), cfg.WHITE, 7), num_dashes=44)
    scene.play(Create(box), run_time=2.0)
    simple = txt("simple box", cfg.FONT["body"], cfg.WHITE).move_to([gx(2.65) + 1.55, gy(4.05), 0])
    scene.play(FadeIn(simple), run_time=0.4)
    gap = DoubleArrow([gx(2.1), gy(pm.BLUE.gap) + 0.15, 0], [gx(2.1), gy(pm.brus(2.1)) - 0.12, 0], buff=0, color=cfg.WARNING, stroke_width=8, max_tip_length_to_length_ratio=0.12)
    cue(scene, t, beat_time(scene, 2) + 4.4)
    scene.play(GrowFromCenter(gap), run_time=0.6)
    soft = Knob(0.0)
    bx, by, half = 4.35, 1.15, 1.15

    def leaking() -> VGroup:
        x = np.linspace(-2.05, 2.05, 240)
        hard = np.where(np.abs(x) < 1, np.cos(np.pi * x / 2), 0.0)
        y = by + 1.5 * (hard * (1 - soft()) + pm.SOFT_BOX.wave(x) * soft())
        out = VGroup()
        for side in (-1, 1):
            out.add(Rectangle(width=1.2, height=2.9, stroke_width=0, fill_color=cfg.WALL, fill_opacity=0.26).move_to([bx + side * (half + 0.6), by + 0.95, 0]),
                    Line([bx + side * half, by - 0.5, 0], [bx + side * half, by + 2.4, 0], stroke_color=cfg.WALL, stroke_width=6))
        return out.add(Line([bx - half, by, 0], [bx + half, by, 0], stroke_color=cfg.TOTAL, stroke_width=4, stroke_opacity=0.7), wave(bx + half * x, y, by, cfg.ELECTRON, 7, 0.3))
    inset = ghost(scene, leaking)
    cue(scene, t, beat_time(scene, 2) + 6.8)
    scene.play(inset.fade_to(1.0), run_time=0.6)
    leak = txt("leaks out a little", cfg.FONT["body"], cfg.ELECTRON).move_to([bx, by - 0.98, 0])
    cue(scene, t, beat_time(scene, 2) + 9.4)
    scene.play(soft.to(inset, 1.0), FadeIn(leak, rate_func=late(0.4)), run_time=1.6)
    finish(scene, t, fill=lambda left_: [soft.to(inset, 0.25, rate_func=there_and_back)])
