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
        ("Look closely, and both stories have the same two characters.", "[curious]"),
        ("So here's our question.", "[pause] [curious]"),
        ("Welcome to Data Alchemist.", "[warmly]"),
    ],
    "02": [
        ("Not quite.", "[short pause]"),
        ("Predict: raise the tank, keep the same water.", "[pause] [curious]"),
        ("That's voltage: energy per unit of charge.", "[emphasized]"),
    ],
    "03": [
        ("So it's not really dry.", "[lightly]"),
        ("Predict: the alkaline battery uses the same zinc", "[pause] [curious]"),
        ("They turned it inside out:", "[emphasized]"),
    ],
    "04": [
        ("Predict: as it discharges, what do the two different plates turn into?", "[pause] [curious]"),
        ("The same thing.", "[emphasized]"),
        ("Careful: anode means oxidation", "[short pause]"),
    ],
    "05": [
        ("Predict: while the phone runs, which way do the ions travel", "[pause] [curious]"),
        ("So the cell is a reversible shuttle.", "[emphasized]"),
    ],
    "06": [
        ("Your turn. Lithium iron phosphate:", "[pause] [curious]"),
        ("Lower: about one hundred and seventy", "[emphasized]"),
        ("And capacity isn't everything.", "[short pause]"),
    ],
    "07": [
        ("If it's reversible, why does an old phone die so fast?", "[curious]"),
        ("But over hundreds of cycles, the skin thickens", "[short pause]"),
        ("Ageing is electrochemistry, mechanics and materials science", "[emphasized]"),
    ],
    "08": [
        ("Let's read one.", "[curious]"),
        ("Predict: how much energy?", "[pause] [curious]"),
        ("Three point seven volts times three ampere-hours:", "[emphasized]"),
    ],
    "09": [
        ("Your turn. At three amperes", "[pause] [curious]"),
        ("Eleven point one watts, for about one hour:", "[emphasized]"),
        ("So under heavy load, the voltage hits the cut-off sooner", "[short pause]"),
    ],
    "10": [
        ("Now, a battery that never runs flat", "[curious]"),
        ("Predict: the membrane lets protons through.", "[pause] [curious]"),
        ("That's part four's water electrolysis, in reverse.", "[emphasized]"),
    ],
    "11": [
        ("Predict: do we get back all the energy we put in?", "[pause] [curious]"),
        ("So hydrogen is not an energy source.", "[emphasized]"),
    ],
    "12": [
        ("Now let's watch electron transfer where nobody wants it", "[softly]"),
        ("Predict: where do the electrons go?", "[pause] [curious]"),
        ("The metal is the wire; the water is the electrolyte.", "[emphasized]"),
    ],
    "13": [
        ("Here's the most surprising cell of all:", "[curious]"),
        ("Predict: where will the iron dissolve?", "[pause] [curious]"),
        ("So that's our answer.", "[pause] [emphasized]"),
    ],
    "14": [
        ("How fast does the metal disappear?", "[curious]"),
        ("Your turn. A salty coast", "[pause] [curious]"),
        ("Ten times faster:", "[emphasized]"),
    ],
    "15": [
        ("If corrosion is electrochemistry, can electrochemistry stop it?", "[curious]"),
        ("Predict: if the zinc is scratched", "[pause] [curious]"),
        ("Sometimes we don't stop electron transfer; we redirect it", "[emphasized]"),
    ],
    "16": [
        ("Across five episodes", "[warmly]"),
        ("So: keep the two halves apart", "[emphasized]"),
        ("Understand electron transfer", "[slowly]"),
        ("Thanks for watching Data Alchemist", "[warmly]"),
    ],
}
