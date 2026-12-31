# Thermodynamics, Part 1 — scene review, 18 December 2026

This is the first edition. I reviewed:
- the brief (*Thermodynamics Part 1*, 11 narrated scenes);
- all 15 scene compositions;
- the full narration.

I looked at each storyboard twice:
- as a viewer who dislikes science, with the sound off: is one thing moving
  that tells the story?
- as a student: is it readable on a phone, does each formula come after its
  picture, are old panels gone before new ones arrive, and does every arrow
  and sign go the way the physics says?

The plan is **15 scenes, 2,036 words, 1,016 seconds (16:56)**, about 120
words per finished minute. That is slower than the channel's usual 130–140 on
purpose, so there is time to watch the live gas, the sand staircase and the
vacuum box.

## What changed during the review

- **The scene 07 molecule now touches the piston.** The bead radius was
  raised to 0.4 for phone readability, but the hit was still timed for a
  0.3 offset. The bead therefore sank 0.1 into the face at impact. Both now
  use `MOL_R`, and a visual contract checks the contact (gap < 10⁻⁶).
- **Illustrative values are labelled on screen:**
  - "illustrative temperatures" (scene 01, pump);
  - "illustrative temperatures" (07);
  - "a computed hill · illustrative" (09).

  The labels "one molecule · illustrative speeds" (07) and "schematic:
  blocks = extra outside pressure" (11) were already in place.
- **Scene 11:**
  - The "constant T · 300 K" chip now leaves with the first stage. It had
    stayed over the big graph's p axis.
  - The "schematic" note moved under the chip, off the cylinder base.
  - The "more work, or less?" question moved off the graph, with its
    countdown beside the cylinder.
- **Scene 12:**
  - The work and heat bars are wider and further apart.
  - "path dependence" now sits in the gap between the two bar pairs. It had
    covered the 330 J and 200 J labels.
  - The "expansion ≠ cooling" caption is now a three-line column right of
    the U tank. It had been on the tank, and then on the cylinder base.
- **Scene 13:** "220 K: cooled" and "300 K: no cooling" now sit under their
  headings, clear of the cylinder base. "rigid · insulated" moved below the
  box.
- **Scene 15:**
  - The hot and cold blocks are further apart, so the forward and crossed
    reverse arrows read clearly.
  - The synthesis table and the three re-read stories went up one size, to
    50 pt text and larger equations.
  - The table's left-column phrases were shortened so fit_width no longer
    shrinks them: "heat: hot to cold", "work: boundary moves", "endpoints
    only", "the route matters".
- **Scene 09:** the climb readout moved down, off the distance pair.
- **Fixed from the full layout audit (`--motion --safe-area`):**
  - **Scene 07, after the inward hit:** the clock ran to t_hit + 1.5, so the
    5-speed bead and its arrow left the frame on the left. The move now ends
    at the bounce's computed `total`, at the same clock rate as the still
    case, so the faster bead visibly moves faster and stays in frame.
  - **Scene 03:** the pot's heat-in arrow reached below the frame. It was
    shortened.
  - **Scene 04:** the dive into the gas clipped the glass. The walls now fade
    as the camera passes through them, and the clipping is marked
    intentional.
  - **Scenes 05, 06, 12, 13:** the thermometer's "K" crowded its digits. The
    gap was widened.
  - **Scene 11:** "sudden: irreversible" moved into the graph's empty upper
    right. "wastes energy: not reversible" now sits on two lines, off the V
    axis label.
  - **Scene 14:** "back to the start" fades before ΔU_cycle = 0 moves up,
    instead of crossing it.
  - `utils/layout_audit.py` now reports the play number and screen bounds
    of a clipped 3D body.
- **Earlier fixes in the same pass:**
  - Scene 01: props enlarged, and the partition fades after the lift.
  - Scene 03: a red cross on the blocked heat arrow.
  - Scene 04: larger dumbbells; the closing table/shelf/tank layout reworked.
  - Scene 05: cup and tank labels moved.
  - Scene 08: brace labels spaced with `\quad`.
  - Scene 09: trail panels simplified.
- **Delivery tags rewritten** for this script: 49 cues, each anchored to a
  unique sentence start.

## Scene by scene

