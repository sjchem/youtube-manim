"""Scene 05 — Three ways heat travels. A turning 3D campfire lights crossed
logs and a ring of stones. A metal rod warms along its length (computed erfc,
fast motion). Air parcels rise in separate plumes and cool as they climb.
Travelling electromagnetic waves reach a face across the space beside the
fire. Each mode gets one callout, then conduction and convection return
together as the main mechanisms inside heat exchangers.
"""

from manim_scenes.lesson_flow import *

FIRE = np.array([-1.15, -1.84, 0.0])
WATCHER = np.array([-5.34, -0.75, 0.12])
CALLOUT = np.array([4.75, 1.18, 0.0])


class Scene05ThreeWays(Scene):
    def construct(self) -> None:
        play_scene(self)


def flame(stage: Stage, base, height: float, width: float, color: str, phase: float) -> Solid:
    """A flickering tapered volume with curved, stacked cross-sections."""
    levels = np.array([0.0, 0.15, 0.32, 0.52, 0.72, 0.89, 1.0])
    profile = width * np.array([0.38, 0.83, 1.0, 0.77, 0.48, 0.24, 0.015])
    angles = np.linspace(0, TAU, 10, endpoint=False)
    count = len(angles)
    faces = [
        [j * count + k, j * count + (k + 1) % count,
         (j + 1) * count + (k + 1) % count, (j + 1) * count + k]
        for j in range(len(levels) - 1) for k in range(count)
    ]
    faces.append(list(range(count)))

    def vertices():
        t = 5.5 * stage.clock + phase
        lift = height * (1 + 0.095 * math.sin(t) + 0.04 * math.sin(2.4 * t))
        lean = 0.22 * levels**1.65 * np.sin(0.82 * t + 5.7 * levels)
        twist = angles[None, :] + 0.53 * levels[:, None]
        radial = profile[:, None] * (1 + 0.10 * np.cos(3 * twist + t))
        x = radial * np.cos(twist) + lean[:, None]
        y = np.broadcast_to(lift * levels[:, None], x.shape)
        z = radial * 0.78 * np.sin(twist) + 0.10 * levels[:, None] * math.cos(0.92 * t)
        return base + np.stack((x, y, z), axis=-1).reshape(-1, 3)

    body = Solid(vertices, faces, color, edge=color)
    body.rgb *= 1.27  # The flame emits light as well as receiving the stage shading.
    for panel in body.faces:
        panel.set_stroke(width=0)
    return body


def campfire(stage: Stage) -> tuple[Body, ...]:
    """Crossed logs, cut end grain, a stone ring, and layered flames."""
    ground = FIRE - UP * 0.56
    pool = Disc(ground, 2.19, "#DE7546", opacity=0.24, soft=True, bias=-5.0)
    glow = Halo(Ball(FIRE + UP * 0.65, 0.76, cfg.HOT, layers=3), "#FF6A35", reach=2.7, layers=24, peak=0.18)
    glow.bias = -3.0
    stones = []
    rng = np.random.default_rng(cfg.SEED + 52)
    outline = [(-0.88, -0.52), (-1.0, 0.0), (-0.62, 0.43), (0.42, 0.56), (1.0, 0.0), (0.79, -0.52)]
    vertices, faces = prism(outline, 0.7)
    for i, angle in enumerate(np.linspace(0, TAU, 12, endpoint=False)):
        centre = ground + np.array([1.51 * math.cos(angle), 0.11, 1.36 * math.sin(angle)])
        scale = np.array([rng.uniform(0.24, 0.35), rng.uniform(0.19, 0.30), rng.uniform(0.24, 0.32)])
        shape = (vertices * scale) @ mu.rotation_y(angle + 0.8).T + centre
        color = ("#71828A", "#667A87", "#829098")[i % 3]
        stones.append(Solid(shape, faces, color, edge="#3B505F"))

    logs = []
    for offset, direction, radius, length in (
        ((-0.09, -0.29, -0.02), (0.91, 0.0, 0.54), 0.21, 1.14),
        ((0.01, -0.18, 0.09), (0.76, 0.12, -0.72), 0.22, 1.12),
        ((0.13, -0.22, -0.43), (0.94, -0.11, 0.14), 0.16, 0.90),
    ):
        centre, axis = FIRE + np.array(offset), mu.unit(direction)
        logs.append(Drum(centre, radius, length, cfg.WOOD_DARK, axis=axis, sectors=2, stripe=cfg.WOOD_DARK))
        for sign in (-1, 1):
            end = centre + sign * (length + 0.008) * axis
            for scale, color in ((0.89, "#A96F45"), (0.65, "#7D4A30"), (0.48, "#C78F5E"), (0.23, "#A86B48")):
                logs.append(Disc(end, radius * scale, color, normal=axis, opacity=1,
                                 bias=(1 - scale) * 0.022))
    flames = (
        flame(stage, FIRE + [-0.38, 0.03, -0.16], 2.08, 0.53, "#F85831", 1.1),
        flame(stage, FIRE + [0.34, 0.06, -0.09], 1.83, 0.50, "#FF9036", 3.2),
        flame(stage, FIRE + [-0.04, 0.02, 0.32], 1.53, 0.43, "#FFB946", 0.0),
        flame(stage, FIRE + [0.10, 0.01, 0.56], 0.97, 0.31, "#FFE385", 2.4),
    )
    return (pool, glow, *stones, *logs, *flames)


