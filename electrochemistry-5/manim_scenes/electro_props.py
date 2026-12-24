"""Part 4's recurring props, every one driven by ``utils.electrolysis_models`` (``em``).

3D (projected ``Stage`` bodies, no ThreeDScene):

* ``plating_bath`` — a glass bath of blue copper sulfate with a copper bar
  (anode) and a hanging key (cathode) whose copper coat grows (01, 11).
* ``melt_stage`` — a rock-salt lattice that melts into a wandering ionic
  liquid (04).
* ``nucleation_stage`` — a metal surface seen at a tilt: islands nucleate,
  spread and merge (``em.NUCLEATION``) (13).
* ``cell_stage`` (from ``echem_props``) — the Daniell cell, now with a power
  supply body for running it backwards (02).

2D instruments: ``ElectroCell`` — the cutaway electrolytic cell used from
scene 03 on (supply, wires with electrons, drifting ions, bubbles, a growing
coat, an eroding anode and slime); ``DepositView`` — the surface close-up where
an ion takes z electrons and joins the lattice (01, 09); ``Voltameter`` — two
gas tubes filling 2 : 1 (06); ``VoltageStack`` (07, 14); ``BarrierPlot`` (07);
``GibbsSlope`` (02); ``GrowthPanel`` (13); ``film_section`` (13);
``balance`` (11, 14); ``atom_pile`` (10).
"""

from __future__ import annotations

import math

from manim_scenes.conduct_props import *
from manim_scenes.echem_props import _Digits, _poly
from manim_scenes.stage3d import Body, _value, _vec


# ----------------------------------------------------------------------------
# Paths
# ----------------------------------------------------------------------------


class PolyPath:
    """Arc-length parametrised polyline: ``at(s)`` for s in [0, 1] (scalar or array)."""

    def __init__(self, points) -> None:
        self.pts = np.asarray(points, dtype=float)
        seg = np.linalg.norm(np.diff(self.pts, axis=0), axis=1)
        self.cum = np.concatenate([[0.0], np.cumsum(seg)])
        self.length = float(self.cum[-1])

    def at(self, s):
        s = np.atleast_1d(np.clip(s, 0.0, 1.0)) * self.length
        idx = np.clip(np.searchsorted(self.cum, s, side="right") - 1, 0, len(self.pts) - 2)
        f = (s - self.cum[idx]) / np.maximum(self.cum[idx + 1] - self.cum[idx], 1e-9)
        return self.pts[idx] + (self.pts[idx + 1] - self.pts[idx]) * f[:, None]


def tracker(value: float = 0.0) -> ValueTracker:
    return ValueTracker(float(value))


def side_faces(front: Mobject, depth, top: str, side: str, *, opacity=1.0, stroke="#617A8B") -> VGroup:
    """Expose the top and right side of a front-facing apparatus."""
    tl, tr, br = (front.get_corner(d) for d in (UL, UR, DR))
    return VGroup(
        Polygon(tl, tr, tr + depth, tl + depth, fill_color=top, fill_opacity=opacity,
                stroke_color=stroke, stroke_width=1.6, stroke_opacity=.66),
        Polygon(tr, br, br + depth, tr + depth, fill_color=side, fill_opacity=opacity,
                stroke_color=stroke, stroke_width=1.6, stroke_opacity=.66),
    )


# ----------------------------------------------------------------------------
# The cutaway electrolytic cell
# ----------------------------------------------------------------------------


