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
    "01": [("Blue. Green.", "[pause] [awed]"), ("I studied materials like these", "[warmly]"), ("So take a guess.", "[pause] [playful]"), ("Keep your guess.", "[pause] [curious]"),
           ("Welcome back to Data Alchemist.", "[pause] [warmly]")],
    "02": [("How does a dot glow?", "[pause] [curious]"), ("So here is our real question.", "[pause] [emphasized]")],
    "03": [("What if every moving particle", "[pause] [curious]"), ("But the electrons drew rings.", "[pause] [awed]"), ("Only waves can do that.", "[pause] [emphasized]")],
    "04": [("Which electron has more energy of motion?", "[curious]"), ("The busy one.", "[pause] [warmly]"), ("More bending means more energy of motion.", "[pause] [emphasized]")],
    "05": [("Now replace the ball with a wave.", "[pause] [curious]"), ("That is Schrödinger's equation.", "[pause] [emphasized]"), ("Can we prove it?", "[pause] [curious]")],
    "06": [("Now raise the floor on one side.", "[pause] [curious]"), ("But look closely.", "[pause] [curious]")],
    "07": [("What is actually waving?", "[pause] [curious]"), ("Where will it be?", "[pause] [curious]"), ("Take the size of psi and square it.", "[emphasized]")],
    "08": [("Too little energy,", "[pause] [curious]"), ("But here, it lands exactly.", "[pause] [awed]"), ("That is what the word quantum means.", "[pause] [emphasized]")],
    "09": [("And the lowest step is not zero.", "[pause] [curious]"), ("Keep an eye on that.", "[pause] [playful]")],
    "10": [("Now it's your turn.", "[pause] [playful]"), ("Half the length,", "[pause] [emphasized]")],
    "11": [("But wait.", "[curious]"), ("Nobody will ever notice it.", "[pause] [playful]"), ("In the end,", "[pause]")],
    "12": [("Now squeeze the dot.", "[pause] [curious]"), ("Orange. Yellow.", "[pause] [awed]"), ("Did you guess it?", "[pause] [playful]"),
           ("That is how size becomes colour.", "[pause] [emphasized]")],
    "13": [("Squeezing adds the rest.", "[emphasized]"), ("But for the smallest dots,", "[pause] [curious]")],
    "14": [("Now watch the glow.", "[pause] [awed]"), ("The colour is locked in.", "[emphasized]"), ("Now look inside.", "[pause] [curious]")],
    "15": [("This is the lowest one.", "[pause] [awed]"), ("Nobody invented these shapes.", "[pause] [emphasized]")],
    "16": [("Your turn again.", "[playful]"), ("What colour is the light?", "[pause] [curious]"), ("And you may have seen it already.", "[pause] [warmly]")],
    "17": [("What does the wave do", "[curious]"), ("It turns.", "[pause] [awed]"), ("That is why there is an i", "[pause] [emphasized]"), ("Now mix two steps.", "[pause] [curious]")],
    "18": [("But a small part comes out on the other side.", "[pause] [awed]"), ("This is called tunnelling.", "[pause] [emphasized]")],
    "19": [("Five bottles.", "[pause] [warmly]"), ("You can see the size of a wave,", "[pause] [awed]"), ("But what happens if", "[pause] [curious]"), ("Thank you for watching.", "[pause] [warmly]")],
}
