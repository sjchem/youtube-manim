"""Sparse ElevenLabs v3/v4 delivery cues, separate from the spoken science.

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
        ("Here's a puzzle chemists really faced.", "[curious]"),
        ("But the flame won't cooperate.", "[short pause]"),
        ("How do you measure the heat", "[pause] [curious]"),
        ("Here's the surprise.", "[pause] [emphasized]"),
        ("Welcome to Data Alchemist.", "[pause] [warmly]"),
    ],
    "02": [
        ("Predict. If the products", "[pause] [curious]"),
        ("It rises.", "[short pause] [emphasized]"),
    ],
    "03": [
        ("Chemists meet that combination", "[warmly]"),
        ("So q p equals delta H.", "[emphasized]"),
        ("One warning.", "[pause]"),
    ],
    "04": [
        ("Predict. How much internal energy", "[pause] [curious]"),
        ("Delta U is minus one hundred and five", "[emphasized]"),
    ],
    "05": [
        ("That's calorimetry.", "[emphasized]"),
        ("Predict the energy.", "[pause] [curious]"),
        ("A temperature rise has become", "[warmly]"),
    ],
    "06": [
        ("Which warms more?", "[pause] [curious]"),
        ("The water warms by just one kelvin.", "[emphasized]"),
        ("But one question remains.", "[pause]"),
    ],
    "07": [
        ("This is a bomb calorimeter.", "[curious]"),
        ("Energy isn't lost.", "[pause]"),
        ("So the heat of a reaction always needs", "[emphasized]"),
    ],
    "08": [
        ("Watch the thermometer.", "[curious]"),
        ("Where is the energy going?", "[pause] [curious]"),
        ("That's why a burn from steam", "[emphasized]"),
    ],
    "09": [
        ("This gives us a warning", "[calm]"),
        ("Predict. Which needs more heat", "[pause] [curious]"),
        ("The piston.", "[short pause] [emphasized]"),
    ],
    "10": [
        ("Back to the energy building.", "[warmly]"),
        ("Predict. Which trip changed", "[pause] [curious]"),
        ("Neither.", "[short pause] [emphasized]"),
        ("That's Hess's law.", "[emphasized]"),
    ],
    "11": [
        ("Back to our puzzle:", "[warmly]"),
        ("Predict the missing step.", "[pause] [curious]"),
        ("The missing step is minus", "[emphasized]"),
        ("We found the energy", "[pause] [warmly]"),
    ],
    "12": [
        ("A map is far more useful", "[curious]"),
        ("Burn methane,", "[warmly]"),
        ("Reverse a reaction,", "[emphasized]"),
    ],
    "13": [
        ("That phrase hides a trap.", "[short pause] [curious]"),
        ("Predict. Does pulling them apart", "[pause] [curious]"),
        ("It costs energy.", "[short pause] [emphasized]"),
        ("More comes out than went in.", "[emphasized]"),
    ],
    "14": [
        ("Let's rebuild that from steps.", "[curious]"),
        ("How much does that release?", "[pause] [curious]"),
        ("Mind the sign.", "[pause] [emphasized]"),
    ],
    "15": [
        ("Your turn.", "[warmly]"),
        ("Pause, and try it.", "[pause]"),
        ("Double it:", "[emphasized]"),
    ],
    "16": [
        ("Let's look back over the map", "[reflective]"),
        ("But resist one tempting conclusion:", "[pause] [curious]"),
        ("Something is missing:", "[pause]"),
        ("Thanks for watching Data Alchemist.", "[warmly]"),
    ],
}
