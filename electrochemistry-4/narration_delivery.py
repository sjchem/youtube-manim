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
        ("Slowly, the key turns copper-coloured.", "[softly]"),
        ("Here's our challenge.", "[pause] [curious]"),
        ("We can, just by counting electrons.", "[emphasized]"),
        ("Welcome to Data Alchemist.", "[warmly]"),
    ],
    "02": [
        ("Predict: can we make it run backwards", "[pause] [curious]"),
        ("Yes, if we push.", "[emphasized]"),
        ("No law is broken.", "[short pause]"),
    ],
    "03": [
        ("Predict: does any electron swim across the liquid", "[pause] [curious]"),
        ("Now the trap.", "[short pause]"),
        ("The signs flip, but the names never do", "[emphasized]"),
    ],
    "04": [
        ("Switch on the supply.", "[curious]"),
        ("Two sodium chloride become two sodium", "[emphasized]"),
    ],
    "05": [
        ("Predict: at the cathode, do we get sodium metal again?", "[pause] [curious]"),
        ("But making oxygen is slow at the electrode surface.", "[short pause]"),
        ("Knowing the ions isn't enough.", "[emphasized]"),
    ],
    "06": [
        ("Follow four electrons around the circuit.", "[curious]"),
        ("Predict: which tube fills faster?", "[pause] [curious]"),
        ("The hydrogen tube, twice as fast.", "[emphasized]"),
    ],
    "07": [
        ("Predict: will a real electrolyzer run at", "[pause] [curious]"),
        ("A catalyst lowers the barrier", "[emphasized]"),
        ("One more landmark:", "[short pause]"),
    ],
    "08": [
        ("Can we predict exactly how much matter changes?", "[curious]"),
        ("That's the Faraday constant, F.", "[emphasized]"),
        ("So an ammeter and a clock make an electron counter.", "[warmly]"),
    ],
    "09": [
        ("Double the charge, and you double the copper.", "[emphasized]"),
        ("Put it together:", "[short pause]"),
    ],
    "10": [
        ("Predict: which one gains the most mass?", "[pause] [curious]"),
        ("That's Faraday's second law.", "[emphasized]"),
        ("Silver was so reliable", "[warmly]"),
    ],
    "11": [
        ("Back to our challenge.", "[curious]"),
        ("Multiply by sixty-three point five five grams per mole.", "[short pause]"),
        ("We predicted the mass without a balance", "[emphasized]"),
    ],
    "12": [
        ("Your turn.", "[pause] [curious]"),
        ("Ten minutes. Same charge, same copper.", "[emphasized]"),
    ],
    "13": [
        ("But how do those atoms actually build a coating?", "[curious]"),
        ("Same mass, very different metal.", "[emphasized]"),
    ],
    "14": [
        ("Real cells aren't that tidy.", "[short pause]"),
        ("Careful: that's not energy efficiency.", "[emphasized]"),
    ],
    "15": [
        ("These ideas run some of the biggest factories on Earth.", "[warmly]"),
        ("Different scales, different metals, same rule:", "[emphasized]"),
    ],
    "16": [
        ("Count the charge, divide by F", "[emphasized]"),
        ("Next, in part five:", "[pause] [curious]"),
        ("Thanks for watching Data Alchemist.", "[warmly]"),
    ],
}
