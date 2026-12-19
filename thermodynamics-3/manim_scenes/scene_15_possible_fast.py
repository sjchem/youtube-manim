"""Scene 15 — Possible is not fast. A faceted cyan diamond and a stack of dark
graphite sheets, an arrow between them and ΔG ≈ −3 kJ mol⁻¹
(``pm.DIAMOND_DG``): "graphite is more stable". Then a diamond ring (a gold
band with the gem) and the question "why doesn't a diamond ring crumble into
pencil lead?". The hero: a projected 3D energy landscape (``landscape_stage``,
``pm.LANDSCAPE``, schematic) — a high valley ("diamond"), a tall mountain and
a deeper valley ("graphite") — with a glowing ball jiggling in the high
valley. A dashed line marks the diamond valley's level over the graphite valley, and a
teal arrow drops from it to the deeper floor: "lower: favourable". A gold
arrow measures the mountain from the ball's valley up to a dashed line at the
pass: "activation energy: enormous". The ball tries the climb twice and slides back: "at room
temperature: practically never". Last: "spontaneous ≠ fast", then "Gibbs
energy → direction" and "the barrier → speed: chemical kinetics".
"""

from manim_scenes.lesson_flow import *

L = pm.LANDSCAPE


class Scene15PossibleFast(Scene):
    def construct(self) -> None:
        play_scene(self)


def gem(at, size: float = 1.0) -> VGroup:
    """A faceted diamond outline."""
    w, top, mid = 1.2 * size, 0.38 * size, 0.0
    crown = [(-w / 2, mid), (-w / 3, top), (w / 3, top), (w / 2, mid)]
    tip = (0.0, -0.95 * size)
    outline = Polygon(*[np.array([x, y, 0]) for x, y in crown + [tip]], stroke_color=cfg.DIAMOND, stroke_width=4,
                      fill_color=cfg.DIAMOND, fill_opacity=0.25)
    facets = VGroup(*[Line(np.array([x, mid, 0]), np.array([*tip, 0]), stroke_color=cfg.DIAMOND, stroke_width=2,
                           stroke_opacity=0.7) for x in (-w / 6, w / 6)],
                    Line(np.array([-w / 2, mid, 0]), np.array([w / 2, mid, 0]), stroke_color=cfg.DIAMOND, stroke_width=2))
    return VGroup(outline, facets).move_to(at)


