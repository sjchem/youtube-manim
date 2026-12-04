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
        ("Not a spacecraft.", "[short pause]"),
        ("Cross its edge,", "[pause] [serious]"),
        ("We call these places black holes.", "[long pause] [awed]"),
        ("It is a place where the shape", "[pause] [emphasized]"),
    ],
    "02": [
        ("Yet their deepest secrets", "[pause] [curious]"),
        ("Their work tied together", "[short pause]"),
        ("What is a black hole, really?", "[long pause] [awed]"),
        ("Gravity.", "[short pause] [emphasized]"),
    ],
    "03": [
        ("F equals G M m", "[short pause]"),
        ("But it hides a strange question.", "[pause] [curious]"),
        ("Newton himself found", "[short pause] [warmly]"),
    ],
    "04": [
        ("Imagine you're in a closed elevator,", "[pause]"),
        ("From the inside, you can't tell", "[pause] [emphasized]"),
        ("Einstein later called it", "[short pause] [warmly]"),
    ],
    "05": [
        ("Matter and energy bend spacetime.", "[pause] [emphasized]"),
        ("One warning about this picture.", "[pause] [serious]"),
        ("He became famous almost overnight.", "[short pause] [warmly]"),
        ("Spacetime is not rigid.", "[pause]"),
    ],
    "06": [
        ("At the same distance outside", "[short pause]"),
        ("Keep squeezing.", "[pause] [intrigued]"),
        ("And there, something extraordinary happens.", "[short pause] [awed]"),
    ],
    "07": [
        ("Throw it fast enough,", "[short pause]"),
        ("In seventeen eighty-three,", "[pause]"),
        ("The star would be dark.", "[short pause] [intrigued]"),
        ("But these dark stars weren't black holes.", "[pause] [serious]"),
    ],
    "08": [
        ("Today we call it", "[short pause]"),
        ("He died only a few months later.", "[short pause] [serious]"),
        ("For decades, physicists argued", "[pause]"),
        ("Black holes.", "[short pause] [emphasized]"),
        ("But how does nature actually build one?", "[pause] [curious]"),
    ],
    "09": [
        ("Gravity pulls every layer inward.", "[short pause]"),
        ("Pressure has to fall", "[short pause]"),
        ("But no star has an infinite supply", "[pause] [serious]"),
    ],
    "10": [
        ("And iron is a dead end.", "[pause] [serious]"),
        ("Then, in less than a second,", "[pause] [emphasized]"),
        ("Under the right conditions,", "[short pause] [awed]"),
    ],
    "11": [
        ("Heavier cores crush", "[short pause]"),
        ("Push past that limit,", "[pause] [serious]"),
        ("A black hole is born.", "[short pause] [awed]"),
        ("Even the Earth.", "[short pause]"),
        ("Even you.", "[short pause] [playful]"),
    ],
    "12": [
        ("Supermassive black holes", "[short pause]"),
        ("None has been confirmed.", "[short pause]"),
        ("Different origins.", "[pause] [emphasized]"),
    ],
    "13": [
        ("At what radius would", "[short pause] [curious]"),
        ("Remarkably, that's exactly", "[pause]"),
        ("But don't be fooled.", "[short pause] [serious]"),
        ("Notice the pattern.", "[pause]"),
    ],
    "14": [
        ("Far away, r s over r", "[pause]"),
        ("But at r equals r s,", "[pause] [intrigued]"),
        ("It doesn't.", "[short pause] [emphasized]"),
        ("It is not a solid surface.", "[short pause]"),
    ],
    "15": [
        ("Far from the black hole,", "[short pause]"),
        ("At the horizon,", "[pause]"),
        ("Inside, the whole cone", "[pause] [serious]"),
        ("Escaping would be like", "[pause] [awed]"),
        ("And this geometry has another", "[pause] [curious]"),
    ],
    "16": [
        ("Picture two observers.", "[pause]"),
        ("At ten Schwarzschild radii,", "[pause]"),
        ("Hover at one point", "[pause] [intrigued]"),
        ("Same clocks.", "[long pause] [emphasized]"),
    ],
    "17": [
        ("But there's a catch.", "[short pause]"),
        ("Far away, we see the flashes", "[pause]"),
        ("Both descriptions are right.", "[pause] [emphasized]"),
        ("And this isn't just black hole exotica.", "[pause] [warmly]"),
    ],
    "18": [
        ("The danger isn't the strength", "[pause] [serious]"),
        ("Physicists really do call this", "[short pause] [playful]"),
        ("But here's a surprise.", "[pause] [intrigued]"),
        ("You wouldn't even feel it.", "[short pause] [warmly]"),
    ],
    "19": [
        ("And you might notice nothing", "[pause]"),
        ("But something irreversible", "[pause] [serious]"),
        ("What that really is, nobody knows.", "[short pause] [hushed]"),
        ("So far, our black hole", "[pause]"),
    ],
    "20": [
        ("When a spinning star collapses,", "[short pause]"),
        ("In nineteen sixty-three,", "[pause]"),
        ("With no spin,", "[pause]"),
    ],
    "21": [
        ("Even the Earth does this,", "[short pause]"),
        ("Inside it, nothing can stand still", "[pause]"),
        ("In nineteen sixty-nine,", "[pause] [intrigued]"),
        ("Black holes aren't just passive drains.", "[pause] [emphasized]"),
        ("But if nothing escapes from inside,", "[pause] [curious]"),
    ],
    "22": [
        ("Gas falling toward", "[short pause]"),
        ("Another clue comes from stars.", "[pause]"),
        ("Sagittarius A star:", "[short pause] [awed]"),
    ],
    "23": [
        ("These orbits are unstable.", "[short pause]"),
        ("Then, on September fourteenth,", "[pause] [intrigued]"),
        ("For the first time,", "[pause] [awed]"),
    ],
    "24": [
        ("On May twelfth,", "[pause]"),
        ("These images don't show", "[pause] [serious]"),
        ("A spectacular success.", "[short pause] [warmly]"),
        ("Quantum mechanics.", "[short pause] [intrigued]"),
    ],
    "25": [
        ("But that assumes", "[pause]"),
        ("So throw a hot box of gas", "[pause] [curious]"),
        ("Bekenstein's answer:", "[pause]"),
        ("For ordinary matter,", "[pause] [emphasized]"),
    ],
    "26": [
        ("The answer stunned him.", "[short pause]"),
        ("Look at what's inside.", "[pause] [intrigued]"),
        ("Big black holes are cold.", "[short pause]"),
        ("The cosmic microwave background,", "[pause]"),
    ],
    "27": [
        ("It's a memorable picture.", "[pause] [serious]"),
        ("The real story is about", "[pause]"),
        ("And nothing escapes from inside.", "[pause]"),
    ],
    "28": [
        ("As it shrinks, it gets hotter.", "[short pause]"),
        ("Black holes have negative heat capacity.", "[pause] [emphasized]"),
        ("And the last moments are a mystery.", "[pause] [hushed]"),
        ("Its information.", "[long pause] [serious]"),
    ],
    "29": [
        ("Into the first,", "[short pause]"),
        ("According to classical general relativity,", "[pause]"),
        ("So where did it go?", "[short pause] [curious]"),
    ],
    "30": [
        ("The words seem gone.", "[short pause]"),
        ("Here's a toy version.", "[pause] [playful]"),
        ("But Hawking's original calculation", "[pause] [serious]"),
        ("It would be gone.", "[short pause] [emphasized]"),
        ("This is the black hole information paradox.", "[pause]"),
    ],
    "31": [
        ("If information is preserved,", "[pause]"),
        ("Hawking's original calculation keeps rising.", "[pause] [emphasized]"),
        ("Remarkably, after the Page time,", "[pause] [awed]"),
        ("Perhaps spacetime itself", "[long pause] [hushed]"),
    ],
    "32": [
        ("The singularity.", "[pause] [serious]"),
        ("At the horizon, K is", "[pause]"),
        ("Inside the horizon,", "[pause] [awed]"),
        ("But the theorems don't prove", "[pause]"),
    ],
    "33": [
        ("The natural scale for that", "[pause]"),
        ("There, the smooth spacetime", "[pause] [intrigued]"),
        ("But no experimentally confirmed theory", "[pause] [serious]"),
    ],
    "34": [
        ("Its horizon challenges", "[pause]"),
        ("Black holes aren't just places", "[long pause] [emphasized]"),
        ("Perhaps space and time", "[pause] [hushed]"),
        ("It may reveal what the universe", "[pause] [awed]"),
    ],
    "35": [
        ("Stay curious.", "[short pause] [warmly]"),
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
