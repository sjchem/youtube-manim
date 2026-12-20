"""Electricity props: the 3D circuit (the film's hero), copper wire swarms,
charges, portraits, energy bands and field marks.

Colours come from config, so every prop follows the PsiField palette.
"""

from manim_scenes.common import *
from manim_scenes.common import _LiveMixin  # noqa: F401  (underscore names don't star-export)

# ----------------------------------------------------------------------------
# Props on a stage
# ----------------------------------------------------------------------------


def floor(stage: Stage, y: float = 0.0, reach: float = 6.0, step: float = 0.5, color: str = cfg.GRID,
          opacity: float = 0.3, centre=(0.0, 0.0)) -> Grid:
    grid = Grid((centre[0], y, centre[1]), (1, 0, 0), (0, 0, 1), (-reach, reach), (-reach, reach), step=step,
                major=4, color=color, opacity=opacity)
    stage.add_body(grid)
    return grid


def axis_line(stage: Stage, a, b, color: str = cfg.MUTED, opacity: float = 0.75, width: float = 3.0) -> Segment:
    line = Segment(a, b, color, width=width, opacity=opacity, dashed=True)
    stage.add_body(line)
    return line


class WireSwarm:
    """A translucent copper wire along x with electrons inside it.

    Each electron jiggles quickly about its own spot (``clock`` drives the
    jiggle) and all share one slow displacement along the wire (``drift``),
    wrapped round the wire's length. ``where()`` gives the live positions."""

    def __init__(self, stage: Stage, *, radius: float = 1.15, length: float = 9.0, count: int = 140, seed: int = 1,
                 jiggle: float = 0.16, dot_radius: float = 0.06, centre=(0.0, 0.0, 0.0), body: bool = True) -> None:
        self.stage, self.radius, self.length = stage, radius, length
        self.clock, self.drift = Knob(0.0), Knob(0.0)
        self.centre = np.asarray(centre, dtype=float)
        rng = np.random.default_rng(cfg.SEED + seed)
        r = radius * 0.85 * np.sqrt(rng.random(count))
        phi = rng.random(count) * 2 * np.pi
        self.base = np.column_stack([rng.uniform(-length / 2, length / 2, count), r * np.cos(phi), r * np.sin(phi)])
        self.freq = rng.uniform(2.0, 4.5, (count, 3))
        self.phase = rng.random((count, 3)) * 2 * np.pi
        self.jiggle = jiggle
        self.body = None
        if body:
            self.body = Drum(self.centre, radius, length / 2, cfg.COPPER, axis=(1, 0, 0), opacity=0.16, sectors=2,
                             stripe=cfg.COPPER, rim=cfg.COPPER)
            self.body.bias = -50
            stage.add_body(self.body)
        self.dots = GlowDots(self.where, cfg.ELECTRON, radius=dot_radius)
        stage.add_body(self.dots)

    def where(self) -> np.ndarray:
        p = self.base + self.jiggle * np.sin(self.freq * self.clock.value + self.phase)
        p[:, 0] = (p[:, 0] + self.drift.value + self.length / 2) % self.length - self.length / 2
        return p + self.centre

    def run(self, rate: float = 1.0) -> Callable:
        return drive(self.stage, self.clock, rate)


# ----------------------------------------------------------------------------
# Numbers: always from the model, formatted the way they are spoken
# ----------------------------------------------------------------------------


def sci(value: float, digits: int = 1) -> str:
    """On-screen scientific notation matching ``ed.sci_words``: '7.3\\times10^{-5}'."""
    return ed.sci_tex(value, digits)


# ----------------------------------------------------------------------------
# Charges: electrons, ions, holes
# ----------------------------------------------------------------------------


def electron_dot(point=ORIGIN, radius: float = 0.08, color: str = cfg.ELECTRON) -> VGroup:
    """The film's electron: a small glowing blue dot."""
    return glow_dot(point, color, radius, reach=3.0)


def ion(point=ORIGIN, radius: float = 0.22, color: str = cfg.ION, sign: bool = True) -> VGroup:
    """A positive ion core: a polished copper bead with a '+'."""
    group = bead(point, color, radius)
    if sign:
        plus = VGroup(Line(LEFT, RIGHT), Line(DOWN, UP)).set_stroke(cfg.BG, width=max(2.0, 14 * radius))
        plus.scale(radius * 0.42).move_to(point)
        group.add(plus)
    return group


def hole(point=ORIGIN, radius: float = 0.13) -> VGroup:
    """A hole: an empty rose ring with a faint glow."""
    ring = Circle(radius=radius, stroke_color=cfg.HOLE, stroke_width=4, fill_opacity=0)
    glow = Circle(radius=radius * 1.8, stroke_width=0, fill_color=cfg.HOLE, fill_opacity=0.12)
    return VGroup(glow, ring).move_to(point)


