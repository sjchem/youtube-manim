"""Scene 11 — Einstein's equation. The rule 1240 / 400 = 3.1 eV becomes a tall
violet bar. The coral price, 2.14 eV, is cut from it, and a green piece of 0.96 eV
is left, which lands beside the orange hill of 0.96 V at the same height. The
pieces get their names: K_max = hν − φ. Electrons from deeper inside come out with
less. Three short rows then explain what each knob does.
"""

from manim_scenes.photo_props import *

CS, VIO = pm.CAESIUM, pm.VIOLET
K = pm.k_max(VIO.nm)
UNIT = 1.75                     # screen units for one electron volt
BASE = -2.75


class Scene11EinsteinsEquation(Scene):
    def construct(self) -> None:
        play_scene(self)


def bar(x: float, lo: float, hi: float, color: str, width: float = 1.35) -> Rectangle:
    """A solid energy bar from ``lo`` to ``hi`` eV."""
    return Rectangle(width=width, height=UNIT * (hi - lo), stroke_color=mu.mix(color, cfg.WHITE, 0.4), stroke_width=2.5, fill_color=color,
                     fill_opacity=0.92).move_to([x, BASE + UNIT * (hi + lo) / 2, 0])


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "11", "Einstein's equation")
    hue = rgb_hex(VIO.nm)

    # --- 0. the rule -----------------------------------------------------------------------------------------------------------
    rule = eq([r"{1240", r"\over", r"\text{wavelength in nm}}", "=", r"\text{photon energy in eV}"], cfg.FONT["small"]).move_to([0, 1.1, 0])
    cue(scene, t, 2.4)
    scene.play(FadeIn(rule), run_time=0.8)
    sum_ = eq([r"{1240", r"\over", rf"{fx(VIO.nm)}}}", "=", fx(VIO.photon, 1), r"\ \text{eV}"], cfg.FONT["section"]).move_to([0, -1.2, 0])
    sum_[2].set_color(hue)
    sum_[4:].set_color(hue)
    cue(scene, t, beat_time(scene, 1) - 5.6)
    scene.play(FadeIn(sum_, shift=UP * 0.1), run_time=0.8)
    cue(scene, t, beat_time(scene, 1) - 0.55)
    scene.play(FadeOut(rule), FadeOut(sum_), run_time=0.5)

    # --- 1. pay the price, keep the rest -------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    floor = Line([-6.6, BASE, 0], [6.6, BASE, 0], stroke_color=cfg.MUTED, stroke_width=3)
    whole = bar(-4.8, 0, VIO.photon, hue)
    whole_n = txt(f"{fx(VIO.photon, 2)} eV", cfg.FONT["small"], cfg.WHITE).next_to(whole, UP, buff=0.18)
    scene.play(FadeIn(floor), GrowFromEdge(whole, DOWN), FadeIn(whole_n), run_time=0.8)
    price = bar(-1.9, 0, CS.phi, cfg.PRICE)
    rest = bar(-1.9, CS.phi, VIO.photon, cfg.KINETIC)
    price_n = txt(f"{fx(CS.phi, 2)} eV", cfg.FONT["small"], cfg.BG).move_to(price)
    price_n.set_stroke(width=0, background=True)
    price_n[:].set_color(cfg.WHITE)
    fit_width(price_n, 1.2)
    guide = dashed_path(whole.get_corner(UR), rest.get_corner(UL), cfg.MUTED, 3, 0.7)
    scene.play(TransformFromCopy(whole, price), FadeIn(price_n, rate_func=late(0.4)), run_time=1.0)
    rest_n = txt(f"{fx(K, 2)} eV", cfg.FONT["small"], cfg.KINETIC).next_to(rest, UP, buff=0.18)
    cue(scene, t, beat_time(scene, 1) + 3.6)
    scene.play(FadeIn(guide), TransformFromCopy(whole, rest), run_time=1.0)
    scene.play(FadeIn(rest_n), run_time=0.5)
    runner = glow_dot(rest.get_right() + RIGHT * 0.2, cfg.ELECTRON, 0.15)
    play_in(scene, t, 2, runner.animate(rate_func=rush_into).move_to([7.0, 3.2, 0]).set_opacity(0), run_time=1.6)
    scene.remove(runner)

    # --- 2. the same height as the hill -------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hill = Polygon([0.8, BASE, 0], [4.6, BASE, 0], [4.6, BASE + UNIT * K, 0], stroke_color=cfg.VOLTS, stroke_width=4, fill_color=cfg.VOLTS, fill_opacity=0.25)
    low_rest = rest.copy()
    scene.play(Create(hill), low_rest.animate.move_to([5.6, BASE + UNIT * K / 2, 0]), run_time=1.2)
    level = dashed_path([4.2, BASE + UNIT * K, 0], [6.5, BASE + UNIT * K, 0], cfg.WHITE, 3.5, 0.9)
    hill_n = txt(f"{fx(pm.TUBE.v0, 2)} V", cfg.FONT["body"], cfg.VOLTS).move_to([5.75, BASE + UNIT * K + 0.45, 0])
    scene.play(Create(level), FadeIn(hill_n), run_time=0.7)
    ball = glow_dot([0.8, BASE + 0.18, 0], cfg.ELECTRON, 0.14)
    play_in(scene, t, 3, ball.animate(rate_func=rush_from).move_to([4.5, BASE + UNIT * K + 0.14, 0]), run_time=1.5)

    # --- 3. names -------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(hill, low_rest, level, hill_n, ball)), run_time=0.4)
    n1 = eq(r"h\nu", cfg.FONT["section"], mu.mix(hue, cfg.WHITE, 0.45)).next_to(whole, LEFT, buff=0.3)
    n2 = eq(r"\phi", cfg.FONT["section"], cfg.PRICE).next_to(price, RIGHT, buff=0.35)
    n3 = eq(r"K_{\max}", cfg.FONT["section"], cfg.KINETIC).next_to(rest, RIGHT, buff=0.35)
    cue(scene, t, beat_time(scene, 3) + 4.2)
    scene.play(FadeIn(n1), run_time=0.45)
    scene.play(FadeIn(n2), run_time=0.45)
    law = eq(["h", r"\nu", "-", r"\phi", "=", r"K_{\max}"], cfg.FONT["title"])
    law[0:2].set_color(mu.mix(hue, cfg.WHITE, 0.45))
    law[3].set_color(cfg.PRICE)
    law[5].set_color(cfg.KINETIC)
    law = boxed(law, cfg.GOLD).move_to([4.1, 1.6, 0])
    scene.play(FadeIn(n3), run_time=0.45)
    volt = eq([r"K_{\max}", "=", "e", "V_0"], cfg.FONT["section"]).move_to([4.1, -0.3, 0])
    paint(volt, {0: cfg.KINETIC, 3: cfg.VOLTS})
    scene.play(FadeIn(law, shift=UP * 0.1), run_time=0.9)
    play_in(scene, t, 4, FadeIn(volt), run_time=0.7)

    # --- 4. why the largest -------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    top_y = 0.35
    metal = VGroup(Rectangle(width=12.4, height=3.3, stroke_width=0, fill_color=cfg.CAESIUM, fill_opacity=0.16).move_to([0, top_y - 1.65, 0]),
                   Line([-6.2, top_y, 0], [6.2, top_y, 0], stroke_color=cfg.CAESIUM, stroke_width=7))
    scene.play(FadeIn(metal), run_time=0.5)
    depths = (0.15, 0.9, 1.6, 2.35)
    keep = (1.0, 0.72, 0.45, 0.2)
    xs = (-4.8, -1.8, 1.2, 4.2)
    go = Knob(0.0)

    def climbers() -> VGroup:
        out = VGroup()
        for x, d, k in zip(xs, depths, keep):
            s = go() * (d + 2.6 * np.sqrt(k) + 0.0)
            y = top_y - d + s
            out.add(polyline([[x, top_y - d, 0], [x, max(y, top_y - d + 1e-3), 0]], cfg.ELECTRON, 3, 0.45), glowing_dots(np.array([[x, y, 0]]), cfg.ELECTRON, 0.13))
        return out
    crowd = ghost(scene, climbers)
    scene.play(crowd.fade_to(1.0), run_time=0.4)
    scene.play(go.to(crowd, 1.0, rate_func=smooth), run_time=3.2)
    fastest = txt("fastest", cfg.FONT["small"], cfg.KINETIC).move_to([xs[0] + 1.25, 2.95, 0])
    slower = txt("deeper start, slower", cfg.FONT["small"], cfg.WHITE).move_to([3.4, 2.95, 0])
    scene.play(FadeIn(fastest), run_time=0.5)
    play_in(scene, t, 5, FadeIn(slower), run_time=0.5)

    # --- 5. every knob ---------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    rows = [
        ("brighter", "more photons", "more electrons", cfg.WHITE, cfg.CURRENT),
        ("bluer", "higher photon energy", "faster electrons", cfg.ELECTRON, cfg.KINETIC),
        ("too red", "too little energy", "nothing at all", cfg.RED, cfg.RED),
    ]
    table = VGroup()
    for k, (a, b, c, ca, cc) in enumerate(rows):
        y = 1.9 - 1.75 * k
        back = panel(14.0, 1.3).move_to([0, y, 0])
        cells = [
            txt(a, cfg.FONT["body"], ca).move_to([-5.1, y, 0]),
            txt(b, cfg.FONT["small"], cfg.WHITE).move_to([-0.5, y, 0]),
            txt(c, cfg.FONT["body"], cc).move_to([4.6, y, 0]),
        ]
        table.add(VGroup(back, *cells))
    times = (1.6, 5.8, 9.6)
    for row, at in zip(table, times):
        cue(scene, t, beat_time(scene, 5) + at)
        scene.play(FadeIn(row[0]), FadeIn(row[1]), run_time=0.4)
        scene.play(FadeIn(row[2], shift=RIGHT * 0.15), run_time=0.45)
        scene.play(FadeIn(row[3], shift=RIGHT * 0.15), run_time=0.45)
    finish(scene, t, fill=lambda s: [LaggedStart(*[r[3].animate(rate_func=there_and_back).scale(1.08) for r in table], lag_ratio=0.3)])
