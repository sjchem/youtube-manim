"""Sparse ElevenLabs v3/v4 delivery cues, separate from the spoken science.

Keys are the public (recording) scenes. Each anchor must occur exactly once in
its scene. Cues sit at sentence starts so regenerated scripts keep continuous
prose and never split a technical term. Bracketed directions are performance
suggestions, not exact timing controls; the real pauses come from the
editorial holds in ``narration_cues.md``.
See https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices
"""

from __future__ import annotations

# Shared opening delivery keeps the cloned narrator consistent across clips.
OPENING_TAG = "[warm, curious documentary delivery]"

# Unique text anchors make a script edit fail visibly if a cue needs updating.
DELIVERY_CUES: dict[str, list[tuple[str, str]]] = {
    "01": [
        ("We call it gravity.", "[long pause] [awed]"),
        ("But in nineteen fifteen,", "[pause]"),
        ("But that raises deeper questions.", "[pause] [curious]"),
        ("How does matter actually curve spacetime?", "[long pause] [emphasized]"),
        ("Start with three things", "[pause]"),
        ("And here is the most surprising part.", "[pause] [intrigued]"),
    ],
    "02": [
        ("Newton saw that they were one phenomenon.", "[short pause]"),
        ("Double the distance,", "[pause]"),
        ("So why doesn't the Moon fall", "[pause] [curious]"),
        ("It never lands.", "[short pause] [emphasized]"),
        ("But it said how strong gravity is,", "[pause] [serious]"),
    ],
    "03": [
        ("So imagine, purely as a thought experiment,", "[pause] [curious]"),
        ("On this point,", "[short pause] [serious]"),
        ("There was also a puzzle in the sky.", "[pause]"),
        ("Einstein didn't just patch", "[pause] [emphasized]"),
    ],
    "04": [
        ("Then came light.", "[pause]"),
        ("They get exactly the same speed.", "[short pause] [emphasized]"),
        ("The lesson isn't the formula.", "[short pause]"),
        ("That minus sign is the whole story.", "[pause] [emphasized]"),
        ("They disagree about space.", "[pause]"),
    ],
    "05": [
        ("Even sitting perfectly still,", "[short pause] [warmly]"),
        ("Your whole life,", "[pause] [softly]"),
        ("But what happens to those lines", "[pause] [curious]"),
    ],
    "06": [
        ("A person falling freely", "[short pause] [warmly]"),
        ("Now the elevator falls freely.", "[pause]"),
        ("Inside a small enough lab,", "[pause] [emphasized]"),
        ("So what are you really feeling", "[pause] [curious]"),
        ("The feeling of weight", "[short pause] [emphasized]"),
    ],
    "07": [
        ("Not quite.", "[short pause]"),
        ("Free fall removes the uniform part", "[pause] [serious]"),
        ("Maybe it is a property", "[short pause] [intrigued]"),
    ],
    "08": [
        ("But those rules describe flat geometry.", "[pause]"),
        ("They don't need to see it from outside.", "[short pause]"),
        ("Every corner is ninety degrees.", "[pause] [awed]"),
        ("Circles reveal it too.", "[pause]"),
        ("On a saddle,", "[short pause]"),
    ],
    "09": [
        ("But careful.", "[pause] [serious]"),
        ("Einstein's theory is about intrinsic curvature.", "[pause] [emphasized]"),
        ("You've probably seen gravity", "[pause]"),
        ("First, the ball dents", "[short pause]"),
        ("Real spacetime curvature", "[pause] [emphasized]"),
    ],
    "10": [
        ("Forget tensor algebra.", "[short pause] [warmly]"),
        ("One caution.", "[pause] [serious]"),
    ],
    "11": [
        ("On a Mercator map,", "[short pause]"),
        ("The straightest possible paths", "[pause] [emphasized]"),
        ("Add time as a direction,", "[pause] [intrigued]"),
        ("Drawn to scale,", "[short pause] [awed]"),
    ],
    "12": [
        ("Notice what's missing.", "[pause] [intrigued]"),
        ("That's also why gravity bends light.", "[pause]"),
        ("Tides are curvature you can measure.", "[short pause] [emphasized]"),
    ],
    "13": [
        ("But the strangest part", "[short pause] [intrigued]"),
        ("Wait, then bring them together.", "[pause]"),
        ("Time itself runs differently", "[pause] [awed]"),
        ("Why? Go back to the accelerating spaceship.", "[pause] [curious]"),
        ("And it matched Einstein's prediction.", "[short pause] [warmly]"),
    ],
    "14": [
        ("But someone falling freely", "[pause]"),
        ("Could warped time explain why things fall?", "[pause] [curious]"),
        ("Here's the intuition.", "[pause] [warmly]"),
        ("What creates this curvature?", "[long pause] [emphasized]"),
    ],
    "15": [
        ("E equals m c squared.", "[short pause] [emphasized]"),
        ("Does heat produce gravity?", "[pause] [curious]"),
        ("Heat gravitates.", "[short pause]"),
        ("Light doesn't just feel curvature.", "[pause] [awed]"),
    ],
    "16": [
        ("Now something even stranger.", "[pause] [intrigued]"),
        ("Beyond that limit,", "[short pause] [serious]"),
        ("Mass alone can't describe all that.", "[pause]"),
        ("For a perfect fluid at rest,", "[pause] [warmly]"),
    ],
    "17": [
        ("When matter moves, the geometry evolves.", "[pause] [emphasized]"),
        ("In November nineteen fifteen,", "[long pause] [awed]"),
    ],
    "18": [
        ("Here they are:", "[pause] [awed]"),
        ("They are bound together.", "[short pause] [emphasized]"),
        ("As the physicist John Wheeler put it:", "[pause] [warmly]"),
        ("Just follow the chain.", "[short pause]"),
    ],
    "19": [
        ("One caution:", "[pause] [serious]"),
        ("Then there's Lambda.", "[pause]"),
        ("A new theory has to explain", "[pause]"),
        ("Einstein didn't destroy Newton's theory.", "[pause] [warmly]"),
    ],
    "20": [
        ("So is the space around the star flat? No.", "[pause] [intrigued]"),
        ("So how does matter actually curve spacetime?", "[long pause] [emphasized]"),
        ("But whether spacetime comes from something more fundamental,", "[pause] [serious]"),
    ],
    "21": [
        ("Elegant mathematics isn't enough.", "[pause]"),
        ("Exactly the leftover", "[short pause] [emphasized]"),
        ("During the total solar eclipse", "[pause]"),
        ("The universe becomes a giant telescope.", "[short pause] [awed]"),
    ],
    "22": [
        ("Net: about thirty-eight microseconds", "[pause] [emphasized]"),
        ("On September fourteenth, twenty fifteen,", "[pause] [awed]"),
        ("Spacetime is not a rigid background.", "[pause] [emphasized]"),
    ],
    "23": [
        ("Yet it may not be the final word.", "[short pause] [intrigued]"),
        ("Here's the problem in a single picture.", "[pause]"),
        ("Can geometry fluctuate?", "[short pause] [curious]"),
        ("We don't know.", "[short pause] [serious]"),
        ("Perhaps what Einstein called spacetime", "[pause] [awed]"),
    ],
    "24": [
        ("Einstein found something far stranger.", "[pause]"),
        ("Yet one mystery remains.", "[long pause] [serious]"),
        ("To find out,", "[pause] [awed]"),
        ("Thanks for watching.", "[long pause] [warmly]"),
    ],
}
