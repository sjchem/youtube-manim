"""Scene 04 — Faraday's lines of force. A bar magnet (N red, S blue) tugs a
steel paper clip across a gap: no contact. A red dashed "instant action at
a distance?" spans the gap. Faraday's portrait arrives with a "lines of
force" chip. Then 560 seeded iron filings, scattered at random angles, swing
into alignment with the computed field of the magnet, and teal field lines
trace themselves through them. Finally a charge sets up a gold field that
spreads outward, a test charge sits in it, and the force on it is read off
the local arrow: E = F / q, boxed, with "local" in green.
"""

from manim_scenes.common import *

N_COLOR, S_COLOR = "#E8665A", "#5A86E8"
POLE = 1.3          # half-distance between the poles (scene units)


class Scene04FaradaysLinesOfForce(Scene):
    def construct(self) -> None:
        play_scene(self)


def magnet(at=ORIGIN) -> VGroup:
    s = Rectangle(width=POLE * 1.6, height=0.8, stroke_width=0, fill_color=S_COLOR, fill_opacity=1).move_to(LEFT * POLE * 0.8)
    n = Rectangle(width=POLE * 1.6, height=0.8, stroke_width=0, fill_color=N_COLOR, fill_opacity=1).move_to(RIGHT * POLE * 0.8)
    shine = Rectangle(width=POLE * 3.2, height=0.16, stroke_width=0, fill_color=cfg.WHITE, fill_opacity=0.18).move_to(UP * 0.22)
    rim = Rectangle(width=POLE * 3.2, height=0.8, stroke_color=cfg.WHITE, stroke_width=2, stroke_opacity=0.5, fill_opacity=0)
    letters = VGroup(txt("S", cfg.FONT["body"], cfg.WHITE).move_to(LEFT * POLE * 1.15),
                     txt("N", cfg.FONT["body"], cfg.WHITE).move_to(RIGHT * POLE * 1.15))
    return VGroup(s, n, shine, rim, letters).move_to(at)


