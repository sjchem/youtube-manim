"""Scene 09 — Why the apple is solid. Two water ripples run through each other;
two beams of light cross untouched and simply add up. Two electron ripples on
the blue field approach and will not merge (Pauli, 1925). A schematic atom
fills layer by layer as electrons are added one at a time. Two atoms are
pushed together, their layers glow, and they spring back. Then a wall of
fingertip atoms presses on the atoms of the apple's skin and stops.
"""

from manim_scenes.common import *
from manim_scenes.field_props import *


class Scene09Solid(Scene):
    def construct(self) -> None:
        play_scene(self)


def shell_atom(stage: Stage, clock: Knob, at, *, electrons: int = 11, count: Knob | None = None, glow: Knob | None = None,
               phase: float = 0.0) -> list:
    """Schematic layers (2, 8, 1 ...) round a nucleus; ``count`` reveals electrons one at a time."""
    centre = at if callable(at) else (lambda: np.asarray(at, dtype=float))
    layers = pm.pauli_filling(electrons)
    nucleus = Ball(centre, 0.17, cfg.QUARK, layers=14)
    bodies = [Halo(nucleus, cfg.QUARK, reach=2.4, peak=0.3), nucleus]
    order = 0
    for k, n in enumerate(layers):
        r = 0.55 + 0.45 * k
        tilt = mu.rotation_x(0.5 + 0.5 * k) @ mu.rotation_z(0.6 * k)
        ring = np.linspace(0, 2 * np.pi, 60)
        base = np.column_stack([r * np.cos(ring), 0 * ring, r * np.sin(ring)]) @ tilt.T
        for flip in (0.0, np.pi / 2):
            spin = mu.rotation_y(flip)
            bodies.append(Curve(lambda b=base, s=spin: centre() + b @ s.T, cfg.ELECTRON, width=1.6, glow=False, opacity=0.35))
        slots = 2 * np.pi * np.arange(n) / n
        first = order

        def points(slots=slots, r=r, tilt=tilt, k=k):
            a = slots + (1.4 - 0.35 * k) * clock.value + phase
            p = np.column_stack([r * np.cos(a), 0 * a, r * np.sin(a)]) @ tilt.T
            p[1::2] = p[1::2] @ mu.rotation_y(np.pi / 2).T
            return centre() + p

        def alpha(n=n, first=first):
            if count is None:
                return np.ones(n)
            return np.clip(count.value - first - np.arange(n), 0, 1)
        bodies.append(GlowDots(points, cfg.ELECTRON, radius=0.09, reach=3.0, alpha=alpha))
        order += n
    stage.add_body(*bodies)
    return bodies


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "09")

    # --- 0. Water waves pass through each other -----------------------------------------------------------------------------------
    clock, run = Knob(0.0), Knob(0.0)
    pool = Stage((0.0, -0.5, 0.0), zoom=1.12, yaw=-0.35, pitch=0.45, sway=0.03, distance=28)
    drive(pool, clock, 1.0)

    def crossing(X, Z):
        s = run.value
        return calm(X, Z, clock.value, 0.03) + packet(X, Z, -4.6 + 9.2 * s, 0.6, k=3, width=0.75, z0=0.2) + packet(
            X, Z, 4.6 - 9.2 * s, 0.6, k=3, width=0.75, z0=-0.2)

    field_sheet(pool, crossing, cfg.COLD, span_x=6.2, span_z=2.6, nx=74, nz=21)
    show(scene, pool, 0.9)
    play_in(scene, t, 1, run.to(pool, 1.0), *pool.turn(yaw=-0.1), run_time=8.0, rate_func=linear)

    # --- 1. So does light --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, pool, 0.6)
    beams = Stage((0.0, 0.0, 0.0), zoom=1.1, yaw=-0.2, pitch=0.15, sway=0.04)
    drive(beams, clock, 1.0)
    torches = []
    for sign, color in ((1, cfg.PHOTON), (-1, cfg.B_FIELD)):
        a, b = np.array([-5.4, 2.0 * sign, 0]), np.array([5.8, -2.15 * sign, 0])
        d = mu.unit(b - a)
        torches += beam(a + d * 0.6, b, 0.2, 1.15, color)
        side = np.array([-d[1], d[0], 0.0])
        rng = np.random.default_rng(cfg.SEED + 9 + sign)
        u, v, w = rng.random(80), rng.uniform(-1, 1, 80), rng.uniform(-0.6, 0.6, 80)

        def stream(a=a, d=d, side=side, u=u, v=v, w=w):
            s = (u + 0.22 * clock.value) % 1.0
            r = 0.2 + 0.95 * s
            return a + np.outer(0.6 + 11.2 * s, d) + np.outer(v * r * 0.9, side) + np.outer(w * r, [0, 0, 1])
        torches.append(GlowDots(stream, color, radius=0.05, reach=2.6))
        torches.append(Drum(a, 0.34, 0.6, cfg.STEEL, axis=d, sectors=2, stripe=cfg.GRAY))
    beams.add_body(*torches)
    show(scene, beams, 0.9)
    play_in(scene, t, 2, *beams.turn(yaw=0.2, pitch=0.3), run_time=8.0)

    # --- 2. Electron ripples refuse -----------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, beams, 0.6)
    refuse = Stage((0.0, -0.5, 0.0), zoom=1.12, yaw=0.25, pitch=0.42, sway=0.03, distance=28)
    drive(refuse, clock, 1.0)
    gap = Knob(4.4)
    field_sheet(refuse, lambda X, Z: calm(X, Z, clock.value, 0.03) + packet(X, Z, -gap.value, 0.8, k=2.8, width=0.7, phase=3 * clock.value)
                + packet(X, Z, gap.value, 0.8, k=2.8, width=0.7, phase=-3 * clock.value), cfg.ELECTRON, span_x=6.2, span_z=2.6,
                nx=74, nz=21)
    show(scene, refuse, 0.8)
    scene.play(gap.to(refuse, 1.05), run_time=2.0, rate_func=rate_functions.ease_in_quad)
    scene.play(gap.to(refuse, 2.6), run_time=1.0, rate_func=rate_functions.ease_out_cubic)
    rule = psi_note(f"Pauli, {pm.HISTORY['pauli']}: no two electrons in the same state")
    scene.play(gap.to(refuse, 1.05), FadeIn(rule, shift=UP * 0.1), run_time=1.3)
    play_in(scene, t, 3, gap.to(refuse, 3.4), *refuse.turn(yaw=0.0), run_time=3.2, rate_func=rate_functions.ease_out_cubic)

    # --- 3. Layer on layer ------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, refuse, 0.6, FadeOut(rule))
    count = Knob(0.0)
    stack = Stage((0.0, 0.1, 0.0), zoom=1.65, yaw=-0.3, pitch=0.35, sway=0.05, distance=20)
    drive(stack, clock, 1.0)
    apart = Knob(0.0)
    shell_atom(stack, clock, lambda: np.array([-apart.value, 0, 0]), count=count)
    show(scene, stack, 0.7)
    sketch = chip("layers, simplified", cfg.MUTED, cfg.FONT["tiny"]).move_to(LEFT * 5.7 + DOWN * 3.2)
    scene.play(count.to(stack, 11.0), FadeIn(sketch), run_time=4.6, rate_func=linear)
    second = shell_atom(stack, clock, lambda: np.array([apart.value, 0, 0]), phase=0.8)
    hidden(*second)
    scene.play(apart.to(stack, 2.6), *[stack.fade(b, 1.0) for b in second], stack.zoom_to(1.35), run_time=1.4)
    scene.play(apart.to(stack, 1.42), run_time=1.5, rate_func=smooth)
    scene.play(apart.to(stack, 2.3), run_time=0.8, rate_func=rate_functions.ease_out_cubic)
    play_in(scene, t, 4, apart.to(stack, 1.45), *stack.turn(yaw=0.0), run_time=1.6, rate_func=there_and_back)

    # --- 4. What you feel as solid ---------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stack, 0.6, FadeOut(sketch))
    touch = Stage((-0.9, 0.0, 0.0), zoom=1.03, yaw=-0.4, pitch=0.25, sway=0.03, distance=24)
    drive(touch, clock, 1.0)
    height = Knob(1.75)
    rng = np.random.default_rng(cfg.SEED + 10)
    gx, gz = np.meshgrid(np.linspace(-3.4, 3.4, 9), np.linspace(-1.5, 1.5, 4))
    jig = rng.uniform(0, 6, (2, gx.size))

    def slab(row, base, sign, i):
        def points():
            y = base() + sign * 0.72 * row + 0.03 * np.sin(5 * clock.value + jig[i])
            return np.column_stack([gx.ravel() + 0.38 * (row % 2), y, gz.ravel()])
        return points

    for row in range(3):
        skin = Dots(slab(row, lambda: -0.75, -1, 0), cfg.APPLE, radius=0.33)
        tip = Dots(slab(row, lambda: height.value, 1, 1), "#E9B596", radius=0.33)
        for d in (skin, tip):
            d.bias = -row
        touch.add_body(skin, tip)
    press = Knob(0.0)
    contact = GlowDots(lambda: np.column_stack([gx.ravel() + 0.1, np.full(gx.size, -0.02), gz.ravel()]), cfg.ELECTRON, radius=0.16,
                       reach=3.4, alpha=lambda: press.value)
    contact.bias = 5
    touch.add_body(contact)
    names = [tracked("fingertip", 30, "#E9B596", 1500).move_to(RIGHT * 5.6 + UP * 3.5),
             tracked("apple", 30, cfg.APPLE, 1500).move_to(RIGHT * 6.0 + DOWN * 3.3)]
    show(scene, touch, 0.8, *[FadeIn(n) for n in names])
    scene.play(height.to(touch, 0.72), run_time=1.6, rate_func=rate_functions.ease_in_quad)
    scene.play(press.to(touch, 1.0), height.to(touch, 0.66), run_time=0.7)
    finish(scene, t, touch, fill=lambda s: [height.to(touch, 0.72, rate_func=there_and_back)], drift=0.4)
