"""A lit, depth-sorted 3D spacecraft throughout the documentary.

The silver fuselage, swept wings, glass canopy and twin engines are real
mesh geometry projected into the existing 2D orbit. Faces share a depth
sort, so the cockpit and engines stay correctly attached as the craft banks.
All geometry remains vector-based for high-resolution renders.
"""

from __future__ import annotations

from collections.abc import Callable

import numpy as np
from manim import ManimColor, VGroup, VMobject

from utils import math_utils as mu


class HeroShip(VGroup):
    """A lit craft, with its projected nose tangent to the orbit."""

    def __init__(self, view, clock: Callable[[], float], size: float = 0.46, *, opacity: float = 1.0, flame: bool = True) -> None:
        self.view, self.clock, self.ship_scale = view, clock, float(size)
        self.pose_opacity = float(opacity)
        self.flame = flame
        self._geometry = []
        self._make_model()
        points, normals, centres, colors, alphas, gloss = [], [], [], [], [], []
        self._faces = []
        self._slices = []
        count = 0
        for polygon, normal, color, alpha, shine in self._geometry:
            points.extend(polygon)
            self._slices.append(slice(count, count + len(polygon)))
            count += len(polygon)
            centres.append(polygon.mean(axis=0))
            normals.append(normal)
            colors.append(ManimColor(color).to_rgb())
            alphas.append(alpha)
            gloss.append(shine)
            self._faces.append(VMobject(stroke_width=0.25, fill_opacity=alpha))
        self._vertices = np.asarray(points)
        self._normals, self._centres = np.asarray(normals), np.asarray(centres)
        self._colors, self._alphas, self._gloss = np.asarray(colors), np.asarray(alphas), np.asarray(gloss)
        super().__init__(*self._faces)
        self.keep_in_frame = True
        self._live_draw_order = True
        self.update_pose()
        self.add_updater(lambda mob, dt: mob.update_pose())

    def _component(self, vertices, faces, color, alpha=1.0, gloss=0.2) -> None:
        vertices = np.asarray(vertices, dtype=float)
        centre = vertices.mean(axis=0)
        for indices in faces:
            polygon = vertices[indices]
            normal = np.cross(polygon[1] - polygon[0], polygon[2] - polygon[0])
            length = np.linalg.norm(normal)
            if length < 1e-10:
                continue
            normal /= length
            if np.dot(normal, polygon.mean(axis=0) - centre) < 0:
                normal = -normal
            self._geometry.append((polygon, normal, color, alpha, gloss))

    def _loft(self, sections, color, *, y=0.0, z=0.0, segments=24, alpha=1.0, gloss=0.2) -> None:
        angles = np.arange(segments) * (2 * np.pi / segments)
        vertices = [[x, y + ry * np.cos(a), z + rz * np.sin(a)]
                    for x, ry, rz in sections for a in angles]
        faces = [[i * segments + j, i * segments + (j + 1) % segments,
                  (i + 1) * segments + (j + 1) % segments, (i + 1) * segments + j]
                 for i in range(len(sections) - 1) for j in range(segments)]
        faces += [list(range(segments)), list(range((len(sections) - 1) * segments, len(vertices)))]
        self._component(vertices, faces, color, alpha, gloss)

    def _plate(self, profile, normal, thickness, color) -> None:
        profile = np.asarray(profile, dtype=float)
        offset = np.asarray(normal) * thickness / 2
        vertices = np.vstack([profile - offset, profile + offset])
        n = len(profile)
        faces = [list(range(n)), list(range(n, 2 * n))]
        faces += [[i, (i + 1) % n, (i + 1) % n + n, i + n] for i in range(n)]
        self._component(vertices, faces, color)

    def _make_model(self) -> None:
        self._loft([(-1.15, .20, .14), (-.85, .32, .21), (-.25, .36, .25),
                    (.25, .30, .23), (.70, .20, .17), (1.15, .09, .09), (1.50, .012, .012)],
                   "#C2D0DF", gloss=.28)
        # Swept wings and the dorsal stabilizer have visible thickness.
        for side in (-1, 1):
            wing = [[-.35, side * .27, -.065], [-.75, side * 1.12, -.065],
                    [-1.12, side * 1.06, -.065], [-1.05, side * .30, -.065]]
            self._plate(wing, (0, 0, 1), .07, "#9AAFC4")
            accent = [[-.83, side * .91, -.018], [-.78, side * 1.10, -.018],
                      [-1.05, side * 1.06, -.018], [-1.03, side * .91, -.018]]
            self._plate(accent, (0, 0, 1), .014, "#29495E")
            self._loft([(-1.59, .15, .15), (-1.43, .20, .20), (-.88, .21, .21), (-.53, .16, .16)],
                       "#667E96", y=side * .67, z=-.08, segments=20, gloss=.25)
            self._loft([(-1.605, .13, .13), (-1.57, .15, .15)], "#19394C",
                       y=side * .67, z=-.08, segments=20)
            self._loft([(-1.62, .095, .095), (-1.606, .095, .095)], "#8FE8FF",
                       y=side * .67, z=-.08, segments=20, gloss=.4)
            if self.flame:
                # Restrained blue exhaust: a soft envelope around a bright core.
                self._loft([(-2.10, .008, .008), (-1.78, .10, .10), (-1.62, .11, .11)], "#3ABFEA",
                           y=side * .67, z=-.08, segments=16, alpha=.19, gloss=.1)
                self._loft([(-1.94, .006, .006), (-1.62, .055, .055)], "#C0F5FF",
                           y=side * .67, z=-.08, segments=16, alpha=.75, gloss=.2)
        self._plate([[-.62, 0, .17], [-1.04, 0, .65], [-1.19, 0, .65], [-1.16, 0, .14]],
                    (0, 1, 0), .055, "#7F99B2")
        # A curved reflective canopy sits partly inside the fuselage.
        canopy = []
        for angle in np.linspace(np.pi - .025, .025, 11):
            canopy.append((.22 + .52 * np.cos(angle), .225 * np.sin(angle), .15 * np.sin(angle)))
        self._loft(canopy, "#136A8A", z=.24, segments=24, gloss=.7)
        # A narrow spine adds panel detail without screen text or decals.
        self._plate([[.73, -.018, .171], [1.12, -.012, .094],
                     [1.12, .012, .094], [.73, .018, .171]], (0, 0, 1), .008, "#36596D")

    def update_pose(self) -> None:
        t = float(self.clock())
        position = self.view.orbit.true(t)
        heading = np.arctan2(position[1], position[0]) + np.pi / 2
        bank = .48 + .065 * np.sin(.8 * t)
        tilt = mu.rotation_x(bank) @ mu.rotation_y(.22)
        correction = np.arctan2(tilt[1, 0], tilt[0, 0])
        rotation = mu.rotation_z(heading - correction) @ tilt
        self.orbit_anchor = np.array(self.view.at(t), dtype=float)
        self.nose_point = np.array([1.5, 0.0, 0.0]) @ rotation.T * self.ship_scale + self.orbit_anchor
        self.nose_point[2] = 0.0
        points = self._vertices @ rotation.T
        points = points * self.ship_scale + self.view.at(t)
        points[:, 2] = 0.0
        normals = self._normals @ rotation.T
        depths = (self._centres @ rotation.T)[:, 2]
        light = mu.unit([-.55, .7, 1.0])
        half = mu.unit(light + np.array([0.0, 0.0, 1.0]))
        diffuse = np.maximum(normals @ light, 0.0)
        specular = np.maximum(normals @ half, 0.0) ** 55
        colors = np.clip(self._colors * (.26 + .72 * diffuse[:, None])
                         + (specular * self._gloss)[:, None], 0.0, 1.0)
        shown = []
        for i in np.argsort(depths):
            if normals[i, 2] <= .001:
                continue
            face = self._faces[i]
            polygon = points[self._slices[i]]
            face.set_points_as_corners(np.vstack([polygon, polygon[0]]))
            color = ManimColor(colors[i])
            face.set_fill(color, opacity=float(self._alphas[i]) * self.pose_opacity)
            face.set_stroke(color, opacity=float(self._alphas[i]) * .7 * self.pose_opacity)
            shown.append(face)
        self.submobjects = shown

    def freeze_pose(self) -> None:
        self.update_pose()
        self.clear_updaters()
        self._live_draw_order = False
