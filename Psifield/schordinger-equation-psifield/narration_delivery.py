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
        ("So the Sun should go out.", "[pause] [serious]"),
        ("But it shines.", "[long pause] [awed]"),
        ("He just didn't know what was waving.", "[short pause] [curious]"),
    ],
    "02": [
        ("This is PsiField.", "[pause] [warmly]"),
        ("What is actually waving?", "[short pause] [curious]"),
    ],
    "03": [
        ("But surely a few of them are much faster?", "[pause] [curious]"),
        ("He told them to go and find a hotter place.", "[short pause] [amused]"),
    ],
    "04": [
        ("And it can't be right.", "[short pause] [emphasized]"),
        ("Every atom in your body, gone before you could blink.", "[pause] [serious]"),
        ("Suddenly, an atom has rules.", "[pause] [awed]"),
    ],
    "05": [
        ("Nobody did.", "[short pause]"),
        ("That Christmas, he went up into the Swiss Alps", "[pause] [intimate]"),
    ],
    "06": [
        ("Here it is.", "[pause]"),
        ("But look at the very first letter.", "[pause] [curious]"),
    ],
    "07": [
        ("Now watch closely.", "[pause] [intimate]"),
        ("Where did the electron go?", "[short pause] [curious]"),
        ("Sideways.", "[pause] [emphasized]"),
        ("It was turning, like a skipping rope.", "[short pause] [awed]"),
    ],
    "08": [
        ("Then which number makes a quarter turn?", "[pause] [curious]"),
        ("The i was still in it.", "[short pause] [amused]"),
    ],
    "09": [
        ("And that's why you're still here.", "[short pause] [warmly]"),
        ("But it was a wave of what?", "[long pause] [curious]"),
    ],
    "10": [
        ("And it doesn't stop.", "[short pause] [curious]"),
        ("Always.", "[pause] [emphasized]"),
        ("How can both be true?", "[pause] [curious]"),
    ],
    "11": [
        ("Stripes.", "[long pause] [awed]"),
        ("But it knows something.", "[pause] [intimate]"),
    ],
    "12": [
        ("The chance comes from taking the wave's size and squaring it.", "[short pause] [emphasized]"),
        ("And that's the answer.", "[long pause]"),
        ("It's possibility.", "[long pause] [awed]"),
    ],
    "13": [
        ("And then.", "[pause] [curious]"),
        ("Through.", "[long pause] [awed]"),
    ],
    "14": [
        ("That sounds hopeless.", "[short pause] [serious]"),
        ("And the Sun shines.", "[long pause] [awed]"),
        ("And he said that since yesterday, he'd known why.", "[pause] [warmly]"),
    ],
    "15": [
        ("The equation doesn't say.", "[pause] [serious]"),
        ("We just can't agree on what it's telling us.", "[pause] [curious]"),
    ],
    "16": [
        ("And this time, the possible happens.", "[long pause] [awed]"),
        ("It's warm.", "[pause] [intimate]"),
        ("Stay curious.", "[short pause] [warmly]"),
    ],
}