class HeatedRod(Body):
    """Lit cylindrical sections coloured by the existing conduction model."""

    class Section(Drum):
        SIDES = 20
        BANDS = 6

    def __init__(self, seconds: Knob) -> None:
        super().__init__()
        self.seconds = seconds
        start = FIRE + np.array([0.12, 0.63, 0.35])
        span = np.array([3.62, 1.12, -0.48])
        self.samples = (np.arange(19) + 0.5) / 19
        axis = mu.unit(span)
        half_step = np.linalg.norm(span) / (2 * len(self.samples))
        self.sections = [
            self.Section(start + span * s, 0.135, half_step * 1.025, cfg.STEEL, axis=axis, sectors=2, stripe=cfg.STEEL)
            for s in self.samples
        ]
        for body in self.sections:
            body.edge.set_stroke(width=0)
        self.mob = VGroup(*(body.mob for body in self.sections))
        self.keep_in_frame = True

    def place(self, stage: Stage, R: np.ndarray, visibility: float) -> None:
        theta = hm.spread(self.samples, self.seconds(), 1.0)
        for body, fraction in zip(self.sections, theta):
            body.rgb = body.stripe_rgb = np.array(ManimColor(temp_color(fraction)).to_rgb())
            body.place(stage, R, visibility)
        layers = sorted(self.sections, key=lambda section: section.depth_key)
        self.depth_key = float(np.mean([section.depth_key for section in layers]))
        self.mob.submobjects = [section.mob for section in layers]


class WarmAir(Body):
    """Parcels rise, spread and fade into the cooler air in three dimensions."""

    def __init__(self, count: int = 19) -> None:
        super().__init__()
        rng = np.random.default_rng(cfg.SEED + 51)
        self.offset = rng.uniform([-0.53, -0.42], [0.53, 0.42], size=(count, 2))
        self.phase = rng.uniform(0, 1, count)
        self.wobble = rng.uniform(0, TAU, count)
        self.dots = VGroup(*(Circle(radius=1, stroke_width=0, fill_opacity=1) for _ in range(count)))
        self.template = self.dots[0].points.copy()
        self.mob = self.dots

    def place(self, stage: Stage, R: np.ndarray, visibility: float) -> None:
        lift = (self.phase + 0.24 * stage.clock) % 1.0
        wave = 7.5 * lift + self.wobble
        x = self.offset[:, 0] * (1 + 0.95 * lift) + 0.20 * np.sin(wave)
        z = self.offset[:, 1] + 0.15 * np.cos(wave)
        world = FIRE + np.column_stack((x, 1.47 + 3.42 * lift, z))
        screen, zoom, depth = stage.project(world, R)
        self.depth_key = float(np.mean(depth))
        for dot, point, size, a in zip(self.dots, screen, zoom, lift):
            dot.points = self.template * (size * (0.095 + 0.034 * a)) + point
            opacity = visibility * 0.86 * min(1.0, 8 * a) * (1 - a) ** 0.5
            dot.set_fill(temp_color(1 - 0.81 * a), opacity=opacity)


def viewer() -> tuple[Body, ...]:
    """A simple extruded profile facing the fire."""
    profile = [(-0.59, 0.13), (-0.48, 0.53), (-0.15, 0.75), (0.22, 0.70), (0.49, 0.47),
               (0.55, 0.17), (0.49, -0.25), (0.32, -0.59), (-0.07, -0.64), (-0.44, -0.40)]
    neck = [(-0.54, -0.59), (0.14, -0.59), (0.66, -1.42), (-0.92, -1.42)]
    nose = [(0.45, 0.22), (0.73, -0.04), (0.48, -0.14)]
    shapes = []
    for outline, depth, position, color in (
        (neck, 0.27, WATCHER - 0.14 * OUT, "#46677F"),
        (profile, 0.32, WATCHER, cfg.SKIN),
        (nose, 0.086, WATCHER + 0.21 * OUT, cfg.SKIN),
    ):
        vertices, faces = prism(outline, depth)
        shapes.append(Solid(vertices + position, faces, color))
    eye = Disc(WATCHER + [0.29, 0.22, 0.327], 0.055, cfg.BG, normal=OUT, opacity=1)
    return (*shapes, eye)


