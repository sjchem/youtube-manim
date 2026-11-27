"""Scene 02 — three clues and the title. A short, cut copper wire on a 3D
stage: electrons fly through it in straight lines at enormous speed, each
with a velocity arrow, in matched opposite pairs, so the net-velocity arrow at
the centre stays at zero. Then two wires with coral energy streaming through
the space between them, outside the copper. Four question chips (electrons?
energy? a wave? deeper?). A glowing journey path lights five stations from
amber to quantum fields. A last look at a slowly turning copper wire, then
the title card.
"""

from manim_scenes.common import *

PAIRS = 7
BOX = np.array([3.6, 0.55, 0.55])


class Scene02ThreeClues(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "02")
    clock = Knob(0.0)
    stage = Stage((0.0, 0.3, 0.0), zoom=1.35, yaw=-0.3, pitch=0.3, sway=0.02)
    wire = Drum(ORIGIN, 0.75, BOX[0], cfg.COPPER, axis=(1, 0, 0), opacity=0.18, sectors=2, stripe=cfg.COPPER,
                rim=cfg.COPPER)
    wire.bias = -50
    stage.add_body(wire)
    rng = np.random.default_rng(cfg.SEED + 2)
    dirs = rng.normal(size=(PAIRS, 3))
    dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
    vel = np.vstack([dirs, -dirs]) * 1.4
    start_pts = rng.uniform(-1, 1, (2 * PAIRS, 3)) * BOX

    def where():
        p = start_pts + vel * clock.value
        return (p + BOX) % (2 * BOX) - BOX

    dots = GlowDots(where, cfg.ELECTRON, radius=0.07)
    arrows = [Vector(lambda k=k: where()[k], lambda k=k: where()[k] + vel[k] * 0.45, cfg.STATE, width=0.035, tip=0.15,
                     glow=False) for k in range(2 * PAIRS)]
    for a in arrows:
        a.keep_in_frame = False
    stage.add_body(dots)
    stage.add_overlay(*arrows)
    hidden(*arrows)
    drive(stage, clock, 1.0)
    cut = caption("equilibrium velocity states", cfg.MUTED)
    show(scene, stage, 1.0, FadeIn(cut))
    scene.play(*[stage.fade(a, 1.0) for a in arrows], run_time=0.8)
    fast = eq(r"|\vec v| > 1000\ \text{km/s}", cfg.FONT["section"], cfg.STATE).move_to(UP * 3.0)
    scene.play(FadeIn(fast, shift=DOWN * 0.1), run_time=0.8)
    net = eq(r"\text{net:}\ \ \sum \vec v = 0", cfg.FONT["section"], cfg.VALID)
    scene.play(fade_through(cut, net.move_to(DOWN * 3.0)), run_time=1.0)
    scene.play(*stage.turn(yaw=0.2), run_time=3.0)

    # --- 2. Energy around the wires ---------------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, stage, 0.7, FadeOut(fast), FadeOut(net))
    flow = Knob(0.0)
    s2 = Stage((0.0, 0.0, 0.0), zoom=1.15, yaw=-0.45, pitch=0.35, sway=0.02)
    top = Tube(np.array([[-5.5, 1.0, 0.0], [5.5, 1.0, 0.0]]), cfg.COPPER, width=22)
    bottom = Tube(np.array([[-5.5, -1.0, 0.0], [5.5, -1.0, 0.0]]), cfg.COPPER, width=22)
    s2.add_body(top, bottom)
    rng = np.random.default_rng(cfg.SEED + 3)
    base = np.column_stack([rng.uniform(-5.5, 5.5, 90), rng.uniform(-0.75, 0.75, 90), rng.uniform(-0.9, 0.9, 90)])

    def energy_pts():
        p = base.copy()
        p[:, 0] = (p[:, 0] + flow.value + 5.5) % 11.0 - 5.5
        return p

    energy = GlowDots(energy_pts, cfg.ENERGY, radius=0.055)
    s2.add_body(energy)
    drive(s2, flow, 1.6)
    show(scene, s2, 0.9)
    where_label = caption("Where does the energy go?", cfg.ENERGY)
    scene.play(FadeIn(where_label), run_time=0.8)
    copper_tag = txt("copper", cfg.FONT["small"], cfg.COPPER).move_to(UP * 2.6 + LEFT * 4.6)
    scene.play(FadeIn(copper_tag), *s2.turn(yaw=-0.2), run_time=2.4)

    # --- 3. Four questions -------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, s2, 0.6, FadeOut(where_label), FadeOut(copper_tag))
    asks = VGroup(chip("moving electrons?", cfg.ELECTRON, cfg.FONT["body"]), chip("energy?", cfg.ENERGY, cfg.FONT["body"]),
                  chip("an electromagnetic wave?", cfg.E_FIELD, cfg.FONT["body"]),
                  chip("something deeper?", cfg.QUANTUM, cfg.FONT["body"]))
    asks[:2].arrange(RIGHT, buff=0.8)
    asks[2:].arrange(RIGHT, buff=0.8)
    VGroup(asks[:2], asks[2:]).arrange(DOWN, buff=0.7).move_to(DOWN * 0.3)
    question = result_label("What is electricity?", cfg.WHITE, cfg.FONT["title"]).move_to(UP * 2.6)
    scene.play(FadeIn(question, shift=DOWN * 0.15), run_time=0.8)
    scene.play(LaggedStart(*[FadeIn(a, shift=UP * 0.15) for a in asks], lag_ratio=0.45), run_time=3.0)

    # --- 4. The journey ----------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.6)
    names = ["amber", "electron", "quantum states", "fields", "quantum fields"]
    colors = [cfg.AMBER, cfg.ELECTRON, cfg.STATE, cfg.ENERGY, cfg.QUANTUM]
    xs = np.linspace(-5.8, 5.8, 5)
    ys = [-1.2, 0.4, -0.6, 0.9, -0.1]
    stations = [np.array([x, y, 0.0]) for x, y in zip(xs, ys)]
    path = VMobject(stroke_color=cfg.MUTED, stroke_width=4, stroke_opacity=0.7).set_points_smoothly(stations)
    glow = path.copy().set_stroke(cfg.GOLD, width=12, opacity=0.18)
    nodes = VGroup(*[glow_dot(p, c, 0.16) for p, c in zip(stations, colors)])
    labels = VGroup(*[txt(n, cfg.FONT["small"], c).next_to(p, DOWN if k % 2 == 0 else UP, buff=0.45)
                      for k, (n, c, p) in enumerate(zip(names, colors, stations))])
    span = txt("two centuries of discovery", cfg.FONT["body"], cfg.GOLD).move_to(UP * 3.1)
    scene.play(Create(path), FadeIn(span), run_time=1.4)
    for node, label in zip(nodes, labels):
        scene.play(FadeIn(node, scale=1.6), FadeIn(label, shift=UP * 0.1), run_time=0.75)
    scene.play(Create(glow), run_time=1.6)

    # --- 5. Never the same wire again --------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.6)
    spin = Knob(0.0)
    s3 = Stage((0.0, 0.0, 0.0), zoom=1.4, yaw=-0.5, pitch=0.25, sway=0.03)
    rod = Drum(ORIGIN, 0.55, 4.2, cfg.COPPER, axis=(1, 0, 0), spin=lambda: spin.value, sectors=8,
               stripe=mu.mix(cfg.COPPER, cfg.WHITE, 0.3), rim=cfg.GOLD)
    s3.add_body(rod)
    drive(s3, spin, 0.8)
    show(scene, s3, 0.9)
    scene.play(*s3.turn(yaw=-0.15, pitch=0.35), run_time=3.0)

    # --- 6. Title ----------------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, s3, 0.5)
    card = title_card("What Is Electricity, Really?", "From Electrons to Quantum Fields")
    card.move_to(ORIGIN)
    scene.play(FadeIn(card.shadow), FadeIn(card.glow), Write(card.title), run_time=1.6)
    finish(scene, t, fill=lambda s: [card.glow.animate.set_opacity(0.05)])