def filings(seed: int, count: int = 560) -> tuple[VGroup, VGroup]:
    rng = np.random.default_rng(seed)
    random_set, aligned = VGroup(), VGroup()
    placed = 0
    while placed < count:
        x, y = rng.uniform(-7.2, 7.2), rng.uniform(-3.3, 3.0)
        if abs(x) < POLE * 1.75 and abs(y) < 0.62:
            continue
        fx, fy = pm.dipole_field(np.array(x), np.array(y), POLE)
        angle = float(np.arctan2(fy, fx))
        length = 0.22
        for group, a in ((random_set, rng.uniform(0, np.pi)), (aligned, angle)):
            d = np.array([np.cos(a), np.sin(a), 0.0]) * length / 2
            group.add(Line([x, y, 0] - d, [x, y, 0] + d, stroke_color=cfg.METAL, stroke_width=3.2, stroke_opacity=0.85))
        placed += 1
    return random_set, aligned


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "04", "Faraday's lines of force")
    bar = magnet(LEFT * 2.0 + DOWN * 0.3)
    clip = RoundedRectangle(width=1.0, height=0.42, corner_radius=0.2, stroke_color=cfg.METAL, stroke_width=6,
                            fill_opacity=0).move_to(RIGHT * 5.0 + DOWN * 0.3)
    scene.play(FadeIn(bar, shift=RIGHT * 0.3), FadeIn(clip), run_time=1.0)
    scene.wait(1.0)
    scene.play(clip.animate.move_to(RIGHT * 2.2 + DOWN * 0.3), run_time=1.8, rate_func=rate_functions.ease_in_quad)
    gap = Line(bar.get_right() + RIGHT * 0.1, clip.get_left() + LEFT * 0.1, stroke_width=0)
    nothing = txt("no contact", cfg.FONT["body"], cfg.MUTED).next_to(gap, UP, buff=0.6)
    scene.play(FadeIn(nothing), run_time=0.6)

    # --- 1. Instant action across empty space? -------------------------------------------------------------------------------
    beat(scene, t, 1)
    dash = dashed_path(bar.get_right() + RIGHT * 0.1, clip.get_left() + LEFT * 0.1, cfg.RED, width=5, opacity=0.9)
    worry = txt('Instant action?', cfg.FONT["body"], cfg.RED).move_to(DOWN * 2.4)
    play_in(scene, t, 2, Create(dash), FadeIn(worry), run_time=1.2)

    # --- 2. Faraday ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(bar, clip, nothing, dash, worry)), run_time=0.6)
    faraday = portrait("faraday", "Michael Faraday", "1830s", height=4.0).move_to(LEFT * 3.4 + DOWN * 0.1)
    idea = chip("lines of force", cfg.B_FIELD, cfg.FONT["section"]).move_to(RIGHT * 3.4 + UP * 0.4)
    scene.play(FadeIn(faraday, shift=RIGHT * 0.2), run_time=0.9)
    play_in(scene, t, 3, FadeIn(idea, scale=1.1), run_time=0.8)

    # --- 3. Iron filings ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(faraday), FadeOut(idea), run_time=0.6)
    bar = magnet(ORIGIN)
    scattered, aligned = filings(cfg.SEED)
    scene.play(FadeIn(bar), FadeIn(scattered, lag_ratio=0.002), run_time=1.4)
    scene.play(Transform(scattered, aligned), run_time=2.6, rate_func=smooth)
    lines = VGroup()
    for angle in np.linspace(-2.7, 2.7, 14):
        start_pt = np.array([POLE, 0.0]) + 0.16 * np.array([np.cos(angle), np.sin(angle)])
        path = pm.field_line(start_pt, POLE)
        if len(path) > 5:
            pts = [np.array([p[0], p[1], 0.0]) for p in path[::3]]
            lines.add(VMobject(stroke_color=cfg.B_FIELD, stroke_width=3.5, stroke_opacity=0.8).set_points_smoothly(pts))
    scene.play(scattered.animate.set_stroke(opacity=0.45), LaggedStart(*[Create(l) for l in lines], lag_ratio=0.05),
               run_time=2.4)
    cond = caption('a field in space', cfg.B_FIELD, y=-3.15)
    play_in(scene, t, 4, FadeIn(cond), run_time=0.7)

    # --- 4. A charge creates a field; another responds where it sits --------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(bar, scattered, lines, cond)), run_time=0.6)
    source_pt = LEFT * 3.2 + DOWN * 0.2
    source = VGroup(bead(source_pt, cfg.ROSE, 0.42, glow=1.0), charge_sign("+", source_pt, 0.2, cfg.BG))
    scene.play(FadeIn(source, scale=0.6), run_time=0.6)
    field = VGroup()
    for a in np.linspace(0, 2 * np.pi, 16, endpoint=False):
        d = np.array([np.cos(a), np.sin(a), 0.0])
        for r0 in (0.75, 1.75, 2.75):
            reach = r0
            arrow = VecArrow(source_pt + d * r0, source_pt + d * (r0 + 0.65 * (0.75 / r0) ** 0.5), cfg.E_FIELD,
                             width=0.06, tip_len=0.18, glow=False, live=False)
            arrow.reach = reach
            field.add(arrow)
    ring = Circle(radius=0.5, stroke_color=cfg.E_FIELD, stroke_width=4, fill_opacity=0).move_to(source_pt)
    scene.play(ring.animate.scale(9).set_stroke(opacity=0), LaggedStart(*[FadeIn(a) for a in sorted(field, key=lambda m: m.reach)],
                                                                     lag_ratio=0.02), run_time=1.8)
    scene.remove(ring)
    probe_pt = source_pt + RIGHT * 4.9 + UP * 0.9
    probe = VGroup(bead(probe_pt, cfg.CYAN, 0.2, glow=1.0), txt("q", cfg.FONT["label"], cfg.CYAN).next_to(probe_pt, UP + LEFT, buff=0.25))
    scene.play(FadeIn(probe, scale=0.6), run_time=0.6)
    direction = mu.unit(probe_pt - source_pt)
    force = VecArrow(probe_pt + direction * 0.25, probe_pt + direction * 1.7, cfg.WHITE, width=0.1, tip_len=0.3)
    flabel = eq(r"\mathbf{F}", cfg.FONT["section"], cfg.WHITE).next_to(force.tip(), UP + RIGHT, buff=0.1)
    play_in(scene, t, 5, force.grow_in(), FadeIn(flabel), run_time=1.0)

    # --- 5. E = F / q ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    law = boxed(eq(r"\mathbf{E} = \frac{\mathbf{F}}{q}", cfg.FONT["title"], cfg.WHITE)).move_to(RIGHT * 4.2 + DOWN * 2.2)
    scene.play(field.animate.set_opacity(0.55), FadeIn(law, scale=1.08), run_time=1.0)
    per = txt('force per unit charge', cfg.FONT["small"], cfg.MUTED).next_to(law, UP, buff=0.3)
    per.shift(LEFT * max(per.get_right()[0] - 7.4, 0))
    scene.play(FadeIn(per), run_time=0.7)
    local = chip("every interaction becomes local", cfg.VALID, cfg.FONT["body"]).move_to(UP * 2.9)
    scene.play(FadeIn(local, shift=DOWN * 0.15), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(probe, color=cfg.WHITE, scale_factor=1.15, run_time=s)])
