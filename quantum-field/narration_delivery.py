"""Sparse ElevenLabs v3/v4 delivery cues, separate from the spoken science.

Each anchor must occur exactly once in its scene. Cues sit at sentence starts
so regenerated scripts keep continuous prose and never split a technical term.
Bracketed directions are performance suggestions, not exact timing controls;
the real pauses come from the editorial holds in ``narration_cues.md``.
See https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices
"""

from __future__ import annotations

# Shared opening delivery keeps the cloned narrator consistent across clips.
OPENING_TAG = "[warm, curious documentary delivery]"

# Unique text anchors make a script edit fail visibly if a cue needs updating.
DELIVERY_CUES: dict[str, list[tuple[str, str]]] = {
    "01": [
        ("It feels solid.", "[short pause]"),
        ("So what are those things", "[pause] [curious]"),
        ("Inside the nucleus", "[short pause]"),
        ("So the natural next question", "[pause] [intrigued]"),
    ],
    "02": [
        ("Instead, particles are", "[pause] [emphasized]"),
        ("But that raises deeper", "[pause] [curious]"),
        ("What is a quantum field, really?", "[long pause] [awed]"),
    ],
    "03": [
        ("Every point in the room", "[short pause]"),
        ("Now measure the wind", "[pause]"),
        ("Could a field exist", "[short pause] [curious]"),
    ],
    "04": [
        ("Was the force jumping", "[short pause] [curious]"),
        ("Sprinkle iron filings", "[pause]"),
        ("Every interaction becomes local.", "[short pause] [emphasized]"),
    ],
    "05": [
        ("In empty space,", "[short pause]"),
        ("The measured speed of light.", "[pause] [amazed]"),
        ("Light itself is", "[pause] [awed]"),
    ],
    "06": [
        ("In eighteen eighty-seven,", "[pause]"),
        ("They didn't find", "[short pause] [emphasized]"),
        ("Space without matter", "[pause] [warmly]"),
    ],
    "07": [
        ("A photon of frequency", "[short pause]"),
        ("Intensity can't make up", "[short pause] [emphasized]"),
        ("But this Schrödinger equation", "[pause] [serious]"),
    ],
    "08": [
        ("For a particle at rest,", "[short pause]"),
        ("Read it the other way,", "[pause] [intrigued]"),
        ("Now a fixed-particle description reaches its limit.", "[pause] [serious]"),
    ],
    "09": [
        ("But its solutions held", "[short pause] [curious]"),
        ("The positron.", "[pause] [amazed]"),
        ("This was the birth", "[short pause] [emphasized]"),
        ("But how do you turn", "[pause] [curious]"),
    ],
    "10": [
        ("In classical physics,", "[short pause]"),
        ("Quantum mechanics changes this.", "[pause] [emphasized]"),
        ("And the lowest rung", "[pause] [curious]"),
    ],
    "11": [
        ("Nudge one,", "[short pause]"),
        ("And here's the remarkable part.", "[pause] [emphasized]"),
        ("One warning.", "[pause] [serious]"),
    ],
    "12": [
        ("Quantize them,", "[short pause]"),
        ("So a photon is not", "[pause] [emphasized]"),
    ],
    "13": [
        ("Their product,", "[short pause]"),
        ("So what exactly is a quantum field?", "[long pause] [curious]"),
        ("And the field is not the state.", "[short pause] [emphasized]"),
    ],
    "14": [
        ("Quantum field theory changes the picture.", "[pause] [emphasized]"),
        ("One field can carry", "[short pause] [warmly]"),
    ],
    "15": [
        ("Yet their rest mass", "[short pause] [curious]"),
        ("Why? Because both", "[pause] [emphasized]"),
        ("Quantum mechanics goes further", "[short pause]"),
    ],
    "16": [
        ("And one consequence is striking.", "[pause] [intrigued]"),
        ("Bosons are the opposite.", "[short pause]"),
        ("One small mathematical sign.", "[pause] [emphasized]"),
    ],
    "17": [
        ("But each detection", "[short pause] [curious]"),
        ("Keep going,", "[pause]"),
        ("The word particle", "[short pause] [warmly]"),
    ],
    "18": [
        ("It is a quantum field theory", "[short pause]"),
        ("Ordinary stable matter", "[pause]"),
        ("But that's only the outline.", "[pause] [emphasized]"),
    ],
    "19": [
        ("You don't need the group theory", "[short pause] [warmly]"),
        ("In nineteen eighteen,", "[pause]"),
        ("The architecture of the universe", "[pause] [awed]"),
    ],
    "20": [
        ("But symmetry created a puzzle.", "[curious]"),
        ("The center is not the lowest point.", "[pause] [emphasized]"),
        ("And the Higgs field is not", "[pause] [serious]"),
    ],
    "21": [
        ("On July fourth,", "[short pause] [excited]"),
        ("But it raises a strange question.", "[pause] [curious]"),
    ],
    "22": [
        ("Pump out every gas molecule.", "[short pause]"),
        ("Classically, that's empty space.", "[pause] [curious]"),
        ("Remember the half?", "[pause]"),
        ("Include modes of ever higher", "[short pause] [serious]"),
    ],
    "23": [
        ("A field and its conjugate", "[short pause]"),
        ("Zero average.", "[pause] [emphasized]"),
        ("In a stationary vacuum,", "[pause] [serious]"),
    ],
    "24": [
        ("They don't.", "[pause] [emphasized]"),
        ("Tiny.", "[short pause]"),
        ("Quantum electrodynamics explains", "[pause]"),
    ],
    "25": [
        ("The conducting surfaces change", "[short pause]"),
        ("Notice the fourth power.", "[pause] [emphasized]"),
        ("Careful, though.", "[pause] [serious]"),
    ],
    "26": [
        ("An ultrashort laser pulse", "[short pause]"),
        ("Even with no light", "[pause] [amazed]"),
        ("Treat that as a cartoon.", "[short pause] [playful]"),
        ("And those correlations", "[pause] [intrigued]"),
    ],
    "27": [
        ("Neither spin has", "[pause] [curious]"),
        ("Each field value averages zero.", "[pause]"),
        ("The vacuum is not a collection", "[short pause] [emphasized]"),
    ],
    "28": [
        ("So how can field measurements", "[pause] [curious]"),
        ("Because correlation is not causation.", "[short pause] [emphasized]"),
        ("No message traveled", "[pause] [serious]"),
        ("Back in nineteen sixty-one,", "[pause] [intrigued]"),
    ],
    "29": [
        ("The inertial detector", "[pause] [intrigued]"),
        ("It grows in proportion", "[short pause]"),
        ("No wonder", "[short pause] [amused]"),
    ],
    "30": [
        ("One observer's vacuum", "[pause] [emphasized]"),
        ("In nineteen seventy-four,", "[pause]"),
        ("But the lesson stands.", "[short pause] [emphasized]"),
    ],
    "31": [
        ("Everything interesting", "[short pause]"),
        ("In the late nineteen forties,", "[pause]"),
        ("But a Feynman diagram", "[pause] [serious]"),
    ],
    "32": [
        ("This isn't just accelerator physics.", "[pause] [warmly]"),
        ("The reverse works too.", "[pause]"),
        ("And one more distinction.", "[pause]"),
    ],
    "33": [
        ("And the answers came out infinite.", "[pause] [serious]"),
        ("The key insight:", "[pause] [emphasized]"),
        ("Kenneth Wilson later", "[pause]"),
    ],
    "34": [
        ("The strong force does the opposite.", "[pause]"),
        ("Now the electron's magnetism.", "[pause] [curious]"),
        ("In twenty twenty-three,", "[pause] [amazed]"),
    ],
    "35": [
        ("You may have heard", "[short pause] [curious]"),
        ("Add them up:", "[pause] [emphasized]"),
        ("So the Higgs is essential", "[short pause]"),
    ],
    "36": [
        ("The lattice is a computational tool.", "[short pause] [serious]"),
        ("Some problems,", "[pause]"),
        ("It isn't our universe's vacuum.", "[short pause] [warmly]"),
    ],
    "37": [
        ("Imagine a field whose potential", "[pause]"),
        ("Not a threat.", "[short pause] [reassuring]"),
        ("Then there's the cosmological constant.", "[pause] [intrigued]"),
        ("Even the mathematics is unfinished.", "[pause]"),
        ("Modern physics doesn't yet know.", "[long pause] [thoughtful]"),
    ],
    "38": [
        ("Molecules revealed atoms.", "[short pause]"),
        ("But quantum field theory changed", "[pause] [warmly]"),
        ("Yet deep questions remain.", "[pause] [thoughtful]"),
        ("Quantum field theory may not be", "[long pause] [awed]"),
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
