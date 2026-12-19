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
        ("Today, those same waves reveal", "[curious]"),
        ("Prepare an electron in a smaller region,", "[pause] [awed]"),
        ("Pause and pick a suspect.", "[pause] [curious]"),
        ("Welcome to Data Alchemist.", "[pause] [warmly]"),
    ],
    "02": [
        ("Let's begin with something familiar:", "[warmly]"),
        ("Now a new question.", "[pause] [curious]"),
        ("We can.", "[emphasized]"),
    ],
    "03": [
        ("Now, where is this wave?", "[pause] [curious]"),
        ("So a perfect wave has a sharp wavelength,", "[emphasized]"),
    ],
    "04": [
        ("Predict: speed it up.", "[pause] [curious]"),
        ("Shorter.", "[emphasized]"),
        ("One wavenumber means one momentum.", "[emphasized]"),
    ],
    "05": [
        ("You can hear this.", "[playful]"),
        ("Predict: bring the two wavelengths closer together.", "[pause] [curious]"),
        ("Longer.", "[emphasized]"),
    ],
    "06": [
        ("Watch the sum.", "[calm]"),
        ("That is the Fourier transform.", "[emphasized]"),
    ],
    "07": [
        ("Square the size of the wave at each place.", "[emphasized]"),
        ("Watch the detections arrive,", "[calm]"),
        ("To build this packet,", "[pause]"),
        ("That is our first glimpse", "[emphasized]"),
    ],
    "08": [
        ("Predict: squeeze the packet", "[pause] [curious]"),
        ("It doubles.", "[emphasized]"),
        ("For this bell-shaped packet, always one half.", "[pause] [emphasized]"),
    ],
    "09": [
        ("You already know this trade-off.", "[warmly]"),
        ("Now a very short click.", "[short pause]"),
        ("The limit is built into its wave.", "[emphasized]"),
    ],
    "10": [
        ("Multiply both sides by h-bar,", "[emphasized]"),
        ("So, our question:", "[pause] [curious]"),
        ("Because localizing a wave needs a spread of wavenumbers,", "[emphasized]"),
        ("Notice the words at least.", "[pause]"),
    ],
    "11": [
        ("Here is the electron's wave in full.", "[awed]"),
        ("Squeeze one, and the other spreads.", "[emphasized]"),
    ],
    "12": [
        ("Is this just beautiful mathematics?", "[curious]"),
        ("Instead, they spread out", "[emphasized]"),
        ("Predict: does the pattern shrink, or grow?", "[pause] [curious]"),
        ("It grows.", "[emphasized]"),
    ],
    "13": [
        ("A popular explanation says:", "[skeptical]"),
        ("But it is not the root of the principle.", "[emphasized]"),
        ("So, our suspects.", "[pause]"),
        ("The limit belongs to the state,", "[emphasized]"),
    ],
    "14": [
        ("If this is a law of nature,", "[curious]"),
        ("A drift that slow", "[playful]"),
        ("A tiny position spread matters", "[emphasized]"),
        ("Your turn.", "[pause] [curious]"),
        ("About three hundred and fifteen", "[pause] [emphasized]"),
    ],
    "15": [
        ("Let's return to Fourier one last time.", "[warmly]"),
        ("Put it together.", "[pause]"),
        ("It is the geometry of waves,", "[emphasized]"),
        ("Next time:", "[pause] [curious]"),
        ("Thanks for watching Data Alchemist.", "[warmly]"),
    ],
}
