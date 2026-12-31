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
        ("Predict: which ones will conduct electricity?", "[pause] [curious]"),
        ("Strange.", "[short pause]"),
        ("Weaker and stronger at the same time.", "[emphasized]"),
        ("Welcome to Data Alchemist.", "[warmly]"),
    ],
    "02": [
        ("So what moves in water?", "[curious]"),
        ("But they are rare.", "[short pause]"),
        ("That's the difference.", "[emphasized]"),
    ],
    "03": [
        ("Predict: which way will the ions go?", "[pause] [curious]"),
        ("This is called drift.", "[emphasized]"),
        ("Here's the surprise.", "[short pause]"),
    ],
    "04": [
        ("And drift is slow.", "[curious]"),
        ("So the current through a solution depends on two things", "[emphasized]"),
    ],
    "05": [
        ("Predict the winner.", "[pause] [curious]"),
        ("Potassium wins.", "[emphasized]"),
        ("Why? An ion in water never travels alone.", "[short pause]"),
    ],
    "06": [
        ("Some ions break all the rules.", "[curious]"),
        ("Watch.", "[short pause]"),
        ("This relay is called the Grotthuss mechanism", "[emphasized]"),
    ],
    "07": [
        ("Predict: make the box twice as long.", "[pause] [curious]"),
        ("It doubles.", "[emphasized]"),
    ],
    "08": [
        ("Here's why that matters.", "[short pause]"),
        ("Conductivity belongs to the solution itself", "[emphasized]"),
    ],
    "09": [
        ("To find the cell constant, we calibrate.", "[short pause]"),
        ("Two tricks keep the reading honest.", "[curious]"),
        ("Seawater conducts about a million times better.", "[emphasized]"),
    ],
    "10": [
        ("To compare fairly", "[short pause]"),
        ("That thousand is not a law of nature.", "[emphasized]"),
    ],
    "11": [
        ("Now, back to our mystery.", "[curious]"),
        ("Predict: what happens to kappa?", "[pause] [curious]"),
        ("So there's no contradiction.", "[emphasized]"),
    ],
    "12": [
        ("Predict: dilute it tenfold, and tenfold again.", "[pause] [curious]"),
        ("Careful, though:", "[short pause]"),
        ("It's concentrated, yet weak.", "[emphasized]"),
    ],
    "13": [
        ("Predict: will it make a line we can follow to zero?", "[pause] [curious]"),
        ("We need a cleverer route.", "[emphasized]"),
    ],
    "14": [
        ("Now the trick for acetic acid.", "[curious]"),
        ("The sodium shares cancel.", "[emphasized]"),
        ("A number we couldn't measure directly", "[warmly]"),
    ],
    "15": [
        ("Now we can count something invisible.", "[curious]"),
        ("One molecule in every eight.", "[emphasized]"),
        ("From an electrical reading", "[warmly]"),
    ],
    "16": [
        ("It all comes down to three things", "[emphasized]"),
        ("Can we predict exactly how much", "[pause] [curious]"),
        ("Thanks for watching Data Alchemist.", "[warmly]"),
    ],
}