def charge_sign(sign: str, point=ORIGIN, size: float = 0.22, color: str | None = None) -> VGroup:
    """A bold + or - mark (rose for +, blue for -)."""
    color = color or (cfg.POSITIVE if sign == "+" else cfg.ELECTRON)
    parts = [Line(LEFT * size, RIGHT * size)]
    if sign == "+":
        parts.append(Line(DOWN * size, UP * size))
    return VGroup(*parts).set_stroke(color, width=8).move_to(point)


def lattice_2d(cols: int, rows: int, spacing: float = 1.0, at=ORIGIN, radius: float = 0.2,
               color: str = cfg.ION, sign: bool = True) -> VGroup:
    """A rectangular patch of ion cores (2D cross-section of a crystal)."""
    group = VGroup()
    for i in range(cols):
        for j in range(rows):
            p = np.array([(i - (cols - 1) / 2) * spacing, (j - (rows - 1) / 2) * spacing, 0.0])
            group.add(ion(p, radius, color, sign))
    return group.move_to(at)


# ----------------------------------------------------------------------------
# Scientists and their words
# ----------------------------------------------------------------------------

PORTRAIT_FILES = {p.stem for p in cfg.IMAGES.glob("*.jpg")}


def portrait(key: str, name: str, year: int | str, height: float = 3.4, note: str | None = None) -> Group:
    """A framed portrait (public-domain image, see assets/images/README.md),
    with the name beneath and a gold year chip on the frame. A scientist with
    no free portrait gets a drawn medallion with initials instead."""
    if key in PORTRAIT_FILES:
        picture = ImageMobject(str(cfg.IMAGES / f"{key}.jpg"))
        picture.set_resampling_algorithm(RESAMPLING_ALGORITHMS["bicubic"])
        picture.scale_to_fit_height(height)
        if picture.width > height * 0.86:
            picture.scale_to_fit_width(height * 0.86)
        inner = picture
    else:
        initials = "".join(part[0] for part in name.replace("-", " ").split() if part[0].isupper())[:3]
        disc = Circle(radius=height * 0.36, stroke_width=0, fill_color=cfg.PANEL_2, fill_opacity=1)
        ring = Circle(radius=height * 0.36, stroke_color=cfg.MUTED, stroke_width=3, fill_opacity=0)
        letters = txt(initials, int(height * 30), cfg.MUTED)
        inner = VGroup(disc, ring, letters.move_to(disc))
        inner.set(height=height * 0.8)
    frame = RoundedRectangle(width=inner.width + 0.18, height=inner.height + 0.18, corner_radius=0.12,
                             stroke_color=cfg.GOLD, stroke_width=4, fill_color=cfg.PANEL, fill_opacity=1)
    glow = RoundedRectangle(width=inner.width + 0.34, height=inner.height + 0.34, corner_radius=0.16,
                            stroke_color=cfg.GOLD, stroke_width=14, stroke_opacity=0.14, fill_opacity=0)
    inner.move_to(frame)
    glow.move_to(frame)
    label = txt(name, cfg.FONT["small"], cfg.WHITE)
    fit_width(label, max(frame.width + 1.6, 3.6))
    label.next_to(frame, DOWN, buff=0.2)
    year_chip = chip(str(year), cfg.GOLD, cfg.FONT["small"]).move_to(frame.get_corner(UR) + LEFT * 0.35 + DOWN * 0.05)
    parts = [glow, frame, inner, label, year_chip]
    if note:
        parts.append(txt(note, cfg.FONT["tiny"], cfg.MUTED).next_to(label, DOWN, buff=0.12))
    card = Group(*parts)
    card.frame, card.picture, card.label, card.year = frame, inner, label, year_chip
    return card


def quote_card(lines: Sequence[str], who: str, width: float = 8.2, color: str = cfg.WHITE) -> VGroup:
    """An exact historical sentence on a panel: italic body, gold attribution."""
    body = VGroup(*[Text(line, font=cfg.FONT_FAMILY, slant=ITALIC, font_size=cfg.FONT["small"], color=color)
                    for line in lines]).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
    for line in body:
        line.set_stroke(cfg.BG, width=0.75, opacity=0.85, background=True)
    fit_width(body, width - 0.8)
    mark = Text("“", font=cfg.FONT_FAMILY, font_size=96, color=cfg.GOLD, weight=BOLD)
    decorative(mark)
    attribution = txt("— " + who, cfg.FONT["tiny"], cfg.GOLD)
    block = VGroup(body, attribution).arrange(DOWN, buff=0.28, aligned_edge=RIGHT)
    back = panel(max(width, block.width + 0.8), block.height + 0.8, cfg.GOLD, 0.9).move_to(block)
    mark.next_to(back.get_corner(UL), DR, buff=0.06).shift(UP * 0.18)
    card = VGroup(back, block, mark)
    card.body, card.attribution = body, attribution
    return card


# ----------------------------------------------------------------------------
# Bands and levels
# ----------------------------------------------------------------------------


def level(y: float, x0: float, x1: float, color: str = cfg.STATE, width: float = 5) -> Line:
    return Line([x0, y, 0], [x1, y, 0], stroke_color=color, stroke_width=width)


