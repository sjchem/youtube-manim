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
        ("Your atoms can't hold them.", "[short pause]"),
        ("And something answered.", "[pause] [awed]"),
        ("So what is it, really?", "[pause] [curious]"),
    ],
    "02": [
        ("This is PsiField.", "[pause] [warmly]"),
    ],
    "03": [
        ("That stubbornness is mass.", "[short pause] [emphasized]"),
        ("So where does its mass come from?", "[pause] [curious]"),
    ],
    "04": [
        ("Nature disagreed.", "[pause] [serious]"),
        ("Change empty space.", "[long pause] [awed]"),
    ],
    "05": [
        ("This one stays up here.", "[pause] [awed]"),
        ("And that turns out to be the whole trick.", "[short pause]"),
    ],
    "06": [
        ("Then a film star comes in.", "[short pause] [amused]"),
        ("It doesn't do that.", "[short pause] [emphasized]"),
    ],
    "07": [
        ("And then there's the top quark.", "[short pause]"),
        ("Why is this field switched on at all?", "[pause] [curious]"),
    ],
    "08": [
        ("It falls, and now it points one way.", "[short pause]"),
        ("So the field rolls off,", "[pause] [awed]"),
    ],
    "09": [
        ("Run time backwards.", "[short pause] [awed]"),
        ("How do you prove a field is there,", "[pause] [curious]"),
    ],
    "10": [
        ("That was the plan.", "[short pause]"),
        ("Then the beams meet.", "[pause] [serious]"),
    ],
    "11": [
        ("And you can't take its picture.", "[short pause]"),
        ("But there's a catch.", "[pause] [curious]"),
    ],
    "12": [
        ("Could it be luck?", "[pause] [curious]"),
        ("He had waited forty-eight years.", "[pause] [serious]"),
    ],
    "13": [
        ("It's a ripple in the one field that's always on.", "[long pause] [awed]"),
        ("And the God particle?", "[pause] [amused]"),
    ],
    "14": [
        ("So where's the rest?", "[pause] [curious]"),
        ("But remember the switch.", "[pause] [serious]"),
    ],
    "15": [
        ("And here's the strangest one.", "[pause] [curious]"),
        ("Don't lose any sleep.", "[short pause] [amused]"),
    ],
    "16": [
        ("And once, deep under a field near Geneva,", "[pause] [awed]"),
        ("Empty space was never empty.", "[long pause] [serious]"),
        ("Stay curious.", "[short pause] [warmly]"),
    ],
}