class ElectroCell(VGroup):
    """A projected cutaway: a tank, the anode (left, wired to the supply's +) and the
    cathode (right, wired to −), electrons in the wires and ions in the liquid.

    Trackers (``ValueTracker``; tween with ``.animate.set_value``):
    ``presence`` fades everything; ``flow`` is the electron current (0 … 1),
    ``drift`` the ions' directed drift (0 … 1); ``bubbles_a`` / ``bubbles_c``
    show gas at each electrode; ``coat`` is the cathode coat in screen units;
    ``erode`` thins the anode (1 = full); ``slime`` (0 … 1) settles anode
    slime; ``ion_alpha`` fades the ions.

    Cations drift right (toward the cathode), anions left. Electrons run up
    out of the anode toward the supply's + terminal and from its − terminal
    down into the cathode: never through the liquid. Geometry is local to an
    invisible ``anchor``; the cell may be shifted or scaled afterwards."""

    def __init__(self, *, at=ORIGIN, w: float = 7.2, h: float = 3.3, liquid: str = cfg.WATER_O,
                 liquid_opacity: float = 0.16, anode: str = cfg.PLATINUM, cathode: str = cfg.PLATINUM,
                 ions=((cfg.CATION, 1, 7), (cfg.ANION, -1, 7)), ion_r: float = 0.15, n_e: int = 7,
                 wire_up: float = 1.05, seed: int = 0, gas_a: str = cfg.OXYGEN, gas_c: str = cfg.HYDROGEN,
                 slime: int = 0, label_supply: str = "DC", coat_color: str = cfg.COPPER) -> None:
        super().__init__()
        self.w0, self.h0 = w, h
        self.anchor = Dot(ORIGIN, radius=0.001, fill_opacity=0, stroke_width=0)
        self.presence, self.flow, self.drift = tracker(1.0), tracker(0.0), tracker(0.0)
        self.bubbles_a, self.bubbles_c, self.coat = tracker(0.0), tracker(0.0), tracker(0.0)
        self.erode, self.slime, self.ion_alpha = tracker(1.0), tracker(0.0), tracker(1.0)
        self.e_phase = 0.0
        self.i_phase = 0.0
        self.clock = 0.0
        y_bot, y_top = -h / 2, h / 2
        self.level = y_top - 0.38
        self.x_a, self.x_c, self.ew = -w / 2 + 0.78, w / 2 - 0.78, 0.30
        self.e_bot, self.e_top = y_bot + 0.32, y_top + 0.42
        self.y_w = y_top + wire_up
        tank = RoundedRectangle(width=w, height=h, corner_radius=0.18, stroke_color=cfg.GLASS, stroke_width=4,
                                stroke_opacity=0.8, fill_color=cfg.PANEL, fill_opacity=0.35)
        water = Rectangle(width=w - 0.12, height=self.level - y_bot - 0.06, stroke_width=0, fill_color=liquid,
                          fill_opacity=liquid_opacity).move_to([0, (self.level + y_bot) / 2 - 0.0, 0])
        surface = Line([-w / 2 + 0.08, self.level, 0], [w / 2 - 0.08, self.level, 0], stroke_color=liquid,
                       stroke_width=3, stroke_opacity=0.6)
        # Keep the front measurement plane flat while showing the glass walls behind it.
        depth = RIGHT * .34 + UP * .21
        glass = side_faces(tank, depth, "#284A5D", "#17364C", opacity=.48, stroke="#5B90A6")
        self.vessel_depth = VGroup(glass, Line(tank.get_corner(UL) + depth, tank.get_corner(UR) + depth,
                                               stroke_color="#7299A9", stroke_width=2.2, stroke_opacity=.53))
        self.anode_bar = Rectangle(width=self.ew, height=self.e_top - self.e_bot, stroke_color=mu.shade(anode, 0.5),
                                   stroke_width=2, fill_color=anode, fill_opacity=1).move_to(
            [self.x_a, (self.e_top + self.e_bot) / 2, 0])
        self.cathode_bar = Rectangle(width=self.ew, height=self.e_top - self.e_bot,
                                     stroke_color=mu.shade(cathode, 0.5), stroke_width=2, fill_color=cathode,
                                     fill_opacity=1).move_to([self.x_c, (self.e_top + self.e_bot) / 2, 0])
        sub_h = self.level - self.e_bot - 0.05
        self.coat_bar = Rectangle(width=0.01, height=sub_h, stroke_width=0, fill_color=coat_color, fill_opacity=0)
        self.supply = supply_badge(label=label_supply, width=2.0).shift(UP * self.y_w)
        wire_a = [[self.x_a, self.e_top, 0], [self.x_a, self.y_w, 0], [-1.0, self.y_w, 0]]
        wire_c = [[1.0, self.y_w, 0], [self.x_c, self.y_w, 0], [self.x_c, self.e_top, 0]]
        wires = VGroup(*[VMobject(stroke_color=cfg.WIRE, stroke_width=6).set_points_as_corners(p)
                         for p in (wire_a, wire_c)])
        self.path_a, self.path_c = PolyPath(wire_a), PolyPath(wire_c)
        self.electrode_highlights = VGroup(*[
            Rectangle(width=self.ew * .20, height=self.e_top - self.e_bot - .11, stroke_width=0,
                      fill_color=mu.mix(color, cfg.WHITE, .62), fill_opacity=.42)
            for color in (anode, cathode)
        ])
        self.static = VGroup(tank, water, surface, wires, self.anode_bar, self.cathode_bar, self.coat_bar,
                             self.supply, self.electrode_highlights)
        # electrons
        self.n_e = n_e
        self.electrons = VGroup(*[bead(ORIGIN, cfg.ELECTRON, 0.075, glow=0.8) for _ in range(2 * n_e)])
        # ions
        rng = np.random.default_rng(cfg.SEED + 300 + seed)
        self.ion_specs = []
        self.ions = VGroup()
        lo, hi = self.x_a + self.ew / 2 + 0.25, self.x_c - self.ew / 2 - 0.25
        self.lane = (lo, hi)
        for color, sign, count in ions:
            for _ in range(count):
                home = np.array([rng.uniform(lo, hi), rng.uniform(y_bot + 0.32, self.level - 0.3)])
                badge = ion_badge(sign, ion_r, color)
                self.ions.add(badge)
                self.ion_specs.append((home, sign, rng.uniform(0, 2 * np.pi), rng.uniform(0.8, 1.4)))
        # bubbles
        self.gas_a, self.gas_c = VGroup(), VGroup()
        self.bubble_specs = []
        for side, group, color in (("a", self.gas_a, gas_a), ("c", self.gas_c, gas_c)):
            for k in range(9):
                b = Circle(radius=rng.uniform(0.045, 0.085), stroke_color=color, stroke_width=2,
                           fill_color=color, fill_opacity=0.35)
                group.add(b)
                self.bubble_specs.append((side, rng.uniform(0, 1), rng.uniform(0.06, 0.32), rng.uniform(0, 6)))
        # slime
        self.slime_dots = VGroup(*[Dot(radius=rng.uniform(0.04, 0.07), color="#6B5B4B") for _ in range(slime)])
        self.slime_specs = [(rng.uniform(-0.55, 0.55), rng.uniform(0, 1), rng.uniform(0.0, 0.12)) for _ in range(slime)]
        self.add(self.anchor, self.vessel_depth, self.static, self.gas_a, self.gas_c, self.ions, self.slime_dots, self.electrons)
        self._sub_h = sub_h
        self.move_to(at)
        self.anchor_offset = self.anchor.get_center() - self.static[0].get_center()
        self.refresh(0.0)
        self.add_updater(lambda m, dt: m.refresh(dt))

    # -- geometry --------------------------------------------------------------------------------------------------
    def k(self) -> float:
        return self.static[0].width / self.w0

    def p(self, x: float, y: float) -> np.ndarray:
        return self.static[0].get_center() + self.k() * np.array([x, y, 0.0])

    def anode_top(self) -> np.ndarray:
        return self.p(self.x_a, self.e_top)

    def cathode_top(self) -> np.ndarray:
        return self.p(self.x_c, self.e_top)

    def anode_face(self, y: float = 0.0) -> np.ndarray:
        return self.p(self.x_a + self.ew / 2 * self.erode.get_value(), y)

    def cathode_face(self, y: float = 0.0) -> np.ndarray:
        return self.p(self.x_c - self.ew / 2 - self.coat.get_value(), y)

    def supply_point(self) -> np.ndarray:
        return self.p(0, self.y_w)

    def liquid_point(self, fx: float, fy: float) -> np.ndarray:
        lo, hi = self.lane
        return self.p(lo + (hi - lo) * fx, -self.h0 / 2 + (self.level + self.h0 / 2) * fy)

    def ion_points(self) -> list[np.ndarray]:
        return [ion.get_center() for ion in self.ions]

    # -- motion ------------------------------------------------------------------------------------------------------
    def refresh(self, dt: float) -> None:
        a = float(np.clip(self.presence.get_value(), 0, 1))
        k = self.k()
        self.clock += dt
        self.e_phase += 0.22 * self.flow.get_value() * dt
        self.i_phase += 0.30 * self.drift.get_value() * dt
        set_alpha(self.vessel_depth, a)
        set_alpha(self.static, a)
        # electrode shapes
        er = float(np.clip(self.erode.get_value(), 0.2, 1.0))
        self.anode_bar.stretch_to_fit_width(max(self.ew * er * k, 1e-3))
        self.anode_bar.move_to(self.p(self.x_a, (self.e_top + self.e_bot) / 2))
        for bar, highlight in zip((self.anode_bar, self.cathode_bar), self.electrode_highlights):
            highlight.stretch_to_fit_width(bar.width * .20).move_to(bar.get_center() + LEFT * bar.width * .24)
        c = max(self.coat.get_value(), 0.0)
        self.coat_bar.stretch_to_fit_width(max(c * k, 1e-3))
        self.coat_bar.stretch_to_fit_height(self._sub_h * k)
        self.coat_bar.move_to(self.p(self.x_c - self.ew / 2 - c / 2, (self.level + self.e_bot) / 2))
        self.coat_bar.set_fill(opacity=a if c > 1e-3 else 0.0)
        # electrons
        n = self.n_e
        s = np.mod(np.arange(n) / n + self.e_phase, 1.0)
        pts = list(self.path_a.at(s)) + list(self.path_c.at(s))
        e_a = a * min(1.0, 3.0 * self.flow.get_value())
        for dot, q in zip(self.electrons, pts):
            dot.move_to(self.static[0].get_center() + k * q)
            set_alpha(dot, e_a)
        # ions
        lo, hi = self.lane
        span = hi - lo
        ia = a * float(np.clip(self.ion_alpha.get_value(), 0, 1))
        for ion, (home, sign, ph, fr) in zip(self.ions, self.ion_specs):
            x = lo + np.mod(home[0] - lo + sign * self.i_phase * span * 0.9, span)
            jig = 0.07 * np.array([np.sin(fr * 2.1 * self.clock + ph), np.cos(fr * 1.7 * self.clock + 2 * ph)])
            y = home[1] + jig[1]
            x += jig[0]
            edge = min(x - lo, hi - x)
            ion.move_to(self.p(x, y))
            ion.scale_to_fit_width(ion.width if abs(k - getattr(ion, "_k", k)) < 1e-9 else ion.width * k / ion._k)
            ion._k = k
            set_alpha(ion, ia * float(np.clip(edge / 0.3, 0, 1)))
        # bubbles
        rise = self.level - (self.e_bot + 0.2)
        for b, (side, ph, off, wob) in zip([*self.gas_a, *self.gas_c], self.bubble_specs):
            amount = (self.bubbles_a if side == "a" else self.bubbles_c).get_value()
            u = np.mod(ph + 0.35 * self.clock, 1.0)
            if side == "a":
                x = self.x_a + self.ew / 2 * er + off
            else:
                x = self.x_c - self.ew / 2 - c - off
            x += 0.03 * np.sin(5 * u + wob)
            b.move_to(self.p(x, self.e_bot + 0.2 + u * rise))
            fade = float(np.clip((1 - u) / 0.15, 0, 1))
            set_alpha(b, a * float(np.clip(amount, 0, 1)) * fade)
        # anode slime settling under the anode
        sl = float(np.clip(self.slime.get_value(), 0, 1))
        for d, (dx, when, dy) in zip(self.slime_dots, self.slime_specs):
            f = float(np.clip((sl - when * 0.8) / 0.2, 0, 1))
            y0 = self.e_bot + 0.6
            y1 = -self.h0 / 2 + 0.1 + dy
            d.move_to(self.p(self.x_a + dx, y0 + (y1 - y0) * ease_in_out(f)))
            d.set_opacity(a * (1.0 if f > 0 else 0.0))

    def present(self, value: float):
        """Tween ``presence`` (never override Mobject.fade: FadeOut calls it on families)."""
        return self.presence.animate.set_value(value)


