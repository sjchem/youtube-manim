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
    "01": [("Now take away the planet,", "[pause] [playful]"), ("But all four are hiding", "[pause] [awed]"),
           ("So how can four such different curves", "[pause] [curious]"), ("Welcome back to Data Alchemist.", "[pause] [warmly]")],
    "02": [("Now spin it.", "[playful]"), ("That is our circle,", "[emphasized]")],
    "03": [("Take a guess.", "[pause] [curious]"), ("That is a parabola.", "[emphasized]"), ("There are special cuts too.", "[pause] [calm]")],
    "04": [("You can try this tonight.", "[playful]"), ("Now the patch never closes.", "[emphasized]")],
    "05": [("Predict: what path will you walk?", "[pause] [curious]"), ("A parabola.", "[pause] [emphasized]"), ("On this path,", "[calm]")],
    "06": [("Let's turn e into a knob.", "[playful]"), ("And the circle?", "[pause] [curious]"), ("One number, four curves.", "[pause] [emphasized]")],
    "07": [("But why should a sliced cone", "[curious]"), ("That point is the focus.", "[pause] [emphasized]"), ("They are always equal.", "[emphasized]")],
    "08": [("Now where is the river?", "[curious]"), ("And that ratio is e.", "[pause] [emphasized]"), ("The tilt of a cut,", "[pause] [awed]")],
    "09": [("They cancel.", "[playful]"), ("Also four.", "[emphasized]")],
    "10": [("and here is an old friend:", "[warmly]"), ("Throw a ball,", "[playful]")],
    "11": [("Predict: where will they go?", "[pause] [curious]"), ("They all arrive at the same moment.", "[pause] [awed]"), ("Why?", "[pause] [curious]")],
    "12": [("Remember the two pins", "[warmly]"), ("So b must be three.", "[emphasized]")],
    "13": [("Drop in a second ball.", "[playful]"), ("And that is the same all the way round.", "[pause] [emphasized]"), ("No algebra at all.", "[pause] [warmly]")],
    "14": [("And that is the equation of an ellipse.", "[emphasized]"), ("Not a parabola.", "[pause] [emphasized]")],
    "15": [("Predict: where will it gather again?", "[pause] [curious]"), ("At the other focus.", "[pause] [awed]")],
    "16": [("But now, instead of the sum,", "[curious]"), ("Two branches, one hyperbola.", "[emphasized]")],
    "17": [("What do you think will happen?", "[pause] [curious]"), ("The curve breaks open.", "[emphasized]"), ("One small sign.", "[pause] [calm]")],
    "18": [("Now zoom out.", "[pause] [calm]"), ("Look familiar?", "[pause] [playful]")],
    "19": [("Here is a trick.", "[playful]"), ("But watch the outline.", "[curious]"), ("A waist appears,", "[emphasized]")],
    "20": [("Can one equation hold them all?", "[pause] [curious]"), ("Now everything depends on its sign.", "[pause] [emphasized]"),
           ("They all obey one rule.", "[pause] [emphasized]")],
    "21": [("Your turn.", "[pause] [curious]"), ("It is positive,", "[emphasized]")],
    "22": [("Gravity knows these curves too.", "[awed]"), ("It never comes back.", "[pause] [calm]"), ("a visitor from another star came past,", "[awed]")],
    "23": [("Someone claps.", "[playful]"), ("On which branch?", "[pause] [curious]"), ("Before satellites,", "[warmly]")],
    "24": [("So let's bring the whole family home.", "[warmly]"), ("Different shapes, one geometry.", "[pause] [emphasized]"),
           ("Thank you for watching.", "[pause] [warmly]")],
}
