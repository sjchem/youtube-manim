"""Sparse ElevenLabs v3/v4 delivery cues, separate from the spoken science.

Each anchor must occur exactly once in its scene. Cues sit at sentence starts
so regenerated scripts keep continuous prose and never split a formula.
Bracketed directions are performance suggestions, not exact timing controls.
See https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices
"""

from __future__ import annotations

# Shared opening delivery keeps the cloned narrator consistent across clips.
OPENING_TAG = "[warm, curious, cinematic delivery]"

# Unique text anchors make a script edit fail visibly if a cue needs updating.
DELIVERY_CUES: dict[str, list[tuple[str, str]]] = {
    "01": [
        ("But its camera sees a thin line of light", "[pause] [curious]"),
        ("So let's go closer.", "[short pause] [intimate]"),
        ("It's already gone.", "[long pause] [awed]"),
        ("Why didn't it have to wait?", "[pause] [curious]"),
    ],
    "02": [
        ("This is PsiField.", "[pause] [warmly]"),
    ],
    "03": [
        ("Except out.", "[short pause] [emphasized]"),
        ("So who pays?", "[pause] [curious]"),
    ],
    "04": [
        ("And it got weaker.", "[short pause] [curious]"),
        ("He died at thirty-six.", "[pause] [serious]"),
    ],
    "05": [
        ("About half a year.", "[long pause] [emphasized]"),
        ("Light was about to break all three.", "[pause]"),
    ],
    "06": [
        ("What would you expect?", "[short pause] [curious]"),
        ("But they weren't any faster.", "[pause] [emphasized]"),
    ],
    "07": [
        ("And there they go.", "[pause] [awed]"),
        ("Then there's a sharp border.", "[short pause]"),
    ],
    "08": [
        ("And the wait?", "[pause] [curious]"),
        ("A day.", "[short pause]"),
        ("That's more than a million billion times too early.", "[long pause] [awed]"),
    ],
    "09": [
        ("What if light doesn't pour in", "[pause] [curious]"),
        ("It was simple, and almost nobody believed it.", "[pause]"),
    ],
    "10": [
        ("And he expected Einstein to be wrong.", "[pause] [emphasized]"),
        ("He called it a machine shop in a vacuum.", "[short pause] [amused]"),
    ],
    "11": [
        ("A straight line.", "[long pause] [awed]"),
        ("And he still didn't believe the reason.", "[pause] [serious]"),
    ],
    "12": [
        ("Why didn't it have to wait?", "[pause] [curious]"),
        ("And that's the answer.", "[pause] [emphasized]"),
        ("And one hit is enough.", "[short pause]"),
    ],
    "13": [
        ("Not everyone was so honest with himself.", "[pause] [serious]"),
        ("Nature told him no.", "[short pause]"),
    ],
    "14": [
        ("Careful.", "[short pause] [amused]"),
        ("A photon doesn't split.", "[pause] [emphasized]"),
    ],
    "15": [
        ("And the Moon?", "[pause] [curious]"),
        ("But the case isn't closed.", "[pause] [serious]"),
    ],
    "16": [
        ("One last clock.", "[pause]"),
        ("Now picture it once more.", "[long pause] [intimate]"),
        ("It never left too early.", "[long pause] [warmly]"),
        ("Stay curious.", "[short pause] [warmly]"),
    ],
}
