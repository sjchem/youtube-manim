# Electrochemistry, Part 1 — scene review, 21 December 2026

This is the first edition. I reviewed:
- the brief (*Electrochemistry Part 1 — How Chemistry Creates Electricity*,
  12 scenes, 18–20 min);
- all 17 scene compositions;
- the full narration.

I looked at each storyboard twice:
- as a viewer who dislikes science, with the sound off: is one thing moving
  that tells the story?
- as a student: is it readable on a phone, does each equation come after its
  picture, are old panels gone before new ones arrive, and does every arrow,
  ion and sign go the way the electrochemistry says?

The plan is **17 scenes, 2,470 words, 1,159.7 seconds (19:20)**, about 128
words per finished minute. The central question is answered in scene 12 at
13:27 (≈ 70 %).

## What changed during the review

- **Contact sheets caught what the audits could not:**
  - 03: the copper coat drew behind the zinc strip; it now has a higher depth
    bias, so the coat visibly creeps over the metal.
  - 12/13: the Gibbs slope was drawn as a vertical wall. Its `width`/`height`
    attributes clashed with Manim's own properties; they are now `span` and
    `level()`.
  - 05–09: the cell's reaction never advanced (the updater read the knob
    namespace, while scenes set `ns.rate`/`ns.running`), so the zinc never
    thinned and no ions arrived. The updater now reads `ns`; the electrode,
    ion and bridge contracts were added to catch it.
  - 07: the final cell was invisible — a hidden stage loses its updaters for
    good — so the closing view builds a fresh cell.
  - 10: the electron trail in the metal panel wrapped across the box; it now
    draws only its last run inside the panel.
  - 17: card text was enlarged; icons are capped at 1.2 units tall.