# ----------------------------------------------------------------------------
# The surface close-up: an ion takes z electrons and joins the lattice
# ----------------------------------------------------------------------------


class DepositView(VGroup):
    """A cut through a metal surface. Event ``k`` runs while ``u`` goes k → k + 1:
    a hydrated ion drifts down to site k, ``z`` gold electrons rise out of the
    metal into it, it sheds its water shell and becomes a copper atom in the
    lattice. ``atoms_done(u)`` and ``electrons_used(u)`` are the live tallies."""

    def __init__(self, u: Callable[[], float], *, at=ORIGIN, cols: int = 9, rows: int = 3, r: float = 0.25,
                 events: int = 4, z: int = 2, ion_color: str = cfg.COPPER_ION, atom_color: str = cfg.COPPER,
                 order: Sequence[int] | None = None, start_dx: Sequence[float] | None = None) -> None:
        super().__init__()
        self.u, self.z, self.r, self.events = u, z, r, events
        d = 2 * r
        self.origin = np.asarray(at, dtype=float)
        x0 = -(cols - 1) / 2 * d
        lattice = VGroup()
        for j in range(rows):
            for i in range(cols):
                lattice.add(bead([x0 + i * d, -j * d * 0.87, 0], atom_color, r * 0.96))
        top_y = d * 0.87
        mid = cols // 2
        order = order or [mid, mid - 1, mid + 1, mid - 2, mid + 2, mid - 3, mid + 3, mid - 4][:events]
        self.sites = [np.array([x0 + i * d + (r if True else 0) - r, top_y, 0]) for i in order]
        start_dx = start_dx or [0.9, -1.1, 1.6, -1.8, 0.4, -0.6, 2.2, -2.4][:events]
        self.starts = [s + np.array([dx, 2.6, 0]) for s, dx in zip(self.sites, start_dx)]
        self.lattice = lattice
        self.new_atoms = VGroup(*[bead(ORIGIN, atom_color, r * 0.96) for _ in range(events)])
        self.ions = VGroup(*[bead(ORIGIN, ion_color, r * 0.9, glow=0.4) for _ in range(events)])
        self.shells = VGroup(*[Circle(radius=r * 1.55, stroke_color=cfg.WATER_O, stroke_width=4, stroke_opacity=0.6,
                                      fill_opacity=0) for _ in range(events)])
        self.electrons = VGroup(*[bead(ORIGIN, cfg.ELECTRON, 0.085, glow=0.9) for _ in range(events * z)])
        self.surface = DashedLine([x0 - r * 1.4, top_y - r * 1.05, 0], [-x0 + r * 1.4, top_y - r * 1.05, 0],
                                  stroke_color=cfg.MUTED, stroke_width=2, dash_length=0.1).set_opacity(0.5)
        body = VGroup(lattice, self.surface, self.new_atoms, self.shells, self.ions, self.electrons)
        body.shift(self.origin)
        self.sites = [s + self.origin for s in self.sites]
        self.starts = [s + self.origin for s in self.starts]
        self.add(body)
        self.refresh()
        self.add_updater(lambda m: m.refresh())

    def phase(self, k: int, lo: float, hi: float) -> float:
        return float(np.clip((self.u() - k - lo) / (hi - lo), 0, 1))

    def atoms_done(self, u: float | None = None) -> int:
        u = self.u() if u is None else u
        return int(sum(1 for k in range(self.events) if u - k >= 0.85))

    def electrons_used(self, u: float | None = None) -> int:
        u = self.u() if u is None else u
        return int(sum(self.z for k in range(self.events) if u - k >= 0.72))

    def refresh(self) -> None:
        r = self.r
        for k in range(self.events):
            site, start = self.sites[k], self.starts[k]
            above = site + UP * 2.2 * r
            a = ease_in_out(self.phase(k, 0.0, 0.42))
            c = ease_in_out(self.phase(k, 0.72, 0.95))
            started = self.u() > k + 1e-6
            pos = start + (above - start) * a + (site - above) * c
            ion, shell, atom = self.ions[k], self.shells[k], self.new_atoms[k]
            ion.move_to(pos)
            shell.move_to(pos)
            set_alpha(ion, (1.0 - c) if started else 0.0)
            shell.set_stroke(opacity=0.6 * (1 - ease_in_out(self.phase(k, 0.35, 0.6))) if started else 0.0)
            atom.move_to(pos)
            set_alpha(atom, c if started else 0.0)
            for j in range(self.z):
                e = self.electrons[k * self.z + j]
                b = ease_in_out(self.phase(k, 0.42 + 0.1 * j, 0.66 + 0.06 * j))
                src = site + DOWN * (1.6 * r) + RIGHT * (0.5 * r if j % 2 else -0.5 * r)
                dst = above + RIGHT * (0.22 * r if j % 2 else -0.22 * r)
                e.move_to(src + (dst - src) * b)
                gone = self.phase(k, 0.7, 0.78)
                set_alpha(e, (1.0 - gone) * (1.0 if b > 0 else 0.0))


# ----------------------------------------------------------------------------
# Two gas tubes filling 2 : 1
# ----------------------------------------------------------------------------


