"""Scene 31 — when the switch closes. A flat circuit diagram with an open
switch. It closes: tiny surface charges appear along the wires, rose "+" on
the wire joined to the battery's positive terminal and blue "−" on the wire
joined to its negative terminal, with the steep change across the bulb where
the potential drops (schematic surface-charge picture). Gold arrows inside the
wire follow it round: the field that drives the current. A gold front
spreads from the switch along both wires while faint arcs expand into the
surrounding space. When it reaches the bulb, the filament's own electrons
start to drift and the bulb blooms; an electron marked at the battery stays
where it is.
"""

from manim_scenes.common import *

W, H = 5.0, 2.3
C = np.array([0.0, -0.3, 0.0])
SW = C + np.array([0.0, -H, 0.0])            # the switch: bottom wire, centre
PERIM = 4 * W + 4 * H


class Scene31Switch(Scene):
    def construct(self) -> None:
        play_scene(self)


def loop_at(s: float) -> np.ndarray:
    """Clockwise from the battery's + end (top-left), fraction s of the perimeter."""
    corners = [C + [-W, H, 0], C + [W, H, 0], C + [W, -H, 0], C + [-W, -H, 0], C + [-W, H, 0]]
    lengths = [2 * W, 2 * H, 2 * W, 2 * H]
    d = (s % 1.0) * PERIM
    for a, b, length in zip(corners[:-1], corners[1:], lengths):
        if d <= length:
            return a + (b - a) * d / length
        d -= length
    return corners[0]


