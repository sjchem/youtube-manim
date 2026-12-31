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
        ("Feel the barrel.", "[short pause] [curious]"),
        ("And here's a stranger one.", "[pause] [curious]"),
        ("So where does the energy go,", "[emphasized]"),
        ("Welcome to Data Alchemist.", "[pause] [warmly]"),
    ],
    "02": [
        ("That gas is our system.", "[emphasized]"),
        ("Draw the line,", "[pause] [warmly]"),
    ],
    "03": [
        ("Careful, though.", "[pause] [curious]"),
        ("No. Heat can't get through,", "[emphasized]"),
    ],
    "04": [
        ("Inside, nothing is still.", "[curious]"),
        ("All of this microscopic energy,", "[emphasized]"),
    ],
    "05": [
        ("Which one holds more internal energy?", "[pause] [curious]"),
        ("The tank.", "[short pause] [emphasized]"),
        ("So think of U as the balance", "[warmly]"),
    ],
    "06": [
        ("That transfer is called heat,", "[emphasized]"),
        ("But here's the key idea.", "[pause] [emphasized]"),
        ("It's like a bank.", "[warmly]"),
    ],
    "07": [
        ("But this piston is moving inward.", "[pause] [curious]"),
        ("Faster.", "[emphasized]"),
        ("No energy entered as heat.", "[pause] [emphasized]"),
    ],
    "08": [
        ("Now we can write the rule", "[calm]"),
        ("Try it.", "[pause] [curious]"),
        ("One hundred in, forty out,", "[emphasized]"),
        ("This is the first law of thermodynamics:", "[pause] [emphasized]"),
    ],
    "09": [
        ("Two hikers start", "[warmly]"),
        ("Internal energy behaves like height.", "[emphasized]"),
        ("Different heat. Different work.", "[pause] [emphasized]"),
    ],
    "10": [
        ("Let's make work concrete.", "[calm]"),
        ("Notice which pressure appears.", "[pause] [emphasized]"),
        ("An example.", "[short pause]"),
    ],
    "11": [
        ("Here's a better question.", "[curious]"),
        ("Predict: will the gas deliver", "[pause] [curious]"),
        ("More. Two steps give", "[emphasized]"),
        ("Slow isn't enough, though.", "[pause]"),
    ],
    "12": [
        ("Something seems odd.", "[curious]"),
        ("From the reservoir.", "[pause] [emphasized]"),
        ("Now take the reservoir away,", "[short pause]"),
    ],
    "13": [
        ("Now the strangest experiment.", "[curious]"),
        ("Remove the partition.", "[short pause]"),
        ("It didn't.", "[pause] [emphasized]"),
        ("That's our answer.", "[pause] [emphasized]"),
    ],
    "14": [
        ("Your turn.", "[warmly]"),
        ("Pause, and try it.", "[pause]"),
        ("Now, what about a machine", "[pause] [curious]"),
        ("A machine that delivers work forever,", "[emphasized]"),
    ],
    "15": [
        ("But the first law can't tell us everything.", "[reflective]"),
        ("To explain direction,", "[pause]"),
        ("The warm pump,", "[emphasized]"),
        ("Next time:", "[pause] [curious]"),
        ("Thanks for watching Data Alchemist.", "[warmly]"),
    ],
}