class Voltameter(VGroup):
    """Two inverted tubes over two platinum electrodes in a trough of acidified
    water. ``t`` (a function) is the elapsed charge in model units: the gas
    columns follow ``em.WATER.gas(t)`` — hydrogen (right, cathode) twice the
    oxygen (left, anode). Bubbles rise in each tube, twice as many on the right."""

    def __init__(self, t: Callable[[], float], *, at=ORIGIN, tube_h: float = 3.4, gap: float = 1.45,
                 full: float = 2.6) -> None:
        super().__init__()
        self.t, self.full, self.tube_h = t, full, tube_h
        self.origin = np.asarray(at, dtype=float)
        w = 0.82
        self.w = w
        self.xs = (-gap, gap)
        self.bottom = -tube_h / 2
        self.top = tube_h / 2
        self.parts = VGroup()
        trough = RoundedRectangle(width=2 * gap + 2.0, height=0.75, corner_radius=0.12, stroke_color=cfg.GLASS,
                                  stroke_width=3, fill_color=cfg.WATER_O, fill_opacity=0.18).move_to(
            [0, self.bottom - 0.25, 0])
        trough_depth = side_faces(trough, RIGHT * .25 + UP * .15, "#3C798F", "#2B5368",
                                  opacity=.47, stroke="#5A97AB")
        shoe = RoundedRectangle(width=trough.width + .18, height=.15, corner_radius=.06,
                                fill_color="#354D61", fill_opacity=1, stroke_color="#68869D",
                                stroke_width=1.2).next_to(trough, DOWN, buff=0)
        self.parts.add(shoe, trough_depth, trough)
        self.gas = VGroup()
        self.liquid = VGroup()
        self.tubes = VGroup()
        for i, x in enumerate(self.xs):
            liquid = Rectangle(width=w - 0.08, height=tube_h - 0.1, stroke_width=0, fill_color=cfg.WATER_O,
                               fill_opacity=0.2).move_to([x, 0, 0])
            gas = Rectangle(width=w - 0.18, height=0.01, stroke_color=cfg.OXYGEN if i == 0 else cfg.HYDROGEN,
                            stroke_width=0, fill_color=mu.mix(cfg.OXYGEN if i == 0 else cfg.HYDROGEN, cfg.BG, 0.62),
                            fill_opacity=0.95)
            tube = RoundedRectangle(width=w, height=tube_h, corner_radius=0.3, stroke_color=cfg.GLASS,
                                    stroke_width=4, fill_opacity=0).move_to([x, 0, 0])
            ticks = VGroup(*[Line([x - w / 2, y, 0], [x - w / 2 + 0.16, y, 0], stroke_color=cfg.MUTED,
                                  stroke_width=2).set_opacity(0.7)
                             for y in np.linspace(self.top - 0.3, self.top - 0.3 - full, 9)])
            plate = Rectangle(width=0.36, height=0.5, stroke_width=1.5, stroke_color=mu.shade(cfg.PLATINUM, 0.5),
                              fill_color=cfg.PLATINUM, fill_opacity=1).move_to([x, self.bottom + 0.4, 0])
            self.liquid.add(liquid)
            self.gas.add(gas)
            sheen = VGroup(
                Line([x - .21, self.bottom + .33, 0], [x - .21, self.top - .34, 0],
                     stroke_color="#A6D7EB", stroke_width=3.0, stroke_opacity=.31),
                Line([x + .27, self.bottom + .30, 0], [x + .27, self.top - .35, 0],
                     stroke_color="#76A5BB", stroke_width=1.5, stroke_opacity=.47),
            )
            self.tubes.add(VGroup(tube, sheen, ticks, plate))
        wire = VMobject(stroke_color=cfg.WIRE, stroke_width=6).set_points_as_corners(
            [[self.xs[0], self.bottom + 0.15, 0], [self.xs[0], self.bottom - 0.95, 0], [-0.95, self.bottom - 0.95, 0]])
        wire2 = VMobject(stroke_color=cfg.WIRE, stroke_width=6).set_points_as_corners(
            [[0.95, self.bottom - 0.95, 0], [self.xs[1], self.bottom - 0.95, 0], [self.xs[1], self.bottom + 0.15, 0]])
        self.supply = supply_badge(width=1.9).shift(DOWN * (tube_h / 2 + .95))
        self.parts.add(wire, wire2, self.supply)
        rng = np.random.default_rng(cfg.SEED + 61)
        self.bubbles = VGroup()
        self.bubble_specs = []
        for i, count in ((0, 5), (1, 10)):
            for _ in range(count):
                b = Circle(radius=rng.uniform(0.04, 0.07), stroke_width=2,
                           stroke_color=cfg.OXYGEN if i == 0 else cfg.HYDROGEN,
                           fill_color=cfg.OXYGEN if i == 0 else cfg.HYDROGEN, fill_opacity=0.4)
                self.bubbles.add(b)
                self.bubble_specs.append((i, rng.uniform(0, 1), rng.uniform(-0.22, 0.22)))
        self.add(self.liquid, self.gas, self.bubbles, self.tubes, self.parts)
        self.shift(self.origin)
        self.clock = 0.0
        self.refresh(0.0)
        self.add_updater(lambda m, dt: m.refresh(dt))

    def volumes(self) -> tuple[float, float]:
        h2, o2 = em.WATER.gas(self.t())
        return min(h2, 1.0), min(o2, 0.5)

    def column(self, i: int) -> float:
        """Screen height of the gas column in tube ``i`` (0 = oxygen, 1 = hydrogen)."""
        h2, o2 = self.volumes()
        return self.full * (o2 if i == 0 else h2)

    def refresh(self, dt: float) -> None:
        self.clock += dt
        c = self.get_center_of_tubes()
        rate = 1.0 if self.volumes()[0] < 1.0 and self.t() > 0 else 0.0
        for i, gas in enumerate(self.gas):
            hgt = max(self.column(i), 0.01)
            gas.stretch_to_fit_height(hgt)
            gas.move_to(c + np.array([self.xs[i], self.top - 0.12 - hgt / 2, 0]))
            gas.set_fill(opacity=0.95 if hgt > 0.02 else 0.0)
        for b, (i, ph, dx) in zip(self.bubbles, self.bubble_specs):
            y0 = self.bottom + 0.7
            y1 = self.top - 0.12 - self.column(i)
            u = np.mod(ph + 0.45 * self.clock, 1.0)
            b.move_to(c + np.array([self.xs[i] + dx, y0 + (y1 - y0) * u, 0]))
            b.set_opacity(0.0 if rate == 0 or y1 - y0 < 0.1 else 0.9)

    def get_center_of_tubes(self) -> np.ndarray:
        return (self.tubes[0][0].get_center() + self.tubes[1][0].get_center()) / 2

    def molecule_rows(self, i: int, spacing: float = 0.26) -> int:
        """Rows of evenly spaced molecule dots that fit gas column ``i``: the same spacing in both tubes,
        so the row counts keep the volume ratio (equal volumes, equal numbers of molecules)."""
        return int(round(self.column(i) / spacing))


# ----------------------------------------------------------------------------
# Voltages, barriers, slopes
# ----------------------------------------------------------------------------


