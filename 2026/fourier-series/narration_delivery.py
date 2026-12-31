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
        ("Now listen to three simple sounds.", "[short pause]"),
        ("Each one alone is simple.", "[playful]"),
        ("Now imagine you never heard", "[pause] [curious]"),
        ("That is our question today.", "[pause]"),
        ("Welcome to Data Alchemist.", "[pause] [warmly]"),
    ],
    "02": [
        ("He made a bold claim:", "[emphasized]"),
        ("Smooth waves building a sharp corner?", "[curious]"),
        ("Here is our plan.", "[pause] [warmly]"),
    ],
    "03": [
        ("Follow only its height.", "[calm]"),
        ("You may have ridden one.", "[warmly]"),
        ("Every clock has three settings.", "[short pause]"),
    ],
    "04": [
        ("Now the trick.", "[playful]"),
        ("Adding waves like this is called superposition.", "[emphasized]"),
        ("So adding waves is easy.", "[pause] [curious]"),
    ],
    "05": [
        ("Here is a clue from everyday life.", "[curious]"),
        ("The fan seems frozen.", "[emphasized]"),
        ("There is another way to freeze it.", "[pause]"),
        ("Mathematicians call this a rotating frame.", "[emphasized]"),
    ],
    "06": [
        ("Back to our three clocks.", "[warmly]"),
        ("Before we turn the dial to two, predict:", "[pause] [curious]"),
        ("None of them.", "[short pause] [emphasized]"),
        ("That is the frequency lock.", "[emphasized]"),
    ],
    "07": [
        ("But the clocks are tangled together", "[curious]"),
        ("Only the frozen clock looks the same", "[emphasized]"),
        ("Lock, then average.", "[pause] [emphasized]"),
    ],
    "08": [
        ("Why does this work so cleanly?", "[curious]"),
        ("The average is exactly zero.", "[emphasized]"),
        ("Now test our sound.", "[pause]"),
    ],
    "09": [
        ("Now we can write the machine in symbols.", "[calm]"),
        ("Rebuilding is the reverse:", "[short pause]"),
        ("Feed in our mystery sound.", "[pause]"),
        ("Exactly the clocks we hid.", "[emphasized]"),
    ],
    "10": [
        ("Each new wave is smooth. So predict:", "[pause] [curious]"),
        ("Watch.", "[short pause]"),
        ("Your turn.", "[pause] [curious]"),
        ("The square wave hands us", "[emphasized]"),
    ],
    "11": [
        ("But look closely", "[curious]"),
        ("This is the Gibbs phenomenon.", "[emphasized]"),
        ("Here is how Fourier differs from Taylor.", "[pause]"),
    ],
    "12": [
        ("If clocks can rebuild a wave,", "[curious]"),
        ("One hundred clocks,", "[pause] [emphasized]"),
    ],
    "13": [
        ("Now flip the switch the other way.", "[playful]"),
        ("Here is the payoff.", "[pause]"),
        ("So, our question. Yes:", "[pause] [emphasized]"),
    ],
    "14": [
        ("Now the problem where it all began.", "[calm]"),
        ("Predict: which fades fastest,", "[pause] [curious]"),
        ("The fast ones.", "[emphasized]"),
        ("That is why Fourier invented", "[warmly]"),
    ],
    "15": [
        ("The same idea lives in your phone's photos.", "[warmly]"),
        ("Physics uses it too.", "[pause] [curious]"),
        ("To make something sit in one place,", "[emphasized]"),
    ],
    "16": [
        ("Let's return to where we began:", "[warmly]"),
        ("Put them back together,", "[emphasized]"),
        ("So what did Fourier really discover?", "[pause] [reflective]"),
        ("The pattern hasn't changed.", "[pause] [emphasized]"),
        ("Next time:", "[pause] [curious]"),
        ("Thanks for watching Data Alchemist.", "[warmly]"),
    ],
}
