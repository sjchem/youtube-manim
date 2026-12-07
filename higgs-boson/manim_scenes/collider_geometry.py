"""Hollow collider barrels and beam paths with local, camera-aware occlusion.

A full ring or bunch collection cannot use one average depth relative to a
barrel. Clip the hidden fragments using ray/annular-cylinder intersections,
then draw the visible pipe and bunches over the shaded detector shells.
"""
from __future__ import annotations

import numpy as np
from manim import ManimColor, VGroup, VMobject

import config as cfg
from manim_scenes.stage3d import Drum, GlowDots, Tube, _polys_as_points, _segments_as_points, _value, _vec


def _disk_interval(origin, direction, radius):
    """Ray parameter interval inside an infinite cylinder's radial disk."""
    a = np.sum(direction[:, :2] ** 2, axis=1)
    b = 2 * np.sum(origin[:, :2] * direction[:, :2], axis=1)
    c = np.sum(origin[:, :2] ** 2, axis=1) - radius ** 2
    parallel = a < 1e-12
    discriminant = b*b - 4*a*c
    root = np.sqrt(np.maximum(0., discriminant))
    divisor = np.where(parallel, 1., 2*a)
    lo, hi = (-b-root)/divisor, (-b+root)/divisor
    lo = np.where(parallel & (c <= 0), -np.inf, lo)
    hi = np.where(parallel & (c <= 0), np.inf, hi)
    valid = np.where(parallel, c <= 0, discriminant >= 0)
    return lo, hi, valid


def beam_visible(stage, R, points, detectors):
    """Whether each point has a clear line of sight through the detector bores."""
    points = np.asarray(points, dtype=float).reshape(-1, 3)
    visible = np.ones(len(points), dtype=bool)
    eye = R.T @ np.array([0., 0., stage.distance])
    for detector in detectors:
        if detector.presence <= .004:
            continue
        frame, centre = detector.axes(), _vec(detector.centre)
        origin = np.broadcast_to((eye-centre) @ frame, points.shape)
        direction = (points-eye) @ frame
        lo, hi, valid = _disk_interval(origin, direction, detector.radius)
        z0, dz = origin[:, 2], direction[:, 2]
        parallel = np.abs(dz) < 1e-12
        denom = np.where(parallel, 1., dz)
        za, zb = (-detector.h-z0)/denom, (detector.h-z0)/denom
        zlo, zhi = np.minimum(za, zb), np.maximum(za, zb)
        zlo, zhi = np.where(parallel, -np.inf, zlo), np.where(parallel, np.inf, zhi)
        valid &= ~parallel | (np.abs(z0) <= detector.h)
        lo = np.maximum.reduce([lo, zlo, np.zeros(len(points))])
        hi = np.minimum.reduce([hi, zhi, np.full(len(points), 1.-1e-7)])
        valid &= hi > lo + 1e-9
        hole_lo, hole_hi, hole_valid = _disk_interval(origin, direction, detector.bore_radius)
        # The ray is clear when every part inside the finite outer cylinder
        # is also inside the bore; otherwise an annular cap or side wall hides it.
        hidden = valid & (~hole_valid | (lo < hole_lo-1e-8) | (hi > hole_hi+1e-8))
        visible &= ~hidden
    return visible


