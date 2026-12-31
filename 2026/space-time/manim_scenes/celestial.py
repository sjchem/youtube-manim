"""Texture-lit celestial spheres and depth-sorted trails for the documentary.

The surface sampler uses true sphere normals and the stage's camera rotation;
these are projected globes, rather than flat maps placed over blue circles.
NASA texture provenance is recorded beside the source images.
"""
from functools import lru_cache

import numpy as np
from PIL import Image
from manim import Group, ImageMobject, config as render_config

import config as cfg
from manim_scenes.stage3d import Body, Curve, Stage


@lru_cache(maxsize=2)
def _texture(name):
    with Image.open(cfg.PROJECT_ROOT / "assets" / "textures" / name) as image:
        return np.asarray(image.convert("RGB"), dtype=np.float32) / 255


@lru_cache(maxsize=12)
def _hemisphere(size, distance_ratio=0.):
    p = (np.arange(size) + .5) / size * 2 - 1
    x, y = np.meshgrid(p, -p)
    rr = x*x + y*y
    z = np.sqrt(np.maximum(0, 1-rr))
    normals = np.stack([x, y, z], axis=-1)
    if distance_ratio:
        # Ray/sphere intersection for a sphere at the stage origin. This
        # registers geographic features exactly with perspective-projected
        # city pins and great-circle points, including the near hemisphere.
        distance = float(distance_ratio)
        extent = 1/np.sqrt(1-1/distance**2)
        qx, qy = x*extent, y*extent
        A = qx*qx+qy*qy+distance**2
        discriminant = np.maximum(0, distance**4-A*(distance**2-1))
        t = (distance**2-np.sqrt(discriminant))/A
        normals = np.stack([t*qx, t*qy, distance*(1-t)], axis=-1)
        normals /= np.maximum(np.linalg.norm(normals, axis=-1, keepdims=True), 1e-9)
    alpha = np.clip((1-np.sqrt(rr))*size/2 + .5, 0, 1)
    return normals, alpha