def band_box(bottom: float, top: float, x0: float, x1: float, fill: float = 0.0, color: str = cfg.STATE,
             filled_color: str = cfg.ELECTRON) -> VGroup:
    """An energy band from ``bottom`` to ``top`` (screen y): an outline, and the
    occupied part (``fill`` 0..1 from the bottom) shaded electron blue."""
    outline = Rectangle(width=x1 - x0, height=top - bottom, stroke_color=color, stroke_width=3,
                        fill_color=color, fill_opacity=0.08).move_to([(x0 + x1) / 2, (top + bottom) / 2, 0])
    h = max((top - bottom) * fill, 0.001)
    occupied = Rectangle(width=x1 - x0, height=h, stroke_width=0, fill_color=filled_color,
                         fill_opacity=0.75 if fill > 0 else 0).move_to([(x0 + x1) / 2, bottom + h / 2, 0])
    group = VGroup(outline, occupied)
    group.outline, group.occupied = outline, occupied
    return group


def fermi_line(y: float, x0: float, x1: float, label: bool = True, color: str = cfg.GOLD) -> VGroup:
    line = DashedLine([x0 - 0.2, y, 0], [x1 + 0.2, y, 0], dash_length=0.16, stroke_color=color, stroke_width=4)
    group = VGroup(line)
    if label:
        group.add(eq("E_F", cfg.FONT["label"], color).next_to(line, RIGHT, buff=0.15))
    return group


def band_column(kind: str, at=ORIGIN, width: float = 2.4, height: float = 4.6, gap: float | None = None,
                name: str | None = None) -> VGroup:
    """One material's bands: 'metal' (Fermi level inside a band), or a valence
    band, a gap scaled to ``gap`` (screen units) and an empty conduction band."""
    cx, cy = at[0], at[1]
    x0, x1 = cx - width / 2, cx + width / 2
    bottom = cy - height / 2
    group = VGroup()
    if kind == "metal":
        band = band_box(bottom, bottom + height * 0.78, x0, x1, fill=0.55)
        ef = fermi_line(bottom + height * 0.78 * 0.55, x0, x1, label=False)
        group.add(band, ef)
        group.bands, group.ef = [band], ef
    else:
        g = gap if gap is not None else height * 0.3
        vb_top = cy - g / 2
        cb_bottom = cy + g / 2
        vb = band_box(max(bottom, vb_top - 1.4), vb_top, x0, x1, fill=1.0)
        cb = band_box(cb_bottom, cb_bottom + 1.4, x0, x1, fill=0.0)
        group.add(vb, cb)
        group.bands = [vb, cb]
        group.vb, group.cb = vb, cb
    if name:
        tag = txt(name, cfg.FONT["small"], cfg.WHITE).next_to(group, DOWN, buff=0.25)
        fit_width(tag, width + 1.0)
        group.add(tag)
        group.tag = tag
    return group


# ----------------------------------------------------------------------------
# Field marks (2D)
# ----------------------------------------------------------------------------


def field_arrow(tail, tip, color: str = cfg.E_FIELD, width: float = 0.07, tip_len: float = 0.24,
                live: bool = True) -> VecArrow:
    return VecArrow(tail, tip, color, width=width, tip_len=tip_len, live=live)


def b_loop(centre, radius: float, color: str = cfg.B_FIELD, clockwise: bool = False, width: float = 4) -> VGroup:
    """A magnetic field loop with two arrowheads showing its sense."""
    centre = np.asarray(centre, dtype=float)
    circle = Circle(radius=radius, stroke_color=color, stroke_width=width, fill_opacity=0).move_to(centre)
    heads = VGroup()
    for a in (PI / 2, 3 * PI / 2):
        p = centre + radius * np.array([np.cos(a), np.sin(a), 0.0])
        d = np.array([-np.sin(a), np.cos(a), 0.0]) * (-1 if clockwise else 1)
        side = np.array([-d[1], d[0], 0.0])
        heads.add(Polygon(p + d * 0.16, p - d * 0.1 + side * 0.12, p - d * 0.1 - side * 0.12, stroke_width=0,
                          fill_color=color, fill_opacity=1))
    return VGroup(circle, heads)


def wave_curve(f: Callable[[float], float], x0: float, x1: float, color: str, *, y0: float = 0.0, scale_y: float = 1.0,
               x_offset: float = 0.0, width: float = 5, samples: int = 200, glow: bool = True) -> VGroup:
    """A glowing curve y = y0 + scale_y f(x) between screen x0 and x1."""
    xs = np.linspace(x0, x1, samples)
    pts = [np.array([x + x_offset, y0 + scale_y * f(x), 0.0]) for x in xs]
    core = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0).set_points_smoothly(pts)
    group = VGroup()
    if glow:
        group.add(core.copy().set_stroke(color, width=width * 3.2, opacity=0.14))
    group.add(core)
    group.core = core
    return group


