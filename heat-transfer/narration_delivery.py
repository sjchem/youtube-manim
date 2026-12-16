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
        ("Everything runs normally.", "[calm]"),
        ("Just one millimetre thick.", "[short pause] [emphasized]"),
        ("Before we look, predict", "[pause] [curious]"),
        ("In this example, seventy-one percent.", "[pause] [emphasized]"),
        ("How can something so thin", "[curious]"),
        ("The answer starts where", "[pause] [warmly]"),
    ],
    "02": [
        ("Welcome back", "[warmly]"),
        ("Today, the second pillar:", "[short pause]"),
    ],
    "03": [
        ("Predict: which one holds", "[pause] [curious]"),
        ("The bath, by far.", "[pause] [emphasized]"),
        ("Now dip the cup", "[curious]"),
        ("A hot object does not contain heat.", "[emphasized]"),
    ],
    "04": [
        ("Count the crossings", "[curious]"),
        ("So energy flows from hot to cold", "[emphasized]"),
        ("Sound familiar?", "[pause] [warmly]"),
        ("That is conduction.", "[emphasized]"),
    ],
    "05": [
        ("Sit by a campfire,", "[warmly]"),
        ("And your face feels warm", "[short pause]"),
        ("Radiation deserves its own episode.", "[short pause]"),
    ],
    "06": [
        ("Predict: after ten minutes,", "[pause] [curious]"),
        ("The metal one.", "[pause] [emphasized]"),
        ("Heat always flows down that slope,", "[calm]"),
    ],
    "07": [
        ("This is Fourier's law:", "[emphasized]"),
        ("Now the numbers.", "[short pause]"),
        ("Still air is an excellent insulator.", "[emphasized]"),
    ],
    "08": [
        ("But conductivity is not the whole story", "[curious]"),
        ("Look at the units:", "[short pause] [curious]"),
        ("This is the first bridge", "[emphasized]"),
    ],
    "09": [
        ("Zoom in to the surface.", "[pause] [curious]"),
        ("No. Just as in episode one,", "[short pause]"),
        ("So fluid motion does not replace", "[emphasized]"),
    ],
    "10": [
        ("This is Newton's law of cooling.", "[emphasized]"),
        ("Blow on it,", "[short pause]"),
        ("Careful: h is not a property", "[pause] [serious]"),
    ],
    "11": [
        ("Let's watch it properly.", "[calm]"),
        ("Predict: will it be thicker", "[pause] [curious]"),
        ("For air, almost the same.", "[emphasized]"),
    ],
    "12": [
        ("Predict: which reaches further?", "[pause] [curious]"),
        ("Momentum, more than", "[emphasized]"),
        ("Watch the plate again", "[short pause]"),
    ],
    "13": [
        ("How much does the flow help?", "[curious]"),
        ("Picture it this way:", "[short pause]"),
        ("So three numbers tell the story.", "[emphasized]"),
    ],
    "14": [
        ("Now the heart of the episode.", "[warmly]"),
        ("In series, resistances simply add.", "[emphasized]"),
        ("Predict: if one resistance", "[pause] [curious]"),
        ("The biggest one.", "[emphasized]"),
    ],
    "15": [
        ("Add them:", "[short pause]"),
        ("One over U equals", "[emphasized]"),
    ],
    "16": [
        ("Now add the deposit:", "[curious]"),
        ("Predict where the total lands", "[pause] [curious]"),
        ("The total jumps", "[pause] [emphasized]"),
        ("Heat transfer is not limited", "[pause] [emphasized]"),
    ],
    "17": [
        ("Your turn.", "[curious]"),
        ("Which helps most?", "[pause]"),
        ("Cleaning takes it back", "[emphasized]"),
        ("The same thing happens in your kettle.", "[short pause] [warmly]"),
    ],
    "18": [
        ("Back to the plant.", "[calm]"),
        ("Fouled, the same duty", "[short pause] [serious]"),
        ("So engineers have four levers:", "[emphasized]"),
    ],
    "19": [
        ("But there is a price.", "[short pause]"),
        ("Predict: what else rises?", "[pause] [curious]"),
        ("Chemical engineering is about", "[emphasized]"),
        ("To see that balance in practice,", "[warmly]"),
    ],
    "20": [
        ("We began with a mystery:", "[warmly]"),
        ("Step back.", "[pause] [calm]"),
        ("Momentum, energy, and next,", "[curious]"),
        ("Until then:", "[warmly]"),
    ],
    "21": [
        ("Stay curious.", "[warmly]"),
    ],
}
