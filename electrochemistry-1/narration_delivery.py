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
        ("Here's the strange part.", "[pause] [curious]"),
        ("But nothing lights up.", "[short pause]"),
        ("Suddenly, the bulb glows.", "[emphasized]"),
        ("So how can a chemical reaction power a circuit?", "[pause] [curious]"),
        ("Welcome to Data Alchemist.", "[warmly]"),
    ],
    "02": [
        ("Predict: what charge is left behind?", "[pause] [curious]"),
        ("Plus two.", "[emphasized]"),
        ("Oxidation and reduction always happen together.", "[emphasized]"),
        ("A handy memory: oil rig.", "[warmly]"),
    ],
    "03": [
        ("Watch the zinc.", "[curious]"),
        ("Zoom in to the atoms.", "[short pause]"),
        ("Once the zinc touches the solution, it runs by itself.", "[emphasized]"),
    ],
    "04": [
        ("So where does the energy go?", "[curious]"),
        ("The solution warms.", "[emphasized]"),
        ("So here's the big idea.", "[pause] [excited]"),
    ],
    "05": [
        ("Let's build it, one piece at a time.", "[warmly]"),
        ("Predict. When we close the switch", "[pause] [curious]"),
        ("From zinc to copper.", "[emphasized]"),
    ],
    "06": [
        ("Only the path of the electrons has changed.", "[emphasized]"),
        ("That's the principle behind every galvanic cell.", "[pause]"),
    ],
    "07": [
        ("Zoom into the zinc electrode.", "[curious]"),
        ("Predict: if the zinc loses a tenth of a mole", "[pause] [curious]"),
        ("Not quite.", "[emphasized]"),
        ("It is the reaction.", "[emphasized]"),
    ],
    "08": [
        ("But there's a hidden problem.", "[curious]"),
        ("Predict. What does that growing imbalance do", "[pause] [curious]"),
        ("It pushes back.", "[emphasized]"),
        ("It's stuck.", "[short pause]"),
    ],
    "09": [
        ("Watch the ions.", "[curious]"),
        ("Not a single electron crosses it.", "[emphasized]"),
        ("Cut either path, and the current stops.", "[pause]"),
    ],
    "10": [
        ("One more trap.", "[pause] [curious]"),
        ("Opposite to the electrons.", "[emphasized]"),
    ],
    "11": [
        ("But why do they leave the zinc at all?", "[curious]"),
        ("The gap is the cell potential.", "[emphasized]"),
        ("Stack cells, and their voltages add.", "[warmly]"),
    ],
    "12": [
        ("How much electrical work can the cell deliver?", "[warmly]"),
        ("That's the rule.", "[emphasized]"),
        ("And there's our answer.", "[pause] [emphasized]"),
    ],
    "13": [
        ("Can electricity drive chemistry instead?", "[curious]"),
        ("Predict: what's the smallest voltage that can win?", "[pause] [curious]"),
        ("In this ideal cell, the supply must exceed", "[emphasized]"),
    ],
    "14": [
        ("This one idea runs whole industries.", "[warmly]"),
        ("Predict which tube fills faster.", "[pause] [curious]"),
        ("The hydrogen tube, twice as fast:", "[emphasized]"),
    ],
    "15": [
        ("Make your guess.", "[pause] [curious]"),
        ("So the signs flip.", "[emphasized]"),
        ("Your phone proves it.", "[warmly]"),
    ],
    "16": [
        ("Your turn.", "[warmly]"),
        ("Pause, and try it.", "[pause]"),
        ("Magnesium is on the left, so it's the anode.", "[emphasized]"),
    ],
    "17": [
        ("Let's put the whole story together.", "[reflective]"),
        ("The difference is the path.", "[emphasized]"),
        ("But one mystery remains.", "[pause] [curious]"),
        ("Thanks for watching Data Alchemist.", "[warmly]"),
    ],
}
