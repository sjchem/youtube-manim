"""Lit metal surfaces coloured by a one-dimensional temperature field."""

from collections.abc import Callable

import numpy as np
from manim import ManimColor, VMobject

from manim_scenes.stage3d import Body, _LIGHT


class ThermalMesh(Body):
    """Project a closed strip of metal with one temperature sample per face."""

    keep_in_frame = True

    def __init__(self, faces, samples, heat: Callable, cold: str, hot: str) -> None:
        super().__init__()
        self.vertices = np.asarray(faces, dtype=float)
        self.samples, self.sample_index = np.unique(samples, return_inverse=True)
        self.heat = heat
        self.cold, self.hot = (np.asarray(ManimColor(color).to_rgb()) for color in (cold, hot))
        normals = np.cross(self.vertices[:, 1] - self.vertices[:, 0], self.vertices[:, 2] - self.vertices[:, 0])
        self.normals = normals / np.linalg.norm(normals, axis=1, keepdims=True)
        self.faces = [VMobject(stroke_width=0.65) for _ in faces]
        self.pose = self.paint = None

    def place(self, stage, rotation, visibility: float) -> None:
        pose = (*rotation.ravel(), *stage.center_point(), stage.zoom, stage.distance)
        if self.pose != pose:
            self.pose = pose
            points, _, depths = stage.project(self.vertices.reshape(-1, 3), rotation)
            view_centres = self.vertices.mean(axis=1) @ rotation.T
            normals = self.normals @ rotation.T
            to_eye = np.array([0, 0, stage.distance]) - view_centres
            visible = np.flatnonzero(np.einsum('ij,ij->i', normals, to_eye) > 0)
            self.order = visible[np.argsort(depths.reshape(self.vertices.shape[:2]).mean(axis=1)[visible])]
            self.light = 0.46 + 0.54 * np.clip(normals @ _LIGHT, 0, 1)
            for i in self.order:
                corners = points.reshape(self.vertices.shape)[i]
                self.faces[i].set_points_as_corners(np.vstack([corners, corners[0]]))
            self.mob.submobjects = [self.faces[i] for i in self.order]
            self.paint = None
        heat = np.clip(self.heat(self.samples), 0, 1)
        paint = (visibility, *heat)
        if self.paint != paint:
            self.paint = paint
            surface_heat = heat[self.sample_index, None]
            colors = (self.cold + surface_heat * (self.hot - self.cold)) * self.light[:, None]
            for i in self.order:
                color = ManimColor(colors[i])
                self.faces[i].set_fill(color, opacity=visibility)
                self.faces[i].set_stroke(color, opacity=visibility)


def metal_bar(heat: Callable, cold: str, hot: str) -> ThermalMesh:
    """A beveled rectangular bar with a continuous colour gradient along x."""
    profile = np.array([[-.44, .54], [-.55, .4], [-.55, -.4], [-.44, -.54],
                        [.44, -.54], [.55, -.4], [.55, .4], [.44, .54]])
    xs = np.linspace(-5.3, 5.3, 57)
    sections = [np.column_stack([np.full(len(profile), x), profile]) for x in xs]
    faces, samples = [], []
    for i, (left, right) in enumerate(zip(sections, sections[1:])):
        for a in range(len(profile)):
            b = (a + 1) % len(profile)
            faces.append([left[a], left[b], right[b], right[a]])
            samples.append((i + 0.5) / (len(xs) - 1))
    # Triangulate the two end caps as quads with a repeated final vertex.
    for section, sample in ((sections[0][::-1], 0), (sections[-1], 1)):
        for j in range(1, len(profile) - 1):
            faces.append([section[0], section[j], section[j + 1], section[j + 1]])
            samples.append(sample)
    return ThermalMesh(faces, samples, heat, cold, hot)


def metal_ring(radius: float, segments: int, heat: Callable, cold: str, hot: str) -> ThermalMesh:
    """An annulus with beveled rims and true inner and outer walls."""
    profile = [(radius - .21, .19), (radius + .21, .19), (radius + .30, .11),
               (radius + .30, -.15), (radius + .22, -.22), (radius - .22, -.22),
               (radius - .30, -.15), (radius - .30, .11)]
    faces, samples = [], []
    angles = np.linspace(0, 2 * np.pi, segments + 1)
    for start, end in zip(angles, angles[1:]):
        for (r0, z0), (r1, z1) in zip(profile, profile[1:] + profile[:1]):
            faces.append([[r0 * np.cos(start), r0 * np.sin(start), z0],
                          [r1 * np.cos(start), r1 * np.sin(start), z1],
                          [r1 * np.cos(end), r1 * np.sin(end), z1],
                          [r0 * np.cos(end), r0 * np.sin(end), z0]])
            samples.append((start + end) / 2)
    return ThermalMesh(faces, samples, heat, cold, hot)