class VoltageStack(VGroup):
    """A horizontal volt axis (``unit`` screen units per volt) with stacked segments."""

    def __init__(self, *, at=ORIGIN, unit: float = 5.6, hi: float = 2.0, bar_h: float = 0.8) -> None:
        super().__init__()
        self.unit, self.bar_h = unit, bar_h
        self.origin = np.asarray(at, dtype=float) + LEFT * unit * hi / 2
        axis = Line(self.x(0), self.x(hi), stroke_color=cfg.MUTED, stroke_width=3)
        ticks = VGroup()
        for v in np.arange(0, hi + 1e-9, 0.5):
            ticks.add(Line(self.x(v) + DOWN * 0.08, self.x(v) + UP * 0.08, stroke_color=cfg.MUTED, stroke_width=2.5),
                      txt(f"{v:g}", cfg.FONT["tiny"], cfg.MUTED).next_to(self.x(v), DOWN, buff=0.16))
        unit_t = txt("volts", cfg.FONT["tiny"], cfg.MUTED).next_to(self.x(hi), RIGHT, buff=0.25)
        self.axis = VGroup(axis, ticks, unit_t)
        self.add(self.axis)

    def x(self, v: float) -> np.ndarray:
        return self.origin + RIGHT * v * self.unit

    def segment(self, start: float, value: float, color: str, label: str | None = None,
                text_color: str = cfg.BG) -> VGroup:
        rect = Rectangle(width=value * self.unit, height=self.bar_h, stroke_width=0, fill_color=color,
                         fill_opacity=0.95)
        rect.move_to(self.x(start + value / 2) + UP * (self.bar_h / 2 + 0.06))
        group = VGroup(rect)
        if label:
            lab = txt(label, cfg.FONT["small"], text_color).move_to(rect)
            if lab.width > rect.width - 0.1:
                lab.next_to(rect, UP, buff=0.15).set_color(color)
            group.add(lab)
        group.rect = rect
        return group

    def marker(self, value: float, text: str, color: str, up: bool = True, lift: float = 1.25) -> VGroup:
        top = self.x(value) + UP * (self.bar_h + lift)
        line = DashedLine(self.x(value), top, stroke_color=color, stroke_width=3, dash_length=0.1)
        label = txt(text, cfg.FONT["small"], color).next_to(top, UP, buff=0.1)
        return VGroup(line, label)


class BarrierPlot(VGroup):
    """Energy along the reaction: water (left, low), H₂ + O₂ (right, higher), with a
    barrier ``barrier()`` (screen units) on top; endpoints never move."""

    def __init__(self, barrier: Callable[[], float], *, at=ORIGIN, span: float = 7.0, rise: float = 1.6,
                 color: str = cfg.GIBBS) -> None:
        super().__init__()
        self.barrier, self.span, self.rise = barrier, span, rise
        self.origin = np.asarray(at, dtype=float)
        self.color = color
        self.curve = VMobject(stroke_color=color, stroke_width=7, fill_opacity=0)
        self.glow = VMobject(stroke_color=color, stroke_width=22, stroke_opacity=0.14, fill_opacity=0)
        decorative(self.glow)
        self.add(self.glow, self.curve)
        self.refresh()
        self.add_updater(lambda m: m.refresh())

    def level(self, x: float, b: float | None = None) -> float:
        b = self.barrier() if b is None else b
        s = float(np.clip((x - 0.15) / 0.7, 0, 1))
        step = self.rise * s * s * (3 - 2 * s)
        return step + b * math.exp(-((x - 0.5) / 0.13) ** 2)

    def point(self, x: float, b: float | None = None) -> np.ndarray:
        return self.origin + np.array([(x - 0.5) * self.span, self.level(x, b) - self.rise / 2, 0.0])

    def refresh(self) -> None:
        pts = [self.point(x) for x in np.linspace(0, 1, 120)]
        self.curve.set_points_smoothly(pts)
        self.glow.set_points_smoothly(pts)


class GibbsSlope(VGroup):
    """Reactants on a high shelf, products ``|ΔG|`` lower (``unit`` screen units per kJ). From Part 1."""

    def __init__(self, dg: float = pm.DANIELL.dg, *, at=ORIGIN, width: float = 8.0, unit: float = 0.0185,
                 color: str = cfg.GIBBS) -> None:
        super().__init__()
        self.dg, self.unit, self.span = dg, unit, width
        self.origin = np.asarray(at, dtype=float)
        self.drop = abs(dg) * unit
        pts = [self.point(x) for x in np.linspace(0, 1, 160)]
        core = VMobject(stroke_color=color, stroke_width=7, fill_opacity=0).set_points_smoothly(pts)
        glow = core.copy().set_stroke(color, width=22, opacity=0.15)
        decorative(glow)
        ground = VMobject(stroke_width=0, fill_color=color, fill_opacity=0.08)
        ground.set_points_as_corners([*pts, self.point(1) + DOWN * 0.6, self.point(0) + DOWN * (0.6 + self.drop),
                                      pts[0]])
        self.add(ground, glow, core)
        self.core = core

    def level(self, x: float) -> float:
        s = float(np.clip((x - 0.22) / 0.56, 0, 1))
        return -self.drop * (s * s * (3 - 2 * s))

    def point(self, x: float) -> np.ndarray:
        return self.origin + np.array([(x - 0.5) * self.span, self.drop / 2 + self.level(x), 0.0])

    def ball_at(self, x: float, radius: float = 0.24) -> np.ndarray:
        return self.point(x) + UP * radius


# ----------------------------------------------------------------------------
# Growth pictures
# ----------------------------------------------------------------------------


class GrowthPanel(VGroup):
    """Side view of a deposit: lattice cells (column, row) revealed in deposition order
    as ``shown()`` (0 … 1) rises; a steel substrate underneath."""

    def __init__(self, cells, shown: Callable[[], float], *, at=ORIGIN, width: float = 5.4, rows: int = 22,
                 color: str = cfg.COPPER, cols: int | None = None) -> None:
        super().__init__()
        self.cells, self.shown, self.tint = list(cells), shown, color
        cols = cols or (max(c for c, _ in self.cells) + 1)
        self.cell = width / cols
        s = self.cell
        base = Rectangle(width=width + 0.1, height=0.32, stroke_width=0, fill_color=cfg.STEEL_KEY,
                         fill_opacity=1).move_to(at)
        self.base = base
        origin = base.get_top() + LEFT * width / 2 + RIGHT * s / 2 + UP * s / 2
        self.squares = VGroup()
        for c, r in self.cells:
            r_shown = min(r, rows - 1)
            sq = Square(side_length=s * 0.92, stroke_width=0, fill_color=color, fill_opacity=0)
            sq.move_to(origin + RIGHT * c * s + UP * r_shown * s)
            if r >= rows:
                sq._clipped = True
            self.squares.add(sq)
        self.add(base, self.squares)
        self.refresh()
        self.add_updater(lambda m: m.refresh())

    def count(self) -> int:
        return int(round(np.clip(self.shown(), 0, 1) * len(self.cells)))

    def refresh(self) -> None:
        n = self.count()
        for i, sq in enumerate(self.squares):
            shade = 0.75 + 0.25 * ((i * 7) % 5) / 4
            sq.set_fill(mu.shade(self.tint, shade) if shade < 1 else self.tint,
                        opacity=(0.95 if i < n and not getattr(sq, "_clipped", False) else 0.0))


def film_section(at=ORIGIN, width: float = 6.0, film: float = 0.55, label: str = "") -> VGroup:
    """Cross-section: a steel substrate with a copper film of screen thickness ``film`` (exaggerated)."""
    sub = Rectangle(width=width, height=0.9, stroke_width=0, fill_color=cfg.STEEL_KEY, fill_opacity=1)
    coat = Rectangle(width=width, height=film, stroke_width=0, fill_color=cfg.COPPER, fill_opacity=1)
    coat.next_to(sub, UP, buff=0)
    group = VGroup(sub, coat).move_to(at)
    group.sub, group.coat = sub, coat
    return group