def rays(stage: Stage) -> tuple[Curve, ...]:
    t = np.linspace(0.0, 1.0, 65)

    def wave(k: int):
        a = FIRE + np.array([-0.46, 1.0 + 0.26 * k, 0.54 - 0.28 * k])
        b = WATCHER + np.array([0.81, -0.17 + 0.23 * k, 0.30 - 0.11 * k])
        offset = 0.11 * np.sin(26 * t - 8 * stage.clock + k) * np.sin(PI * t)
        return a + t[:, None] * (b - a) + offset[:, None] * UP

    return tuple(Curve(lambda k=k: wave(k), cfg.HOT, width=3, opacity=0.83) for k in range(3))


def mode_label(name: str, description: str) -> VGroup:
    return VGroup(chip(name, cfg.RESULT, cfg.FONT["label"]),
                  txt(description, cfg.FONT["small"], cfg.WHITE)).arrange(DOWN, buff=0.25).move_to(CALLOUT)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "05", "Three ways heat travels")
    stage = Stage(at=[0, 0.05, 0], zoom=1.09, yaw=0.36, pitch=0.45, sway=0.055, distance=24)
    stage.add_body(*campfire(stage))
    show(scene, stage, 0.95)
    play_in(scene, t, 1, *stage.turn(yaw=0.24, pitch=0.39), run_time=3.9)

    # Heat spreads along the rod.
    beat(scene, t, 1)
    heat_t = Knob(0.002)
    rod = HeatedRod(heat_t)
    rod.presence = 0.0
    stage.add_body(rod)
    conduction = mode_label("Conduction", "Particle to particle")
    fast = txt("Fast motion", cfg.FONT["tiny"], cfg.MUTED).next_to(conduction, DOWN, buff=0.34)
    scene.play(stage.fade(rod, 1.0), run_time=0.8)
    scene.play(heat_t.to(stage, 0.6, rate_func=linear), *stage.turn(yaw=0.07, pitch=0.37), run_time=4.5)
    scene.play(FadeIn(conduction, shift=LEFT * 0.1), heat_t.to(stage, 0.75), run_time=0.8)
    play_in(scene, t, 2, FadeIn(fast), heat_t.to(stage, 0.9), run_time=1.0)

    # Buoyant air carries heat upward.
    beat(scene, t, 2)
    air = WarmAir()
    air.presence = 0.0
    stage.add_body(air)
    convection = mode_label("Convection", "Conduction + moving fluid")
    scene.play(FadeOut(conduction), FadeOut(fast), stage.fade(rod, 0.0), stage.fade(air, 1.0), run_time=0.9)
    scene.play(*stage.turn(yaw=-0.14, pitch=0.36), heat_t.to(stage, 1.12), run_time=2.5)
    scene.play(FadeIn(convection, shift=LEFT * 0.1), run_time=0.8)
    play_in(scene, t, 3, *stage.turn(yaw=-0.05, pitch=0.40), heat_t.to(stage, 1.3), run_time=3.0)

    # Radiation reaches the face across the space beside the fire.
    beat(scene, t, 3)
    audience = viewer()
    pulses = rays(stage)
    for part in (*audience, *pulses):
        part.presence = 0.0
    stage.add_body(*audience, *pulses)
    radiation = mode_label("Radiation", "Electromagnetic waves")
    scene.play(FadeOut(convection), stage.fade(air, 0.0),
               *[stage.fade(part, 1.0) for part in audience], run_time=0.8)
    scene.play(*[stage.fade(pulse, 1.0) for pulse in pulses], run_time=1.0)
    scene.play(*stage.turn(yaw=0.13, pitch=0.42), heat_t.to(stage, 1.7), run_time=3.0)
    play_in(scene, t, 4, FadeIn(radiation, shift=LEFT * 0.1), run_time=0.8)

    # The two modes used in the rest of the lesson.
    beat(scene, t, 4)
    scene.play(FadeOut(radiation), *[stage.fade(part, 0.0) for part in (*audience, *pulses)],
               stage.fade(rod, 1.0), stage.fade(air, 0.9), run_time=0.8)
    focus = VGroup(txt("Inside heat exchangers", cfg.FONT["small"], cfg.HEAT),
                   chip("Conduction", cfg.RESULT, cfg.FONT["label"]),
                   chip("Convection", cfg.RESULT, cfg.FONT["label"])).arrange(DOWN, buff=0.28).move_to(CALLOUT)
    scene.play(FadeIn(focus, shift=LEFT * 0.12), run_time=0.9)
    finish(scene, t, stage=stage, drift=0.13, fill=lambda seconds: [heat_t.to(stage, 2.6, rate_func=linear)])
