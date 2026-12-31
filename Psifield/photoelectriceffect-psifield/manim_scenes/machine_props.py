"""The laboratory props: a glass bulb, and Millikan's workshop inside it.

``Workshop`` follows the published description (Phys. Rev. 7, 355, 1916): a wheel
carries three soft metals inside an evacuated bulb; a knife, moved by magnets from
outside, shaves the metal that faces it; the wheel then turns the fresh face to the
light. Sizes and spacing are simplified.
"""

from __future__ import annotations

from manim_scenes.moon_props import *

METALS = (("sodium", cfg.SODIUM), ("potassium", cfg.POTASSIUM), ("lithium", cfg.LITHIUM))


class Bulb(Body):
    """A glass sphere: a bright rim, a faint fill and two soft reflections."""

    def __init__(self, centre, radius: float) -> None:
        super().__init__()
        self.centre, self.radius, self.bias = np.asarray(centre, dtype=float), radius, TOP
        self.glass = Circle(radius=1, stroke_color=cfg.ICE_BLUE, stroke_width=3.0, fill_color=cfg.ICE_BLUE)
        self.soft = Circle(radius=1, stroke_color=cfg.ICE_BLUE, stroke_width=13, fill_opacity=0)
        self.shine = [Arc(radius=r, start_angle=a, angle=w, stroke_color=cfg.WHITE, stroke_width=s) for r, a, w, s in
                      ((0.88, 2.05, 0.75, 7), (0.80, 2.18, 0.42, 4), (0.90, -0.75, 0.35, 4))]
        self.parts = [self.glass, self.soft, *self.shine]
        self.base = [m.points.copy() for m in self.parts]
        self.mob = VGroup(*self.parts)

    def place(self, stage, R, visibility) -> None:
        screen, size, _ = stage.project(self.centre[None], R)
        self.depth_key = 0.0
        for m, pts in zip(self.parts, self.base):
            m.points = pts * self.radius * size[0] + screen[0]
        self.glass.set_fill(opacity=0.045 * visibility).set_stroke(opacity=0.75 * visibility)
        self.soft.set_stroke(opacity=0.10 * visibility)
        for m, a in zip(self.shine, (0.30, 0.22, 0.14)):
            m.set_stroke(opacity=a * visibility)