def log_axis(lo: int, hi: int, length: float = 12.0, at=ORIGIN, tick_every: int = 2, label_size: int = 28) -> VGroup:
    """A horizontal powers-of-ten axis from 10^lo to 10^hi; ``axis.x_of(v)`` maps a value to screen x."""
    left = np.asarray(at, dtype=float) + LEFT * length / 2
    line = Line(left, left + RIGHT * length, stroke_color=cfg.MUTED, stroke_width=3)
    ticks = VGroup()
    for p in range(lo, hi + 1):
        x = left[0] + (p - lo) / (hi - lo) * length
        major = (p - lo) % tick_every == 0
        mark = Line([x, left[1] - (0.12 if major else 0.06), 0], [x, left[1] + (0.12 if major else 0.06), 0],
                    stroke_color=cfg.MUTED, stroke_width=2.5 if major else 1.5)
        ticks.add(mark)
        if major:
            ticks.add(eq(f"10^{{{p}}}", label_size / MATH_SCALE, cfg.MUTED).next_to(mark, DOWN, buff=0.12))
    decorative(ticks)
    axis = VGroup(line, ticks)
    axis.x_of = lambda v: left[0] + (np.log10(v) - lo) / (hi - lo) * length
    axis.y = left[1]
    return axis


# ----------------------------------------------------------------------------
# The circuit (3D) — the same battery, wire, switch and bulb in Chapters 1 and 9
# ----------------------------------------------------------------------------

LOOP_W, LOOP_D = 4.6, 2.4     # half-width (x) and half-depth (z) of the rectangular wire loop
SWITCH_X = -1.6               # the switch sits on the front wire (z = +LOOP_D)


def loop_path(samples_per_side: int = 30) -> np.ndarray:
    """The wire loop, counter-clockwise seen from above, starting at the battery's + end."""
    corners = [(-LOOP_W, 0, -LOOP_D), (LOOP_W, 0, -LOOP_D), (LOOP_W, 0, LOOP_D), (-LOOP_W, 0, LOOP_D),
               (-LOOP_W, 0, -LOOP_D)]
    pts = []
    for a, b in zip(corners[:-1], corners[1:]):
        a, b = np.array(a, float), np.array(b, float)
        for s in np.linspace(0, 1, samples_per_side, endpoint=False):
            pts.append(a + (b - a) * s)
    pts.append(np.array(corners[-1], float))
    return np.array(pts)


def along_loop(s: float | np.ndarray) -> np.ndarray:
    """Map scalar or batched perimeter fractions to points on the rectangular loop."""
    distance = np.asarray(s) % 1.0 * (4 * (LOOP_W + LOOP_D))
    corners = np.array([[-LOOP_W, -LOOP_D], [LOOP_W, -LOOP_D],
                        [LOOP_W, LOOP_D], [-LOOP_W, LOOP_D]])
    sides = np.array([2 * LOOP_W, 2 * LOOP_D] * 2)
    starts = np.array([0, *np.cumsum(sides)])
    edge = np.searchsorted(starts[1:], distance, side="right").clip(0, 3)
    progress = ((distance - starts[edge]) / sides[edge])[..., None]
    point = corners[edge] + progress * (corners[(edge + 1) % 4] - corners[edge])
    return np.stack((point[..., 0], np.zeros_like(distance), point[..., 1]), axis=-1)


def energy_lanes(stage: Stage, flow: Knob, *, opacity: float = 0.9) -> list:
    """Draw three schematic paths that cohere as a flow from battery to bulb."""
    z = np.array([-1.0, 0.0, 1.0])
    source = np.column_stack([np.full(3, -LOOP_W), 0.25 + 0.12 * z**2, 0.32 * z])
    guide_a = np.column_stack([np.full(3, -LOOP_W * 0.52), 0.55 + 0.12 * z**2, 2.0 * z])
    guide_b = np.column_stack([np.full(3, LOOP_W * 0.65), 0.62 + 0.14 * z**2, 2.1 * z])
    load = np.column_stack([np.full(3, LOOP_W), np.full(3, 0.88), 0.04 * z])

    def paths(progress):
        u = np.asarray(progress)[..., None]
        return (1-u)**3 * source + 3*(1-u)**2*u * guide_a + 3*(1-u)*u**2 * guide_b + u**3 * load

    points = paths(np.linspace(0.0, 1.0, 55)[:, None])
    guides = [Curve(points[:, i], cfg.ENERGY, width=2.2, glow=True, opacity=0.28 * opacity)
              for i in range(len(z))]
    for guide in guides:
        guide.keep_in_frame = True
    phase = (np.arange(12)[:, None] + np.array([0.0, 0.34, 0.68])) / 12
    dots = GlowDots(lambda: paths((phase + flow.value) % 1.0).reshape(-1, 3),
                    cfg.ENERGY, radius=0.048, reach=2.5, alpha=opacity)
    dots.bias = 2.0
    dots.keep_in_frame = True
    bodies = [*guides, dots]
    for body in bodies:
        body.presence = 0.0
    stage.add_body(*bodies)
    return bodies


