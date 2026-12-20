"""Fast text-overlap and frame-boundary audit without rendering video frames."""

from __future__ import annotations

import argparse
import importlib
from dataclasses import dataclass

import numpy as np
from manim import MathTex, Scene, Text, config as manim_config
from manim.renderer.cairo_renderer import CairoRenderer

import config as cfg
from main import SCENE_MAP
from utils.timing_audit import camera_class_for, normalize


@dataclass(frozen=True)
class TextBox:
    label: str
    left: float
    right: float
    bottom: float
    top: float
    # Identity of the mobject this glyph sits directly inside. Two lines that
    # share one parent were arranged together on purpose, so tight leading
    # between them is a typographic choice rather than a collision.
    parent: int = 0
    # Symbols inside element tiles sit on a designed grid; neighbouring tiles
    # may be closer than the caption breathing room, but must never overlap.
    grid: bool = False
    # id() of the glyph group, so motion sampling can skip text in mid-morph.
    ident: int = 0

    @property
    def area(self) -> float:
        return max(self.right - self.left, 0) * max(self.top - self.bottom, 0)


def _label(mobject) -> str:  # noqa: ANN001
    if isinstance(mobject, Text):
        return mobject.text
    try:
        return mobject.get_tex_string()
    except AttributeError:
        return type(mobject).__name__


def _invisible(mobject) -> bool:  # noqa: ANN001
    """Faded-out glyphs still sit in scene.mobjects; they cannot collide visually."""
    # Text/MathTex containers can have zero opacity while their glyphs are
    # visible. Inspect rendered descendants rather than skipping the container.
    for glyph in mobject.family_members_with_points():
        if float(glyph.get_fill_opacity()) >= 0.05 or (
            float(glyph.get_stroke_opacity()) >= 0.05
            and float(glyph.get_stroke_width()) > 0
        ):
            return False
    return True



def _text_boxes(scene: Scene) -> list[TextBox]:
    boxes: list[TextBox] = []
    seen: set[int] = set()
    for top_level in scene.mobjects:
        if getattr(top_level, "_is_project_background", False):
            continue
        for parent, member in _walk(top_level, id(top_level)):
            if id(member) in seen or not isinstance(member, (Text, MathTex)):
                continue
            if getattr(member, "_is_decorative", False):
                continue
            seen.add(id(member))
            if member.width < 0.02 or member.height < 0.02:
                continue
            if _invisible(member):
                continue
            # Audit the actual camera projection, including fixed HUD text in 3D.
            points = member.get_all_points()
            if not len(points):
                continue
            if hasattr(scene.camera, "reset_rotation_matrix"):
                scene.camera.reset_rotation_matrix()
            projected = scene.camera.transform_points_pre_display(member, points)
            boxes.append(
                TextBox(
                    _label(member),
                    float(projected[:, 0].min()),
                    float(projected[:, 0].max()),
                    float(projected[:, 1].min()),
                    float(projected[:, 1].max()),
                    parent,
                    bool(getattr(member, "_tile_label", False)),
                    id(member),
                )
            )
    return boxes


def _in_flight(animations) -> frozenset[int]:  # noqa: ANN001
    """ids of every mobject being morphed by a Transform (or a TransformMatching*) in this play."""
    from manim import AnimationGroup, ApplyMethod, Transform
    from manim.animation.fading import _Fade
    from manim.animation.transform import _MethodAnimation

    ids: set[int] = set()
    stack = list(animations)
    while stack:
        animation = stack.pop()
        if isinstance(animation, AnimationGroup):
            stack.extend(animation.animations)
        # Only true morphs (Transform, ReplacementTransform, TransformFromCopy, TransformMatching*
        # pieces). Fades and .animate moves stay audited: a ghosted crossfade is a real defect.
        elif isinstance(animation, Transform) and not isinstance(animation, (_Fade, _MethodAnimation, ApplyMethod)):
            for mob in (animation.mobject, getattr(animation, "target_mobject", None)):
                if mob is not None:
                    ids.update(id(m) for m in mob.get_family())
    return frozenset(ids)


def _walk(mobject, parent: int):  # noqa: ANN001, ANN201
    """Yield (immediate parent id, mobject) for a mobject and its descendants."""
    yield parent, mobject
    for child in mobject.submobjects:
        yield from _walk(child, id(mobject))