| Scene | Length | Hero visual | Real example | Review outcome |
|---|---|---|---|---|
| 01 The pump that gets hot | 1:11 | 3D pump pushed; temperature coupled to the piston; loaded piston lifts; partition lifts on a vacuum | Bicycle pump with the outlet blocked | Three puzzles, then the question in plain words before the title. Pump temperatures are labelled illustrative. |
| 02 Draw a boundary | 0:41 | Teal boundary glowing round the gas; surroundings dimmed | A sealed can vs a piston | System and surroundings are named after the picture. |
| 03 Three kinds of system | 1:02 | Open pot with steam, closed cylinder, vacuum flask | Boiling pot, vacuum flask | Countdown trap "insulated = isolated?": no, the piston brings work. "A perfect isolated system is an idealisation" is said aloud. |
| 04 Energy inside | 0:43 | Dive into the gas: dumbbells flying, spinning, vibrating | A cylinder slid and lifted onto a shelf | U is named after the motion. Moving the whole cylinder leaves the U tank unchanged. |
| 05 Is U just temperature? | 1:00 | Cup vs tank thermometers at 60 °C; U bars ×1000; ideal gas U(T) there and back | A cup of hot water vs a 250 L tank | Countdown prediction. U as an account balance; ΔU as the gap. |
| 06 Heat and work | 0:54 | Hot plate → orange q; insulated push → blue w | Bank transfer vs balance | q and w are named after each transfer; "has U, q and w cross". |
| 07 The pump explained | 0:51 | One molecule bouncing: still piston 3 → 3, inward 3 → 5; then the 3D gas warms | The pump again | **First puzzle answered at 05:56.** Bead contact fixed; temperatures labelled illustrative. |
| 08 The first law | 1:23 | ΔU = q + w with braces; signs box; the account tank | 100 J in, 40 J out | Countdown on example 1 → +60 J; the insulated 60 J case. The law is named last. |
| 09 Destination, not journey | 1:12 | 3D computed hill with two trails and hikers | Two hikers, one summit | 1.9 km vs 5.7 km, both climb 800 m; routes 100/−40 and 80/−20 → +60 J boxed. |
| 10 How a gas pushes | 1:15 | Gas-pressure vs p_ext arrows; piston rising with a live V readout; pV rectangle | Weights and the atmosphere on a piston | "Not the gas pressure" is shown with p_gas struck out. 1 bar·L = 100 J, so w = −200 J. |
| 11 Load or sand? | 1:46 | Sand coming off grain by grain while the staircase traces the isotherm | Grains of sand on a piston | Countdown. The numerical experiment 200 → 250 → 285 → 317 → ≈ 330 J; reversible named; friction trap. |
| 12 Where the work comes from | 1:15 | Flat thermometer and tank while work leaves; reservoir revealed; paired bars; insulated gas cooling to 220 K | A cylinder on a hot reservoir | **Answer at 12:13** (72 %): q = −w. Path dependence; expansion ≠ cooling. |
| 13 Expansion without work | 1:24 | Rigid insulated box: partition lifts and gas fills ×3 | Joule's free expansion | Countdown. p_ext = 0 → w = 0, q = 0, ΔU = 0 boxed; 300 K → 300 K beside the 220 K piston. The real-gas caveat is said aloud. |
| 14 Your turn | 1:02 | Challenge rows; pV loop with a dot going round; crossed "free energy" wheel | A machine that runs forever | Challenge → +100 J; cycle ΔU = 0, "something always pays". |
| 15 What it can't tell us | 1:17 | Hot → cold with the reverse crossed; the vacuum box that never re-gathers | Heat flowing from a hot block | Entropy (later); synthesis table; the three opening puzzles re-read; enthalpy (next); subscribe. |

## Validation and evidence

- `python -m utils.thermo_models`: 35/35 checks passed.
- `python -m utils.thermo_data`: 38 spoken numbers and 17 claims, OK.
- `python -m utils.visual_contract_audit`: 76 contracts, OK. `--negative`
  caught all 5 broken props: a cooling pump, a half-gain bounce, gas outside
  the glass, a partition that never lifts, an upper staircase.
- The transform cleanup audit (3 cases) and the narration audit passed. The
  fastest beat is 2.27 words/s, under the 2.65 budget. Overall: 2,036 words
  over 1,016 s.
- **Timing** passed at 15 fps and at 30 fps: every scene lands within
  ±0.05 s of its derived length.
- **FullVideo end to end:** 1016.27 s rendered against 1016 s planned, with
  0 stray mobjects.
- **Layout** (`--motion --safe-area`, sampled mid-animation): 0 issues in
  all 15 scenes.
- **Storyboards:** I reviewed a storyboard contact sheet for every scene
  (`output/storyboard/scene_NN_sheet.png`), re-viewing each fixed scene
  after its fix.
- `main.py check` exited 0, and `compileall`, `main.py list`, `main.py
  chapters` and `main.py export --beats` all ran clean.
- **Native preview, scene 13** (854 × 480, 15 fps): 84.40 s against 84.4 s
  planned. I checked frames at 12 s (gas behind the partition, 300 K) and
  66 s (the answer card).

## Not done in this pass

- **No full-film render.** It was not requested, and it takes hours.
- **No recorded narration.** Timings are editorial, derived from the script.
  Measure the real ElevenLabs audio with `python main.py audio-check` and
  adjust the holds before the final render.
- **Nothing committed.**

## Motion and readability pass

- Scene 01 adds a capped outlet to the 3D pump. Its temperature is visible before the stroke and rises during compression. Two short labels leave the pump and thermometer as the focus.
- The gas update runs before 3D projection, so particles and a moving piston are drawn from the same frame. Coupled temperature updates run before the particle step.
- Scene 08 gives each term of the first law its own caption space. A moving highlight follows each transfer while the account first rises by 100 J, then falls by 40 J to show the 60 J gain. In the insulated example, only work fills the account.
- Scene 11 shows the large load being lifted aside and the sand moving away in small batches. Each small piston rise follows the load reduction. The pressure staircase and work values still come from the isothermal model.
- Scene 15 uses shaded 3D blocks to show heat flowing from warmer to colder material. Two three-row screens recap the law, with the work symbol on the first screen and the balance on the second.

Reviewed the supplied brief and all 15 storyboards. Sampled layouts show no overlaps or clipped props. The four newly staged scenes pass timing at 15 and 30 fps. The 76 visual contracts pass, and a separate check confirmed gas, temperature, and projection stay synchronized at 16 points through the pump stroke. The narration remains aligned to the 16:56 plan. The preview sheet and the two short rendered excerpts are in `output/review/2026-12-18-first-law/`.