class _FilamentGlow(Curve):
    """Filament emission follows the existing bulb intensity in every reprise."""

    def __init__(self, points, bulb: Ball) -> None:
        super().__init__(points, cfg.FILAMENT, width=2.7, glow=True, bias=3.0)
        self.bulb = bulb

    def place(self, stage: Stage, R: np.ndarray, visibility: float) -> None:
        self.opacity = float(np.clip(self.bulb.presence, 0.0, 1.0))
        super().place(stage, R, visibility)


class _BulbLightPool(Disc):
    """A decorative pool of light; it fades with the filament, including cuts."""

    def __init__(self, centre, bulb: Ball) -> None:
        super().__init__(centre, 1.3, cfg.GOLD, soft=True, opacity=0.14, bias=-4.0)
        self.bulb = bulb
        self.scales = tuple(np.linspace(1.0, 0.08, 22))
        self.weights = (0.08,) * len(self.scales)
        self.layers = [VMobject(stroke_width=0, fill_color=cfg.GOLD, fill_opacity=0) for _ in self.scales]
        self.mob = VGroup(*self.layers, self.edge)

    def place(self, stage: Stage, R: np.ndarray, visibility: float) -> None:
        self.opacity = 0.14 * float(np.clip(self.bulb.presence, 0.0, 1.0))
        super().place(stage, R, visibility)


class Bulb3D:
    """Reusable glass bulb and coil for wide circuit shots and separate close-ups."""

    def __init__(self, stage: Stage, *, x: float = 0.0) -> None:
        self.stage = stage
        # A recognisable envelope and filament, rather than an opaque glowing ball.
        bulb_at = np.array([x, 0.75, 0.0])
        self.bulb_at = bulb_at
        self.socket = Drum(np.array([x, 0.12, 0.0]), 0.24, 0.2, cfg.STEEL, axis=(0, 1, 0), sectors=2)
        self.socket_rings = [Hoop(np.array([x, y, 0.0]), 0.25, cfg.STEEL,
                                  axis=(0, 1, 0), width=3.2, stripes=0)
                             for y in (0.0, 0.10, 0.20)]
        self.glass = Ball(bulb_at + UP * 0.22, 0.53, cfg.GLASS, layers=12)
        self.glass.presence = 0.12
        self.glass.bias = -0.3
        self.glow_ball = Ball(bulb_at + UP * 0.13, 0.14, cfg.FILAMENT, layers=12)
        self.glow_ball.bias = 1.0
        self.halo = Halo(self.glow_ball, cfg.GOLD, reach=9.0, layers=40, peak=0.32)
        self.light_pool = _BulbLightPool(np.array([x, -0.56, 0.0]), self.glow_ball)

        def bezier(points):
            u = np.linspace(0, 1, 14, endpoint=False)[:, None]
            a, b, c, d = np.asarray(points, dtype=float)
            return (1-u)**3*a + 3*(1-u)**2*u*b + 3*(1-u)*u**2*c + u**3*d

        right = np.concatenate([
            bezier([(0.20, -0.55), (0.20, -0.44), (0.20, -0.36), (0.26, -0.30)]),
            bezier([(0.26, -0.30), (0.33, -0.15), (0.53, -0.12), (0.56, 0.10)]),
            bezier([(0.56, 0.10), (0.77, 0.60), (0.38, 0.75), (0.00, 0.75)]),
            np.array([[0.0, 0.75]]),
        ])
        profile = np.concatenate([right, right[-2::-1] * np.array([-1.0, 1.0]), right[:1]])

        def glass_side():
            # The envelope is rotationally symmetric: keep its silhouette legible
            # as the stage turns, without adding a distracting wireframe cage.
            side = stage.rotation()[0].copy()
            side[1] = 0.0
            return side / max(np.linalg.norm(side), 1e-9)

        self.envelope = Curve(lambda: bulb_at + profile[:, :1] * glass_side() + profile[:, 1:] * UP,
                              cfg.GLASS, width=2.0, glow=False, opacity=0.78, bias=1.5)
        sheen = right[29:40]
        self.glint = Curve(lambda: bulb_at - 0.82 * sheen[:, :1] * glass_side() + sheen[:, 1:] * UP,
                           cfg.WHITE, width=1.3, glow=False, opacity=0.65, bias=2.0)
        phase = np.linspace(0.0, 10.0 * PI, 72)
        coil = bulb_at + np.column_stack([np.linspace(-0.27, 0.27, len(phase)),
                                         0.13 + 0.035 * np.sin(phase), 0.035 * np.cos(phase)])
        supports = [Curve([bulb_at + np.array([x * 0.4, -0.55, 0.0]),
                            bulb_at + np.array([x, 0.13, 0.035])], cfg.STEEL,
                           width=1.3, glow=False, opacity=0.7, bias=0.6) for x in (-0.27, 0.27)]
        self.coil = coil
        self.cold_filament = Curve(coil, cfg.STEEL, width=1.7, glow=False, opacity=0.8, bias=2.5)
        self.filament = _FilamentGlow(coil, self.glow_ball)
        self.envelope.keep_in_frame = True
        self.glow_ball.presence = self.halo.presence = 0.0
        stage.add_body(self.socket, *self.socket_rings, self.glass, self.glow_ball,
                       self.halo, self.light_pool, self.envelope, self.glint,
                       *supports, self.cold_filament, self.filament)

    def light(self, value: float, **kwargs) -> list[Param]:
        return [self.stage.fade(body, value, **kwargs) for body in (self.glow_ball, self.halo)]


