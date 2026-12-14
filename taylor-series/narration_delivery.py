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
        ("Suddenly, every sensor", "[short pause] [tense]"),
        ("So here is our", "[pause]"),
        ("How much of the future", "[curious]"),
        ("Welcome to Data Alchemist.", "[pause] [warmly]"),
    ],
    "02": [
        ("Freeze the ship", "[calm]"),
        ("That familiar equation", "[short pause] [curious]"),
    ],
    "03": [
        ("Before it moves, guess", "[pause] [curious]"),
        ("Position only:", "[short pause]"),
        ("With jerk, just four", "[emphasized]"),
        ("But two questions remain.", "[pause] [curious]"),
    ],
    "04": [
        ("Knob one:", "[short pause]"),
        ("Knob two:", "[short pause]"),
        ("That's the tangent line.", "[emphasized]"),
    ],
    "05": [
        ("How much x squared", "[pause] [curious]"),
        ("We need only one half", "[emphasized]"),
        ("Three times two times one", "[short pause]"),
    ],
    "06": [
        ("Nobody needs to memorize", "[warmly]"),
        ("Your turn.", "[pause] [warmly]"),
        ("It's one over twenty-four,", "[short pause]"),
        ("But why factorials?", "[pause] [curious]"),
    ],
    "07": [
        ("Predict: what shape", "[pause] [curious]"),
        ("The one half is a triangle.", "[emphasized]"),
    ],
    "08": [
        ("Why exactly half?", "[curious]"),
        ("A numerical experiment:", "[short pause]"),
        ("That two is two factorial.", "[emphasized]"),
    ],
    "09": [
        ("Watch the cube come apart.", "[pause] [awed]"),
        ("The factorial is not just algebra.", "[pause] [emphasized]"),
    ],
    "10": [
        ("Call that anchor point a.", "[short pause]"),
        ("The language is universal.", "[warmly]"),
    ],
    "11": [
        ("Predict: these nonconstant polynomials", "[pause] [curious]"),
        ("Watch. Adding terms", "[awed]"),
        ("And remember the spaceship?", "[pause] [warmly]"),
        ("The orbit was a Taylor series", "[emphasized]"),
    ],
    "12": [
        ("Watch the digits lock in,", "[short pause]"),
        ("Four terms give seven", "[emphasized]"),
        ("And the idea is older", "[pause] [warmly]"),
    ],
    "13": [
        ("Outside, they fly away", "[short pause]"),
        ("But look at the curve at one.", "[pause] [curious]"),
    ],
    "14": [
        ("But off the line,", "[pause] [awed]"),
        ("So here is our answer.", "[pause]"),
        ("For this curve,", "[emphasized]"),
    ],
    "15": [
        ("Your turn.", "[warmly]"),
        ("Think about distances", "[short pause]"),
        ("The towers are at i", "[pause]"),
    ],
    "16": [
        ("One last warning.", "[serious]"),
        ("Yet the function is positive", "[pause]"),
        ("This one is smooth, but not analytic.", "[emphasized]"),
    ],
    "17": [
        ("Now, two real payoffs.", "[warmly]"),
        ("Predict: does the average", "[pause] [curious]"),
        ("It doesn't.", "[short pause] [emphasized]"),
    ],
    "18": [
        ("A real bond is lopsided.", "[curious]"),
        ("Hotter still,", "[short pause]"),
        ("A term we might throw away", "[pause] [emphasized]"),
    ],
    "19": [
        ("Second payoff:", "[warmly]"),
        ("That's gradient descent.", "[emphasized]"),
    ],
    "20": [
        ("That is Newton's method.", "[emphasized]"),
        ("So why doesn't every AI", "[pause] [curious]"),
        ("A different machine,", "[pause] [warmly]"),
    ],
    "21": [
        ("Let's put it all", "[warmly]"),
        ("Back to our spaceship", "[pause] [reflective]"),
        ("The Taylor series does not", "[pause] [emphasized]"),
    ],
    "22": [
        ("Stay curious, and keep", "[warmly]"),
    ],
}