def balance(value: Callable[[], float], *, at=ORIGIN, decimals: int = 3, color: str = cfg.COPPER,
            title: str = "scale") -> VGroup:
    """A digital balance: a pan on a body with a live gram readout (``DecimalNumber`` × MATH_SCALE)."""
    body = RoundedRectangle(width=3.2, height=1.25, corner_radius=0.18, stroke_color=cfg.MUTED, stroke_width=3,
                            fill_color=cfg.SUPPLY, fill_opacity=1)
    pan = RoundedRectangle(width=2.5, height=0.16, corner_radius=0.06, stroke_width=0, fill_color=cfg.STEEL,
                           fill_opacity=1).next_to(body, UP, buff=0.18)
    stem = Rectangle(width=0.22, height=0.18, stroke_width=0, fill_color=cfg.MUTED, fill_opacity=1).next_to(
        pan, DOWN, buff=0)
    screen = RoundedRectangle(width=2.5, height=0.72, corner_radius=0.08, stroke_width=0, fill_color="#0B2A1E",
                              fill_opacity=1).move_to(body)
    number = DecimalNumber(value(), num_decimal_places=decimals, font_size=40 * MATH_SCALE, color=color,
                           group_with_commas=False)
    unit = txt("g", cfg.FONT["small"], color)
    casing = side_faces(body, RIGHT * .24 + UP * .14, "#54687C", "#1D2D40")
    tray_top = Polygon(pan.get_corner(UL), pan.get_corner(UR), pan.get_corner(UR) + RIGHT * .2 + UP * .13,
                       pan.get_corner(UL) + RIGHT * .2 + UP * .13, fill_color="#A5B6C0",
                       fill_opacity=1, stroke_color="#BDCBD4", stroke_width=1.6)
    group = VGroup(casing, body, stem, tray_top, pan, screen, number, unit).move_to(at)

    def follow(m):
        number.set_value(value())
        number.move_to(screen.get_center() + LEFT * 0.25)
        unit.next_to(number, RIGHT, buff=0.3, aligned_edge=DOWN)

    follow(group)
    group.add_updater(follow)
    group.number, group.pan, group.screen = number, pan, screen
    return group


def atom_pile(metal: str, count: int, *, at=ORIGIN, r: float = 0.2, per_row: int = 3) -> VGroup:
    """``count`` atoms of ``metal`` stacked in rows of ``per_row`` (bottom-up)."""
    color = {"Ag": cfg.SILVER, "Cu": cfg.COPPER, "Al": cfg.ALUMINIUM, "Na": cfg.SODIUM_METAL}[metal]
    group = VGroup()
    for i in range(count):
        row, col = divmod(i, per_row)
        group.add(bead([(col - (per_row - 1) / 2) * 2.05 * r, row * 1.8 * r, 0], color, r))
    return group.move_to(at, aligned_edge=DOWN) if count else group


# ----------------------------------------------------------------------------
# 3D: the plating bath with a key
# ----------------------------------------------------------------------------


def metal_key_parts(kx: float, color: str, edge: str) -> list[Body]:
    """The bow, shoulder, blade, and teeth of a projected metal key."""
    back = Hoop([kx, .15, -.045], .303, mu.shade(color, .76), width=15, stripes=0)
    ring = Hoop([kx, .15, .043], .30, color, width=17, stripes=0, stripe=edge)
    collar = Block([kx, -.16, 0], (.29, .18, .16), color, edge=edge)
    shank = Block([kx, -.60, 0], (.17, .89, .125), color, edge=edge)
    teeth = [Block([kx + .12 + .018 * j, -.90 + .19 * j, 0], (.14 + .025 * j, .115, .125),
                   color, edge=edge) for j in range(3)]
    return [back, ring, collar, shank, *teeth]


def plating_bath(at=ORIGIN, *, coat: Callable[[], float], zoom: float = 1.0, yaw: float = 0.26, pitch: float = 0.24):
    """A glass bath of copper sulfate: a copper bar (anode, right) and a hanging
    key (cathode, left) whose grey body crossfades to copper as ``coat()`` runs
    0 → 1. The source takes electrons from the anode lead and supplies them
    to the cathode lead. ``ns.flow`` drives both sets of markers."""
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=20)
    glass = Beaker(stage, [0, -1.30, 0], radius=1.97, height=2.50, level=1.88, liquid_color=cfg.COPPER_ION)
    kx = -0.72
    anode = Block([0.78, -0.05, 0], (0.22, 2.2, 0.62), cfg.COPPER, edge="#D5A288")

    grey = metal_key_parts(kx, cfg.STEEL_KEY, "#A9B4BC")
    copper = metal_key_parts(kx, "#AD6433", "#E3A67B")
    for body in copper:
        body.presence = 0.0

    y_wire = 1.64
    supply_a = np.array([.68, y_wire, 0])
    supply_c = np.array([-.62, y_wire, 0])
    right_wire = [[.78, 1.05, 0], [.78, y_wire, 0], supply_a]
    left_wire = [supply_c, [kx, y_wire, 0], [kx, .45, 0]]
    paths = (PolyPath(right_wire), PolyPath(left_wire))
    leads = [Segment(a, b, color, width=5, opacity=.96)
             for points, color in ((right_wire, "#C08163"), (left_wire, "#78A3B9"))
             for a, b in zip(points, points[1:])]

    bench_at = np.array([.03, y_wire + .10, 0])
    case = Block(bench_at, (1.30, .57, .41), "#405466", edge="#8194A3")
    lcd = Block(bench_at + [0, .04, .21], (.67, .30, .04), "#17343B", edge="#668E91")
    terminals = [
        Drum(point, .092, .058, color, axis=(1, 0, 0), stripe="#94A4AE", sectors=2)
        for point, color in ((supply_c, "#48697F"), (supply_a, "#A15841"))
    ]
    bench = Apparatus(bench_at, case, lcd, *terminals, bias=.28)
    labels = [
        Tag(txt(mark, 23, color), bench_at + [x, .044, .24])
        for mark, x, color in (("−", -.50, "#9ACDEC"), ("DC", 0, "#C1E5DF"), ("+", .50, "#F2AC95"))
    ]

    flow = Knob(0.0)
    phase = Knob(0.0)
    n_e = 6
    def electron_points():
        s = np.mod(np.arange(n_e) / n_e + phase(), 1)
        return np.vstack([path.at(s) for path in paths])
    electrons = GlowDots(electron_points, cfg.ELECTRON, radius=.055,
                         alpha=lambda: min(1.0, 3 * flow()))
    rng = np.random.default_rng(cfg.SEED + 11)
    homes = glass.inside(disc_samples(16, rng, avoid=[(kx / 1.6, 0, 0.35), (0.78 / 1.6, 0, 0.3)]))
    ions = Dots(lambda: jiggle(homes, stage.clock, 0.06, 2), cfg.COPPER_ION, radius=0.07, alpha=0.9)
    stage.add_body(anode, *grey, *copper, *leads, bench, ions, electrons)
    stage.add_overlay(*labels)

    def follow(_m, dt):
        phase.value += 0.25 * flow() * dt
        c = float(np.clip(coat(), 0, 1))
        for g, cu in zip(grey, copper):
            cu.presence = c * stage.presence
            g.presence = (1.0 - c) * stage.presence

    stage.add_updater(follow, index=0)

    def label(mob: Mobject, point, offset=ORIGIN) -> Tag:
        tag = Tag(mob, point, offset)
        tag.presence = 0.0
        stage.add_overlay(tag)
        return tag

    ns = SimpleNamespace(stage=stage, glass=glass, anode=anode, key=grey, coat_key=copper, flow=flow,
                         electrons=electrons, ions=ions, label=label, key_point=np.array([kx, -0.4, 0]),
                         anode_point=np.array([0.78, -0.4, 0]), supply=(bench, *labels),
                         paths=paths, terminals=(supply_a, supply_c))
    return stage, ns


