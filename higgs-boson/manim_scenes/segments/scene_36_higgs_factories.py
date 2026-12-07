"""Sequence 36 — Higgs factories. The LHC ring returns in projected 3D with its
counter-rotating bunches: "the next machines". Four fixed side callouts name the detectors, with thin leaders following their barrels; no names sit in the particle animation. The High-Luminosity LHC, "≈ 2030":
violet Higgs beads start popping up at the collision points, first a few, then
many, "more collisions, more Higgs bosons". A Higgs factory: an electron and a
positron fly in and collide cleanly; out come a Higgs and a Z, "clean collisions:
electrons + positrons", "millions of Higgs bosons". The Future Circular
Collider: a ring drawn to scale around the LHC ring, circumferences from the
model (≈ 27 km and ≈ 91 km), "> 3× longer", flagged "proposed". Last, the Higgs
sea with a Higgs bead framed like a window over it, "each Higgs: a window into
the vacuum", and a thin gold crack running across the glass: "precision may
show the cracks".
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene36HiggsFactories(Scene):
    def construct(self) -> None:
        play_scene(self)


class DetectorName(Tag):
    """Keep names outside the collider while their leaders follow the barrels."""

    def __init__(self, name, detector, position):
        color = cfg.MEASURE if name in ("ATLAS", "CMS") else cfg.MUTED
        super().__init__(chip(name, color, cfg.FONT["label"]), detector.centre)
        self.detector = detector
        self.position = np.asarray(position, dtype=float)
        self.leader = Line(ORIGIN, UP, stroke_color=color, stroke_width=2)
        self.mob = VGroup(self.leader, self.content)
        self.keep_in_frame = True

    def place(self, stage, R, visibility):
        projected = stage.project(np.asarray(self.point)[None, :], R)[0][0]
        self.offset = self.position - projected
        super().place(stage, R, visibility)
        start = self.content.get_right() if self.position[0] < 0 else self.content.get_left()
        outward = RIGHT if self.position[0] < 0 else LEFT
        target = np.asarray(self.detector.centre) + UP * (self.detector.radius + .12)
        tip = stage.project(target[None, :], R)[0][0]
        self.leader.put_start_and_end_on(start + outward * .12, tip)
        self.leader.set_stroke(opacity=.55 * visibility)


def ring_stage(at=ORIGIN, **kwargs) -> tuple[Stage, SimpleNamespace]:
    stage = Stage(at, zoom=kwargs.pop("zoom", 1.1), yaw=kwargs.pop("yaw", 0.3), pitch=kwargs.pop("pitch", 0.5), sway=0.03,
                  distance=24)
    clock = Knob(0.0)
    ring = lhc_ring(stage, clock, radius=3.4, depth=0.0, beam_speed=1.4)
    for tag in ring.tags.values():
        tag.presence = 0.0
    positions = {
        "ATLAS": LEFT * 5.85 + UP * 1.35,
        "ALICE": LEFT * 5.85 + DOWN * 1.2,
        "LHCb": RIGHT * 5.85 + UP * 1.35,
        "CMS": RIGHT * 5.85 + DOWN * 1.2,
    }
    ring.callouts = {name: DetectorName(name, ring.detectors[name], position)
                     for name, position in positions.items()}
    stage.add_overlay(*ring.callouts.values())
    drive(stage, clock, 1.0)
    return stage, ring


def play_scene(scene: Scene) -> None:
    t = start(scene, "36")
    H = pm.HISTORY

    # --- 0. The next machines -------------------------------------------------------------------------------------------------------------
    stage, ring = ring_stage(DOWN * 0.6, zoom=0.95, yaw=0.25, pitch=0.6)
    nxt = chip("the next machines", cfg.MEASURE, cfg.FONT["body"]).move_to(UP * 3.1)
    show(scene, stage, 1.2, FadeIn(nxt, shift=DOWN * 0.1))
    play_in(scene, t, 1, *stage.turn(yaw=0.5), run_time=2.4)

    # --- 1. High-Luminosity LHC: many more Higgs bosons ----------------------------------------------------------------------------------
    beat(scene, t, 1)
    hl = chip(f"High-Luminosity LHC · ≈ {H['hl_lhc']}", cfg.MEASURE, cfg.FONT["body"]).move_to(UP * 3.1)
    fit_width(hl, 12.0)
    scene.play(fade_through(nxt, hl), run_time=0.9)
    scene.remove(nxt)
    rng = np.random.default_rng(cfg.SEED + 36)
    pops = VGroup()
    for k in range(18):
        a = rng.uniform(0, 2 * PI)
        where = stage.screen_point(np.array([3.4 * np.cos(a), 0.5, 3.4 * np.sin(a)]))
        pops.add(token("H", 0.22, glow=0.6).move_to(where + np.array([rng.normal(0, 0.15), rng.normal(0, 0.15), 0])))
    more = txt("more collisions, more Higgs bosons", cfg.FONT["label"], cfg.HIGGS).move_to(DOWN * 3.2)
    fit_width(more, 12.0)
    scene.play(LaggedStart(*[FadeIn(p, scale=0.4) for p in pops[:3]], lag_ratio=0.5), run_time=1.4)
    scene.play(LaggedStart(*[FadeIn(p, scale=0.4) for p in pops[3:]], lag_ratio=0.15), FadeIn(more), run_time=2.2)
    play_in(scene, t, 2, *stage.turn(yaw=0.7), run_time=1.6)

    # --- 2. A Higgs factory: electrons and positrons ------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, stage, 0.8, FadeOut(VGroup(hl, pops, more)))
    factory = chip("a Higgs factory", cfg.HIGGS, cfg.FONT["body"]).move_to(UP * 3.1)
    em = token("e", 0.4).move_to(LEFT * 6.0 + UP * 0.2)
    ep = token("e", 0.4, symbol="e^+").move_to(RIGHT * 6.0 + UP * 0.2)
    scene.play(FadeIn(factory, shift=DOWN * 0.1), FadeIn(em), FadeIn(ep), run_time=0.7)
    scene.play(em.animate.move_to(LEFT * 0.25 + UP * 0.2), ep.animate.move_to(RIGHT * 0.25 + UP * 0.2), rate_func=rush_into,
               run_time=1.0)
    flash = halo(1.2, cfg.WHITE, layers=8, peak_opacity=0.35).move_to(UP * 0.2)
    decorative(flash)
    h, z = token("H", 0.5, glow=0.9).move_to(UP * 0.2), token("Z", 0.42).move_to(UP * 0.2)
    scene.play(FadeOut(VGroup(em, ep), scale=0.3), FadeIn(flash, scale=0.4), run_time=0.4)
    scene.play(FadeOut(flash, scale=1.6), h.animate.move_to(LEFT * 2.4 + UP * 1.4), z.animate.move_to(RIGHT * 2.4 + DOWN * 1.0),
               run_time=1.1)
    clean = chip("clean collisions: electrons + positrons", cfg.LEPTON, cfg.FONT["label"]).move_to(DOWN * 2.4)
    fit_width(clean, 12.0)
    scene.play(FadeIn(clean, shift=UP * 0.1), run_time=0.7)
    millions = result_label("millions of Higgs bosons", cfg.HIGGS, cfg.FONT["section"]).move_to(RIGHT * 2.8 + UP * 1.6)
    fit_width(millions, 7.0)
    cue(scene, t, beat_time(scene, 2) + 6.6)
    play_in(scene, t, 3, FadeIn(millions, shift=LEFT * 0.1), run_time=0.8)

    # --- 3. The Future Circular Collider, to scale --------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(factory, h, z, clean, millions)), run_time=0.6)
    r_lhc = 0.82
    r_fcc = r_lhc * pm.fcc_over_lhc()
    centre = LEFT * 2.6 + DOWN * 0.4
    lhc = Circle(radius=r_lhc, stroke_color=cfg.STEEL, stroke_width=7).move_to(centre + RIGHT * (r_fcc - r_lhc) * 0.55)
    fcc = Circle(radius=r_fcc, stroke_color=cfg.MEASURE, stroke_width=7).move_to(centre)
    lhc_tag = txt(f"LHC ≈ {fx(pm.LHC_CIRCUMFERENCE_M / 1000, 0)} km", cfg.FONT["label"], cfg.STEEL)
    lhc_tag.next_to(lhc, UP, buff=0.2)
    fcc_tag = VGroup(txt("Future Circular Collider", cfg.FONT["label"], cfg.MEASURE),
                     txt(f"≈ {fx(pm.FCC_CIRCUMFERENCE_M / 1000, 0)} km", cfg.FONT["section"], cfg.MEASURE)).arrange(DOWN, buff=0.15)
    fcc_tag.move_to(RIGHT * 3.8 + UP * 1.4)
    scene.play(Create(lhc), FadeIn(lhc_tag), run_time=0.9)
    scene.play(Create(fcc), FadeIn(fcc_tag, shift=LEFT * 0.1), run_time=1.6)
    longer = txt(f"> {fx(np.floor(pm.fcc_over_lhc()), 0)}× longer", cfg.FONT["section"], cfg.WHITE).move_to(RIGHT * 3.8 + DOWN * 0.4)
    proposed = schematic("proposed, at CERN · to scale", RIGHT * 3.8 + DOWN * 1.4)
    cue(scene, t, beat_time(scene, 3) + 5.0)
    play_in(scene, t, 4, FadeIn(longer, scale=1.08), FadeIn(proposed), run_time=0.9)

    # --- 4. Each Higgs: a window into the vacuum --------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(lhc, fcc, lhc_tag, fcc_tag, longer, proposed)), run_time=0.6)
    stage2, sea = sea_stage(DOWN * 1.8, zoom=1.1, yaw=-0.35, pitch=0.4)
    pane = Circle(radius=1.3, stroke_color=cfg.WHITE, stroke_width=6, fill_color=cfg.HIGGS, fill_opacity=0.12).move_to(UP * 1.2)
    hb = token("H", 0.42, glow=0.9).move_to(pane)
    window = txt("each Higgs: a window into the vacuum", cfg.FONT["label"], cfg.WHITE).move_to(UP * 3.25)
    fit_width(window, 12.0)
    show(scene, stage2, 1.0, FadeIn(window, shift=DOWN * 0.1))
    sea.strike(0.0, 0.0, amp=0.5)
    scene.play(FadeIn(pane), FadeIn(hb, scale=0.6), run_time=0.8)
    crack = VMobject(stroke_color=cfg.GOLD, stroke_width=4).set_points_as_corners(
        [pane.point_at_angle(a) for a in (2.4,)] + [UP * 1.2 + np.array(v) for v in ((-0.4, 0.35, 0), (0.05, 0.1, 0), (-0.1, -0.3, 0),
                                                                                     (0.45, -0.55, 0))] + [pane.point_at_angle(5.6)])
    cracks = VGroup(txt("precision may", cfg.FONT["label"], cfg.GOLD), txt("show the cracks", cfg.FONT["label"], cfg.GOLD))
    cracks.arrange(DOWN, buff=0.15).move_to(RIGHT * 4.0 + UP * 1.2)
    cue(scene, t, beat_time(scene, 4) + 5.4)
    scene.play(Create(crack), FadeIn(cracks, shift=LEFT * 0.1), run_time=1.2)
    finish(scene, t, stage2, drift=0.3)
