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
        ("What is it made of?", "[curious]"),
        ("This is where the evidence changes.", "[pause] [serious]"),
        ("What is the field made of?", "[pause] [curious]"),
    ],
    "02": [
        ("This is PsiField.", "[pause] [warmly]"),
    ],
    "03": [
        ("But these two fields share a secret.", "[short pause]"),
        ("Could there be a field with nothing", "[curious]"),
    ],
    "04": [
        ("But he saw what others had missed.", "[short pause] [awed]"),
    ],
    "05": [
        ("But a ripple in what?", "[pause] [curious]"),
        ("They found nothing.", "[short pause]"),
        ("The field is the thing.", "[emphasized]"),
    ],
    "06": [
        ("Never one and a half.", "[emphasized]"),
    ],
    "07": [
        ("It isn't a bead sitting on the field.", "[short pause]"),
        ("Stripes that only waves can make.", "[awed]"),
    ],
    "08": [
        ("Not nearly the same.", "[short pause]"),
        ("They are separate excitations of the same field.", "[pause] [awed]"),
    ],
    "09": [
        ("Electrons follow a different rule.", "[short pause] [emphasized]"),
        ("When you press on the apple", "[awed]"),
    ],
    "10": [
        ("When the twins meet,", "[short pause]"),
        ("So how many fields does it take", "[pause] [curious]"),
    ],
    "11": [
        ("In our theory, the fields share the same space", "[awed]"),
    ],
    "12": [
        ("Out fly particles that were never hiding inside.", "[awed]"),
    ],
    "13": [
        ("The Higgs field is different.", "[short pause]"),
        ("It doesn't even come close.", "[pause] [amused]"),
    ],
    "14": [
        ("But you don't.", "[short pause]"),
        ("It's activity.", "[short pause] [awed]"),
    ],
    "15": [
        ("What's left?", "[pause] [curious]"),
        ("The fields.", "[pause] [serious]"),
    ],
    "16": [
        ("Could you ever feel that emptiness?", "[curious]"),
        ("Either way, the pull is real.", "[emphasized]"),
    ],
    "17": [
        ("Now, what is the field made of?", "[pause] [curious]"),
        ("We know of no smaller parts.", "[long pause] [serious]"),
        ("And those rules work.", "[short pause] [awed]"),
    ],
    "18": [
        ("Now zoom in.", "[pause] [curious]"),
        ("Could we be that creature?", "[long pause] [curious]"),
    ],
    "19": [
        ("Nobody knows.", "[short pause]"),
        ("But so far, no experiment", "[serious]"),
    ],
    "20": [
        ("The apple is something the fields are doing.", "[pause] [awed]"),
        ("And so are you.", "[short pause] [warmly]"),
        ("Stay curious.", "[short pause] [warmly]"),
    ],
}
