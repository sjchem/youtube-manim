"""Audit narration pacing at a chosen frame rate without drawing video frames."""

from __future__ import annotations

import argparse
import importlib
from dataclasses import dataclass

import numpy as np
from manim import Camera, ThreeDCamera, ThreeDScene, config as manim_config
from manim.renderer.cairo_renderer import CairoRenderer

import config as cfg
from main import SCENE_MAP


@dataclass
class TimingResult:
    key: str
    elapsed: float
    remaining: float
    rendered: float


class TimingRenderer(CairoRenderer):
    """Advance Manim's clock and mobject state without rasterizing frames."""

    def play(self, scene, *args, **kwargs) -> None:  # noqa: ANN001
        scene.compile_animation_data(*args, **kwargs)
        scene.begin_animations()
        duration = scene.get_run_time(scene.animations)
        frame_step = 1 / self.camera.frame_rate
        self.time += len(np.arange(0, duration, frame_step)) * frame_step
        for animation in scene.animations:
            animation.update_mobjects(duration)
            animation.interpolate(1.0)
            animation.finish()
            animation.clean_up_from_scene(scene)
        scene.update_mobjects(duration)
        self.static_image = None
        self.num_plays += 1


def camera_class_for(scene_class: type) -> type:
    """A 3D chapter still needs a 3D camera when its renderer is injected."""
    return ThreeDCamera if issubclass(scene_class, ThreeDScene) else Camera


def audit_scene(scene_name: str) -> TimingResult:
    module_name, class_name, _ = SCENE_MAP[scene_name]
    module = importlib.import_module(module_name)
    import manim_scenes.common as common

    key = scene_name[-2:]
    captured: dict[str, float] = {}
    scene_started = 0.0
    original_end = common.end_scene

    def capture_end(scene, started_at: float, target_seconds: float, **kwargs) -> None:  # noqa: ANN001
        elapsed = float(scene.time) - started_at
        captured["elapsed"] = elapsed
        captured["remaining"] = target_seconds - elapsed - cfg.TIMING["transition"]
        original_end(scene, started_at, target_seconds, **kwargs)
        captured["rendered"] = float(scene.time) - started_at

    module.end_scene = capture_end
    common.end_scene = capture_end
    scene_class = getattr(module, class_name)
    renderer = TimingRenderer(camera_class=camera_class_for(scene_class))
    scene = scene_class(renderer=renderer)
    scene_started = float(scene.time)
    try:
        scene.construct()
    finally:
        module.end_scene = original_end
        common.end_scene = original_end
    rendered = float(scene.time) - scene_started
    return TimingResult(key, rendered - cfg.TIMING["transition"] - captured["remaining"], captured["remaining"], rendered)


def audit_full_film(first: int = 1, last: int | None = None) -> bool:
    """Construct every public scene in sequence and check each boundary."""
    import manim_scenes.full_video as full

    last = last or len(SCENE_MAP)

    renderer = TimingRenderer(camera_class=camera_class_for(full.FullVideo))
    scene = full.FullVideo(renderer=renderer)
    original = full.CHAPTERS
    selected = tuple(cfg.SCENE_DURATIONS)[first - 1:last]
    selected_plays = original[first - 1:last]
    failures = []
    def measured(key, play):
        def run(current):
            started = float(current.time)
            play(current)
            elapsed = float(current.time) - started
            expected = cfg.SCENE_DURATIONS[key]
            stray = [m for m in current.mobjects if not getattr(m, "_is_project_background", False)]
            ok = abs(elapsed - expected) <= 1 / manim_config.frame_rate + 1e-6 and not stray
            if not ok:
                failures.append(key)
            print(f"FullVideo scene_{key}: {elapsed:.3f}s / {expected:.3f}s; "
                  f"{len(stray)} stray mobject(s) — {'OK' if ok else 'FAIL'}", flush=True)
        return run
    full.CHAPTERS = tuple(measured(key, play) for key, play in zip(selected, selected_plays))
    try:
        scene.construct()
    finally:
        full.CHAPTERS = original
    planned = sum(cfg.SCENE_DURATIONS[key] for key in selected)
    actual = float(scene.time)
    stray = [m for m in scene.mobjects if not getattr(m, "_is_project_background", False)]
    ok = abs(actual - planned) <= len(selected) / manim_config.frame_rate and not stray and not failures
    print(f"FullVideo: {len(selected)} public scenes, {actual:.2f}s rendered vs {planned:.2f}s planned, "
          f"{len(stray)} stray mobject(s) — {'OK' if ok else 'FAIL'}")
    return ok


def normalize(name: str) -> str:
    if name in SCENE_MAP:
        return name
    if name.isdigit():
        candidate = f"scene_{int(name):02d}"
        if candidate in SCENE_MAP:
            return candidate
    for key in SCENE_MAP:
        if name.startswith(key):
            return key
    raise ValueError(f"Unknown scene: {name}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenes", nargs="*", help="Scene keys such as scene_03 or 3")
    parser.add_argument("--fps", type=int, default=15)
    parser.add_argument("--full", action="store_true", help="Also construct FullVideo end to end")
    parser.add_argument("--range", type=int, nargs=2, metavar=("FIRST", "LAST"), help="Construct a contiguous FullVideo block; requires --full")
    args = parser.parse_args()
    if args.range and (not args.full or not 1 <= args.range[0] <= args.range[1] <= len(SCENE_MAP)):
        parser.error("--range requires --full and valid ascending scene numbers")

    manim_config.frame_rate = args.fps
    manim_config.progress_bar = "none"
    from manim import logger

    logger.setLevel("WARNING")
    if args.full:
        return 0 if audit_full_film(*(args.range or (1, len(SCENE_MAP)))) else 1
    selected = args.scenes or list(SCENE_MAP)
    normalized = [normalize(name) for name in selected]

    print(f"Timing-only audit at {args.fps} FPS")
    print("scene     elapsed   pre-fade remainder   status")
    failed = False
    total = 0.0
    for name in normalized:
        result = audit_scene(name)
        total += cfg.SCENE_DURATIONS[result.key]
        if result.remaining < -0.1:
            status = f"OVERRUN {-result.remaining:.2f}s"
            failed = True
        elif abs(result.rendered - cfg.SCENE_DURATIONS[result.key]) > 1 / args.fps + 1e-6:
            status = f"DURATION MISMATCH: {result.rendered:.2f}s"
            failed = True
        elif result.remaining > 4.0:
            status = f"PADDING {result.remaining:.2f}s"
            failed = True
        else:
            status = "OK"
        print(f"scene_{result.key}   {result.elapsed:8.2f}s   {result.remaining:8.2f}s          {status}")
    from manim_scenes.common import SQUEEZED

    if SQUEEZED:
        print("\nMotion squeezed to fit a beat (consider a longer hold):")
        for key, upto, wanted, got in SQUEEZED:
            print(f"  scene_{key} before beat {upto}: {wanted:.2f}s -> {got:.2f}s")
    minutes, seconds = divmod(int(total), 60)
    print(f"\nProgram total (from SCENE_DURATIONS of audited scenes): {total:.0f}s ({minutes}:{seconds:02d})")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