# Two captions that merely touch read as one crowded block on a phone, so the
# audit enforces a gap as well as an absence of overlap. And for text, any
# visible overlap at all is a defect — a clipped corner is as unreadable as a
# fully covered word, so the ratio limit is deliberately near zero.
BREATHING_ROOM = 0.16
OVERLAP_LIMIT = 0.03


def _overlap_ratio(first: TextBox, second: TextBox) -> float:
    width = min(first.right, second.right) - max(first.left, second.left)
    height = min(first.top, second.top) - max(first.bottom, second.bottom)
    if width <= 0 or height <= 0:
        return 0.0
    return width * height / max(min(first.area, second.area), 1e-9)


def _too_close(first: TextBox, second: TextBox) -> bool:
    """True when two text blocks share a column (or a row) and nearly touch."""
    x_gap = max(first.left, second.left) - min(first.right, second.right)
    y_gap = max(first.bottom, second.bottom) - min(first.top, second.top)
    if x_gap < 0 and 0 <= y_gap < BREATHING_ROOM:
        return True
    return y_gap < 0 and 0 <= x_gap < BREATHING_ROOM


# --safe-area: text inset from the camera edge and clear of the player controls.
SAFE_AREA = False


class LayoutRenderer(CairoRenderer):
    """Advance animations to their final state, auditing each distinct layout."""

    def __init__(self, scene_key: str, camera_class=None, sample_motion=False) -> None:  # noqa: ANN001
        super().__init__(camera_class=camera_class)
        self.scene_key = scene_key
        self.issues: set[str] = set()
        self.sample_motion = sample_motion

    def play(self, scene, *args, **kwargs) -> None:  # noqa: ANN001
        scene.compile_animation_data(*args, **kwargs)
        scene.begin_animations()
        duration = scene.get_run_time(scene.animations)
        frame_step = 1 / self.camera.frame_rate
        self.time += len(np.arange(0, duration, frame_step)) * frame_step
        if self.sample_motion:
            # Advance live stage updaters as well as animations. Inspecting
            # interpolate(alpha) alone leaves rotating models at their old pose,
            # missing labels that collide during a hold or camera turn.
            samples = 8 if duration >= 2.0 else 4
            step = duration / samples
            flying = _in_flight(scene.animations)
            for alpha in np.linspace(1 / samples, 1.0, samples):
                for animation in scene.animations:
                    animation.update_mobjects(step)
                    animation.interpolate(alpha)
                scene.update_mobjects(step)
                # Text inside a Transform is the morph itself while it flies;
                # it is audited where it lands (alpha = 1 and the final state).
                self._audit(scene, skip=flying if alpha < 1.0 else frozenset())
        else:
            for animation in scene.animations:
                animation.update_mobjects(duration)
                animation.interpolate(1.0)
            scene.update_mobjects(duration)
        for animation in scene.animations:
            animation.finish()
            animation.clean_up_from_scene(scene)
        # Final interpolation can change a stage parameter: refresh with dt=0.
        scene.update_mobjects(0)
        self.static_image = None
        self.num_plays += 1
        self._audit(scene)

    def _audit(self, scene: Scene, skip: frozenset[int] = frozenset()) -> None:
        from manim_scenes.common import VecArrow

        # Inspect the camera actually used for rendering, including its guard band.
        frame_width = float(scene.camera.frame_width)
        frame_height = float(scene.camera.frame_height)
        geometry_x = frame_width / 2 - (0.6 if SAFE_AREA else 0.08)
        geometry_y = frame_height / 2 - (0.6 if SAFE_AREA else 0.08)
        seen_geometry: set[int] = set()
        for root in scene.mobjects:
            if getattr(root, "_is_project_background", False):
                continue
            for member in root.get_family():
                if id(member) in seen_geometry:
                    continue
                seen_geometry.add(id(member))
                if not (isinstance(member, VecArrow) or getattr(member, "keep_in_frame", False)):
                    continue
                visible = [part.points for part in member.family_members_with_points() if not _invisible(part)]
                if not visible:
                    continue
                points = np.concatenate(visible)
                if (np.any(np.abs(points[:, 0]) > geometry_x)
                        or np.any(np.abs(points[:, 1]) > geometry_y)):
                    self.issues.add(f"{self.scene_key} play {self.num_plays}: essential 2D {type(member).__name__} clipped by frame")
        for root in scene.mobjects:
            for member in root.get_family():
                if not getattr(member, "_is_scene_heading", False) or member._title_started is None:
                    continue
                age = float(scene.time) - member._title_started
                deadline = cfg.TIMING["title_hold"] + cfg.TIMING["title_fade"]
                if age > deadline + 1 / scene.camera.frame_rate and not _invisible(member):
                    self.issues.add(f"{self.scene_key}: scene title still visible after {age:.1f}s")
        # Text bounds alone miss a gravity arrow cut off below the floor.
        # Stages mark their physical props and live vectors as essential geometry.
        from manim_scenes.stage3d import Stage

        for stage in scene.mobjects:
            if not isinstance(stage, Stage) or stage.presence < 0.05:
                continue
            for item in (*stage.bodies, *stage.overlays):
                if not getattr(item, "keep_in_frame", False) or item.presence < 0.05:
                    continue
                points = item.mob.get_all_points()
                if len(points) and (np.any(np.abs(points[:, 0]) > geometry_x)
                                    or np.any(np.abs(points[:, 1]) > geometry_y)):
                    self.issues.add(f"{self.scene_key} play {self.num_plays}: essential {type(item).__name__} #{stage.bodies.index(item) if item in stage.bodies else 'overlay'} clipped by frame "
                                    f"[x={points[:, 0].min():.2f}..{points[:, 0].max():.2f}, y={points[:, 1].min():.2f}..{points[:, 1].max():.2f}]")
        boxes = [box for box in _text_boxes(scene) if box.ident not in skip]
        frame_left = -frame_width / 2 + (0.9 if SAFE_AREA else 0.08)
        frame_right = frame_width / 2 - (0.9 if SAFE_AREA else 0.08)
        frame_bottom = -frame_height / 2 + (1.1 if SAFE_AREA else 0.08)
        frame_top = frame_height / 2 - (0.65 if SAFE_AREA else 0.08)
        for box in boxes:
            if box.left < frame_left or box.right > frame_right or box.bottom < frame_bottom or box.top > frame_top:
                self.issues.add(f"{self.scene_key} play {self.num_plays}: outside frame: {box.label!r} "
                                f"[x={box.left:.2f}..{box.right:.2f}, y={box.bottom:.2f}..{box.top:.2f}]")

        for index, first in enumerate(boxes):
            for second in boxes[index + 1:]:
                labels = sorted((first.label, second.label))
                if _overlap_ratio(first, second) >= OVERLAP_LIMIT:
                    self.issues.add(
                        f"{self.scene_key} play {self.num_plays}: text overlap: {labels[0]!r} / {labels[1]!r}"
                    )
                elif first.parent != second.parent and not (first.grid and second.grid) and _too_close(first, second):
                    self.issues.add(
                        f"{self.scene_key} play {self.num_plays}: text crowding: {labels[0]!r} / {labels[1]!r}"
                    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenes", nargs="*", help="Scene keys or numbers; default is every scene")
    parser.add_argument("--fps", type=int, default=5)
    parser.add_argument("--motion", action="store_true", help="Inspect 4–8 intermediate states, including live motion and camera turns")
    parser.add_argument("--safe-area", action="store_true", help="Require inset text and room above the player controls")
    args = parser.parse_args()
    global SAFE_AREA
    SAFE_AREA = args.safe_area

    manim_config.frame_rate = args.fps
    manim_config.progress_bar = "none"
    from manim import logger

    logger.setLevel("WARNING")
    import manim_scenes.common as common

    common.CUE_TOLERANCE = float("inf")  # low-fps rounding; timing_audit owns timing
    selected = [normalize(name) for name in args.scenes] if args.scenes else list(SCENE_MAP)

    issues: list[str] = []
    for scene_name in selected:
        module_name, class_name, _ = SCENE_MAP[scene_name]
        module = importlib.import_module(module_name)
        original_end = module.end_scene
        module.end_scene = lambda *unused_args, **unused_kwargs: None
        common.end_scene = module.end_scene
        scene_class = getattr(module, class_name)
        renderer = LayoutRenderer(scene_name, camera_class=camera_class_for(scene_class), sample_motion=args.motion)
        scene = scene_class(renderer=renderer)
        try:
            scene.construct()
        finally:
            module.end_scene = original_end
            common.end_scene = original_end
        issues.extend(sorted(renderer.issues))
        print(f"{scene_name}: {len(renderer.issues)} issue(s)", flush=True)
        for issue in sorted(renderer.issues):
            print(issue, flush=True)

    if issues:
        print("\n".join(issues))
        return 1
    print("Text stays readable and collision-free; titles expire; essential props and vectors stay inside the frame.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