# ----------------------------------------------------------------------------
# 3D: a salt crystal that melts
# ----------------------------------------------------------------------------


def melt_stage(at=ORIGIN, *, zoom: float = 1.0, yaw: float = 0.62, pitch: float = 0.32):
    """A 4 × 3 × 3 rock-salt block (green Na⁺ small, purple Cl⁻ large). ``ns.melt``
    0 → 1 loosens it: the block swells, sites scatter and every ion wanders."""
    S = SaltModel(n=(4, 3, 3), a=0.62, leaving=0)
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=16)
    melt = Knob(0.0)
    rng = np.random.default_rng(cfg.SEED + 44)
    scatter = rng.normal(0, 1, (len(S.sites), 3)) * 0.42
    phases = rng.uniform(0, 2 * np.pi, (len(S.sites), 3))

    def pos(i: int) -> np.ndarray:
        m = ease(melt())
        base = S.sites[i] * (1 + 0.32 * m) + scatter[i] * m
        amp = 0.025 + 0.16 * m
        wob = amp * np.sin(stage.clock * np.array([1.3, 1.7, 1.1]) * (1 + 0.6 * m) + phases[i])
        return base + wob

    balls = [Ball(lambda i=i: pos(i), S.r[s] * 0.92, cfg.CATION if s > 0 else cfg.ANION, layers=14)
             for i, s in enumerate(S.signs)]
    stage.add_body(*balls)
    ns = SimpleNamespace(stage=stage, melt=melt, balls=balls, signs=S.signs, pos=pos, sites=S.sites)

    def label(mob: Mobject, point, offset=ORIGIN) -> Tag:
        tag = Tag(mob, point, offset)
        tag.presence = 0.0
        stage.add_overlay(tag)
        return tag

    ns.label = label
    return stage, ns


def ease(u: float) -> float:
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)


# ----------------------------------------------------------------------------
# 3D: islands on a surface
# ----------------------------------------------------------------------------


def nucleation_stage(at=ORIGIN, *, zoom: float = 1.0, yaw: float = 0.45, pitch: float = 0.62,
                     model: em.Nucleation = em.NUCLEATION, cell: float = 0.34):
    """A grey metal surface seen at a tilt. ``ns.cover`` 0 → 1 fills the model's
    sites in order: isolated nuclei, growing islands, one continuous film. A few
    copper atoms fall onto the next sites to be filled."""
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=18)
    cover = Knob(0.0)
    nx, ny = model.nx, model.ny
    half = np.array([nx * cell / 2, 0, ny * cell / 2])
    corners = [[-half[0] - 0.2, -0.12, -half[2] - 0.2], [half[0] + 0.2, -0.12, -half[2] - 0.2],
               [half[0] + 0.2, -0.12, half[2] + 0.2], [-half[0] - 0.2, -0.12, half[2] + 0.2]]
    floor = Face(corners, cfg.STEEL_KEY, opacity=0.55, edge_opacity=0.8)
    order = np.array(model.order, dtype=float)
    grid_pts = np.column_stack([(order[:, 0] - (nx - 1) / 2) * cell, np.zeros(len(order)),
                                (order[:, 1] - (ny - 1) / 2) * cell])

    def filled():
        k = int(round(np.clip(cover(), 0, 1) * len(order)))
        return grid_pts[:k] if k else np.zeros((0, 3))

    def falling():
        k = int(round(np.clip(cover(), 0, 1) * len(order)))
        nxt = grid_pts[k:k + 4]
        if len(nxt) == 0 or cover() <= 0 or cover() >= 1:
            return np.zeros((0, 3))
        h = 0.25 + 1.4 * np.mod(stage.clock * 1.4 + np.arange(len(nxt)) * 0.27, 1.0)[::-1]
        return nxt + np.column_stack([np.zeros(len(nxt)), h, np.zeros(len(nxt))])

    atoms = Dots(filled, cfg.COPPER, radius=cell * 0.56)
    incoming = Dots(falling, cfg.COPPER, radius=cell * 0.5, alpha=0.75)
    stage.add_body(floor, atoms, incoming)
    ns = SimpleNamespace(stage=stage, cover=cover, atoms=atoms, filled=filled, grid=grid_pts, model=model)

    def label(mob: Mobject, point, offset=ORIGIN) -> Tag:
        tag = Tag(mob, point, offset)
        tag.presence = 0.0
        stage.add_overlay(tag)
        return tag

    ns.label = label
    return stage, ns



# ----------------------------------------------------------------------------
# Instruments
# ----------------------------------------------------------------------------


def supply_badge(*, flip: bool = False, label: str = "DC", width: float = 1.9) -> VGroup:
    """Compact bench supply with an inset display and side terminal collars."""
    width -= .12
    front = RoundedRectangle(width=width, height=.76, corner_radius=.095,
                             stroke_color="#7B8F9D", stroke_width=2.2,
                             fill_color="#344858", fill_opacity=1)
    sides = side_faces(front, RIGHT * .17 + UP * .12, "#587080", "#253440")
    screen = RoundedRectangle(width=.63, height=.36, corner_radius=.042, stroke_width=1.4,
                              stroke_color="#69868D", fill_color="#142D35", fill_opacity=1).move_to(front)
    sockets = VGroup()
    for side, sign in ((-1, "-" if flip else "+"), (1, "+" if flip else "-")):
        x = side * (width / 2 - .30)
        port = Circle(radius=.147, fill_color="#263846", fill_opacity=1, stroke_color="#B1C0C9",
                      stroke_width=1.5).move_to([x, 0, 0])
        mark = charge_mark(sign, 26).move_to(port)
        sockets.add(VGroup(port, mark))
    name = txt(label, cfg.FONT["tiny"], "#C4E9DE").move_to(screen)
    group = VGroup(sides, front, screen, sockets, name)
    group.front, group.terminals = front, sockets
    return group


class ClockFace(VGroup):
    """A clock whose minute hand sweeps a shaded sector: ``minutes()`` of one hour."""

    def __init__(self, minutes: Callable[[], float], *, at=ORIGIN, radius: float = 1.0,
                 color: str = cfg.GOLD) -> None:
        super().__init__()
        self.minutes, self.radius = minutes, radius
        face = Circle(radius=radius, stroke_color=cfg.WHITE, stroke_width=4, fill_color=cfg.PANEL, fill_opacity=0.95)
        ticks = VGroup(*[Line(rotate_vector(UP, -i * TAU / 12) * radius * (0.8 if i % 3 else 0.7),
                              rotate_vector(UP, -i * TAU / 12) * radius * 0.92, stroke_color=cfg.MUTED,
                              stroke_width=3 if i % 3 else 5) for i in range(12)])
        self.sector = VMobject(stroke_width=0, fill_color=color, fill_opacity=0.35)
        self.hand = Line(ORIGIN, UP * radius * 0.78, stroke_color=color, stroke_width=7)
        hub = Dot(radius=0.07, color=cfg.WHITE)
        self.add(face, self.sector, ticks, self.hand, hub)
        self.move_to(at)
        self.refresh()
        self.add_updater(lambda m: m.refresh())

    def refresh(self) -> None:
        c = self[0].get_center()
        f = float(np.clip(self.minutes() / 60.0, 0, 1))
        ang = -f * TAU
        self.hand.put_start_and_end_on(c, c + rotate_vector(UP, ang) * self.radius * 0.78)
        if f > 1e-3:
            arc = [c] + [c + rotate_vector(UP, a) * self.radius * 0.95 for a in np.linspace(0, ang, 40)] + [c]
            self.sector.set_points_as_corners(arc)
            self.sector.set_fill(opacity=0.35)
        else:
            self.sector.set_points_as_corners([c, c + UP * 1e-3, c])
            self.sector.set_fill(opacity=0)


