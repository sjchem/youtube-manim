"""Scene 13 — Drude's pinball machine. Paul Drude's portrait (1900). A box of
faint ion cores; electrons fly in straight lines and scatter in random new
directions, leaving short fading trails (a seeded simulation from
``physics_models.drude_walk``). Switch on a field and the flights bend into
arcs; one gold electron's long trail shows the slow net drift. σ = ne²τ/m
names what Drude linked. The heat-capacity test: the classical bar towers
over the electrons' measured share (about one percent, computed from the
Sommerfeld result). Sommerfeld and Bloch take over; the ball becomes a wave.
"""

from manim_scenes.common import *

BOX = (6.2, 2.3)
TRAIL = 10
N = 16


class Scene13Drude(Scene):
    def construct(self) -> None:
        play_scene(self)


def swarm(times: np.ndarray, paths: np.ndarray, clock: "Knob", centre, highlight: int | None = None) -> VGroup:
    """Electron dots with short trails following precomputed (steps, n, 2) paths."""
    centre = np.asarray(centre, dtype=float)
    dt = times[1] - times[0]

    def build():
        i = int(min(clock.value / dt, len(times) - 1))
        group = VGroup()
        for k in range(paths.shape[1]):
            length = 60 if k == highlight else TRAIL
            seg = paths[max(0, i - length):i + 1, k]
            jumps = np.where(np.linalg.norm(np.diff(seg, axis=0), axis=1) > 1.0)[0]
            if len(jumps):
                seg = seg[jumps[-1] + 1:]
            color = cfg.GOLD if k == highlight else cfg.ELECTRON
            if len(seg) > 1:
                pts = [centre + [x, y, 0] for x, y in seg]
                group.add(VMobject(stroke_color=color, stroke_width=4 if k == highlight else 3,
                                   stroke_opacity=0.65).set_points_as_corners(pts))
            group.add(glow_dot(centre + [*paths[i, k], 0], color, 0.08 if k != highlight else 0.11, reach=2.6))
        return group

    return live(VGroup(), build)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "13", "Drude's pinball machine")
    drude = portrait("drude", "Paul Drude", pm.HISTORY["drude"], height=4.0).move_to(LEFT * 3.4 + DOWN * 0.1)
    first = VGroup(txt("the first microscopic", cfg.FONT["section"], cfg.WHITE),
                   txt("theory of conduction", cfg.FONT["section"], cfg.WHITE)).arrange(DOWN, buff=0.2)
    first.move_to(RIGHT * 3.4 + UP * 0.2)
    scene.play(FadeIn(drude, shift=RIGHT * 0.2), run_time=0.9)
    scene.play(FadeIn(first, shift=LEFT * 0.15), run_time=0.9)
    after = txt(f"{pm.HISTORY['drude'] - pm.HISTORY['thomson']} years after the electron", cfg.FONT["body"], cfg.ELECTRON)
    after.next_to(first, DOWN, buff=0.5)
    scene.play(FadeIn(after), run_time=0.6)

    # --- 2. A classical gas bouncing around ---------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.5)
    centre = DOWN * 0.2
    frame = RoundedRectangle(width=2 * BOX[0] + 0.4, height=2 * BOX[1] + 0.4, corner_radius=0.2, stroke_color=cfg.MUTED,
                             stroke_width=3, fill_color=cfg.PANEL, fill_opacity=0.5).move_to(centre)
    ions = lattice_2d(13, 5, 1.0, at=centre, radius=0.16)
    ions.set_opacity(0.4)
    times, free = pm.drude_walk(N, 30.0, speed=2.6, tau=0.5, box=BOX, seed=cfg.SEED % 1000)
    clock = Knob(0.0)
    gas = swarm(times, free, clock, centre)
    drive(gas, clock, 1.0)
    scene.play(FadeIn(frame), FadeIn(ions), run_time=0.8)
    scene.add(gas)
    classical = caption("a classical gas of electrons", cfg.ELECTRON)
    scene.play(FadeIn(classical), run_time=0.6)

    # --- 3. Field on: arcs, collisions, slow drift ----------------------------------------------------------------------
    beat(scene, t, 2)
    gas.clear_updaters()
    times2, pushed = pm.drude_walk(N, 30.0, speed=2.6, tau=0.5, accel=(-2.4, 0.0), box=BOX, seed=cfg.SEED % 1000 + 1)
    clock2 = Knob(0.0)
    gas2 = swarm(times2, pushed, clock2, centre, highlight=0)
    drive(gas2, clock2, 1.0)
    field = field_arrow(LEFT * 2.0 + UP * 3.05, RIGHT * 2.0 + UP * 3.05, cfg.E_FIELD, width=0.1, tip_len=0.35)
    e_lab = eq(r"\vec E", cfg.FONT["section"], cfg.E_FIELD).next_to(field, RIGHT, buff=0.25)
    scene.remove(gas)
    scene.add(gas2)
    scene.play(field.grow_in(), FadeIn(e_lab), run_time=0.8)
    steps = caption("acceleration + scattering → drift", cfg.GOLD)
    scene.play(fade_through(classical, steps), run_time=0.8)

    # --- 4. What it linked ------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    gas2.clear_updaters()
    clear(scene, run_time=0.5)
    sigma = eq(r"\sigma = \frac{n\,e^2\,\tau}{m}", cfg.FONT["hero"], cfg.WHITE).move_to(UP * 0.6)
    tags = VGroup(chip("electron density  n", cfg.ELECTRON), chip("time between collisions  τ", cfg.GOLD)).arrange(RIGHT, buff=0.8)
    tags.move_to(DOWN * 1.9)
    scene.play(Write(sigma), run_time=1.4)
    scene.play(LaggedStart(*[FadeIn(x, shift=UP * 0.1) for x in tags], lag_ratio=0.4), run_time=1.0)

    # --- 5. The heat-capacity failure -------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    ratio = pm.electronic_heat_ratio()
    base_y = -2.5
    baseline = Line([-5.2, base_y, 0], [5.2, base_y, 0], stroke_color=cfg.MUTED, stroke_width=3)
    tall = Rectangle(width=2.0, height=5.0, stroke_color=cfg.RED, stroke_width=4, fill_color=cfg.RED, fill_opacity=0.18)
    tall.move_to([-2.8, base_y, 0], aligned_edge=DOWN)
    small = Rectangle(width=2.0, height=max(5.0 * ratio, 0.06), stroke_width=0, fill_color=cfg.VALID, fill_opacity=0.95)
    small.move_to([2.8, base_y, 0], aligned_edge=DOWN)
    names = VGroup(txt("classical gas prediction", cfg.FONT["small"], cfg.RED).next_to(tall, DOWN, buff=0.2),
                   txt("real electrons", cfg.FONT["small"], cfg.VALID).next_to(small, DOWN, buff=0.2))
    title = txt("electrons' share of the heat capacity", cfg.FONT["body"], cfg.WHITE).move_to(UP * 3.1)
    scene.play(FadeIn(title), Create(baseline), run_time=0.7)
    scene.play(GrowFromEdge(tall, DOWN), FadeIn(names[0]), run_time=1.2)
    scene.play(GrowFromEdge(small, DOWN), FadeIn(names[1]), run_time=0.9)
    pct = result_label(f"≈ {round(100 * ratio)} %", cfg.VALID, cfg.FONT["title"]).next_to(small, UP, buff=0.4)
    room = txt("at room temperature", cfg.FONT["small"], cfg.MUTED).next_to(pct, UP, buff=0.35)
    scene.play(FadeIn(pct, scale=1.2), FadeIn(room), run_time=0.8)
    fail = cross_mark(0.35).next_to(tall, UP, buff=0.3)
    scene.play(Create(fail), run_time=0.6)

    # --- 6. Sommerfeld and Bloch ---------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    som = portrait("sommerfeld", "Arnold Sommerfeld", "1927", height=3.3).move_to(LEFT * 3.4 + UP * 0.5)
    blo = portrait("bloch", "Felix Bloch", pm.HISTORY["bloch"], height=3.3).move_to(RIGHT * 3.4 + UP * 0.5)
    chips = VGroup(chip("quantum statistics", cfg.QUANTUM).next_to(som, DOWN, buff=0.75),
                   chip("the periodic crystal", cfg.QUANTUM).next_to(blo, DOWN, buff=0.75))
    scene.play(FadeIn(som, shift=UP * 0.15), FadeIn(chips[0]), run_time=1.0)
    scene.play(FadeIn(blo, shift=UP * 0.15), FadeIn(chips[1]), run_time=1.0)

    # --- 7. Abandon the balls -----------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.5)
    ball = bead(LEFT * 3.5, cfg.ELECTRON, 0.45, glow=1.0)
    packet = wave_curve(lambda x: np.cos(5 * x) * np.exp(-(x / 1.3) ** 2), -3.5, 3.5, cfg.QUANTUM, x_offset=3.0, scale_y=1.4,
                        width=6)
    arrow = Arrow(LEFT * 2.6, LEFT * 0.4, color=cfg.MUTED, stroke_width=6, buff=0)
    scene.play(FadeIn(ball, scale=0.7), run_time=0.6)
    scene.play(GrowArrow(arrow), Create(packet), run_time=1.4)
    states = caption("the quantum states of a whole crystal", cfg.QUANTUM)
    scene.play(FadeIn(states), run_time=0.7)
    finish(scene, t, fill=lambda s: [packet.animate.shift(RIGHT * 0.4)])