class Circuit3D:
    """Battery, copper loop, a tactile lever switch and a glass filament bulb.

    ``closed`` (0..1) lowers the switch lever and ``flow`` advances the
    electrons drifting round the loop."""

    def __init__(self, stage: Stage, electrons: int = 0) -> None:
        self.stage = stage
        self.closed, self.flow = Knob(0.0), Knob(0.0)
        gap = 0.32
        # Three separate conductors keep genuine gaps at battery, bulb and
        # switch. Filtering a single polyline would bridge the missing spans.
        self.wire_a = Tube(np.array([[-LOOP_W, 0.0, -1.15], [-LOOP_W, 0.0, -LOOP_D],
                                     [LOOP_W, 0.0, -LOOP_D], [LOOP_W, 0.0, -0.38]]), cfg.COPPER, width=20)
        self.wire_b = Tube(np.array([[LOOP_W, 0.0, 0.38], [LOOP_W, 0.0, LOOP_D],
                                     [SWITCH_X + gap, 0.0, LOOP_D]]), cfg.COPPER, width=20)
        self.wire_c = Tube(np.array([[SWITCH_X - gap, 0.0, LOOP_D], [-LOOP_W, 0.0, LOOP_D],
                                     [-LOOP_W, 0.0, 0.95]]), cfg.COPPER, width=20)
        for wire in (self.wire_a, self.wire_b, self.wire_c):
            wire.keep_in_frame = True
        # Battery on the left wire, its axis along the wire (z).
        self.battery = Drum(np.array([-LOOP_W, 0.0, 0.0]), 0.5, 0.95, "#2D3E50", axis=(0, 0, 1), sectors=2,
                            stripe="#3E5368", rim=cfg.GOLD)
        self.cap = Drum(np.array([-LOOP_W, 0.0, -1.05]), 0.2, 0.1, cfg.GOLD, axis=(0, 0, 1), sectors=2)
        self.plus = Tag(charge_sign("+", size=0.2), np.array([-LOOP_W - 0.85, 0.4, -0.7]))
        self.minus = Tag(charge_sign("-", size=0.2), np.array([-LOOP_W - 0.85, 0.4, 0.7]))
        # Switch: a lever hinged at the left contact.
        hinge = np.array([SWITCH_X - gap, 0.0, LOOP_D])
        self.hinge = hinge

        def lever_pose():
            return mu.rotation_z(0.75 * (1 - self.closed.value))

        self.switch_base = Block(np.array([SWITCH_X, -0.13, LOOP_D]), (1.1, 0.16, 0.48), cfg.PANEL_2)
        self.lever = Block(lambda: hinge + lever_pose() @ np.array([gap, 0.0, 0.0]), (2 * gap + 0.1, 0.10, 0.18),
                           cfg.STEEL, pose=lever_pose)
        self.post_a = Ball(hinge, 0.11, cfg.GOLD, layers=10)
        self.post_b = Ball(np.array([SWITCH_X + gap, 0.0, LOOP_D]), 0.11, cfg.GOLD, layers=10)
        self.bulb = Bulb3D(stage, x=LOOP_W)
        self.bulb_leads = [Tube(np.array([[LOOP_W, 0.0, sign * 0.38],
                                         [LOOP_W + sign * 0.11, 0.10, sign * 0.15],
                                         [LOOP_W + sign * 0.108, 0.20, 0.0]]), cfg.STEEL, width=6)
                           for sign in (-1, 1)]
        stage.add_body(self.wire_a, self.wire_b, self.wire_c, *self.bulb_leads, self.battery, self.cap,
                       self.switch_base, self.lever, self.post_a, self.post_b)
        stage.add_overlay(self.plus, self.minus)
        self.electrons = None
        if electrons:
            rng = np.random.default_rng(cfg.SEED)
            base = np.sort(rng.random(electrons))
            jitter = rng.normal(0, 0.05, (electrons, 3))

            def where():
                return along_loop(base - self.flow.value) + jitter

            self.electrons = GlowDots(where, cfg.ELECTRON, radius=0.05)
            self.electrons.bias = 5.0
            stage.add_body(self.electrons)

    def light(self, value: float, **kwargs) -> list[Param]:
        return self.bulb.light(value, **kwargs)

    def close(self, **kwargs) -> Param:
        return self.closed.to(self.stage, 1.0, **kwargs)

    def overlays(self) -> list:
        return [self.plus, self.minus]