class Ammeter(VGroup):
    """A moving-coil ammeter: a 0 … ``top`` A arc and a needle at ``amps()``."""

    def __init__(self, amps: Callable[[], float], *, at=ORIGIN, top: float = 5.0, radius: float = 1.1) -> None:
        super().__init__()
        self.amps, self.top, self.radius = amps, top, radius
        body = RoundedRectangle(width=2.6 * radius, height=1.75 * radius, corner_radius=0.18, stroke_color=cfg.MUTED,
                                stroke_width=3, fill_color=cfg.PANEL, fill_opacity=0.95)
        self.pivot_offset = DOWN * 0.55 * radius
        scale = VGroup()
        for i in range(int(top) + 1):
            a = PI * (0.85 - 0.7 * i / top)
            d = np.array([math.cos(a), math.sin(a), 0])
            scale.add(Line(self.pivot_offset + d * radius * 0.88, self.pivot_offset + d * radius * 1.02,
                           stroke_color=cfg.MUTED, stroke_width=3))
            scale.add(txt(str(i), 26, cfg.MUTED).move_to(self.pivot_offset + d * radius * 1.2))
        self.needle = Line(ORIGIN, UP, stroke_color=cfg.CHARGE, stroke_width=6)
        unit = txt("A", cfg.FONT["tiny"], cfg.WHITE).move_to(self.pivot_offset + UP * 0.35 * radius)
        hub = Dot(self.pivot_offset, radius=0.07, color=cfg.WHITE)
        self.add(body, scale, unit, self.needle, hub)
        self.move_to(at)
        self.refresh()
        self.add_updater(lambda m: m.refresh())

    def refresh(self) -> None:
        pivot = self[0].get_center() + self.pivot_offset
        f = float(np.clip(self.amps() / self.top, 0, 1))
        a = PI * (0.85 - 0.7 * f)
        self.needle.put_start_and_end_on(pivot, pivot + np.array([math.cos(a), math.sin(a), 0]) * self.radius * 0.95)


class SmelterCell(VGroup):
    """Hall–Héroult cell, schematic cutaway: steel shell, carbon lining, molten
    cryolite with dissolved alumina (orange), liquid aluminium (silver) below,
    carbon anodes from above that ``wear()`` (0 … 1) shortens, and CO₂ bubbles."""

    def __init__(self, *, at=ORIGIN, w: float = 5.6, h: float = 3.0, wear: Callable[[], float] = lambda: 0.0,
                 pool: Callable[[], float] = lambda: 0.5) -> None:
        super().__init__()
        self.w, self.h, self.wear, self.pool = w, h, wear, pool
        self.clock = 0.0
        shell = RoundedRectangle(width=w, height=h, corner_radius=0.15, stroke_color=cfg.STEEL, stroke_width=4,
                                 fill_color="#2A2F36", fill_opacity=1)
        lining = Rectangle(width=w - 0.36, height=h - 0.5, stroke_width=0, fill_color="#1E1F22",
                           fill_opacity=1).move_to(DOWN * 0.07)
        bath = Rectangle(width=w - 0.7, height=h - 1.0, stroke_width=0, fill_color="#E8742A",
                         fill_opacity=0.55).move_to(DOWN * 0.05)
        self.metal = Rectangle(width=w - 0.7, height=0.4, stroke_width=0, fill_color=cfg.ALUMINIUM, fill_opacity=0.95)
        self.anodes = VGroup(*[Rectangle(width=1.1, height=1.2, stroke_color="#55585E", stroke_width=2,
                                         fill_color="#26272B", fill_opacity=1) for _ in range(2)])
        self.rods = VGroup(*[Line(ORIGIN, UP, stroke_color=cfg.STEEL, stroke_width=7) for _ in range(2)])
        self.bus = Line([-w / 2 + 0.4, h / 2 + 0.9, 0], [w / 2 - 0.4, h / 2 + 0.9, 0], stroke_color=cfg.COPPER,
                        stroke_width=10)
        rng = np.random.default_rng(cfg.SEED + 71)
        self.bubbles = VGroup(*[Circle(radius=rng.uniform(0.05, 0.09), stroke_color=cfg.WHITE, stroke_width=2,
                                       fill_color=cfg.WHITE, fill_opacity=0.25) for _ in range(12)])
        self.bubble_specs = [(k % 4, rng.uniform(0, 1)) for k in range(12)]
        steel_depth = side_faces(shell, RIGHT * .45 + UP * .22, "#48555E", "#242F38",
                                 stroke="#82909D")
        rim = Line([-w/2 + .19, h/2 - .34, 0], [w/2 - .19, h/2 - .34, 0],
                   stroke_color="#83929C", stroke_width=3, stroke_opacity=.72)
        self.pool_surface = VMobject(fill_color="#CDD3D7", fill_opacity=.90,
                                    stroke_color="#E1E9EB", stroke_width=1.2)
        self.add(shell, steel_depth, lining, bath, self.metal, self.pool_surface,
                 self.anodes, self.rods, self.bus, self.bubbles, rim)
        self.move_to(at)
        self.refresh(0.0)
        self.add_updater(lambda m, dt: m.refresh(dt))

    def refresh(self, dt: float) -> None:
        self.clock += dt
        c = self[0].get_center()
        w, h = self.w, self.h
        floor = c[1] - h / 2 + 0.3
        ph = 0.25 + 0.35 * float(np.clip(self.pool(), 0, 1))
        self.metal.stretch_to_fit_height(ph).move_to([c[0], floor + ph / 2, 0])
        left, right = self.metal.get_corner(UL), self.metal.get_corner(UR)
        depth = RIGHT * .13 + UP * .11
        self.pool_surface.set_points_as_corners([left, right, right + depth, left + depth, left])
        length = 1.2 * (1 - 0.45 * float(np.clip(self.wear(), 0, 1)))
        tip = floor + ph + 0.35
        for k, (anode, rod) in enumerate(zip(self.anodes, self.rods)):
            x = c[0] + (-1 if k == 0 else 1) * w * 0.2
            anode.stretch_to_fit_height(length).move_to([x, tip + length / 2, 0])
            rod.put_start_and_end_on([x, tip + length, 0], [x, c[1] + h / 2 + 0.9, 0])
        top = c[1] + h / 2 - 0.5
        for b, (slot, ph0) in zip(self.bubbles, self.bubble_specs):
            k, side = divmod(slot, 2)
            x = c[0] + (-1 if k == 0 else 1) * w * 0.2 + (-1 if side == 0 else 1) * 0.62
            u = np.mod(ph0 + 0.4 * self.clock, 1.0)
            b.move_to([x, tip + 0.1 + u * (top - tip - 0.1), 0])
            b.set_opacity(0.9 * float(np.clip((1 - u) / 0.2, 0, 1)))

__all__ = [name for name in dir() if not name.startswith("_")] + ["cfg", "pm", "cm", "em", "mu", "rd", "np",
                                                                     "SimpleNamespace", "math", "_Digits"]
