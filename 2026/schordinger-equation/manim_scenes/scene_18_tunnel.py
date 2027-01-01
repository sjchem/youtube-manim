"""Scene 18 — Through the wall. In 3D, a corkscrew wave runs at a wall that has become
very thin: most of it bounces, about 15 % comes out behind. The energy line lies below
the top of the wall: tunnelling. Then a needle of atoms scans over a metal; electrons
cross the gap, and lifting the needle by 0.1 nm cuts the current by about nine. While it
scans, the current draws the atoms as bumps.
"""

from manim_scenes.sch_props import *

T = pm.TUNNEL
PER = 0.50                             # stage units per nm in the packet film
AMP = 3.1                              # stage units per unit of ψ
N = pm.NEEDLE
STEP = 0.62                            # stage distance between atoms (0.29 nm)
NM = STEP / N.spacing                  # stage units per nm at the metal
GAP = 1.05                             # stage gap under the needle (not to scale)


class Scene18Tunnel(Scene):
    def construct(self) -> None:
        play_scene(self)


def needle_atoms() -> np.ndarray:
    """A sharp tip: one atom, then growing layers."""
    pts = [[0, 0, 0]]
    for k in range(1, 6):
        m = k + 1
        g = (np.arange(m) - (m - 1) / 2) * STEP
        pts += [[a, k * STEP * 0.86, b] for a in g for b in g if np.hypot(a, b) < (0.62 + 0.36 * k) * STEP * 1.05]
    return np.array(pts, dtype=float)


