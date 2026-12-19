# The Uncertainty Principle — scene review, 19 December 2026

First edition. I reviewed the brief (*The Uncertainty Principle: The Hidden
Geometry of Quantum Waves*), all 15 scene compositions and the full
narration, twice. The first pass was as a viewer who dislikes maths, with the
sound off: is one thing moving that tells the story? The second was as a
student: readable on a phone, formula after its picture, old panels gone
before new ones arrive, every bracket and view the way the physics says.

The plan is **15 scenes, 1,944 words, 984 seconds (16:23)**, about 119 words
per finished minute. That is slower than the channel's usual 130–140 on
purpose, to leave time for predictions, played sounds and the 3D views.

## What changed during the review

- **The 40-wave bell no longer leaves side lumps.** A hard spectral cutoff
  left 18 % lumps beside the packet. The waterfall now uses equal waves for 3,
  4 and 10, then a Gaussian bell over ±3.5 Δk for 40. That matches the packet
  to 1.7 %, with the far lumps under 4 % beyond 4σ (06).
- **Symbols wait for their meaning.** In the opening squeeze machine the Δx
  and Δk brackets are unlabelled. Δx and Δk are named in scene 08, and as
  standard deviations in 10 (01).
- **The question gets its own screen** (01). It used to sit over the Δx
  bracket and run past the frame edge.
- **Live objects fade by alpha.** Every `LiveDraw` drawing appears with
  `fade_to(1)`, never `FadeIn`, and `stop()` clears its updaters before a fade
  or `clear()`. This avoids frozen copies and ghost layers (02, 06, 08–15).
- **`set_opacity` filled open curves** on the faded suspect cards and the
  faint note. It is replaced by a stroke-only `faint()`.
- **`scene.play(run_time=…)` overrides each animation's own run time.** The
  speaker pulses that should end early now use the `early(fraction)` rate
  (05).
- **Text crowding fixed by re-layout**, with each fix checked by the layout
  audit mid-motion:
  - the λ = h/p chip (04);
  - the lanes against the sum (05);
  - the waterfall labels and the right-hand panel origin (06);
  - the detection labels (07);
  - the product box and readout, moved below the panels (08);
  - the 440 Hz tick against "no clear pitch" (09);
  - the answer chain against the Δk bracket (10);
  - the verdict stamps, moved above the cards (13);
  - the cross-fades of the worked answers (14).
- **The slit bench is bigger and its prompts moved** (12). Prompts now sit at
  the top left, and the part labels retire after the opening, so the screen
  and its hits have room.
- **The spiral's top view gets a ghost of the side view** (11). Without it,
  the quarter-turn shift between Re ψ and Im ψ was hard to see.
- **The laser stripes are geometric.** They use the real gap → board geometry
  and the computed sinc², shown at √intensity so the side bands are visible
  (labelled illustrative) (12).
- **The proton answer shows its reasoning** (14): "m × 1836 ⇒ Δv ÷ 1836". This
  also replaced a frozen 5.8 s ending.
- **Lato has no ħ glyph in plain text.** The synthesis row "with p = ħk" now
  reads "with de Broglie: Heisenberg"; ħ appears only in LaTeX (15).
- **No typed numbers.** The ½ floor tag, "nothing goes below ½", the Wi-Fi
  channels, the year 1961 and the written-out ħ all come from the model
  (`rd.frac_tex`, `pm.WIFI`, `SL.year`, `hbar_row()`).

## Scene by scene

