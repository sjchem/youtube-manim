"""Sparse ElevenLabs v3/v4 delivery cues, separate from the spoken words.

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
    "01": [("Which light would free an electron from this metal?", "[curious]"),
           ("First, the bright red beam.", "[pause] [calm]"), ("Nothing.", "[pause] [surprised]"),
           ("There.", "[pause] [awed]"), ("Half a year too early.", "[pause] [emphasized]"),
           ("Why didn't it have to wait?", "[pause] [curious]"), ("Welcome back to Data Alchemist.", "[pause] [warmly]")],
    "02": [("Except out.", "[pause] [playful]"), ("That price is called the work function.", "[emphasized]")],
    "03": [("But he noticed something strange.", "[pause] [curious]"), ("The charge leaked away.", "[awed]"), ("That is the photoelectric effect.", "[pause] [emphasized]")],
    "04": [("So what should a wave do to our metal?", "[curious]"), ("Three clear promises.", "[pause] [emphasized]")],
    "05": [("And we have three knobs.", "[pause] [playful]")],
    "06": [("What will change?", "[pause] [curious]"), ("Twice the light,", "[emphasized]"), ("But now compare the fastest electrons.", "[pause] [curious]"),
           ("The first promise is broken.", "[pause] [emphasized]")],
    "07": [("What do you expect?", "[pause] [curious]"), ("Still nothing.", "[pause] [calm]"), ("And then, at yellow,", "[awed]"),
           ("So the second promise is broken too.", "[pause] [emphasized]")],
    "08": [("You build it a hill.", "[playful]"), ("Now raise the hill.", "[pause] [curious]"), ("That height is the stopping voltage.", "[emphasized]")],
    "09": [("Let's put that on a ruler of time,", "[pause] [curious]"), ("Three promises, and all three are broken.", "[pause] [emphasized]")],
    "10": [("What if light does not arrive smoothly?", "[pause] [curious]"), ("But a photon gives everything to one electron,", "[emphasized]"),
           ("And that is our answer.", "[pause] [warmly]"), ("And the red light?", "[pause] [curious]")],
    "11": [("What is left?", "[curious]"), ("Now give each part its name,", "[pause] [emphasized]"), ("Why the largest?", "[pause] [curious]")],
    "12": [("And they did.", "[pause] [awed]"), ("Instead, he gave him his best evidence.", "[pause] [warmly]")],
    "13": [("Your turn.", "[playful]"), ("The brightness was a trap.", "[pause] [playful]"), ("Now try violet,", "[pause] [curious]")],
    "14": [("From a single photon, an avalanche.", "[pause] [awed]"), ("A close cousin of the effect is in your pocket.", "[pause] [playful]")],
    "15": [("And on the Moon,", "[pause] [awed]"), ("They are still studying it.", "[curious]")],
    "16": [("Careful.", "[pause] [calm]"), ("But the detectors almost never clicked together.", "[emphasized]"), ("And yet, send single photons", "[pause] [curious]"),
           ("So light travels like a wave,", "[pause] [emphasized]")],
    "17": [("Is the electron really instant?", "[curious]"), ("And now, almost nothing at all.", "[pause] [awed]"), ("It can leave without saving up.", "[pause] [warmly]"),
           ("If a wave can act like a particle,", "[pause] [curious]"), ("Thank you for watching.", "[pause] [warmly]")],
}
