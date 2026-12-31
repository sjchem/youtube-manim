"""Rendered 3D props for the cell demonstrations and electrical loads."""

from pathlib import Path

import numpy as np
from manim import Group, ImageMobject, UP
from PIL import Image

from manim_scenes.stage3d import Body

PLATES = Path(__file__).resolve().parents[1] / "assets/images/opening"


def device_plate(name: str, at, height: float, *, powered: bool = False) -> ImageMobject:
    state = "on" if powered else "off"
    return ImageMobject(str(PLATES / f"{name}-{state}.png"), scale_to_resolution=1080).set_height(height).move_to(at)


class CircuitBulb(Body):
    """Anchor a view of the bulb to the wire while the cell moves and turns."""

    def __init__(self, contact, current, height: float = 1.52):
        super().__init__()
        self.contact = contact
        self.current = current
        self.height = height
        self.keep_in_frame = True
        self.dark = device_plate("bulb", contact, 1.0)
        self.lit = device_plate("bulb", contact, 1.0, powered=True)
        self.mob = Group(self.dark, self.lit)
        self._opacities = None

    def place(self, stage, rotation, visibility: float) -> None:
        screen, scale, depth = stage.project(self.contact, rotation)
        self.depth_key = float(depth[0])
        height = self.height * scale[0]
        centre = screen[0] + UP * (0.402 * height)
        for plate in (self.dark, self.lit):
            plate.set_height(height).move_to(centre)
        glow = self.current()
        opacities = (visibility, visibility * glow)
        if opacities != self._opacities:
            self.dark.set_opacity(opacities[0])
            self.lit.set_opacity(opacities[1])
            self._opacities = opacities


class SpinningMotor(ImageMobject):
    """Cycle through 3D views of a turning impeller on a stationary motor."""

    COLUMNS = 4
    ROWS = 3

    def __init__(self, at, height: float):
        with Image.open(PLATES / "motor.png") as atlas:
            width, tile_height = atlas.width // self.COLUMNS, atlas.height // self.ROWS
            self.frames = tuple(
                np.array(atlas.crop((x * width, y * tile_height, (x + 1) * width, (y + 1) * tile_height)))
                for y in range(self.ROWS)
                for x in range(self.COLUMNS)
            )
        super().__init__(self.frames[0].copy(), scale_to_resolution=1080)
        self.set_height(height).move_to(at)
        self.elapsed = 0.0
        self.frame_index = 0

    def start_spin(self) -> None:
        self.add_updater(lambda motor, dt: motor.advance_impeller(dt))

    def advance_impeller(self, dt: float) -> None:
        self.elapsed += dt
        frame = int(18 * self.elapsed) % len(self.frames)
        if frame != self.frame_index:
            self.frame_index = frame
            self.pixel_array = self.frames[frame].copy()
            self.orig_alpha_pixel_array = self.pixel_array[:, :, 3].copy()