- **Layout audit (mid-motion, safe area):** overflow in 02 and 05 (labels
  moved to the beakers' sides, the telegraph caption wrapped); simultaneous
  fade-out/fade-in in the same spot sequenced in 04, 09, 13, 16; text that
  arrived under the heading delayed until it retires (03, 06, 07, 14).
- **Science:** the "same mass?" prediction keeps the honest −6.5 g / +6.4 g
  (molar masses on screen); the no-bridge plot and the supply are labelled
  illustrative; scene 13 says real solutions can have competing reactions.
- **Engine:** device icons and the battery symbol moved into
  `echem_props.py`; `thousands(tex=True)` writes `96\,485` because LaTeX
  rejects the Unicode thin space.

## Scene by scene

| Scene | Length | Hero visual | Real example | Prediction | Check |
|---|---|---|---|---|---|
| 01 The hook | 59.7 s | 3D beaker warms while the same reaction in a 3D cell lights a bulb | phone, car, flashlight | — (the question) | beaker 25 → 41 °C (illustrative) |
| 02 Electrons change hands | 88.9 s | 3D Zn hands two electrons to Cu²⁺ at real radii | galvanized roof | what charge is left? | 134 → 74 pm; 73 → 128 pm; +2 |
| 03 The reaction in a beaker | 61.9 s | time-lapse coat + atomic interface with six-water shells | zinc in copper sulfate | — | e⁻ cancel; ΔG < 0; oxygen inward |
| 04 Where the energy goes | 60.9 s | 212 kJ bar drains into a thermometer; halves slide apart | warm beaker | — | ΔG° = −212 kJ |
| 05 Build the Daniell cell | 76.2 s | 3D cell assembled piece by piece; switch closes | Daniell 1836, the telegraph | which way will electrons flow? | wire Zn → Cu |
| 06 Same reaction, new path | 48.7 s | beaker vs cell: short hop vs detour, heat vs work | bulb, motor, phone | — | same equation |
| 07 Anode and cathode | 94.7 s | split interfaces, live counters, two scales | weighing electrodes | same mass? | 2 e⁻ per atom; −6.5 / +6.4 g |
| 08 No bridge | 47.7 s | bridge lifted, charge builds, current plot falls | — (a stuck battery) | what does the imbalance do? | I = I₀e^(−t/τ); opposing → 1.10 V |
| 09 The salt bridge | 66.5 s | NO₃⁻ and K⁺ stream through the bridge; neutral ledgers | phone separator | — | 2 NO₃⁻ + 2 K⁺ per event; neutral |
| 10 Two kinds of current | 70.7 s | computed random walks with a slow drift | nerves | which way does conventional current flow? | drift signs; current opposite to e⁻ |
| 11 Voltage | 72.7 s | voltmeter + potential ladder | Volta's pile (1800) | — | 0.34 − (−0.76) = 1.10 V; 3.30 V |
| 12 Voltage meets Gibbs energy | 71.5 s | a mole of electrons drops down the Gibbs slope, twice | — | — | 96 485 × 1.10 ≈ 106 kJ; × 2 ≈ 212 |
| 13 Run it backwards | 62.3 s | supply reverses the electrons; ball shoved uphill | — | smallest voltage that wins? | > 1.10 V; +212 kJ |
| 14 Applications | 52.5 s | plating, refining, water tubes, phone, one at a time | key, copper refinery, water, phone | which tube fills faster? | H₂ : O₂ = 2 : 1 |
| 15 The sign trap | 70.7 s | galvanic and electrolytic mini-cells; table fills | a phone electrode changes name | anode + or −? | sign table |
| 16 One line for the cell | 71.5 s | 3D cell morphs into notation | — | your turn: Mg \| Ag | 0.80 − (−2.37) = 3.17 V |
| 17 Synthesis | 72.9 s | four cards; teaser voltmeter climbs | the opening beaker and cell | — (the next mystery) | 1.10 → 1.16 V (Nernst, not shown) |

## Results

- `utils.echem_models`: 35 checks OK.
- `utils.echem_data`: 31 spoken numbers and 23 claims found in the script; no
  digits in the narration.
- `utils.visual_contract_audit`: 50 contracts OK; `--negative` catches 9/9
  broken props.
- Timing: every scene lands within ±0.05 s of its narration length at 15 fps.
- Layout (`--motion --safe-area`): 0 issues in all 17 scenes.
- `main.py check` (exit 0): timing OK at 15 and 30 fps for all 17 scenes;
  FullVideo 1159.87 s rendered vs 1160 s planned, 17 chapters, 0 stray
  mobjects; transform cleanup and narration pace OK.
- `compileall` clean.
- Native preview: `main.py preview 12` → 854 × 480, 15 fps, 72.13 s (plan
  72.1 s); the answer frame at 66 s shows the running cell beside the four
  answer lines.

## Not done

- No full-film render (by instruction), no recorded audio and so no audio
  sync, no commit.

## Visual-first revision

The revised lesson runs 19:31 across the original 17 scenes. The editorial
cue tally assigns 351.4 seconds, about 30% of the planned runtime, to beats
focused on a number, equation, or notation. Those beats include time to
watch the matching demonstration. The rest focuses on the story and the
mechanisms.

- The hook has clear viewing areas for the warming beaker, the lit cell,
  and the question above them.
- The beaker comparison separates the measured warming from the standard
  maximum work estimate. The two setups stay visible as the narration
  explains why changing the path makes useful electrical work possible.
- The bridge shows charge balance for one reaction event while the ions
  move in the cell. The voltage calculation is placed above the meter with
  room above and below it.
- Two highlighted packets move along the actual wire in Scene 12. The
  calculation grows beside the running cell and the equation appears in
  the same place. The frame clears before the opening question returns.

Representative shots were reviewed across all 17 scenes. The revised scenes
passed motion, safe-area, and 30 fps timing checks. The model checks, 50
visual contracts, narration claims, and transform cleanup checks passed.
The preview sheet and two silent rendered excerpts are in
`output/review/2026-12-21-visual-first`. Voice recording and the full-film
render remain pending.

References for the science review include [OpenStax on galvanic cells and charge transport](https://openstax.org/books/chemistry-2e/pages/17-summary),
[OpenStax on potential and free energy](https://openstax.org/books/chemistry-2e/pages/17-4-potential-free-energy-and-equilibrium),
and [IUPAC’s standard electromotive force definition](https://goldbook.iupac.org/terms/view/S05913).
