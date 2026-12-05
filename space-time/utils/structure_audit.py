"""Check editorial preservation, beat offsets, and clean/tagged recording parity."""
from __future__ import annotations

import ast
from pathlib import Path

import config as cfg
from narration import DURATIONS, SCRIPT, SEGMENT_DURATIONS, SEGMENT_OFFSETS, SEGMENT_SCRIPT
from scene_structure import GROUPS, SCENE_MAP, SEGMENTS
from utils.narration_export import tagged_scene_text


def main() -> int:
    coverage = [shot for group in GROUPS.values() for shot in group["segments"]]
    assert coverage == [f"{i:02d}" for i in range(1, len(SEGMENTS) + 1)], "A shot was dropped, repeated or reordered"
    assert coverage == list(SEGMENT_SCRIPT), "narration and structure list different sequences"
    assert len(GROUPS) == len(SCRIPT) == len(SCENE_MAP)
    assert sum(map(len, SCRIPT.values())) == sum(map(len, SEGMENT_SCRIPT.values()))
    keys = list(GROUPS)
    firsts = [first for first, _ in cfg.YOUTUBE_CHAPTERS] + [first for first, _ in cfg.ACTS]
    assert all(first in GROUPS for first in firsts), "a chapter or part starts at an unknown public scene"
    assert [k for k in keys if k in {f for f, _ in cfg.YOUTUBE_CHAPTERS}][0] == keys[0], "the film must open a chapter"
    for group, definition in GROUPS.items():
        expected = [text for shot in definition["segments"] for _, text in SEGMENT_SCRIPT[shot]]
        assert [text for _, text in SCRIPT[group]] == expected, group
        assert abs(DURATIONS[group] - sum(SEGMENT_DURATIONS[s] for s in definition["segments"])) < 1e-6
        tagged_scene_text(group)  # tags must strip back to exactly the spoken words
        for shot in definition["segments"]:
            _, offset, first = SEGMENT_OFFSETS[shot]
            for i, (at, text) in enumerate(SEGMENT_SCRIPT[shot]):
                actual_at, actual_text = SCRIPT[group][first + i]
                assert abs(actual_at - (offset + at)) < 1e-6 and actual_text == text
            module, _, _ = SEGMENTS[shot]
            path = Path(__file__).resolve().parents[1] / (module.replace(".", "/") + ".py")
            ast.parse(path.read_text())
        public = Path(__file__).resolve().parents[1] / (definition["module"].replace(".", "/") + ".py")
        ast.parse(public.read_text())
    # The public edit changes coverage, while retaining the earlier authored
    # source material separately. Check both inventories explicitly.
    project = Path(__file__).resolve().parents[1]
    archived = ast.parse((project / "assets/references/advanced_cut/scene_structure.py").read_text())
    assignment = next(node for node in archived.body if isinstance(node, ast.Assign)
                      and any(isinstance(target, ast.Name) and target.id == "SEGMENTS" for target in node.targets))
    original_segments = ast.literal_eval(assignment.value)
    assert len(original_segments) == 43, "the advanced source inventory changed"
    for module, _, _ in original_segments.values():
        source = project / (module.replace(".", "/") + ".py")
        ast.parse(source.read_text())
    print(f"Structure passed: {len(GROUPS)} public scenes, "
          f"{sum(map(len, SCRIPT.values()))} beats; 43 earlier source sequences retained; "
          "cue offsets and voice tags agree.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