class TexturedGlobe(Body):
    """A lit sphere with an equirectangular albedo map, sampled at output scale.

    ``spin`` is longitude in radians (or a live function). Lighting is fixed
    in the view for these explanatory shots; it is not a seasonal simulation.
    """
    def __init__(self, pos, radius, *, moon=False, sun=False, spin=0., light=(-.65, .65, 1.0),
                 longitude_offset=.75, graticule=False, perspective=False):
        super().__init__()
        self.pos, self.radius, self.spin = pos, radius, spin
        self.longitude_offset, self.graticule = longitude_offset, graticule
        self.perspective = perspective
        self.texture = _texture("moon_nasa_lroc.jpg" if moon else "earth_nasa_blue_marble.jpg")
        self.moon, self.sun = moon, sun
        if sun:
            # Procedural stellar granulation, with no suggestion of solid land.
            yy, xx = np.mgrid[0:512, 0:1024]
            rng = np.random.default_rng(42)
            granules = (.50 + .18*np.sin(xx*.31+np.sin(yy*.19)*3)
                        + .14*np.sin(yy*.43+np.sin(xx*.21)*2)
                        + .12*rng.random(xx.shape))
            self.texture = np.stack([.96+.04*granules, .50+.30*granules,
                                     .16+.22*granules], axis=-1).astype(np.float32)
        self.light = np.asarray(light, dtype=float)
        self.light /= np.linalg.norm(self.light)
        self.image = ImageMobject(np.zeros((8, 8, 4), dtype=np.uint8))
        # ImageMobject is a raster Mobject; Group deliberately supports both
        # raster and vector children inside the stage's current draw tree.
        self.mob = Group(self.image)
        self.keep_in_frame = True
        self._sample_key = None
        self._pixels = None

    def where(self):
        return np.asarray(self.pos() if callable(self.pos) else self.pos, dtype=float)

    def place(self, stage, R, visibility):
        screen, scale, depth = stage.project(self.where()[None, :], R)
        radius = self.radius * scale[0]
        distance_ratio = 0.
        if self.perspective:
            if not np.allclose(self.where(), 0.):
                raise ValueError("Registered perspective globes must be at the stage origin")
            distance_ratio = stage.distance/self.radius
            radius /= np.sqrt(1-1/distance_ratio**2)
        # Match image detail to the final display size, including a 4K render.
        pixels = 64 * int(np.ceil(max(128, 2*radius*render_config.pixel_width/render_config.frame_width)/64))
        pixels = min(1280, pixels)
        spin = float(self.spin() if callable(self.spin) else self.spin)
        key = (pixels, tuple(np.round(R.ravel(), 6)), round(spin, 5), round(distance_ratio, 6))
        if key != self._sample_key:
            normal, alpha = _hemisphere(pixels, distance_ratio)
            world = normal @ R
            u = (-np.arctan2(world[..., 2], world[..., 0]) / (2*np.pi) + self.longitude_offset + spin/(2*np.pi)) % 1
            v = .5 - np.arcsin(np.clip(world[..., 1], -1, 1))/np.pi
            height, width = self.texture.shape[:2]
            tx, ty = u*(width-1), v*(height-1)
            ix, iy = tx.astype(int), ty.astype(int)
            dx, dy = (tx-ix)[..., None], (ty-iy)[..., None]
            a = self.texture[iy, ix]
            b = self.texture[iy, (ix+1) % width]
            c = self.texture[np.minimum(iy+1, height-1), ix]
            d = self.texture[np.minimum(iy+1, height-1), (ix+1) % width]
            albedo = (a*(1-dx)+b*dx)*(1-dy)+(c*(1-dx)+d*dx)*dy
            diffuse = np.maximum(0, normal @ self.light)
            color = albedo*(.10 + .90*diffuse[..., None])
            if self.sun:
                color = albedo*(.48+.52*normal[..., 2, None]**.45)
            elif not self.moon:
                # A restrained blue atmospheric limb follows the sphere normals.
                rim = (1-normal[..., 2])**5 * (.12 + .45*diffuse)
                color += rim[..., None]*np.array([.10, .35, .70])
                ocean = (albedo[..., 2] > albedo[..., 0]*1.3).astype(float)
                half = self.light + np.array([0., 0., 1.]); half /= np.linalg.norm(half)
                specular = np.maximum(0, normal @ half)**42 * ocean * .14
                color += specular[..., None]
            if self.graticule:
                # The geographic convention agrees with pm.sphere_point:
                # x is Greenwich, y is north, and -z is longitude +90 degrees.
                latitude = np.arcsin(np.clip(world[..., 1], -1, 1))
                longitude = np.arctan2(world[..., 2], world[..., 0])
                thickness = 3.0/pixels
                lines = np.maximum(np.clip(1-np.abs(np.sin(latitude*6))/thickness, 0, 1),
                                   np.clip(1-np.abs(np.sin(longitude*6))/thickness, 0, 1))*.22
                color = color*(1-lines[..., None])+np.array([.56,.83,1.])*lines[..., None]
            rgba = np.empty((pixels, pixels, 4), dtype=np.uint8)
            rgba[..., :3] = np.clip(color*255, 0, 255).astype(np.uint8)
            rgba[..., 3] = (alpha*255).astype(np.uint8)
            self._pixels, self._sample_key = rgba, key
        self.image.pixel_array = self._pixels.copy()
        self.image.orig_alpha_pixel_array = self._pixels[..., 3].copy()
        self.image.pixel_array[..., 3] = (self._pixels[..., 3]*visibility).astype(np.uint8)
        # Set the image's four corners directly; never accumulate scaling.
        self.image.points = np.array([[-radius, radius, 0], [radius, radius, 0], [-radius, -radius, 0], [radius, -radius, 0]]) + screen[0]
        self.depth_key = float(depth[0])


def split_trail(stage, points, color, *, width=3., opacity=.8, progress=None, chunks=40):
    """Short projected arcs sort independently around an opaque globe.

    A progress knob reveals points in their original integration order, so
    drawing the trail and moving its projectile use the same physical time.
    """
    points = np.asarray(points, dtype=float)
    cuts = np.linspace(0, len(points)-1, chunks+1).astype(int)
    bodies = []
    for first, last in zip(cuts[:-1], cuts[1:]):
        if last <= first:
            continue
        def section(first=first, last=last):
            if progress is None:
                return points[first:last+1]
            stop = min(last, float(progress())*(len(points)-1))
            if stop <= first:
                return np.empty((0, 3))
            k = int(stop)
            tail = points[k]*(1-(stop-k))+points[min(k+1, len(points)-1)]*(stop-k)
            return np.vstack([points[first:k+1], tail])
        curve = Curve(section, color, width=width, opacity=opacity, glow=False)
        bodies.append(curve)
    stage.add_body(*bodies)
    return bodies


def sample_path(points, fraction):
    index = np.clip(fraction, 0, 1)*(len(points)-1)
    i = min(int(index), len(points)-2)
    return points[i]*(1-(index-i))+points[i+1]*(index-i)


def globe_sprite(centre, radius, *, glow=1.):
    """The same shaded globe for diagrams using ordinary Manim transforms.

    Freeze a sphere projection into an ImageMobject so FadeIn, orbit updaters,
    copies, and tangent-release animations retain their original choreography.
    Turning 3D stages use TexturedGlobe directly instead.
    """
    globe = TexturedGlobe((0., 0., 0.), radius)
    stage = Stage()
    globe.place(stage, stage.rotation(), 1.)
    # The limb shading already provides the atmosphere. Keeping the original
    # sphere radius avoids a translucent halo changing arrows or label anchors.
    result = Group(globe.image).move_to(np.asarray(centre, dtype=float))
    result.keep_in_frame = True
    return result