class LiveAtoms(Atoms):
    """Atoms that move together: ``shift()`` is added to every point."""

    def __init__(self, points, color: str, radius: float, shift, **kw) -> None:
        super().__init__(points, color, radius, **kw)
        self.home, self.shift = self.points.copy(), shift

    def place(self, stage, R, visibility) -> None:
        self.points = self.home + np.asarray(self.shift(), dtype=float)
        super().place(stage, R, visibility)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "18")
    clock = Clock(scene)

    # --- 0. a wall becomes thin -----------------------------------------------------------------------------------
    u, thick, seen = Knob(0.0), Knob(4.2), Knob(0.0)
    s = Stage(at=[0, 0.1, 0], zoom=1.0, yaw=-0.42, pitch=0.26, distance=20)
    x = np.linspace(-13.2, 13.2, 700)
    s.add_body(Segment(np.array([-7.0, 0, 0]), np.array([7.0, 0, 0]), cfg.MUTED, width=3, opacity=0.5))
    h, d = 1.9, 1.7
    corner = lambda px, y, z: [px * PER, y, z]
    back = lambda: np.array([corner(0, -h, -d), corner(0, h, -d), corner(0, h, d), corner(0, -h, d)])
    front = lambda: np.array([corner(thick(), -h, -d), corner(thick(), h, -d), corner(thick(), h, d), corner(thick(), -h, d)])
    lid = lambda: np.array([corner(0, h, -d), corner(thick(), h, -d), corner(thick(), h, d), corner(0, h, d)])
    near = lambda: np.array([corner(0, -h, d), corner(thick(), -h, d), corner(thick(), h, d), corner(0, h, d)])
    for f in (back, front, lid, near):
        s.add_body(LiveFace(f, cfg.WALL, 0.17, 0.8))

    def leak() -> np.ndarray:
        """The wave of an electron caught on the left, reaching a little way into a thick wall."""
        g = np.linspace(-13.2, 4.0, 500)
        k, q = np.sqrt(T.energy / pm.K0), np.sqrt((T.wall - T.energy) / pm.K0)
        phase = np.arctan2(q, k)
        y = np.where(g < 0, np.cos(k * g + phase), np.cos(phase) * np.exp(-q * np.clip(g, 0, None)))
        return np.column_stack([g * PER, 0.95 * y * soft_edge(g, -13.2, 99, 3), 0 * g])
    old = s.add_body(Curve(leak, cfg.ELECTRON, width=7, bias=20))
    show(scene, s, 0.9)
    play_in(scene, t, 1, *s.turn(yaw=-0.3, rate_func=linear), run_time=3.2)
    cue(scene, t, 4.8)
    scene.play(s.fade(old, 0.0), thick.to(s, T.thick), *s.turn(yaw=-0.2), run_time=1.9)
    thin = txt("very thin", cfg.FONT["body"], cfg.WALL).move_to([0, 3.35, 0])
    scene.play(FadeIn(thin), run_time=0.4)

    def packet() -> np.ndarray:
        psi = T.at(u(), x) * AMP
        return np.column_stack([x * PER, psi.real, psi.imag])
    flying = s.add_body(Curve(packet, cfg.ELECTRON, width=7, bias=20))
    hidden(flying)
    cue(scene, t, 8.4)
    scene.play(s.fade(flying, 1.0), run_time=0.7)
    play_in(scene, t, 1, u.to(s, 0.16, rate_func=rush_into), run_time=2.4)

    # --- 1. most of it bounces ------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(thin), u.to(s, 0.22, rate_func=linear), run_time=0.4)
    scene.play(u.to(s, 0.88, rate_func=linear), *s.turn(yaw=0.12, rate_func=linear), run_time=6.2)
    most = txt("most bounces back", cfg.FONT["body"], cfg.ELECTRON).move_to([-4.2, 2.9, 0])
    some = txt(f"about {round(100 * T.passed())} % gets through", cfg.FONT["body"], cfg.CHANCE).move_to([4.0, 2.9, 0])
    scene.play(FadeIn(most), u.to(s, 0.92, rate_func=linear), run_time=0.5)
    scene.play(FadeIn(some), u.to(s, 0.96, rate_func=linear), run_time=0.5)
    play_in(scene, t, 2, u.to(s, 1.0, rate_func=rush_from), *s.turn(yaw=0.22, rate_func=smooth), run_time=2.6)

    # --- 2. below the top of the wall -----------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, clock.motor, run_time=0.5)
    foot, unit = -2.45, 4.6
    ey = foot + unit * T.energy
    hill = VGroup(Line([-7, foot, 0], [7, foot, 0], stroke_color=cfg.LAND, stroke_width=7), Rectangle(width=1.0, height=unit * T.wall, stroke_color=cfg.LAND, stroke_width=7, fill_color=cfg.LAND, fill_opacity=0.22).move_to([0, foot + unit * T.wall / 2, 0]))
    level = dashed_path([-7, ey, 0], [7, ey, 0], cfg.TOTAL, 6, 0.95, count=46)
    need = txt("needed to climb", cfg.FONT["body"], cfg.LAND).move_to([3.4, foot + unit, 0])
    has = txt("its energy", cfg.FONT["body"], cfg.TOTAL).move_to([-5.2, ey + 0.5, 0])
    scene.play(FadeIn(hill), FadeIn(level), run_time=0.7)
    scene.play(FadeIn(has), FadeIn(need), run_time=0.5)
    go = Knob(0.0)

    def crossing() -> VGroup:
        px = -6.2 + 12.0 * go()
        dim = 0.22 if abs(px) < 0.5 else 1.0
        return glowing_dots(np.array([[px, ey, 0]]), cfg.ELECTRON, 0.2, dim)
    e = ghost(scene, crossing)
    scene.play(e.fade_to(1.0), run_time=0.3)
    scene.play(go.to(e, 0.45, rate_func=smooth), run_time=1.6)
    cue(scene, t, beat_time(scene, 2) + 5.2)
    scene.play(go.to(e, 1.0, rate_func=smooth), run_time=1.6)
    name = result_label("tunnelling", cfg.GOLD, cfg.FONT["title"]).move_to([0, 3.35, 0])
    cue(scene, t, beat_time(scene, 2) + 8.2)
    scene.play(FadeIn(name), run_time=0.6)

    # --- 3. a needle over a metal ---------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, clock.motor, run_time=0.5)
    m = Stage(at=[-1.6, -1.55, 0], zoom=1.12, yaw=-0.35, pitch=0.24, distance=18, sway=0.05)
    m.add_body(Atoms(slab(13, 2, 5, STEP), "#D8A24A", 0.335, bias=-50))
    at, rise, high = Knob(0.0), Knob(0.0), Knob(2.6)
    tip = lambda: np.array([at() * STEP, 0.67 + GAP + high() + 3.2 * rise(), 0.0])
    needle = m.add_body(LiveAtoms(needle_atoms(), "#A9BACB", 0.335, tip, bias=0))
    show(scene, m, 0.9)
    cue(scene, t, beat_time(scene, 3) + 2.0)
    scene.play(high.to(m, 0.0), *m.turn(yaw=-0.2), run_time=2.2)

    rng = np.random.default_rng(cfg.SEED + 18)
    tilt, away = rng.uniform(0, 2 * np.pi, 18), rng.uniform(0.3, 1.0, 18)

    def electrons() -> np.ndarray:
        """Crossings: their number follows the current."""
        now = float(N.current(at() * N.spacing, rise()))
        k = np.arange(18)
        on = (k + 0.5) / 18 < now
        phase = (clock() * 0.9 + k * 0.618) % 1
        a = tilt
        spread = 0.15 * away
        top = tip()[1] - 0.33
        return np.column_stack([at() * STEP + spread * np.cos(a), 0.33 + (top - 0.33) * phase, spread * np.sin(a)])[on]
    hop = m.add_body(GlowDots(electrons, cfg.ELECTRON, 0.075))
    hidden(hop)
    cue(scene, t, beat_time(scene, 3) + 7.2)
    scene.play(m.fade(hop, 1.0), run_time=0.6)
    gap_tag = txt("no contact", cfg.FONT["body"], cfg.WHITE).move_to([-5.3, 0.75, 0])
    scene.play(FadeIn(gap_tag), run_time=0.4)
    cue(scene, t, beat_time(scene, 3) + 9.0)
    mx, my, mh = 5.6, -2.55, 4.3

    def meter() -> VGroup:
        now = float(N.current(at() * N.spacing, rise()))
        return VGroup(RoundedRectangle(width=0.95, height=mh + 0.2, corner_radius=0.12, stroke_color=cfg.MUTED, stroke_width=4, fill_color=cfg.PANEL, fill_opacity=0.8).move_to([mx, my + mh / 2, 0]),
                      Rectangle(width=0.7, height=max(mh * now, 0.02), stroke_width=0, fill_color=cfg.ELECTRON, fill_opacity=0.9).move_to([mx, my + mh * now / 2, 0]))
    gauge = ghost(scene, meter)
    flow = txt("current", cfg.FONT["body"], cfg.ELECTRON).move_to([mx, my + mh + 0.55, 0])
    play_in(scene, t, 4, gauge.fade_to(1.0), FadeIn(flow), run_time=0.7)

    # --- 4. it feels single atoms ---------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(gap_tag), run_time=0.3)
    up = txt("+0.1 nm", cfg.FONT["section"], cfg.WHITE).move_to([-5.2, 1.3, 0])
    scene.play(FadeIn(up), rise.to(m, 0.1), run_time=2.4)
    less = VGroup(eq(r"\div", cfg.FONT["section"], cfg.WHITE), txt(f"{round(N.factor(0.1))}", cfg.FONT["title"], cfg.GOLD)).arrange(RIGHT, buff=0.2).move_to([mx + 1.35, my + 0.8, 0])
    cue(scene, t, beat_time(scene, 4) + 4.4)
    scene.play(FadeIn(less), run_time=0.5)
    cue(scene, t, beat_time(scene, 4) + 7.0)
    scene.play(FadeOut(up), FadeOut(less), rise.to(m, 0.0), at.to(m, -3.0), run_time=1.1)
    trail = lambda: np.linspace(-3.0, max(at(), -2.99), 160)
    lift = lambda g: 2.05 + 0.75 * (N.current(g * N.spacing) - N.current(N.spacing / 2)) / (1 - N.current(N.spacing / 2))

    def trace() -> np.ndarray:
        g = trail()
        return np.column_stack([g * STEP, lift(g), np.full(len(g), -2.2)])
    drawn = m.add_body(Curve(trace, cfg.CHANCE, width=8, bias=-60))
    hidden(drawn)
    drawn.presence = 1.0
    bumps = txt("every bump is an atom", cfg.FONT["body"], cfg.CHANCE).move_to([-1.6, -3.4, 0])
    left = time_left(scene, t, 5)
    scene.play(at.to(m, 3.0, rate_func=linear), FadeIn(bumps, rate_func=early(0.2)), run_time=max(left - 0.9, 1.0))
    finish(scene, t, m, drift=0.1)
