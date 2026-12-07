"""Clip wireframe fragments against shaded spheres in the energy landscapes.

The base mesh is drawn behind a sphere. Only fragments geometrically nearer
than its visible hemisphere are redrawn in front, avoiding whole-grid depth
ordering when a ball rolls from the front to the back of a curved surface.
"""
from __future__ import annotations

import numpy as np
from manim import VGroup
from manim_scenes.stage3d import Body, _segments_as_points


class MeshFrontLayer(Body):
    def __init__(self, source, spheres):
        super().__init__()
        self.source, self.spheres = source, tuple(spheres)
        self.depth_key = 1000.
        self.lines = [line.copy() for line in source.lines]
        self.glows = [glow.copy() for glow in source.glows]
        self.mob = VGroup(*self.glows, *self.lines)
        source.bias = -100.

    def place(self, stage, R, visibility):
        source = self.source
        def classify(points):
            screen, _, depth = stage.project(points, R)
            covered = np.zeros(len(screen), dtype=bool)
            surface = np.full(len(screen), -np.inf)
            for sphere in self.spheres:
                if sphere.presence <= .004:
                    continue
                centre, size, z = stage.project(sphere.where()[None, :], R)
                distance2 = np.sum((screen[:, :2]-centre[0, :2])**2, axis=1)
                inside = distance2 <= (sphere.radius*size[0])**2
                front = z[0] + np.sqrt(np.maximum(0., sphere.radius**2-distance2/size[0]**2))
                covered |= inside
                surface = np.maximum(surface, np.where(inside, front, -np.inf))
            return covered & (depth > surface+1e-5)

        grid = np.asarray(source.grid() if callable(source.grid) else source.grid)
        heat = source.heat() if callable(source.heat) else source.heat
        heat = np.zeros(grid.shape[:2]) if heat is None else np.clip(heat, 0, 1)
        a, b, hs = [], [], []
        if source.rows:
            a.append(grid[:, :-1].reshape(-1, 3)); b.append(grid[:, 1:].reshape(-1, 3))
            hs.append(((heat[:, :-1]+heat[:, 1:])/2).ravel())
        if source.cols:
            a.append(grid[:-1].reshape(-1, 3)); b.append(grid[1:].reshape(-1, 3))
            hs.append(((heat[:-1]+heat[1:])/2).ravel())
        a, b = np.concatenate(a), np.concatenate(b)
        bins = np.searchsorted(source.edges, np.concatenate(hs))
        t = np.linspace(0., 1., 17)
        samples = a[:, None]+(b-a)[:, None]*t[None, :, None]
        front = classify(samples.reshape(-1, 3)).reshape(len(a), len(t))
        edge, interval = np.nonzero(front[:, :-1] | front[:, 1:])
        lo, hi = t[interval].copy(), t[interval+1].copy()
        origins, spans = a[edge], (b-a)[edge]
        for boundary, needs, find_start in ((lo, ~front[edge, interval], True),
                                             (hi, ~front[edge, interval+1], False)):
            ids = np.flatnonzero(needs)
            low, high = lo[ids].copy(), hi[ids].copy()
            for _ in range(9):
                middle = (low+high)*.5
                mask = classify(origins[ids]+spans[ids]*middle[:, None])
                high_first = mask if find_start else ~mask
                high = np.where(high_first, middle, high)
                low = np.where(high_first, low, middle)
            boundary[ids] = (low+high)*.5
        aa, bb = origins+spans*lo[:, None], origins+spans*hi[:, None]
        sa, sb = stage.project(aa, R)[0], stage.project(bb, R)[0]
        for k, (line, original) in enumerate(zip(self.lines, source.lines)):
            mask = bins[edge] == k
            pairs = np.stack([sa[mask], sb[mask]], axis=1).reshape(-1, 3)
            line.points = _segments_as_points(pairs) if len(pairs) else np.empty((0, 3))
            line.set_stroke(opacity=float(original.get_stroke_opacity())*self.presence)
        for glow, original, line in zip(self.glows, source.glows, self.lines[-len(self.glows):]):
            glow.points = line.points.copy()
            glow.set_stroke(opacity=float(original.get_stroke_opacity())*self.presence)
        self.depth_key = 1000.