| Scene | Length | Hero visual | Real example | Review outcome |
|---|---|---|---|---|
| 01 A secret inside waves | 1:20 | The squeeze machine: packet narrows, spread widens | A rolling cricket ball | The question gets its own screen; suspect cards with a countdown. Brackets stay unlabelled until 08. |
| 02 A world built from waves | 0:59 | A note splitting into three live lanes with knobs | A piano note, 262 Hz (played) | "We can" ends on the dashed target bump. |
| 03 The problem with a perfect wave | 0:48 | An endless wave with peaks lighting one by one | A tuning fork | A countdown to "point to it"; the verdict panel reads sharp λ ✓, position ✗. |
| 04 Matter waves | 1:19 | A momentum knob halving a live λ | NCERT: 100 V → 0.123 nm against atoms; electron microscopes | The prediction comes before λ = h/p, and p = ħk is boxed. The scale note is on screen. |
| 05 Two waves make beats | 1:00 | A live sum with a travelling envelope | Guitar strings beating at 6/s, then 2/s (played) | The prediction runs before the gap knob; "lump × 2". |
| 06 Building a wave packet | 0:51 | 3D waterfall of 3, 4, 10, then 40 waves | — (the packet is the example) | The bell fix; the camera turns face-on to one packet; series vs transform panels. |
| 07 Not a cloud, but chances | 1:00 | 320 detections building the |ψ|² hill | Detector clicks, one electron at a time | The jelly trap ✗ before the law; "gained position, paid with momentum". |
| 08 The trade-off machine | 1:02 | Two live panels on one σ knob | — | Product box and readout moved below the panels; the headings retire for the closing chip. |
| 09 The same trade-off in sound | 0:54 | The note shrinking live into a click; FFT spike → hill | Long note vs click (played); Wi-Fi 20 vs 160 MHz | Wiggles are labelled slowed down; the click is played at the moment it is drawn. |
| 10 Heisenberg's equation | 1:25 | σ marks → three-line block → live squeeze pair → floor chart | NCERT h/4π | **Answer at 10:08.** The block is three lines; the bars are computed by FFT. |
| 11 One state, two views | 0:47 | A 3D spiral drawn by a turning arrow, side and top views | — | Ghost of the side view added for the top view; the momentum bars are live with σ. |
| 12 Seeing it: the single slit | 1:09 | 3D bench with 420 + 420 sampled hits | Jönsson 1961; a laser through a gap | The red marble stripe ✗; brackets at the first dark bands; the honest "≈ Δx" note. |
| 13 Is it caused by looking? | 1:02 | The identical-electron factory filling two piles | The photon kick (Heisenberg's microscope idea) | **Verdicts at 13:22.** The stamps sit above the cards; the state card glows. |
| 14 Why we never notice it | 1:36 | ħ written out as a row of zeros; jitter boxes; speed bars | Cricket ball, Parker Solar Probe, proton challenge | A 5 s countdown; the reasoning line under the answer. |
| 15 One wave, two realities | 1:11 | The squeeze pair from σ 6 → 1 → 0.4, then a breathing packet | Music, photos, radio | Synthesis row reworded (ħ glyph); next-time teaser; Data Alchemist card. |

## Validation and evidence

| Check | Result |
|---|---|
| `python -m utils.uncertainty_models` | OK |
| `python -m utils.uncertainty_data` | 31 spoken numbers, 14 claims — OK |
| `python -m utils.visual_contract_audit` | 126 contracts — OK |
| `python -m utils.visual_contract_audit --negative` | 6/6 broken props caught |
| Timing at 15 fps and 30 fps, every scene | all 15 OK, remainder ≤ 0.05 s |
| Layout `--motion --safe-area`, per scene | 0 issues in all 15 scenes |
| Storyboards and contact sheets | `output/storyboard/scene_NN_sheet.png`, all 15 viewed |
| Timing, full film (`timing_audit --full`) | 15 chapters, 983.53 s rendered vs 984 s planned, 0 stray mobjects |
| Narration audit | 15 scenes, 112–124 words per finished minute; fastest beat 2.32 words/s |
| `python main.py check` | exit 0 (log: `output/logs/check.log`) |
| `python -m compileall -q .` | OK |
| Native preview, `main.py preview 11` (854 × 480, 15 fps) | 47.00 s = 705 frames. The audit's own frame count is also 705 (46.40 s to the closing fade, plus the 0.6 s transition). Frames at 17 s, 30 s and 41 s viewed |

## Not done in this pass

- **No full-film render** (not asked for), and no recorded narration: the
  timing is editorial, from the narration's word counts and holds.
- **Audio sync** (`main.py audio-check`) waits for the ElevenLabs recordings.
- **The synthesised sounds** (piano, beats, long note, click) are added only
  in real renders. The audits drive the scenes without writing video and
  skip them.
- **Not committed.**

## Visual and narration revision

The revised lesson has 15 scenes, 1,964 words and a planned duration of
16:31. The opening now turns a wave packet and its reference plane in 3D.
The wave-building sequence gives the probability hill its own space. The
trade-off machine labels the Gaussian example before using its product to
motivate the lower bound. On the diffraction bench, the incoming pulse
reaches the aperture and the detector registers a point on the screen. The
atomic-scale comparison shows the same 3D position distribution for an
electron and a proton and labels the results as minimum velocity spreads.
The recap now presents the three wave-building ideas before the two
inequalities on a separate page.

The review inspected representative frames from all 15 scenes. The revised
scenes passed the sampled motion and safe-area checks and 30 fps timing
checks. The model, speech, and 126 visual contract checks passed. The
preview sheet and two silent rendered excerpts are in
`output/review/2026-12-19-uncertainty`. The narration script and recording cues
are available for recording. A narrated full-film export remains pending.

Physics references consulted for the revision cover the statistical
position–momentum relation, diffraction and the probe's record speed.
[OpenStax on the uncertainty principle](https://openstax.org/books/university-physics-volume-3/pages/7-2-the-heisenberg-uncertainty-principle),
[Feynman on diffraction and uncertainty](https://www.feynmanlectures.caltech.edu/I_38.html),
[NASA on Parker Solar Probe](https://science.nasa.gov/science-research/heliophysics/nasas-parker-solar-probe-makes-history-with-closest-pass-to-Sun/).
