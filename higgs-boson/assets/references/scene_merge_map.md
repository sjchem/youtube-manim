# Scene merge map

The film was authored as **38 sequences** (`manim_scenes/segments/scene_NN_*.py`, one idea each, 4–13 beats)
and is rendered and recorded as **22 public scenes** (`manim_scenes/scene_NN_*.py`). A public scene plays its
sequences back to back through `assembly.play_group`, with one narration recording per public scene. No merge
crosses a chapter boundary. The grouping lives in `scene_structure.py` (`GROUPS`, `SEGMENTS`); the narration
keeps per-sequence beats (`narration.SEGMENT_SCRIPT`) so the number checker and the choreography still address
each sequence.

| Public | Title | Sequences | Sequence titles | Length |
|---|---|---|---|---|
| 01 | The mystery of the God particle | 01 | Is empty space empty? | 1:07 |
| 02 | The day physics changed forever | 02, 03 | July fourth, twenty twelve, Forty-eight years of waiting | 2:26 |
| 03 | What actually is mass? | 04, 05 | Mass is not weight, Mass and rest energy | 2:24 |
| 04 | The problem that puzzled physicists | 06, 07 | Four forces and their messengers, The heavy messengers | 2:44 |
| 05 | Fields and their ripples | 08, 09 | What is a field?, Particles are ripples | 2:00 |
| 06 | The field that never switches off | 10 | The field that never switches off | 1:05 |
| 07 | How particles acquire mass | 11, 12 | A celebrity at a party, Not friction: coupling | 2:00 |
| 08 | A ladder of masses | 13 | A ladder of masses | 1:22 |
| 09 | Spontaneous symmetry breaking | 14, 15 | The balanced pencil, Symmetric laws, lopsided worlds | 2:05 |
| 10 | The energy landscape | 16, 17 | An energy landscape, A hump in the middle | 1:42 |
| 11 | The Mexican hat | 18 | The Mexican hat | 1:25 |
| 12 | When the universe acquired masses | 19, 20 | The universe cools, Masses switch on | 2:11 |
| 13 | What is the Higgs boson really? | 21, 22 | The ocean and the ripple, A strange particle | 2:32 |
| 14 | Racing protons, making matter | 23, 24 | Racing protons, Turning energy into matter | 1:46 |
| 15 | Catching the debris | 25, 26 | Catching the debris, The bump at 125 | 2:19 |
| 16 | Five sigma | 27 | Five sigma | 1:13 |
| 17 | The greatest misconception | 28, 29 | Seventy kilograms, The missing ninety-nine percent | 1:58 |
| 18 | Where your mass really comes from | 30 | Where your mass really comes from | 0:53 |
| 19 | A universe without the Higgs | 31, 32 | Switch the field off, Why the Higgs matters | 1:53 |
| 20 | The mysteries the Higgs left behind | 33, 34 | A finished map with blank spaces, Too light, and talking to itself | 1:54 |
| 21 | Vacuum stability and Higgs factories | 35, 36 | Is our vacuum stable?, Higgs factories | 1:59 |
| 22 | The structure of nothing | 37, 38 | The structure of nothing, Stay curious | 1:09 |
Total: 40:08.