def graphite(at, size: float = 1.0) -> VGroup:
    """Three offset honeycomb sheets seen edge-on (schematic)."""
    sheets = VGroup()
    for k in range(3):
        row = VGroup(*[RegularPolygon(6, radius=0.2 * size, stroke_color=cfg.MUTED, stroke_width=2.5, fill_color=cfg.GRAPHITE,
                                      fill_opacity=0.8) for _ in range(5)]).arrange(RIGHT, buff=0.0)
        row.stretch(0.45, 1).shift(UP * k * 0.42 * size + RIGHT * (0.17 * size if k % 2 else 0))
        sheets.add(row)
    return sheets.move_to(at)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "15", "Possible is not fast")

    # --- 0. diamond → graphite is downhill --------------------------------------------------------------------------------------
    d = gem([-3.6, 0.4, 0], 1.6)
    g = graphite([3.6, 0.4, 0], 1.5)
    d_t = txt("diamond", cfg.FONT["body"], cfg.DIAMOND).next_to(d, DOWN, buff=0.35)
    g_t = txt("graphite", cfg.FONT["body"], cfg.MUTED).next_to(g, DOWN, buff=0.55)
    scene.play(FadeIn(d, scale=0.9), FadeIn(d_t), run_time=0.8)
    scene.play(FadeIn(g, scale=0.9), FadeIn(g_t), run_time=0.8)
    arrow = flow_arrow([-1.9, 0.4, 0], [1.9, 0.4, 0], cfg.GIBBS)
    scene.add(arrow)
    scene.play(arrow.arrow.grow_in(), run_time=0.8)
    dg = VGroup(eq(r"\Delta G \approx", cfg.FONT["section"], cfg.GIBBS),
                txt(f"{rd.signed(round(pm.DIAMOND_DG))} kJ mol⁻¹", cfg.FONT["section"], cfg.GIBBS)).arrange(RIGHT, buff=0.2)
    dg.next_to(arrow, UP, buff=0.4)
    scene.play(FadeIn(dg, shift=UP * 0.1), run_time=0.7)
    scene.wait(1.6)
    stable = txt("graphite is more stable", cfg.FONT["body"], cfg.WHITE).move_to([0, -2.7, 0])
    play_in(scene, t, 1, FadeIn(stable, shift=UP * 0.1), run_time=0.7)

    # --- 1. the ring question ----------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    arrow.arrow.clear_updaters()
    scene.play(*[FadeOut(m) for m in (g, g_t, arrow, dg, stable, d_t)], run_time=0.5)
    band = Annulus(inner_radius=1.05, outer_radius=1.3, fill_color=cfg.GOLD, fill_opacity=0.9, stroke_width=0).move_to([-3.6, -1.0, 0])
    band.stretch(0.55, 1)
    scene.play(d.animate.scale(0.55).move_to([-3.6, 0.05, 0]), FadeIn(band), run_time=0.8)
    ask = lines("why doesn't a diamond ring", "crumble into pencil lead?", size=cfg.FONT["section"]).move_to([2.4, 0.0, 0])
    ask[1].set_color(cfg.GOLD)
    play_in(scene, t, 2, FadeIn(ask, shift=LEFT * 0.1), run_time=0.8)

    # --- 2. the hero: a landscape with a mountain -----------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(ask), FadeOut(d), FadeOut(band), run_time=0.5)
    land, ln = landscape_stage(at=[-0.4, -0.5, 0], zoom=1.35, yaw=0.12, pitch=0.24)
    (xl, hl), (xr, hr) = L.left, L.right
    tag_d = Tag(txt("diamond", cfg.FONT["body"], cfg.DIAMOND), [xl, hl, 0], offset=UP * 1.3)
    tag_g = Tag(txt("graphite", cfg.FONT["body"], cfg.WHITE), [xr, hr, 0], offset=DOWN * 0.75)
    level = Segment([xr - 0.9, hl, 0.0], [xr + 0.9, hl, 0.0], cfg.DIAMOND, 3.0, 0.9)
    down = Vector([xr + 0.55, hl, 0.0], [xr + 0.55, hr + 0.05, 0.0], cfg.GIBBS, width=0.07, tip=0.26)
    fav = Tag(lines("lower:", "favourable", size=cfg.FONT["body"], color=cfg.GIBBS), [xr + 0.55, hl, 0], offset=DOWN * 0.3 + RIGHT * 2.5)
    land.add_body(level)
    land.add_overlay(tag_d, tag_g, down, fav)
    hidden(level, down, fav)
    show(scene, land, 1.0, *land.turn(yaw=0.3))
    sch = note("schematic").move_to([5.8, 3.1, 0])
    scene.play(FadeIn(sch), *land.turn(yaw=0.36), run_time=1.6)
    scene.wait(2.4)
    scene.play(*stage_fade(land, [level, down, fav], 1.0), run_time=0.8)
    play_in(scene, t, 3, *land.turn(yaw=0.42), run_time=3.0)

    # --- 3. the mountain: an enormous activation energy -------------------------------------------------------------------------
    beat(scene, t, 3)
    climb = Vector([xl - 0.75, hl, 0.0], [xl - 0.75, L.pass_height, 0.0], cfg.GOLD, width=0.07, tip=0.28)
    top = Segment([xl - 1.0, L.pass_height, 0.0], [0.0, L.pass_height, 0.0], cfg.GOLD, 3.0, 0.8)
    land.add_body(top)
    hidden(top)
    climb_t = Tag(lines("activation energy:", "enormous", size=cfg.FONT["body"], color=cfg.GOLD), [xl - 0.75, L.pass_height, 0],
                  offset=UP * 0.75 + LEFT * 0.4)
    land.add_overlay(climb, climb_t)
    hidden(climb, climb_t)
    scene.play(*stage_fade(land, [level, down, fav], 0.0), *stage_fade(land, [climb, climb_t, top], 1.0), run_time=0.8)
    for reach in (0.45, 0.6):
        scene.play(ln.climb.to(land, reach, rate_func=there_and_back), run_time=2.2)
    never = lines("at room temperature:", "practically never", size=cfg.FONT["body"]).move_to([4.7, 1.9, 0])
    never[1].set_color(cfg.WARNING)
    play_in(scene, t, 4, FadeIn(never, shift=UP * 0.1), run_time=0.7)

    # --- 4. spontaneous ≠ fast ------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(never), *stage_fade(land, [climb, climb_t, top, tag_d, tag_g], 0.0), land.anchor.animate.move_to([-3.2, -0.6, 0]),
               land.zoom_to(0.78), run_time=0.9)
    big = txt("spontaneous ≠ fast", cfg.FONT["section"], cfg.GOLD).move_to([3.5, 1.8, 0])
    rows = VGroup(VGroup(txt("Gibbs energy", cfg.FONT["body"], cfg.GIBBS), txt("→ direction", cfg.FONT["body"], cfg.WHITE)).arrange(RIGHT, buff=0.25),
                  VGroup(txt("the barrier", cfg.FONT["body"], cfg.GOLD), txt("→ speed", cfg.FONT["body"], cfg.WHITE)).arrange(RIGHT, buff=0.25))
    rows.arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([3.5, 0.0, 0])
    kin = txt("chemical kinetics", cfg.FONT["body"], cfg.MUTED).move_to([3.5, -1.6, 0])
    scene.play(FadeIn(big, scale=1.05), run_time=0.7)
    scene.wait(1.4)
    scene.play(FadeIn(rows[0], shift=UP * 0.1), run_time=0.6)
    scene.wait(1.2)
    scene.play(FadeIn(rows[1], shift=UP * 0.1), run_time=0.6)
    scene.wait(1.0)
    scene.play(FadeIn(kin, shift=UP * 0.1), run_time=0.6)
    finish(scene, t, land)
