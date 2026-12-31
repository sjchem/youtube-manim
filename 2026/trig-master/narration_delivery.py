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
        ('What if one simple motion', '[curious]'),
        ('Record that height', '[short pause]'),
        ('Freeze the motion.', '[short pause]'),
        ('Now watch a pendulum.', '[short pause] [curious]'),
        ('Your heartbeat repeats too.', '[short pause]'),
        ('Welcome to Data Alchemist.', '[pause] [warmly]'),
        ("Let's begin", '[short pause] [warmly]'),
    ],
    "02": [
        ('But degrees are', '[short pause]'),
        ('How many radius', '[short pause] [curious]'),
        ('Degrees count slices.', '[pause] [warmly]'),
    ],
    "03": [
        ('So one degree', '[short pause] [emphasized]'),
        ('The answer is', '[short pause] [emphasized]'),
        ('How far does', '[short pause] [curious]'),
        ('A tiny minute', '[short pause] [curious]'),
        ('Keep both facts', '[pause] [warmly]'),
    ],
    "04": [
        ('How long is', '[short pause] [curious]'),
        ("That's the Pythagorean", '[pause] [warmly]'),
    ],
    "05": [
        ('But divide any', '[short pause]'),
        ('So the ratios', '[short pause] [emphasized]'),
        ('A trigonometric ratio', '[pause] [warmly]'),
    ],
    "06": [
        ('So the six', '[short pause] [emphasized]'),
        ('That also tells', '[pause] [warmly]'),
    ],
    "07": [
        ('So sine forty-five', '[short pause] [emphasized]'),
        ('So the sides', '[short pause] [emphasized]'),
        ('Place these angles', '[pause] [warmly]'),
    ],
    "08": [
        ('So the opposite', '[short pause] [emphasized]'),
        ('Check it with', '[pause]'),
    ],
    "09": [
        ('But you never', '[short pause]'),
        ('Just ask: is', '[short pause] [curious]'),
        ('So sine of', '[short pause] [emphasized]'),
        ('So sine and', '[short pause] [emphasized]'),
        ('What is cosine', '[short pause] [curious]'),
    ],
    "10": [
        ('Keep turning past', '[pause] [warmly]'),
    ],
    "11": [
        ('So secant and', '[short pause] [emphasized]'),
        ('Sine and cosine:', '[pause] [warmly]'),
    ],
    "12": [
        ("So let's add", '[short pause] [emphasized]'),
        ('So sine of', '[short pause] [emphasized]'),
        ('Now, can we', '[short pause] [curious]'),
        ('Radius, spin rate,', '[pause] [warmly]'),
    ],
    "13": [
        ('It starts from', '[short pause] [curious]'),
        ("But there's a", '[short pause]'),
        ('So arcsine uses', '[short pause] [emphasized]'),
        ('So arcsine of', '[short pause] [emphasized]'),
        ('A calculator always', '[pause] [warmly]'),
    ],
    "14": [
        ('Now a worked', '[pause]'),
        ('But the answer', '[short pause]'),
        ('That gives minus', '[short pause] [emphasized]'),
        ('Now the famous', '[pause]'),
        ('What is sine', '[short pause] [curious]'),
    ],
    "15": [
        ('Now a worked', '[pause]'),
        ('So sine x', '[short pause] [emphasized]'),
        ('But sine can', '[short pause]'),
        ('That leaves sine', '[short pause] [emphasized]'),
        ('Check two of', '[pause]'),
    ],
    "16": [
        ('Can one picture', '[short pause] [curious]'),
        ('So one plus', '[short pause] [emphasized]'),
        ('What if the', '[short pause] [curious]'),
        ("So don't hunt", '[short pause] [emphasized]'),
    ],
    "17": [
        ('Is sine of', '[short pause] [curious]'),
        ('Test it with', '[pause]'),
        ('Sanity check.', '[pause]'),
        ('The answer is', '[short pause] [emphasized]'),
        ('Everything collects into', '[short pause] [emphasized]'),
    ],
    "18": [
        ('What is the', '[short pause] [curious]'),
        ('But sine peaks', '[short pause]'),
        ('Think first.', '[pause]'),
        ('Its peak is', '[short pause] [emphasized]'),
        ('In general, a', '[pause] [warmly]'),
    ],
    "19": [
        ('But we can', '[short pause]'),
        ('So which tool,', '[short pause] [curious]'),
        ('Every triangle hides', '[pause] [warmly]'),
    ],
    "20": [
        ('Before any calculation,', '[short pause] [curious]'),
        ('So a squared', '[short pause] [emphasized]'),
        ('So sine B', '[short pause] [emphasized]'),
        ('Is there an', '[short pause] [curious]'),
        ('Check the prediction.', '[pause]'),
    ],
    "21": [
        ('Similar sums describe', '[pause] [warmly]'),
    ],
    "22": [
        ('Where does that', '[short pause] [curious]'),
        ("That's how a", '[pause] [warmly]'),
    ],
    "23": [
        ('Which simple frequencies', '[short pause] [curious]'),
        ('Fourier analysis asks', '[short pause] [curious]'),
        ('Every component can', '[pause] [warmly]'),
    ],
    "24": [
        ('So e to', '[short pause] [emphasized]'),
        ('Right triangle, unit', '[pause] [warmly]'),
    ],
    "25": [
        ('So, how did', '[pause] [curious]'),
        ('A wave is the shadow', '[short pause] [emphasized]'),
    ],
    "26": [
        ('Stay curious,', '[warmly]'),
    ],
}
