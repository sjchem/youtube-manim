"""Scene 01 — the light-switch paradox. A 3D circuit turns slowly on its stage:
battery, copper loop, lever switch, bulb. The lever drops and the bulb
blooms at once. The word ELECTRICITY rises over it. The school picture, a
pipe of blue drops flowing like water, is labelled as a metaphor. Then the
camera dives into a translucent copper wire: a swarm of electrons jitters
furiously while one marked electron's average position barely creeps; a live
readout keeps its drift under a millimetre per second and a clock says one
metre takes hours. The bulb returns, lit instantly, beside a large "How?".
"""

from manim_scenes.common import *

WIRE_R, WIRE_L = 1.15, 9.0
N_E = 140


class Scene01Paradox(Scene):
    def construct(self) -> None:
        play_scene(self)


def wire_swarm(stage: Stage, clock: "Knob", drift: Callable[[], float], count: int = N_E, seed: int = 1):
    """Electrons inside a wire along x: fast random jiggles plus a shared slow drift."""
    rng = np.random.default_rng(cfg.SEED + seed)
    r = WIRE_R * 0.85 * np.sqrt(rng.random(count))
    phi = rng.random(count) * 2 * np.pi
    base = np.column_stack([rng.uniform(-WIRE_L / 2, WIRE_L / 2, count), r * np.cos(phi), r * np.sin(phi)])
    freq = rng.uniform(2.0, 4.5, (count, 3))
    phase = rng.random((count, 3)) * 2 * np.pi
    amp = 0.16

    def where():
        t = clock.value
        p = base + amp * np.sin(freq * t + phase)
        p[:, 0] = (p[:, 0] + drift() + WIRE_L / 2) % WIRE_L - WIRE_L / 2
        return p

    dots = GlowDots(where, cfg.ELECTRON, radius=0.06)
    stage.add_body(dots)
    return dots, where


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "01")
    stage = Stage((0.0, -0.4, 0.0), zoom=1.22, yaw=-0.25, pitch=0.55, sway=0.03)
    floor(stage, -0.6, reach=6.0, opacity=0.18)
    circuit = Circuit3D(stage)
    show(scene, stage, 1.2)
    scene.play(*stage.turn(yaw=-0.05), run_time=1.6)

    # --- 1. Flip the switch: light, at once ---------------------------------------------------------
    flip = caption("flip the switch", cfg.WHITE)
    scene.play(FadeIn(flip), run_time=0.6)
    scene.play(circuit.close(rate_func=rate_functions.ease_in_quad), run_time=0.7)
    scene.play(*circuit.light(1.0, rate_func=rate_functions.ease_out_expo), run_time=0.5)
    instant = caption("light: almost instantly", cfg.GOLD)
    scene.play(fade_through(flip, instant), *stage.turn(yaw=0.12), run_time=1.6)

    # --- 2. Electricity ---------------------------------------------------------------------------------
    beat(scene, t, 1)
    word = result_label("ELECTRICITY", cfg.GOLD, cfg.FONT["hero"]).move_to(UP * 2.9)
    scene.play(FadeOut(instant), FadeIn(word, shift=UP * 0.2), run_time=1.0)
    scene.play(*stage.turn(yaw=0.3, pitch=0.42), run_time=3.0)
    partial = caption("the school story is only part of it", cfg.MUTED)
    scene.play(FadeIn(partial), run_time=0.8)

    # --- 3. The school picture: water in a pipe (a metaphor) ------------------------------------------
    beat(scene, t, 2)
    hide(scene, stage, 0.8, FadeOut(word), FadeOut(partial))
    pipe = VGroup(Line([-6, 0.75, 0], [6, 0.75, 0]), Line([-6, -0.75, 0], [6, -0.75, 0])).set_stroke(cfg.MUTED, 6)
    inside = Rectangle(width=12, height=1.5, stroke_width=0, fill_color=cfg.PANEL_2, fill_opacity=0.9)
    flow = Knob(0.0)
    drops = VGroup(*[electron_dot(ORIGIN, 0.1) for _ in range(26)])
    lane = np.random.default_rng(cfg.SEED).uniform(-0.5, 0.5, 26)

    def stream(m):
        for k, d in enumerate(m):
            x = (k * 12 / 26 + flow.value) % 12 - 6
            d.move_to([x, lane[k], 0])

    stream(drops)
    drops.add_updater(stream)
    drive(drops, flow, 2.4)
    tag = chip("a metaphor", cfg.MUTED).move_to(UP * 2.2)
    school = caption("electrons flowing like water", cfg.ELECTRON)
    scene.play(FadeIn(inside), Create(pipe), FadeIn(drops), run_time=1.0)
    scene.play(FadeIn(school), FadeIn(tag, shift=DOWN * 0.1), run_time=0.8)

    # --- 4. Zoom into the wire: a crawl ----------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.7)
    clock, drift = Knob(0.0), Knob(0.0)
    wstage = Stage((0.0, 0.1, 0.0), zoom=1.3, yaw=-0.35, pitch=0.28, sway=0.02)
    body = Drum(ORIGIN, WIRE_R, WIRE_L / 2, cfg.COPPER, axis=(1, 0, 0), opacity=0.16, sectors=2,
                stripe=cfg.COPPER, rim=cfg.COPPER)
    body.bias = -50
    wstage.add_body(body)
    dots, where = wire_swarm(wstage, clock, lambda: drift.value)
    marked = Ball(lambda: where()[0], 0.14, cfg.GOLD, layers=12)
    marked.bias = 60
    ring = Halo(marked, cfg.GOLD, reach=4.0, peak=0.35)
    wstage.add_body(ring, marked)
    drive(wstage, clock, 1.0)
    show(scene, wstage, 1.0)
    jig = caption("fast motion · tiny average drift", cfg.ELECTRON)
    scene.play(FadeIn(jig), run_time=0.6)
    scene.wait(1.6)
    drive(wstage, drift, 0.05)
    meter = eq(r"v_{\text{drift}} < 1\ \text{mm/s}", cfg.FONT["section"], cfg.WHITE).move_to(UP * 3.2)
    clock_note = txt("1 meter  →  hours", cfg.FONT["body"], cfg.GOLD).move_to(DOWN * 3.0)
    scene.play(fade_through(jig, clock_note), FadeIn(meter), run_time=1.0)
    scene.play(*wstage.turn(yaw=-0.1), wstage.zoom_to(1.45), run_time=3.0)

    # --- 5. Yet the light is instant. How? -------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, wstage, 0.7, FadeOut(meter), FadeOut(clock_note))
    how = result_label("How?", cfg.WHITE, 96).move_to(ORIGIN)
    pair = VGroup(txt("light: rapid response", cfg.FONT["body"], cfg.GOLD), txt("electrons: a crawl", cfg.FONT["body"], cfg.ELECTRON))
    pair.arrange(RIGHT, buff=1.6).move_to(DOWN * 2.2)
    scene.play(FadeIn(pair, shift=UP * 0.1), run_time=0.7)
    scene.play(FadeIn(how, scale=1.15), run_time=0.8)
    finish(scene, t, fill=lambda s: [how.animate.scale(1.05)])
