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
        ("Watch a glass fall.", "[curious]"),
        ("You know instantly that something is wrong.", "[short pause]"),
        ("So why does nature only run one way?", "[pause] [curious]"),
        ("Welcome to Data Alchemist.", "[pause] [warmly]"),
    ],
    "02": [
        ("Predict. An ice cube sits in a warm room.", "[pause] [curious]"),
        ("Of course it melts.", "[short pause] [emphasized]"),
        ("So lower energy can't be the whole story.", "[pause]"),
    ],
    "03": [
        ("Predict. Which split has the most arrangements?", "[pause] [curious]"),
        ("The even split wins.", "[emphasized]"),
        ("No molecule prefers the middle.", "[pause]"),
    ],
    "04": [
        ("And all hundred on the left?", "[pause] [curious]"),
        ("It's practically certain.", "[emphasized]"),
    ],
    "05": [
        ("Now lift the partition.", "[pause]"),
        ("Here's something strange.", "[pause] [curious]"),
        ("That's the statistical heart of entropy.", "[emphasized]"),
    ],
    "06": [
        ("Ludwig Boltzmann linked them in one line.", "[warmly]"),
        ("Bigger omega, bigger entropy.", "[emphasized]"),
    ],
    "07": [
        ("Why a logarithm?", "[curious]"),
        ("Counts multiply.", "[emphasized]"),
        ("Now watch entropy grow", "[warmly]"),
    ],
    "08": [
        ("Predict. Water freezing in a freezer", "[pause] [curious]"),
        ("The total still rises.", "[emphasized]"),
    ],
    "09": [
        ("Predict the total.", "[pause] [curious]"),
        ("Forbidden.", "[emphasized]"),
        ("Energy says how much moves.", "[pause]"),
    ],
    "10": [
        ("Cool it.", "[short pause]"),
        ("That's the third law:", "[emphasized]"),
        ("Zero entropy doesn't mean frozen still.", "[pause] [curious]"),
    ],
    "11": [
        ("Sometimes they agree.", "[curious]"),
        ("The bar flips and stretches.", "[pause] [emphasized]"),
        ("The best part:", "[warmly]"),
    ],
    "12": [
        ("Predict. At minus ten degrees Celsius", "[pause] [curious]"),
        ("Now warm the room", "[emphasized]"),
        ("So that's why ice melts in a warm room.", "[pause] [warmly]"),
    ],
    "13": [
        ("Your turn.", "[warmly]"),
        ("Pause, and try it.", "[pause]"),
        ("T equals delta H over delta S:", "[emphasized]"),
    ],
    "14": [
        ("That's equilibrium.", "[emphasized]"),
        ("Try numbers.", "[curious]"),
        ("And equilibrium isn't stillness.", "[pause]"),
    ],
    "15": [
        ("So why doesn't a diamond ring crumble", "[pause] [curious]"),
        ("Spontaneous doesn't mean fast.", "[emphasized]"),
    ],
    "16": [
        ("Let's gather the whole story.", "[reflective]"),
        ("Now look again.", "[pause]"),
        ("That is the arrow of time.", "[emphasized]"),
        ("Thanks for watching Data Alchemist.", "[warmly]"),
    ],
}
