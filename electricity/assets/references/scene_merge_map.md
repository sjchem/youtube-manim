# Scene merge map

39 original sequences → 24 render and recording scenes. All 268 narration beats are retained; scientific wording corrections are described in scene_review.md.

| New scene | Original sequences | Combined topic | Duration |
|---|---|---|
| 01 | 01, 02 | The light-switch mystery | 103.7s |
| 02 | 03, 04 | Amber, charge and current | 87.6s |
| 03 | 05 | From sparks to electromagnetic waves | 69.8s |
| 04 | 06 | Finding the electron | 62.5s |
| 05 | 07, 08 | Current and the slow electron | 138.3s |
| 06 | 09, 10 | Three speeds and alternating current | 125.7s |
| 07 | 11, 12 | Inside a copper crystal | 122.6s |
| 08 | 13 | Drude and the quantum clue | 72.4s |
| 09 | 14, 15 | From electron waves to energy bands | 108.4s |
| 10 | 16 | Why band gaps appear | 86.6s |
| 11 | 17, 18 | Pauli and the Fermi sea | 139.1s |
| 12 | 19, 20 | Occupied states and electric current | 137.7s |
| 13 | 21 | Metal, diamond and graphite | 77.4s |
| 14 | 22, 23 | Engineering semiconductor carriers | 120.2s |
| 15 | 24 | The transistor | 64.1s |
| 16 | 25, 26 | Resistance and Bloch waves | 124.6s |
| 17 | 27 | Scattering and Joule heating | 73.5s |
| 18 | 28, 29 | Superconductivity and Cooper pairs | 142.2s |
| 19 | 30, 31 | Fields and the closing switch | 107.1s |
| 20 | 32 | Following the energy | 76.6s |
| 21 | 33, 34 | Energy enters matter: the paradox solved | 123.0s |
| 22 | 35, 36 | Quantum fields and QED | 121.7s |
| 23 | 37 | The layers inside electricity | 64.7s |
| 24 | 38, 39 | The answer behind a light switch | 62.0s |

The original animation functions live in `manim_scenes/segments/`. The 24 public modules assemble these shots in order. Each public scene has one recording track and one opening heading; internal cuts retain the original visual sequences. Headings fade after three seconds.

The JSON recording cue sheet identifies each beat’s source sequence and source beat. Old scene numbers 25–39 are no longer active recording filenames. No recorded audio was present during review. Re-record or reassemble voice-over using the new cue files; do not assign an old recording by its number alone.
