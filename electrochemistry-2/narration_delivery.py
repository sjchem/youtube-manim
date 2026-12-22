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
        ("Predict: what will the voltmeter read?", "[pause] [curious]"),
        ("Now change just one thing.", "[short pause]"),
        ("A battery made from just one metal.", "[emphasized]"),
        ("Welcome to Data Alchemist.", "[warmly]"),
    ],
    "02": [
        ("First: what is voltage, exactly?", "[curious]"),
        ("That's the voltage.", "[emphasized]"),
        ("Predict: leave the battery in a drawer", "[pause] [curious]"),
    ],
    "03": [
        ("But zoom in to the boundary.", "[short pause]"),
        ("Predict: will the zinc keep dissolving forever?", "[pause] [curious]"),
        ("The net current falls to zero", "[emphasized]"),
    ],
    "04": [
        ("Zoom in further", "[curious]"),
        ("This is the electrical double layer.", "[emphasized]"),
    ],
    "05": [
        ("Here's a problem.", "[curious]"),
        ("Under standard conditions", "[emphasized]"),
        ("And now every electrode gets a number", "[warmly]"),
    ],
    "06": [
        ("No memorizing needed.", "[warmly]"),
        ("Predict: pair copper with silver instead.", "[pause] [curious]"),
        ("Roles are relative.", "[emphasized]"),
    ],
    "07": [
        ("Watch that double minus.", "[emphasized]"),
        ("Predict: should we double silver's voltage too?", "[pause] [curious]"),
        ("Energy per charge stays exactly the same.", "[emphasized]"),
    ],
    "08": [
        ("Now zoom out to a whole mole of electrons", "[curious]"),
        ("Delta G equals minus n F E.", "[emphasized]"),
        ("The minus sign matters.", "[short pause]"),
    ],
    "09": [
        ("Predict: as it runs", "[pause] [curious]"),
        ("The reaction is losing its drive.", "[emphasized]"),
    ],
    "10": [
        ("Now divide every term by minus n F.", "[short pause]"),
        ("This is the Nernst equation.", "[emphasized]"),
        ("It's thermodynamics, written in volts.", "[warmly]"),
    ],
    "11": [
        ("Every tenfold rise in Q", "[emphasized]"),
        ("One warning:", "[short pause]"),
    ],
    "12": [
        ("Predict: will the voltage be above or below", "[pause] [curious]"),
        ("Below.", "[emphasized]"),
        ("Same equation.", "[emphasized]"),
    ],
    "13": [
        ("Predict: what does the voltmeter read", "[pause] [curious]"),
        ("Zero. At the bottom", "[emphasized]"),
        ("One honest caution:", "[short pause]"),
    ],
    "14": [
        ("A one followed by thirty-seven zeros.", "[pause] [excited]"),
        ("Three quantities, one drive.", "[emphasized]"),
    ],
    "15": [
        ("Now, back to our mystery.", "[curious]"),
        ("Predict: which strip becomes the anode?", "[pause] [curious]"),
        ("exactly what our meter showed at the start", "[emphasized]"),
        ("Your nerves use the same trick.", "[warmly]"),
    ],
    "16": [
        ("So, where does voltage come from?", "[curious]"),
        ("Why does a pinch of salt", "[pause] [curious]"),
        ("Thanks for watching Data Alchemist.", "[warmly]"),
    ],
}