class ColliderDetector(Drum):
    """A shaded barrel with annular end caps and a continuous axial beam bore."""
    def __init__(self, *args, bore_radius, **kwargs):
        super().__init__(*args, **kwargs)
        self.bore_radius = bore_radius
        self.inner = VMobject(stroke_width=0, fill_color=ManimColor(self.rgb*.27))
        self.inner_edge = VMobject(stroke_color=cfg.MEASURE, stroke_width=1.5, fill_opacity=0)
        self.mob = VGroup(self.inner, *self.bands, self.cap_a, self.cap_b, self.edge, self.inner_edge)

    def place(self, stage, R, visibility):
        super().place(stage, R, visibility)
        frame, centre = self.axes(), _vec(self.centre)
        angles = self.angles + float(_value(self.spin))
        radial = np.column_stack([np.cos(angles), np.sin(angles), np.zeros_like(angles)]) @ frame.T
        top_o = centre + self.radius*radial + frame[:, 2]*self.h
        bottom_o = centre + self.radius*radial - frame[:, 2]*self.h
        top_i = centre + self.bore_radius*radial + frame[:, 2]*self.h
        bottom_i = centre + self.bore_radius*radial - frame[:, 2]*self.h
        screen = stage.project(np.vstack([top_o, bottom_o, top_i, bottom_i]), R)[0]
        outer_top, outer_bottom, inner_top, inner_bottom = np.split(screen, 4)
        eye = np.array([0., 0., stage.distance])
        view_c, axis_view = R @ centre, R @ frame[:, 2]
        front = np.dot(axis_view, eye-(view_c+axis_view*self.h)) > 0
        outer, inner = (outer_top, inner_top) if front else (outer_bottom, inner_bottom)
        caps = [[], []]
        walls = []
        for k in range(self.SIDES):
            j = (k+1) % self.SIDES
            caps[(k//(self.SIDES//self.sectors)) % 2].append(np.array([outer[k], outer[j], inner[j], inner[k]]))
            normal = -(R @ ((radial[k]+radial[j])*.5))
            mid = view_c-normal*self.bore_radius
            if np.dot(normal, eye-mid) > 0:
                walls.append(np.array([inner_top[k], inner_top[j], inner_bottom[j], inner_bottom[k]]))
        self.cap_a.points = _polys_as_points(caps[0])
        self.cap_b.points = _polys_as_points(caps[1])
        self.inner.points = _polys_as_points(walls)
        self.inner.set_fill(opacity=self.opacity*visibility)
        self.inner_edge.set_points_as_corners([*inner, inner[0]])
        self.inner_edge.set_stroke(opacity=.8*visibility)


def _visible_fragments(a, b, classify):
    """Clip short polyline edges, refining visibility crossings by bisection."""
    t = np.linspace(0., 1., 9)
    samples = a[:, None]+(b-a)[:, None]*t[None, :, None]
    visible = classify(samples.reshape(-1, 3)).reshape(len(a), len(t))
    edge, interval = np.nonzero(visible[:, :-1] | visible[:, 1:])
    lo, hi = t[interval].copy(), t[interval+1].copy()
    origins, spans = a[edge], (b-a)[edge]
    for boundary, needs, find_start in ((lo, ~visible[edge, interval], True),
                                         (hi, ~visible[edge, interval+1], False)):
        ids = np.flatnonzero(needs)
        low, high = lo[ids].copy(), hi[ids].copy()
        for _ in range(10):
            mid = (low+high)*.5
            mask = classify(origins[ids]+spans[ids]*mid[:, None])
            high_first = mask if find_start else ~mask
            high, low = np.where(high_first, mid, high), np.where(high_first, low, mid)
        boundary[ids] = (low+high)*.5
    return origins+spans*lo[:, None], origins+spans*hi[:, None]


class ColliderTube(Tube):
    def __init__(self, *args, detectors, **kwargs):
        super().__init__(*args, **kwargs)
        self.detectors = detectors

    def place(self, stage, R, visibility):
        pts = np.asarray(_value(self.points), dtype=float)
        if self.closed:
            pts = np.vstack([pts, pts[:1]])
        a, b = _visible_fragments(pts[:-1], pts[1:], lambda p: beam_visible(stage, R, p, self.detectors))
        sa, size, _ = stage.project(a, R)
        sb = stage.project(b, R)[0]
        pairs = np.stack([sa, sb], axis=1).reshape(-1, 3)
        path = _segments_as_points(pairs) if len(pairs) else np.empty((0, 3))
        scale = float(size.mean()) if len(size) else stage.zoom
        for line, width in zip(self.lines, self.widths):
            line.points = path.copy()
            line.stroke_width = float(width*scale)
            line.set_stroke(opacity=self.opacity*visibility)
        self.depth_key = 1000.  # Only unobscured fragments remain.


class ColliderBunches(GlowDots):
    def __init__(self, *args, detectors, **kwargs):
        super().__init__(*args, **kwargs)
        self.detectors = detectors

    def place(self, stage, R, visibility):
        original_alpha = self.alpha
        pts = np.asarray(_value(self.points), dtype=float).reshape(-1, 3)
        self.alpha = np.asarray(_value(original_alpha))*beam_visible(stage, R, pts, self.detectors)
        try:
            super().place(stage, R, visibility)
        finally:
            self.alpha = original_alpha
        self.depth_key = 1001.
