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
        ("Don't solve it.", "[pause] [playful]"),
        ("Now change the question.", "[pause] [curious]"),
        ("So how does an equation know", "[pause] [curious]"),
        ("Welcome to Data Alchemist.", "[pause] [warmly]"),
    ],
    "02": [
        ("There is an old story,", "[warmly]"),
        ("Now the fly has an address.", "[emphasized]"),
    ],
    "03": [
        ("But what if we give a rule instead?", "[pause] [curious]"),
        ("Predict: what shape will light up?", "[pause] [curious]"),
        ("A vertical line.", "[emphasized]"),
        ("Keep that idea.", "[pause] [emphasized]"),
    ],
    "04": [
        ("Predict: how long is its path?", "[pause] [curious]"),
        ("Twenty-five.", "[emphasized]"),
    ],
    "05": [
        ("Still five.", "[playful]"),
        ("Where should they meet,", "[curious]"),
        ("We call it the midpoint.", "[emphasized]"),
    ],
    "06": [
        ("How could one number say", "[curious]"),
        ("Predict: does the slope change?", "[pause] [curious]"),
        ("Road signs use the same number.", "[warmly]"),
    ],
    "07": [
        ("Now predict.", "[pause] [curious]"),
        ("It is undefined.", "[pause] [emphasized]"),
        ("Slope is direction, written as a number.", "[emphasized]"),
    ],
    "08": [
        ("Now lift the whole line by c.", "[calm]"),
        ("Two knobs.", "[playful]"),
        ("You meet this line in a taxi.", "[warmly]"),
    ],
    "09": [
        ("Is that enough to draw it?", "[curious]"),
        ("They are three names for one thing.", "[emphasized]"),
        ("But the general form still works.", "[emphasized]"),
    ],
    "10": [
        ("Do they?", "[pause] [curious]"),
        ("Fly up, and look down.", "[calm]"),
        ("Yes again.", "[playful]"),
        ("Remember our taxi?", "[warmly]"),
    ],
    "11": [
        ("Can their slopes prove it?", "[curious]"),
        ("They trade places.", "[emphasized]"),
        ("Turn the pair as far as you like.", "[calm]"),
    ],
    "12": [
        ("Which way do you walk?", "[pause] [curious]"),
        ("And the equation already knows this direction.", "[pause] [awed]"),
        ("The distance is two point four.", "[emphasized]"),
    ],
    "13": [
        ("What if we fix something else?", "[pause] [curious]"),
        ("A circle.", "[emphasized]"),
        ("So, how does an equation know which shape to draw?", "[pause] [curious]"),
        ("It keeps something fixed.", "[pause] [emphasized]"),
    ],
    "14": [
        ("Predict: where is that point?", "[pause] [curious]"),
        ("So one equation sorts the whole page.", "[emphasized]"),
        ("And spin the circle.", "[playful]"),
    ],
    "15": [
        ("Three knobs.", "[playful]"),
        ("Your turn.", "[pause] [curious]"),
        ("And the radius is three, not nine.", "[emphasized]"),
    ],
    "16": [
        ("Some equations hide their shape.", "[playful]"),
        ("Add that one tile, and it is complete:", "[emphasized]"),
        ("This trick is called completing the square.", "[warmly]"),
    ],
    "17": [
        ("Let the water drop.", "[calm]"),
        ("And below zero?", "[pause] [curious]"),
        ("Nothing.", "[emphasized]"),
    ],
    "18": [
        ("Watch the sun go down over the sea.", "[calm]"),
        ("We call it a tangent.", "[emphasized]"),
        ("The line has missed.", "[playful]"),
    ],
    "19": [
        ("Your turn.", "[pause] [curious]"),
        ("So it crosses twice.", "[emphasized]"),
        ("Let go of a stone on a string,", "[warmly]"),
    ],
    "20": [
        ("Will it hit?", "[pause] [curious]"),
        ("Too close.", "[emphasized]"),
        ("Now the way is clear.", "[warmly]"),
    ],
    "21": [
        ("The ground shakes.", "[serious]"),
        ("That is the epicentre.", "[emphasized]"),
        ("Your phone finds you in a similar way,", "[warmly]"),
    ],
    "22": [
        ("What if we use two pins,", "[curious]"),
        ("And here is the real surprise.", "[pause] [awed]"),
        ("One cone.", "[pause] [emphasized]"),
    ],
    "23": [
        ("So let's put it all together.", "[warmly]"),
        ("The equation never draws anything.", "[pause] [emphasized]"),
        ("Thank you for watching.", "[pause] [warmly]"),
    ],
}