# ----------------------------------------------------------------------------
# PsiField cut: fields around the hero circuit, spreading from the switch
# ----------------------------------------------------------------------------

LOOP_P = 4 * (LOOP_W + LOOP_D)     # loop perimeter (world units)


def loop_fraction(point) -> float:
    """Fraction (0..1) along ``loop_path`` of the path point nearest ``point``."""
    path = loop_path(60)
    seg = np.linalg.norm(np.diff(path, axis=0), axis=1)
    cum = np.concatenate([[0], np.cumsum(seg)])
    i = int(np.argmin(np.linalg.norm(path - np.asarray(point, dtype=float), axis=1)))
    return float(cum[i] / cum[-1])


SWITCH_S = loop_fraction((SWITCH_X, 0.0, LOOP_D))


def switch_distance(point) -> float:
    """Arc distance (world units) from the switch, going whichever way round is shorter."""
    d = abs(loop_fraction(point) - SWITCH_S)
    return min(d, 1 - d) * LOOP_P


class CircuitFields:
    """Purple E arrows reaching across from the + wire (back, z = -LOOP_D) to the
    - wire (front, z = +LOOP_D), and teal B rings curling round both wires.

    Every mark starts invisible. ``front`` (a Knob, world units of arc from the
    switch) lets them appear as the field pattern spreads from the switch;
    ``level`` scales them all (0..1). Schematic: directions are right for a
    two-wire circuit; spacing and lengths are chosen for clarity."""

    def __init__(self, stage: Stage, *, e_count: int = 6, b_count: int = 5, ring_r: float = 0.55) -> None:
        self.stage = stage
        self.front, self.level = Knob(0.0), Knob(0.0)
        self.e, self.b, self.dist = [], [], {}
        for x in np.linspace(-LOOP_W * 0.62, LOOP_W * 0.72, e_count):
            v = Vector((x, 0.08, -LOOP_D + 0.3), (x, 0.08, LOOP_D - 0.3), cfg.E_FIELD, width=0.055, tip=0.24)
            self.dist[id(v)] = min(switch_distance((x, 0, -LOOP_D)), switch_distance((x, 0, LOOP_D)))
            v.presence = 0.0
            self.e.append(v)
        angles = np.linspace(0, 2 * np.pi, 49)
        for x in np.linspace(-LOOP_W * 0.55, LOOP_W * 0.65, b_count):
            for z in (-LOOP_D, LOOP_D):
                ring = np.column_stack([np.full_like(angles, x), ring_r * np.sin(angles), z + ring_r * np.cos(angles)])
                c = Curve(ring, cfg.B_FIELD, width=3.2, glow=True, opacity=0.85)
                self.dist[id(c)] = switch_distance((x, 0, z))
                c.presence = 0.0
                self.b.append(c)
        stage.add_overlay(*self.e)
        stage.add_body(*self.b)
        self.show_e, self.show_b = Knob(1.0), Knob(1.0)

        def update(_m, dt):
            front, level = self.front.value, self.level.value
            for item in self.e + self.b:
                reach = float(np.clip((front - self.dist[id(item)]) / 1.6, 0.0, 1.0))
                gate = self.show_e.value if item in self.e else self.show_b.value
                item.presence = reach * level * gate

        stage.add_updater(update)

    def spread(self, **kwargs) -> list[Param]:
        """Field marks appear outward from the switch (run this over a second or two)."""
        return [self.level.to(self.stage, 1.0), self.front.to(self.stage, LOOP_P / 2 + 2.0, **kwargs)]


# ----------------------------------------------------------------------------
# Lattices, heat and waves (3D)
# ----------------------------------------------------------------------------


class IonPlane:
    """A square patch of copper ion cores in the stage's x-z plane. ``heat``
    (a Knob, 0..1) sets how hard they shake; ``tint`` warms them toward orange."""

    def __init__(self, stage: Stage, *, n: int = 7, spacing: float = 1.0, radius: float = 0.2, seed: int = 4,
                 y: float = 0.0, missing: tuple[int, int] | None = None, impurity: tuple[int, int] | None = None) -> None:
        self.heat = Knob(0.0)
        self.clock = Knob(0.0)
        rng = np.random.default_rng(cfg.SEED + seed)
        self.balls = []
        half = (n - 1) / 2
        for i in range(n):
            for j in range(n):
                if missing == (i, j):
                    continue
                base = np.array([(i - half) * spacing, y, (j - half) * spacing])
                freq = rng.uniform(5.0, 9.0, 3)
                phase = rng.random(3) * 2 * np.pi
                color = cfg.SILICON if impurity == (i, j) else cfg.ION

                def where(b=base, f=freq, ph=phase):
                    return b + 0.13 * self.heat.value * np.sin(f * self.clock.value + ph)

                ball = Ball(where, radius * (1.25 if impurity == (i, j) else 1.0), color, layers=10)
                self.balls.append(ball)
        stage.add_body(*self.balls)
        drive(stage, self.clock, 1.0)


