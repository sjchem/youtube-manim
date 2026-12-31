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
        ("Now multiply it by", "[short pause] [curious]"),
        ("It turns, exactly a", "[emphasized]"),
        ("So here is our", "[pause]"),
        ("How can multiplication", "[curious]"),
        ("Welcome to Data Alchemist.", "[pause] [warmly]"),
    ],
    "02": [
        ("But x plus three", "[short pause]"),
        ("Now try x squared", "[pause] [curious]"),
        ("They never meet.", "[short pause] [emphasized]"),
        ("So is the number", "[pause] [curious]"),
    ],
    "03": [
        ("But does this new number help?", "[curious]"),
        ("Out comes four.", "[short pause] [emphasized]"),
        ("One quick prediction.", "[pause] [curious]"),
    ],
    "04": [
        ("We're back where we", "[short pause]"),
        ("Your turn.", "[pause] [warmly]"),
        ("Two thousand and twenty-six", "[pause]"),
        ("Now a preview.", "[short pause] [curious]"),
    ],
    "05": [
        ("But where does i", "[curious]"),
        ("Take three plus two", "[short pause]"),
        ("Notice:", "[short pause] [emphasized]"),
    ],
    "06": [
        ("Let's plot four numbers.", "[warmly]"),
        ("The signs of a", "[short pause]"),
        ("One equation between complex", "[emphasized]"),
    ],
    "07": [
        ("Or complete the parallelogram:", "[short pause]"),
        ("Subtraction runs backward.", "[pause]"),
        ("Multiplication will be very", "[pause] [curious]"),
    ],
    "08": [
        ("Before calculating,", "[pause] [curious]"),
        ("Here is the only", "[emphasized]"),
        ("Why did it turn?", "[curious]"),
    ],
    "09": [
        ("In the plane, the", "[short pause]"),
        ("Multiply them, and something", "[pause] [curious]"),
        ("A real number.", "[emphasized]"),
    ],
    "10": [
        ("Predict the undo.", "[pause] [curious]"),
        ("Check it.", "[short pause]"),
        ("Remember the action:", "[emphasized]"),
    ],
    "11": [
        ("First, the distance.", "[short pause]"),
        ("And here's a trap.", "[pause]"),
        ("Neither.", "[short pause] [emphasized]"),
    ],
    "12": [
        ("Now a trap.", "[pause] [curious]"),
        ("But look at the point.", "[emphasized]"),
        ("And zero?", "[curious]"),
    ],
    "13": [
        ("Now the heart of", "[pause] [emphasized]"),
        ("Try it with two", "[short pause]"),
        ("Now we can see", "[pause]"),
        ("The impossible rule is", "[short pause] [warmly]"),
    ],
    "14": [
        ("What about other multipliers?", "[curious]"),
        ("Now a true complex", "[pause]"),
        ("It was turned.", "[emphasized]"),
    ],
    "15": [
        ("Turn both, and the", "[short pause]"),
        ("So here is the", "[pause] [emphasized]"),
        ("Complex multiplication is geometry", "[short pause] [warmly]"),
    ],
    "16": [
        ("How would you reach", "[curious]"),
        ("There is another route.", "[short pause]"),
        ("Now the formula", "[short pause]"),
    ],
    "17": [
        ("Before it moves,", "[pause] [curious]"),
        ("Straight up,", "[emphasized]"),
        ("Lengths multiply.", "[short pause] [emphasized]"),
    ],
    "18": [
        ("Can you predict", "[curious]"),
        ("What if the multiplier", "[short pause]"),
        ("Your turn.", "[pause] [warmly]"),
        ("We point right again.", "[emphasized]"),
    ],
    "19": [
        ("Here's the idea.", "[short pause]"),
        ("Which path hugs", "[pause] [curious]"),
        ("That's Euler's formula:", "[emphasized]"),
    ],
    "20": [
        ("Predict where half", "[pause] [curious]"),
        ("Exactly: minus one,", "[emphasized]"),
        ("Watch the addition happen.", "[short pause]"),
    ],
    "21": [
        ("In electrical engineering,", "[short pause]"),
        ("Quantum physics also", "[short pause]"),
        ("And in computer graphics,", "[short pause]"),
    ],
    "22": [
        ("Let's put it all", "[warmly]"),
        ("So, what does it", "[pause] [curious]"),
        ("It means:", "[short pause] [emphasized]"),
        ("We introduced imaginary numbers", "[pause] [warmly]"),
    ],
    "23": [
        ("Stay curious, and keep", "[warmly]"),
    ],
}