SW_S = (2 * W + 2 * H + W) / PERIM
BULB_S = (2 * W + H) / PERIM


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "31", "When the switch closes")
    rect = Rectangle(width=2 * W, height=2 * H, stroke_color=cfg.COPPER, stroke_width=10).move_to(C)
    gap = Rectangle(width=0.9, height=0.4, stroke_width=0, fill_color=cfg.BG, fill_opacity=1).move_to(SW)
    lever = Line(SW + LEFT * 0.45, SW + LEFT * 0.45 + np.array([0.75, 0.55, 0]), stroke_color=cfg.STEEL, stroke_width=8)
    cell = VGroup(Line(LEFT * 0.55, RIGHT * 0.55, stroke_width=10), Line(LEFT * 0.3, RIGHT * 0.3, stroke_width=10).shift(DOWN * 0.32))
    cell.set_stroke(cfg.WHITE).move_to(C + LEFT * W)
    cell_gap = Rectangle(width=0.4, height=0.5, stroke_width=0, fill_color=cfg.BG, fill_opacity=1).move_to(cell)
    bulb = Circle(radius=0.55, stroke_color=cfg.GOLD, stroke_width=6, fill_color=cfg.FILAMENT, fill_opacity=0.15).move_to(C + RIGHT * W)
    bulb_gap = Rectangle(width=0.5, height=1.1, stroke_width=0, fill_color=cfg.BG, fill_opacity=1).move_to(bulb)
    glow = halo(1.6, cfg.GOLD, 6, 0.0).move_to(bulb)
    diagram = VGroup(rect, gap, cell_gap, cell, bulb_gap, glow, bulb, lever)
    scene.play(FadeIn(diagram), run_time=0.8)

    # --- 2. Close: surface charges rearrange ---------------------------------------------------------------------------
    beat(scene, t, 1)
    closed = Line(SW + LEFT * 0.45, SW + RIGHT * 0.45, stroke_color=cfg.STEEL, stroke_width=8)
    scene.play(Transform(lever, closed), run_time=0.5)
    signs = VGroup()
    battery_s = (4 * W + 3 * H) / PERIM            # battery at the middle of the left wire
    for s in np.linspace(0.015, 0.985, 30):
        p = loop_at(s)
        u = (s - battery_s) % 1.0                  # clockwise distance from the battery's + terminal
        u_bulb = (BULB_S - battery_s) % 1.0
        if abs(u - u_bulb) < 0.035 or u < 0.02 or u > 0.98:
            continue
        # Potential: high along the + side, a steep drop across the bulb, low along the - side (schematic).
        level_s = 1.0 - 0.15 * u / u_bulb if u < u_bulb else -(0.85 + 0.15 * (u - u_bulb) / (1 - u_bulb))
        mark = charge_sign("+" if level_s > 0 else "-", size=0.06 + 0.1 * abs(level_s))
        outward = np.sign(p - C) * np.array([1.0 if abs(abs(p[0] - C[0]) - W) < 1e-6 else 0.0,
                                              1.0 if abs(abs(p[1] - C[1]) - H) < 1e-6 else 0.0, 0])
        signs.add(mark.move_to(p + outward * 0.38))
    scene.play(LaggedStart(*[FadeIn(sg, scale=1.4) for sg in signs], lag_ratio=0.04), run_time=1.6)
    surf = caption("tiny surface charges redistribute", cfg.POSITIVE)
    scene.play(FadeIn(surf.move_to(UP * 3.15)), run_time=0.7)

    # --- 3. They shape the field inside the wire ------------------------------------------------------------------------
    beat(scene, t, 2)
    inside = VGroup()
    for s in np.linspace(0.05, 0.95, 14):
        a, b = loop_at(s - 0.018), loop_at(s + 0.018)
        inside.add(field_arrow(a, b, cfg.E_FIELD, width=0.07, tip_len=0.2))
    scene.play(LaggedStart(*[x.grow_in() for x in inside], lag_ratio=0.05), run_time=1.4)
    drive_cap = caption("a field along the wire drives the current", cfg.E_FIELD)
    scene.play(fade_through(surf, drive_cap.move_to(UP * 3.15)), run_time=0.7)

    # --- 4. The change spreads from the switch ------------------------------------------------------------------------------
    beat(scene, t, 3)
    front = Knob(0.0)

    def fronts():
        g = VGroup()
        for sign in (1, -1):
            for k in range(6):
                p = loop_at(SW_S + sign * (front.value - 0.006 * k))
                g.add(glow_dot(p, cfg.GOLD, 0.1 - 0.012 * k, reach=3.0))
        return g

    wave = live(VGroup(), fronts)
    arcs = VGroup(*[Circle(radius=0.3, stroke_color=cfg.GOLD, stroke_width=3, stroke_opacity=0.6).move_to(SW) for _ in range(3)])
    scene.add(wave)
    scene.play(front.to(wave, 0.18, rate_func=linear), LaggedStart(*[a.animate.scale(16).set_stroke(opacity=0) for a in arcs],
                                                                    lag_ratio=0.3), run_time=2.6)
    scene.remove(arcs)
    spread = caption("field disturbance · slowed down", cfg.GOLD)
    scene.play(fade_through(drive_cap, spread.move_to(UP * 3.15)), front.to(wave, 0.21, rate_func=linear), run_time=1.2)

    # --- 5. The filament's own electrons respond ---------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(front.to(wave, SW_S - BULB_S, rate_func=linear), run_time=0.9)
    wave.clear_updaters()
    jig = Knob(0.0)
    fil = VGroup(*[electron_dot(ORIGIN, 0.07) for _ in range(6)])
    fil.add_updater(lambda m: [d.move_to(bulb.get_center() + np.array([0.12 * np.sin(3 * jig.value + k), -0.36 + 0.14 * k, 0]))
                               for k, d in enumerate(m)])
    drive(fil, jig, 1.0)
    scene.play(FadeOut(wave), FadeIn(fil), glow.animate.set_fill(opacity=0.0), bulb.animate.set_fill(cfg.FILAMENT, 0.9), run_time=0.8)
    bloom = halo(1.8, cfg.GOLD, 7, 0.3).move_to(bulb)
    scene.play(FadeIn(bloom), run_time=0.6)
    stay = VGroup(electron_dot(C + LEFT * W + DOWN * 1.4, 0.14), txt("this one stays near the battery", cfg.FONT["small"], cfg.ELECTRON))
    stay[1].next_to(stay[0], RIGHT, buff=0.3)
    scene.play(FadeIn(stay), run_time=0.7)
    local = caption("local charges respond", cfg.ELECTRON)
    scene.play(fade_through(spread, local.move_to(UP * 3.15)), run_time=0.7)

    # --- 6. Slow drift, fast response ---------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    final = caption("slow drift, fast response", cfg.WHITE)
    scene.play(FadeIn(final), run_time=0.7)
    finish(scene, t, fill=lambda s: [bloom.animate.scale(1.08)])
