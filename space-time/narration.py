"""Public-audience cut: 24 scenes, six visual beats each, exactly 30 minutes.

public_story.json owns the spoken text and editorial scene windows. Speech is
budgeted at 144 words/minute, with the remaining time distributed as visual
holds. Beat boundaries are rounded to tenths of a second (whole frames at both
15 and 30 fps). No playback speed-up or time scaling is used.
The earlier mathematical script is in assets/references/advanced_cut/.
"""
from pathlib import Path
import json
import re
PACE = 2.4
TRANSITION = 0.6
HOLD_SCALE = 1.0
MIN_HOLD = 0.6
_WORD = re.compile(r"[A-Za-z0-9'’]+")
def words(line):
    return len(_WORD.findall(line))
STORY = json.loads((Path(__file__).parent / 'public_story.json').read_text())
SCRIPT, TITLES, HOLDS, DURATIONS = {}, {}, {}, {}
for scene in STORY:
    key, beats, duration = scene['key'], scene['beats'], float(scene['seconds'])
    spare = duration - TRANSITION - sum(words(b) / PACE for b in beats)
    if spare < len(beats) * MIN_HOLD:
        raise ValueError(f'Scene {key}: insufficient visual breathing room')
    elapsed, output, holds = 0.0, [], []
    for i, text in enumerate(beats):
        start = round(elapsed, 1)
        output.append((start, text))
        elapsed += words(text) / PACE + spare / len(beats)
        stop = round(elapsed, 1) if i + 1 < len(beats) else duration - TRANSITION
        holds.append(round(stop - start - words(text) / PACE, 3))
    SCRIPT[key], TITLES[key], HOLDS[key], DURATIONS[key] = output, scene['title'], holds, duration
# One authored sequence per public scene in this cut. Legacy segments are archived.
SEGMENT_SCRIPT, SEGMENT_TITLES = SCRIPT, TITLES
SEGMENT_HOLDS, SEGMENT_DURATIONS = HOLDS, DURATIONS
SEGMENT_OFFSETS = {key: (key, 0.0, 0) for key in SCRIPT}
