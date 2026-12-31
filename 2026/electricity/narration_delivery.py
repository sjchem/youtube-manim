"""Sparse ElevenLabs v3/v4 delivery cues, separate from the spoken science.

Each anchor must occur exactly once in its scene. Cues sit at sentence starts
so regenerated scripts keep continuous prose and never split a technical term.
Bracketed directions are performance suggestions, not exact timing controls.
See https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices
"""

from __future__ import annotations

# Shared opening delivery keeps the cloned narrator consistent across clips.
OPENING_TAG = "[warm, curious documentary delivery]"

# Unique text anchors make a script edit fail visibly if a cue needs updating.
DELIVERY_CUES: dict[str, list[tuple[str, str]]] = {
    "01": [
        ("We call it electricity.", "[short pause]"),
        ("But zoom into a copper wire", "[pause] [curious]"),
        ("Yet the light comes on", "[pause] [emphasized]"),
    ],
    "02": [
        ("It gets stranger.", "[intrigued]"),
        ("So what is electricity, really? Is it", "[pause] [curious]"),
        ("By the end of this journey,", "[short pause] [warmly]"),
    ],
    "03": [
        ("Their word for amber", "[short pause]"),
        ("In the eighteenth century,", "[pause]"),
        ("It was a reasonable guess.", "[short pause] [curious]"),
    ],
    "04": [
        ("But in a metal wire,", "[short pause] [emphasized]"),
        ("Why the mismatch?", "[pause] [curious]"),
    ],
    "05": [
        ("In eighteen twenty,", "[short pause]"),
        ("In eighteen thirty-one,", "[short pause]"),
        ("Light itself was electromagnetic.", "[pause] [awed]"),
        ("But one question remained.", "[pause] [curious]"),
    ],
    "06": [
        ("The rays were made", "[short pause] [emphasized]"),
        ("But knowing what carries", "[pause]"),
        ("So if electrons carry", "[short pause] [curious]"),
    ],
    "07": [
        ("One ampere means", "[short pause]"),
        ("More than six billion billion,", "[pause] [curious]"),
        ("Surprisingly, no.", "[pause] [emphasized]"),
    ],
    "08": [
        ("Now count.", "[short pause]"),
        ("Turn it around:", "[short pause]"),
        ("That's about zero point", "[pause] [amazed]"),
    ],
    "09": [
        ("And for comparison,", "[short pause]"),
        ("Nearly thirteen orders", "[pause] [emphasized]"),
        ("The electrons don't need", "[pause]"),
    ],
    "10": [
        ("At fifty hertz,", "[short pause]"),
        ("That's smaller than", "[pause] [amused]"),
        ("Yet alternating current", "[short pause] [emphasized]"),
    ],
    "11": [
        ("Notice that single electron", "[short pause]"),
        ("When enormous numbers", "[pause] [curious]"),
    ],
    "12": [
        ("Each atom has twelve", "[short pause]"),
        ("You may have heard", "[pause]"),
    ],
    "13": [
        ("It worked surprisingly well.", "[short pause]"),
        ("But it failed elsewhere.", "[pause] [emphasized]"),
        ("Something was missing.", "[pause] [curious]"),
    ],
    "14": [
        ("Two years later,", "[short pause]"),
        ("But something remarkable", "[pause] [curious]"),
    ],
    "15": [
        ("Bring them closer.", "[short pause]"),
        ("A cubic centimeter", "[pause]"),
        ("So the electronic properties", "[short pause] [emphasized]"),
    ],
    "16": [
        ("But when the wavelength", "[short pause] [curious]"),
        ("Between those two energies,", "[pause] [emphasized]"),
        ("And look at what", "[pause]"),
    ],
    "17": [
        ("In nineteen twenty-five,", "[short pause]"),
        ("Quantum mechanics predicts", "[pause] [emphasized]"),
    ],
    "18": [
        ("For an ideal free-electron gas,", "[short pause]"),
        ("That's about one point five seven", "[pause] [amazed]"),
        ("So the mystery sharpens.", "[pause] [curious]"),
    ],
    "19": [
        ("The answer is symmetry.", "[emphasized]"),
        ("Now apply an electric field.", "[pause]"),
        ("Huge individual speeds.", "[pause] [warmly]"),
    ],
    "20": [
        ("At absolute zero, it's", "[short pause]"),
        ("Now picture a band", "[pause]"),
        ("Conductivity needs electrons.", "[pause] [emphasized]"),
    ],
    "21": [
        ("Diamond is pure carbon.", "[pause]"),
        ("Now graphite.", "[pause] [curious]"),
        ("Same element.", "[short pause] [emphasized]"),
    ],
    "22": [
        ("So some electrons", "[short pause]"),
        ("Line up the gaps.", "[pause]"),
    ],
    "23": [
        ("Replace a few with boron", "[short pause]"),
        ("And control the carriers", "[pause] [emphasized]"),
    ],
    "24": [
        ("On. Off.", "[pause] [emphasized]"),
        ("The digital revolution", "[short pause] [warmly]"),
        ("But if electrons occupy", "[pause] [curious]"),
    ],
    "25": [
        ("But these equations", "[short pause]"),
        ("Here's the surprise.", "[pause] [intrigued]"),
        ("If electrons were tiny balls", "[short pause] [curious]"),
    ],
    "26": [
        ("The periodic arrangement", "[short pause] [emphasized]"),
        ("Real materials, though,", "[pause]"),
    ],
    "27": [
        ("Second, defects.", "[pause]"),
        ("Now we can see where", "[pause]"),
        ("That's why heaters glow,", "[short pause] [curious]"),
    ],
    "28": [
        ("As the temperature fell", "[short pause]"),
        ("This became known", "[pause] [awed]"),
        ("This is the Meissner effect.", "[short pause]"),
    ],
    "29": [
        ("Electrons repel each other.", "[short pause]"),
        ("Under the right conditions,", "[short pause] [emphasized]"),
        ("So now we know", "[pause] [curious]"),
    ],
    "30": [
        ("For that, we return", "[short pause]"),
        ("It comes out at", "[pause] [awed]"),
    ],
    "31": [
        ("The change spreads", "[short pause]"),
        ("That's how slowly", "[pause] [warmly]"),
    ],
    "32": [
        ("Wherever both fields", "[short pause] [emphasized]"),
        ("In this ideal coaxial cable", "[pause] [amazed]"),
        ("The circuit equation", "[short pause]"),
    ],
    "33": [
        ("E cross B now points inward.", "[short pause] [emphasized]"),
        ("Notice that the circuit fields", "[pause]"),
    ],
    "34": [
        ("Energy transport:", "[short pause]"),
        ("Electrons are essential.", "[pause]"),
        ("Perhaps electricity", "[pause] [curious]"),
    ],
    "35": [
        ("Particles are quantized", "[short pause] [emphasized]"),
        ("Every electron in your", "[pause] [awed]"),
    ],
    "36": [
        ("A photon is a quantum", "[pause]"),
        ("But virtual photons", "[short pause] [emphasized]"),
    ],
    "37": [
        ("No single electron,", "[pause] [emphasized]"),
        ("Now stack the layers", "[pause]"),
        ("The electricity powering", "[pause] [warmly]"),
    ],
    "38": [
        ("Meanwhile, electromagnetic", "[short pause]"),
        ("What began with", "[pause] [warmly]"),
        ("Electricity is not merely", "[pause] [emphasized]"),
    ],
    "39": [
        ("Thanks for watching.", "[warmly]"),
    ],
}


from narration import SEGMENT_SCRIPT, SCRIPT
from scene_structure import GROUPS
SEGMENT_DELIVERY_CUES = DELIVERY_CUES
DELIVERY_CUES = {}
for _group, _definition in GROUPS.items():
    _text = " ".join(line for _, line in SCRIPT[_group])
    _cues = []
    for _segment in _definition["segments"]:
        for _anchor, _tags in SEGMENT_DELIVERY_CUES[_segment]:
            if _text.count(_anchor) > 1:
                _line = next(line for _, line in SEGMENT_SCRIPT[_segment] if _anchor in line)
                _anchor = _line[_line.index(_anchor):]
            _cues.append((_anchor, _tags))
    DELIVERY_CUES[_group] = _cues
