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
        ("Click.", "[short pause]"),
        ("But what?", "[curious]"),
        ("So if the electrons only crawl,", "[pause] [curious]"),
    ],
    "02": [
        ("This is PsiField.", "[pause] [warmly]"),
    ],
    "03": [
        ("A good guess, with one catch.", "[short pause]"),
    ],
    "04": [
        ("He had found the electron,", "[awed]"),
    ],
    "05": [
        ("That sounds like a flood.", "[short pause]"),
        ("A garden snail would win the race easily.", "[amused]"),
    ],
    "06": [
        ("Each marble moves a little", "[emphasized]"),
        ("The bulb lights long before", "[pause] [serious]"),
    ],
    "07": [
        ("And waves packed this tightly", "[pause] [curious]"),
    ],
    "08": [
        ("Now switch on.", "[pause]"),
        ("So the fastest motion in the wire", "[awed]"),
    ],
    "09": [
        ("A transistor uses that control", "[short pause]"),
    ],
    "10": [
        ("But here's a puzzle.", "[pause] [curious]"),
    ],
    "11": [
        ("Go back to the moment the switch closes.", "[pause]"),
        ("It's the real messenger from the switch.", "[emphasized]"),
    ],
    "12": [
        ("And the energy?", "[pause] [curious]"),
        ("It flows outside the wires,", "[awed]"),
        ("That's the answer.", "[long pause] [emphasized]"),
    ],
    "13": [
        ("Watch the blue dots.", "[pause] [serious]"),
        ("This picture follows from Maxwell's equations", "[short pause]"),
    ],
    "14": [
        ("It vanished.", "[awed]"),
        ("Some materials do this at far warmer temperatures.", "[pause]"),
    ],
    "15": [
        ("So what is electricity, at the deepest level we know?", "[pause] [curious]"),
        ("One careful note.", "[pause] [serious]"),
    ],
    "16": [
        ("Three layers, one switch:", "[pause]"),
        ("Electricity is charges and fields working together.", "[long pause] [emphasized]"),
        ("This was PsiField.", "[pause] [warmly]"),
    ],
}
