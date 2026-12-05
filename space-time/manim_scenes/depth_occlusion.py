"""Local sphere/line occlusion for the two 3D demonstrations in Scene 9.

The original batched wireframe remains behind the spheres. This body adds
only the wire and clock fragments that are actually nearer than a sphere's
visible surface; unrelated stages retain their existing drawing order.
"""
from __future__ import annotations

import numpy as np
from manim import VGroup

from manim_scenes.stage3d import Body, Mesh, _segments_as_points
from manim_scenes.spacetime import _circle_points, _TEMPLATE


def supported_height(profile, radius: float) -> float:
    """Lowest sphere centre that does not intersect an axisymmetric sheet."""
    r = np.linspace(0., radius, 513)
    lower_hemisphere = np.sqrt(np.maximum(0., radius*radius-r*r))
    return float(np.max(profile(r)+lower_hemisphere))


class SphereFrontLayer(Body):
    """Precisely clip foreground parts of a Mesh or ClockLattice over balls."""
    def __init__(self, source, spheres):
        super().__init__()
        self.source, self.spheres = source, tuple(spheres)
        self.depth_key = 1000.
        self.lines = [line.copy() for line in source.lines]
        if isinstance(source, Mesh):
            self.glows = [glow.copy() for glow in source.glows]
            self.dots = []
        else:
            self.glows = [source.glow.copy()]
            self.dots = [dot.copy() for dot in source.dots]
        self.mob = VGroup(*self.glows, *self.lines, *self.dots)
        self.front_fragment_count = 0

    def _classifier(self, stage, R):
        spheres = []
        for sphere in self.spheres:
            if sphere.presence <= .004:
                continue
            centre, size, depth = stage.project(sphere.where()[None, :], R)
            spheres.append((centre[0], float(size[0]), float(depth[0]), sphere.radius))

        def in_front(points):
            screen, _, depth = stage.project(points, R)
            covered = np.zeros(len(screen), dtype=bool)
            surface = np.full(len(screen), -np.inf)
            for centre, size, z, radius in spheres:
                distance2 = np.sum((screen[:, :2]-centre[:2])**2, axis=1)
                inside = distance2 <= (radius*size)**2
                # This matches Ball's projected circular silhouette and shaded
                # hemisphere. Compare with the front surface, not its centre.
                front = z + np.sqrt(np.maximum(0., radius*radius-distance2/(size*size)))
                covered |= inside
                surface = np.maximum(surface, np.where(inside, front, -np.inf))
            return covered & (depth > surface+1e-5)
        return in_front

    @staticmethod
    def _front_segments(a, b, classify):
        # Sample each short grid edge, then refine silhouette/depth crossings.
        # Bisection keeps the join stable while a sphere or camera moves.
        t = np.linspace(0., 1., 17)
        samples = a[:, None, :]+(b-a)[:, None, :]*t[None, :, None]
        front = classify(samples.reshape(-1, 3)).reshape(len(a), len(t))
        edge, interval = np.nonzero(front[:, :-1] | front[:, 1:])
        if not len(edge):
            return np.empty((0, 3)), np.empty((0, 3)), edge
        lo, hi = t[interval].copy(), t[interval+1].copy()
        left_front, right_front = front[edge, interval], front[edge, interval+1]
        origins, spans = a[edge], (b-a)[edge]
        for boundary, needs, find_start in ((lo, ~left_front, True), (hi, ~right_front, False)):
            ids = np.flatnonzero(needs)
            low, high = lo[ids].copy(), hi[ids].copy()
            for _ in range(9):
                middle = (low+high)*.5
                mask = classify(origins[ids]+spans[ids]*middle[:, None])
                move_high = mask if find_start else ~mask
                high = np.where(move_high, middle, high)
                low = np.where(move_high, low, middle)
            boundary[ids] = (low+high)*.5
        return origins+spans*lo[:, None], origins+spans*hi[:, None], edge

    def place(self, stage, R, visibility):
        source = self.source
        if source.presence <= .004:
            for part in self.mob.submobjects:
                part.points = np.empty((0, 3))
            return
        classify = self._classifier(stage, R)
        if isinstance(source, Mesh):
            grid = np.asarray(source.grid() if callable(source.grid) else source.grid)
            heat = source.heat() if callable(source.heat) else source.heat
            heat = np.zeros(grid.shape[:2]) if heat is None else np.clip(heat, 0, 1)
            first, last, warmth = [], [], []
            if source.rows:
                first.append(grid[:, :-1].reshape(-1, 3));last.append(grid[:, 1:].reshape(-1, 3))
                warmth.append(((heat[:, :-1]+heat[:, 1:])*.5).ravel())
            if source.cols:
                first.append(grid[:-1].reshape(-1, 3));last.append(grid[1:].reshape(-1, 3))
                warmth.append(((heat[:-1]+heat[1:])*.5).ravel())
            a, b = np.concatenate(first), np.concatenate(last)
            which = np.searchsorted(source.edges, np.concatenate(warmth))
        else:
            points = source.positions(stage.clock)
            heat = np.clip((1-source.rates())/source.heat_scale, 0, 1)
            i, j = source.edges.T
            a, b = points[i], points[j]
            which = np.searchsorted(source.bin_edges, (heat[i]+heat[j])*.5)
        a, b, edge = self._front_segments(a, b, classify)
        screen_a, screen_b = stage.project(a, R)[0], stage.project(b, R)[0]
        groups = which[edge]
        self.front_fragment_count = len(edge)
        for k, (line, original) in enumerate(zip(self.lines, source.lines)):
            mask = groups == k
            pairs = np.stack([screen_a[mask], screen_b[mask]], axis=1).reshape(-1, 3)
            line.points = _segments_as_points(pairs) if len(pairs) else np.empty((0, 3))
            line.set_stroke(opacity=float(original.get_stroke_opacity())*self.presence)
        if isinstance(source, Mesh):
            for glow, original, line in zip(self.glows, source.glows, self.lines[-len(self.glows):]):
                glow.points = line.points.copy()
                glow.set_stroke(opacity=float(original.get_stroke_opacity())*self.presence)
        else:
            hot = groups >= len(self.lines)-2
            pairs = np.stack([screen_a[hot], screen_b[hot]], axis=1).reshape(-1, 3)
            self.glows[0].points = _segments_as_points(pairs) if len(pairs) else np.empty((0, 3))
            self.glows[0].set_stroke(opacity=float(source.glow.get_stroke_opacity())*self.presence)
            screen, size, _ = stage.project(points, R)
            visible = classify(points) if source.nodes_on else np.zeros(len(points), dtype=bool)
            flash = np.exp(-((source.tick*source.rates()*stage.clock+source.phase)%1.)*9.)
            radius = source.node_radius*size*(.75+1.35*flash)
            bins = np.searchsorted(source.bin_edges, heat)
            for k, (dot, original) in enumerate(zip(self.dots, source.dots)):
                mask = visible & (bins == k)
                dot.points = _circle_points(screen[mask], radius[mask], _TEMPLATE) if mask.any() else np.empty((0, 3))
                dot.set_fill(opacity=float(original.get_fill_opacity())*self.presence)
        self.depth_key = 1000.
