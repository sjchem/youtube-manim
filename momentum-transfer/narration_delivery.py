"""Sparse ElevenLabs v3/v4 delivery cues, separate from the spoken mathematics.

Each anchor must occur exactly once in its scene. Cues sit at sentence starts
so regenerated scripts keep continuous prose and never split a formula.
Bracketed directions are performance suggestions, not exact timing controls.
See https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices
"""

from __future__ import annotations

# Shared opening delivery keeps the cloned narrator consistent across clips.
OPENING_TAG = "[warm, conversational delivery]"

# Unique text anchors make a script edit fail visibly if a cue needs updating.
DELIVERY_CUES: dict[str, list[tuple[str, str]]] = {
    "01": [
        ("To save money,", "[short pause]"),
        ("Before we look, predict", "[pause] [curious]"),
        ("Sixteen times.", "[pause] [emphasized]"),
        ("Why? What is the liquid", "[curious]"),
        ("The answer is something", "[pause] [warmly]"),
    ],
    "02": [
        ("Welcome to a special", "[warmly]"),
        ("We begin with three pillars", "[short pause]"),
        ("If you haven't already,", "[warmly]"),
    ],
    "03": [
        ("But momentum can also", "[short pause] [curious]"),
        ("Predict: what happens", "[pause] [curious]"),
        ("Nothing pushed the trains", "[pause]"),
        ("That is molecular transport", "[emphasized]"),
    ],
    "04": [
        ("Predict: which reaches", "[pause] [curious]"),
        ("The water, easily.", "[short pause]"),
        ("And here is the key idea", "[pause] [emphasized]"),
    ],
    "05": [
        ("Watch one molecule", "[curious]"),
        ("So forward momentum flows downward", "[emphasized]"),
        ("That explains a strange fact.", "[pause] [curious]"),
    ],
    "06": [
        ("Predict: does the whole film", "[pause] [curious]"),
        ("No. Watch in slow motion.", "[short pause]"),
        ("Soon the flow settles", "[calm]"),
    ],
    "07": [
        ("Measure it, and a simple rule", "[curious]"),
        ("This is Newton's law of viscosity.", "[emphasized]"),
        ("Let's try numbers.", "[short pause]"),
        ("The minus sign says", "[emphasized]"),
    ],
    "08": [
        ("So here is a race.", "[short pause] [curious]"),
        ("Honey, by far.", "[pause] [emphasized]"),
        ("Fluids that follow", "[short pause]"),
    ],
    "09": [
        ("Now the pipe.", "[calm]"),
        ("The molecules are not frozen.", "[short pause]"),
        ("Before we draw the velocity profile", "[pause] [curious]"),
    ],
    "10": [
        ("Here it is in three dimensions.", "[short pause] [curious]"),
        ("How does the average speed", "[curious]"),
        ("The parabola is a balance", "[emphasized]"),
    ],
    "11": [
        ("In eighteen eighty-three,", "[storytelling]"),
        ("Faster still,", "[pause] [excited]"),
        ("Reynolds found that", "[short pause]"),
    ],
    "12": [
        ("Think of a race", "[curious]"),
        ("That's in the laminar range.", "[emphasized]"),
        ("That's in the turbulent range.", "[emphasized]"),
    ],
    "13": [
        ("Predict: with all that mixing,", "[pause] [curious]"),
        ("Flatter.", "[short pause] [emphasized]"),
    ],
    "14": [
        ("Here is a puzzle.", "[curious]"),
        ("Where does it go?", "[pause]"),
        ("And the energy?", "[pause] [curious]"),
        ("The pressure falls because the wall takes momentum.", "[emphasized]"),
    ],
    "15": [
        ("Now we can solve the mystery.", "[excited]"),
        ("Four times two times two:", "[pause] [emphasized]"),
        ("Your turn.", "[pause] [curious]"),
        ("Still laminar,", "[emphasized]"),
    ],
    "16": [
        ("What if the flow is turbulent?", "[curious]"),
        ("But f is not constant.", "[short pause]"),
        ("Let's run water", "[short pause]"),
    ],
    "17": [
        ("Step back.", "[calm]"),
        ("Watch all three spread", "[curious]"),
        ("One pattern connects them:", "[emphasized]"),
    ],
    "18": [
        ("We started with a simple question:", "[warmly]"),
        ("What looked like separate equations", "[emphasized]"),
        ("Now that you understand the theory,", "[warmly]"),
        ("And our story does not end here.", "[pause] [curious]"),
    ],
    "19": [
        ("Stay curious.", "[warmly]"),
    ],
}