def wave_path(x0: float, x1: float, phase: Callable[[], float], *, y: float = 0.4, z: float = 0.0, amp: float = 0.35,
              k: float = 2.4, samples: int = 140, envelope: Callable[[np.ndarray], np.ndarray] | None = None,
              scatter: Callable[[], float] | None = None) -> Callable[[], np.ndarray]:
    """A live sine wave along x in 3D (an electron wave). ``scatter`` (0..1)
    breaks it into a ragged, decaying ripple."""
    xs = np.linspace(x0, x1, samples)
    rng = np.random.default_rng(cfg.SEED + 77)
    noise = rng.normal(0, 1, samples)

    def points():
        env = envelope(xs) if envelope is not None else np.ones_like(xs)
        sc = scatter() if scatter is not None else 0.0
        ys = amp * env * np.sin(k * xs - phase())
        if sc > 0:
            fade = np.clip((xs - x0) / (x1 - x0), 0, 1)
            ys = ys * (1 - sc * fade) + sc * 0.22 * noise * np.sin(3.1 * xs + phase()) * fade
        return np.column_stack([xs, y + ys, np.full_like(xs, z)])

    return points


def field_sheet_grid(phase: Callable[[], float], *, y0: float = 0.0, span_x: float = 6.0, span_z: float = 2.6,
                     nx: int = 46, nz: int = 15, bumps: Callable[[], list[tuple[float, float, float]]] | None = None,
                     wave: Callable[[], float] | None = None) -> Callable[[], np.ndarray]:
    """A live (nz, nx, 3) grid: a field sheet at height ``y0``. ``bumps`` gives
    (x, z, height) localised ripples (particles); ``wave`` an amplitude for a
    travelling wave across the sheet (light)."""
    xs = np.linspace(-span_x, span_x, nx)
    zs = np.linspace(-span_z, span_z, nz)
    X, Z = np.meshgrid(xs, zs)

    def grid():
        h = np.zeros_like(X)
        for bx, bz, height in (bumps() if bumps is not None else []):
            r2 = (X - bx) ** 2 + (Z - bz) ** 2
            h += height * np.exp(-r2 / 0.5) * np.cos(2.2 * np.sqrt(r2) - 3.0 * phase())
        if wave is not None and wave() > 0:
            h += wave() * 0.35 * np.sin(1.6 * X - 2.4 * phase())
        return np.stack([X, y0 + h, Z], axis=-1)

    return grid


# ----------------------------------------------------------------------------
# 2D characters
# ----------------------------------------------------------------------------


def snail(height: float = 1.0, color: str = cfg.SNAIL) -> VGroup:
    """A friendly garden snail: spiral shell, soft body, two eye stalks."""
    shell = ParametricFunction(lambda u: np.array([0.05 * u * np.cos(u), 0.05 * u * np.sin(u), 0]),
                               t_range=[0, 4.2 * PI], color=mu.shade(color, 0.55), stroke_width=4)
    disc = Circle(radius=0.68, stroke_color=mu.shade(color, 0.6), stroke_width=4, fill_color=color, fill_opacity=1)
    shell_group = VGroup(disc, shell).move_to(UP * 0.62)
    body = RoundedRectangle(width=2.2, height=0.42, corner_radius=0.2, stroke_width=0, fill_color="#9DB08C",
                            fill_opacity=1).move_to(DOWN * 0.05 + RIGHT * 0.15)
    stalks = VGroup(*[Line([0.95, 0.1, 0], [1.05 + dx, 0.75, 0], stroke_color="#9DB08C", stroke_width=5)
                      for dx in (0.0, 0.25)])
    eyes = VGroup(*[Dot([1.05 + dx, 0.78, 0], radius=0.06, color="#2B2B2B") for dx in (0.0, 0.25)])
    group = VGroup(body, stalks, eyes, shell_group)
    return group.scale(height / group.height)


def lightning_bolt(top, bottom, seed: int = 3, color: str = cfg.WHITE, generations: int = 5) -> VGroup:
    """A jagged bolt by midpoint displacement, with a soft glow."""
    rng = np.random.default_rng(cfg.SEED + seed)
    pts = [np.asarray(top, dtype=float), np.asarray(bottom, dtype=float)]
    offset = 0.9
    for _ in range(generations):
        out = [pts[0]]
        for a, b in zip(pts[:-1], pts[1:]):
            mid = (a + b) / 2 + np.array([rng.normal(0, offset), 0, 0])
            out += [mid, b]
        pts = out
        offset *= 0.55
    core = VMobject(stroke_color=color, stroke_width=4).set_points_as_corners(pts)
    glow = core.copy().set_stroke(cfg.PURPLE, width=22, opacity=0.25)
    return VGroup(glow, core)


__all__ = [name for name in dir() if not name.startswith("_")]
