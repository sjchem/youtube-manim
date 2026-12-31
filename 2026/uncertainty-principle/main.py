"""Command-line entry point for 'The Uncertainty Principle'.

Examples:
    python main.py list                 # scene list with timestamps
    python main.py chapters             # YouTube chapter markers
    python main.py preview 11           # fast 480p15 preview of one scene
    python main.py scene 11             # one scene at full quality (1080p30)
    python main.py preview all          # every scene as separate previews
    python main.py preview full         # the whole film at preview quality
    python main.py render               # the whole film at 1080p30
    python main.py check                # model + spoken numbers + narration + timing + layout audits
    python main.py export [--beats]     # narration scripts, ElevenLabs text and cue sheets
    python main.py audio-check          # recorded narration clips vs scene lengths
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
REPO_ROOT = PROJECT_ROOT.parents[1]
for _path in (str(PROJECT_ROOT), str(REPO_ROOT)):
    if _path not in sys.path:
        sys.path.insert(0, _path)

import config as cfg  # noqa: E402

SCENE_MAP: dict[str, tuple[str, str, str]] = {
    "scene_01": ("manim_scenes.scene_01_secret_in_waves", "Scene01SecretInWaves", "Square wave from 1, 2, 3, 5, 12 odd waves; tilted 3D packet profile; electron: where? momentum?; cricket ball; squeeze Δx 1.4 → 0.45 and back, Δk opposite; three suspects + countdown; title"),
    "scene_02": ("manim_scenes.scene_02_world_of_waves", "Scene02WorldOfWaves", "Piano note (262 Hz, sizes 1, ½, 0.3) splits into three waves; frequency, amplitude, phase knobs; recombine; one-place bump?"),
    "scene_03": ("manim_scenes.scene_03_perfect_wave", "Scene03PerfectWave", "Endless wave; λ ruler identical at every peak; pointer hops peak to peak; sharp λ ✓, position ✗"),
    "scene_04": ("manim_scenes.scene_04_matter_waves", "Scene04MatterWaves", "de Broglie 1924; momentum knob 1 → 2 halves λ; λ = h/p, k = 2π/λ, p = ħk; NCERT 100 V → 0.123 nm vs atom rows; flat |ψ|²"),
    "scene_05": ("manim_scenes.scene_05_beats", "Scene05Beats", "Two waves Δk = 1: constructive / destructive, teal envelope, lumps 2π/Δk; guitar beats 6/s → 2/s; Δk 1 → ½: lumps twice as long"),
    "scene_06": ("manim_scenes.scene_06_wave_packet", "Scene06WavePacket", "3D waterfall: 3, 4, 10 equal waves then a bell of 40 behind their sum; repeats leave the view; bars → continuous spectrum; localized position distribution"),
    "scene_07": ("manim_scenes.scene_07_chances", "Scene07Chances", "Not a jelly cloud ✗; |ψ|²; 320 seeded detections build a histogram on |ψ|²; bars relabelled k → p = ħk"),
    "scene_08": ("manim_scenes.scene_08_trade_off", "Scene08TradeOff", "Gaussian squeeze machine: Δx 2, 1, ½ ↔ Δk ¼, ½, 1 (×2, ×4); 2·¼ = 1·½ = ½·1 = ½ boxed; live product readout 0.50"),
    "scene_09": ("manim_scenes.scene_09_sound", "Scene09Sound", "Long 440 Hz note → narrow spike; 0.4 ms click → broad spectrum (FFT of the played sounds); Wi-Fi 20 vs 160 MHz (×8 shorter pulses); time ⇄ frequency, position ⇄ momentum"),
    "scene_10": ("manim_scenes.scene_10_heisenberg", "Scene10Heisenberg", "σ brackets; Δx Δk ≥ ½, p = ħk → Δx Δp ≥ ħ/2 boxed; h/4π; answer; bell 0.50, tent 0.55, two bumps 1.49 over the ½ floor"),
    "scene_11": ("manim_scenes.scene_11_two_views", "Scene11TwoViews", "3D helix ψ = e^{−x²/4σ²}e^{ikx}: side = Re, top = Im; thickness = |ψ|; momentum view; squeeze σ 1.2 → 0.6"),
    "scene_12": ("manim_scenes.scene_12_single_slit", "Scene12SingleSlit", "3D bench with entrance pulses and discrete screen detections; marbles' stripe ✗; 420 hits for a = 5λ then 2λ (first zero 1.22 → 3.46); why-fan sin θ = λ/a; 1961 Jönsson; laser through a gap"),
    "scene_13": ("manim_scenes.scene_13_measurement_myth", "Scene13MeasurementMyth", "Photon kick; spreads exist before measuring; 360 + 360 identical electrons → Δx = 1, Δp = ½ piles; suspects ✗ ~ ✓"),
    "scene_14": ("manim_scenes.scene_14_everyday", "Scene14Everyday", "ħ = 1.055e−34; minimum Δv = ħ/2mΔx; ball 160 g, 1 μm → 3e−28 m/s (10 billion years per atom); electron 0.1 nm → 580,000 m/s (3× Parker); proton → 315 m/s"),
    "scene_15": ("manim_scenes.scene_15_two_realities", "Scene15TwoRealities", "Squeeze pair σ 6 → 1 → 0.4 (the cost of a place); synthesis on two pages; heat → quantum → music, photos, radio; closing line; measurement teaser; subscribe"),
}


def _resolve_scene(value: str) -> tuple[str, str, str] | None:
    if value.isdigit():
        value = f"scene_{int(value):02d}"
    normalized = value if value.startswith("scene_") else f"scene_{value[:2]}"
    for key, details in SCENE_MAP.items():
        if normalized == key or value.startswith(key):
            return details
    return None


def _run_manim(module: str, class_name: str, quality: str, *, preview: bool = False) -> int:
    cmd = [
        sys.executable, "-m", "manim", "--disable_caching", f"-q{quality}",
        "--fps", str(cfg.RENDER["preview_fps"] if preview else cfg.RENDER["fps"]),
        "-r", str(cfg.RENDER["preview_resolution"] if preview else cfg.RENDER["resolution"]),
        f"{module.replace('.', '/')}.py", class_name,
    ]
    print("▶", " ".join(cmd))
    return subprocess.run(cmd, cwd=PROJECT_ROOT, check=False).returncode


def _stamp(seconds: float) -> str:
    minutes, rest = divmod(int(seconds), 60)
    return f"{minutes:02d}:{rest:02d}"


def scene_starts() -> dict[str, float]:
    starts, elapsed = {}, 0.0
    for key, duration in cfg.SCENE_DURATIONS.items():
        starts[key] = elapsed
        elapsed += duration
    return starts


def list_scenes() -> None:
    print(f"\n{cfg.PROJECT_TITLE} — {cfg.PROJECT_PART}")
    print("─" * 118)
    starts = scene_starts()
    for key, (_, class_name, title) in SCENE_MAP.items():
        number = key[-2:]
        print(f"{key:<10} {_stamp(starts[number]):>6}  {class_name:<28} {cfg.SCENE_DURATIONS[number]:>5.0f}s  {title}")
    total = sum(cfg.SCENE_DURATIONS.values())
    print("─" * 118)
    print(f"{'FullVideo':<10} {'':>6}  {'FullVideo':<28} {total:>5.0f}s  ({_stamp(total)})\n")


def list_chapters() -> None:
    starts = scene_starts()
    for first, title in cfg.YOUTUBE_CHAPTERS:
        print(f"{_stamp(starts[first])} {title}")


def run_checks() -> int:
    steps = [
        ["-m", "utils.math_utils"],
        ["-m", "utils.uncertainty_models"],
        ["-m", "utils.uncertainty_data"],
        ["-m", "utils.visual_contract_audit"],
        ["-m", "utils.transform_cleanup_audit"],
        ["-m", "utils.narration_audit"],
        ["-m", "utils.timing_audit"],
        ["-m", "utils.timing_audit", "--fps", "30"],
        ["-m", "utils.timing_audit", "--full"],
        ["-m", "utils.layout_audit", "--motion", "--safe-area"],
    ]
    for step in steps:
        print("▶ python", " ".join(step), flush=True)
        code = subprocess.run([sys.executable, *step], cwd=PROJECT_ROOT, check=False).returncode
        if code:
            return code
    return 0


def main() -> int:
    args = sys.argv[1:]
    command = args[0] if args else "list"
    if command in {"list", "ls"}:
        list_scenes()
        return 0
    if command == "chapters":
        list_chapters()
        return 0
    if command == "check":
        return run_checks()
    if command == "export":
        return subprocess.run([sys.executable, "-m", "utils.narration_export", *args[1:]], cwd=PROJECT_ROOT,
                              check=False).returncode
    if command == "audio-check":
        from utils.voiceover import main as audit_audio

        return audit_audio()
    if command == "render":
        return _run_manim("manim_scenes.full_video", "FullVideo", str(cfg.RENDER["youtube_quality"]))
    if command in {"preview", "scene"}:
        if len(args) < 2:
            print(f"Usage: python main.py {command} <scene number or name | all | full>")
            return 2
        preview = command == "preview"
        quality = str(cfg.RENDER["preview_quality"] if preview else cfg.RENDER["youtube_quality"])
        if args[1] == "all":
            for module, class_name, _ in SCENE_MAP.values():
                result = _run_manim(module, class_name, quality, preview=preview)
                if result:
                    return result
            return 0
        if args[1] == "full":
            return _run_manim("manim_scenes.full_video", "FullVideo", quality, preview=preview)
        scene = _resolve_scene(args[1])
        if scene is None:
            print(f"Unknown scene: {args[1]}")
            list_scenes()
            return 2
        module, class_name, _ = scene
        return _run_manim(module, class_name, quality, preview=preview)
    print(f"Unknown command: {command}")
    print(__doc__)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