class Workshop:
    """Knobs: ``turn`` (wheel position in metals, 0 = sodium faces the knife), ``cut`` (0..1, one stroke of
    the knife), ``dull`` (0..1, how much skin covers the metal at the knife), ``light`` (0..1)."""

    ARM = 1.15                       # from the axle to the middle of a metal block
    LONG = 0.62                      # half length of a block

    def __init__(self, clock, *, at=ORIGIN, zoom: float = 1.0, bulb: bool = True, dull: float = 0.0) -> None:
        self.clock = clock
        self.turn, self.cut, self.dull, self.light = Knob(0.0), Knob(0.0), Knob(dull), Knob(0.0)
        self.fresh = [Knob(1.0 - dull) for _ in METALS]
        self.stage = s = Stage(at=at, zoom=zoom, yaw=0.42, pitch=0.20, distance=20, sway=0.05)
        if bulb:
            self.bulb = s.add_body(Bulb(ORIGIN, 3.35))
            for x, w in ((-3.65, 0.5), (3.65, 0.5)):
                neck = s.add_body(Drum((x, 0, 0), 0.42, w, cfg.ICE_BLUE, axis=RIGHT, opacity=0.18))
                neck.keep_in_frame = False
        s.add_body(Drum((0, -0.0, -0.55), 0.13, 0.62, "#6B7886", axis=OUT))
        self.wheel = s.add_body(Drum((0, 0, -0.50), 0.62, 0.10, "#5C6B7A", axis=OUT, spin=self.spin, stripe="#75869A", sectors=6))
        for k, (_, tint) in enumerate(METALS):
            s.add_body(Tube(lambda k=k: np.array([0.30 * self.way(k), (self.ARM - self.LONG * 0.8) * self.way(k)]) + [0, 0, -0.2], "#76869A", width=13))
            block = s.add_body(Drum(lambda k=k: self.ARM * self.way(k), 0.44, self.LONG, "#8B8680", pose=lambda k=k: self.frame(k), stripe="#8B8680", rim="#B5AFA6"))
            shiny = s.add_body(Drum(lambda k=k: (self.ARM + self.LONG - 0.03) * self.way(k), 0.445, 0.05, tint, pose=lambda k=k: self.frame(k),
                                    stripe=mu.mix(tint, cfg.WHITE, 0.35), rim=cfg.WHITE))
            shiny.bias = 0.05
            self._skin(shiny, k)
            block.keep_in_frame = shiny.keep_in_frame = False
        # the knife on its rod, to the right; it crosses the face of the block that points right
        face = self.ARM + self.LONG + 0.05
        self.face = np.array([face, 0, 0])
        blade_at = lambda: np.array([face + 0.03, 1.05 - 2.0 * self.cut(), 0.0])
        s.add_body(Block(lambda: blade_at() + [0.42, 0, 0], (0.86, 0.13, 0.34), "#8796A6"))
        s.add_body(Solid(lambda: np.array([[0, -0.10, -0.55], [0, -0.10, 0.55], [0.34, 0.10, 0.55], [0.34, 0.10, -0.55], [0.34, -0.06, 0.55], [0.34, -0.06, -0.55]]) + blade_at(),
                         [(0, 1, 2, 3), (0, 1, 4, 5), (2, 3, 5, 4), (1, 2, 4), (0, 3, 5)], "#DCE6EF", edge=cfg.WHITE))
        s.add_body(Tube(lambda: np.array([blade_at() + [0.80, 0, 0], [face + 1.35, 1.05 - 2.0 * self.cut(), 0]]), "#76869A", width=8))
        s.add_body(Curve(self.shaving, cfg.SODIUM, width=6))
        for body in s.bodies:
            if not hasattr(body, "keep_in_frame"):
                body.keep_in_frame = False

    # --- geometry -------------------------------------------------------------------------------------------------------
    def angle(self, k: int) -> float:
        """Direction of metal ``k``: 0 points right, at the knife."""
        return 2 * np.pi * (k - self.turn()) / 3

    def spin(self) -> float:
        return -2 * np.pi * self.turn() / 3

    def way(self, k: int) -> np.ndarray:
        a = self.angle(k)
        return np.array([np.cos(a), np.sin(a), 0.0])

    def frame(self, k: int) -> np.ndarray:
        """Pose whose third column is the block's axis."""
        w = self.way(k)
        return np.column_stack([np.array([-w[1], w[0], 0]), OUT, w])

    def shaving(self) -> np.ndarray:
        """A curl peeled off the face, growing with the stroke, then falling."""
        c = self.cut()
        if not 0.10 < c < 0.999:
            return np.zeros((0, 3))
        s = np.linspace(0, 1, 40)
        long = min((c - 0.10) / 0.5, 1.0)
        a = 7.5 * s * long
        r = 0.10 + 0.17 * s
        drop = max(c - 0.6, 0) ** 2 * 11
        base = self.face + np.array([0.30, 1.0 - 2.0 * min(c, 0.6), 0.1])
        return base + np.column_stack([r * np.sin(a) + 0.1 * s, -r * np.cos(a) + 0.12 - drop, 0.25 * s])

    def _skin(self, body, k: int) -> None:
        """The face is dull until it has been shaved: ``fresh[k]`` goes from 0 to 1."""
        place = body.place
        rgb, stripe = body.rgb.copy(), body.stripe_rgb.copy()
        grey = np.array(mu._hex_to_rgb("#66615B"))

        def placed(stage, R, visibility):
            f = float(np.clip(self.fresh[k](), 0, 1))
            body.rgb, body.stripe_rgb = grey + (rgb - grey) * f, grey * 1.08 + (stripe - grey * 1.08) * f
            place(stage, R, visibility)
        body.place = placed


__all__ = [name for name in dir() if not name.startswith("_")] + ["cfg", "pm", "mu", "rd", "np", "SimpleNamespace"]
